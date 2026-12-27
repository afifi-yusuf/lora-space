import json

import pytest

from lsbench import environment, prompt, spec
from lsbench.usage import profiler_usage

ENV = {"agency_build": "a" * 16, "harness_version": "0.147.0", "sandbox_network": "none", "agency_commit": "abc",
       "input_tokens_include_cache": True}


def _hash(run: str, env=None):
    entry, task, track, _ = run.split("__")
    entries, limits = spec.load_entries()
    return spec.settings_hash(spec.load_task(task), entries[entry], limits, track, prompt.TEMPLATE, env)


def test_hash_without_an_environment_is_the_original_formula():
    import hashlib
    entries, limits = spec.load_entries()
    task, entry = spec.load_task("math_qwen08"), entries["astra62-codex"]
    keep = {k: v for k, v in entry.items() if k not in ("id", "label")}
    blob = json.dumps({"rules": spec.RULES_VERSION, "task": task, "entry": keep, "limits": limits, "track": "A",
                       "prompt": prompt.TEMPLATE}, sort_keys=True)
    assert _hash("astra62-codex__math_qwen08__A__a1") == hashlib.sha256(blob.encode()).hexdigest()[:16]


def test_hash_separates_builds_versions_and_network():
    run = "astra62-codex__math_qwen08__A__a1"
    changed = [{**ENV, k: "other"} for k in environment.HASHED]
    assert len({_hash(run), _hash(run, ENV), *(_hash(run, e) for e in changed)}) == 5
    assert _hash(run, ENV) == _hash(run, {**ENV, "agency_commit": "merge-on-another-host"})


@pytest.mark.parametrize("env, reported", [(None, 100), ({**ENV, "input_tokens_include_cache": False}, 100), (ENV, 11100)])
def test_anthropic_cached_input_is_counted_once(tmp_path, env, reported):
    (tmp_path / "profile").mkdir()
    (tmp_path / "profile/summary.json").write_text(json.dumps({"llm_metrics": {
        "input_tokens": reported, "output_tokens": 5, "cache_read_tokens": 10000, "cache_write_tokens": 1000}}))
    if env:
        (tmp_path / "environment.json").write_text(json.dumps(env))
    assert profiler_usage(tmp_path, "anthropic")["input"] == 11100


def test_tree_hash_ignores_caches_but_not_source(tmp_path):
    pkg = tmp_path / "agency"
    (pkg / "__pycache__").mkdir(parents=True)
    (pkg / "a.py").write_text("x = 1\n")
    before = environment.tree_hash(pkg)
    (pkg / "__pycache__/a.pyc").write_bytes(b"1")
    (pkg / "._a.py").write_bytes(b"macOS tar")
    assert environment.tree_hash(pkg) == before
    (tmp_path / "pyproject.toml").write_text("pin = 2\n")
    pinned = environment.tree_hash(pkg)
    (pkg / "a.py").write_text("x = 2\n")
    assert len({before, pinned, environment.tree_hash(pkg)}) == 3


def _cli(monkeypatch, tmp_path, describe, status="committed"):
    """`lsbench run` with the session replaced: returns the run directory."""
    import sys
    import types

    from lsbench import __main__ as cli
    monkeypatch.setattr(environment, "describe", describe)
    monkeypatch.setattr(spec, "run_dir", lambda name: tmp_path / name)
    runner = types.ModuleType("lsbench.run_agency")
    runner.run = lambda *a: {"status": status}
    monkeypatch.setitem(sys.modules, "lsbench.run_agency", runner)
    monkeypatch.setattr(sys, "argv", ["lsbench", "run", "--entry", "dsv41f-dsh", "--task", "math_qwen08"])
    cli.main()
    return tmp_path / "dsv41f-dsh__math_qwen08__A__a1"


def test_run_records_the_environment_and_hashes_it(monkeypatch, tmp_path):
    d = _cli(monkeypatch, tmp_path, lambda harness: ENV, status="timeout")
    r = json.loads((d / "result.json").read_text())
    assert r["environment"] == ENV == environment.load(d)
    assert r["settings_hash"] == _hash(d.name, ENV) != _hash(d.name)


def test_a_build_without_the_harness_records_no_result(monkeypatch, tmp_path):
    def describe(harness):
        raise RuntimeError("no harness")
    with pytest.raises(RuntimeError, match="no harness"):
        _cli(monkeypatch, tmp_path, describe)
    assert not list(tmp_path.glob("*/*.json"))
