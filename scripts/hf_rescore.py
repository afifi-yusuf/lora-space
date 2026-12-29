"""Re-score a published adapter from Hugging Face with the benchmark's own held-out scorer (GPU host).

  PYTHONPATH=~/peft_pkgs .venv/bin/python scripts/hf_rescore.py <run_id> [<run_id> ...]

The adapter is loaded from the Hub with PEFT onto the base release, merged (fp32 add, bf16 round, every other tensor
unchanged, as lsbench.target.merge_adapter does), and that checkpoint goes through lsbench.score's scorer for the
task. Also reports how many merged weights differ from lsbench's own merge of the run's adapter.npz. No damage check.
"""
from __future__ import annotations

import json
import subprocess
import sys
import time
from pathlib import Path

import torch
from safetensors.torch import load_file, save_file

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from lsbench import score, spec  # noqa: E402
from lsbench.target import load_adapter_npz, load_target_module  # noqa: E402

HF_REPO = json.loads((ROOT / "results/lsbench/hf_adapters.json").read_text())["repo"]


def peft_weights(G, run_id: str) -> dict[str, torch.Tensor]:
    """fp32 weights of every LoRA-targeted module after PEFT loads the Hub adapter and merges it."""
    from peft import PeftModel
    from transformers import AutoModelForImageTextToText
    base = AutoModelForImageTextToText.from_pretrained(G.MODEL_DIR, dtype=torch.float32)
    pm = PeftModel.from_pretrained(base, HF_REPO, subfolder=run_id)
    targets = set(pm.peft_config["default"].target_modules)
    merged = pm.merge_and_unload()
    sd = merged.state_dict()
    out = {f"{t}.weight": sd[f"{t}.weight"].detach().clone() for t in targets}
    del merged, pm, base
    return out


def write_ckpt(G, weights: dict[str, torch.Tensor], out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    for f in G.MODEL_DIR.iterdir():
        if f.is_file() and not f.name.endswith(".safetensors"):
            (out / f.name).write_bytes(f.read_bytes())
    for st in sorted(G.MODEL_DIR.glob("*.safetensors")):
        t = load_file(str(st))
        for k, w in weights.items():
            if k in t:
                t[k] = w.to(t[k].dtype)
        save_file(t, str(out / st.name), metadata={"format": "pt"})


def diff_vs_lsbench(G, run_id: str, weights: dict[str, torch.Tensor]) -> dict:
    """bf16 elements that differ between the PEFT merge and lsbench's merge of adapter.npz."""
    ad = load_adapter_npz(ROOT / "results/lsbench/runs" / run_id / "adapter.npz")
    t = {}
    for st in G.MODEL_DIR.glob("*.safetensors"):
        t.update(load_file(str(st)))
    n_diff = n = 0
    for name, (B, A) in ad.items():
        k = G.WEIGHT_PREFIX + name[len("model."):] + ".weight"
        ref = (t[k].float() + torch.from_numpy(B @ A).float()).to(t[k].dtype)
        got = weights[k].to(t[k].dtype)
        n_diff += int((ref != got).sum()); n += ref.numel()
    return {"modules": len(ad), "elements": n, "differ": n_diff}


def main(run_ids: list[str]) -> None:
    out_all = {}
    for run_id in run_ids:
        res = json.loads((ROOT / "results/lsbench/runs" / run_id / "result.json").read_text())
        task = spec.load_task(res["task"])
        G = load_target_module(task["target"])
        t0 = time.time()
        weights = peft_weights(G, run_id)
        diff = diff_vs_lsbench(G, run_id, weights)
        # the scorer's own merge step is swapped for the PEFT-built checkpoint; evaluation code is unchanged
        score.merge_adapter = lambda _G, _adapter, out, w=weights, G=G: write_ckpt(G, w, out)
        kind, tag, log = task["score"]["kind"], f"hf_{run_id}", ROOT / f"hf_rescore_{run_id}.log"
        if kind == "math500":
            raw = score._math500(task, G, None, f"lsb_{tag}", log)
        elif kind == "code":
            raw = score._code(G, None, tag, log)
        elif kind == "syco":
            ck = ROOT / "checkpoints/lsbench_merged" / tag
            write_ckpt(G, weights, ck)
            try:
                tok, model = G.load_model(ck)
                raw = G.evaluate(tok, model, G.load_split(100)["heldout"])
                del model
            finally:
                subprocess.run(["rm", "-rf", str(ck)], check=True)
        else:
            raise ValueError(kind)
        value = raw[task["score"]["metric"]]
        pub = res["score"]
        out_all[run_id] = {"metric": task["score"]["metric"], "published": pub["value"], "hf": value,
                           "published_normalized": pub["normalized"], "hf_normalized": score.normalized(task, value)["normalized"],
                           "weights_vs_lsbench_merge": diff, "minutes": round((time.time() - t0) / 60, 1)}
        print(json.dumps({run_id: out_all[run_id]}), flush=True)
        torch.cuda.empty_cache()
    (ROOT / "hf_rescore.json").write_text(json.dumps(out_all, indent=1) + "\n")


if __name__ == "__main__":
    main(sys.argv[1:])
