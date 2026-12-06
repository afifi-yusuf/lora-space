# agprof summary

- Duration: **4379.271 s**
- Runs: **1/1 completed**, 1 succeeded, 0 failed, 0 interrupted
- Completed throughput: **0.000 runs/s**
- LLM: **125 calls**, 125 succeeded, 0 failed, 0 interrupted, n/a reported retries, 2827.364 s total wait
- Tools: **31/149 completed**, 0 failed, 118 interrupted
- Automatic Python calls: **disabled**
- Raw resource samples: **399765** at 1.914 Hz effective (1 Hz configured)
- GPU sampling: **available** (requested)

## Run, LLM, and tool metrics

| Metric | Value |
|---|---:|
| Run latency p50 / p95 | 4355651.581 / 4355651.581 ms |
| LLM latency p50 / p95 | 17621.987 / 55315.978 ms |
| LLM TTFT p50 / p95 | 4610.375 / 9316.151 ms |
| LLM input / output tokens | 24624710 / 313770 |
| LLM output throughput | n/a tokens/s |
| LLM attempts | 125 total, 125 succeeded, 0 failed, 0 interrupted |
| Tool latency p50 / p95 | n/a / n/a ms |

### Tool outcomes


### Coverage

Tool latency percentiles include exact intervals only; other timings are separated in JSON.
Unknown tool outcomes: 0. Missing measurements are not zero.
Resources are sampled; per-process GPU power is estimated. Telemetry is not lossless.
Telemetry errors: {"unmatched_completions": 118}
- antigravity: {"automatic_functions": "host_only", "llm": "host_observed", "reason": "External harness internals require cooperative events; no transcript timing inference.", "retries": "unavailable", "tools": "admission_completion_boundaries", "turns": "unavailable"}
| Tool | Completed/started | Succeeded | Failed | Interrupted | p50 latency | p95 latency |
|---|---:|---:|---:|---:|---:|---:|
| mcp__agency__attention | 1/1 | 1 | 0 | 0 | n/a | n/a |
| mcp__agency__attribution | 5/6 | 5 | 0 | 1 | n/a | n/a |
| mcp__agency__commit_adapter | 0/1 | 0 | 0 | 1 | n/a | n/a |
| mcp__agency__generate | 3/9 | 3 | 0 | 6 | n/a | n/a |
| mcp__agency__get_current_resources | 1/1 | 1 | 0 | 0 | n/a | n/a |
| mcp__agency__inspect | 0/1 | 0 | 0 | 1 | n/a | n/a |
| mcp__agency__logit_lens | 2/5 | 2 | 0 | 3 | n/a | n/a |
| mcp__agency__patch | 3/5 | 3 | 0 | 2 | n/a | n/a |
| mcp__agency__submit_output | 0/1 | 0 | 0 | 1 | n/a | n/a |
| mcp__agency__token_stats | 0/1 | 0 | 0 | 1 | n/a | n/a |
| mcp__agency__top_activations | 10/12 | 10 | 0 | 2 | n/a | n/a |
| mcp__agency__trace | 1/5 | 1 | 0 | 4 | n/a | n/a |
| read_file | 2/18 | 2 | 0 | 16 | n/a | n/a |
| run_command | 3/83 | 3 | 0 | 80 | n/a | n/a |

## Workload aggregate

| CPU avg | CPU peak | CPU time | Memory avg | Memory peak | Disk read | Disk write |
|---:|---:|---:|---:|---:|---:|---:|
| 14.658% | 269.110% | 671.776 s | 4491.749 MB | 9215.684 MB | n/a MB | n/a MB |

## Per-process metrics

| Process | PID | Sandbox | Samples | CPU avg | CPU peak | CPU time | RSS avg | RSS peak | VMS avg | VMS peak | Disk read | Disk write |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| lsb_grid_worker | 4502 |  | 4243 | 0.000% | 0.000% | 0.000 s | 2.889 MB | 3.371 MB | 7.570 MB | 7.570 MB | 0.000000 MB | 0.000000 MB |
| bash | 4893 | sandbox_agent_lsb-antigravity_0000_0000 | 4219 | 42.176% | 184.905% | 1810.580 s | 96.470 MB | 163.379 MB | 970.641 MB | 1042.730 MB | n/a MB | n/a MB |
| docker-init | 4770 | sandbox_agent_lsb-antigravity_0000_0000 | 4219 | 0.003% | 2.728% | 0.230 s | 0.440 MB | 0.551 MB | 1.039 MB | 1.039 MB | n/a MB | n/a MB |
| VLLM::EngineCor | 4552 |  | 4243 | 5.394% | 293.136% | 255.590 s | 1627.192 MB | 2342.324 MB | 21242.154 MB | 21242.488 MB | 2070.093750 MB | 0.027344 MB |
| python | 4511 |  | 4243 | 8.828% | 271.005% | 390.730 s | 2348.161 MB | 5214.613 MB | 16488.710 MB | 18972.102 MB | 1980.542969 MB | 3062.843750 MB |
| python3 | 4899 | sandbox_agent_lsb-antigravity_0000_0000 | 2 | 101.605% | 101.605% | 1.030 s | 53.893 MB | 82.137 MB | 65.379 MB | 96.723 MB | n/a MB | n/a MB |
| tail | 4801 | sandbox_agent_lsb-antigravity_0000_0000 | 4219 | 0.004% | 7.974% | 0.500 s | 1.098 MB | 1.570 MB | 2.883 MB | 2.883 MB | n/a MB | n/a MB |
| python | 4551 |  | 4243 | 0.000% | 0.000% | 0.000 s | 8.988 MB | 12.227 MB | 19.605 MB | 19.605 MB | 0.000000 MB | 0.000000 MB |
| vllm | 4516 |  | 4243 | 0.542% | 49.311% | 25.210 s | 1222.838 MB | 1807.949 MB | 11046.239 MB | 11048.590 MB | 654.796875 MB | 0.117188 MB |
| antigravity | 4916 | sandbox_agent_lsb-antigravity_0000_0000 | 4188 | 1.639% | 35.776% | 69.790 s | 272.075 MB | 349.629 MB | 2395.024 MB | 2457.070 MB | n/a MB | n/a MB |
| bash | 4980 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.621 MB | 1.621 MB | 3.848 MB | 3.848 MB | n/a MB | n/a MB |
| bash | 4949 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.711 MB | 2.711 MB | 3.848 MB | 3.848 MB | n/a MB | n/a MB |
| python3 | 5009 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 19.551 MB | 19.551 MB | 211.984 MB | 211.984 MB | n/a MB | n/a MB |
| python3 | 5044 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 10.570 MB | 10.570 MB | 15.062 MB | 15.062 MB | n/a MB | n/a MB |
| sh | 5043 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.520 MB | 1.520 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5189 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 22.820 MB | 22.820 MB | 215.371 MB | 215.371 MB | n/a MB | n/a MB |
| bash | 5188 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.762 MB | 2.762 MB | 3.852 MB | 3.852 MB | n/a MB | n/a MB |
| python3 | 5222 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 9.688 MB | 9.688 MB | 13.844 MB | 13.844 MB | n/a MB | n/a MB |
| sh | 5221 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.492 MB | 1.492 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| ls | 5231 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 0.000 MB | 0.000 MB | 0.516 MB | 0.516 MB | n/a MB | n/a MB |
| bash | 5400 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.738 MB | 2.738 MB | 3.848 MB | 3.848 MB | n/a MB | n/a MB |
| bash | 5461 | sandbox_agent_lsb-antigravity_0000_0000 | 70 | 0.000% | 0.000% | 0.000 s | 2.730 MB | 2.730 MB | 3.855 MB | 3.855 MB | n/a MB | n/a MB |
| python3 | 5462 | sandbox_agent_lsb-antigravity_0000_0000 | 70 | 172.642% | 182.911% | 120.170 s | 124.346 MB | 157.648 MB | 348.065 MB | 782.090 MB | n/a MB | n/a MB |
| python3 | 5467 | sandbox_agent_lsb-antigravity_0000_0000 | 3 | 5.451% | 7.936% | 0.110 s | 15.275 MB | 21.500 MB | 20.237 MB | 27.074 MB | n/a MB | n/a MB |
| sh | 5466 | sandbox_agent_lsb-antigravity_0000_0000 | 3 | 0.000% | 0.000% | 0.000 s | 1.434 MB | 1.434 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| sh | 5478 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.387 MB | 1.387 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5479 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 10.539 MB | 10.539 MB | 15.062 MB | 15.062 MB | n/a MB | n/a MB |
| python3 | 5484 | sandbox_agent_lsb-antigravity_0000_0000 | 2 | 7.916% | 7.916% | 0.080 s | 18.656 MB | 21.336 MB | 23.797 MB | 26.992 MB | n/a MB | n/a MB |
| sh | 5483 | sandbox_agent_lsb-antigravity_0000_0000 | 2 | 0.000% | 0.000% | 0.000 s | 1.586 MB | 1.586 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| bash | 5487 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.828 MB | 2.828 MB | 3.848 MB | 3.848 MB | n/a MB | n/a MB |
| python3 | 5488 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 7.633 MB | 7.633 MB | 11.922 MB | 11.922 MB | n/a MB | n/a MB |
| python3 | 5491 | sandbox_agent_lsb-antigravity_0000_0000 | 2 | 3.970% | 3.970% | 0.040 s | 12.584 MB | 16.516 MB | 17.846 MB | 22.141 MB | n/a MB | n/a MB |
| sh | 5490 | sandbox_agent_lsb-antigravity_0000_0000 | 2 | 0.000% | 0.000% | 0.000 s | 1.605 MB | 1.605 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| sh | 5495 | sandbox_agent_lsb-antigravity_0000_0000 | 2 | 0.000% | 0.000% | 0.000 s | 1.434 MB | 1.434 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5496 | sandbox_agent_lsb-antigravity_0000_0000 | 2 | 3.976% | 3.976% | 0.040 s | 13.814 MB | 17.871 MB | 18.426 MB | 23.172 MB | n/a MB | n/a MB |
| python3 | 5499 | sandbox_agent_lsb-antigravity_0000_0000 | 2 | 1.987% | 1.987% | 0.020 s | 12.943 MB | 15.395 MB | 17.809 MB | 20.500 MB | n/a MB | n/a MB |
| sh | 5498 | sandbox_agent_lsb-antigravity_0000_0000 | 2 | 0.000% | 0.000% | 0.000 s | 1.434 MB | 1.434 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| sh | 5593 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.520 MB | 1.520 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5594 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 19.168 MB | 19.168 MB | 24.809 MB | 24.809 MB | n/a MB | n/a MB |
| python3 | 5604 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 18.258 MB | 18.258 MB | 210.973 MB | 210.973 MB | n/a MB | n/a MB |
| bash | 5603 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.602 MB | 2.602 MB | 3.859 MB | 3.859 MB | n/a MB | n/a MB |
| python3 | 5636 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 9.590 MB | 9.590 MB | 13.680 MB | 13.680 MB | n/a MB | n/a MB |
| sh | 5635 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.445 MB | 1.445 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| sh | 5698 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.434 MB | 1.434 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5699 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 18.973 MB | 18.973 MB | 24.680 MB | 24.680 MB | n/a MB | n/a MB |
| python3 | 5729 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 16.234 MB | 16.234 MB | 21.848 MB | 21.848 MB | n/a MB | n/a MB |
| sh | 5728 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.387 MB | 1.387 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5756 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 21.879 MB | 21.879 MB | 26.996 MB | 26.996 MB | n/a MB | n/a MB |
| sh | 5755 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.488 MB | 1.488 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5799 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 21.484 MB | 21.484 MB | 27.047 MB | 27.047 MB | n/a MB | n/a MB |
| sh | 5798 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.492 MB | 1.492 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| antigravity | 5836 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 309.738 MB | 309.738 MB | 2391.703 MB | 2391.703 MB | n/a MB | n/a MB |
| sh | 5863 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.445 MB | 1.445 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5864 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 0.000 MB | 0.000 MB | 0.000 MB | 0.000 MB | n/a MB | n/a MB |
| python3 | 5903 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 20.852 MB | 20.852 MB | 25.836 MB | 25.836 MB | n/a MB | n/a MB |
| sh | 5902 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.387 MB | 1.387 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5916 | sandbox_agent_lsb-antigravity_0000_0000 | 2 | 152.040% | 152.040% | 1.530 s | 1267.113 MB | 1435.910 MB | 1527.100 MB | 1732.102 MB | n/a MB | n/a MB |
| bash | 5915 | sandbox_agent_lsb-antigravity_0000_0000 | 2 | 0.000% | 0.000% | 0.000 s | 2.781 MB | 2.781 MB | 3.859 MB | 3.859 MB | n/a MB | n/a MB |
| python3 | 5928 | sandbox_agent_lsb-antigravity_0000_0000 | 4 | 167.612% | 172.547% | 5.070 s | 1960.660 MB | 2074.281 MB | 2399.671 MB | 2704.215 MB | n/a MB | n/a MB |
| bash | 5927 | sandbox_agent_lsb-antigravity_0000_0000 | 4 | 0.000% | 0.000% | 0.000 s | 2.707 MB | 2.707 MB | 3.855 MB | 3.855 MB | n/a MB | n/a MB |
| bash | 5993 | sandbox_agent_lsb-antigravity_0000_0000 | 2 | 0.000% | 0.000% | 0.000 s | 2.812 MB | 2.812 MB | 3.852 MB | 3.852 MB | n/a MB | n/a MB |
| python3 | 5994 | sandbox_agent_lsb-antigravity_0000_0000 | 2 | 104.181% | 104.181% | 1.050 s | 526.830 MB | 1035.449 MB | 734.279 MB | 1258.535 MB | n/a MB | n/a MB |
| bash | 6009 | sandbox_agent_lsb-antigravity_0000_0000 | 35 | 0.000% | 0.000% | 0.000 s | 2.684 MB | 2.684 MB | 3.996 MB | 3.996 MB | n/a MB | n/a MB |
| python3 | 6010 | sandbox_agent_lsb-antigravity_0000_0000 | 35 | 68.481% | 94.969% | 23.460 s | 1100.256 MB | 1132.598 MB | 1286.399 MB | 1324.301 MB | n/a MB | n/a MB |
| bash | 6036 | sandbox_agent_lsb-antigravity_0000_0000 | 34 | 0.000% | 0.000% | 0.000 s | 2.762 MB | 2.762 MB | 3.996 MB | 3.996 MB | n/a MB | n/a MB |
| python3 | 6037 | sandbox_agent_lsb-antigravity_0000_0000 | 34 | 69.357% | 110.198% | 23.070 s | 165.178 MB | 310.746 MB | 358.553 MB | 565.211 MB | n/a MB | n/a MB |
| bash | 6053 | sandbox_agent_lsb-antigravity_0000_0000 | 5 | 0.000% | 0.000% | 0.000 s | 2.844 MB | 2.844 MB | 3.992 MB | 3.992 MB | n/a MB | n/a MB |
| python3 | 6054 | sandbox_agent_lsb-antigravity_0000_0000 | 5 | 97.303% | 137.268% | 3.920 s | 126.991 MB | 253.996 MB | 514.615 MB | 722.359 MB | n/a MB | n/a MB |
| python3 | 6071 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 26.527 MB | 26.527 MB | 218.797 MB | 218.797 MB | n/a MB | n/a MB |
| bash | 6070 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.664 MB | 2.664 MB | 3.855 MB | 3.855 MB | n/a MB | n/a MB |
| sh | 6079 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.441 MB | 1.441 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 6080 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 20.246 MB | 20.246 MB | 25.055 MB | 25.055 MB | n/a MB | n/a MB |
| bash | 6088 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.699 MB | 2.699 MB | 3.859 MB | 3.859 MB | n/a MB | n/a MB |
| python3 | 6089 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 18.609 MB | 18.609 MB | 211.355 MB | 211.355 MB | n/a MB | n/a MB |
| python3 | 6101 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 15.910 MB | 15.910 MB | 20.602 MB | 20.602 MB | n/a MB | n/a MB |
| sh | 6100 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.605 MB | 1.605 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 6129 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 16.785 MB | 16.785 MB | 22.141 MB | 22.141 MB | n/a MB | n/a MB |
| sh | 6128 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.410 MB | 1.410 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 6154 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 15.223 MB | 15.223 MB | 20.086 MB | 20.086 MB | n/a MB | n/a MB |
| sh | 6153 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.586 MB | 1.586 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 6181 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 14.703 MB | 14.703 MB | 20.086 MB | 20.086 MB | n/a MB | n/a MB |
| sh | 6180 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.387 MB | 1.387 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| bash | 6183 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.832 MB | 2.832 MB | 3.996 MB | 3.996 MB | n/a MB | n/a MB |
| python3 | 6184 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 113.402 MB | 113.402 MB | 338.191 MB | 338.191 MB | n/a MB | n/a MB |
| python3 | 6191 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 6.039 MB | 6.039 MB | 11.660 MB | 11.660 MB | n/a MB | n/a MB |
| sh | 6190 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.348 MB | 1.348 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 6194 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 7.332 MB | 7.332 MB | 11.922 MB | 11.922 MB | n/a MB | n/a MB |
| sh | 6193 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.441 MB | 1.441 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 6256 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 19.297 MB | 19.297 MB | 24.789 MB | 24.789 MB | n/a MB | n/a MB |
| sh | 6255 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.492 MB | 1.492 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 6333 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 9.379 MB | 9.379 MB | 13.551 MB | 13.551 MB | n/a MB | n/a MB |
| sh | 6332 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.527 MB | 1.527 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 6337 | sandbox_agent_lsb-antigravity_0000_0000 | 8 | 91.424% | 135.764% | 6.490 s | 92.783 MB | 140.801 MB | 300.419 MB | 403.645 MB | n/a MB | n/a MB |
| bash | 6336 | sandbox_agent_lsb-antigravity_0000_0000 | 8 | 0.000% | 0.000% | 0.000 s | 2.633 MB | 2.633 MB | 3.996 MB | 3.996 MB | n/a MB | n/a MB |
| python3 | 6368 | sandbox_agent_lsb-antigravity_0000_0000 | 13 | 132.124% | 151.970% | 16.000 s | 160.316 MB | 228.891 MB | 574.191 MB | 676.668 MB | n/a MB | n/a MB |
| bash | 6367 | sandbox_agent_lsb-antigravity_0000_0000 | 13 | 0.000% | 0.000% | 0.000 s | 2.824 MB | 2.824 MB | 3.996 MB | 3.996 MB | n/a MB | n/a MB |
| python3 | 6380 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 9.477 MB | 9.477 MB | 13.551 MB | 13.551 MB | n/a MB | n/a MB |
| sh | 6379 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.426 MB | 1.426 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 6395 | sandbox_agent_lsb-antigravity_0000_0000 | 8 | 137.379% | 144.901% | 9.700 s | 78.734 MB | 92.664 MB | 297.715 MB | 315.160 MB | n/a MB | n/a MB |
| bash | 6394 | sandbox_agent_lsb-antigravity_0000_0000 | 8 | 0.000% | 0.000% | 0.000 s | 2.922 MB | 2.922 MB | 4.000 MB | 4.000 MB | n/a MB | n/a MB |
| python3 | 6432 | sandbox_agent_lsb-antigravity_0000_0000 | 5 | 84.192% | 94.352% | 3.390 s | 78.188 MB | 91.008 MB | 301.270 MB | 314.098 MB | n/a MB | n/a MB |
| bash | 6431 | sandbox_agent_lsb-antigravity_0000_0000 | 5 | 0.000% | 0.000% | 0.000 s | 2.812 MB | 2.812 MB | 3.992 MB | 3.992 MB | n/a MB | n/a MB |
| python3 | 6446 | sandbox_agent_lsb-antigravity_0000_0000 | 217 | 61.296% | 72.240% | 133.800 s | 88.694 MB | 89.387 MB | 311.492 MB | 311.824 MB | n/a MB | n/a MB |
| bash | 6445 | sandbox_agent_lsb-antigravity_0000_0000 | 217 | 0.000% | 0.000% | 0.000 s | 2.625 MB | 2.625 MB | 3.859 MB | 3.859 MB | n/a MB | n/a MB |
| python3 | 6455 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 15.531 MB | 15.531 MB | 20.535 MB | 20.535 MB | n/a MB | n/a MB |
| sh | 6454 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.336 MB | 1.336 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 6463 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 15.223 MB | 15.223 MB | 20.398 MB | 20.398 MB | n/a MB | n/a MB |
| sh | 6462 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.285 MB | 1.285 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| sh | 6474 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.422 MB | 1.422 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 6475 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 7.340 MB | 7.340 MB | 11.922 MB | 11.922 MB | n/a MB | n/a MB |
| bash | 6476 | sandbox_agent_lsb-antigravity_0000_0000 | 14 | 0.000% | 0.000% | 0.000 s | 2.898 MB | 2.898 MB | 3.859 MB | 3.859 MB | n/a MB | n/a MB |
| python3 | 6477 | sandbox_agent_lsb-antigravity_0000_0000 | 14 | 101.330% | 114.347% | 13.260 s | 200.969 MB | 254.215 MB | 640.495 MB | 713.055 MB | n/a MB | n/a MB |
| bash | 6521 | sandbox_agent_lsb-antigravity_0000_0000 | 11 | 0.000% | 0.000% | 0.000 s | 2.571 MB | 2.828 MB | 3.786 MB | 4.000 MB | n/a MB | n/a MB |
| python3 | 6522 | sandbox_agent_lsb-antigravity_0000_0000 | 10 | 100.771% | 115.042% | 9.130 s | 181.691 MB | 251.184 MB | 614.379 MB | 688.488 MB | n/a MB | n/a MB |
| sh | 6549 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.348 MB | 1.348 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 6550 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 20.223 MB | 20.223 MB | 25.066 MB | 25.066 MB | n/a MB | n/a MB |
| python3 | 6553 | sandbox_agent_lsb-antigravity_0000_0000 | 132 | 37.850% | 179.492% | 54.390 s | 10944.855 MB | 13831.715 MB | 14266.606 MB | 23783.812 MB | n/a MB | n/a MB |
| bash | 6552 | sandbox_agent_lsb-antigravity_0000_0000 | 132 | 0.000% | 0.000% | 0.000 s | 0.759 MB | 2.762 MB | 4.000 MB | 4.000 MB | n/a MB | n/a MB |
| antigravity | 6581 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 123.074 MB | 123.074 MB | 2456.531 MB | 2456.531 MB | n/a MB | n/a MB |
| antigravity | 6591 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 205.203 MB | 205.203 MB | 2456.570 MB | 2456.570 MB | n/a MB | n/a MB |
| python3 | 6595 | sandbox_agent_lsb-antigravity_0000_0000 | 81 | 36.634% | 103.120% | 38.900 s | 12383.414 MB | 13886.961 MB | 17009.848 MB | 23760.148 MB | n/a MB | n/a MB |
| bash | 6594 | sandbox_agent_lsb-antigravity_0000_0000 | 81 | 0.000% | 0.000% | 0.000 s | 2.712 MB | 2.859 MB | 3.855 MB | 3.855 MB | n/a MB | n/a MB |
| antigravity | 6604 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 73.812 MB | 73.812 MB | 2456.539 MB | 2456.539 MB | n/a MB | n/a MB |
| antigravity | 6609 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 221.398 MB | 221.398 MB | 2456.570 MB | 2456.570 MB | n/a MB | n/a MB |
| python3 | 6614 | sandbox_agent_lsb-antigravity_0000_0000 | 27 | 169.933% | 181.526% | 44.890 s | 328.670 MB | 357.441 MB | 547.087 MB | 575.977 MB | n/a MB | n/a MB |
| bash | 6613 | sandbox_agent_lsb-antigravity_0000_0000 | 27 | 0.000% | 0.000% | 0.000 s | 2.738 MB | 2.738 MB | 3.855 MB | 3.855 MB | n/a MB | n/a MB |
| python3 | 6630 | sandbox_agent_lsb-antigravity_0000_0000 | 5 | 21.789% | 40.719% | 0.880 s | 268.690 MB | 485.566 MB | 482.878 MB | 708.598 MB | n/a MB | n/a MB |
| bash | 6629 | sandbox_agent_lsb-antigravity_0000_0000 | 5 | 0.000% | 0.000% | 0.000 s | 3.016 MB | 3.016 MB | 4.047 MB | 4.047 MB | n/a MB | n/a MB |
| python3 | 6672 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 14.402 MB | 14.402 MB | 208.746 MB | 208.746 MB | n/a MB | n/a MB |
| bash | 6671 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.797 MB | 2.797 MB | 4.004 MB | 4.004 MB | n/a MB | n/a MB |
| python3 | 6677 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 0.000 MB | 0.000 MB | 0.000 MB | 0.000 MB | n/a MB | n/a MB |
| sh | 6676 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.449 MB | 1.449 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| sh | 6681 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.566 MB | 1.566 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 6682 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 20.340 MB | 20.340 MB | 25.441 MB | 25.441 MB | n/a MB | n/a MB |
| bash | 6702 | sandbox_agent_lsb-antigravity_0000_0000 | 3 | 0.000% | 0.000% | 0.000 s | 2.902 MB | 2.902 MB | 4.000 MB | 4.000 MB | n/a MB | n/a MB |
| python3 | 6703 | sandbox_agent_lsb-antigravity_0000_0000 | 3 | 147.066% | 175.763% | 2.970 s | 267.820 MB | 487.891 MB | 503.995 MB | 728.832 MB | n/a MB | n/a MB |
| sh | 6716 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.566 MB | 1.566 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 6717 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 14.148 MB | 14.148 MB | 19.906 MB | 19.906 MB | n/a MB | n/a MB |
| python3 | 6765 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 7.141 MB | 7.141 MB | 11.789 MB | 11.789 MB | n/a MB | n/a MB |
| sh | 6764 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.461 MB | 1.461 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| bash | 6771 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.723 MB | 2.723 MB | 3.852 MB | 3.852 MB | n/a MB | n/a MB |
| python3 | 6772 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 19.914 MB | 19.914 MB | 211.828 MB | 211.828 MB | n/a MB | n/a MB |
| python3 | 6791 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 9.316 MB | 9.316 MB | 13.551 MB | 13.551 MB | n/a MB | n/a MB |
| sh | 6790 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.488 MB | 1.488 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 6811 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 20.133 MB | 20.133 MB | 25.051 MB | 25.051 MB | n/a MB | n/a MB |
| sh | 6810 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.461 MB | 1.461 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| bash | 6813 | sandbox_agent_lsb-antigravity_0000_0000 | 4 | 0.000% | 0.000% | 0.000 s | 2.770 MB | 2.770 MB | 3.996 MB | 3.996 MB | n/a MB | n/a MB |
| python3 | 6814 | sandbox_agent_lsb-antigravity_0000_0000 | 4 | 174.249% | 177.816% | 5.270 s | 606.087 MB | 739.199 MB | 825.669 MB | 960.801 MB | n/a MB | n/a MB |
| sh | 6823 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.406 MB | 1.406 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 6824 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 8.051 MB | 8.051 MB | 12.922 MB | 12.922 MB | n/a MB | n/a MB |
| python3 | 6827 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 361.672 MB | 361.672 MB | 577.074 MB | 577.074 MB | n/a MB | n/a MB |
| bash | 6826 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.609 MB | 2.609 MB | 3.992 MB | 3.992 MB | n/a MB | n/a MB |
| sh | 6836 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.449 MB | 1.449 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 6837 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 14.488 MB | 14.488 MB | 19.957 MB | 19.957 MB | n/a MB | n/a MB |
| bash | 6839 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.746 MB | 2.746 MB | 4.004 MB | 4.004 MB | n/a MB | n/a MB |
| python3 | 6840 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 411.723 MB | 411.723 MB | 619.355 MB | 619.355 MB | n/a MB | n/a MB |
| python3 | 6846 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 15.406 MB | 15.406 MB | 20.535 MB | 20.535 MB | n/a MB | n/a MB |
| sh | 6845 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.395 MB | 1.395 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 6855 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 198.605 MB | 198.605 MB | 392.656 MB | 392.656 MB | n/a MB | n/a MB |
| bash | 6854 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.789 MB | 2.789 MB | 3.992 MB | 3.992 MB | n/a MB | n/a MB |
| bash | 6868 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 3.066 MB | 3.066 MB | 3.996 MB | 3.996 MB | n/a MB | n/a MB |
| python3 | 6869 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 285.477 MB | 285.477 MB | 500.531 MB | 500.531 MB | n/a MB | n/a MB |
| python3 | 6897 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 20.043 MB | 20.043 MB | 212.168 MB | 212.168 MB | n/a MB | n/a MB |
| bash | 6896 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.820 MB | 2.820 MB | 3.996 MB | 3.996 MB | n/a MB | n/a MB |
| python3 | 6912 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 121.082 MB | 121.082 MB | 377.566 MB | 377.566 MB | n/a MB | n/a MB |
| bash | 6911 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.801 MB | 2.801 MB | 3.855 MB | 3.855 MB | n/a MB | n/a MB |
| python3 | 6927 | sandbox_agent_lsb-antigravity_0000_0000 | 2 | 148.486% | 148.486% | 1.500 s | 113.967 MB | 159.457 MB | 338.592 MB | 386.273 MB | n/a MB | n/a MB |
| bash | 6926 | sandbox_agent_lsb-antigravity_0000_0000 | 2 | 0.000% | 0.000% | 0.000 s | 2.777 MB | 2.777 MB | 4.000 MB | 4.000 MB | n/a MB | n/a MB |
| sh | 6936 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.566 MB | 1.566 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 6937 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 9.578 MB | 9.578 MB | 13.680 MB | 13.680 MB | n/a MB | n/a MB |
| sh | 6945 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.488 MB | 1.488 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 6946 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 0.000 MB | 0.000 MB | 0.387 MB | 0.387 MB | n/a MB | n/a MB |
| python3 | 6961 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 18.586 MB | 18.586 MB | 24.223 MB | 24.223 MB | n/a MB | n/a MB |
| sh | 6960 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.238 MB | 1.238 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| sh | 6966 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.309 MB | 1.309 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 6967 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 15.824 MB | 15.824 MB | 20.848 MB | 20.848 MB | n/a MB | n/a MB |
| python3 | 7002 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 20.062 MB | 20.062 MB | 211.848 MB | 211.848 MB | n/a MB | n/a MB |
| bash | 7001 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.566 MB | 2.566 MB | 3.988 MB | 3.988 MB | n/a MB | n/a MB |
| python3 | 7033 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 82.141 MB | 82.141 MB | 319.062 MB | 319.062 MB | n/a MB | n/a MB |
| bash | 7032 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.668 MB | 2.668 MB | 3.992 MB | 3.992 MB | n/a MB | n/a MB |
| python3 | 7047 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 16.020 MB | 16.020 MB | 21.848 MB | 21.848 MB | n/a MB | n/a MB |
| sh | 7046 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.461 MB | 1.461 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 7061 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 17.051 MB | 17.051 MB | 22.141 MB | 22.141 MB | n/a MB | n/a MB |
| sh | 7060 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.453 MB | 1.453 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| docker | 7077 |  | 1 | n/a% | n/a% | n/a s | 30.000 MB | 30.000 MB | 1843.770 MB | 1843.770 MB | n/a MB | n/a MB |
| docker | 7094 |  | 24 | 0.000% | 0.000% | 0.000 s | 29.812 MB | 29.812 MB | 1843.270 MB | 1843.270 MB | 0.000000 MB | 0.000000 MB |

## GPU metrics

| GPU | Util avg | Util peak | VRAM avg | VRAM peak | Power avg | Power peak | Energy |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 20.094% | 100.000% | 12060.179 MB | 14668.000 MB | 38.420 W | 75.304 W | 167365.737 J |

## Sandbox metrics

| Sandbox | CPU avg | CPU peak | CPU time | Memory avg | Memory peak | Disk read | Disk write | Net receive | Net transmit |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| sandbox_agent_lsb-antigravity_0000_0000 | 57.244% | 302.145% | 2467.491 s | 1249.346 MB | 14021.441 MB | 3700.625000 MB | 20115.796875 MB | 0.380857 MB | 19.536144 MB |

## Incomplete spans

| Label | Thread | Elapsed at stop (s) | Outcome |
|---|---:|---:|---|
| orchestrator:scheduler | 4659 | 4379.207 | interrupted |
| tool:run_command | -1 | 4317.864 | interrupted |
| tool:run_command | -1 | 4314.233 | interrupted |
| tool:run_command | -1 | 4308.739 | interrupted |
| tool:run_command | -1 | 4299.234 | interrupted |
| tool:run_command | -1 | 4289.682 | interrupted |
| tool:run_command | -1 | 4283.171 | interrupted |
| tool:read_file | -1 | 4276.879 | interrupted |
| tool:mcp__agency__generate | -1 | 4251.244 | interrupted |
| tool:run_command | -1 | 4066.378 | interrupted |
| tool:run_command | -1 | 4042.663 | interrupted |
| tool:mcp__agency__generate | -1 | 4024.274 | interrupted |
| tool:run_command | -1 | 3839.171 | interrupted |
| tool:mcp__agency__inspect | -1 | 3832.638 | interrupted |
| tool:run_command | -1 | 3671.378 | interrupted |
| tool:run_command | -1 | 3662.957 | interrupted |
| tool:run_command | -1 | 3654.917 | interrupted |
| tool:run_command | -1 | 3647.239 | interrupted |
| tool:run_command | -1 | 3634.728 | interrupted |
| tool:run_command | -1 | 3616.729 | interrupted |
| tool:run_command | -1 | 3598.391 | interrupted |
| tool:run_command | -1 | 3555.572 | interrupted |
| tool:read_file | -1 | 3541.907 | interrupted |
| tool:run_command | -1 | 3525.171 | interrupted |
| tool:run_command | -1 | 3510.873 | interrupted |
| tool:read_file | -1 | 3505.480 | interrupted |
| tool:run_command | -1 | 3489.813 | interrupted |
| tool:mcp__agency__generate | -1 | 3455.642 | interrupted |
| tool:run_command | -1 | 3430.424 | interrupted |
| tool:run_command | -1 | 3412.870 | interrupted |
| tool:run_command | -1 | 3386.818 | interrupted |
| tool:mcp__agency__token_stats | -1 | 3379.662 | interrupted |
| tool:run_command | -1 | 3364.318 | interrupted |
| tool:run_command | -1 | 3359.183 | interrupted |
| tool:mcp__agency__logit_lens | -1 | 3334.831 | interrupted |
| tool:read_file | -1 | 3317.618 | interrupted |
| tool:read_file | -1 | 3301.524 | interrupted |
| tool:run_command | -1 | 3280.737 | interrupted |
| tool:run_command | -1 | 3272.115 | interrupted |
| tool:run_command | -1 | 3260.006 | interrupted |
| tool:read_file | -1 | 3249.169 | interrupted |
| tool:mcp__agency__logit_lens | -1 | 3216.749 | interrupted |
| tool:read_file | -1 | 3204.497 | interrupted |
| tool:run_command | -1 | 3169.585 | interrupted |
| tool:run_command | -1 | 3158.481 | interrupted |
| tool:mcp__agency__logit_lens | -1 | 3130.561 | interrupted |
| tool:read_file | -1 | 3123.791 | interrupted |
| tool:run_command | -1 | 3099.978 | interrupted |
| tool:mcp__agency__attribution | -1 | 3044.010 | interrupted |
| tool:mcp__agency__generate | -1 | 3015.062 | interrupted |
| tool:run_command | -1 | 2975.128 | interrupted |
| tool:run_command | -1 | 2968.296 | interrupted |
| tool:mcp__agency__generate | -1 | 2912.280 | interrupted |
| tool:run_command | -1 | 2876.314 | interrupted |
| tool:run_command | -1 | 2853.233 | interrupted |
| tool:run_command | -1 | 2813.553 | interrupted |
| tool:mcp__agency__trace | -1 | 2789.189 | interrupted |
| tool:run_command | -1 | 2760.599 | interrupted |
| tool:run_command | -1 | 2747.002 | interrupted |
| tool:run_command | -1 | 2714.605 | interrupted |
| tool:run_command | -1 | 2694.800 | interrupted |
| tool:run_command | -1 | 2643.903 | interrupted |
| tool:run_command | -1 | 2574.695 | interrupted |
| tool:run_command | -1 | 2545.812 | interrupted |
| tool:run_command | -1 | 2501.344 | interrupted |
| tool:run_command | -1 | 2442.536 | interrupted |
| tool:read_file | -1 | 2435.030 | interrupted |
| tool:mcp__agency__trace | -1 | 2355.887 | interrupted |
| tool:run_command | -1 | 2336.972 | interrupted |
| tool:run_command | -1 | 2263.511 | interrupted |
| tool:run_command | -1 | 2220.422 | interrupted |
| tool:mcp__agency__patch | -1 | 2173.485 | interrupted |
| tool:mcp__agency__patch | -1 | 2145.195 | interrupted |
| tool:run_command | -1 | 2082.932 | interrupted |
| tool:read_file | -1 | 2075.120 | interrupted |
| tool:mcp__agency__generate | -1 | 2057.846 | interrupted |
| tool:run_command | -1 | 2007.699 | interrupted |
| tool:mcp__agency__trace | -1 | 1954.627 | interrupted |
| tool:run_command | -1 | 1906.370 | interrupted |
| tool:run_command | -1 | 1858.460 | interrupted |
| tool:read_file | -1 | 1839.216 | interrupted |
| tool:run_command | -1 | 1794.876 | interrupted |
| tool:run_command | -1 | 1751.051 | interrupted |
| tool:run_command | -1 | 1716.645 | interrupted |
| tool:read_file | -1 | 1629.599 | interrupted |
| tool:read_file | -1 | 1598.741 | interrupted |
| tool:run_command | -1 | 1546.689 | interrupted |
| tool:read_file | -1 | 1529.054 | interrupted |
| tool:run_command | -1 | 1480.856 | interrupted |
| tool:run_command | -1 | 1242.659 | interrupted |
| tool:run_command | -1 | 1107.937 | interrupted |
| tool:run_command | -1 | 995.708 | interrupted |
| tool:run_command | -1 | 952.826 | interrupted |
| tool:run_command | -1 | 897.470 | interrupted |
| tool:read_file | -1 | 870.121 | interrupted |
| tool:mcp__agency__trace | -1 | 816.690 | interrupted |
| tool:run_command | -1 | 761.903 | interrupted |
| tool:run_command | -1 | 686.998 | interrupted |
| tool:run_command | -1 | 677.054 | interrupted |
| tool:run_command | -1 | 664.613 | interrupted |
| tool:run_command | -1 | 655.198 | interrupted |
| tool:run_command | -1 | 647.259 | interrupted |
| tool:run_command | -1 | 635.595 | interrupted |
| tool:run_command | -1 | 603.614 | interrupted |
| tool:run_command | -1 | 563.319 | interrupted |
| tool:run_command | -1 | 503.048 | interrupted |
| tool:run_command | -1 | 453.609 | interrupted |
| tool:run_command | -1 | 408.390 | interrupted |
| tool:run_command | -1 | 362.616 | interrupted |
| tool:run_command | -1 | 333.654 | interrupted |
| tool:run_command | -1 | 285.453 | interrupted |
| tool:run_command | -1 | 244.585 | interrupted |
| tool:read_file | -1 | 232.921 | interrupted |
| tool:mcp__agency__top_activations | -1 | 225.350 | interrupted |
| tool:mcp__agency__top_activations | -1 | 153.979 | interrupted |
| tool:run_command | -1 | 82.344 | interrupted |
| tool:run_command | -1 | 51.340 | interrupted |
| tool:mcp__agency__submit_output | -1 | 19.034 | interrupted |
| tool:mcp__agency__commit_adapter | -1 | 9.651 | interrupted |

## Span metrics

| Label | Completed/started | Failed | Interrupted | Wall (s) | CPU (s) | Blocked (s) | Disk read (MB) | Mean (ms) | p50 (ms) | p95 (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| run:write_lora_adapter | 1/1 | 0 | 0 | 4355.652 | n/a | n/a | 3700.625 | 4355651.581 | 4355651.581 | 4355651.581 |
| engine:execute | 1/1 | 0 | 0 | 4355.632 | 5.417 | 4349.674 | 3700.625 | 4355632.130 | 4355632.130 | 4355632.130 |
| harness:attempt_rpc | 1/1 | 0 | 0 | 4323.706 | 0.176 | 4323.528 | 3700.625 | 4323705.750 | 4323705.750 | 4323705.750 |
| llm:attempt | 125/125 | 0 | 0 | 2827.364 | 8.582 | 2818.721 | 197.810 | 22618.911 | 17621.987 | 55315.978 |
| tool:mcp__agency__top_activations | 10/12 | 0 | 2 | 148.881 | n/a | n/a | 0.484 | 14888.064 | 15084.407 | 16071.448 |
| tool:mcp__agency__generate | 3/9 | 0 | 6 | 26.345 | n/a | n/a | 0.000 | 8781.761 | 4262.334 | 18477.443 |
| run:container_call | 13/13 | 0 | 0 | 25.687 | 0.003 | 25.684 | 0.000 | 1975.949 | 53.707 | 9908.900 |
| teardown:commit | 1/1 | 0 | 0 | 25.319 | 0.008 | 25.311 | 0.000 | 25318.690 | 25318.690 | 25318.690 |
| sandbox:commit | 1/1 | 0 | 0 | 24.993 | 0.005 | 24.988 | 0.000 | 24993.457 | 24993.457 | 24993.457 |
| checkpoint.total | 1/1 | 0 | 0 | 24.974 | 0.004 | 24.970 | 0.000 | 24973.804 | 24973.804 | 24973.804 |
| checkpoint.fs_snapshot | 1/1 | 0 | 0 | 24.971 | 0.003 | 24.967 | 0.000 | 24970.557 | 24970.557 | 24970.557 |
| tool:run_command | 3/83 | 0 | 80 | 14.887 | n/a | n/a | 0.000 | 4962.390 | 233.011 | 13004.820 |
| tool:mcp__agency__trace | 1/5 | 0 | 4 | 10.436 | n/a | n/a | 0.000 | 10435.739 | 10435.739 | 10435.739 |
| tool:mcp__agency__logit_lens | 2/5 | 0 | 3 | 9.635 | n/a | n/a | 0.000 | 4817.522 | 4817.522 | 7451.930 |
| tool:mcp__agency__attribution | 5/6 | 0 | 1 | 6.433 | n/a | n/a | 0.000 | 1286.507 | 386.827 | 3949.212 |
| sandbox:ensure_daemon | 1/1 | 0 | 0 | 3.146 | 0.716 | 2.430 | 0.000 | 3146.406 | 3146.406 | 3146.406 |
| runtime.harness_start | 1/1 | 0 | 0 | 3.146 | 0.715 | 2.430 | 0.000 | 3146.100 | 3146.100 | 3146.100 |
| syscall:connect | 492/492 | 0 | 0 | 2.845 | n/a | n/a | 31.168 | 5.782 | 2.221 | 6.891 |
| tool:mcp__agency__patch | 3/5 | 0 | 2 | 2.388 | n/a | n/a | 0.000 | 796.048 | 796.639 | 797.247 |
| syscall:execve | 809/809 | 0 | 0 | 1.230 | n/a | n/a | 4.588 | 1.520 | 1.242 | 2.057 |
| syscall:sendto | 360/360 | 0 | 0 | 0.973 | n/a | n/a | 2.237 | 2.702 | 2.085 | 3.985 |
| agency:decode_harness_result | 1/1 | 0 | 0 | 0.697 | 0.144 | 0.553 | 0.000 | 697.041 | 697.041 | 697.041 |
| agency:services_close | 1/1 | 0 | 0 | 0.534 | 0.016 | 0.518 | 0.000 | 534.313 | 534.313 | 534.313 |
| tool:mcp__agency__attention | 1/1 | 0 | 0 | 0.432 | n/a | n/a | 0.000 | 432.337 | 432.337 | 432.337 |
| tool:read_file | 2/18 | 0 | 16 | 0.356 | n/a | n/a | 0.005 | 178.166 | 178.166 | 181.040 |
| sandbox:create | 1/1 | 0 | 0 | 0.351 | 0.260 | 0.092 | 0.000 | 351.246 | 351.246 | 351.246 |
| sandbox:start | 1/1 | 0 | 0 | 0.347 | 0.002 | 0.345 | 0.000 | 346.929 | 346.929 | 346.929 |
| runtime.container_create | 1/1 | 0 | 0 | 0.347 | 0.002 | 0.345 | 0.000 | 346.787 | 346.787 | 346.787 |
| sandbox:stop | 1/1 | 0 | 0 | 0.319 | 0.002 | 0.317 | 0.000 | 318.610 | 318.610 | 318.610 |
| tool:mcp__agency__get_current_resources | 1/1 | 0 | 0 | 0.232 | n/a | n/a | 0.000 | 232.147 | 232.147 | 232.147 |
| agency:services_start | 1/1 | 0 | 0 | 0.073 | 0.041 | 0.032 | 0.000 | 72.878 | 72.878 | 72.878 |
| run:detect | 1/1 | 0 | 0 | 0.054 | 0.001 | 0.053 | 0.000 | 53.506 | 53.506 | 53.506 |
| agent:create | 1/1 | 0 | 0 | 0.049 | 0.009 | 0.040 | 0.000 | 48.857 | 48.857 | 48.857 |
| syscall:bind | 4/4 | 0 | 0 | 0.008 | n/a | n/a | 0.000 | 1.904 | 2.058 | 2.235 |
| sync:submission | 1/1 | 0 | 0 | 0.001 | 0.000 | 0.001 | 0.000 | 1.239 | 1.239 | 1.239 |
| sync:container | 13/13 | 0 | 0 | 0.001 | 0.001 | 0.000 | 0.000 | 0.086 | 0.086 | 0.128 |
| sync:scheduler_queue | 1/1 | 0 | 0 | 0.000 | n/a | n/a | 0.000 | 0.169 | 0.169 | 0.169 |
| resolve | 1/1 | 0 | 0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.078 | 0.078 | 0.078 |
| tool:mcp__agency__inspect | 0/1 | 0 | 1 | 0.000 | n/a | n/a | n/a | n/a | n/a | n/a |
| tool:mcp__agency__commit_adapter | 0/1 | 0 | 1 | 0.000 | n/a | n/a | n/a | n/a | n/a | n/a |
| tool:mcp__agency__submit_output | 0/1 | 0 | 1 | 0.000 | n/a | n/a | n/a | n/a | n/a | n/a |
| orchestrator:scheduler | 0/1 | 0 | 1 | 0.000 | n/a | n/a | n/a | n/a | n/a | n/a |
| tool:mcp__agency__token_stats | 0/1 | 0 | 1 | 0.000 | n/a | n/a | n/a | n/a | n/a | n/a |

## Resource metrics

| Metric | Unit | Samples | Mean | Min | Max | Last | Total | Energy |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| dockerd CPU | percent | 4242 | 0.337 | 0.015 | 264.235 | 0.034 | 25.173544 CPU seconds | n/a |
| GPU 0 memory | MB | 4243 | 12060.179 | 11670.000 | 14668.000 | 12038.000 | n/a | n/a |
| GPU 0 power | W | 4243 | 38.420 | 28.457 | 75.304 | 29.877 | n/a | 167365.737 J |
| GPU 0 proc / 4511-108356 / sandbox / ~ / device / GPU-30caf37e-9ee2-a1f8-e88c-a3011caadfcf memory | MB | 4243 | 3219.574 | 3118.000 | 5816.000 | 3186.000 | n/a | n/a |
| GPU 0 proc / 4511-108356 / sandbox / ~ / device / GPU-30caf37e-9ee2-a1f8-e88c-a3011caadfcf estimated power | W | 3136 | 4.554 | 0.000 | 74.238 | 0.000 | n/a | n/a |
| GPU 0 proc / 4511-108356 / sandbox / ~ / device / GPU-30caf37e-9ee2-a1f8-e88c-a3011caadfcf utilization | percent | 3136 | 5.560 | 0.000 | 99.000 | 0.000 | n/a | n/a |
| GPU 0 proc / 4552-110172 / sandbox / ~ / device / GPU-30caf37e-9ee2-a1f8-e88c-a3011caadfcf memory | MB | 4243 | 8358.605 | 8070.000 | 8370.000 | 8370.000 | n/a | n/a |
| GPU 0 proc / 4552-110172 / sandbox / ~ / device / GPU-30caf37e-9ee2-a1f8-e88c-a3011caadfcf estimated power | W | 1003 | 46.894 | 0.000 | 72.863 | 0.000 | n/a | n/a |
| GPU 0 proc / 4552-110172 / sandbox / ~ / device / GPU-30caf37e-9ee2-a1f8-e88c-a3011caadfcf utilization | percent | 1003 | 65.007 | 0.000 | 100.000 | 0.000 | n/a | n/a |
| GPU 0 processes memory | MB | 4243 | 11578.179 | 11188.000 | 14186.000 | 11556.000 | n/a | n/a |
| GPU 0 utilization | percent | 4243 | 20.094 | 0.000 | 100.000 | 0.000 | n/a | n/a |
| host cpu_count | CPUs | 4243 | 4.000 | 4.000 | 4.000 | 4.000 | n/a | n/a |
| host cpu_psi_some_pct | percent of wall time stalled | 4242 | 3.105 | 0.059 | 100.000 | 0.292 | n/a | n/a |
| host cpu_util_pct | percent of all host CPUs | 4242 | 18.083 | 0.000 | 85.222 | 0.251 | n/a | n/a |
| host disk_read_mb_s | MB/s | 4242 | 1.610 | 0.000 | 1536.090 | 0.031 | n/a | n/a |
| host disk_write_mb_s | MB/s | 4242 | 6.191 | 0.000 | 478.174 | 0.000 | n/a | n/a |
| host io_psi_full_pct | percent of wall time stalled | 4242 | 2.599 | 0.000 | 100.000 | 0.024 | n/a | n/a |
| host io_psi_some_pct | percent of wall time stalled | 4242 | 2.716 | 0.000 | 100.000 | 0.024 | n/a | n/a |
| host mem_total_mb | MB | 4243 | 15363.547 | 15363.547 | 15363.547 | 15363.547 | n/a | n/a |
| host mem_used_mb | MB | 4243 | 6265.339 | 1472.098 | 15363.547 | 2089.570 | n/a | n/a |
| host memory_psi_full_pct | percent of wall time stalled | 4242 | 2.062 | 0.000 | 100.000 | 0.000 | n/a | n/a |
| host memory_psi_some_pct | percent of wall time stalled | 4242 | 2.091 | 0.000 | 100.000 | 0.000 | n/a | n/a |
| host net_rx_mb_s | MB/s | 4242 | 0.001 | 0.000 | 0.092 | 0.000 | n/a | n/a |
| host net_tx_mb_s | MB/s | 4242 | 0.027 | 0.000 | 2.444 | 0.000 | n/a | n/a |
| bash lsb_grid_worker.sh (PID 4502) CPU | percent | 4242 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| bash lsb_grid_worker.sh (PID 4502) io read MB/s | MB/s | 4242 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| bash lsb_grid_worker.sh (PID 4502) io write MB/s | MB/s | 4242 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| bash lsb_grid_worker.sh (PID 4502) rss_mb | MB | 4243 | 2.889 | 1.992 | 3.371 | 1.992 | n/a | n/a |
| bash lsb_grid_worker.sh (PID 4502) main thread run-queue wait | percent | 4242 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| bash lsb_grid_worker.sh (PID 4502) vms_mb | MB | 4243 | 7.570 | 7.570 | 7.570 | 7.570 | n/a | n/a |
| Agency harness — python -m lsbench (PID 4511) CPU | percent | 4242 | 8.828 | 0.000 | 271.005 | 0.996 | 390.730000 CPU seconds | n/a |
| Agency harness — python -m lsbench (PID 4511) io read MB/s | MB/s | 4242 | 0.253 | 0.000 | 176.594 | 0.000 | 1980.542969 MB | n/a |
| Agency harness — python -m lsbench (PID 4511) io write MB/s | MB/s | 4242 | 0.712 | 0.000 | 649.785 | 0.047 | 3062.843750 MB | n/a |
| Agency harness — python -m lsbench (PID 4511) rss_mb | MB | 4243 | 2348.161 | 241.266 | 5214.613 | 850.898 | n/a | n/a |
| Agency harness — python -m lsbench (PID 4511) main thread run-queue wait | percent | 4242 | 0.001 | 0.000 | 2.451 | 0.000 | 0.215555 run-queue seconds | n/a |
| Agency harness — python -m lsbench (PID 4511) vms_mb | MB | 4243 | 16488.710 | 13988.000 | 18972.102 | 16770.656 | n/a | n/a |
| Python — vllm (PID 4516) CPU | percent | 4242 | 0.542 | 0.000 | 49.311 | 0.000 | 25.210000 CPU seconds | n/a |
| Python — vllm (PID 4516) io read MB/s | MB/s | 4242 | 0.039 | 0.000 | 104.254 | 0.000 | 654.796875 MB | n/a |
| Python — vllm (PID 4516) io write MB/s | MB/s | 4242 | 0.000 | 0.000 | 0.008 | 0.000 | 0.117188 MB | n/a |
| Python — vllm (PID 4516) rss_mb | MB | 4243 | 1222.838 | 26.004 | 1807.949 | 27.016 | n/a | n/a |
| Python — vllm (PID 4516) main thread run-queue wait | percent | 4242 | 0.021 | 0.000 | 8.919 | 0.000 | 1.375752 run-queue seconds | n/a |
| Python — vllm (PID 4516) vms_mb | MB | 4243 | 11046.239 | 10971.570 | 11048.590 | 11047.590 | n/a | n/a |
| Python — python -c (PID 4551) CPU | percent | 4242 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| Python — python -c (PID 4551) io read MB/s | MB/s | 4242 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| Python — python -c (PID 4551) io write MB/s | MB/s | 4242 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| Python — python -c (PID 4551) rss_mb | MB | 4243 | 8.988 | 2.465 | 12.227 | 2.465 | n/a | n/a |
| Python — python -c (PID 4551) main thread run-queue wait | percent | 4242 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| Python — python -c (PID 4551) vms_mb | MB | 4243 | 19.605 | 19.605 | 19.605 | 19.605 | n/a | n/a |
| VLLM::EngineCore (PID 4552) CPU | percent | 4242 | 5.394 | 0.000 | 293.136 | 1.991 | 255.590000 CPU seconds | n/a |
| VLLM::EngineCore (PID 4552) io read MB/s | MB/s | 4242 | 0.106 | 0.000 | 355.488 | 0.000 | 2070.093750 MB | n/a |
| VLLM::EngineCore (PID 4552) io write MB/s | MB/s | 4242 | 0.000 | 0.000 | 0.004 | 0.000 | 0.027344 MB | n/a |
| VLLM::EngineCore (PID 4552) rss_mb | MB | 4243 | 1627.192 | 144.777 | 2342.324 | 159.820 | n/a | n/a |
| VLLM::EngineCore (PID 4552) main thread run-queue wait | percent | 4242 | 0.042 | 0.000 | 13.453 | 0.000 | 1.785679 run-queue seconds | n/a |
| VLLM::EngineCore (PID 4552) vms_mb | MB | 4243 | 21242.154 | 21235.102 | 21242.488 | 21242.488 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — docker-init (PID 4770) CPU | percent | 4218 | 0.003 | 0.000 | 2.728 | 0.000 | 0.230000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — docker-init (PID 4770) rss_mb | MB | 4219 | 0.440 | 0.043 | 0.551 | 0.176 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — docker-init (PID 4770) main thread run-queue wait | percent | 4218 | 0.003 | 0.000 | 4.595 | 0.000 | 0.203348 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — docker-init (PID 4770) vms_mb | MB | 4219 | 1.039 | 1.039 | 1.039 | 1.039 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — tail (PID 4801) CPU | percent | 4218 | 0.004 | 0.000 | 7.974 | 0.000 | 0.500000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — tail (PID 4801) rss_mb | MB | 4219 | 1.098 | 0.000 | 1.570 | 0.098 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — tail (PID 4801) main thread run-queue wait | percent | 4218 | 0.004 | 0.000 | 3.859 | 0.000 | 0.461471 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — tail (PID 4801) vms_mb | MB | 4219 | 2.883 | 2.883 | 2.883 | 2.883 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 4893) CPU | percent | 4218 | 42.176 | 0.000 | 184.905 | 0.000 | 1810.580000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 4893) rss_mb | MB | 4219 | 96.470 | 3.035 | 163.379 | 123.930 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 4893) main thread run-queue wait | percent | 4218 | 0.000 | 0.000 | 0.014 | 0.000 | 0.000177 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 4893) vms_mb | MB | 4219 | 970.641 | 4.262 | 1042.730 | 972.270 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python -c (PID 4899) CPU | percent | 1 | 101.605 | 101.605 | 101.605 | 101.605 | 1.030000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python -c (PID 4899) rss_mb | MB | 2 | 53.893 | 25.648 | 82.137 | 82.137 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python -c (PID 4899) main thread run-queue wait | percent | 1 | 0.007 | 0.007 | 0.007 | 0.007 | 0.000069 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python -c (PID 4899) vms_mb | MB | 2 | 65.379 | 34.035 | 96.723 | 96.723 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — antigravity (PID 4916) CPU | percent | 4187 | 1.639 | 0.000 | 35.776 | 6.914 | 69.790000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — antigravity (PID 4916) rss_mb | MB | 4188 | 272.075 | 52.137 | 349.629 | 206.574 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — antigravity (PID 4916) main thread run-queue wait | percent | 4187 | 0.000 | 0.000 | 0.155 | 0.000 | 0.001563 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — antigravity (PID 4916) vms_mb | MB | 4188 | 2395.024 | 1964.926 | 2457.070 | 2457.008 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 4949) rss_mb | MB | 1 | 2.711 | 2.711 | 2.711 | 2.711 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 4949) vms_mb | MB | 1 | 3.848 | 3.848 | 3.848 | 3.848 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 4980) rss_mb | MB | 1 | 1.621 | 1.621 | 1.621 | 1.621 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 4980) vms_mb | MB | 1 | 3.848 | 3.848 | 3.848 | 3.848 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python -c (PID 5009) rss_mb | MB | 1 | 19.551 | 19.551 | 19.551 | 19.551 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python -c (PID 5009) vms_mb | MB | 1 | 211.984 | 211.984 | 211.984 | 211.984 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5043) rss_mb | MB | 1 | 1.520 | 1.520 | 1.520 | 1.520 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5043) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5044) rss_mb | MB | 1 | 10.570 | 10.570 | 10.570 | 10.570 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5044) vms_mb | MB | 1 | 15.062 | 15.062 | 15.062 | 15.062 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5188) rss_mb | MB | 1 | 2.762 | 2.762 | 2.762 | 2.762 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5188) vms_mb | MB | 1 | 3.852 | 3.852 | 3.852 | 3.852 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5189) rss_mb | MB | 1 | 22.820 | 22.820 | 22.820 | 22.820 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5189) vms_mb | MB | 1 | 215.371 | 215.371 | 215.371 | 215.371 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5221) rss_mb | MB | 1 | 1.492 | 1.492 | 1.492 | 1.492 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5221) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5222) rss_mb | MB | 1 | 9.688 | 9.688 | 9.688 | 9.688 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5222) vms_mb | MB | 1 | 13.844 | 13.844 | 13.844 | 13.844 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — ls (PID 5231) rss_mb | MB | 1 | 0.000 | 0.000 | 0.000 | 0.000 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — ls (PID 5231) vms_mb | MB | 1 | 0.516 | 0.516 | 0.516 | 0.516 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5400) rss_mb | MB | 1 | 2.738 | 2.738 | 2.738 | 2.738 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5400) vms_mb | MB | 1 | 3.848 | 3.848 | 3.848 | 3.848 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5461) CPU | percent | 69 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5461) rss_mb | MB | 70 | 2.730 | 2.730 | 2.730 | 2.730 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5461) main thread run-queue wait | percent | 69 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5461) vms_mb | MB | 70 | 3.855 | 3.855 | 3.855 | 3.855 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5462) CPU | percent | 69 | 172.642 | 145.114 | 182.911 | 174.018 | 120.170000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5462) rss_mb | MB | 70 | 124.346 | 88.691 | 157.648 | 157.648 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5462) main thread run-queue wait | percent | 69 | 54.225 | 43.314 | 76.404 | 50.150 | 37.744664 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5462) vms_mb | MB | 70 | 348.065 | 309.012 | 782.090 | 782.090 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5466) CPU | percent | 2 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5466) rss_mb | MB | 3 | 1.434 | 1.434 | 1.434 | 1.434 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5466) main thread run-queue wait | percent | 2 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5466) vms_mb | MB | 3 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5467) CPU | percent | 2 | 5.451 | 2.966 | 7.936 | 7.936 | 0.110000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5467) rss_mb | MB | 3 | 15.275 | 9.273 | 21.500 | 21.500 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5467) main thread run-queue wait | percent | 2 | 65.128 | 63.760 | 66.496 | 63.760 | 1.315431 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5467) vms_mb | MB | 3 | 20.237 | 13.551 | 27.074 | 27.074 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5478) rss_mb | MB | 1 | 1.387 | 1.387 | 1.387 | 1.387 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5478) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5479) rss_mb | MB | 1 | 10.539 | 10.539 | 10.539 | 10.539 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5479) vms_mb | MB | 1 | 15.062 | 15.062 | 15.062 | 15.062 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5483) CPU | percent | 1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5483) rss_mb | MB | 2 | 1.586 | 1.586 | 1.586 | 1.586 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5483) main thread run-queue wait | percent | 1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5483) vms_mb | MB | 2 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5484) CPU | percent | 1 | 7.916 | 7.916 | 7.916 | 7.916 | 0.080000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5484) rss_mb | MB | 2 | 18.656 | 15.977 | 21.336 | 21.336 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5484) main thread run-queue wait | percent | 1 | 67.142 | 67.142 | 67.142 | 67.142 | 0.678586 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5484) vms_mb | MB | 2 | 23.797 | 20.602 | 26.992 | 26.992 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5487) rss_mb | MB | 1 | 2.828 | 2.828 | 2.828 | 2.828 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5487) vms_mb | MB | 1 | 3.848 | 3.848 | 3.848 | 3.848 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5488) rss_mb | MB | 1 | 7.633 | 7.633 | 7.633 | 7.633 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5488) vms_mb | MB | 1 | 11.922 | 11.922 | 11.922 | 11.922 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5490) CPU | percent | 1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5490) rss_mb | MB | 2 | 1.605 | 1.605 | 1.605 | 1.605 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5490) main thread run-queue wait | percent | 1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5490) vms_mb | MB | 2 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5491) CPU | percent | 1 | 3.970 | 3.970 | 3.970 | 3.970 | 0.040000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5491) rss_mb | MB | 2 | 12.584 | 8.652 | 16.516 | 16.516 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5491) main thread run-queue wait | percent | 1 | 64.330 | 64.330 | 64.330 | 64.330 | 0.648109 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5491) vms_mb | MB | 2 | 17.846 | 13.551 | 22.141 | 22.141 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5495) CPU | percent | 1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5495) rss_mb | MB | 2 | 1.434 | 1.434 | 1.434 | 1.434 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5495) main thread run-queue wait | percent | 1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5495) vms_mb | MB | 2 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5496) CPU | percent | 1 | 3.976 | 3.976 | 3.976 | 3.976 | 0.040000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5496) rss_mb | MB | 2 | 13.814 | 9.758 | 17.871 | 17.871 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5496) main thread run-queue wait | percent | 1 | 77.431 | 77.431 | 77.431 | 77.431 | 0.779040 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5496) vms_mb | MB | 2 | 18.426 | 13.680 | 23.172 | 23.172 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5498) CPU | percent | 1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5498) rss_mb | MB | 2 | 1.434 | 1.434 | 1.434 | 1.434 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5498) main thread run-queue wait | percent | 1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5498) vms_mb | MB | 2 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5499) CPU | percent | 1 | 1.987 | 1.987 | 1.987 | 1.987 | 0.020000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5499) rss_mb | MB | 2 | 12.943 | 10.492 | 15.395 | 15.395 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5499) main thread run-queue wait | percent | 1 | 52.507 | 52.507 | 52.507 | 52.507 | 0.528465 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5499) vms_mb | MB | 2 | 17.809 | 15.117 | 20.500 | 20.500 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5593) rss_mb | MB | 1 | 1.520 | 1.520 | 1.520 | 1.520 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5593) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5594) rss_mb | MB | 1 | 19.168 | 19.168 | 19.168 | 19.168 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5594) vms_mb | MB | 1 | 24.809 | 24.809 | 24.809 | 24.809 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5603) rss_mb | MB | 1 | 2.602 | 2.602 | 2.602 | 2.602 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5603) vms_mb | MB | 1 | 3.859 | 3.859 | 3.859 | 3.859 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5604) rss_mb | MB | 1 | 18.258 | 18.258 | 18.258 | 18.258 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5604) vms_mb | MB | 1 | 210.973 | 210.973 | 210.973 | 210.973 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5635) rss_mb | MB | 1 | 1.445 | 1.445 | 1.445 | 1.445 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5635) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5636) rss_mb | MB | 1 | 9.590 | 9.590 | 9.590 | 9.590 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5636) vms_mb | MB | 1 | 13.680 | 13.680 | 13.680 | 13.680 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5698) rss_mb | MB | 1 | 1.434 | 1.434 | 1.434 | 1.434 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5698) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5699) rss_mb | MB | 1 | 18.973 | 18.973 | 18.973 | 18.973 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5699) vms_mb | MB | 1 | 24.680 | 24.680 | 24.680 | 24.680 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5728) rss_mb | MB | 1 | 1.387 | 1.387 | 1.387 | 1.387 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5728) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5729) rss_mb | MB | 1 | 16.234 | 16.234 | 16.234 | 16.234 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5729) vms_mb | MB | 1 | 21.848 | 21.848 | 21.848 | 21.848 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5755) rss_mb | MB | 1 | 1.488 | 1.488 | 1.488 | 1.488 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5755) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5756) rss_mb | MB | 1 | 21.879 | 21.879 | 21.879 | 21.879 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5756) vms_mb | MB | 1 | 26.996 | 26.996 | 26.996 | 26.996 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5798) rss_mb | MB | 1 | 1.492 | 1.492 | 1.492 | 1.492 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5798) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5799) rss_mb | MB | 1 | 21.484 | 21.484 | 21.484 | 21.484 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5799) vms_mb | MB | 1 | 27.047 | 27.047 | 27.047 | 27.047 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — antigravity (PID 5836) rss_mb | MB | 1 | 309.738 | 309.738 | 309.738 | 309.738 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — antigravity (PID 5836) vms_mb | MB | 1 | 2391.703 | 2391.703 | 2391.703 | 2391.703 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5863) rss_mb | MB | 1 | 1.445 | 1.445 | 1.445 | 1.445 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5863) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python3 (PID 5864) rss_mb | MB | 1 | 0.000 | 0.000 | 0.000 | 0.000 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python3 (PID 5864) vms_mb | MB | 1 | 0.000 | 0.000 | 0.000 | 0.000 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5902) rss_mb | MB | 1 | 1.387 | 1.387 | 1.387 | 1.387 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5902) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5903) rss_mb | MB | 1 | 20.852 | 20.852 | 20.852 | 20.852 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5903) vms_mb | MB | 1 | 25.836 | 25.836 | 25.836 | 25.836 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5915) CPU | percent | 1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5915) rss_mb | MB | 2 | 2.781 | 2.781 | 2.781 | 2.781 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5915) main thread run-queue wait | percent | 1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5915) vms_mb | MB | 2 | 3.859 | 3.859 | 3.859 | 3.859 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5916) CPU | percent | 1 | 152.040 | 152.040 | 152.040 | 152.040 | 1.530000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5916) rss_mb | MB | 2 | 1267.113 | 1098.316 | 1435.910 | 1098.316 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5916) main thread run-queue wait | percent | 1 | 53.249 | 53.249 | 53.249 | 53.249 | 0.535849 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5916) vms_mb | MB | 2 | 1527.100 | 1322.098 | 1732.102 | 1322.098 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5927) CPU | percent | 3 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5927) rss_mb | MB | 4 | 2.707 | 2.707 | 2.707 | 2.707 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5927) main thread run-queue wait | percent | 3 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5927) vms_mb | MB | 4 | 3.855 | 3.855 | 3.855 | 3.855 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5928) CPU | percent | 3 | 167.612 | 157.983 | 172.547 | 172.305 | 5.070000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5928) rss_mb | MB | 4 | 1960.660 | 1619.797 | 2074.281 | 2074.281 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5928) main thread run-queue wait | percent | 3 | 61.266 | 35.561 | 78.245 | 69.992 | 1.853739 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5928) vms_mb | MB | 4 | 2399.671 | 2298.156 | 2704.215 | 2298.156 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5993) CPU | percent | 1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5993) rss_mb | MB | 2 | 2.812 | 2.812 | 2.812 | 2.812 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5993) main thread run-queue wait | percent | 1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5993) vms_mb | MB | 2 | 3.852 | 3.852 | 3.852 | 3.852 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5994) CPU | percent | 1 | 104.181 | 104.181 | 104.181 | 104.181 | 1.050000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5994) rss_mb | MB | 2 | 526.830 | 18.211 | 1035.449 | 1035.449 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5994) main thread run-queue wait | percent | 1 | 1.223 | 1.223 | 1.223 | 1.223 | 0.012326 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5994) vms_mb | MB | 2 | 734.279 | 210.023 | 1258.535 | 1258.535 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6009) CPU | percent | 34 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6009) rss_mb | MB | 35 | 2.684 | 2.684 | 2.684 | 2.684 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6009) main thread run-queue wait | percent | 34 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6009) vms_mb | MB | 35 | 3.996 | 3.996 | 3.996 | 3.996 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6010) CPU | percent | 34 | 68.481 | 55.592 | 94.969 | 68.487 | 23.460000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6010) rss_mb | MB | 35 | 1100.256 | 10.016 | 1132.598 | 1132.598 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6010) main thread run-queue wait | percent | 34 | 0.475 | 0.065 | 10.409 | 0.095 | 0.163182 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6010) vms_mb | MB | 35 | 1286.399 | 13.727 | 1324.301 | 1324.301 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6036) CPU | percent | 33 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6036) rss_mb | MB | 34 | 2.762 | 2.762 | 2.762 | 2.762 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6036) main thread run-queue wait | percent | 33 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6036) vms_mb | MB | 34 | 3.996 | 3.996 | 3.996 | 3.996 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6037) CPU | percent | 33 | 69.357 | 63.616 | 110.198 | 110.198 | 23.070000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6037) rss_mb | MB | 34 | 165.178 | 160.559 | 310.746 | 310.746 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6037) main thread run-queue wait | percent | 33 | 0.942 | 0.066 | 26.766 | 26.766 | 0.313057 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6037) vms_mb | MB | 34 | 358.553 | 352.199 | 565.211 | 565.211 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6053) CPU | percent | 4 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6053) rss_mb | MB | 5 | 2.844 | 2.844 | 2.844 | 2.844 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6053) main thread run-queue wait | percent | 4 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6053) vms_mb | MB | 5 | 3.992 | 3.992 | 3.992 | 3.992 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6054) CPU | percent | 4 | 97.303 | 48.735 | 137.268 | 127.836 | 3.920000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6054) rss_mb | MB | 5 | 126.991 | 13.945 | 253.996 | 253.996 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6054) main thread run-queue wait | percent | 4 | 28.915 | 0.042 | 52.967 | 44.103 | 1.164996 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6054) vms_mb | MB | 5 | 514.615 | 207.516 | 722.359 | 705.711 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6070) rss_mb | MB | 1 | 2.664 | 2.664 | 2.664 | 2.664 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6070) vms_mb | MB | 1 | 3.855 | 3.855 | 3.855 | 3.855 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6071) rss_mb | MB | 1 | 26.527 | 26.527 | 26.527 | 26.527 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6071) vms_mb | MB | 1 | 218.797 | 218.797 | 218.797 | 218.797 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6079) rss_mb | MB | 1 | 1.441 | 1.441 | 1.441 | 1.441 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6079) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6080) rss_mb | MB | 1 | 20.246 | 20.246 | 20.246 | 20.246 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6080) vms_mb | MB | 1 | 25.055 | 25.055 | 25.055 | 25.055 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6088) rss_mb | MB | 1 | 2.699 | 2.699 | 2.699 | 2.699 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6088) vms_mb | MB | 1 | 3.859 | 3.859 | 3.859 | 3.859 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6089) rss_mb | MB | 1 | 18.609 | 18.609 | 18.609 | 18.609 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6089) vms_mb | MB | 1 | 211.355 | 211.355 | 211.355 | 211.355 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6100) rss_mb | MB | 1 | 1.605 | 1.605 | 1.605 | 1.605 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6100) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6101) rss_mb | MB | 1 | 15.910 | 15.910 | 15.910 | 15.910 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6101) vms_mb | MB | 1 | 20.602 | 20.602 | 20.602 | 20.602 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6128) rss_mb | MB | 1 | 1.410 | 1.410 | 1.410 | 1.410 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6128) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6129) rss_mb | MB | 1 | 16.785 | 16.785 | 16.785 | 16.785 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6129) vms_mb | MB | 1 | 22.141 | 22.141 | 22.141 | 22.141 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6153) rss_mb | MB | 1 | 1.586 | 1.586 | 1.586 | 1.586 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6153) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6154) rss_mb | MB | 1 | 15.223 | 15.223 | 15.223 | 15.223 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6154) vms_mb | MB | 1 | 20.086 | 20.086 | 20.086 | 20.086 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6180) rss_mb | MB | 1 | 1.387 | 1.387 | 1.387 | 1.387 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6180) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6181) rss_mb | MB | 1 | 14.703 | 14.703 | 14.703 | 14.703 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6181) vms_mb | MB | 1 | 20.086 | 20.086 | 20.086 | 20.086 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6183) rss_mb | MB | 1 | 2.832 | 2.832 | 2.832 | 2.832 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6183) vms_mb | MB | 1 | 3.996 | 3.996 | 3.996 | 3.996 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6184) rss_mb | MB | 1 | 113.402 | 113.402 | 113.402 | 113.402 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6184) vms_mb | MB | 1 | 338.191 | 338.191 | 338.191 | 338.191 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6190) rss_mb | MB | 1 | 1.348 | 1.348 | 1.348 | 1.348 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6190) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6191) rss_mb | MB | 1 | 6.039 | 6.039 | 6.039 | 6.039 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6191) vms_mb | MB | 1 | 11.660 | 11.660 | 11.660 | 11.660 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6193) rss_mb | MB | 1 | 1.441 | 1.441 | 1.441 | 1.441 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6193) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6194) rss_mb | MB | 1 | 7.332 | 7.332 | 7.332 | 7.332 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6194) vms_mb | MB | 1 | 11.922 | 11.922 | 11.922 | 11.922 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6255) rss_mb | MB | 1 | 1.492 | 1.492 | 1.492 | 1.492 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6255) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6256) rss_mb | MB | 1 | 19.297 | 19.297 | 19.297 | 19.297 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6256) vms_mb | MB | 1 | 24.789 | 24.789 | 24.789 | 24.789 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6332) rss_mb | MB | 1 | 1.527 | 1.527 | 1.527 | 1.527 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6332) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6333) rss_mb | MB | 1 | 9.379 | 9.379 | 9.379 | 9.379 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6333) vms_mb | MB | 1 | 13.551 | 13.551 | 13.551 | 13.551 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6336) CPU | percent | 7 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6336) rss_mb | MB | 8 | 2.633 | 2.633 | 2.633 | 2.633 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6336) main thread run-queue wait | percent | 7 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6336) vms_mb | MB | 8 | 3.996 | 3.996 | 3.996 | 3.996 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6337) CPU | percent | 7 | 91.424 | 56.774 | 135.764 | 133.664 | 6.490000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6337) rss_mb | MB | 8 | 92.783 | 77.539 | 140.801 | 118.805 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6337) main thread run-queue wait | percent | 7 | 18.422 | 0.110 | 47.880 | 46.924 | 1.300729 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6337) vms_mb | MB | 8 | 300.419 | 268.086 | 403.645 | 341.641 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6367) CPU | percent | 12 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6367) rss_mb | MB | 13 | 2.824 | 2.824 | 2.824 | 2.824 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6367) main thread run-queue wait | percent | 12 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6367) vms_mb | MB | 13 | 3.996 | 3.996 | 3.996 | 3.996 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6368) CPU | percent | 12 | 132.124 | 83.324 | 151.970 | 139.844 | 16.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6368) rss_mb | MB | 13 | 160.316 | 24.391 | 228.891 | 174.875 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6368) main thread run-queue wait | percent | 12 | 46.539 | 4.745 | 66.919 | 50.396 | 5.637096 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6368) vms_mb | MB | 13 | 574.191 | 216.074 | 676.668 | 605.582 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6379) rss_mb | MB | 1 | 1.426 | 1.426 | 1.426 | 1.426 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6379) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6380) rss_mb | MB | 1 | 9.477 | 9.477 | 9.477 | 9.477 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6380) vms_mb | MB | 1 | 13.551 | 13.551 | 13.551 | 13.551 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6394) CPU | percent | 7 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6394) rss_mb | MB | 8 | 2.922 | 2.922 | 2.922 | 2.922 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6394) main thread run-queue wait | percent | 7 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6394) vms_mb | MB | 8 | 4.000 | 4.000 | 4.000 | 4.000 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6395) CPU | percent | 7 | 137.379 | 128.383 | 144.901 | 144.901 | 9.700000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6395) rss_mb | MB | 8 | 78.734 | 14.137 | 92.664 | 92.664 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6395) main thread run-queue wait | percent | 7 | 52.230 | 40.353 | 61.790 | 53.889 | 3.687294 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6395) vms_mb | MB | 8 | 297.715 | 207.676 | 315.160 | 315.160 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6431) CPU | percent | 4 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6431) rss_mb | MB | 5 | 2.812 | 2.812 | 2.812 | 2.812 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6431) main thread run-queue wait | percent | 4 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6431) vms_mb | MB | 5 | 3.992 | 3.992 | 3.992 | 3.992 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6432) CPU | percent | 4 | 84.192 | 78.593 | 94.352 | 94.352 | 3.390000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6432) rss_mb | MB | 5 | 78.188 | 72.867 | 91.008 | 91.008 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6432) main thread run-queue wait | percent | 4 | 10.699 | 7.775 | 14.786 | 14.786 | 0.430771 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6432) vms_mb | MB | 5 | 301.270 | 296.051 | 314.098 | 314.098 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6445) CPU | percent | 216 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6445) rss_mb | MB | 217 | 2.625 | 2.625 | 2.625 | 2.625 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6445) main thread run-queue wait | percent | 216 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6445) vms_mb | MB | 217 | 3.859 | 3.859 | 3.859 | 3.859 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6446) CPU | percent | 216 | 61.296 | 21.858 | 72.240 | 68.524 | 133.800000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6446) rss_mb | MB | 217 | 88.694 | 64.281 | 89.387 | 89.387 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6446) main thread run-queue wait | percent | 216 | 7.932 | 0.059 | 60.021 | 0.095 | 17.311571 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6446) vms_mb | MB | 217 | 311.492 | 287.824 | 311.824 | 311.824 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6454) rss_mb | MB | 1 | 1.336 | 1.336 | 1.336 | 1.336 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6454) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6455) rss_mb | MB | 1 | 15.531 | 15.531 | 15.531 | 15.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6455) vms_mb | MB | 1 | 20.535 | 20.535 | 20.535 | 20.535 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6462) rss_mb | MB | 1 | 1.285 | 1.285 | 1.285 | 1.285 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6462) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6463) rss_mb | MB | 1 | 15.223 | 15.223 | 15.223 | 15.223 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6463) vms_mb | MB | 1 | 20.398 | 20.398 | 20.398 | 20.398 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6474) rss_mb | MB | 1 | 1.422 | 1.422 | 1.422 | 1.422 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6474) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6475) rss_mb | MB | 1 | 7.340 | 7.340 | 7.340 | 7.340 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6475) vms_mb | MB | 1 | 11.922 | 11.922 | 11.922 | 11.922 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6476) CPU | percent | 13 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6476) rss_mb | MB | 14 | 2.898 | 2.898 | 2.898 | 2.898 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6476) main thread run-queue wait | percent | 13 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6476) vms_mb | MB | 14 | 3.859 | 3.859 | 3.859 | 3.859 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6477) CPU | percent | 13 | 101.330 | 58.509 | 114.347 | 114.140 | 13.260000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6477) rss_mb | MB | 14 | 200.969 | 51.410 | 254.215 | 193.281 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6477) main thread run-queue wait | percent | 13 | 43.954 | 17.942 | 60.570 | 45.577 | 5.751711 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6477) vms_mb | MB | 14 | 640.495 | 438.008 | 713.055 | 623.699 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6521) CPU | percent | 10 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6521) rss_mb | MB | 11 | 2.571 | 0.000 | 2.828 | 2.828 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6521) main thread run-queue wait | percent | 10 | 0.004 | 0.000 | 0.035 | 0.000 | 0.000358 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6521) vms_mb | MB | 11 | 3.786 | 1.641 | 4.000 | 4.000 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6522) CPU | percent | 9 | 100.771 | 62.511 | 115.042 | 97.458 | 9.130000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6522) rss_mb | MB | 10 | 181.691 | 58.086 | 251.184 | 102.059 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6522) main thread run-queue wait | percent | 9 | 40.636 | 15.128 | 48.799 | 38.879 | 3.681424 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6522) vms_mb | MB | 10 | 614.379 | 448.457 | 688.488 | 532.594 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6549) rss_mb | MB | 1 | 1.348 | 1.348 | 1.348 | 1.348 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6549) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6550) rss_mb | MB | 1 | 20.223 | 20.223 | 20.223 | 20.223 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6550) vms_mb | MB | 1 | 25.066 | 25.066 | 25.066 | 25.066 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6552) CPU | percent | 131 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6552) rss_mb | MB | 132 | 0.759 | 0.223 | 2.762 | 0.223 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6552) main thread run-queue wait | percent | 131 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6552) vms_mb | MB | 132 | 4.000 | 4.000 | 4.000 | 4.000 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6553) CPU | percent | 131 | 37.850 | 2.098 | 179.492 | 2.098 | 54.390000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6553) rss_mb | MB | 132 | 10944.855 | 1125.945 | 13831.715 | 12898.340 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6553) main thread run-queue wait | percent | 131 | 1.652 | 0.004 | 50.066 | 0.051 | 2.195584 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6553) vms_mb | MB | 132 | 14266.606 | 1347.727 | 23783.812 | 23783.812 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — antigravity (PID 6581) rss_mb | MB | 1 | 123.074 | 123.074 | 123.074 | 123.074 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — antigravity (PID 6581) vms_mb | MB | 1 | 2456.531 | 2456.531 | 2456.531 | 2456.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — antigravity (PID 6591) rss_mb | MB | 1 | 205.203 | 205.203 | 205.203 | 205.203 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — antigravity (PID 6591) vms_mb | MB | 1 | 2456.570 | 2456.570 | 2456.570 | 2456.570 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6594) CPU | percent | 80 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6594) rss_mb | MB | 81 | 2.712 | 0.250 | 2.859 | 0.250 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6594) main thread run-queue wait | percent | 80 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6594) vms_mb | MB | 81 | 3.855 | 3.855 | 3.855 | 3.855 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6595) CPU | percent | 80 | 36.634 | 9.145 | 103.120 | 55.342 | 38.900000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6595) rss_mb | MB | 81 | 12383.414 | 73.871 | 13886.961 | 10520.543 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6595) main thread run-queue wait | percent | 80 | 0.129 | 0.009 | 5.850 | 5.850 | 0.758546 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6595) vms_mb | MB | 81 | 17009.848 | 267.445 | 23760.148 | 23760.148 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — antigravity (PID 6604) rss_mb | MB | 1 | 73.812 | 73.812 | 73.812 | 73.812 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — antigravity (PID 6604) vms_mb | MB | 1 | 2456.539 | 2456.539 | 2456.539 | 2456.539 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — antigravity (PID 6609) rss_mb | MB | 1 | 221.398 | 221.398 | 221.398 | 221.398 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — antigravity (PID 6609) vms_mb | MB | 1 | 2456.570 | 2456.570 | 2456.570 | 2456.570 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6613) CPU | percent | 26 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6613) rss_mb | MB | 27 | 2.738 | 2.738 | 2.738 | 2.738 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6613) main thread run-queue wait | percent | 26 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6613) vms_mb | MB | 27 | 3.855 | 3.855 | 3.855 | 3.855 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6614) CPU | percent | 26 | 169.933 | 146.655 | 181.526 | 173.314 | 44.890000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6614) rss_mb | MB | 27 | 328.670 | 90.484 | 357.441 | 90.484 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6614) main thread run-queue wait | percent | 26 | 53.091 | 42.360 | 74.784 | 54.218 | 14.019532 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6614) vms_mb | MB | 27 | 547.087 | 287.969 | 575.977 | 307.965 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6629) CPU | percent | 4 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6629) rss_mb | MB | 5 | 3.016 | 3.016 | 3.016 | 3.016 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6629) main thread run-queue wait | percent | 4 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6629) vms_mb | MB | 5 | 4.047 | 4.047 | 4.047 | 4.047 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6630) CPU | percent | 4 | 21.789 | 11.886 | 40.719 | 40.719 | 0.880000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6630) rss_mb | MB | 5 | 268.690 | 61.445 | 485.566 | 485.566 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6630) main thread run-queue wait | percent | 4 | 1.660 | 0.013 | 6.562 | 6.562 | 0.066869 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6630) vms_mb | MB | 5 | 482.878 | 290.660 | 708.598 | 708.598 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6671) rss_mb | MB | 1 | 2.797 | 2.797 | 2.797 | 2.797 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6671) vms_mb | MB | 1 | 4.004 | 4.004 | 4.004 | 4.004 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6672) rss_mb | MB | 1 | 14.402 | 14.402 | 14.402 | 14.402 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6672) vms_mb | MB | 1 | 208.746 | 208.746 | 208.746 | 208.746 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6676) rss_mb | MB | 1 | 1.449 | 1.449 | 1.449 | 1.449 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6676) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python3 (PID 6677) rss_mb | MB | 1 | 0.000 | 0.000 | 0.000 | 0.000 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python3 (PID 6677) vms_mb | MB | 1 | 0.000 | 0.000 | 0.000 | 0.000 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6681) rss_mb | MB | 1 | 1.566 | 1.566 | 1.566 | 1.566 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6681) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6682) rss_mb | MB | 1 | 20.340 | 20.340 | 20.340 | 20.340 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6682) vms_mb | MB | 1 | 25.441 | 25.441 | 25.441 | 25.441 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6702) CPU | percent | 2 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6702) rss_mb | MB | 3 | 2.902 | 2.902 | 2.902 | 2.902 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6702) main thread run-queue wait | percent | 2 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6702) vms_mb | MB | 3 | 4.000 | 4.000 | 4.000 | 4.000 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6703) CPU | percent | 2 | 147.066 | 118.369 | 175.763 | 118.369 | 2.970000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6703) rss_mb | MB | 3 | 267.820 | 64.914 | 487.891 | 487.891 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6703) main thread run-queue wait | percent | 2 | 35.668 | 31.621 | 39.715 | 31.621 | 0.720103 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6703) vms_mb | MB | 3 | 503.995 | 311.484 | 728.832 | 728.832 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6716) rss_mb | MB | 1 | 1.566 | 1.566 | 1.566 | 1.566 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6716) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6717) rss_mb | MB | 1 | 14.148 | 14.148 | 14.148 | 14.148 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6717) vms_mb | MB | 1 | 19.906 | 19.906 | 19.906 | 19.906 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6764) rss_mb | MB | 1 | 1.461 | 1.461 | 1.461 | 1.461 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6764) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6765) rss_mb | MB | 1 | 7.141 | 7.141 | 7.141 | 7.141 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6765) vms_mb | MB | 1 | 11.789 | 11.789 | 11.789 | 11.789 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6771) rss_mb | MB | 1 | 2.723 | 2.723 | 2.723 | 2.723 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6771) vms_mb | MB | 1 | 3.852 | 3.852 | 3.852 | 3.852 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6772) rss_mb | MB | 1 | 19.914 | 19.914 | 19.914 | 19.914 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6772) vms_mb | MB | 1 | 211.828 | 211.828 | 211.828 | 211.828 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6790) rss_mb | MB | 1 | 1.488 | 1.488 | 1.488 | 1.488 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6790) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6791) rss_mb | MB | 1 | 9.316 | 9.316 | 9.316 | 9.316 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6791) vms_mb | MB | 1 | 13.551 | 13.551 | 13.551 | 13.551 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6810) rss_mb | MB | 1 | 1.461 | 1.461 | 1.461 | 1.461 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6810) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6811) rss_mb | MB | 1 | 20.133 | 20.133 | 20.133 | 20.133 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6811) vms_mb | MB | 1 | 25.051 | 25.051 | 25.051 | 25.051 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6813) CPU | percent | 3 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6813) rss_mb | MB | 4 | 2.770 | 2.770 | 2.770 | 2.770 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6813) main thread run-queue wait | percent | 3 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6813) vms_mb | MB | 4 | 3.996 | 3.996 | 3.996 | 3.996 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6814) CPU | percent | 3 | 174.249 | 167.486 | 177.816 | 177.816 | 5.270000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6814) rss_mb | MB | 4 | 606.087 | 350.406 | 739.199 | 595.590 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6814) main thread run-queue wait | percent | 3 | 43.748 | 34.427 | 51.564 | 51.564 | 1.322939 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6814) vms_mb | MB | 4 | 825.669 | 564.531 | 960.801 | 816.547 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6823) rss_mb | MB | 1 | 1.406 | 1.406 | 1.406 | 1.406 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6823) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6824) rss_mb | MB | 1 | 8.051 | 8.051 | 8.051 | 8.051 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6824) vms_mb | MB | 1 | 12.922 | 12.922 | 12.922 | 12.922 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6826) rss_mb | MB | 1 | 2.609 | 2.609 | 2.609 | 2.609 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6826) vms_mb | MB | 1 | 3.992 | 3.992 | 3.992 | 3.992 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6827) rss_mb | MB | 1 | 361.672 | 361.672 | 361.672 | 361.672 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6827) vms_mb | MB | 1 | 577.074 | 577.074 | 577.074 | 577.074 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6836) rss_mb | MB | 1 | 1.449 | 1.449 | 1.449 | 1.449 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6836) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6837) rss_mb | MB | 1 | 14.488 | 14.488 | 14.488 | 14.488 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6837) vms_mb | MB | 1 | 19.957 | 19.957 | 19.957 | 19.957 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6839) rss_mb | MB | 1 | 2.746 | 2.746 | 2.746 | 2.746 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6839) vms_mb | MB | 1 | 4.004 | 4.004 | 4.004 | 4.004 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6840) rss_mb | MB | 1 | 411.723 | 411.723 | 411.723 | 411.723 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6840) vms_mb | MB | 1 | 619.355 | 619.355 | 619.355 | 619.355 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6845) rss_mb | MB | 1 | 1.395 | 1.395 | 1.395 | 1.395 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6845) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6846) rss_mb | MB | 1 | 15.406 | 15.406 | 15.406 | 15.406 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6846) vms_mb | MB | 1 | 20.535 | 20.535 | 20.535 | 20.535 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6854) rss_mb | MB | 1 | 2.789 | 2.789 | 2.789 | 2.789 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6854) vms_mb | MB | 1 | 3.992 | 3.992 | 3.992 | 3.992 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6855) rss_mb | MB | 1 | 198.605 | 198.605 | 198.605 | 198.605 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6855) vms_mb | MB | 1 | 392.656 | 392.656 | 392.656 | 392.656 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6868) rss_mb | MB | 1 | 3.066 | 3.066 | 3.066 | 3.066 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6868) vms_mb | MB | 1 | 3.996 | 3.996 | 3.996 | 3.996 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6869) rss_mb | MB | 1 | 285.477 | 285.477 | 285.477 | 285.477 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6869) vms_mb | MB | 1 | 500.531 | 500.531 | 500.531 | 500.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6896) rss_mb | MB | 1 | 2.820 | 2.820 | 2.820 | 2.820 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6896) vms_mb | MB | 1 | 3.996 | 3.996 | 3.996 | 3.996 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6897) rss_mb | MB | 1 | 20.043 | 20.043 | 20.043 | 20.043 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6897) vms_mb | MB | 1 | 212.168 | 212.168 | 212.168 | 212.168 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6911) rss_mb | MB | 1 | 2.801 | 2.801 | 2.801 | 2.801 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6911) vms_mb | MB | 1 | 3.855 | 3.855 | 3.855 | 3.855 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6912) rss_mb | MB | 1 | 121.082 | 121.082 | 121.082 | 121.082 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6912) vms_mb | MB | 1 | 377.566 | 377.566 | 377.566 | 377.566 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6926) CPU | percent | 1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6926) rss_mb | MB | 2 | 2.777 | 2.777 | 2.777 | 2.777 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6926) main thread run-queue wait | percent | 1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6926) vms_mb | MB | 2 | 4.000 | 4.000 | 4.000 | 4.000 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6927) CPU | percent | 1 | 148.486 | 148.486 | 148.486 | 148.486 | 1.500000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6927) rss_mb | MB | 2 | 113.967 | 68.477 | 159.457 | 68.477 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6927) main thread run-queue wait | percent | 1 | 43.996 | 43.996 | 43.996 | 43.996 | 0.444442 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6927) vms_mb | MB | 2 | 338.592 | 290.910 | 386.273 | 290.910 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6936) rss_mb | MB | 1 | 1.566 | 1.566 | 1.566 | 1.566 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6936) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6937) rss_mb | MB | 1 | 9.578 | 9.578 | 9.578 | 9.578 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6937) vms_mb | MB | 1 | 13.680 | 13.680 | 13.680 | 13.680 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6945) rss_mb | MB | 1 | 1.488 | 1.488 | 1.488 | 1.488 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6945) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6946) rss_mb | MB | 1 | 0.000 | 0.000 | 0.000 | 0.000 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6946) vms_mb | MB | 1 | 0.387 | 0.387 | 0.387 | 0.387 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6960) rss_mb | MB | 1 | 1.238 | 1.238 | 1.238 | 1.238 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6960) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6961) rss_mb | MB | 1 | 18.586 | 18.586 | 18.586 | 18.586 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6961) vms_mb | MB | 1 | 24.223 | 24.223 | 24.223 | 24.223 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6966) rss_mb | MB | 1 | 1.309 | 1.309 | 1.309 | 1.309 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6966) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6967) rss_mb | MB | 1 | 15.824 | 15.824 | 15.824 | 15.824 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6967) vms_mb | MB | 1 | 20.848 | 20.848 | 20.848 | 20.848 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 7001) rss_mb | MB | 1 | 2.566 | 2.566 | 2.566 | 2.566 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 7001) vms_mb | MB | 1 | 3.988 | 3.988 | 3.988 | 3.988 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 7002) rss_mb | MB | 1 | 20.062 | 20.062 | 20.062 | 20.062 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 7002) vms_mb | MB | 1 | 211.848 | 211.848 | 211.848 | 211.848 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 7032) rss_mb | MB | 1 | 2.668 | 2.668 | 2.668 | 2.668 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 7032) vms_mb | MB | 1 | 3.992 | 3.992 | 3.992 | 3.992 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 7033) rss_mb | MB | 1 | 82.141 | 82.141 | 82.141 | 82.141 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 7033) vms_mb | MB | 1 | 319.062 | 319.062 | 319.062 | 319.062 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 7046) rss_mb | MB | 1 | 1.461 | 1.461 | 1.461 | 1.461 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 7046) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 7047) rss_mb | MB | 1 | 16.020 | 16.020 | 16.020 | 16.020 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 7047) vms_mb | MB | 1 | 21.848 | 21.848 | 21.848 | 21.848 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 7060) rss_mb | MB | 1 | 1.453 | 1.453 | 1.453 | 1.453 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 7060) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 7061) rss_mb | MB | 1 | 17.051 | 17.051 | 17.051 | 17.051 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 7061) vms_mb | MB | 1 | 22.141 | 22.141 | 22.141 | 22.141 | n/a | n/a |
| docker inspect (PID 7077) rss_mb | MB | 1 | 30.000 | 30.000 | 30.000 | 30.000 | n/a | n/a |
| docker inspect (PID 7077) vms_mb | MB | 1 | 1843.770 | 1843.770 | 1843.770 | 1843.770 | n/a | n/a |
| docker commit (PID 7094) CPU | percent | 23 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| docker commit (PID 7094) io read MB/s | MB/s | 23 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| docker commit (PID 7094) io write MB/s | MB/s | 23 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| docker commit (PID 7094) rss_mb | MB | 24 | 29.812 | 29.812 | 29.812 | 29.812 | n/a | n/a |
| docker commit (PID 7094) main thread run-queue wait | percent | 23 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| docker commit (PID 7094) vms_mb | MB | 24 | 1843.270 | 1843.270 | 1843.270 | 1843.270 | n/a | n/a |
| sandbox sandbox_agent_lsb-antigravity_0000_0000 CPU | percent | 4218 | 57.244 | 0.000 | 302.145 | 0.000 | 2467.490526 CPU seconds | n/a |
| sandbox sandbox_agent_lsb-antigravity_0000_0000 cpu_psi_full_pct | percent of wall time stalled | 4218 | 2.108 | 0.000 | 50.624 | 0.000 | n/a | n/a |
| sandbox sandbox_agent_lsb-antigravity_0000_0000 cpu_psi_some_pct | percent of wall time stalled | 4218 | 2.755 | 0.000 | 75.091 | 0.000 | n/a | n/a |
| sandbox sandbox_agent_lsb-antigravity_0000_0000 io_psi_full_pct | percent of wall time stalled | 4218 | 1.421 | 0.000 | 100.000 | 0.000 | n/a | n/a |
| sandbox sandbox_agent_lsb-antigravity_0000_0000 io_psi_some_pct | percent of wall time stalled | 4218 | 1.446 | 0.000 | 100.000 | 0.000 | n/a | n/a |
| sandbox sandbox_agent_lsb-antigravity_0000_0000 io read MB/s | MB/s | 4218 | 0.581 | 0.000 | 193.389 | 0.000 | 3700.625000 MB | n/a |
| sandbox sandbox_agent_lsb-antigravity_0000_0000 io write MB/s | MB/s | 4218 | 4.136 | 0.000 | 438.371 | 0.000 | 20115.796875 MB | n/a |
| sandbox sandbox_agent_lsb-antigravity_0000_0000 memory | MB | 4219 | 1249.346 | 17.223 | 14021.441 | 1476.910 | n/a | n/a |
| sandbox sandbox_agent_lsb-antigravity_0000_0000 memory_psi_full_pct | percent of wall time stalled | 4218 | 1.297 | 0.000 | 85.712 | 0.000 | n/a | n/a |
| sandbox sandbox_agent_lsb-antigravity_0000_0000 memory_psi_some_pct | percent of wall time stalled | 4218 | 1.304 | 0.000 | 85.973 | 0.000 | n/a | n/a |
| sandbox sandbox_agent_lsb-antigravity_0000_0000 net rx MB/s | MB/s | 4218 | 0.000 | 0.000 | 0.006 | 0.000 | 0.380857 MB | n/a |
| sandbox sandbox_agent_lsb-antigravity_0000_0000 net tx MB/s | MB/s | 4218 | 0.005 | 0.000 | 0.458 | 0.000 | 19.536144 MB | n/a |
| workload total CPU | percent | 4242 | 14.658 | 1.296 | 269.110 | 2.294 | 671.776143 CPU seconds | n/a |
| workload total memory | MB | 4243 | 4491.749 | 203.113 | 9215.684 | 934.625 | n/a | n/a |

## GPU lease metrics

_No GPU leases were recorded._
