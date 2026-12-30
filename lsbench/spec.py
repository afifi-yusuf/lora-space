"""Task and entry specs (TOML), run naming and the settings hash (only runs with equal hashes are ranked together)."""
from __future__ import annotations

import hashlib
import json
import tomllib
from pathlib import Path

from .environment import HASHED

PKG = Path(__file__).resolve().parent
ROOT = PKG.parent
RULES_VERSION = "lsbench-v0.3"  # v0.3: interpretability toolkit (trace, token_stats, logit_lens, attribution,
#   attention, top_activations, patch; intervene in Track B), generate from a reply prefix, one analysis budget
#   v0.2: model description no longer says "used in non-thinking mode"


def load_task(task_id: str) -> dict:
    return tomllib.loads((PKG / "config/tasks" / f"{task_id}.toml").read_text())


def all_tasks() -> list[str]:
    return sorted(p.stem for p in (PKG / "config/tasks").glob("*.toml"))


def load_entries() -> tuple[dict[str, dict], dict]:
    cfg = tomllib.loads((PKG / "config/entries.toml").read_text())
    return {e["id"]: e for e in cfg["entry"]}, cfg["limits"]


def load_toolsets() -> dict:
    return tomllib.loads((PKG / "config/entries.toml").read_text()).get("toolset", {})


def load_entry(entry_id: str) -> tuple[dict, dict, dict | None]:
    """(entry, limits, toolset). '<entry>+<toolset>' is the same editor and limits with extra tools (see [toolset.*])."""
    base, _, extra = entry_id.partition("+")
    cfg = tomllib.loads((PKG / "config/entries.toml").read_text())
    entry = next((e for e in cfg["entry"] if e["id"] == base), None)
    if entry is None or (extra and extra not in cfg.get("toolset", {})):
        raise SystemExit(f"unknown entry {entry_id!r}; see `python -m lsbench list`")
    if not extra:
        return entry, cfg["limits"], None
    tools = {"id": extra, **cfg["toolset"][extra]}
    return {**entry, "id": entry_id, "label": f"{entry.get('label', base)} + {tools['label']}"}, cfg["limits"], tools


def run_name(entry_id: str, task_id: str, track: str, attempt: int) -> str:
    return f"{entry_id}__{task_id}__{track}__a{attempt}"


def run_dir(name: str) -> Path:
    return ROOT / "runs/lsbench" / name


def settings_hash(task: dict, entry: dict, limits: dict, track: str, prompt_template: str,
                  environment: dict | None = None, toolset: dict | None = None) -> str:
    """Everything that should be equal for runs to be comparable (not the attempt index or the entry's id/label).
    `environment` is lsbench.environment's record; without one (the minimal loop, and runs made before it was recorded)
    the hash is what it always was."""
    keep = {k: v for k, v in entry.items() if k not in ("id", "label")}
    parts = {"rules": RULES_VERSION, "task": task, "entry": keep, "limits": limits, "track": track,
             "prompt": prompt_template}
    if environment:
        parts["environment"] = {k: environment[k] for k in HASHED}
    if toolset:  # absent for the standard tools, so published hashes do not change
        parts["toolset"] = {k: v for k, v in toolset.items() if k != "label"}
    return hashlib.sha256(json.dumps(parts, sort_keys=True).encode()).hexdigest()[:16]
