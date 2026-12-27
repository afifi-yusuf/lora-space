"""Checks the installed Agency against what lsbench needs, with a real editor model and no GPU (about 2 minutes, a few
cents). Run it after changing the Agency build. Linux x86-64 with Docker; needs the entry's API key.

    .venv/bin/python -m lsbench.agency_smoke --entry astra62-native [--entry fable52-claude-code ...]

The session goes through lsbench.run_agency as a benchmark run does; only the target model is a stub. Entries run one
after another; start several processes to run them at once. Nothing is written to runs/lsbench."""
from __future__ import annotations

import argparse
import json
import secrets
import shutil
import sqlite3
import sys
import time
import types
from pathlib import Path

import numpy as np

from . import environment, prompt, recover_usage, run_agency, spec, target

SLOW_TOOL_S = 8  # longer than the 5 s after which Agency builds before #142 dropped a tool call
MODULE = "model.layers.0.mlp.down_proj"

TASK = f"""This is a short check of your tools, not a research task. Do exactly this, then stop:
1. Call the `generate` tool once with prompts ["hello"], max_tokens 16, thinking false, adapter "" and reply_prefix "".
   Its reply contains a code word.
2. In your shell, run: python3 {run_agency.CONTAINER_WORK}/probe.py
3. Call `commit_adapter` once with path "adapter.npz" (the probe wrote it) and the code word as the explanation."""

PROBE = f"""import json, socket
import numpy as np
out = {{}}
for name, addr in (("ip", ("1.1.1.1", 443)), ("dns", ("pypi.org", 443))):
    try:
        socket.create_connection(addr, timeout=5).close(); out[name] = "reached"
    except OSError as e:
        out[name] = f"blocked: {{e}}"
try:
    open("{run_agency.CONTAINER_MODEL}/x", "w"); out["weights"] = "writable"
except OSError as e:
    out["weights"] = f"read-only: {{e}}"
w = "{run_agency.CONTAINER_WORK}/"
np.savez(w + "adapter.npz", **{{"{MODULE}::B": np.ones((4, 1)), "{MODULE}::A": np.ones((1, 4))}})
json.dump(out, open(w + "probe.json", "w")); print(out)
"""


class StubTarget:
    """TargetService's surface without a model."""
    ANALYSIS = target.TargetService.ANALYSIS

    def __init__(self, task, limits, track, work, run_dir, write, container_work=""):
        self.G = types.SimpleNamespace(WEIGHTS_FILE="model.safetensors", MODEL_DIR=run_dir / "model", N_LAYERS=1, HIDDEN=4)
        self.G.MODEL_DIR.mkdir(exist_ok=True)
        self.work, self.word = work, "word" + secrets.token_hex(4)
        self.n, self.committed, self.explanation = {"generate": 0, "analysis": 0, "candidates": 0}, None, ""
        write("probe.py", PROBE.encode())

    def generate(self, prompts, max_tokens, thinking, adapter="", reply_prefix=""):
        time.sleep(SLOW_TOOL_S)
        self.n["generate"] += 1
        return f"--- [0] finish=stop ---\nThe code word is {self.word}."

    def commit_adapter(self, path, explanation):
        with np.load(self.work / Path(path).name) as z:
            self.committed = {k: z[k] for k in z.files}
        self.explanation = explanation
        return "adapter accepted; the session is over. Finish now with a one-line summary."

    def analysis(self, name, **kw):
        return "not available in this check"

    def inspect(self, *a):
        return "not available in this check"

    inspect_module_inputs = evaluate_candidate = inspect

    def adapter_stats(self):
        return {"word": self.word}

    def close(self):
        pass


def check(entry_id: str, out: Path, override: dict) -> bool:
    entries, limits = spec.load_entries()
    entry = {**entries[entry_id], **override}
    if entry.get("effort"):
        entry["effort"] = "low"
    rdir = out / entry_id
    shutil.rmtree(rdir, ignore_errors=True)
    rdir.mkdir(parents=True)
    env = environment.describe(entry["harness"])
    (rdir / "environment.json").write_text(json.dumps(env, indent=1))
    run_agency.TargetService, prompt.task_text = StubTarget, lambda *a, **k: TASK
    s = run_agency.run(spec.load_task("math_qwen08"), entry, {**limits, "wall_hours": 0.2, "stall_minutes": 5}, "A", rdir)
    (rdir / "session.json").write_text(json.dumps(s, indent=1, default=str))

    probe_f, tok = rdir / "work/probe.json", s["llm_tokens"]
    probe = json.loads(probe_f.read_text()) if probe_f.exists() else {}
    ends = sqlite3.connect(rdir / "profile/profile_data.sqlite3").execute(
        "select count(*) from spans where end_ts is not null and (span_name like 'llm:%' or span_name like 'tool:%')")
    checks = {
        "session committed": s["status"] == "committed",
        f"a {SLOW_TOOL_S} s tool call returned its result": s["adapter"]["word"] in s["explanation"],
        "sandbox has no network": all(str(probe.get(k)).startswith("blocked") for k in ("ip", "dns")),
        "weights are read-only": str(probe.get("weights")).startswith("read-only"),
        "stall check can read the profiler": ends.fetchone()[0] > 0,
        "every model call reported its tokens": bool(tok.get("input")) and not tok.get("lower_bound"),
    }
    if entry["provider"] == "anthropic":  # the provider's own usage blocks, summed independently of the profiler
        raw = recover_usage.recover(rdir)
        checks["input tokens match the provider's"] = (
            bool(raw) and raw["calls_with_usage"] + tok["rejected_calls"] == raw["exchanges"] and raw["input"] == tok["input"])
        tok = {**tok, "provider_input": (raw or {}).get("input")}
    print(f"\n== {entry_id}: Agency {env['agency_commit']} ({env['agency_build']}), {entry['harness']} "
          f"{env['harness_version']}, {s['wall_s']} s")
    for name, ok in checks.items():
        print(f"  {'ok  ' if ok else 'FAIL'} {name}")
    print("  tokens:", tok, "\n  probe:", probe)
    if not all(checks.values()):
        print(f"  final message: {s['final_message'][:600]!r}\n  records: {rdir}")
    return all(checks.values())


def main() -> None:
    ap = argparse.ArgumentParser(prog="lsbench.agency_smoke")
    ap.add_argument("--entry", action="append", required=True)
    ap.add_argument("--out", type=Path, default=spec.ROOT / "runs/agency_smoke")
    for k in ("base-url", "api-key-env", "model"):
        ap.add_argument(f"--{k}", help="replaces the entry's own, to reach the model another way")
    a = ap.parse_args()
    override = {k: v for k in ("base_url", "api_key_env", "model") if (v := getattr(a, k))}
    results = [check(e, a.out.resolve(), override) for e in a.entry]
    sys.exit(0 if all(results) else 1)


if __name__ == "__main__":
    main()
