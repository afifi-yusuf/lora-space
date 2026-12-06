# agprof summary

- Duration: **2191.042 s**
- Runs: **1/1 completed**, 1 succeeded, 0 failed, 0 interrupted
- Completed throughput: **0.000 runs/s**
- LLM: **76 calls**, 76 succeeded, 0 failed, 0 interrupted, n/a reported retries, 1620.853 s total wait
- Tools: **52/121 completed**, 0 failed, 69 interrupted
- Automatic Python calls: **disabled**
- Raw resource samples: **203072** at 1.963 Hz effective (1 Hz configured)
- GPU sampling: **available** (requested)

## Run, LLM, and tool metrics

| Metric | Value |
|---|---:|
| Run latency p50 / p95 | 2176550.065 / 2176550.065 ms |
| LLM latency p50 / p95 | 15429.186 / 61787.951 ms |
| LLM TTFT p50 / p95 | 4279.535 / 10508.994 ms |
| LLM input / output tokens | 13099745 / 178738 |
| LLM output throughput | n/a tokens/s |
| LLM attempts | 76 total, 76 succeeded, 0 failed, 0 interrupted |
| Tool latency p50 / p95 | n/a / n/a ms |

### Tool outcomes


### Coverage

Tool latency percentiles include exact intervals only; other timings are separated in JSON.
Unknown tool outcomes: 0. Missing measurements are not zero.
Resources are sampled; per-process GPU power is estimated. Telemetry is not lossless.
Telemetry errors: {"unmatched_completions": 69}
- antigravity: {"automatic_functions": "host_only", "llm": "host_observed", "reason": "External harness internals require cooperative events; no transcript timing inference.", "retries": "unavailable", "tools": "admission_completion_boundaries", "turns": "unavailable"}
| Tool | Completed/started | Succeeded | Failed | Interrupted | p50 latency | p95 latency |
|---|---:|---:|---:|---:|---:|---:|
| manage_task | 0/1 | 0 | 0 | 1 | n/a | n/a |
| mcp__agency__attention | 1/2 | 1 | 0 | 1 | n/a | n/a |
| mcp__agency__attribution | 5/6 | 5 | 0 | 1 | n/a | n/a |
| mcp__agency__commit_adapter | 1/1 | 1 | 0 | 0 | n/a | n/a |
| mcp__agency__generate | 8/10 | 8 | 0 | 2 | n/a | n/a |
| mcp__agency__inspect | 1/2 | 1 | 0 | 1 | n/a | n/a |
| mcp__agency__inspect_module_inputs | 2/2 | 2 | 0 | 0 | n/a | n/a |
| mcp__agency__logit_lens | 2/3 | 2 | 0 | 1 | n/a | n/a |
| mcp__agency__patch | 7/10 | 7 | 0 | 3 | n/a | n/a |
| mcp__agency__submit_output | 1/1 | 1 | 0 | 0 | n/a | n/a |
| mcp__agency__token_stats | 1/1 | 1 | 0 | 0 | n/a | n/a |
| mcp__agency__top_activations | 7/9 | 7 | 0 | 2 | n/a | n/a |
| mcp__agency__trace | 4/8 | 4 | 0 | 4 | n/a | n/a |
| read_file | 0/5 | 0 | 0 | 5 | n/a | n/a |
| run_command | 11/47 | 11 | 0 | 36 | n/a | n/a |
| update_steps | 0/6 | 0 | 0 | 6 | n/a | n/a |
| write_file | 1/7 | 1 | 0 | 6 | n/a | n/a |

## Workload aggregate

| CPU avg | CPU peak | CPU time | Memory avg | Memory peak | Disk read | Disk write |
|---:|---:|---:|---:|---:|---:|---:|
| 15.348% | 353.530% | 338.439 s | 5281.217 MB | 6892.922 MB | n/a MB | n/a MB |

## Per-process metrics

| Process | PID | Sandbox | Samples | CPU avg | CPU peak | CPU time | RSS avg | RSS peak | VMS avg | VMS peak | Disk read | Disk write |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| docker-init | 4263 | sandbox_agent_lsb-antigravity_0000_0000 | 2158 | 0.001% | 0.995% | 0.030 s | 0.551 MB | 0.551 MB | 1.039 MB | 1.039 MB | n/a MB | n/a MB |
| python | 4043 |  | 2172 | 0.000% | 0.000% | 0.000 s | 11.706 MB | 12.336 MB | 19.605 MB | 19.605 MB | 0.000000 MB | 0.000000 MB |
| lsb_grid_worker | 3995 |  | 2172 | 0.000% | 0.000% | 0.000 s | 3.233 MB | 3.332 MB | 7.570 MB | 7.570 MB | 0.000000 MB | 0.000000 MB |
| python | 4004 |  | 2172 | 11.608% | 352.570% | 256.470 s | 2654.162 MB | 4235.434 MB | 15794.957 MB | 18243.344 MB | 288.046875 MB | 1036.695312 MB |
| python3 | 4391 | sandbox_agent_lsb-antigravity_0000_0000 | 2 | 99.991% | 99.991% | 1.020 s | 38.850 MB | 68.504 MB | 45.037 MB | 76.793 MB | n/a MB | n/a MB |
| vllm | 4009 |  | 2172 | 0.399% | 8.932% | 8.740 s | 1651.723 MB | 1775.809 MB | 11013.476 MB | 11015.801 MB | 0.136719 MB | 0.066406 MB |
| tail | 4295 | sandbox_agent_lsb-antigravity_0000_0000 | 2158 | 0.002% | 0.995% | 0.040 s | 1.348 MB | 1.562 MB | 2.883 MB | 2.883 MB | n/a MB | n/a MB |
| bash | 4385 | sandbox_agent_lsb-antigravity_0000_0000 | 2158 | 36.984% | 83.674% | 804.230 s | 94.859 MB | 124.082 MB | 969.362 MB | 990.859 MB | n/a MB | n/a MB |
| VLLM::EngineCor | 4044 |  | 2172 | 3.331% | 69.522% | 73.010 s | 2165.207 MB | 2322.070 MB | 21268.119 MB | 21268.203 MB | 0.105469 MB | 0.011719 MB |
| antigravity | 4399 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 169.094 MB | 169.094 MB | 1964.922 MB | 1964.922 MB | n/a MB | n/a MB |
| antigravity | 4408 | sandbox_agent_lsb-antigravity_0000_0000 | 2128 | 1.711% | 25.594% | 36.710 s | 292.026 MB | 333.863 MB | 2343.964 MB | 2386.949 MB | n/a MB | n/a MB |
| python3 | 4547 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 9.402 MB | 9.402 MB | 23.109 MB | 23.109 MB | n/a MB | n/a MB |
| python3 | 4573 | sandbox_agent_lsb-antigravity_0000_0000 | 2 | 95.992% | 95.992% | 0.970 s | 1132.416 MB | 2250.965 MB | 1448.221 MB | 2688.957 MB | n/a MB | n/a MB |
| python3 | 4600 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 7.410 MB | 7.410 MB | 11.922 MB | 11.922 MB | n/a MB | n/a MB |
| sh | 4599 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.605 MB | 1.605 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 4827 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 20.270 MB | 20.270 MB | 25.191 MB | 25.191 MB | n/a MB | n/a MB |
| sh | 4826 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.488 MB | 1.488 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| sh | 4845 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.605 MB | 1.605 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 4846 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 15.711 MB | 15.711 MB | 20.602 MB | 20.602 MB | n/a MB | n/a MB |
| python3 | 4849 | sandbox_agent_lsb-antigravity_0000_0000 | 20 | 175.855% | 179.320% | 33.700 s | 120.719 MB | 135.766 MB | 339.826 MB | 353.125 MB | n/a MB | n/a MB |
| python3 | 4890 | sandbox_agent_lsb-antigravity_0000_0000 | 21 | 99.759% | 100.483% | 20.060 s | 10.734 MB | 10.734 MB | 13.910 MB | 13.910 MB | n/a MB | n/a MB |
| python3 | 4895 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 14.719 MB | 14.719 MB | 20.086 MB | 20.086 MB | n/a MB | n/a MB |
| sh | 4894 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.496 MB | 1.496 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 4911 | sandbox_agent_lsb-antigravity_0000_0000 | 4 | 99.992% | 100.379% | 3.020 s | 10.758 MB | 10.789 MB | 14.738 MB | 14.988 MB | n/a MB | n/a MB |
| python3 | 4963 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 6.871 MB | 6.871 MB | 11.660 MB | 11.660 MB | n/a MB | n/a MB |
| sh | 4962 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.484 MB | 1.484 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| sh | 4990 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.445 MB | 1.445 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 4991 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 0.000 MB | 0.000 MB | 0.000 MB | 0.000 MB | n/a MB | n/a MB |
| python3 | 5012 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 20.277 MB | 20.277 MB | 25.320 MB | 25.320 MB | n/a MB | n/a MB |
| sh | 5011 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.426 MB | 1.426 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5055 | sandbox_agent_lsb-antigravity_0000_0000 | 12 | 99.803% | 100.481% | 11.040 s | 10.939 MB | 11.090 MB | 14.426 MB | 14.957 MB | n/a MB | n/a MB |
| python3 | 5121 | sandbox_agent_lsb-antigravity_0000_0000 | 30 | 99.897% | 100.502% | 29.130 s | 11.205 MB | 11.566 MB | 15.049 MB | 15.203 MB | n/a MB | n/a MB |
| bash | 5189 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.695 MB | 2.695 MB | 3.852 MB | 3.852 MB | n/a MB | n/a MB |
| python3 | 5190 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 5.016 MB | 5.016 MB | 11.512 MB | 11.512 MB | n/a MB | n/a MB |
| python3 | 5201 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 15.340 MB | 15.340 MB | 20.398 MB | 20.398 MB | n/a MB | n/a MB |
| sh | 5200 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.586 MB | 1.586 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| sh | 5275 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.445 MB | 1.445 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5276 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 21.875 MB | 21.875 MB | 26.988 MB | 26.988 MB | n/a MB | n/a MB |
| sh | 5322 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.434 MB | 1.434 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5323 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 14.828 MB | 14.828 MB | 20.086 MB | 20.086 MB | n/a MB | n/a MB |
| bash | 5341 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.793 MB | 2.793 MB | 3.859 MB | 3.859 MB | n/a MB | n/a MB |
| python3 | 5342 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 322.289 MB | 322.289 MB | 794.070 MB | 794.070 MB | n/a MB | n/a MB |
| python3 | 5352 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 14.684 MB | 14.684 MB | 20.086 MB | 20.086 MB | n/a MB | n/a MB |
| sh | 5351 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.520 MB | 1.520 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| sh | 5358 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.410 MB | 1.410 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5359 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 14.457 MB | 14.457 MB | 20.086 MB | 20.086 MB | n/a MB | n/a MB |
| python3 | 5377 | sandbox_agent_lsb-antigravity_0000_0000 | 2 | 99.437% | 99.437% | 1.000 s | 10.609 MB | 10.609 MB | 13.789 MB | 13.789 MB | n/a MB | n/a MB |
| bash | 5376 | sandbox_agent_lsb-antigravity_0000_0000 | 2 | 0.000% | 0.000% | 0.000 s | 2.656 MB | 2.656 MB | 3.855 MB | 3.855 MB | n/a MB | n/a MB |
| sh | 5388 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.445 MB | 1.445 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5389 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 5.223 MB | 5.223 MB | 11.512 MB | 11.512 MB | n/a MB | n/a MB |
| bash | 5404 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.562 MB | 2.562 MB | 3.852 MB | 3.852 MB | n/a MB | n/a MB |
| python3 | 5405 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 25.332 MB | 25.332 MB | 217.539 MB | 217.539 MB | n/a MB | n/a MB |
| bash | 5417 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.797 MB | 2.797 MB | 3.855 MB | 3.855 MB | n/a MB | n/a MB |
| python3 | 5418 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 17.324 MB | 17.324 MB | 209.719 MB | 209.719 MB | n/a MB | n/a MB |
| python3 | 5428 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 9.840 MB | 9.840 MB | 13.680 MB | 13.680 MB | n/a MB | n/a MB |
| sh | 5427 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.445 MB | 1.445 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| bash | 5441 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.645 MB | 2.645 MB | 3.855 MB | 3.855 MB | n/a MB | n/a MB |
| python3 | 5442 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 8.766 MB | 8.766 MB | 13.199 MB | 13.199 MB | n/a MB | n/a MB |
| sh | 5526 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.586 MB | 1.586 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5527 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 15.844 MB | 15.844 MB | 20.602 MB | 20.602 MB | n/a MB | n/a MB |
| sh | 5552 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.340 MB | 1.340 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5553 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 10.699 MB | 10.699 MB | 15.273 MB | 15.273 MB | n/a MB | n/a MB |
| sh | 5563 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.434 MB | 1.434 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5564 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 20.809 MB | 20.809 MB | 25.574 MB | 25.574 MB | n/a MB | n/a MB |
| python3 | 5579 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 8.898 MB | 8.898 MB | 13.551 MB | 13.551 MB | n/a MB | n/a MB |
| sh | 5578 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.340 MB | 1.340 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| sh | 5621 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.434 MB | 1.434 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5622 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 7.715 MB | 7.715 MB | 13.023 MB | 13.023 MB | n/a MB | n/a MB |
| antigravity | 5627 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 325.156 MB | 325.156 MB | 2386.199 MB | 2386.199 MB | n/a MB | n/a MB |
| python3 | 5659 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 14.867 MB | 14.867 MB | 20.086 MB | 20.086 MB | n/a MB | n/a MB |
| sh | 5658 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.355 MB | 1.355 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5694 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 17.008 MB | 17.008 MB | 22.141 MB | 22.141 MB | n/a MB | n/a MB |
| sh | 5693 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.348 MB | 1.348 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5697 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 492.742 MB | 492.742 MB | 762.043 MB | 762.043 MB | n/a MB | n/a MB |
| sh | 5711 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.461 MB | 1.461 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5712 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 4.777 MB | 4.777 MB | 10.000 MB | 10.000 MB | n/a MB | n/a MB |
| python3 | 5715 | sandbox_agent_lsb-antigravity_0000_0000 | 35 | 167.873% | 179.761% | 57.540 s | 1406.283 MB | 1569.922 MB | 1630.518 MB | 1783.754 MB | n/a MB | n/a MB |
| python3 | 5733 | sandbox_agent_lsb-antigravity_0000_0000 | 38 | 167.647% | 187.479% | 62.500 s | 1414.541 MB | 1635.586 MB | 1648.074 MB | 1848.801 MB | n/a MB | n/a MB |
| bash | 5732 | sandbox_agent_lsb-antigravity_0000_0000 | 38 | 0.000% | 0.000% | 0.000 s | 2.734 MB | 2.734 MB | 3.859 MB | 3.859 MB | n/a MB | n/a MB |
| python3 | 5756 | sandbox_agent_lsb-antigravity_0000_0000 | 38 | 150.676% | 184.732% | 56.580 s | 3425.586 MB | 8030.836 MB | 3725.209 MB | 8316.059 MB | n/a MB | n/a MB |
| antigravity | 5763 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 140.285 MB | 140.285 MB | 2386.480 MB | 2386.480 MB | n/a MB | n/a MB |
| python3 | 5771 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 9.406 MB | 9.406 MB | 13.551 MB | 13.551 MB | n/a MB | n/a MB |
| sh | 5770 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.293 MB | 1.293 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5815 | sandbox_agent_lsb-antigravity_0000_0000 | 4 | 17.349% | 26.533% | 0.530 s | 667.514 MB | 1784.402 MB | 1121.001 MB | 2212.254 MB | n/a MB | n/a MB |
| bash | 5814 | sandbox_agent_lsb-antigravity_0000_0000 | 4 | 0.000% | 0.000% | 0.000 s | 2.680 MB | 2.680 MB | 3.992 MB | 3.992 MB | n/a MB | n/a MB |
| python3 | 5830 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 9.742 MB | 9.742 MB | 13.680 MB | 13.680 MB | n/a MB | n/a MB |
| sh | 5829 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.359 MB | 1.359 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| sh | 5837 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.348 MB | 1.348 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5838 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 14.938 MB | 14.938 MB | 20.086 MB | 20.086 MB | n/a MB | n/a MB |
| sh | 5845 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.355 MB | 1.355 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5846 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 9.676 MB | 9.676 MB | 13.680 MB | 13.680 MB | n/a MB | n/a MB |
| sh | 5855 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.355 MB | 1.355 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5864 | sandbox_agent_lsb-antigravity_0000_0000 | 60 | 106.024% | 177.834% | 63.920 s | 6259.270 MB | 11985.441 MB | 6766.208 MB | 12333.035 MB | n/a MB | n/a MB |
| python3 | 5872 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 21.125 MB | 21.125 MB | 25.844 MB | 25.844 MB | n/a MB | n/a MB |
| sh | 5871 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.391 MB | 1.391 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5894 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 16.844 MB | 16.844 MB | 22.141 MB | 22.141 MB | n/a MB | n/a MB |
| sh | 5893 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.242 MB | 1.242 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| sh | 5902 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.469 MB | 1.469 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5903 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 8.719 MB | 8.719 MB | 13.551 MB | 13.551 MB | n/a MB | n/a MB |
| python3 | 5907 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 10.645 MB | 10.645 MB | 15.301 MB | 15.301 MB | n/a MB | n/a MB |
| sh | 5906 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.355 MB | 1.355 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| docker | 5936 |  | 1 | n/a% | n/a% | n/a s | 29.562 MB | 29.562 MB | 1907.332 MB | 1907.332 MB | n/a MB | n/a MB |
| docker | 5953 |  | 23 | 0.000% | 0.000% | 0.000 s | 28.867 MB | 28.867 MB | 1770.953 MB | 1770.953 MB | 0.000000 MB | 0.000000 MB |

## GPU metrics

| GPU | Util avg | Util peak | VRAM avg | VRAM peak | Power avg | Power peak | Energy |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 8.152% | 100.000% | 11977.663 MB | 12896.000 MB | 32.854 W | 73.734 W | 71960.902 J |

## Sandbox metrics

| Sandbox | CPU avg | CPU peak | CPU time | Memory avg | Memory peak | Disk read | Disk write | Net receive | Net transmit |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| sandbox_agent_lsb-antigravity_0000_0000 | 56.267% | 212.205% | 1224.632 s | 645.225 MB | 12373.648 MB | 989.921875 MB | 423.757812 MB | 0.251801 MB | 13.556528 MB |

## Incomplete spans

| Label | Thread | Elapsed at stop (s) | Outcome |
|---|---:|---:|---|
| orchestrator:scheduler | 4152 | 2190.980 | interrupted |
| tool:run_command | -1 | 2134.585 | interrupted |
| tool:run_command | -1 | 2115.476 | interrupted |
| tool:read_file | -1 | 2109.898 | interrupted |
| tool:update_steps | -1 | 2082.003 | interrupted |
| tool:run_command | -1 | 2064.249 | interrupted |
| tool:run_command | -1 | 2050.829 | interrupted |
| tool:run_command | -1 | 2035.971 | interrupted |
| tool:read_file | -1 | 2028.028 | interrupted |
| tool:read_file | -1 | 2024.066 | interrupted |
| tool:mcp__agency__generate | -1 | 1999.906 | interrupted |
| tool:run_command | -1 | 1939.535 | interrupted |
| tool:run_command | -1 | 1934.132 | interrupted |
| tool:run_command | -1 | 1919.385 | interrupted |
| tool:write_file | -1 | 1857.678 | interrupted |
| tool:run_command | -1 | 1841.443 | interrupted |
| tool:manage_task | -1 | 1820.712 | interrupted |
| tool:run_command | -1 | 1811.891 | interrupted |
| tool:run_command | -1 | 1793.497 | interrupted |
| tool:run_command | -1 | 1786.459 | interrupted |
| tool:run_command | -1 | 1758.241 | interrupted |
| tool:update_steps | -1 | 1689.006 | interrupted |
| tool:run_command | -1 | 1648.580 | interrupted |
| tool:write_file | -1 | 1638.569 | interrupted |
| tool:run_command | -1 | 1554.095 | interrupted |
| tool:run_command | -1 | 1520.595 | interrupted |
| tool:update_steps | -1 | 1456.081 | interrupted |
| tool:run_command | -1 | 1434.124 | interrupted |
| tool:run_command | -1 | 1427.861 | interrupted |
| tool:run_command | -1 | 1421.490 | interrupted |
| tool:run_command | -1 | 1414.617 | interrupted |
| tool:mcp__agency__logit_lens | -1 | 1398.681 | interrupted |
| tool:run_command | -1 | 1387.566 | interrupted |
| tool:read_file | -1 | 1372.720 | interrupted |
| tool:run_command | -1 | 1366.598 | interrupted |
| tool:read_file | -1 | 1361.722 | interrupted |
| tool:mcp__agency__attribution | -1 | 1337.666 | interrupted |
| tool:mcp__agency__attention | -1 | 1293.953 | interrupted |
| tool:mcp__agency__inspect | -1 | 1196.363 | interrupted |
| tool:run_command | -1 | 1162.639 | interrupted |
| tool:mcp__agency__patch | -1 | 1142.867 | interrupted |
| tool:run_command | -1 | 1121.153 | interrupted |
| tool:mcp__agency__patch | -1 | 1074.999 | interrupted |
| tool:run_command | -1 | 1059.829 | interrupted |
| tool:run_command | -1 | 1038.626 | interrupted |
| tool:run_command | -1 | 1015.126 | interrupted |
| tool:run_command | -1 | 998.230 | interrupted |
| tool:write_file | -1 | 940.013 | interrupted |
| tool:run_command | -1 | 920.511 | interrupted |
| tool:run_command | -1 | 904.255 | interrupted |
| tool:run_command | -1 | 843.761 | interrupted |
| tool:mcp__agency__generate | -1 | 786.741 | interrupted |
| tool:mcp__agency__trace | -1 | 753.189 | interrupted |
| tool:run_command | -1 | 728.343 | interrupted |
| tool:mcp__agency__trace | -1 | 694.252 | interrupted |
| tool:run_command | -1 | 672.614 | interrupted |
| tool:run_command | -1 | 659.570 | interrupted |
| tool:mcp__agency__trace | -1 | 635.587 | interrupted |
| tool:mcp__agency__trace | -1 | 613.876 | interrupted |
| tool:update_steps | -1 | 589.268 | interrupted |
| tool:write_file | -1 | 548.625 | interrupted |
| tool:run_command | -1 | 482.650 | interrupted |
| tool:write_file | -1 | 375.026 | interrupted |
| tool:mcp__agency__top_activations | -1 | 314.397 | interrupted |
| tool:run_command | -1 | 247.159 | interrupted |
| tool:mcp__agency__patch | -1 | 190.061 | interrupted |
| tool:write_file | -1 | 136.314 | interrupted |
| tool:mcp__agency__top_activations | -1 | 58.727 | interrupted |
| tool:update_steps | -1 | 17.879 | interrupted |
| tool:update_steps | -1 | 8.527 | interrupted |

## Span metrics

| Label | Completed/started | Failed | Interrupted | Wall (s) | CPU (s) | Blocked (s) | Disk read (MB) | Mean (ms) | p50 (ms) | p95 (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| run:write_lora_adapter | 1/1 | 0 | 0 | 2176.550 | n/a | n/a | 989.922 | 2176550.065 | 2176550.065 | 2176550.065 |
| engine:execute | 1/1 | 0 | 0 | 2176.533 | 2.783 | 2173.720 | 989.922 | 2176532.547 | 2176532.547 | 2176532.547 |
| harness:attempt_rpc | 1/1 | 0 | 0 | 2146.974 | 0.031 | 2146.943 | 989.918 | 2146973.763 | 2146973.763 | 2146973.763 |
| llm:attempt | 76/76 | 0 | 0 | 1620.853 | 4.816 | 1615.984 | 64.546 | 21327.019 | 15429.186 | 61787.951 |
| tool:run_command | 11/47 | 0 | 36 | 155.938 | n/a | n/a | 307.942 | 14176.195 | 1139.606 | 51604.955 |
| tool:mcp__agency__generate | 8/10 | 0 | 2 | 85.304 | n/a | n/a | 0.389 | 10663.043 | 11434.396 | 12301.213 |
| tool:mcp__agency__top_activations | 7/9 | 0 | 2 | 47.940 | n/a | n/a | 3.227 | 6848.595 | 6810.635 | 7142.285 |
| run:container_call | 13/13 | 0 | 0 | 24.793 | 0.003 | 24.790 | 0.000 | 1907.178 | 56.726 | 9530.631 |
| teardown:commit | 1/1 | 0 | 0 | 24.400 | 0.006 | 24.394 | 0.000 | 24399.997 | 24399.997 | 24399.997 |
| sandbox:commit | 1/1 | 0 | 0 | 24.077 | 0.004 | 24.074 | 0.000 | 24077.373 | 24077.373 | 24077.373 |
| checkpoint.total | 1/1 | 0 | 0 | 24.061 | 0.003 | 24.058 | 0.000 | 24061.253 | 24061.253 | 24061.253 |
| checkpoint.fs_snapshot | 1/1 | 0 | 0 | 24.058 | 0.003 | 24.055 | 0.000 | 24057.510 | 24057.510 | 24057.510 |
| tool:mcp__agency__token_stats | 1/1 | 0 | 0 | 12.851 | n/a | n/a | 0.000 | 12851.427 | 12851.427 | 12851.427 |
| tool:mcp__agency__trace | 4/8 | 0 | 4 | 6.809 | n/a | n/a | 0.000 | 1702.194 | 1591.313 | 2578.958 |
| tool:mcp__agency__inspect_module_inputs | 2/2 | 0 | 0 | 3.718 | n/a | n/a | 0.000 | 1859.195 | 1859.195 | 1866.052 |
| tool:mcp__agency__logit_lens | 2/3 | 0 | 1 | 3.664 | n/a | n/a | 0.000 | 1832.211 | 1832.211 | 1897.397 |
| sandbox:ensure_daemon | 1/1 | 0 | 0 | 3.301 | 0.796 | 2.505 | 0.000 | 3301.292 | 3301.292 | 3301.292 |
| runtime.harness_start | 1/1 | 0 | 0 | 3.301 | 0.796 | 2.505 | 0.000 | 3301.017 | 3301.017 | 3301.017 |
| tool:mcp__agency__patch | 7/10 | 0 | 3 | 2.757 | n/a | n/a | 0.042 | 393.928 | 395.094 | 427.506 |
| tool:mcp__agency__inspect | 1/2 | 0 | 1 | 1.940 | n/a | n/a | 0.000 | 1940.153 | 1940.153 | 1940.153 |
| tool:mcp__agency__commit_adapter | 1/1 | 0 | 0 | 1.787 | n/a | n/a | 0.035 | 1787.205 | 1787.205 | 1787.205 |
| tool:mcp__agency__attribution | 5/6 | 0 | 1 | 1.636 | n/a | n/a | 0.000 | 327.278 | 313.441 | 404.551 |
| syscall:connect | 339/339 | 0 | 0 | 0.861 | n/a | n/a | 1.185 | 2.539 | 2.209 | 4.875 |
| syscall:execve | 615/615 | 0 | 0 | 0.826 | n/a | n/a | 0.787 | 1.343 | 1.246 | 1.665 |
| syscall:sendto | 346/346 | 0 | 0 | 0.771 | n/a | n/a | 0.329 | 2.228 | 2.058 | 3.742 |
| sandbox:create | 1/1 | 0 | 0 | 0.426 | 0.284 | 0.142 | 0.000 | 425.648 | 425.648 | 425.648 |
| agency:services_close | 1/1 | 0 | 0 | 0.400 | 0.006 | 0.393 | 0.000 | 399.625 | 399.625 | 399.625 |
| sandbox:start | 1/1 | 0 | 0 | 0.363 | 0.003 | 0.361 | 0.000 | 363.200 | 363.200 | 363.200 |
| runtime.container_create | 1/1 | 0 | 0 | 0.363 | 0.002 | 0.361 | 0.000 | 363.030 | 363.030 | 363.030 |
| sandbox:stop | 1/1 | 0 | 0 | 0.318 | 0.002 | 0.316 | 0.000 | 318.198 | 318.198 | 318.198 |
| tool:mcp__agency__attention | 1/2 | 0 | 1 | 0.287 | n/a | n/a | 0.000 | 286.531 | 286.531 | 286.531 |
| tool:mcp__agency__submit_output | 1/1 | 0 | 0 | 0.239 | n/a | n/a | 0.031 | 238.598 | 238.598 | 238.598 |
| tool:write_file | 1/7 | 0 | 6 | 0.179 | n/a | n/a | 0.000 | 178.990 | 178.990 | 178.990 |
| agency:services_start | 1/1 | 0 | 0 | 0.075 | 0.044 | 0.031 | 0.000 | 74.829 | 74.829 | 74.829 |
| agency:decode_harness_result | 1/1 | 0 | 0 | 0.064 | 0.056 | 0.007 | 0.000 | 63.776 | 63.776 | 63.776 |
| run:detect | 1/1 | 0 | 0 | 0.062 | 0.001 | 0.061 | 0.000 | 61.653 | 61.653 | 61.653 |
| agent:create | 1/1 | 0 | 0 | 0.047 | 0.008 | 0.039 | 0.000 | 47.218 | 47.218 | 47.218 |
| syscall:bind | 4/4 | 0 | 0 | 0.010 | n/a | n/a | 0.000 | 2.498 | 2.178 | 3.721 |
| sync:submission | 1/1 | 0 | 0 | 0.001 | 0.000 | 0.001 | 0.000 | 1.297 | 1.297 | 1.297 |
| sync:container | 13/13 | 0 | 0 | 0.001 | 0.001 | 0.000 | 0.000 | 0.084 | 0.090 | 0.107 |
| sync:scheduler_queue | 1/1 | 0 | 0 | 0.000 | n/a | n/a | 0.000 | 0.176 | 0.176 | 0.176 |
| resolve | 1/1 | 0 | 0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.061 | 0.061 | 0.061 |
| tool:update_steps | 0/6 | 0 | 6 | 0.000 | n/a | n/a | n/a | n/a | n/a | n/a |
| tool:read_file | 0/5 | 0 | 5 | 0.000 | n/a | n/a | n/a | n/a | n/a | n/a |
| tool:manage_task | 0/1 | 0 | 1 | 0.000 | n/a | n/a | n/a | n/a | n/a | n/a |
| orchestrator:scheduler | 0/1 | 0 | 1 | 0.000 | n/a | n/a | n/a | n/a | n/a | n/a |

## Resource metrics

| Metric | Unit | Samples | Mean | Min | Max | Last | Total | Energy |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| dockerd CPU | percent | 2171 | 0.341 | 0.017 | 48.017 | 0.020 | 7.463434 CPU seconds | n/a |
| GPU 0 memory | MB | 2172 | 11977.663 | 11670.000 | 12896.000 | 12024.000 | n/a | n/a |
| GPU 0 power | W | 2172 | 32.854 | 27.726 | 73.734 | 29.476 | n/a | 71960.902 J |
| GPU 0 proc / 4004-108355 / sandbox / ~ / device / GPU-b239c011-8c9d-5826-41c0-59ac2a97acee memory | MB | 2172 | 3207.355 | 3118.000 | 4086.000 | 3214.000 | n/a | n/a |
| GPU 0 proc / 4004-108355 / sandbox / ~ / device / GPU-b239c011-8c9d-5826-41c0-59ac2a97acee estimated power | W | 1362 | 4.074 | 0.000 | 71.615 | 0.000 | n/a | n/a |
| GPU 0 proc / 4004-108355 / sandbox / ~ / device / GPU-b239c011-8c9d-5826-41c0-59ac2a97acee utilization | percent | 1362 | 3.892 | 0.000 | 94.000 | 0.000 | n/a | n/a |
| GPU 0 proc / 4044-110330 / sandbox / ~ / device / GPU-b239c011-8c9d-5826-41c0-59ac2a97acee memory | MB | 2172 | 8288.308 | 8070.000 | 8328.000 | 8328.000 | n/a | n/a |
| GPU 0 proc / 4044-110330 / sandbox / ~ / device / GPU-b239c011-8c9d-5826-41c0-59ac2a97acee estimated power | W | 764 | 11.107 | 0.000 | 73.734 | 42.641 | n/a | n/a |
| GPU 0 proc / 4044-110330 / sandbox / ~ / device / GPU-b239c011-8c9d-5826-41c0-59ac2a97acee utilization | percent | 764 | 15.271 | 0.000 | 99.000 | 43.000 | n/a | n/a |
| GPU 0 processes memory | MB | 2172 | 11495.663 | 11188.000 | 12414.000 | 11542.000 | n/a | n/a |
| GPU 0 utilization | percent | 2172 | 8.152 | 0.000 | 100.000 | 0.000 | n/a | n/a |
| host cpu_count | CPUs | 2172 | 4.000 | 4.000 | 4.000 | 4.000 | n/a | n/a |
| host cpu_psi_some_pct | percent of wall time stalled | 2171 | 5.217 | 0.022 | 75.382 | 0.165 | n/a | n/a |
| host cpu_util_pct | percent of all host CPUs | 2171 | 17.892 | 0.000 | 99.754 | 0.000 | n/a | n/a |
| host disk_read_mb_s | MB/s | 2171 | 1.379 | 0.000 | 240.562 | 0.000 | n/a | n/a |
| host disk_write_mb_s | MB/s | 2171 | 2.462 | 0.000 | 236.708 | 0.000 | n/a | n/a |
| host io_psi_full_pct | percent of wall time stalled | 2171 | 1.366 | 0.000 | 65.203 | 0.000 | n/a | n/a |
| host io_psi_some_pct | percent of wall time stalled | 2171 | 1.420 | 0.000 | 66.491 | 0.000 | n/a | n/a |
| host mem_total_mb | MB | 2172 | 15363.547 | 15363.547 | 15363.547 | 15363.547 | n/a | n/a |
| host mem_used_mb | MB | 2172 | 7015.739 | 2792.000 | 15013.637 | 2835.703 | n/a | n/a |
| host memory_psi_full_pct | percent of wall time stalled | 2171 | 0.879 | 0.000 | 79.406 | 0.000 | n/a | n/a |
| host memory_psi_some_pct | percent of wall time stalled | 2171 | 0.889 | 0.000 | 80.353 | 0.000 | n/a | n/a |
| host net_rx_mb_s | MB/s | 2171 | 0.001 | 0.000 | 0.131 | 0.000 | n/a | n/a |
| host net_tx_mb_s | MB/s | 2171 | 0.033 | 0.000 | 1.489 | 0.000 | n/a | n/a |
| bash lsb_grid_worker.sh (PID 3995) CPU | percent | 2171 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| bash lsb_grid_worker.sh (PID 3995) io read MB/s | MB/s | 2171 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| bash lsb_grid_worker.sh (PID 3995) io write MB/s | MB/s | 2171 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| bash lsb_grid_worker.sh (PID 3995) rss_mb | MB | 2172 | 3.233 | 2.328 | 3.332 | 2.328 | n/a | n/a |
| bash lsb_grid_worker.sh (PID 3995) main thread run-queue wait | percent | 2171 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| bash lsb_grid_worker.sh (PID 3995) vms_mb | MB | 2172 | 7.570 | 7.570 | 7.570 | 7.570 | n/a | n/a |
| Agency harness — python -m lsbench (PID 4004) CPU | percent | 2171 | 11.608 | 0.000 | 352.570 | 0.000 | 256.470000 CPU seconds | n/a |
| Agency harness — python -m lsbench (PID 4004) io read MB/s | MB/s | 2171 | 0.130 | 0.000 | 68.666 | 0.000 | 288.046875 MB | n/a |
| Agency harness — python -m lsbench (PID 4004) io write MB/s | MB/s | 2171 | 0.473 | 0.015 | 345.281 | 0.035 | 1036.695312 MB | n/a |
| Agency harness — python -m lsbench (PID 4004) rss_mb | MB | 2172 | 2654.162 | 881.539 | 4235.434 | 1058.516 | n/a | n/a |
| Agency harness — python -m lsbench (PID 4004) main thread run-queue wait | percent | 2171 | 0.000 | 0.000 | 0.477 | 0.000 | 0.010863 run-queue seconds | n/a |
| Agency harness — python -m lsbench (PID 4004) vms_mb | MB | 2172 | 15794.957 | 13795.859 | 18243.344 | 16253.625 | n/a | n/a |
| Python — vllm (PID 4009) CPU | percent | 2171 | 0.399 | 0.000 | 8.932 | 0.000 | 8.740000 CPU seconds | n/a |
| Python — vllm (PID 4009) io read MB/s | MB/s | 2171 | 0.000 | 0.000 | 0.081 | 0.000 | 0.136719 MB | n/a |
| Python — vllm (PID 4009) io write MB/s | MB/s | 2171 | 0.000 | 0.000 | 0.008 | 0.000 | 0.066406 MB | n/a |
| Python — vllm (PID 4009) rss_mb | MB | 2172 | 1651.723 | 289.352 | 1775.809 | 289.352 | n/a | n/a |
| Python — vllm (PID 4009) main thread run-queue wait | percent | 2171 | 0.015 | 0.000 | 2.173 | 0.000 | 0.321303 run-queue seconds | n/a |
| Python — vllm (PID 4009) vms_mb | MB | 2172 | 11013.476 | 10942.781 | 11015.801 | 11015.801 | n/a | n/a |
| Python — python -c (PID 4043) CPU | percent | 2171 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| Python — python -c (PID 4043) io read MB/s | MB/s | 2171 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| Python — python -c (PID 4043) io write MB/s | MB/s | 2171 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| Python — python -c (PID 4043) rss_mb | MB | 2172 | 11.706 | 4.332 | 12.336 | 4.332 | n/a | n/a |
| Python — python -c (PID 4043) main thread run-queue wait | percent | 2171 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| Python — python -c (PID 4043) vms_mb | MB | 2172 | 19.605 | 19.605 | 19.605 | 19.605 | n/a | n/a |
| VLLM::EngineCore (PID 4044) CPU | percent | 2171 | 3.331 | 0.000 | 69.522 | 0.996 | 73.010000 CPU seconds | n/a |
| VLLM::EngineCore (PID 4044) io read MB/s | MB/s | 2171 | 0.000 | 0.000 | 0.056 | 0.000 | 0.105469 MB | n/a |
| VLLM::EngineCore (PID 4044) io write MB/s | MB/s | 2171 | 0.000 | 0.000 | 0.004 | 0.000 | 0.011719 MB | n/a |
| VLLM::EngineCore (PID 4044) rss_mb | MB | 2172 | 2165.207 | 435.391 | 2322.070 | 435.391 | n/a | n/a |
| VLLM::EngineCore (PID 4044) main thread run-queue wait | percent | 2171 | 0.003 | 0.000 | 0.293 | 0.000 | 0.060826 run-queue seconds | n/a |
| VLLM::EngineCore (PID 4044) vms_mb | MB | 2172 | 21268.119 | 21267.066 | 21268.203 | 21268.203 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — docker-init (PID 4263) CPU | percent | 2157 | 0.001 | 0.000 | 0.995 | 0.000 | 0.030000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — docker-init (PID 4263) rss_mb | MB | 2158 | 0.551 | 0.551 | 0.551 | 0.551 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — docker-init (PID 4263) main thread run-queue wait | percent | 2157 | 0.005 | 0.000 | 5.211 | 0.000 | 0.099992 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — docker-init (PID 4263) vms_mb | MB | 2158 | 1.039 | 1.039 | 1.039 | 1.039 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — tail (PID 4295) CPU | percent | 2157 | 0.002 | 0.000 | 0.995 | 0.000 | 0.040000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — tail (PID 4295) rss_mb | MB | 2158 | 1.348 | 0.312 | 1.562 | 0.312 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — tail (PID 4295) main thread run-queue wait | percent | 2157 | 0.007 | 0.000 | 5.179 | 0.000 | 0.155021 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — tail (PID 4295) vms_mb | MB | 2158 | 2.883 | 2.883 | 2.883 | 2.883 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 4385) CPU | percent | 2157 | 36.984 | 0.000 | 83.674 | 0.000 | 804.230000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 4385) rss_mb | MB | 2158 | 94.859 | 3.125 | 124.082 | 109.656 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 4385) main thread run-queue wait | percent | 2157 | 0.000 | 0.000 | 0.005 | 0.000 | 0.000092 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 4385) vms_mb | MB | 2158 | 969.362 | 4.262 | 990.859 | 972.270 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python -c (PID 4391) CPU | percent | 1 | 99.991 | 99.991 | 99.991 | 99.991 | 1.020000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python -c (PID 4391) rss_mb | MB | 2 | 38.850 | 9.195 | 68.504 | 68.504 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python -c (PID 4391) main thread run-queue wait | percent | 1 | 0.004 | 0.004 | 0.004 | 0.004 | 0.000042 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python -c (PID 4391) vms_mb | MB | 2 | 45.037 | 13.281 | 76.793 | 76.793 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — antigravity (PID 4399) rss_mb | MB | 1 | 169.094 | 169.094 | 169.094 | 169.094 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — antigravity (PID 4399) vms_mb | MB | 1 | 1964.922 | 1964.922 | 1964.922 | 1964.922 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — antigravity (PID 4408) CPU | percent | 2127 | 1.711 | 0.000 | 25.594 | 7.937 | 36.710000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — antigravity (PID 4408) rss_mb | MB | 2128 | 292.026 | 103.195 | 333.863 | 226.199 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — antigravity (PID 4408) main thread run-queue wait | percent | 2127 | 0.751 | 0.000 | 63.770 | 0.009 | 16.107303 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — antigravity (PID 4408) vms_mb | MB | 2128 | 2343.964 | 2103.621 | 2386.949 | 2386.918 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python -c (PID 4547) rss_mb | MB | 1 | 9.402 | 9.402 | 9.402 | 9.402 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python -c (PID 4547) vms_mb | MB | 1 | 23.109 | 23.109 | 23.109 | 23.109 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python -c (PID 4573) CPU | percent | 1 | 95.992 | 95.992 | 95.992 | 95.992 | 0.970000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python -c (PID 4573) rss_mb | MB | 2 | 1132.416 | 13.867 | 2250.965 | 2250.965 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python -c (PID 4573) main thread run-queue wait | percent | 1 | 9.465 | 9.465 | 9.465 | 9.465 | 0.095640 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python -c (PID 4573) vms_mb | MB | 2 | 1448.221 | 207.484 | 2688.957 | 2688.957 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 4599) rss_mb | MB | 1 | 1.605 | 1.605 | 1.605 | 1.605 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 4599) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 4600) rss_mb | MB | 1 | 7.410 | 7.410 | 7.410 | 7.410 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 4600) vms_mb | MB | 1 | 11.922 | 11.922 | 11.922 | 11.922 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 4826) rss_mb | MB | 1 | 1.488 | 1.488 | 1.488 | 1.488 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 4826) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 4827) rss_mb | MB | 1 | 20.270 | 20.270 | 20.270 | 20.270 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 4827) vms_mb | MB | 1 | 25.191 | 25.191 | 25.191 | 25.191 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 4845) rss_mb | MB | 1 | 1.605 | 1.605 | 1.605 | 1.605 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 4845) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 4846) rss_mb | MB | 1 | 15.711 | 15.711 | 15.711 | 15.711 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 4846) vms_mb | MB | 1 | 20.602 | 20.602 | 20.602 | 20.602 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python -c (PID 4849) CPU | percent | 19 | 175.855 | 165.516 | 179.320 | 174.107 | 33.700000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python -c (PID 4849) rss_mb | MB | 20 | 120.719 | 72.270 | 135.766 | 95.621 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python -c (PID 4849) main thread run-queue wait | percent | 19 | 53.872 | 42.602 | 69.256 | 48.721 | 10.322459 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python -c (PID 4849) vms_mb | MB | 20 | 339.826 | 313.125 | 353.125 | 313.125 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — mbpp_dev.py (PID 4890) CPU | percent | 20 | 99.759 | 96.471 | 100.483 | 98.461 | 20.060000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — mbpp_dev.py (PID 4890) rss_mb | MB | 21 | 10.734 | 10.734 | 10.734 | 10.734 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — mbpp_dev.py (PID 4890) main thread run-queue wait | percent | 20 | 0.217 | 0.001 | 2.835 | 1.444 | 0.043574 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — mbpp_dev.py (PID 4890) vms_mb | MB | 21 | 13.910 | 13.910 | 13.910 | 13.910 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 4894) rss_mb | MB | 1 | 1.496 | 1.496 | 1.496 | 1.496 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 4894) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 4895) rss_mb | MB | 1 | 14.719 | 14.719 | 14.719 | 14.719 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 4895) vms_mb | MB | 1 | 20.086 | 20.086 | 20.086 | 20.086 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python -c (PID 4911) CPU | percent | 3 | 99.992 | 99.387 | 100.379 | 100.379 | 3.020000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python -c (PID 4911) rss_mb | MB | 4 | 10.758 | 10.664 | 10.789 | 10.789 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python -c (PID 4911) main thread run-queue wait | percent | 3 | 0.006 | 0.005 | 0.007 | 0.005 | 0.000176 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python -c (PID 4911) vms_mb | MB | 4 | 14.738 | 13.988 | 14.988 | 14.988 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 4962) rss_mb | MB | 1 | 1.484 | 1.484 | 1.484 | 1.484 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 4962) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 4963) rss_mb | MB | 1 | 6.871 | 6.871 | 6.871 | 6.871 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 4963) vms_mb | MB | 1 | 11.660 | 11.660 | 11.660 | 11.660 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 4990) rss_mb | MB | 1 | 1.445 | 1.445 | 1.445 | 1.445 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 4990) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python3 (PID 4991) rss_mb | MB | 1 | 0.000 | 0.000 | 0.000 | 0.000 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python3 (PID 4991) vms_mb | MB | 1 | 0.000 | 0.000 | 0.000 | 0.000 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5011) rss_mb | MB | 1 | 1.426 | 1.426 | 1.426 | 1.426 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5011) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5012) rss_mb | MB | 1 | 20.277 | 20.277 | 20.277 | 20.277 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5012) vms_mb | MB | 1 | 25.320 | 25.320 | 25.320 | 25.320 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — compare_runs.py (PID 5055) CPU | percent | 11 | 99.803 | 99.387 | 100.481 | 99.387 | 11.040000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — compare_runs.py (PID 5055) rss_mb | MB | 12 | 10.939 | 10.789 | 11.090 | 11.090 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — compare_runs.py (PID 5055) main thread run-queue wait | percent | 11 | 0.003 | 0.001 | 0.008 | 0.004 | 0.000316 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — compare_runs.py (PID 5055) vms_mb | MB | 12 | 14.426 | 13.895 | 14.957 | 14.957 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python -c (PID 5121) CPU | percent | 29 | 99.897 | 98.475 | 100.502 | 100.414 | 29.130000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python -c (PID 5121) rss_mb | MB | 30 | 11.205 | 10.883 | 11.566 | 11.566 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python -c (PID 5121) main thread run-queue wait | percent | 29 | 0.054 | 0.001 | 1.444 | 0.001 | 0.015674 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python -c (PID 5121) vms_mb | MB | 30 | 15.049 | 14.809 | 15.203 | 15.203 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5189) rss_mb | MB | 1 | 2.695 | 2.695 | 2.695 | 2.695 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5189) vms_mb | MB | 1 | 3.852 | 3.852 | 3.852 | 3.852 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5190) rss_mb | MB | 1 | 5.016 | 5.016 | 5.016 | 5.016 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5190) vms_mb | MB | 1 | 11.512 | 11.512 | 11.512 | 11.512 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5200) rss_mb | MB | 1 | 1.586 | 1.586 | 1.586 | 1.586 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5200) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5201) rss_mb | MB | 1 | 15.340 | 15.340 | 15.340 | 15.340 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5201) vms_mb | MB | 1 | 20.398 | 20.398 | 20.398 | 20.398 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5275) rss_mb | MB | 1 | 1.445 | 1.445 | 1.445 | 1.445 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5275) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5276) rss_mb | MB | 1 | 21.875 | 21.875 | 21.875 | 21.875 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5276) vms_mb | MB | 1 | 26.988 | 26.988 | 26.988 | 26.988 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5322) rss_mb | MB | 1 | 1.434 | 1.434 | 1.434 | 1.434 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5322) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5323) rss_mb | MB | 1 | 14.828 | 14.828 | 14.828 | 14.828 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5323) vms_mb | MB | 1 | 20.086 | 20.086 | 20.086 | 20.086 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5341) rss_mb | MB | 1 | 2.793 | 2.793 | 2.793 | 2.793 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5341) vms_mb | MB | 1 | 3.859 | 3.859 | 3.859 | 3.859 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5342) rss_mb | MB | 1 | 322.289 | 322.289 | 322.289 | 322.289 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5342) vms_mb | MB | 1 | 794.070 | 794.070 | 794.070 | 794.070 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5351) rss_mb | MB | 1 | 1.520 | 1.520 | 1.520 | 1.520 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5351) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5352) rss_mb | MB | 1 | 14.684 | 14.684 | 14.684 | 14.684 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5352) vms_mb | MB | 1 | 20.086 | 20.086 | 20.086 | 20.086 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5358) rss_mb | MB | 1 | 1.410 | 1.410 | 1.410 | 1.410 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5358) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5359) rss_mb | MB | 1 | 14.457 | 14.457 | 14.457 | 14.457 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5359) vms_mb | MB | 1 | 20.086 | 20.086 | 20.086 | 20.086 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5376) CPU | percent | 1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5376) rss_mb | MB | 2 | 2.656 | 2.656 | 2.656 | 2.656 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5376) main thread run-queue wait | percent | 1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5376) vms_mb | MB | 2 | 3.855 | 3.855 | 3.855 | 3.855 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5377) CPU | percent | 1 | 99.437 | 99.437 | 99.437 | 99.437 | 1.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5377) rss_mb | MB | 2 | 10.609 | 10.609 | 10.609 | 10.609 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5377) main thread run-queue wait | percent | 1 | 0.005 | 0.005 | 0.005 | 0.005 | 0.000046 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5377) vms_mb | MB | 2 | 13.789 | 13.789 | 13.789 | 13.789 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5388) rss_mb | MB | 1 | 1.445 | 1.445 | 1.445 | 1.445 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5388) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5389) rss_mb | MB | 1 | 5.223 | 5.223 | 5.223 | 5.223 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5389) vms_mb | MB | 1 | 11.512 | 11.512 | 11.512 | 11.512 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5404) rss_mb | MB | 1 | 2.562 | 2.562 | 2.562 | 2.562 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5404) vms_mb | MB | 1 | 3.852 | 3.852 | 3.852 | 3.852 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5405) rss_mb | MB | 1 | 25.332 | 25.332 | 25.332 | 25.332 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5405) vms_mb | MB | 1 | 217.539 | 217.539 | 217.539 | 217.539 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5417) rss_mb | MB | 1 | 2.797 | 2.797 | 2.797 | 2.797 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5417) vms_mb | MB | 1 | 3.855 | 3.855 | 3.855 | 3.855 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5418) rss_mb | MB | 1 | 17.324 | 17.324 | 17.324 | 17.324 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5418) vms_mb | MB | 1 | 209.719 | 209.719 | 209.719 | 209.719 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5427) rss_mb | MB | 1 | 1.445 | 1.445 | 1.445 | 1.445 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5427) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5428) rss_mb | MB | 1 | 9.840 | 9.840 | 9.840 | 9.840 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5428) vms_mb | MB | 1 | 13.680 | 13.680 | 13.680 | 13.680 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5441) rss_mb | MB | 1 | 2.645 | 2.645 | 2.645 | 2.645 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5441) vms_mb | MB | 1 | 3.855 | 3.855 | 3.855 | 3.855 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5442) rss_mb | MB | 1 | 8.766 | 8.766 | 8.766 | 8.766 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5442) vms_mb | MB | 1 | 13.199 | 13.199 | 13.199 | 13.199 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5526) rss_mb | MB | 1 | 1.586 | 1.586 | 1.586 | 1.586 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5526) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5527) rss_mb | MB | 1 | 15.844 | 15.844 | 15.844 | 15.844 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5527) vms_mb | MB | 1 | 20.602 | 20.602 | 20.602 | 20.602 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5552) rss_mb | MB | 1 | 1.340 | 1.340 | 1.340 | 1.340 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5552) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5553) rss_mb | MB | 1 | 10.699 | 10.699 | 10.699 | 10.699 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5553) vms_mb | MB | 1 | 15.273 | 15.273 | 15.273 | 15.273 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5563) rss_mb | MB | 1 | 1.434 | 1.434 | 1.434 | 1.434 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5563) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5564) rss_mb | MB | 1 | 20.809 | 20.809 | 20.809 | 20.809 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5564) vms_mb | MB | 1 | 25.574 | 25.574 | 25.574 | 25.574 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5578) rss_mb | MB | 1 | 1.340 | 1.340 | 1.340 | 1.340 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5578) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5579) rss_mb | MB | 1 | 8.898 | 8.898 | 8.898 | 8.898 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5579) vms_mb | MB | 1 | 13.551 | 13.551 | 13.551 | 13.551 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5621) rss_mb | MB | 1 | 1.434 | 1.434 | 1.434 | 1.434 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5621) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5622) rss_mb | MB | 1 | 7.715 | 7.715 | 7.715 | 7.715 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5622) vms_mb | MB | 1 | 13.023 | 13.023 | 13.023 | 13.023 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — antigravity (PID 5627) rss_mb | MB | 1 | 325.156 | 325.156 | 325.156 | 325.156 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — antigravity (PID 5627) vms_mb | MB | 1 | 2386.199 | 2386.199 | 2386.199 | 2386.199 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5658) rss_mb | MB | 1 | 1.355 | 1.355 | 1.355 | 1.355 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5658) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5659) rss_mb | MB | 1 | 14.867 | 14.867 | 14.867 | 14.867 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5659) vms_mb | MB | 1 | 20.086 | 20.086 | 20.086 | 20.086 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5693) rss_mb | MB | 1 | 1.348 | 1.348 | 1.348 | 1.348 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5693) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5694) rss_mb | MB | 1 | 17.008 | 17.008 | 17.008 | 17.008 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5694) vms_mb | MB | 1 | 22.141 | 22.141 | 22.141 | 22.141 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — analyze_circuits.py (PID 5697) rss_mb | MB | 1 | 492.742 | 492.742 | 492.742 | 492.742 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — analyze_circuits.py (PID 5697) vms_mb | MB | 1 | 762.043 | 762.043 | 762.043 | 762.043 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5711) rss_mb | MB | 1 | 1.461 | 1.461 | 1.461 | 1.461 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5711) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5712) rss_mb | MB | 1 | 4.777 | 4.777 | 4.777 | 4.777 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5712) vms_mb | MB | 1 | 10.000 | 10.000 | 10.000 | 10.000 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — analyze_circuits.py (PID 5715) CPU | percent | 34 | 167.873 | 137.038 | 179.761 | 173.596 | 57.540000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — analyze_circuits.py (PID 5715) rss_mb | MB | 35 | 1406.283 | 521.875 | 1569.922 | 1320.586 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — analyze_circuits.py (PID 5715) main thread run-queue wait | percent | 34 | 51.682 | 34.690 | 72.985 | 54.347 | 17.715301 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — analyze_circuits.py (PID 5715) vms_mb | MB | 35 | 1630.518 | 762.461 | 1783.754 | 1534.352 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5732) CPU | percent | 37 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5732) rss_mb | MB | 38 | 2.734 | 2.734 | 2.734 | 2.734 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5732) main thread run-queue wait | percent | 37 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5732) vms_mb | MB | 38 | 3.859 | 3.859 | 3.859 | 3.859 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5733) CPU | percent | 37 | 167.647 | 128.688 | 187.479 | 161.155 | 62.500000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5733) rss_mb | MB | 38 | 1414.541 | 102.027 | 1635.586 | 1635.586 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5733) main thread run-queue wait | percent | 37 | 47.577 | 23.477 | 64.988 | 38.524 | 17.740525 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5733) vms_mb | MB | 38 | 1648.074 | 758.133 | 1848.801 | 1848.801 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — verify_adapter_math.py (PID 5756) CPU | percent | 37 | 150.676 | 39.373 | 184.732 | 163.877 | 56.580000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — verify_adapter_math.py (PID 5756) rss_mb | MB | 38 | 3425.586 | 14.629 | 8030.836 | 4298.047 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — verify_adapter_math.py (PID 5756) main thread run-queue wait | percent | 37 | 38.637 | 0.002 | 74.778 | 47.341 | 14.503126 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — verify_adapter_math.py (PID 5756) vms_mb | MB | 38 | 3725.209 | 209.090 | 8316.059 | 4517.898 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — antigravity (PID 5763) rss_mb | MB | 1 | 140.285 | 140.285 | 140.285 | 140.285 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — antigravity (PID 5763) vms_mb | MB | 1 | 2386.480 | 2386.480 | 2386.480 | 2386.480 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5770) rss_mb | MB | 1 | 1.293 | 1.293 | 1.293 | 1.293 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5770) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5771) rss_mb | MB | 1 | 9.406 | 9.406 | 9.406 | 9.406 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5771) vms_mb | MB | 1 | 13.551 | 13.551 | 13.551 | 13.551 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5814) CPU | percent | 3 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5814) rss_mb | MB | 4 | 2.680 | 2.680 | 2.680 | 2.680 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5814) main thread run-queue wait | percent | 3 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5814) vms_mb | MB | 4 | 3.992 | 3.992 | 3.992 | 3.992 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5815) CPU | percent | 3 | 17.349 | 8.757 | 26.533 | 26.533 | 0.530000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5815) rss_mb | MB | 4 | 667.514 | 89.051 | 1784.402 | 1784.402 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5815) main thread run-queue wait | percent | 3 | 0.003 | 0.001 | 0.004 | 0.001 | 0.000077 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5815) vms_mb | MB | 4 | 1121.001 | 757.250 | 2212.254 | 2212.254 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5829) rss_mb | MB | 1 | 1.359 | 1.359 | 1.359 | 1.359 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5829) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5830) rss_mb | MB | 1 | 9.742 | 9.742 | 9.742 | 9.742 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5830) vms_mb | MB | 1 | 13.680 | 13.680 | 13.680 | 13.680 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5837) rss_mb | MB | 1 | 1.348 | 1.348 | 1.348 | 1.348 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5837) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5838) rss_mb | MB | 1 | 14.938 | 14.938 | 14.938 | 14.938 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5838) vms_mb | MB | 1 | 20.086 | 20.086 | 20.086 | 20.086 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5845) rss_mb | MB | 1 | 1.355 | 1.355 | 1.355 | 1.355 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5845) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5846) rss_mb | MB | 1 | 9.676 | 9.676 | 9.676 | 9.676 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5846) vms_mb | MB | 1 | 13.680 | 13.680 | 13.680 | 13.680 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5855) rss_mb | MB | 1 | 1.355 | 1.355 | 1.355 | 1.355 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5855) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — build_final_adapter.py (PID 5864) CPU | percent | 59 | 106.024 | 18.114 | 177.834 | 30.825 | 63.920000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — build_final_adapter.py (PID 5864) rss_mb | MB | 60 | 6259.270 | 80.180 | 11985.441 | 9928.648 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — build_final_adapter.py (PID 5864) main thread run-queue wait | percent | 59 | 26.078 | 0.001 | 74.449 | 0.057 | 15.490562 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — build_final_adapter.py (PID 5864) vms_mb | MB | 60 | 6766.208 | 272.742 | 12333.035 | 11001.176 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5871) rss_mb | MB | 1 | 1.391 | 1.391 | 1.391 | 1.391 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5871) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5872) rss_mb | MB | 1 | 21.125 | 21.125 | 21.125 | 21.125 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5872) vms_mb | MB | 1 | 25.844 | 25.844 | 25.844 | 25.844 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5893) rss_mb | MB | 1 | 1.242 | 1.242 | 1.242 | 1.242 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5893) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5894) rss_mb | MB | 1 | 16.844 | 16.844 | 16.844 | 16.844 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5894) vms_mb | MB | 1 | 22.141 | 22.141 | 22.141 | 22.141 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5902) rss_mb | MB | 1 | 1.469 | 1.469 | 1.469 | 1.469 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5902) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5903) rss_mb | MB | 1 | 8.719 | 8.719 | 8.719 | 8.719 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5903) vms_mb | MB | 1 | 13.551 | 13.551 | 13.551 | 13.551 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5906) rss_mb | MB | 1 | 1.355 | 1.355 | 1.355 | 1.355 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5906) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5907) rss_mb | MB | 1 | 10.645 | 10.645 | 10.645 | 10.645 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5907) vms_mb | MB | 1 | 15.301 | 15.301 | 15.301 | 15.301 | n/a | n/a |
| docker inspect (PID 5936) rss_mb | MB | 1 | 29.562 | 29.562 | 29.562 | 29.562 | n/a | n/a |
| docker inspect (PID 5936) vms_mb | MB | 1 | 1907.332 | 1907.332 | 1907.332 | 1907.332 | n/a | n/a |
| docker commit (PID 5953) CPU | percent | 22 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| docker commit (PID 5953) io read MB/s | MB/s | 22 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| docker commit (PID 5953) io write MB/s | MB/s | 22 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| docker commit (PID 5953) rss_mb | MB | 23 | 28.867 | 28.867 | 28.867 | 28.867 | n/a | n/a |
| docker commit (PID 5953) main thread run-queue wait | percent | 22 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| docker commit (PID 5953) vms_mb | MB | 23 | 1770.953 | 1770.953 | 1770.953 | 1770.953 | n/a | n/a |
| sandbox sandbox_agent_lsb-antigravity_0000_0000 CPU | percent | 2157 | 56.267 | 0.000 | 212.205 | 0.000 | 1224.631505 CPU seconds | n/a |
| sandbox sandbox_agent_lsb-antigravity_0000_0000 cpu_psi_full_pct | percent of wall time stalled | 2157 | 3.595 | 0.000 | 50.627 | 0.000 | n/a | n/a |
| sandbox sandbox_agent_lsb-antigravity_0000_0000 cpu_psi_some_pct | percent of wall time stalled | 2157 | 4.774 | 0.000 | 75.142 | 0.000 | n/a | n/a |
| sandbox sandbox_agent_lsb-antigravity_0000_0000 io_psi_full_pct | percent of wall time stalled | 2157 | 0.718 | 0.000 | 56.993 | 0.000 | n/a | n/a |
| sandbox sandbox_agent_lsb-antigravity_0000_0000 io_psi_some_pct | percent of wall time stalled | 2157 | 0.746 | 0.000 | 57.263 | 0.000 | n/a | n/a |
| sandbox sandbox_agent_lsb-antigravity_0000_0000 io read MB/s | MB/s | 2157 | 0.450 | 0.000 | 240.994 | 0.000 | 989.921875 MB | n/a |
| sandbox sandbox_agent_lsb-antigravity_0000_0000 io write MB/s | MB/s | 2157 | 0.190 | 0.000 | 131.354 | 0.000 | 423.757812 MB | n/a |
| sandbox sandbox_agent_lsb-antigravity_0000_0000 memory | MB | 2158 | 645.225 | 6.816 | 12373.648 | 285.191 | n/a | n/a |
| sandbox sandbox_agent_lsb-antigravity_0000_0000 memory_psi_full_pct | percent of wall time stalled | 2157 | 0.742 | 0.000 | 66.455 | 0.000 | n/a | n/a |
| sandbox sandbox_agent_lsb-antigravity_0000_0000 memory_psi_some_pct | percent of wall time stalled | 2157 | 0.747 | 0.000 | 67.203 | 0.000 | n/a | n/a |
| sandbox sandbox_agent_lsb-antigravity_0000_0000 net rx MB/s | MB/s | 2157 | 0.000 | 0.000 | 0.008 | 0.000 | 0.251801 MB | n/a |
| sandbox sandbox_agent_lsb-antigravity_0000_0000 net tx MB/s | MB/s | 2157 | 0.006 | 0.000 | 0.364 | 0.000 | 13.556528 MB | n/a |
| workload total CPU | percent | 2171 | 15.348 | 1.270 | 353.530 | 1.648 | 338.439304 CPU seconds | n/a |
| workload total memory | MB | 2172 | 5281.217 | 1375.879 | 6892.922 | 1600.234 | n/a | n/a |

## GPU lease metrics

_No GPU leases were recorded._
