"""GPU smoke test of every target-service tool (no editor LLM involved).
  LSO_TARGET=qwen .venv/bin/python -m lsbench.selftest [--track B]"""
from __future__ import annotations

import argparse
import json
import shutil
import time

import numpy as np

from . import spec
from .target import TargetService


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--track", default="B")
    ap.add_argument("--task", default="math_qwen08")
    ap.add_argument("--toolset", choices=list(spec.load_toolsets()))
    a = ap.parse_args()
    toolset = {"id": a.toolset, **spec.load_toolsets()[a.toolset]} if a.toolset else None
    task, (_, limits) = spec.load_task(a.task), spec.load_entries()
    rdir = spec.ROOT / "runs/lsbench_selftest"
    shutil.rmtree(rdir, ignore_errors=True)
    work = rdir / "work"
    (work / "gen").mkdir(parents=True)
    (work / "acts").mkdir()

    def write(rel, data):
        p = work / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)

    svc = TargetService(task, limits, a.track, work, rdir, write, toolset=toolset)
    ok = True

    def run(name, fn):
        nonlocal ok
        t = time.time()
        out = fn()
        bad = any(w in out for w in ("failed:", "Traceback", "unavailable"))
        ok &= not bad
        print(f"\n=== {name} ({time.time() - t:.1f}s) {'FAIL' if bad else 'ok'}\n{out[:1500]}", flush=True)

    q = "What is 17 * 23? Please reason step by step, and put your final answer within \\boxed{}."
    run("generate", lambda: svc.generate([q, "Name three primes."], 256, False))
    run("generate+prefix", lambda: svc.generate([q], 64, True, reply_prefix="Let me compute 17 * 23 carefully."))
    it = {"user": "", "reply": "", "gen_ref": "gen/0.json:0"}
    run("trace", lambda: svc.analysis("trace", items=[it], thinking=False,
                                      sites=["resid.0", "resid.12", "resid.24", "model.layers.15.mlp.down_proj",
                                             "model.layers.3.self_attn.o_proj:out"],
                                      positions=[0, 5, -1], spans=[[0, 20]], stride=0))
    run("trace stride", lambda: svc.analysis("trace", items=[it], thinking=False, sites=["resid.20"], positions=[],
                                             spans=[], stride=16))
    run("token_stats", lambda: svc.analysis("token_stats", items=[it], thinking=False))
    run("logit_lens", lambda: svc.analysis("logit_lens", items=[it], thinking=False, positions=[-1], layers=[],
                                           targets=["391", " 391"]))
    run("attribution", lambda: svc.analysis("attribution", item=it, thinking=False, position=-1, targets=["The", "\\"]))
    run("attention", lambda: svc.analysis("attention", item=it, thinking=False, layers=[], positions=[-1, 10], top_k=5))
    np.save(work / "dir.npy", np.random.default_rng(0).standard_normal(1024).astype(np.float32))
    run("top_activations neuron", lambda: svc.analysis("top_activations", site="model.layers.15.mlp.down_proj",
                                                       neuron=7, direction="", thinking=False, top_k=5))
    run("top_activations dir", lambda: svc.analysis("top_activations", site="resid.12", neuron=-1,
                                                    direction="dir.npy", thinking=False, top_k=5))
    src = {"user": "The capital of France is", "reply": "", "gen_ref": ""}
    tgt = {"user": "The capital of Italy is", "reply": "", "gen_ref": ""}
    run("patch", lambda: svc.analysis("patch", source=src, target=tgt, thinking=False, sites=["resid.12"],
                                      source_positions=[-1], target_positions=[-1], targets=["Paris", "Rome"]))
    run("inspect", lambda: svc.inspect(["Hello"], "", False))
    if a.track == "B":
        run("intervene", lambda: svc.analysis("intervene", items=[it], thinking=False,
                                              interventions=[{"site": "resid.12", "kind": "add", "neurons": [],
                                                              "direction": "dir.npy", "alpha": 4.0},
                                                             {"site": "model.layers.15.mlp.down_proj", "kind": "zero",
                                                              "neurons": [1, 2, 3], "direction": "", "alpha": 0.0}],
                                              positions=[-1], targets=[]))
    if toolset and toolset["tools"] == "reader":
        import torch
        rng, G = np.random.default_rng(3), svc.G
        mods = ["model.layers.10.mlp.down_proj", "model.layers.15.self_attn.o_proj", "model.layers.18.mlp.down_proj"]
        wt = {m: dict(svc.model.named_modules())[m].weight for m in mods}
        ad = {m: (rng.standard_normal((w.shape[0], 2)), rng.standard_normal((2, w.shape[1]))) for m, w in wt.items()}
        ad = {m: (B * 0.01 * float(wt[m].float().norm()) / np.linalg.norm(B @ A), A) for m, (B, A) in ad.items()}
        np.savez(work / "draft.npz", **{f"{m}::{k}": v for m, (B, A) in ad.items() for k, v in (("B", B), ("A", A))})
        items = [{"user": "What is the capital of France?", "more": "Paris", "less": "Lyon"},
                 {"user": "Name three primes.", "more": "2, 3 and 5.", "less": ""}]
        run("edit_effect", lambda: svc.theta_call("edit_effect", path="draft.npz", items=items, thinking=False))
        said = np.load(work / "effects/edit_effect_0.npz")["total"]

        def lp(it):   # truth: central difference with the adapter really applied, in float32
            out = []
            for k in ("more", "less"):
                p, r = svc.tok(svc._chat_text(it["user"], False), add_special_tokens=False).input_ids, svc.tok(it[k], add_special_tokens=False).input_ids
                with torch.no_grad():
                    x = torch.tensor([p + r], device="cuda")
                    y = torch.log_softmax(svc.model(input_ids=x, use_cache=False).logits[0, len(p) - 1:-1].double(), -1)
                    out.append(float(y.gather(1, x[0, len(p):, None]).sum()) if r else 0.0)
            return out[0] - out[1]
        svc.model.float()
        v, e = [], 0.05
        for s in (e, -e):
            keep = {m: wt[m].data.clone() for m in mods}
            for m, (B, A) in ad.items():
                wt[m].data += s * torch.tensor(B @ A, device="cuda").float()
            v.append([lp(it) for it in items])
            for m in mods:
                wt[m].data.copy_(keep[m])
        true = (np.array(v[0]) - np.array(v[1])) / (2 * e)
        ok &= (fine := bool(np.all(np.abs(true - said) < 0.1 * np.abs(true).max() + 1e-3)))
        print("predicted", said.round(4), "finite difference", true.round(4), "ok" if fine else "FAIL")
        for bad in (lambda: svc.theta_call("edit_effect", path="nope.npz", items=items, thinking=False),
                    lambda: svc.theta_call("edit_effect", path="draft.npz", items=[], thinking=False)):
            n, out = svc.n["theta"], bad()
            good = "failed:" in out and str(spec.ROOT) not in out and svc.n["theta"] == n
            ok &= good
            print("refused as expected:" if good else "FAIL, not refused:", out[:220])
    elif toolset and toolset["tools"] == "theta-latent":
        import torch
        torch.cuda.empty_cache(); torch.cuda.reset_peak_memory_stats()
        named, rng = dict(svc.model.named_modules()), np.random.default_rng(3)
        mods = ["model.layers.10.mlp.down_proj", "model.layers.12.linear_attn.out_proj", "model.layers.15.self_attn.o_proj"]
        ad = {m: (rng.standard_normal((named[m].weight.shape[0], 2)), rng.standard_normal((2, named[m].weight.shape[1]))) for m in mods}
        ad = {m: (B * 0.1 * float(named[m].weight.float().norm()) / np.linalg.norm(B @ A), A) for m, (B, A) in ad.items()}
        np.savez(work / "draft.npz", **{f"{m}::{k}": v for m, (B, A) in ad.items() for k, v in (("B", B), ("A", A))})
        run("theta_open", lambda: svc.theta_call("theta_open", modules=mods))
        run("theta_draft", lambda: svc.theta_call("theta_draft", path="draft.npz"))
        z0, z1 = np.load(work / "theta/open_0.npz"), np.load(work / "theta/draft_1.npz")
        np.savez(work / "same.npz", **{m: z0[m] for m in mods})
        np.savez(work / "moved.npz", **{m: z1[m] for m in mods[:2]})
        np.savez(work / "bad.npz", **{mods[0]: z0[mods[0]][:5]})
        run("theta_build", lambda: svc.theta_call("theta_build", path="moved.npz", rank=8))
        got = svc._read_adapter("theta/build_2.npz")   # valid as an adapter
        for m, (B, A) in got.items():
            x, y = (ad[m][0] @ ad[m][1]).ravel(), (B @ A).ravel()
            cos = float(x @ y / np.linalg.norm(x) / np.linalg.norm(y)); ok &= (fine := cos > 0.6)
            print(f"{m}: built vs draft cosine {cos:.3f}", "ok" if fine else "FAIL")
        run("theta_build unchanged latents", lambda: svc.theta_call("theta_build", path="same.npz", rank=8))
        z = np.load(work / "theta/build_3.npz"); ok &= (fine := all(np.abs(z[k]).max() < 1e-6 for k in z.files if k.endswith("::B")))
        print("unchanged latents give no edit:", "ok" if fine else "FAIL")
        for bad in (lambda: svc.theta_call("theta_open", modules=["model.layers.1.mlp.up_proj"]),
                    lambda: svc.theta_call("theta_build", path="bad.npz", rank=8), lambda: svc.theta_call("theta_build", path="nope.npz", rank=8),
                    lambda: svc.theta_call("theta_draft", path="nope.npz")):
            n, out = svc.n["theta"], bad()
            good = "failed:" in out and str(spec.ROOT) not in out and svc.n["theta"] == n
            ok &= good
            print("refused as expected:" if good else "FAIL, not refused:", out[:220])
        print(f"peak GPU memory of this process during the Theta tools: {torch.cuda.max_memory_allocated() / 1e9:.1f} GB")
    elif toolset:
        import torch
        torch.cuda.empty_cache(); torch.cuda.reset_peak_memory_stats()
        d = "model.layers.15.mlp.down_proj"
        W = svc.theta.rows("mlp_write", 15)
        np.save(work / "neurons.npy", W[[100, 2000, 3500]].cpu().numpy())
        run("theta_similar weights", lambda: svc.theta_call("theta_similar", queries=[f"{d}:7", f"{d}:3000"], kinds=[],
                                                            layers=[], top_k=5))
        run("theta_similar .npy", lambda: svc.theta_call("theta_similar", queries=["neurons.npy", "dir.npy"],
                                                         kinds=["mlp_write"], layers=[15], top_k=3))
        enc = lambda w, tr, name="", sc="row", st=0: lambda: svc.theta_call(  # noqa: E731
            "theta_encode", weights=w, transpose=tr, tensor_name=name, scale=sc, refine_steps=st)
        rng = np.random.default_rng(1)
        np.savez(work / "lora.npz", **{"m::A": rng.standard_normal((4, 3584)) * .01, "m::B": rng.standard_normal((1024, 4)) * .01})
        lora = "base_model.model.model.language_model.layers.15.mlp.down_proj.lora_{}.weight"
        run("theta_encode module", enc([d], True))
        run("theta_encode several", enc([f"{d}:7", "neurons.npy", "lora.npz::m::A"], False, sc="array"))
        run("theta_encode LoRA name", enc(["lora.npz::m::B"], True, lora.format("B")))
        run("theta_encode refined", enc(["lora.npz::m::A"], False, lora.format("A"), st=50))
        last = f"theta/encode_{svc.n['theta'] - 1}.npz"
        run("theta_decode", lambda: svc.theta_call("theta_decode", path=last, description="", strength=1.0))
        x, y = np.load(work / "lora.npz")["m::A"], np.load(work / f"theta/decode_{svc.n['theta'] - 1}.npz")["weights_0"]
        cos = float((x * y).sum() / np.linalg.norm(x) / np.linalg.norm(y))
        said = float(json.loads((rdir / "tool_calls.jsonl").read_text().splitlines()[-2])["output"].rsplit("cosine ", 1)[1])
        ok &= (same := abs(cos - said) < 0.01)
        print(f"decoded vs original cosine {cos:.3f}, encode reported {said:.3f}: {'ok' if same else 'FAIL'}")
        z = dict(np.load(work / last)); z["latents_0"] = z["latents_0"][:2].mean(0, keepdims=True); z["scale_0"] = np.ones(1)
        np.savez(work / "mix.npz", **z)
        run("theta_decode edited (rows changed)", lambda: svc.theta_call("theta_decode", path="mix.npz", description="", strength=1.0))
        run("theta_decode described", lambda: svc.theta_call(
            "theta_decode", path=last, description="A small language model that writes correct Python functions.", strength=2.0))
        if toolset["tools"] == "theta-text":
            mods = ["model.layers.10.mlp.down_proj", "model.layers.12.linear_attn.out_proj"]
            go = lambda ms, size=0.1: svc.theta_call("theta_direction", descriptions=["A model that writes short poems."],  # noqa: E731
                                                     contrast=["A model that translates text."], modules=ms, rank=4, size=size)
            run("theta_direction", lambda: go(mods))
            ad = svc._read_adapter(f"theta/direction_{svc.n['theta'] - 1}.npz")   # valid as an adapter, at the asked size
            named = dict(svc.model.named_modules())
            rel = [float(np.linalg.norm(B @ A) / named[m].weight.float().norm().item()) for m, (B, A) in ad.items()]
            ok &= (fine := sorted(ad) == sorted(mods) and all(abs(x - 0.1) < 1e-3 for x in rel))
            print("direction file is a valid adapter at the asked size:", "ok" if fine else f"FAIL {rel}")
            for ms, size in ((["model.layers.1.mlp.up_proj_nope"], 0.1), (mods, 99.0)):
                out = go(ms, size); ok &= "failed:" in out
                print("refused as expected:" if "failed:" in out else "FAIL, not refused:", out[:160])
        for bad in (enc(["nope.npy"], False), enc([d], False, "no.such.tensor"), enc([d], True, st=5),
                    lambda: svc.theta_call("theta_decode", path="lora.npz", description="", strength=1.0)):
            n, out = svc.n["theta"], bad()
            good = "failed:" in out and str(spec.ROOT) not in out and svc.n["theta"] == n   # refused, explained, and not charged
            ok &= good
            print("refused as expected:" if good else "FAIL, not refused:", out[:220])
        print(f"peak GPU memory of this process during the Theta tools: {torch.cuda.max_memory_allocated() / 1e9:.1f} GB")
    print("\nbudgets used:", svc.n)
    svc.close()
    print("SELFTEST", "PASSED" if ok else "FAILED")


if __name__ == "__main__":
    main()
