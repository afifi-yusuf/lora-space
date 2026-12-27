"""The Agency setup a run used: build, harness version and sandbox network. Part of the settings hash, so runs made on
different Agency builds are not ranked together. Written to <run>/environment.json before the session starts.

Runs recorded before this file existed have no environment.json and keep the hash they were published with."""
from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path

# The sandbox has no network at all. Model calls, the model tools and policy checks do not need one: Agency carries
# them over a Unix socket mounted into the container, and the provider call is made on the host.
SANDBOX_NETWORK = "none"
HASHED = ("agency_build", "harness_version", "sandbox_network")


def tree_hash(root: Path) -> str:
    """Hash of Agency's source files. A git commit would not do: the published build is a commit plus an uncommitted
    patch, and `agency_checkout.sh main` makes a new merge commit on every host."""
    files = [p for p in root.rglob("*") if p.is_file() and p.suffix != ".pyc"
             and not any(s == "__pycache__" or s.startswith(".") for s in p.relative_to(root).parts)]
    files += [p for p in (root.parent / "pyproject.toml", root.parent / "uv.lock") if p.is_file()]
    h = hashlib.sha256()
    for p in sorted(files, key=lambda p: p.relative_to(root.parent).as_posix()):
        h.update(p.relative_to(root.parent).as_posix().encode() + b"\0" + hashlib.sha256(p.read_bytes()).digest())
    return h.hexdigest()[:16]


def _input_includes_cache() -> bool:
    """Whether this build's profiler counts prompt-cache tokens in input_tokens for Anthropic (Agency #143 changed it).
    Asked of the code itself, so lsbench.usage neither drops nor double-counts them."""
    from agency.engine.host_servers.llm_handler_server import _response_profile_metadata
    usage = {"prompt_tokens": 1, "completion_tokens": 1, "cache_read_tokens": 10, "cache_write_tokens": 100}
    got = _response_profile_metadata({"blocks": []}, usage, None)["input_tokens"]
    if got not in (1, 111):
        raise RuntimeError(f"unknown token accounting in this Agency build (input_tokens={got}); see lsbench/usage.py")
    return got == 111


def describe(harness: str) -> dict:
    """The installed Agency as `harness` will use it. Raises if this build cannot run that harness."""
    import agency
    from agency.harness.pins import harness_pins, managed_binary
    root = Path(agency.__file__).resolve().parent
    pins = harness_pins()
    if harness != "native":
        if harness not in pins:
            raise RuntimeError(f"the installed Agency has no {harness!r} harness (it has native, {', '.join(sorted(pins))})."
                               " See docs/agency.md for which build runs which entry.")
        if managed_binary(harness) is None:
            raise RuntimeError(f"{harness} {pins[harness]} is not installed: run `agency install-harnesses {harness}`")
    # the upstream commit the build starts from (HEAD itself can be a merge that exists on this host only)
    commit = subprocess.run(["git", "-C", str(root), "merge-base", "HEAD", "origin/main"], capture_output=True, text=True)
    return {"agency_build": tree_hash(root), "harness_version": pins.get(harness, "agency"),
            "sandbox_network": SANDBOX_NETWORK, "agency_commit": commit.stdout.strip()[:7] or None,
            "input_tokens_include_cache": _input_includes_cache()}


def load(rdir: Path) -> dict | None:
    p = Path(rdir) / "environment.json"
    return json.loads(p.read_text()) if p.exists() else None
