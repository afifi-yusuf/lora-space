"""Score a saved gradient-reference adapter (results/grad_ref/<task>_r<rank>/adapter.npz) with lsbench's scorer.
  python scripts/grad_ref_score.py code_r8"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def main():
    from lsbench import score, spec
    d = ROOT / "results/grad_ref" / sys.argv[1]
    task = spec.load_task(sys.argv[1].split("_r")[0] + "_qwen08")
    res = score.score_run(task, d)
    f = d / "result.json"
    out = json.loads(f.read_text()) if f.exists() else {"task": task["id"], "method": "gradient LoRA r" + sys.argv[1].split("_r")[1]}
    out["score"] = res
    f.write_text(json.dumps(out, indent=1))
    print("RESULT", json.dumps({k: res.get(k) for k in ("metric", "value", "normalized")}), res.get("damage", {}).get("drop"))


if __name__ == "__main__":
    main()
