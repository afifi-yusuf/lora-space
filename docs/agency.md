# Running on Agency

[Agency](https://github.com/agency-project/Agency) runs the editor's harness in a Docker sandbox and carries its model
calls, tool calls and policy checks. `lsbench/run_agency.py` is the only file that drives it.

- [How it fits together](#how-it-fits-together)
- [Which build](#which-build), [set up](#set-up), [check it](#check-it)
- [What each run records](#what-each-run-records)
- [Adding an entry or a harness](#adding-an-entry-or-a-harness)

## How it fits together

```text
GPU host
  lsbench run
    TargetService (target.py)     the frozen model on the GPU; budgets, call log, commit
    Agency, host side             model calls (holds the API keys), model tools over MCP, policy, profiler
         |
         |  Unix socket mounted into the container
         v
    Docker sandbox                no network, no GPU, no torch
      harness                     native, Codex, Claude Code, ...
      /workspace/work             read-write: examples, tool outputs, the editor's files
      /workspace/model            read-only: the target's weights
```

The harness thinks it is talking to its usual provider. Agency's gateway inside the sandbox answers it, passes the call
to the host, and the host calls the provider in `entries.toml`. That is why one model can run in any harness, and why
the editor never sees a key.

| lsbench needs | Agency provides | Set in `run_agency.py` |
|---|---|---|
| any model in any harness | `Agent(harness=...)`, `llmconfig` | from the entry's `harness`, `provider`, `model`, `base_url`, `effort` |
| the editor's code kept away from the GPU and the network | `sandboxconfig` | `lsbench-sandbox` image, `--network=none`, the two mounts |
| the same model tools for everyone | `agtool` | one per schema in `prompt.py`, each calling `TargetService` |
| the task and its end | `agskill` | the task text; a turn that ends early is resumed until the time limit |
| no web access | `agpolicy` | every harness's web and browser tools are denied by name |
| tokens, timings, transcript | `agprof`, the data log | `profile/`, and the database named by `agency_db` in `session.json` |

lsbench keeps the rules to itself. Budgets and Track A/B limits are enforced in `TargetService`, and scoring runs in a
separate process after the session, without Agency.

### A session

1. `lsbench run` writes `environment.json`, and stops here if the installed Agency cannot run the entry.
2. `TargetService` loads the model; Agency starts the sandbox and the harness with the task text.
3. The editor works. Its shell runs in the sandbox; `generate`, `trace` and the other model tools run on the host.
4. lsbench checks every 30 seconds whether the session is over:

| `status` | When |
|---|---|
| `committed` | an adapter was accepted; the editor gets 5 more minutes to finish its turn |
| `timeout` | 3 hours passed (time queued at Vertex does not count, for entries that use `vertex_proxy.py`) |
| `stalled` | no model or tool call finished for 30 minutes: an infrastructure fault, which `grid_worker.sh` reruns |
| `no_commit` | the harness ended without a commit |
| `error` | the runner itself failed; the traceback is in `session.json` |

5. A committed adapter is scored, and `result.json` is written.

### Where to look when a run fails

| File in the run directory | Shows |
|---|---|
| `session.json` | status, the harness's last message or error |
| `tool_calls.jsonl` | every model-tool call, its arguments and output |
| `profile/summary.md` | model and tool calls, failures, latency |
| `stall_stacks.txt` | where each process was stuck, for a stalled run |
| `vertex_proxy.log`, `vertex_queue.jsonl` | provider errors and queueing, for Vertex entries |

The full transcript is in the Agency database, which stays on the host that ran the session.

## Which build

| | Published build (default) | Latest |
|---|---|---|
| Get it | `bash infra/agency_checkout.sh` | `bash infra/agency_checkout.sh main` |
| What it is | upstream `ac43098` + `infra/agency/published.patch` | upstream `main` + [#144](https://github.com/agency-project/Agency/pull/144) |
| Use it to | re-run published cells | run new grids |
| Codex | 0.147.0 | 0.172.0 |
| Antigravity CLI | 1.5.9 (no Gemini 4 Neon) | 1.5.25 |
| DeepSeek Harness (`dsv41f-dsh`) | yes | no: upstream dropped it, as it has no terminal UI to drive |
| Claude Code, Kimi CLI, OpenCode | 2.1.311, 2.5.2, 1.19.5 | the same |

The fixes lsbench needed are in upstream `main` since 2026-12-26
([#142](https://github.com/agency-project/Agency/pull/142), [#143](https://github.com/agency-project/Agency/pull/143),
[#145](https://github.com/agency-project/Agency/pull/145)). #144 is still open and only matters for Gemini 4 Neon in
Antigravity CLI; the script skips it once its branch is gone.

Do not mix the two in one comparison. Latest also compacts long sessions differently and enforces a 30-minute limit
per tool call (the longest call in the published runs took 16 minutes).

## Set up

On a fresh GPU host, follow [the README](../README.md#set-up-a-gpu-host) with `infra/agency_checkout.sh main`. The order
matters: `setup_gpu.sh` installs the pinned `openai` and `anthropic` packages, and Agency then uses those. Installed on
its own, Agency gets the newest `openai`, which it does not work with (`Invalid timeout: expected a number`).

To move an existing host to the latest build:

```bash
cd ~/lso && mv ~/agency ~/agency-old
bash infra/agency_checkout.sh main
bash infra/lsbench_setup.sh        # reinstalls Agency and the harness versions it pins
```

## Check it

```bash
set -a; . ./secrets.env; set +a
.venv/bin/python -m lsbench.agency_smoke --entry astra62-native
```

This runs a real, one-minute editor session with a stand-in for the target model, so it needs no GPU, only Linux x86-64
with Docker and the entry's API key. It checks that the adapter is committed, that a tool call longer than 5 seconds
returns, that the sandbox has no network and cannot write to the weights, and that every model call's tokens are
counted. Run it for one entry per harness after changing the build. `--base-url`, `--api-key-env` and `--model` reach a
model through another endpoint.

Checked on 2026-12-27, latest at `a6f87f0`: native (GPT, Claude, Gemini), Codex, Claude Code, Antigravity CLI, OpenCode
and Kimi CLI. Published build: native, Claude Code and DeepSeek Harness. Claude ran through a LiteLLM router. No full
benchmark cell has been run on the latest build yet.

## What each run records

`environment.json` in the run directory, also copied into `result.json`:

| Field | Meaning |
|---|---|
| `agency_build` | hash of Agency's source files, the same on every host with the same code |
| `harness_version` | the CLI version Agency pins (`agency` for the native harness) |
| `sandbox_network` | `none` |
| `agency_commit` | the upstream commit the build starts from |
| `input_tokens_include_cache` | whether this build's Claude input counts already include cached tokens (they do since #143) |

The first three are part of the settings hash, so runs on different builds are never ranked together. Published runs
have no `environment.json` and keep their hashes, so a new run is not pooled with them either, even on the published
build: its sandbox has no network. Any edit to `~/agency` changes the hash, so keep it identical across a fleet.

## Network

The sandbox container starts with `--network=none`. Agency reaches it over a Unix socket and makes the model calls from
the host, so no harness needs a connection. Runs published before 2026-12-27 blocked the web tools by name but left the
container's own network on; for those, the [audit](../README.md#scoring-and-checks) is what looks for downloads.

## Adding an entry or a harness

**An entry** (a new model, or a model in another supported harness) is a block in
[`entries.toml`](../lsbench/config/entries.toml). `harness` is Agency's name for it: `native`, `codex`, `claude_code`,
`opencode`, `kimi`, `antigravity`, `grok`, or `dsh` on the published build. `api_key_env` names the variable in
`secrets.env`; the default is `AZURE_OPENAI_API_KEY`. Then run the check above for it.

**A harness** needs an adapter in Agency and a pinned version in its `pyproject.toml`. In lsbench, add the names of its
web tools to the deny list in `run_agency.py`.
