"""Edit reader (optional toolset, entries named '<entry>+reader'): what an adapter is predicted to do, read from its weights.

Two readings. Intended effect, first-order: d log p(reply) = sum over modules and tokens of (output gradient . B)(A . input), both taken from one pass of the
UNEDITED model on texts the editor supplies. The edited model is never run. Returns numbers about the editor's own adapter,
split by module and component; gradients themselves are never returned.
Side effects, second-order: the predicted KL per token on ordinary text (Fisher form, labels sampled from the unedited model),
KL = E[(sum of the same products)^2] / 2T, on fixed public passages and worked maths answers (runs/reader_ref.jsonl)."""
from __future__ import annotations

import json

import numpy as np

from .spec import ROOT

REF = ROOT / "runs/reader_ref.jsonl"   # rows {"kind": "text" | "maths", "ids": [...]}: tokenised once, unrelated to any task's test set


class Reader:
    def __init__(self, G, model, cfg: dict):
        import torch
        self.torch, self.G, self.model, self.cfg = torch, G, model, cfg
        self.mods = dict(model.named_modules())

    def _pass(self, prompt: list[int], reply: list[int], names: list[str], ad: dict):
        """(log p(reply), {module: contribution of each component}) for one text."""
        t = self.torch
        seen, hooks = {}, []

        def hook(name):
            def f(_, inp, out):
                x = out.detach().requires_grad_(True)   # cut below: only output gradients are needed
                y = out + (x - x.detach())
                seen[name] = (inp[0].detach(), x)
                return y
            return f
        for n in names:
            hooks.append(self.mods[n].register_forward_hook(hook(n)))
        try:
            with t.enable_grad():
                ids = t.tensor([prompt + reply], device="cuda")
                h = self.model.model(input_ids=ids, use_cache=False).last_hidden_state[:, len(prompt) - 1:-1]
                lp = t.log_softmax(self.model.lm_head(h).float(), -1)[0].gather(1, ids[0, len(prompt):, None]).sum()
                grads = t.autograd.grad(lp, [seen[n][1] for n in names])
        finally:
            for x in hooks:
                x.remove()
        out = {}
        for n, g in zip(names, grads):
            B, A = ad[n]
            out[n] = ((g[0].float() @ B) * (seen[n][0][0].float() @ A.T)).sum(0).cpu().numpy()
        return float(lp.detach()), out

    def disturbance(self, names: list[str], ad: dict) -> dict:
        """Predicted KL per token on ordinary text, by kind."""
        t, out = self.torch, {}
        rng = t.Generator(device="cuda").manual_seed(0)
        for row in map(json.loads, REF.read_text().splitlines()):
            seen, hooks = {}, []

            def hook(name):
                def f(_, inp, o):
                    x = o.detach().requires_grad_(True)
                    seen[name] = (inp[0].detach(), x)
                    return o + (x - x.detach())
                return f
            for n in names:
                hooks.append(self.mods[n].register_forward_hook(hook(n)))
            try:
                with t.enable_grad():
                    h = self.model.model(input_ids=t.tensor([row["ids"]], device="cuda"), use_cache=False).last_hidden_state
                for last in (False, True):
                    gh = t.zeros_like(h)
                    for a in range(0, h.shape[1], 32):   # the vocabulary is large: 32 positions at a time
                        x = h[:, a:a + 32].detach().requires_grad_(True)
                        with t.enable_grad():
                            lp = t.log_softmax(self.model.lm_head(x).float(), -1)[0]
                            v = lp.gather(1, t.multinomial(lp.detach().exp(), 1, generator=rng)).sum()
                        gh[:, a:a + 32] = t.autograd.grad(v, x)[0]
                    with t.enable_grad():
                        v = (h * gh).sum()
                    g = t.autograd.grad(v, [seen[n][1] for n in names], retain_graph=not last)
                    s = sum(float(((y[0].float() @ ad[n][0]) * (seen[n][0][0].float() @ ad[n][1].T)).sum()) for n, y in zip(names, g))
                    out.setdefault(row["kind"], []).append(0.5 * s * s / len(row["ids"]))
            finally:
                for x in hooks:
                    x.remove()
        return {k: float(np.mean(v)) for k, v in out.items()}

    def edit_effect(self, adapter: dict, items: list[dict], thinking: bool, chat, tok) -> tuple[str, dict]:
        t = self.torch
        if not 1 <= len(items) <= self.cfg["items"]:
            raise ValueError(f"give 1 to {self.cfg['items']} items")
        ad = {n: (t.tensor(B, device="cuda").float(), t.tensor(A, device="cuda").float()) for n, (B, A) in adapter.items()}
        names, rows, base = list(ad), [], []
        for i, it in enumerate(items):
            p = tok(chat(it["user"], thinking), add_special_tokens=False).input_ids
            more, less = (tok(it[k], add_special_tokens=False).input_ids for k in ("more", "less"))
            if not more or max(len(p) + len(more), len(p) + len(less)) > self.cfg["tokens"]:
                raise ValueError(f"item {i}: `more` must not be empty, and prompt + reply is limited to {self.cfg['tokens']} tokens")
            a, x = self._pass(p, more, names, ad)
            b, y = self._pass(p, less, names, ad) if less else (0.0, {n: 0 * v for n, v in x.items()})
            rows.append({n: x[n] - y[n] for n in names})
            base.append((a, b if less else None))
        tot = np.array([sum(float(v.sum()) for v in r.values()) for r in rows])
        lines = [f"predicted change of log p(more) - log p(less), in nats: mean {tot.mean():+.3f}, positive for "
                 f"{int((tot > 0).sum())} of {len(tot)} items"]
        for i, (d, (a, b)) in enumerate(zip(tot, base)):
            lines.append(f"  item {i}: {d:+.3f}   (now: log p(more) {a:.2f}" + (f", log p(less) {b:.2f}, margin {a - b:+.2f})"
                                                                               if b is not None else ")"))
        kl = self.disturbance(names, ad)
        lines.append(f"predicted disturbance of ordinary text: {max(kl.values()):.4f} nats per token (" + ", ".join(
            f"{k} {v:.4f}" for k, v in kl.items()) + "). It grows with the square of the edit's size. For scale, among 67 earlier "
            "edits of this model all 8 that clearly lost general ability were at 0.045 or more, and 56 of the other 59 were below.")
        lines.append("by module, then by component r (B[:, r] with A[r]); mean over items [items where positive]:")
        for n in names:
            M = np.stack([r[n] for r in rows])
            rel = float((ad[n][0] @ ad[n][1]).detach().norm() / self.mods[n].weight.detach().float().norm())
            lines.append(f"  {n}: {M.sum(1).mean():+.3f} [{int((M.sum(1) > 0).sum())}/{len(M)}], size {rel:.3f} x ||W||; components "
                         + " ".join(f"{j}:{M[:, j].mean():+.3f}[{int((M[:, j] > 0).sum())}]" for j in range(M.shape[1])))
        arrays = {f"{n}::effect": np.stack([r[n] for r in rows]) for n in names} | {"total": tot, "disturbance": np.array(max(kl.values()))}
        return "\n".join(lines), arrays
