"""Theta tools (optional toolset, entries named '<entry>+theta'): look up weights by their embedding in Theta, a pretrained
autoencoder of neural-network weights (github.com/weightspacelabs/theta). Read-only, unedited model only.

Everything indexed is a vector in the target's residual space (width d): what an MLP neuron writes (down_proj columns) and
reads (gate_proj and up_proj rows), and what each attention output channel writes (o_proj / out_proj columns).
One vector = d/256 Theta tokens; its embedding is their concatenated latents, centred per matrix.

A query is embedded inside each matrix it is compared with (it replaces a row of that matrix's first window), because
Theta's embedding of a row depends on the tensor's name, the row's position and its neighbours.

Needs THETA_PATH (Theta's src directory and diffusers, ':'-separated) and the checkpoint in the Hugging Face cache. The index is
built once per host and target (runs/theta_index)."""
from __future__ import annotations

import hashlib
import json
import os
import re
import sys

import numpy as np

from .spec import ROOT

KINDS = ("mlp_write", "mlp_gate", "mlp_up", "attn_write")
LATENT = 128
MAX_STRENGTH = 20
BATCH = 2      # windows at once: the card also holds the vLLM server and the target model
RMS = 0.3      # inputs are rescaled to this per-row RMS; Theta reconstructs Qwen vectors best between 0.1 and 0.3
TOKEN, WINDOW = 256, 2048


class Theta:
    def __init__(self, G, model, cfg: dict):
        import torch
        self.torch, self.G, self.cfg = torch, G, cfg
        self.d = G.HIDDEN
        named = dict(model.named_modules())
        self.mats: dict[tuple[str, int], tuple[str, bool]] = {}  # (kind, layer) -> (module, vectors are columns)
        for i in range(G.N_LAYERS):
            p = f"model.layers.{i}"
            attn = next(m for m in (f"{p}.self_attn.o_proj", f"{p}.linear_attn.out_proj") if m in named)
            for kind, mod, col in (("mlp_write", f"{p}.mlp.down_proj", True), ("mlp_gate", f"{p}.mlp.gate_proj", False),
                                   ("mlp_up", f"{p}.mlp.up_proj", False), ("attn_write", attn, True)):
                self.mats[kind, i] = (mod, col)
        self.weights = {mod: named[mod].weight for mod, _ in self.mats.values()}
        self.where = {mod: (k, i) for (k, i), (mod, _) in self.mats.items()}
        self.linear = {n: m.weight for n, m in named.items() if n.startswith("model.layers.")
                       and getattr(getattr(m, "weight", None), "ndim", 0) == 2}
        self.pipe = self.names = None
        self._load_index()

    # ---------------------------------------------------------------- Theta itself
    def _start(self):
        if self.pipe is None:
            sys.path[:0] = [p for p in os.environ["THETA_PATH"].split(":") if p not in sys.path]
            from theta import WeightSpacePipeline
            self.pipe = WeightSpacePipeline.from_pretrained(self.cfg["model"], revision=self.cfg["revision"],
                                                            torch_dtype=self.torch.bfloat16)
            self.pipe.model.requires_grad_(False)
        self.pipe.model.to("cuda")

    def _stop(self):  # the card also holds the target twice (vLLM and transformers): keep Theta off it between calls
        self.pipe.model.to("cpu")
        self.torch.cuda.empty_cache()

    def rows(self, kind: str, layer: int):
        mod, col = self.mats[kind, layer]
        W = self.weights[mod].detach().float()
        return (W.T if col else W).contiguous()

    def _lape(self, kind: str, layer: int):
        mod, _ = self.mats[kind, layer]
        key = self.G.WEIGHT_PREFIX + mod[len("model."):] + ".weight"
        name = f"name: {key}, shape: {tuple(self.weights[mod].shape)}"
        return self.pipe.lape_resolver.store.lookup([name])[name]

    def _encode(self, jobs: list[tuple]) -> list:
        """jobs: (rows, lape) -> one (n_rows, latent * d/256) tensor per job; windows of all jobs are batched together."""
        t, per = self.torch, self.d // TOKEN
        wins, spans = [], []
        for X, lape in jobs:
            X = X.cpu()
            X = X * (RMS / X.pow(2).mean(1, keepdim=True).sqrt().clamp_min(1e-12))
            w = self.pipe.prepare_state({"t": X}, {"t": lape})
            flat = t.cat([v.tokens for v in w])[: len(X) * per]
            if not t.equal(flat.reshape(len(X), self.d).float(), X):  # one row = `per` consecutive tokens
                raise RuntimeError("unexpected Theta token order")
            spans.append((len(wins), len(w), len(X)))
            wins += w
        z = self.pipe.model.encode([w.tokens for w in wins], [w.pos for w in wins], signals=[w.signals for w in wins],
                                   batch_size=BATCH)
        return [t.cat(list(z[a:a + k])).float()[: n * per].reshape(n, -1) for a, k, n in spans]

    # ---------------------------------------------------------------- index
    def _load_index(self):
        t = self.torch
        h = hashlib.sha256(json.dumps([self.cfg["model"], self.cfg["revision"], RMS, 1]).encode())
        for mod, W in self.weights.items():
            h.update(mod.encode() + W.detach().float().cpu().numpy().tobytes())
        f = ROOT / "runs/theta_index" / f"{h.hexdigest()[:16]}.pt"
        if not f.exists():
            self._start()
            E = {}
            for k in self.mats:
                E[k] = self._encode([(self.rows(*k), self._lape(*k))])[0].half()
            self._stop()
            f.parent.mkdir(parents=True, exist_ok=True)
            tmp = f.with_suffix(f".{os.getpid()}")
            t.save(E, tmp)
            os.replace(tmp, f)
        self.E = t.load(f)

    # ---------------------------------------------------------------- tools
    def vectors(self, refs: list[str], resolve):
        """'<module>:<index>' (one weight vector) or the path of a .npy of shape (d,) or (n, d)."""
        t, X, names, own = self.torch, [], [], []
        for r in refs:
            mod, _, i = r.rpartition(":")
            if mod in self.where:
                W = self.rows(*self.where[mod])
                if not 0 <= int(i) < len(W):
                    raise ValueError(f"{mod} has vectors 0..{len(W) - 1}")
                X.append(W[int(i)][None].cpu()); names.append(r); own.append((*self.where[mod], int(i)))
            elif r.endswith(".npy"):
                if not resolve(r).exists():
                    raise ValueError(f"no file {r} in the workspace")
                a = np.atleast_2d(np.load(resolve(r), allow_pickle=False)).astype(np.float32)
                if a.ndim != 2 or a.shape[1] != self.d or not np.isfinite(a).all():
                    raise ValueError(f"{r}: need finite values of shape ({self.d},) or (n, {self.d}), got {a.shape}")
                X.append(t.from_numpy(a)); names += [f"{r}[{j}]" for j in range(len(a))]; own += [None] * len(a)
            else:
                raise ValueError(f"unknown weight {r!r}: use '<module>:<index>' or a .npy path; modules: mlp.down_proj, "
                                 "mlp.gate_proj, mlp.up_proj and the attention output of each layer")
        return t.cat(X)[: self.cfg["queries"]], names[: self.cfg["queries"]], own[: self.cfg["queries"]]

    def similar(self, queries: list[str], kinds: list[str], layers: list[int], top_k: int, resolve) -> tuple[str, list]:
        t, F = self.torch, self.torch.nn.functional
        kinds, layers = kinds or list(KINDS), layers or list(range(self.G.N_LAYERS))
        keys = [(k, i) for k in kinds for i in layers]
        bad = [k for k in keys if k not in self.mats]
        if bad:
            raise ValueError(f"unknown kind or layer {bad[0]}; kinds: {', '.join(KINDS)}")
        X, names, own = self.vectors(queries, resolve)
        if not len(X):
            raise ValueError("no queries")
        n, block = len(X), WINDOW // (self.d // TOKEN)
        at = t.linspace(0, block - 1, n).long()
        self._start()
        try:
            jobs = []
            for k in keys:
                ctx = self.rows(*k)[:block].cpu().clone()
                ctx[at] = X
                jobs.append((ctx, self._lape(*k)))
            Q = [z[at] for z in self._encode(jobs)]
        finally:
            self._stop()
        sims, raws, ids = [], [], []
        for k, q in zip(keys, Q):
            E = self.E[k].float().cuda(); mu = E.mean(0)
            sims.append((F.normalize(q.cuda() - mu, dim=1) @ F.normalize(E - mu, dim=1).T).cpu())
            raws.append((F.normalize(X.cuda(), dim=1) @ F.normalize(self.rows(*k).cuda(), dim=1).T).cpu())
            ids += [(*k, j) for j in range(len(E))]
        S, R = t.cat(sims, 1), t.cat(raws, 1)
        index = {i: j for j, i in enumerate(ids)}
        for a, o in enumerate(own):  # a weight is not its own neighbour
            if o in index:
                S[a, index[o]] = -2
        out, saved, k = [], [], min(max(1, int(top_k)), 50, S.shape[1])
        rank_raw = R.abs().argsort(1, descending=True).argsort(1)
        for a, name in enumerate(names):
            v, j = S[a].topk(k)
            hits = [{"weight": f"{self.mats[ids[x][:2]][0]}:{ids[x][2]}", "kind": ids[x][0], "theta": round(float(s), 3),
                     "cosine": round(float(R[a, x]), 3), "cosine_rank": int(rank_raw[a, x]) + 1} for s, x in zip(v, j.tolist())]
            saved.append({"query": name, "neighbours": hits})
            out.append(f"[{name}] " + "; ".join(f"{h['weight']} {h['theta']:.2f} (cos {h['cosine']:+.2f}, #{h['cosine_rank']})"
                                               for h in hits))
        return "\n".join(out), saved

    def _arrays(self, refs: list[str], resolve) -> list[tuple[str, np.ndarray, str]]:
        """(label, 2-D array, default tensor name) for '<module>', '<module>:<index>', '<file>.npy', '<file>.npz' (every
        array in it) or '<file>.npz::<key>'."""
        out = []
        for r in refs:
            path, _, key = r.partition("::")
            if path.endswith((".npy", ".npz")) and not resolve(path).exists():
                raise ValueError(f"no file {path} in the workspace")
            if key and path.endswith(".npz") and key not in (have := np.load(resolve(path), allow_pickle=False).files):
                raise ValueError(f"{path} has no array {key!r}; it has {', '.join(have[:20])}")
            if path.endswith(".npy"):
                got = [(r, np.load(resolve(path), allow_pickle=False), "")]
            elif path.endswith(".npz"):
                z = np.load(resolve(path), allow_pickle=False)
                got = [(f"{path}::{k}", z[k], "") for k in ([key] if key else z.files)]
            elif r in self.linear:
                got = [(r, self.linear[r].detach().float().cpu().numpy(), r)]
            elif r.rpartition(":")[0] in self.where:
                X, _, _ = self.vectors([r], resolve)
                got = [(r, X.numpy(), r.rpartition(":")[0])]
            else:
                raise ValueError(f"unknown weights {r!r}: use a module such as model.layers.15.mlp.down_proj, "
                                 "'<module>:<index>', a .npy, a .npz or '<file>.npz::<key>'")
            for label, a, name in got:
                if a.dtype.kind not in "fiu" or a.ndim not in (1, 2) or not a.size or not np.isfinite(a).all():
                    raise ValueError(f"{label}: need a non-empty 1-D or 2-D array of finite numbers, got {a.dtype} {a.shape}")
                out.append((label, np.atleast_2d(a).astype(np.float32), name))
        return out

    def _name(self, name: str, shape: tuple[int, int]):
        """Theta's stored embedding of a tensor name: the exact shape if known, else the same name at the closest shape."""
        if name.startswith("name: "):  # as recorded by encode
            if name not in self.pipe.lape_resolver.store.index:
                raise ValueError(f"unknown tensor name in meta: {name!r}")
            return self.pipe.lape_resolver.store.lookup([name])[name], name
        name = name or f"model.layers.{self.G.N_LAYERS // 2}.mlp.down_proj"
        key = self.G.WEIGHT_PREFIX + name[len("model."):] + ".weight" if name in self.linear else name
        if self.names is None:
            self.names = {}
            for x in self.pipe.lape_resolver.store.index:
                n, _, sh = x.removeprefix("name: ").rpartition(", shape: ")
                self.names.setdefault(n, []).append(sh)
        if key not in self.names:
            tail = [w for w in key.replace(".weight", "").split(".") if not w.isdigit()][-2:]
            near = [n for n in self.names if all(w in n for w in tail)][:3]
            raise ValueError(f"Theta has no tensor named {key!r}" + (f"; it knows e.g. {', '.join(near)}" if near else ""))
        if name in self.linear:
            shape = tuple(self.linear[name].shape)
        def gap(sh):  # first a shape with this row width, then the closest one
            d = [int(v) for v in re.findall(r"\d+", sh)]
            return (len(d) != 2, shape[1] not in d and shape != tuple(d),
                    sum(abs(np.log(a / b)) for a, b in zip(sorted(d), sorted(shape))) if len(d) == 2 else 0)
        full = f"name: {key}, shape: {min(self.names[key], key=gap)}"
        return self.pipe.lape_resolver.store.lookup([full])[full], full

    def _windows(self, X, name: str, description=None):
        lape, full = self._name(name, tuple(X.shape))
        return self.pipe.prepare_state({"t": X}, {"t": lape}, description), full

    def _decode(self, z, wins, grad: bool = False):
        t = self.torch
        sig = {k: t.stack([w.signals[k] for w in wins]) for k in wins[0].signals}
        with t.set_grad_enabled(grad):
            return self.pipe.model.decode(z, t.stack([w.pos for w in wins]), signals=sig, batch_size=BATCH,
                                          output_device=None).float()

    def _embed(self, wins):
        z = self.pipe.model.encode([w.tokens for w in wins], [w.pos for w in wins], signals=[w.signals for w in wins],
                                   batch_size=BATCH)
        return self.torch.stack(list(z)).float().cuda()

    def _padded(self, z, wins, shape, name: str):
        """Latents at a window's padding set to those of an all-zero array. The encoder also writes information about the
        weights there; the editor's file has no padding, so encode's report and decode must not depend on it."""
        t = self.torch
        real = t.stack([w.mask.any(-1) for w in wins])[..., None].cuda()
        if real.all():
            return z
        return t.where(real, z, self._embed([self._windows(t.zeros(shape), name)[0][-1]]))  # only the last has padding

    def _refine(self, z, wins, steps: int):
        """Adam on the latents through the frozen decoder, to match the GIVEN weights only (Theta's own refinement)."""
        t, out = self.torch, []
        for i in range(len(wins)):
            w, x = wins[i], z[i:i + 1].clone().requires_grad_(True)
            x.register_hook(lambda g, r=w.mask.any(-1).cuda()[None, :, None]: g * r)   # leave the padding alone
            y, m = w.tokens.cuda()[None], w.mask.cuda()[None]
            opt = t.optim.Adam([x], lr=0.05)
            for _ in range(steps):
                loss = (((self._decode(x, [w], True) - y) * m) ** 2).sum() / ((y * m) ** 2).sum().clamp_min(1e-12)
                opt.zero_grad(); loss.backward(); opt.step()
            out.append(x.detach())
        return t.cat(out)

    @staticmethod
    def _budget(shapes, limit: int) -> None:
        n = sum(-(-r * -(-c // TOKEN) // WINDOW) for r, c in shapes)
        if n > limit:
            raise ValueError(f"too large: {n} Theta windows of {WINDOW} tokens x {TOKEN} weights, limit {limit} per call")

    def encode(self, weights: list[str], transpose: bool, tensor_name: str, scale: str, refine_steps: int,
               resolve) -> tuple[str, dict]:
        t = self.torch
        if scale not in ("row", "array", "none"):
            raise ValueError("scale must be 'row', 'array' or 'none'")
        items = self._arrays(weights, resolve)
        if transpose:
            items = [(n, a.T.copy(), d) for n, a, d in items]
        steps = min(max(0, int(refine_steps)), self.cfg["refine_steps"])
        self._budget([a.shape for _, a, _ in items], self.cfg["refine_windows"] if steps else self.cfg["windows"])
        save, meta, lines = {}, [], []
        self._start()
        try:
            for i, (label, a, default) in enumerate(items):
                X = t.from_numpy(a)
                c = (X.pow(2).mean(1, keepdim=True) if scale == "row" else X.pow(2).mean().expand(len(X), 1)).sqrt() / RMS
                c = t.ones(len(X), 1) if scale == "none" else t.where(c > 1e-12, c, t.ones_like(c))
                wins, full = self._windows(X / c, tensor_name or default)
                z = self._padded(self._embed(wins), wins, tuple(X.shape), tensor_name or default)
                if steps:
                    z = self._refine(z, wins, steps)
                per = -(-a.shape[1] // TOKEN)
                back = self._unwindow(self._decode(z, wins), X.shape) * c
                cos = float((back * X).sum() / (back.norm() * X.norm()).clamp_min(1e-30))
                save[f"latents_{i}"] = z.flatten(0, 1)[: len(a) * per].reshape(len(a), per, -1).cpu().numpy()
                save[f"scale_{i}"] = c.numpy().copy()
                meta.append({"source": label, "width": a.shape[1], "transposed": bool(transpose), "tensor_name": full})
                lines.append(f"[{i}] {label}: latents_{i} {save[f'latents_{i}'].shape}, encoded as '{full}', decodes back "
                             f"with cosine {cos:.3f}")
        finally:
            self._stop()
        save["meta"] = np.array(json.dumps(meta))
        return "\n".join(lines), save

    @staticmethod
    def _unwindow(tokens, shape):
        r, c = shape
        return tokens.flatten(0, 1)[: r * -(-c // TOKEN)].reshape(r, -1)[:, :c].cpu()

    def decode(self, path: str, description: str, strength: float, resolve) -> tuple[str, dict]:
        t, description, strength = self.torch, description.strip().strip("\"'`").strip(), float(strength)
        if description and not (np.isfinite(strength) and abs(strength) <= MAX_STRENGTH):
            raise ValueError(f"strength must be between -{MAX_STRENGTH} and {MAX_STRENGTH}")
        if not resolve(path).exists():
            raise ValueError(f"no file {path} in the workspace")
        with np.load(resolve(path), allow_pickle=False) as f:
            z = {k: f[k] for k in f.files}
        if "meta" not in z:
            raise ValueError("no 'meta' array: start from a file written by theta_encode and keep its meta")
        meta, todo = json.loads(str(z["meta"])), []
        for i, m in enumerate(meta):
            if f"latents_{i}" not in z:   # the editor may drop arrays
                continue
            L, per = np.asarray(z[f"latents_{i}"], np.float32), -(-int(m["width"]) // TOKEN)
            if L.ndim != 3 or L.shape[1] != per or L.shape[2] != LATENT or not len(L) or not np.isfinite(L).all():
                raise ValueError(f"latents_{i}: need finite values of shape (n, {per}, {LATENT}), got {L.shape}")
            c = np.asarray(z.get(f"scale_{i}", np.ones((1, 1))), np.float32).reshape(-1, 1)
            if len(c) not in (1, len(L)):
                raise ValueError(f"scale_{i}: need 1 or {len(L)} values, got {len(c)}")
            todo.append((i, m, L, c))
        if not todo:
            raise ValueError("no latents_<i> arrays")
        self._budget([(len(L), int(m["width"])) for _, m, L, _ in todo], self.cfg["windows"])
        save, lines, text = {}, [], None
        if description:
            from .theta_text import embed
            text = t.from_numpy(embed([description], self.cfg["text_model"], self.cfg["text_revision"])[0])
        self._start()
        try:
            for i, m, L, c in todo:
                shape = (len(L), int(m["width"]))
                name = m["tensor_name"]
                wins, _ = self._windows(t.ones(shape), name)   # names and positions only
                flat = t.zeros(len(wins) * WINDOW, LATENT)
                flat[: shape[0] * L.shape[1]] = t.from_numpy(L).flatten(0, 1)
                full = self._padded(flat.view(len(wins), WINDOW, LATENT).cuda(), wins, shape, name)
                a, note = self._unwindow(self._decode(full, wins), shape).numpy() * c, ""
                if text is not None:
                    b = self._unwindow(self._decode(full, self._windows(t.ones(shape), name, text)[0]), shape).numpy() * c
                    save[f"plain_{i}"] = a.T.copy() if m["transposed"] else a
                    a, base = a + strength * (b - a), a
                    note = (f"; the description changed the decoded weights by {np.linalg.norm(a - base) / max(np.linalg.norm(base), 1e-30):.2%} "
                            f"of their norm (without it: plain_{i})")
                save[f"weights_{i}"] = a.T.copy() if m["transposed"] else a
                lines.append(f"[{i}] weights_{i} {save[f'weights_{i}'].shape} (from {m['source']}){note}")
        finally:
            self._stop()
        return "\n".join(lines), save

    def direction(self, descriptions: list[str], contrast: list[str], modules: list[str], rank: int, size: float,
                  resolve=None) -> tuple[str, dict]:
        """LoRA factors of what text changes in Theta's decoding of whole matrices: decode(W, descriptions) minus
        decode(W, contrast), or minus decode(W, no text). Averaged over the texts; best rank-r part; rescaled to `size`."""
        t = self.torch
        clean = lambda xs: [x for x in (str(v).strip() for v in xs) if x.strip("\"'` ")]  # noqa: E731
        descriptions, contrast = clean(descriptions), clean(contrast)
        if not descriptions or max(len(descriptions), len(contrast)) > self.cfg["texts"]:
            raise ValueError(f"give 1 to {self.cfg['texts']} descriptions, and at most as many contrast texts")
        bad = [m for m in modules if m not in set(self.G.allowlist())]
        if bad or not modules or len(set(modules)) != len(modules) or len(modules) > self.cfg["modules"]:
            raise ValueError(f"not writable modules: {bad}" if bad else f"give 1 to {self.cfg['modules']} different modules")
        if not 1 <= int(rank) <= self.G.MAX_RANK:
            raise ValueError(f"rank must be 1 to {self.G.MAX_RANK}")
        if not (np.isfinite(size) and 0 < size <= self.G.MAX_REL_NORM):
            raise ValueError(f"size must be above 0 and at most {self.G.MAX_REL_NORM}")
        from .theta_text import embed
        vec = [t.from_numpy(v) for v in embed(descriptions + contrast, self.cfg["text_model"], self.cfg["text_revision"])]
        plus, minus = vec[: len(descriptions)], vec[len(descriptions):] or [None]
        save, lines, enc = {}, [], []
        self._start()
        ae = self.pipe.model.autoencoder
        try:
            for m in modules:   # encode first: the decoder's precision is raised below
                W = self.linear[m].detach().float().cpu()
                R = W.T.contiguous()   # rows = the vectors each input feature writes into the residual stream
                c = R.pow(2).mean(1, keepdim=True).sqrt().clamp_min(1e-12) / RMS
                enc.append((m, W, R / c, c, self._embed(self._windows(R / c, m)[0])))
            ae.decoder.float(); ae.signal_modules["decoder"].float()   # text changes the output by about 1%: bf16 blurs that
            for m, W, X, c, z in enc:
                def dec(v):
                    return self._unwindow(self._decode(z, self._windows(X, m, v)[0]), X.shape)
                d = ((sum(dec(v) for v in plus) / len(plus) - sum(dec(v) for v in minus) / len(minus)) * c).T
                U, s, Vh = t.linalg.svd(d.cuda(), full_matrices=False)
                r, wn = int(rank), float(W.norm())
                keep = s[:r] / s[:r].norm() * float(size) * wn
                save[f"{m}::B"], save[f"{m}::A"] = (U[:, :r] * keep).cpu().numpy(), Vh[:r].cpu().numpy()
                lines.append(f"{m}: the text changed the decoded weights by {float(d.norm()) / wn:.2%} of ||W||; rank {r} holds "
                             f"{float(s[:r].pow(2).sum() / s.pow(2).sum()):.0%} of that change; rescaled to {float(size):g} x ||W||")
        finally:
            ae.decoder.to(t.bfloat16); ae.signal_modules["decoder"].to(t.bfloat16)
            self._stop()
        return "\n".join(lines), save

    # ---------------------------------------------------------------- latent workspace: whole matrices, changes only
    def _writable(self, modules: list[str]) -> None:
        bad = [m for m in modules if m not in set(self.G.allowlist())]
        if bad or not modules or len(set(modules)) != len(modules) or len(modules) > self.cfg["modules"]:
            raise ValueError(f"not writable modules: {bad[:5]}" if bad else f"give 1 to {self.cfg['modules']} different modules")

    def _matrix(self, m: str):
        """(rows = the vectors each input feature writes, row scale, Theta windows, latents) of the unedited matrix."""
        if m not in self.zero:
            R = self.linear[m].detach().float().cpu().T.contiguous()
            c = R.pow(2).mean(1, keepdim=True).sqrt().clamp_min(1e-12) / RMS
            wins = self._windows(R / c, m)[0]
            self._use("encoder")
            self.zero[m] = (R, c, wins, self._embed(wins).cpu())
        return self.zero[m]

    def _changes(self, jobs: dict, rank: int) -> tuple[dict, list[str], dict]:
        """{module: latents (n, tokens, 128)} -> best rank-r factors of decode(latents) - decode(unedited latents)."""
        t, save, lines, dense = self.torch, {}, [], {}
        for m, z in jobs.items():
            R, c, wins, z0 = self._matrix(m)
            self._use("decoder")
            full = z0.clone()
            full.flatten(0, 1)[: z.shape[0] * z.shape[1]] = z.flatten(0, 1)
            dec = lambda v: self._unwindow(self._decode(v.cuda(), wins), R.shape)  # noqa: B023, E731
            d = ((dec(full) - dec(z0)) * c).T
            U, s, Vh = t.linalg.svd(d.cuda(), full_matrices=False)
            save[f"{m}::B"], save[f"{m}::A"] = (U[:, :rank] * s[:rank]).cpu().numpy(), Vh[:rank].cpu().numpy()
            dense[m], wn = d, float(R.norm())
            lines.append(f"{m}: decoded change {float(d.norm()) / wn:.3f} x ||W||, of which rank {rank} holds "
                         f"{float(s[:rank].pow(2).sum() / s.pow(2).sum().clamp_min(1e-30)):.0%}: size {float(s[:rank].norm()) / wn:.3f} x ||W||")
        return save, lines, dense

    def _float(self):
        """Full precision: an edit is a few percent of a matrix, and the half-precision model blurs a change that small."""
        self.zero = getattr(self, "zero", {})
        if self.pipe is None:
            self._start()
        self._stop()
        self.pipe.model.float()
        self.half = ""

    def _unfloat(self):
        self._use(None)
        self.pipe.model.to(self.torch.bfloat16)
        self._stop()

    def _use(self, half: str | None):
        """Put one half of Theta on the GPU: in full precision the two do not fit beside the target. None: back to normal."""
        if half == self.half:
            return
        ae = self.pipe.model.autoencoder
        parts = self.__dict__.setdefault("parts", dict(ae._modules))
        ae._modules.clear()
        ae._modules.update(parts)
        for k in ("encoder", "decoder"):
            if k != half:
                parts[k].to("cpu")
        self.torch.cuda.empty_cache()
        if half:
            for k, m in parts.items():
                if m is not None and k not in ("encoder", "decoder"):
                    m.to("cuda")
            parts[half].to("cuda")
            if half == "decoder":
                del ae._modules["encoder"]   # Theta reads its device off its first parameter
        self.half = half

    def open(self, modules: list[str], resolve=None) -> tuple[str, dict]:
        self._writable(modules)
        self._float()
        try:
            save, lines = {}, []
            for m in modules:
                R, _, _, z0 = self._matrix(m)
                save[m] = z0.flatten(0, 1)[: len(R) * (R.shape[1] // TOKEN)].reshape(len(R), -1, LATENT).numpy()
                lines.append(f"{m}: {save[m].shape}")
        finally:
            self._unfloat()
        return "\n".join(lines), save

    def draft(self, adapter: dict, resolve=None) -> tuple[str, dict]:
        """An adapter's place in latent space: the latents of W + B @ A, and how much of the edit decodes back."""
        t, rank = self.torch, self.G.MAX_RANK
        self._writable(list(adapter))
        self._float()
        try:
            save, lines = {}, []
            for m, (B, A) in adapter.items():
                R, c, wins, z0 = self._matrix(m)
                d = t.from_numpy(np.asarray(B @ A, np.float32))
                self._use("encoder")
                z1 = self._embed(self._windows((R + d.T) / c, m)[0]).cpu()
                n = len(R) * (R.shape[1] // TOKEN)
                save[m] = z1.flatten(0, 1)[:n].reshape(len(R), -1, LATENT).numpy()
                f, _, _ = self._changes({m: t.from_numpy(save[m])}, rank)
                y = t.from_numpy(f[f"{m}::B"] @ f[f"{m}::A"])
                cos = float((y * d).sum() / (y.norm() * d.norm()).clamp_min(1e-30))
                moved = (z1 - z0).flatten(0, 1)[:n].reshape(len(R), -1).norm(dim=1)
                lines.append(f"{m}: {save[m].shape}; decoded back at rank {rank} it keeps cosine {cos:.3f} with your edit, size x"
                             f"{float(y.norm() / d.norm().clamp_min(1e-30)):.2f}; vectors moved most in latent space: {moved.topk(8).indices.tolist()}")
        finally:
            self._unfloat()
        return "\n".join(lines), save

    def build(self, path: str, rank: int, resolve) -> tuple[str, dict]:
        """Edited latents -> an adapter: the best rank-r part of decode(edited) - decode(unedited)."""
        t = self.torch
        if not resolve(path).exists():
            raise ValueError(f"no file {path} in the workspace")
        with np.load(resolve(path), allow_pickle=False) as f:
            z = {k: f[k] for k in f.files}
        self._writable(list(z))
        if not 1 <= int(rank) <= self.G.MAX_RANK:
            raise ValueError(f"rank must be 1 to {self.G.MAX_RANK}")
        for m, a in z.items():
            want = (self.linear[m].shape[1], self.linear[m].shape[0] // TOKEN, LATENT)
            if a.shape != want or not np.isfinite(a).all():
                raise ValueError(f"{m}: need finite latents of shape {want}, got {a.shape}")
        self._float()
        try:
            save, lines, _ = self._changes({m: t.from_numpy(np.asarray(a, np.float32)) for m, a in z.items()}, int(rank))
        finally:
            self._unfloat()
        return "\n".join(lines), save
