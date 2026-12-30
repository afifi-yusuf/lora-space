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


def _task_text(toolset=None):
    import types
    G = types.SimpleNamespace(ARCH_TEXT="arch", MAX_REL_NORM=5, WRITE_SPACE_TEXT="modules", N_LAYERS=24)
    _, limits = spec.load_entries()
    return prompt.task_text(spec.load_task("math_qwen08"), limits, "A", G, work="/w", weights="/m", code_env="sandbox",
                            toolset=toolset)


def test_a_toolset_adds_tools_and_text_but_leaves_the_standard_entry_alone():
    base, limits, none = spec.load_entry("astra62-codex")
    entry, limits2, tools = spec.load_entry("astra62-codex+theta")
    assert none is None and limits == limits2 and tools["id"] == "theta"
    assert {k: v for k, v in entry.items() if k not in ("id", "label")} == {k: v for k, v in base.items() if k not in ("id", "label")}
    names = lambda t: [s["name"] for s in prompt.tool_schemas("A", 24, 1024, t)]  # noqa: E731
    assert [n for n in names(tools) if not n.startswith("theta_")] == names(None)
    assert set(names(tools)) - set(names(None)) == {"theta_encode", "theta_decode", "theta_similar"}
    text = prompt.toolset_text(tools)
    assert text in _task_text(tools) and _task_text(tools).replace(text, "") == _task_text()
    task = spec.load_task("math_qwen08")
    h = lambda t: spec.settings_hash(task, base, limits, "A", prompt.TEMPLATE, ENV, t)  # noqa: E731
    assert h(None) == _hash("astra62-codex__math_qwen08__A__a1", ENV) != h(tools)


def test_the_required_variant_differs_only_in_asking_for_theta():
    (_, _, opt), (_, _, req) = spec.load_entry("astra62-codex+theta"), spec.load_entry("astra62-codex+theta-use")
    drop = ("id", "label", "min_calls")
    assert {k: v for k, v in req.items() if k not in drop} == {k: v for k, v in opt.items() if k not in drop}
    assert prompt.theta_schemas(opt, 1024) == prompt.theta_schemas(req, 1024)
    assert "optional" in prompt.toolset_text(opt) and "at least 3 Theta calls" in prompt.toolset_text(req)


def test_text_directions_have_their_own_tools_and_requirement():
    _, _, t = spec.load_entry("astra62-codex+theta-text")
    names = [s["name"] for s in prompt.tool_schemas("A", 24, 1024, t)]
    assert [n for n in names if n.startswith("theta_")] == ["theta_direction", "theta_encode", "theta_decode"]
    assert names[-1] == "commit_adapter" and "including theta_direction," in prompt.toolset_text(t)
    said = prompt.toolset_text(t) + json.dumps(prompt.theta_schemas(t, 1024))
    import re
    assert not re.findall(r"\b(python|coding|code|math\w*|guess\w*|sycophan\w*)\b", said.lower())  # no hint about a task


def test_reader_has_one_tool_and_its_own_text():
    _, _, t = spec.load_entry("astra62-codex+reader")
    names = [x["name"] for x in prompt.tool_schemas("A", 24, 1024, t)]
    assert "edit_effect" in names and not [n for n in names if n.startswith("theta_")] and names[-1] == "commit_adapter"
    said = prompt.toolset_text(t)
    assert "at least 2 edit_effect calls" in said and "Theta" not in said + json.dumps(prompt.reader_schemas(t))


def test_commit_waits_for_the_required_theta_calls(tmp_path):
    import threading
    pytest.importorskip("numpy")
    from lsbench.target import TargetService
    svc = TargetService.__new__(TargetService)
    svc.lock, svc.committed, svc.gpu_seconds, svc.calls = threading.Lock(), None, 0.0, open(tmp_path / "c", "w")
    svc.toolset, svc.n, svc.theta_used = {"tools": "theta", "min_calls": 3, "must_use": "theta_direction"}, {"theta": 2}, {"theta_encode"}
    assert "not accepted yet" in svc.commit_adapter("a.npz", "") and svc.committed is None
    svc.n["theta"] = 3
    assert "including theta_direction" in svc.commit_adapter("a.npz", "")
    svc.theta_used.add("theta_direction")
    svc._read_adapter = lambda p: (_ for _ in ()).throw(ValueError("read"))
    assert "read" in svc.commit_adapter("a.npz", "")


def test_unknown_toolsets_are_refused():
    with pytest.raises(SystemExit):
        spec.load_entry("astra62-codex+nope")


@pytest.mark.parametrize("run", ["astra62-codex__syco_qwen08__A__a1", "sol62-native__math_qwen08__A__a1"])
def test_published_runs_keep_their_hash(run):
    d = spec.ROOT / "results/lsbench/runs" / run
    assert json.loads((d / "result.json").read_text())["settings_hash"] == _hash(run, environment.load(d))


def test_the_latent_workspace_is_its_own_toolset():
    base, limits, _ = spec.load_entry("astra62-codex")
    _, _, t = spec.load_entry("astra62-codex+theta-latent")
    names = [s["name"] for s in prompt.tool_schemas("A", 24, 1024, t)]
    assert {n for n in names if n.startswith("theta_")} == {"theta_open", "theta_draft", "theta_build"} and names[-1] == "commit_adapter"
    assert "including theta_build" in prompt.toolset_text(t)
