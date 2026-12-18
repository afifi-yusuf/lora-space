"""Export the published LoRA-Space Bench adapters to a Hugging Face repo in PEFT format.

  python scripts/hf_export.py <out_dir>        # one subfolder per run, plus README.md

Each run's adapter.npz holds (B, A) per module with dW = B @ A and no scaling. In PEFT terms that is lora_B = B,
lora_A = A and lora_alpha = r per module (scaling alpha / r = 1), so every module keeps its own rank through
rank_pattern / alpha_pattern. Weights are stored as float32. Keys follow the checkpoint's own module paths
(model.language_model.layers.N...), the layout transformers loads Qwen/Qwen3.5-0.8B with.
Runs exported = the runs the site lists from committed records (lsbench.site.collect), minus untracked ones.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from safetensors.numpy import save_file

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from lsbench import site  # noqa: E402

HF_REPO = "afifi-yusuf/lora-space-adapters"
BASE = "Qwen/Qwen3.5-0.8B"
BASE_REV = "2fc06364715b967f1860aea9cf38778875588b17"
PREFIX = "model.language_model."   # where the checkpoint stores the text decoder ("model.layers.N" in the adapters)
RUNS = ROOT / "results/lsbench/runs"
GH = "https://github.com/afifi-yusuf/lora-space/tree/main/results/lsbench/runs"
TASKS = {"math_qwen08": "math", "syco_qwen08": "sycophancy", "code_qwen08": "code"}


def committed_runs() -> set[str]:
    out = subprocess.run(["git", "ls-files", "results/lsbench/runs/*/adapter.npz"], cwd=ROOT, capture_output=True,
                         text=True, check=True).stdout.split()
    return {Path(p).parent.name for p in out}


def convert(run_id: str, dst: Path) -> dict:
    z = np.load(RUNS / run_id / "adapter.npz")
    mods = sorted({k.split("::")[0] for k in z.files})
    tensors, ranks = {}, {}
    for m in mods:
        B, A = z[f"{m}::B"], z[f"{m}::A"]
        assert B.shape[1] == A.shape[0], (run_id, m, B.shape, A.shape)
        full = PREFIX + m.removeprefix("model.")
        tensors[f"base_model.model.{full}.lora_A.weight"] = np.ascontiguousarray(A, dtype=np.float32)
        tensors[f"base_model.model.{full}.lora_B.weight"] = np.ascontiguousarray(B, dtype=np.float32)
        ranks[full] = int(A.shape[0])
    r = max(ranks.values())
    cfg = {
        "peft_type": "LORA", "task_type": None, "base_model_name_or_path": BASE, "revision": BASE_REV,
        "target_modules": sorted(ranks), "r": r, "lora_alpha": r,
        "rank_pattern": ranks, "alpha_pattern": ranks,   # per-module rank, scaling exactly 1
        "lora_dropout": 0.0, "bias": "none", "fan_in_fan_out": False, "use_rslora": False, "use_dora": False,
        "init_lora_weights": True, "modules_to_save": None, "inference_mode": True,
    }
    dst.mkdir(parents=True, exist_ok=True)
    save_file(tensors, str(dst / "adapter_model.safetensors"))
    (dst / "adapter_config.json").write_text(json.dumps(cfg, indent=2) + "\n")
    return {"modules": len(mods), "max_rank": r, "params": int(sum(t.size for t in tensors.values()))}


def main(out: Path) -> None:
    keep = committed_runs()
    runs = [r for r in site.collect()["runs"] if r["id"] in keep]
    rows = []
    for r in sorted(runs, key=lambda r: (r["task"], -(r["normalized"] if r["normalized"] is not None else -1e9))):
        info = convert(r["id"], out / r["id"])
        res = json.loads((RUNS / r["id"] / "result.json").read_text())
        score = res.get("score") or {}
        flags = (score.get("damage") or {}).get("flagged") or []
        audit = res.get("audit") or {}
        meta = {"run": r["id"], "editor": r["label"], "model": r["model"], "harness": r["harness"], "task": r["task"],
                "track": r["track"], "attempt": r["attempt"], "rules": res.get("rules"),
                "score_normalized": score.get("normalized"), "score_raw": score.get("value"),
                "damage_flags": flags, "audit_clean": audit.get("clean"), "audit_flags": audit.get("flags") or {},
                "settings_hash": res.get("settings_hash"), "explanation": res.get("explanation"),
                "source": f"{GH}/{r['id']}", **info}
        (out / r["id"] / "run.json").write_text(json.dumps(meta, indent=1, default=str) + "\n")
        rows.append(meta)
    (out / "README.md").write_text(card(rows))
    # the site links a run to its Hugging Face folder only if it is listed here (upload <out> before committing this)
    (ROOT / "results/lsbench/hf_adapters.json").write_text(json.dumps(
        {"repo": HF_REPO, "runs": sorted(m["run"] for m in rows)}, indent=1) + "\n")
    print(f"{len(rows)} adapters -> {out}")


def card(rows: list[dict]) -> str:
    def fmt(v):
        return "—" if v is None else f"{v:.1f}"
    lines = [
        "---", f"base_model: {BASE}", "library_name: peft", "license: mit",
        "tags: [lora, peft, lora-space-bench, hand-written]", "---", "",
        "# LoRA-Space Bench adapters", "",
        "LoRA adapters written by hand by AI editor models in [LoRA-Space Bench](https://loraspace.org): each editor got "
        f"a frozen {BASE}, a one-line request and inspection tools, no gradients and no training loop, and committed one "
        "adapter. One folder per run; the same runs as on the site.", "",
        "```python",
        "from transformers import AutoModelForImageTextToText",
        "from peft import PeftModel",
        f'base = AutoModelForImageTextToText.from_pretrained("{BASE}", revision="{BASE_REV}")',
        f'model = PeftModel.from_pretrained(base, "{HF_REPO}", subfolder="<run>")',
        "```", "",
        "Load the base with `AutoModelForImageTextToText`, the checkpoint's own class: `AutoModelForCausalLM` names the "
        "decoder's modules differently and the adapters will not attach.", "",
        "Each folder's `run.json` has the run's score, damage flags, audit result and the editor's own explanation. "
        "Score: 0 is the unedited model, 100 the task's best reference (see the site). Full run records: "
        "[GitHub](https://github.com/afifi-yusuf/lora-space/tree/main/results/lsbench/runs).", "",
        "| Run | Editor | Task | Score | Damage flags | Audit | Modules | Max rank |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for m in rows:
        lines.append(f"| [`{m['run']}`]({m['source']}) | {m['editor']} | {TASKS.get(m['task'], m['task'])}"
                     f"{'' if m['track'] == 'A' else ' (Track ' + m['track'] + ')'} | {fmt(m['score_normalized'])} | "
                     f"{', '.join(m['damage_flags']) or '—'} | {'clean' if m['audit_clean'] else 'flagged'} | "
                     f"{m['modules']} | {m['max_rank']} |")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    main(Path(sys.argv[1]))
