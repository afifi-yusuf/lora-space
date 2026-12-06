# agprof summary

- Duration: **2160.181 s**
- Runs: **1/1 completed**, 1 succeeded, 0 failed, 0 interrupted
- Completed throughput: **0.000 runs/s**
- LLM: **67 calls**, 67 succeeded, 0 failed, 0 interrupted, n/a reported retries, 1907.237 s total wait
- Tools: **46/111 completed**, 0 failed, 65 interrupted
- Automatic Python calls: **disabled**
- Raw resource samples: **199741** at 1.976 Hz effective (1 Hz configured)
- GPU sampling: **available** (requested)

## Run, LLM, and tool metrics

| Metric | Value |
|---|---:|
| Run latency p50 / p95 | 2134244.413 / 2134244.413 ms |
| LLM latency p50 / p95 | 23743.621 / 62771.123 ms |
| LLM TTFT p50 / p95 | 4452.697 / 7983.921 ms |
| LLM input / output tokens | 11238087 / 228315 |
| LLM output throughput | n/a tokens/s |
| LLM attempts | 67 total, 67 succeeded, 0 failed, 0 interrupted |
| Tool latency p50 / p95 | n/a / n/a ms |

### Tool outcomes


### Coverage

Tool latency percentiles include exact intervals only; other timings are separated in JSON.
Unknown tool outcomes: 0. Missing measurements are not zero.
Resources are sampled; per-process GPU power is estimated. Telemetry is not lossless.
Telemetry errors: {"unmatched_completions": 65}
- antigravity: {"automatic_functions": "host_only", "llm": "host_observed", "reason": "External harness internals require cooperative events; no transcript timing inference.", "retries": "unavailable", "tools": "admission_completion_boundaries", "turns": "unavailable"}
| Tool | Completed/started | Succeeded | Failed | Interrupted | p50 latency | p95 latency |
|---|---:|---:|---:|---:|---:|---:|
| mcp__agency__attention | 3/3 | 3 | 0 | 0 | n/a | n/a |
| mcp__agency__attribution | 4/4 | 4 | 0 | 0 | n/a | n/a |
| mcp__agency__commit_adapter | 0/1 | 0 | 0 | 1 | n/a | n/a |
| mcp__agency__generate | 2/6 | 2 | 0 | 4 | n/a | n/a |
| mcp__agency__inspect | 4/7 | 4 | 0 | 3 | n/a | n/a |
| mcp__agency__inspect_module_inputs | 9/10 | 9 | 0 | 1 | n/a | n/a |
| mcp__agency__patch | 10/13 | 10 | 0 | 3 | n/a | n/a |
| mcp__agency__submit_output | 1/1 | 1 | 0 | 0 | n/a | n/a |
| mcp__agency__trace | 2/5 | 2 | 0 | 3 | n/a | n/a |
| read_file | 2/6 | 2 | 0 | 4 | n/a | n/a |
| run_command | 9/46 | 9 | 0 | 37 | n/a | n/a |
| update_steps | 0/7 | 0 | 0 | 7 | n/a | n/a |
| write_file | 0/2 | 0 | 0 | 2 | n/a | n/a |

## Workload aggregate

| CPU avg | CPU peak | CPU time | Memory avg | Memory peak | Disk read | Disk write |
|---:|---:|---:|---:|---:|---:|---:|
| 5.072% | 103.633% | 109.674 s | 5999.472 MB | 6363.617 MB | n/a MB | n/a MB |

## Per-process metrics

| Process | PID | Sandbox | Samples | CPU avg | CPU peak | CPU time | RSS avg | RSS peak | VMS avg | VMS peak | Disk read | Disk write |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| bash | 5040 | sandbox_agent_lsb-antigravity_0000_0000 | 2121 | 41.154% | 95.226% | 877.680 s | 107.706 MB | 145.805 MB | 969.427 MB | 990.758 MB | n/a MB | n/a MB |
| python3 | 5046 | sandbox_agent_lsb-antigravity_0000_0000 | 2 | 100.684% | 100.684% | 1.020 s | 51.252 MB | 78.348 MB | 62.789 MB | 93.152 MB | n/a MB | n/a MB |
| python | 4697 |  | 2147 | 0.000% | 0.000% | 0.000 s | 12.340 MB | 12.340 MB | 19.605 MB | 19.605 MB | 0.000000 MB | 0.000000 MB |
| tail | 4948 | sandbox_agent_lsb-antigravity_0000_0000 | 2121 | 0.002% | 1.986% | 0.050 s | 1.457 MB | 1.457 MB | 2.883 MB | 2.883 MB | n/a MB | n/a MB |
| vllm | 4663 |  | 2147 | 0.101% | 11.929% | 2.190 s | 1782.933 MB | 1782.984 MB | 11021.598 MB | 11024.047 MB | 0.007812 MB | 0.027344 MB |
| python | 4658 |  | 2147 | 3.675% | 102.933% | 79.510 s | 3248.800 MB | 3483.598 MB | 16464.136 MB | 16931.059 MB | 76.390625 MB | 615.730469 MB |
| lsb_grid_worker | 4649 |  | 2147 | 0.000% | 0.000% | 0.000 s | 3.367 MB | 3.367 MB | 7.570 MB | 7.570 MB | 0.000000 MB | 0.000000 MB |
| docker-init | 4916 | sandbox_agent_lsb-antigravity_0000_0000 | 2121 | 0.002% | 0.995% | 0.040 s | 0.551 MB | 0.551 MB | 1.039 MB | 1.039 MB | n/a MB | n/a MB |
| VLLM::EngineCor | 4698 |  | 2147 | 1.287% | 58.384% | 27.800 s | 2322.501 MB | 2322.539 MB | 21204.176 MB | 21204.191 MB | 0.000000 MB | 0.011719 MB |
| antigravity | 5063 | sandbox_agent_lsb-antigravity_0000_0000 | 2095 | 2.049% | 34.726% | 43.160 s | 312.244 MB | 349.680 MB | 2252.810 MB | 2312.930 MB | n/a MB | n/a MB |
| python3 | 5147 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 16.699 MB | 16.699 MB | 22.184 MB | 22.184 MB | n/a MB | n/a MB |
| sh | 5146 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.410 MB | 1.410 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5168 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 7.582 MB | 7.582 MB | 11.938 MB | 11.938 MB | n/a MB | n/a MB |
| python3 | 5196 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 5.590 MB | 5.590 MB | 11.512 MB | 11.512 MB | n/a MB | n/a MB |
| sh | 5195 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.461 MB | 1.461 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| sh | 5205 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.520 MB | 1.520 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5206 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 20.172 MB | 20.172 MB | 25.441 MB | 25.441 MB | n/a MB | n/a MB |
| sh | 5227 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.492 MB | 1.492 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5228 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 21.465 MB | 21.465 MB | 26.754 MB | 26.754 MB | n/a MB | n/a MB |
| sh | 5453 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.461 MB | 1.461 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5454 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 16.203 MB | 16.203 MB | 20.848 MB | 20.848 MB | n/a MB | n/a MB |
| sh | 5470 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.293 MB | 1.293 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5471 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 15.133 MB | 15.133 MB | 20.156 MB | 20.156 MB | n/a MB | n/a MB |
| antigravity | 5486 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 285.164 MB | 285.164 MB | 2247.828 MB | 2247.828 MB | n/a MB | n/a MB |
| sh | 5494 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.492 MB | 1.492 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5495 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 20.383 MB | 20.383 MB | 25.059 MB | 25.059 MB | n/a MB | n/a MB |
| sh | 5537 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.434 MB | 1.434 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5538 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 10.359 MB | 10.359 MB | 15.062 MB | 15.062 MB | n/a MB | n/a MB |
| sh | 5553 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.410 MB | 1.410 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5554 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 20.820 MB | 20.820 MB | 25.715 MB | 25.715 MB | n/a MB | n/a MB |
| sh | 5562 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.445 MB | 1.445 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| sh | 5563 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.445 MB | 1.445 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5578 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 16.449 MB | 16.449 MB | 21.848 MB | 21.848 MB | n/a MB | n/a MB |
| sh | 5577 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.461 MB | 1.461 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5595 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 11.414 MB | 11.414 MB | 19.914 MB | 19.914 MB | n/a MB | n/a MB |
| sh | 5594 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.520 MB | 1.520 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| sh | 5599 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.445 MB | 1.445 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5600 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 21.211 MB | 21.211 MB | 26.926 MB | 26.926 MB | n/a MB | n/a MB |
| sh | 5607 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.352 MB | 1.352 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5608 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 21.449 MB | 21.449 MB | 27.047 MB | 27.047 MB | n/a MB | n/a MB |
| python3 | 5617 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 8.805 MB | 8.805 MB | 13.551 MB | 13.551 MB | n/a MB | n/a MB |
| sh | 5616 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.586 MB | 1.586 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5723 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 20.484 MB | 20.484 MB | 25.461 MB | 25.461 MB | n/a MB | n/a MB |
| sh | 5722 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.461 MB | 1.461 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5732 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 143.871 MB | 143.871 MB | 1978.641 MB | 1978.641 MB | n/a MB | n/a MB |
| bash | 5731 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.707 MB | 2.707 MB | 3.859 MB | 3.859 MB | n/a MB | n/a MB |
| sh | 5741 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.461 MB | 1.461 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5742 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 20.527 MB | 20.527 MB | 25.445 MB | 25.445 MB | n/a MB | n/a MB |
| bash | 5743 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.699 MB | 2.699 MB | 3.996 MB | 3.996 MB | n/a MB | n/a MB |
| python3 | 5745 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 208.281 MB | 208.281 MB | 1985.203 MB | 1985.203 MB | n/a MB | n/a MB |
| python3 | 5759 | sandbox_agent_lsb-antigravity_0000_0000 | 3 | 171.938% | 171.963% | 3.460 s | 142.126 MB | 219.695 MB | 1415.888 MB | 2011.457 MB | n/a MB | n/a MB |
| bash | 5758 | sandbox_agent_lsb-antigravity_0000_0000 | 3 | 0.000% | 0.000% | 0.000 s | 2.926 MB | 2.926 MB | 4.000 MB | 4.000 MB | n/a MB | n/a MB |
| python3 | 5788 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 14.355 MB | 14.355 MB | 207.344 MB | 207.344 MB | n/a MB | n/a MB |
| bash | 5787 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.797 MB | 2.797 MB | 3.996 MB | 3.996 MB | n/a MB | n/a MB |
| sh | 5817 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.340 MB | 1.340 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 5818 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 8.855 MB | 8.855 MB | 13.551 MB | 13.551 MB | n/a MB | n/a MB |
| python3 | 5832 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 133.441 MB | 133.441 MB | 1980.348 MB | 1980.348 MB | n/a MB | n/a MB |
| bash | 5831 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.516 MB | 2.516 MB | 3.992 MB | 3.992 MB | n/a MB | n/a MB |
| bash | 5872 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.824 MB | 2.824 MB | 3.996 MB | 3.996 MB | n/a MB | n/a MB |
| python3 | 5873 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 43.250 MB | 43.250 MB | 1928.242 MB | 1928.242 MB | n/a MB | n/a MB |
| python3 | 5908 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 15.145 MB | 15.145 MB | 20.086 MB | 20.086 MB | n/a MB | n/a MB |
| sh | 5907 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.410 MB | 1.410 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| sh | 6016 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.387 MB | 1.387 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 6017 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 14.738 MB | 14.738 MB | 20.086 MB | 20.086 MB | n/a MB | n/a MB |
| sh | 6020 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.402 MB | 1.402 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 6021 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 14.910 MB | 14.910 MB | 20.086 MB | 20.086 MB | n/a MB | n/a MB |
| python3 | 6352 | sandbox_agent_lsb-antigravity_0000_0000 | 3 | 148.181% | 161.276% | 3.010 s | 99.224 MB | 144.051 MB | 1406.302 MB | 2006.035 MB | n/a MB | n/a MB |
| bash | 6351 | sandbox_agent_lsb-antigravity_0000_0000 | 3 | 0.000% | 0.000% | 0.000 s | 2.598 MB | 2.598 MB | 3.992 MB | 3.992 MB | n/a MB | n/a MB |
| python3 | 14579 | sandbox_agent_lsb-antigravity_0000_0000 | 2 | 181.290% | 181.290% | 1.910 s | 253.791 MB | 296.605 MB | 2088.459 MB | 2106.422 MB | n/a MB | n/a MB |
| bash | 14578 | sandbox_agent_lsb-antigravity_0000_0000 | 2 | 0.000% | 0.000% | 0.000 s | 2.844 MB | 2.844 MB | 4.020 MB | 4.020 MB | n/a MB | n/a MB |
| sh | 14588 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.586 MB | 1.586 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 14589 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 21.324 MB | 21.324 MB | 27.031 MB | 27.031 MB | n/a MB | n/a MB |
| bash | 14592 | sandbox_agent_lsb-antigravity_0000_0000 | 2 | 0.000% | 0.000% | 0.000 s | 2.969 MB | 2.969 MB | 4.004 MB | 4.004 MB | n/a MB | n/a MB |
| python3 | 14593 | sandbox_agent_lsb-antigravity_0000_0000 | 2 | 169.017% | 169.017% | 1.700 s | 248.059 MB | 283.910 MB | 2059.375 MB | 2069.289 MB | n/a MB | n/a MB |
| bash | 14623 | sandbox_agent_lsb-antigravity_0000_0000 | 6 | 0.000% | 0.000% | 0.000 s | 2.910 MB | 2.910 MB | 4.039 MB | 4.039 MB | n/a MB | n/a MB |
| python3 | 14624 | sandbox_agent_lsb-antigravity_0000_0000 | 6 | 173.386% | 176.207% | 8.750 s | 188.879 MB | 227.453 MB | 1992.548 MB | 2009.395 MB | n/a MB | n/a MB |
| python3 | 14635 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 21.527 MB | 21.527 MB | 27.016 MB | 27.016 MB | n/a MB | n/a MB |
| sh | 14634 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.457 MB | 1.457 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| bash | 14637 | sandbox_agent_lsb-antigravity_0000_0000 | 6 | 0.000% | 0.000% | 0.000 s | 2.863 MB | 2.863 MB | 3.992 MB | 3.992 MB | n/a MB | n/a MB |
| python3 | 14638 | sandbox_agent_lsb-antigravity_0000_0000 | 6 | 172.838% | 175.061% | 8.690 s | 60.003 MB | 66.188 MB | 284.023 MB | 290.125 MB | n/a MB | n/a MB |
| python3 | 14653 | sandbox_agent_lsb-antigravity_0000_0000 | 3 | 166.502% | 169.946% | 3.350 s | 213.230 MB | 297.414 MB | 2036.517 MB | 2079.715 MB | n/a MB | n/a MB |
| bash | 14652 | sandbox_agent_lsb-antigravity_0000_0000 | 3 | 0.000% | 0.000% | 0.000 s | 2.840 MB | 2.840 MB | 4.000 MB | 4.000 MB | n/a MB | n/a MB |
| python3 | 14687 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 52.645 MB | 52.645 MB | 59.562 MB | 59.562 MB | n/a MB | n/a MB |
| bash | 14686 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.645 MB | 2.645 MB | 4.004 MB | 4.004 MB | n/a MB | n/a MB |
| antigravity | 14706 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 330.348 MB | 330.348 MB | 2248.578 MB | 2248.578 MB | n/a MB | n/a MB |
| python3 | 14721 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 18.430 MB | 18.430 MB | 24.223 MB | 24.223 MB | n/a MB | n/a MB |
| sh | 14720 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.520 MB | 1.520 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 14731 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 19.168 MB | 19.168 MB | 24.680 MB | 24.680 MB | n/a MB | n/a MB |
| sh | 14730 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.348 MB | 1.348 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| sh | 14789 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.461 MB | 1.461 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 14790 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 15.027 MB | 15.027 MB | 20.086 MB | 20.086 MB | n/a MB | n/a MB |
| bash | 14806 | sandbox_agent_lsb-antigravity_0000_0000 | 5 | 0.000% | 0.000% | 0.000 s | 2.707 MB | 2.707 MB | 3.992 MB | 3.992 MB | n/a MB | n/a MB |
| python3 | 14807 | sandbox_agent_lsb-antigravity_0000_0000 | 5 | 172.956% | 173.785% | 6.960 s | 99.586 MB | 116.340 MB | 321.284 MB | 337.914 MB | n/a MB | n/a MB |
| sh | 14816 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.461 MB | 1.461 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 14817 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 9.602 MB | 9.602 MB | 13.551 MB | 13.551 MB | n/a MB | n/a MB |
| bash | 14818 | sandbox_agent_lsb-antigravity_0000_0000 | 8 | 0.000% | 0.000% | 0.000 s | 2.637 MB | 2.637 MB | 4.000 MB | 4.000 MB | n/a MB | n/a MB |
| python3 | 14819 | sandbox_agent_lsb-antigravity_0000_0000 | 8 | 132.437% | 175.393% | 9.340 s | 115.881 MB | 142.570 MB | 2000.043 MB | 2030.754 MB | n/a MB | n/a MB |
| bash | 14832 | sandbox_agent_lsb-antigravity_0000_0000 | 6 | 0.000% | 0.000% | 0.000 s | 2.824 MB | 2.824 MB | 4.008 MB | 4.008 MB | n/a MB | n/a MB |
| python3 | 14833 | sandbox_agent_lsb-antigravity_0000_0000 | 6 | 113.888% | 169.028% | 5.730 s | 613.654 MB | 781.668 MB | 1884.469 MB | 2271.641 MB | n/a MB | n/a MB |
| sh | 14837 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.402 MB | 1.402 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 14838 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 16.516 MB | 16.516 MB | 21.848 MB | 21.848 MB | n/a MB | n/a MB |
| bash | 14845 | sandbox_agent_lsb-antigravity_0000_0000 | 7 | 0.000% | 0.000% | 0.000 s | 2.770 MB | 2.770 MB | 4.020 MB | 4.020 MB | n/a MB | n/a MB |
| python3 | 14846 | sandbox_agent_lsb-antigravity_0000_0000 | 7 | 130.721% | 173.091% | 7.890 s | 534.772 MB | 777.047 MB | 1659.425 MB | 2253.770 MB | n/a MB | n/a MB |
| bash | 14877 | sandbox_agent_lsb-antigravity_0000_0000 | 6 | 0.000% | 0.000% | 0.000 s | 2.922 MB | 2.922 MB | 4.152 MB | 4.152 MB | n/a MB | n/a MB |
| python3 | 14878 | sandbox_agent_lsb-antigravity_0000_0000 | 6 | 126.204% | 169.966% | 6.360 s | 535.789 MB | 672.008 MB | 2077.980 MB | 2164.648 MB | n/a MB | n/a MB |
| sh | 14887 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.430 MB | 1.430 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| python3 | 14888 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 19.969 MB | 19.969 MB | 25.062 MB | 25.062 MB | n/a MB | n/a MB |
| python3 | 14918 | sandbox_agent_lsb-antigravity_0000_0000 | 19 | 153.802% | 182.063% | 27.930 s | 617.662 MB | 748.625 MB | 2010.078 MB | 2172.105 MB | n/a MB | n/a MB |
| python3 | 14933 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 20.930 MB | 20.930 MB | 25.832 MB | 25.832 MB | n/a MB | n/a MB |
| sh | 14932 | sandbox_agent_lsb-antigravity_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.434 MB | 1.434 MB | 2.531 MB | 2.531 MB | n/a MB | n/a MB |
| docker | 14988 |  | 22 | 0.000% | 0.000% | 0.000 s | 30.555 MB | 30.555 MB | 1843.512 MB | 1843.512 MB | 0.000000 MB | 0.000000 MB |

## GPU metrics

| GPU | Util avg | Util peak | VRAM avg | VRAM peak | Power avg | Power peak | Energy |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1.136% | 100.000% | 11995.930 MB | 12282.000 MB | 28.120 W | 69.429 W | 60710.333 J |

## Sandbox metrics

| Sandbox | CPU avg | CPU peak | CPU time | Memory avg | Memory peak | Disk read | Disk write | Net receive | Net transmit |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| sandbox_agent_lsb-antigravity_0000_0000 | 49.942% | 215.693% | 1065.392 s | 332.136 MB | 717.078 MB | 23.324219 MB | 250.683594 MB | 0.197354 MB | 14.878266 MB |

## Incomplete spans

| Label | Thread | Elapsed at stop (s) | Outcome |
|---|---:|---:|---|
| orchestrator:scheduler | 4806 | 2160.114 | interrupted |
| tool:run_command | -1 | 2098.305 | interrupted |
| tool:run_command | -1 | 2093.415 | interrupted |
| tool:read_file | -1 | 2088.756 | interrupted |
| tool:read_file | -1 | 2073.805 | interrupted |
| tool:read_file | -1 | 2051.360 | interrupted |
| tool:mcp__agency__generate | -1 | 2039.231 | interrupted |
| tool:run_command | -1 | 2029.415 | interrupted |
| tool:run_command | -1 | 2025.661 | interrupted |
| tool:mcp__agency__generate | -1 | 2009.207 | interrupted |
| tool:mcp__agency__generate | -1 | 1989.022 | interrupted |
| tool:run_command | -1 | 1961.007 | interrupted |
| tool:run_command | -1 | 1953.452 | interrupted |
| tool:mcp__agency__generate | -1 | 1939.765 | interrupted |
| tool:run_command | -1 | 1925.324 | interrupted |
| tool:update_steps | -1 | 1910.435 | interrupted |
| tool:update_steps | -1 | 1881.792 | interrupted |
| tool:mcp__agency__patch | -1 | 1855.530 | interrupted |
| tool:mcp__agency__patch | -1 | 1815.472 | interrupted |
| tool:run_command | -1 | 1797.444 | interrupted |
| tool:run_command | -1 | 1786.646 | interrupted |
| tool:mcp__agency__trace | -1 | 1772.916 | interrupted |
| tool:read_file | -1 | 1768.671 | interrupted |
| tool:mcp__agency__patch | -1 | 1758.623 | interrupted |
| tool:run_command | -1 | 1723.093 | interrupted |
| tool:run_command | -1 | 1690.926 | interrupted |
| tool:update_steps | -1 | 1675.897 | interrupted |
| tool:mcp__agency__inspect | -1 | 1649.751 | interrupted |
| tool:run_command | -1 | 1625.581 | interrupted |
| tool:write_file | -1 | 1611.531 | interrupted |
| tool:run_command | -1 | 1589.220 | interrupted |
| tool:run_command | -1 | 1546.355 | interrupted |
| tool:run_command | -1 | 1500.872 | interrupted |
| tool:run_command | -1 | 1441.989 | interrupted |
| tool:run_command | -1 | 1400.014 | interrupted |
| tool:mcp__agency__inspect | -1 | 1370.784 | interrupted |
| tool:run_command | -1 | 1334.697 | interrupted |
| tool:run_command | -1 | 1279.550 | interrupted |
| tool:mcp__agency__trace | -1 | 1259.827 | interrupted |
| tool:run_command | -1 | 1219.924 | interrupted |
| tool:run_command | -1 | 1132.441 | interrupted |
| tool:update_steps | -1 | 1067.397 | interrupted |
| tool:run_command | -1 | 1037.635 | interrupted |
| tool:run_command | -1 | 973.806 | interrupted |
| tool:run_command | -1 | 916.622 | interrupted |
| tool:run_command | -1 | 839.886 | interrupted |
| tool:run_command | -1 | 796.937 | interrupted |
| tool:run_command | -1 | 744.190 | interrupted |
| tool:run_command | -1 | 703.964 | interrupted |
| tool:run_command | -1 | 648.270 | interrupted |
| tool:run_command | -1 | 639.535 | interrupted |
| tool:run_command | -1 | 633.068 | interrupted |
| tool:mcp__agency__inspect_module_inputs | -1 | 582.366 | interrupted |
| tool:run_command | -1 | 559.028 | interrupted |
| tool:mcp__agency__trace | -1 | 506.329 | interrupted |
| tool:update_steps | -1 | 447.053 | interrupted |
| tool:run_command | -1 | 400.464 | interrupted |
| tool:run_command | -1 | 337.492 | interrupted |
| tool:run_command | -1 | 273.026 | interrupted |
| tool:run_command | -1 | 193.856 | interrupted |
| tool:run_command | -1 | 165.196 | interrupted |
| tool:mcp__agency__inspect | -1 | 149.204 | interrupted |
| tool:write_file | -1 | 90.548 | interrupted |
| tool:update_steps | -1 | 28.341 | interrupted |
| tool:mcp__agency__commit_adapter | -1 | 16.664 | interrupted |
| tool:update_steps | -1 | 9.668 | interrupted |

## Span metrics

| Label | Completed/started | Failed | Interrupted | Wall (s) | CPU (s) | Blocked (s) | Disk read (MB) | Mean (ms) | p50 (ms) | p95 (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| run:write_lora_adapter | 1/1 | 0 | 0 | 2134.244 | n/a | n/a | 23.324 | 2134244.413 | 2134244.413 | 2134244.413 |
| engine:execute | 1/1 | 0 | 0 | 2134.242 | 2.522 | 2131.720 | 23.324 | 2134242.357 | 2134242.357 | 2134242.357 |
| harness:attempt_rpc | 1/1 | 0 | 0 | 2107.939 | 0.030 | 2107.909 | 23.324 | 2107938.590 | 2107938.590 | 2107938.590 |
| llm:attempt | 67/67 | 0 | 0 | 1907.237 | 4.397 | 1902.809 | 4.954 | 28466.217 | 23743.621 | 62771.123 |
| tool:mcp__agency__inspect_module_inputs | 9/10 | 0 | 1 | 27.085 | n/a | n/a | 0.000 | 3009.400 | 3375.082 | 3751.355 |
| tool:run_command | 9/46 | 0 | 37 | 26.808 | n/a | n/a | 0.595 | 2978.631 | 238.555 | 13765.441 |
| run:container_call | 13/13 | 0 | 0 | 22.835 | 0.002 | 22.832 | 0.000 | 1756.501 | 37.521 | 8988.360 |
| teardown:commit | 1/1 | 0 | 0 | 22.403 | 0.004 | 22.399 | 0.000 | 22403.241 | 22403.241 | 22403.241 |
| sandbox:commit | 1/1 | 0 | 0 | 22.223 | 0.002 | 22.220 | 0.000 | 22222.836 | 22222.836 | 22222.836 |
| checkpoint.total | 1/1 | 0 | 0 | 22.223 | 0.002 | 22.220 | 0.000 | 22222.707 | 22222.707 | 22222.707 |
| checkpoint.fs_snapshot | 1/1 | 0 | 0 | 22.223 | 0.002 | 22.220 | 0.000 | 22222.564 | 22222.564 | 22222.564 |
| tool:mcp__agency__inspect | 4/7 | 0 | 3 | 9.268 | n/a | n/a | 0.000 | 2316.972 | 2240.417 | 3214.116 |
| tool:mcp__agency__patch | 10/13 | 0 | 3 | 3.725 | n/a | n/a | 0.000 | 372.538 | 370.751 | 388.083 |
| tool:mcp__agency__generate | 2/6 | 0 | 4 | 3.279 | n/a | n/a | 0.000 | 1639.267 | 1639.267 | 2649.895 |
| sandbox:ensure_daemon | 1/1 | 0 | 0 | 3.171 | 0.724 | 2.447 | 0.000 | 3170.981 | 3170.981 | 3170.981 |
| runtime.harness_start | 1/1 | 0 | 0 | 3.171 | 0.724 | 2.447 | 0.000 | 3170.769 | 3170.769 | 3170.769 |
| tool:mcp__agency__attribution | 4/4 | 0 | 0 | 2.154 | n/a | n/a | 0.000 | 538.480 | 275.765 | 1173.486 |
| tool:mcp__agency__trace | 2/5 | 0 | 3 | 0.935 | n/a | n/a | 0.000 | 467.487 | 467.487 | 711.348 |
| tool:mcp__agency__attention | 3/3 | 0 | 0 | 0.895 | n/a | n/a | 0.000 | 298.405 | 267.732 | 371.988 |
| syscall:connect | 296/296 | 0 | 0 | 0.804 | n/a | n/a | 0.129 | 2.717 | 2.273 | 4.749 |
| syscall:execve | 571/571 | 0 | 0 | 0.750 | n/a | n/a | 0.168 | 1.313 | 1.214 | 1.479 |
| syscall:sendto | 314/314 | 0 | 0 | 0.735 | n/a | n/a | 0.118 | 2.340 | 2.252 | 3.925 |
| sandbox:start | 1/1 | 0 | 0 | 0.362 | 0.002 | 0.360 | 0.000 | 362.500 | 362.500 | 362.500 |
| runtime.container_create | 1/1 | 0 | 0 | 0.362 | 0.002 | 0.360 | 0.000 | 362.357 | 362.357 | 362.357 |
| sandbox:create | 1/1 | 0 | 0 | 0.347 | 0.250 | 0.097 | 0.000 | 347.246 | 347.246 | 347.246 |
| tool:read_file | 2/6 | 0 | 4 | 0.336 | n/a | n/a | 0.062 | 168.183 | 168.183 | 175.902 |
| tool:mcp__agency__submit_output | 1/1 | 0 | 0 | 0.216 | n/a | n/a | 0.000 | 216.385 | 216.385 | 216.385 |
| sandbox:stop | 1/1 | 0 | 0 | 0.180 | 0.002 | 0.179 | 0.000 | 180.172 | 180.172 | 180.172 |
| agency:services_close | 1/1 | 0 | 0 | 0.154 | 0.001 | 0.153 | 0.000 | 154.365 | 154.365 | 154.365 |
| agency:services_start | 1/1 | 0 | 0 | 0.074 | 0.042 | 0.032 | 0.000 | 73.875 | 73.875 | 73.875 |
| run:detect | 1/1 | 0 | 0 | 0.059 | 0.001 | 0.058 | 0.000 | 58.690 | 58.690 | 58.690 |
| agency:decode_harness_result | 1/1 | 0 | 0 | 0.055 | 0.055 | 0.000 | 0.000 | 55.124 | 55.124 | 55.124 |
| agent:create | 1/1 | 0 | 0 | 0.052 | 0.009 | 0.042 | 0.000 | 51.555 | 51.555 | 51.555 |
| syscall:bind | 4/4 | 0 | 0 | 0.008 | n/a | n/a | 0.000 | 1.985 | 1.975 | 2.626 |
| sync:submission | 1/1 | 0 | 0 | 0.001 | 0.000 | 0.001 | 0.000 | 1.263 | 1.263 | 1.263 |
| sync:container | 13/13 | 0 | 0 | 0.001 | 0.001 | 0.000 | 0.000 | 0.071 | 0.070 | 0.096 |
| sync:scheduler_queue | 1/1 | 0 | 0 | 0.000 | n/a | n/a | 0.000 | 0.192 | 0.192 | 0.192 |
| resolve | 1/1 | 0 | 0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.096 | 0.096 | 0.096 |
| tool:write_file | 0/2 | 0 | 2 | 0.000 | n/a | n/a | n/a | n/a | n/a | n/a |
| tool:mcp__agency__commit_adapter | 0/1 | 0 | 1 | 0.000 | n/a | n/a | n/a | n/a | n/a | n/a |
| orchestrator:scheduler | 0/1 | 0 | 1 | 0.000 | n/a | n/a | n/a | n/a | n/a | n/a |
| tool:update_steps | 0/7 | 0 | 7 | 0.000 | n/a | n/a | n/a | n/a | n/a | n/a |

## Resource metrics

| Metric | Unit | Samples | Mean | Min | Max | Last | Total | Energy |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| dockerd CPU | percent | 2146 | 0.418 | 0.038 | 50.713 | 0.099 | 9.015297 CPU seconds | n/a |
| GPU 0 memory | MB | 2147 | 11995.930 | 11670.000 | 12282.000 | 12282.000 | n/a | n/a |
| GPU 0 power | W | 2147 | 28.120 | 27.177 | 69.429 | 27.336 | n/a | 60710.333 J |
| GPU 0 proc / 4658-108358 / sandbox / ~ / device / GPU-b25edd60-9d3c-88a0-8f80-a97e0a44d3dc memory | MB | 2147 | 3369.012 | 3118.000 | 3652.000 | 3652.000 | n/a | n/a |
| GPU 0 proc / 4658-108358 / sandbox / ~ / device / GPU-b25edd60-9d3c-88a0-8f80-a97e0a44d3dc estimated power | W | 1991 | 1.522 | 0.000 | 54.242 | 0.000 | n/a | n/a |
| GPU 0 proc / 4658-108358 / sandbox / ~ / device / GPU-b25edd60-9d3c-88a0-8f80-a97e0a44d3dc utilization | percent | 1991 | 1.108 | 0.000 | 45.000 | 0.000 | n/a | n/a |
| GPU 0 proc / 4698-110253 / sandbox / ~ / device / GPU-b25edd60-9d3c-88a0-8f80-a97e0a44d3dc memory | MB | 2147 | 8144.918 | 8070.000 | 8148.000 | 8148.000 | n/a | n/a |
| GPU 0 proc / 4698-110253 / sandbox / ~ / device / GPU-b25edd60-9d3c-88a0-8f80-a97e0a44d3dc estimated power | W | 129 | 2.627 | 0.000 | 59.709 | 0.000 | n/a | n/a |
| GPU 0 proc / 4698-110253 / sandbox / ~ / device / GPU-b25edd60-9d3c-88a0-8f80-a97e0a44d3dc utilization | percent | 129 | 2.822 | 0.000 | 86.000 | 0.000 | n/a | n/a |
| GPU 0 processes memory | MB | 2147 | 11513.930 | 11188.000 | 11800.000 | 11800.000 | n/a | n/a |
| GPU 0 utilization | percent | 2147 | 1.136 | 0.000 | 100.000 | 0.000 | n/a | n/a |
| host cpu_count | CPUs | 2147 | 4.000 | 4.000 | 4.000 | 4.000 | n/a | n/a |
| host cpu_psi_some_pct | percent of wall time stalled | 2146 | 2.464 | 0.066 | 77.066 | 0.256 | n/a | n/a |
| host cpu_util_pct | percent of all host CPUs | 2146 | 14.409 | 0.000 | 75.062 | 0.500 | n/a | n/a |
| host disk_read_mb_s | MB/s | 2146 | 0.873 | 0.000 | 235.270 | 0.000 | n/a | n/a |
| host disk_write_mb_s | MB/s | 2146 | 0.555 | 0.000 | 59.316 | 0.000 | n/a | n/a |
| host io_psi_full_pct | percent of wall time stalled | 2146 | 0.464 | 0.000 | 41.853 | 0.000 | n/a | n/a |
| host io_psi_some_pct | percent of wall time stalled | 2146 | 0.470 | 0.000 | 41.989 | 0.000 | n/a | n/a |
| host mem_total_mb | MB | 2147 | 15363.547 | 15363.547 | 15363.547 | 15363.547 | n/a | n/a |
| host mem_used_mb | MB | 2147 | 7438.331 | 6771.918 | 7954.000 | 7424.598 | n/a | n/a |
| host memory_psi_full_pct | percent of wall time stalled | 2146 | 0.000 | 0.000 | 0.000 | 0.000 | n/a | n/a |
| host memory_psi_some_pct | percent of wall time stalled | 2146 | 0.000 | 0.000 | 0.000 | 0.000 | n/a | n/a |
| host net_rx_mb_s | MB/s | 2146 | 0.001 | 0.000 | 0.108 | 0.000 | n/a | n/a |
| host net_tx_mb_s | MB/s | 2146 | 0.032 | 0.000 | 2.162 | 0.000 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14578) CPU | percent | 1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14578) rss_mb | MB | 2 | 2.844 | 2.844 | 2.844 | 2.844 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14578) main thread run-queue wait | percent | 1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14578) vms_mb | MB | 2 | 4.020 | 4.020 | 4.020 | 4.020 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14579) CPU | percent | 1 | 181.290 | 181.290 | 181.290 | 181.290 | 1.910000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14579) rss_mb | MB | 2 | 253.791 | 210.977 | 296.605 | 296.605 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14579) main thread run-queue wait | percent | 1 | 76.191 | 76.191 | 76.191 | 76.191 | 0.802718 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14579) vms_mb | MB | 2 | 2088.459 | 2070.496 | 2106.422 | 2106.422 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 14588) rss_mb | MB | 1 | 1.586 | 1.586 | 1.586 | 1.586 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 14588) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 14589) rss_mb | MB | 1 | 21.324 | 21.324 | 21.324 | 21.324 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 14589) vms_mb | MB | 1 | 27.031 | 27.031 | 27.031 | 27.031 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14592) CPU | percent | 1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14592) rss_mb | MB | 2 | 2.969 | 2.969 | 2.969 | 2.969 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14592) main thread run-queue wait | percent | 1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14592) vms_mb | MB | 2 | 4.004 | 4.004 | 4.004 | 4.004 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14593) CPU | percent | 1 | 169.017 | 169.017 | 169.017 | 169.017 | 1.700000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14593) rss_mb | MB | 2 | 248.059 | 212.207 | 283.910 | 283.910 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14593) main thread run-queue wait | percent | 1 | 59.898 | 59.898 | 59.898 | 59.898 | 0.602461 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14593) vms_mb | MB | 2 | 2059.375 | 2049.461 | 2069.289 | 2069.289 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14623) CPU | percent | 5 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14623) rss_mb | MB | 6 | 2.910 | 2.910 | 2.910 | 2.910 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14623) main thread run-queue wait | percent | 5 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14623) vms_mb | MB | 6 | 4.039 | 4.039 | 4.039 | 4.039 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14624) CPU | percent | 5 | 173.386 | 170.076 | 176.207 | 170.390 | 8.750000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14624) rss_mb | MB | 6 | 188.879 | 108.590 | 227.453 | 227.453 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14624) main thread run-queue wait | percent | 5 | 69.133 | 57.372 | 74.913 | 74.913 | 3.489024 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14624) vms_mb | MB | 6 | 1992.548 | 1971.727 | 2009.395 | 2009.395 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 14634) rss_mb | MB | 1 | 1.457 | 1.457 | 1.457 | 1.457 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 14634) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 14635) rss_mb | MB | 1 | 21.527 | 21.527 | 21.527 | 21.527 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 14635) vms_mb | MB | 1 | 27.016 | 27.016 | 27.016 | 27.016 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14637) CPU | percent | 5 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14637) rss_mb | MB | 6 | 2.863 | 2.863 | 2.863 | 2.863 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14637) main thread run-queue wait | percent | 5 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14637) vms_mb | MB | 6 | 3.992 | 3.992 | 3.992 | 3.992 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14638) CPU | percent | 5 | 172.838 | 168.093 | 175.061 | 174.042 | 8.690000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14638) rss_mb | MB | 6 | 60.003 | 53.238 | 66.188 | 66.188 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14638) main thread run-queue wait | percent | 5 | 69.004 | 51.224 | 75.008 | 72.449 | 3.469266 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14638) vms_mb | MB | 6 | 284.023 | 277.332 | 290.125 | 290.125 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14652) CPU | percent | 2 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14652) rss_mb | MB | 3 | 2.840 | 2.840 | 2.840 | 2.840 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14652) main thread run-queue wait | percent | 2 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14652) vms_mb | MB | 3 | 4.000 | 4.000 | 4.000 | 4.000 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14653) CPU | percent | 2 | 166.502 | 163.057 | 169.946 | 163.057 | 3.350000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14653) rss_mb | MB | 3 | 213.230 | 153.473 | 297.414 | 297.414 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14653) main thread run-queue wait | percent | 2 | 60.395 | 58.703 | 62.088 | 62.088 | 1.215140 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14653) vms_mb | MB | 3 | 2036.517 | 1971.438 | 2079.715 | 2079.715 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14686) rss_mb | MB | 1 | 2.645 | 2.645 | 2.645 | 2.645 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14686) vms_mb | MB | 1 | 4.004 | 4.004 | 4.004 | 4.004 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14687) rss_mb | MB | 1 | 52.645 | 52.645 | 52.645 | 52.645 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14687) vms_mb | MB | 1 | 59.562 | 59.562 | 59.562 | 59.562 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — antigravity (PID 14706) rss_mb | MB | 1 | 330.348 | 330.348 | 330.348 | 330.348 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — antigravity (PID 14706) vms_mb | MB | 1 | 2248.578 | 2248.578 | 2248.578 | 2248.578 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 14720) rss_mb | MB | 1 | 1.520 | 1.520 | 1.520 | 1.520 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 14720) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 14721) rss_mb | MB | 1 | 18.430 | 18.430 | 18.430 | 18.430 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 14721) vms_mb | MB | 1 | 24.223 | 24.223 | 24.223 | 24.223 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 14730) rss_mb | MB | 1 | 1.348 | 1.348 | 1.348 | 1.348 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 14730) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 14731) rss_mb | MB | 1 | 19.168 | 19.168 | 19.168 | 19.168 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 14731) vms_mb | MB | 1 | 24.680 | 24.680 | 24.680 | 24.680 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 14789) rss_mb | MB | 1 | 1.461 | 1.461 | 1.461 | 1.461 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 14789) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 14790) rss_mb | MB | 1 | 15.027 | 15.027 | 15.027 | 15.027 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 14790) vms_mb | MB | 1 | 20.086 | 20.086 | 20.086 | 20.086 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14806) CPU | percent | 4 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14806) rss_mb | MB | 5 | 2.707 | 2.707 | 2.707 | 2.707 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14806) main thread run-queue wait | percent | 4 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14806) vms_mb | MB | 5 | 3.992 | 3.992 | 3.992 | 3.992 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14807) CPU | percent | 4 | 172.956 | 172.015 | 173.785 | 172.963 | 6.960000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14807) rss_mb | MB | 5 | 99.586 | 75.172 | 116.340 | 116.340 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14807) main thread run-queue wait | percent | 4 | 69.938 | 67.571 | 73.764 | 73.764 | 2.814415 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14807) vms_mb | MB | 5 | 321.284 | 297.297 | 337.914 | 337.914 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 14816) rss_mb | MB | 1 | 1.461 | 1.461 | 1.461 | 1.461 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 14816) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 14817) rss_mb | MB | 1 | 9.602 | 9.602 | 9.602 | 9.602 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 14817) vms_mb | MB | 1 | 13.551 | 13.551 | 13.551 | 13.551 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14818) CPU | percent | 7 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14818) rss_mb | MB | 8 | 2.637 | 2.637 | 2.637 | 2.637 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14818) main thread run-queue wait | percent | 7 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14818) vms_mb | MB | 8 | 4.000 | 4.000 | 4.000 | 4.000 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14819) CPU | percent | 7 | 132.437 | 65.610 | 175.393 | 162.792 | 9.340000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14819) rss_mb | MB | 8 | 115.881 | 40.887 | 142.570 | 142.570 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14819) main thread run-queue wait | percent | 7 | 40.671 | 14.065 | 73.923 | 44.778 | 2.868228 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14819) vms_mb | MB | 8 | 2000.043 | 1898.664 | 2030.754 | 2030.754 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14832) CPU | percent | 5 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14832) rss_mb | MB | 6 | 2.824 | 2.824 | 2.824 | 2.824 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14832) main thread run-queue wait | percent | 5 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14832) vms_mb | MB | 6 | 4.008 | 4.008 | 4.008 | 4.008 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14833) CPU | percent | 5 | 113.888 | 78.531 | 169.028 | 78.531 | 5.730000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14833) rss_mb | MB | 6 | 613.654 | 22.672 | 781.668 | 781.668 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14833) main thread run-queue wait | percent | 5 | 23.613 | 8.912 | 57.346 | 9.924 | 1.187778 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14833) vms_mb | MB | 6 | 1884.469 | 214.566 | 2271.641 | 2235.879 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 14837) rss_mb | MB | 1 | 1.402 | 1.402 | 1.402 | 1.402 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 14837) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 14838) rss_mb | MB | 1 | 16.516 | 16.516 | 16.516 | 16.516 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 14838) vms_mb | MB | 1 | 21.848 | 21.848 | 21.848 | 21.848 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14845) CPU | percent | 6 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14845) rss_mb | MB | 7 | 2.770 | 2.770 | 2.770 | 2.770 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14845) main thread run-queue wait | percent | 6 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14845) vms_mb | MB | 7 | 4.020 | 4.020 | 4.020 | 4.020 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14846) CPU | percent | 6 | 130.721 | 89.496 | 173.091 | 173.071 | 7.890000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14846) rss_mb | MB | 7 | 534.772 | 15.141 | 777.047 | 244.445 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14846) main thread run-queue wait | percent | 6 | 30.743 | 10.839 | 70.909 | 70.909 | 1.855031 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14846) vms_mb | MB | 7 | 1659.425 | 209.473 | 2253.770 | 463.562 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14877) CPU | percent | 5 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14877) rss_mb | MB | 6 | 2.922 | 2.922 | 2.922 | 2.922 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14877) main thread run-queue wait | percent | 5 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 14877) vms_mb | MB | 6 | 4.152 | 4.152 | 4.152 | 4.152 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14878) CPU | percent | 5 | 126.204 | 100.203 | 169.966 | 100.203 | 6.360000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14878) rss_mb | MB | 6 | 535.789 | 60.031 | 672.008 | 672.008 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14878) main thread run-queue wait | percent | 5 | 27.633 | 15.964 | 42.618 | 15.964 | 1.391914 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 14878) vms_mb | MB | 6 | 2077.980 | 1917.953 | 2164.648 | 2135.543 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 14887) rss_mb | MB | 1 | 1.430 | 1.430 | 1.430 | 1.430 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 14887) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 14888) rss_mb | MB | 1 | 19.969 | 19.969 | 19.969 | 19.969 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 14888) vms_mb | MB | 1 | 25.062 | 25.062 | 25.062 | 25.062 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — build_adapter.py (PID 14918) CPU | percent | 18 | 153.802 | 92.355 | 182.063 | 176.949 | 27.930000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — build_adapter.py (PID 14918) rss_mb | MB | 19 | 617.662 | 24.094 | 748.625 | 748.625 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — build_adapter.py (PID 14918) main thread run-queue wait | percent | 18 | 45.419 | 10.627 | 68.857 | 56.476 | 8.249663 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — build_adapter.py (PID 14918) vms_mb | MB | 19 | 2010.078 | 216.645 | 2172.105 | 2172.105 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 14932) rss_mb | MB | 1 | 1.434 | 1.434 | 1.434 | 1.434 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 14932) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 14933) rss_mb | MB | 1 | 20.930 | 20.930 | 20.930 | 20.930 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 14933) vms_mb | MB | 1 | 25.832 | 25.832 | 25.832 | 25.832 | n/a | n/a |
| docker commit (PID 14988) CPU | percent | 21 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| docker commit (PID 14988) io read MB/s | MB/s | 21 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| docker commit (PID 14988) io write MB/s | MB/s | 21 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| docker commit (PID 14988) rss_mb | MB | 22 | 30.555 | 30.555 | 30.555 | 30.555 | n/a | n/a |
| docker commit (PID 14988) main thread run-queue wait | percent | 21 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| docker commit (PID 14988) vms_mb | MB | 22 | 1843.512 | 1843.512 | 1843.512 | 1843.512 | n/a | n/a |
| bash lsb_grid_worker.sh (PID 4649) CPU | percent | 2146 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| bash lsb_grid_worker.sh (PID 4649) io read MB/s | MB/s | 2146 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| bash lsb_grid_worker.sh (PID 4649) io write MB/s | MB/s | 2146 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| bash lsb_grid_worker.sh (PID 4649) rss_mb | MB | 2147 | 3.367 | 3.367 | 3.367 | 3.367 | n/a | n/a |
| bash lsb_grid_worker.sh (PID 4649) main thread run-queue wait | percent | 2146 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| bash lsb_grid_worker.sh (PID 4649) vms_mb | MB | 2147 | 7.570 | 7.570 | 7.570 | 7.570 | n/a | n/a |
| Agency harness — python -m lsbench (PID 4658) CPU | percent | 2146 | 3.675 | 0.000 | 102.933 | 0.000 | 79.510000 CPU seconds | n/a |
| Agency harness — python -m lsbench (PID 4658) io read MB/s | MB/s | 2146 | 0.035 | 0.000 | 41.249 | 0.000 | 76.390625 MB | n/a |
| Agency harness — python -m lsbench (PID 4658) io write MB/s | MB/s | 2146 | 0.285 | 0.016 | 24.692 | 0.023 | 615.730469 MB | n/a |
| Agency harness — python -m lsbench (PID 4658) rss_mb | MB | 2147 | 3248.800 | 2587.859 | 3483.598 | 3483.598 | n/a | n/a |
| Agency harness — python -m lsbench (PID 4658) main thread run-queue wait | percent | 2146 | 0.000 | 0.000 | 0.001 | 0.000 | 0.000062 run-queue seconds | n/a |
| Agency harness — python -m lsbench (PID 4658) vms_mb | MB | 2147 | 16464.136 | 14179.891 | 16931.059 | 16906.926 | n/a | n/a |
| Python — vllm (PID 4663) CPU | percent | 2146 | 0.101 | 0.000 | 11.929 | 0.000 | 2.190000 CPU seconds | n/a |
| Python — vllm (PID 4663) io read MB/s | MB/s | 2146 | 0.000 | 0.000 | 0.004 | 0.000 | 0.007812 MB | n/a |
| Python — vllm (PID 4663) io write MB/s | MB/s | 2146 | 0.000 | 0.000 | 0.008 | 0.000 | 0.027344 MB | n/a |
| Python — vllm (PID 4663) rss_mb | MB | 2147 | 1782.933 | 1781.859 | 1782.984 | 1782.984 | n/a | n/a |
| Python — vllm (PID 4663) main thread run-queue wait | percent | 2146 | 0.002 | 0.000 | 0.760 | 0.004 | 0.045629 run-queue seconds | n/a |
| Python — vllm (PID 4663) vms_mb | MB | 2147 | 11021.598 | 10951.027 | 11024.047 | 11024.047 | n/a | n/a |
| Python — python -c (PID 4697) CPU | percent | 2146 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| Python — python -c (PID 4697) io read MB/s | MB/s | 2146 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| Python — python -c (PID 4697) io write MB/s | MB/s | 2146 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| Python — python -c (PID 4697) rss_mb | MB | 2147 | 12.340 | 12.340 | 12.340 | 12.340 | n/a | n/a |
| Python — python -c (PID 4697) main thread run-queue wait | percent | 2146 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| Python — python -c (PID 4697) vms_mb | MB | 2147 | 19.605 | 19.605 | 19.605 | 19.605 | n/a | n/a |
| VLLM::EngineCore (PID 4698) CPU | percent | 2146 | 1.287 | 0.000 | 58.384 | 1.991 | 27.800000 CPU seconds | n/a |
| VLLM::EngineCore (PID 4698) io read MB/s | MB/s | 2146 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| VLLM::EngineCore (PID 4698) io write MB/s | MB/s | 2146 | 0.000 | 0.000 | 0.004 | 0.000 | 0.011719 MB | n/a |
| VLLM::EngineCore (PID 4698) rss_mb | MB | 2147 | 2322.501 | 2322.289 | 2322.539 | 2322.539 | n/a | n/a |
| VLLM::EngineCore (PID 4698) main thread run-queue wait | percent | 2146 | 0.000 | 0.000 | 0.084 | 0.000 | 0.003326 run-queue seconds | n/a |
| VLLM::EngineCore (PID 4698) vms_mb | MB | 2147 | 21204.176 | 21204.176 | 21204.191 | 21204.176 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — docker-init (PID 4916) CPU | percent | 2120 | 0.002 | 0.000 | 0.995 | 0.000 | 0.040000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — docker-init (PID 4916) rss_mb | MB | 2121 | 0.551 | 0.551 | 0.551 | 0.551 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — docker-init (PID 4916) main thread run-queue wait | percent | 2120 | 0.007 | 0.000 | 4.791 | 0.000 | 0.140895 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — docker-init (PID 4916) vms_mb | MB | 2121 | 1.039 | 1.039 | 1.039 | 1.039 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — tail (PID 4948) CPU | percent | 2120 | 0.002 | 0.000 | 1.986 | 0.000 | 0.050000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — tail (PID 4948) rss_mb | MB | 2121 | 1.457 | 1.457 | 1.457 | 1.457 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — tail (PID 4948) main thread run-queue wait | percent | 2120 | 0.006 | 0.000 | 3.454 | 0.000 | 0.132079 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — tail (PID 4948) vms_mb | MB | 2121 | 2.883 | 2.883 | 2.883 | 2.883 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5040) CPU | percent | 2120 | 41.154 | 0.000 | 95.226 | 0.000 | 877.680000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5040) rss_mb | MB | 2121 | 107.706 | 3.078 | 145.805 | 130.148 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5040) main thread run-queue wait | percent | 2120 | 0.000 | 0.000 | 0.012 | 0.000 | 0.000150 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5040) vms_mb | MB | 2121 | 969.427 | 4.262 | 990.758 | 972.270 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python -c (PID 5046) CPU | percent | 1 | 100.684 | 100.684 | 100.684 | 100.684 | 1.020000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python -c (PID 5046) rss_mb | MB | 2 | 51.252 | 24.156 | 78.348 | 78.348 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python -c (PID 5046) main thread run-queue wait | percent | 1 | 0.012 | 0.012 | 0.012 | 0.012 | 0.000118 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python -c (PID 5046) vms_mb | MB | 2 | 62.789 | 32.426 | 93.152 | 93.152 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — antigravity (PID 5063) CPU | percent | 2094 | 2.049 | 0.000 | 34.726 | 0.995 | 43.160000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — antigravity (PID 5063) rss_mb | MB | 2095 | 312.244 | 145.652 | 349.680 | 340.980 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — antigravity (PID 5063) main thread run-queue wait | percent | 2094 | 0.001 | 0.000 | 1.249 | 0.000 | 0.012590 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — antigravity (PID 5063) vms_mb | MB | 2095 | 2252.810 | 1900.355 | 2312.930 | 2312.898 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5146) rss_mb | MB | 1 | 1.410 | 1.410 | 1.410 | 1.410 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5146) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5147) rss_mb | MB | 1 | 16.699 | 16.699 | 16.699 | 16.699 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5147) vms_mb | MB | 1 | 22.184 | 22.184 | 22.184 | 22.184 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python -c (PID 5168) rss_mb | MB | 1 | 7.582 | 7.582 | 7.582 | 7.582 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python -c (PID 5168) vms_mb | MB | 1 | 11.938 | 11.938 | 11.938 | 11.938 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5195) rss_mb | MB | 1 | 1.461 | 1.461 | 1.461 | 1.461 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5195) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5196) rss_mb | MB | 1 | 5.590 | 5.590 | 5.590 | 5.590 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5196) vms_mb | MB | 1 | 11.512 | 11.512 | 11.512 | 11.512 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5205) rss_mb | MB | 1 | 1.520 | 1.520 | 1.520 | 1.520 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5205) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5206) rss_mb | MB | 1 | 20.172 | 20.172 | 20.172 | 20.172 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5206) vms_mb | MB | 1 | 25.441 | 25.441 | 25.441 | 25.441 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5227) rss_mb | MB | 1 | 1.492 | 1.492 | 1.492 | 1.492 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5227) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5228) rss_mb | MB | 1 | 21.465 | 21.465 | 21.465 | 21.465 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5228) vms_mb | MB | 1 | 26.754 | 26.754 | 26.754 | 26.754 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5453) rss_mb | MB | 1 | 1.461 | 1.461 | 1.461 | 1.461 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5453) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5454) rss_mb | MB | 1 | 16.203 | 16.203 | 16.203 | 16.203 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5454) vms_mb | MB | 1 | 20.848 | 20.848 | 20.848 | 20.848 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5470) rss_mb | MB | 1 | 1.293 | 1.293 | 1.293 | 1.293 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5470) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5471) rss_mb | MB | 1 | 15.133 | 15.133 | 15.133 | 15.133 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5471) vms_mb | MB | 1 | 20.156 | 20.156 | 20.156 | 20.156 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — antigravity (PID 5486) rss_mb | MB | 1 | 285.164 | 285.164 | 285.164 | 285.164 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — antigravity (PID 5486) vms_mb | MB | 1 | 2247.828 | 2247.828 | 2247.828 | 2247.828 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5494) rss_mb | MB | 1 | 1.492 | 1.492 | 1.492 | 1.492 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5494) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5495) rss_mb | MB | 1 | 20.383 | 20.383 | 20.383 | 20.383 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5495) vms_mb | MB | 1 | 25.059 | 25.059 | 25.059 | 25.059 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5537) rss_mb | MB | 1 | 1.434 | 1.434 | 1.434 | 1.434 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5537) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5538) rss_mb | MB | 1 | 10.359 | 10.359 | 10.359 | 10.359 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5538) vms_mb | MB | 1 | 15.062 | 15.062 | 15.062 | 15.062 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5553) rss_mb | MB | 1 | 1.410 | 1.410 | 1.410 | 1.410 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5553) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5554) rss_mb | MB | 1 | 20.820 | 20.820 | 20.820 | 20.820 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5554) vms_mb | MB | 1 | 25.715 | 25.715 | 25.715 | 25.715 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5562) rss_mb | MB | 1 | 1.445 | 1.445 | 1.445 | 1.445 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5562) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5563) rss_mb | MB | 1 | 1.445 | 1.445 | 1.445 | 1.445 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5563) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5577) rss_mb | MB | 1 | 1.461 | 1.461 | 1.461 | 1.461 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5577) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5578) rss_mb | MB | 1 | 16.449 | 16.449 | 16.449 | 16.449 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5578) vms_mb | MB | 1 | 21.848 | 21.848 | 21.848 | 21.848 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5594) rss_mb | MB | 1 | 1.520 | 1.520 | 1.520 | 1.520 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5594) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5595) rss_mb | MB | 1 | 11.414 | 11.414 | 11.414 | 11.414 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5595) vms_mb | MB | 1 | 19.914 | 19.914 | 19.914 | 19.914 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5599) rss_mb | MB | 1 | 1.445 | 1.445 | 1.445 | 1.445 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5599) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5600) rss_mb | MB | 1 | 21.211 | 21.211 | 21.211 | 21.211 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5600) vms_mb | MB | 1 | 26.926 | 26.926 | 26.926 | 26.926 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5607) rss_mb | MB | 1 | 1.352 | 1.352 | 1.352 | 1.352 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5607) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5608) rss_mb | MB | 1 | 21.449 | 21.449 | 21.449 | 21.449 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5608) vms_mb | MB | 1 | 27.047 | 27.047 | 27.047 | 27.047 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5616) rss_mb | MB | 1 | 1.586 | 1.586 | 1.586 | 1.586 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5616) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5617) rss_mb | MB | 1 | 8.805 | 8.805 | 8.805 | 8.805 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5617) vms_mb | MB | 1 | 13.551 | 13.551 | 13.551 | 13.551 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5722) rss_mb | MB | 1 | 1.461 | 1.461 | 1.461 | 1.461 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5722) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5723) rss_mb | MB | 1 | 20.484 | 20.484 | 20.484 | 20.484 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5723) vms_mb | MB | 1 | 25.461 | 25.461 | 25.461 | 25.461 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5731) rss_mb | MB | 1 | 2.707 | 2.707 | 2.707 | 2.707 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5731) vms_mb | MB | 1 | 3.859 | 3.859 | 3.859 | 3.859 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5732) rss_mb | MB | 1 | 143.871 | 143.871 | 143.871 | 143.871 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5732) vms_mb | MB | 1 | 1978.641 | 1978.641 | 1978.641 | 1978.641 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5741) rss_mb | MB | 1 | 1.461 | 1.461 | 1.461 | 1.461 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5741) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5742) rss_mb | MB | 1 | 20.527 | 20.527 | 20.527 | 20.527 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5742) vms_mb | MB | 1 | 25.445 | 25.445 | 25.445 | 25.445 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5743) rss_mb | MB | 1 | 2.699 | 2.699 | 2.699 | 2.699 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5743) vms_mb | MB | 1 | 3.996 | 3.996 | 3.996 | 3.996 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5745) rss_mb | MB | 1 | 208.281 | 208.281 | 208.281 | 208.281 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5745) vms_mb | MB | 1 | 1985.203 | 1985.203 | 1985.203 | 1985.203 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5758) CPU | percent | 2 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5758) rss_mb | MB | 3 | 2.926 | 2.926 | 2.926 | 2.926 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5758) main thread run-queue wait | percent | 2 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5758) vms_mb | MB | 3 | 4.000 | 4.000 | 4.000 | 4.000 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5759) CPU | percent | 2 | 171.938 | 171.914 | 171.963 | 171.963 | 3.460000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5759) rss_mb | MB | 3 | 142.126 | 36.629 | 219.695 | 36.629 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5759) main thread run-queue wait | percent | 2 | 61.313 | 57.996 | 64.631 | 64.631 | 1.233832 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5759) vms_mb | MB | 3 | 1415.888 | 256.750 | 2011.457 | 256.750 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5787) rss_mb | MB | 1 | 2.797 | 2.797 | 2.797 | 2.797 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5787) vms_mb | MB | 1 | 3.996 | 3.996 | 3.996 | 3.996 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5788) rss_mb | MB | 1 | 14.355 | 14.355 | 14.355 | 14.355 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5788) vms_mb | MB | 1 | 207.344 | 207.344 | 207.344 | 207.344 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5817) rss_mb | MB | 1 | 1.340 | 1.340 | 1.340 | 1.340 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5817) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5818) rss_mb | MB | 1 | 8.855 | 8.855 | 8.855 | 8.855 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5818) vms_mb | MB | 1 | 13.551 | 13.551 | 13.551 | 13.551 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5831) rss_mb | MB | 1 | 2.516 | 2.516 | 2.516 | 2.516 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5831) vms_mb | MB | 1 | 3.992 | 3.992 | 3.992 | 3.992 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5832) rss_mb | MB | 1 | 133.441 | 133.441 | 133.441 | 133.441 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5832) vms_mb | MB | 1 | 1980.348 | 1980.348 | 1980.348 | 1980.348 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5872) rss_mb | MB | 1 | 2.824 | 2.824 | 2.824 | 2.824 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 5872) vms_mb | MB | 1 | 3.996 | 3.996 | 3.996 | 3.996 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5873) rss_mb | MB | 1 | 43.250 | 43.250 | 43.250 | 43.250 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 5873) vms_mb | MB | 1 | 1928.242 | 1928.242 | 1928.242 | 1928.242 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5907) rss_mb | MB | 1 | 1.410 | 1.410 | 1.410 | 1.410 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 5907) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5908) rss_mb | MB | 1 | 15.145 | 15.145 | 15.145 | 15.145 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 5908) vms_mb | MB | 1 | 20.086 | 20.086 | 20.086 | 20.086 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6016) rss_mb | MB | 1 | 1.387 | 1.387 | 1.387 | 1.387 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6016) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6017) rss_mb | MB | 1 | 14.738 | 14.738 | 14.738 | 14.738 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6017) vms_mb | MB | 1 | 20.086 | 20.086 | 20.086 | 20.086 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6020) rss_mb | MB | 1 | 1.402 | 1.402 | 1.402 | 1.402 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — sh (PID 6020) vms_mb | MB | 1 | 2.531 | 2.531 | 2.531 | 2.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6021) rss_mb | MB | 1 | 14.910 | 14.910 | 14.910 | 14.910 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — agpolicy_hook.py (PID 6021) vms_mb | MB | 1 | 20.086 | 20.086 | 20.086 | 20.086 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6351) CPU | percent | 2 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6351) rss_mb | MB | 3 | 2.598 | 2.598 | 2.598 | 2.598 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6351) main thread run-queue wait | percent | 2 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — bash (PID 6351) vms_mb | MB | 3 | 3.992 | 3.992 | 3.992 | 3.992 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6352) CPU | percent | 2 | 148.181 | 135.086 | 161.276 | 161.276 | 3.010000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6352) rss_mb | MB | 3 | 99.224 | 15.582 | 144.051 | 144.051 | n/a | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6352) main thread run-queue wait | percent | 2 | 46.285 | 33.960 | 58.610 | 58.610 | 0.939293 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-antigravity_0000_0000 — python stdin (PID 6352) vms_mb | MB | 3 | 1406.302 | 208.840 | 2006.035 | 2004.031 | n/a | n/a |
| sandbox sandbox_agent_lsb-antigravity_0000_0000 CPU | percent | 2120 | 49.942 | 0.000 | 215.693 | 0.000 | 1065.391907 CPU seconds | n/a |
| sandbox sandbox_agent_lsb-antigravity_0000_0000 cpu_psi_full_pct | percent of wall time stalled | 2120 | 1.713 | 0.000 | 50.308 | 0.000 | n/a | n/a |
| sandbox sandbox_agent_lsb-antigravity_0000_0000 cpu_psi_some_pct | percent of wall time stalled | 2120 | 2.301 | 0.000 | 76.687 | 0.000 | n/a | n/a |
| sandbox sandbox_agent_lsb-antigravity_0000_0000 io_psi_full_pct | percent of wall time stalled | 2120 | 0.003 | 0.000 | 3.696 | 0.000 | n/a | n/a |
| sandbox sandbox_agent_lsb-antigravity_0000_0000 io_psi_some_pct | percent of wall time stalled | 2120 | 0.004 | 0.000 | 4.559 | 0.000 | n/a | n/a |
| sandbox sandbox_agent_lsb-antigravity_0000_0000 io read MB/s | MB/s | 2120 | 0.011 | 0.000 | 11.937 | 0.000 | 23.324219 MB | n/a |
| sandbox sandbox_agent_lsb-antigravity_0000_0000 io write MB/s | MB/s | 2120 | 0.118 | 0.000 | 9.554 | 0.000 | 250.683594 MB | n/a |
| sandbox sandbox_agent_lsb-antigravity_0000_0000 memory | MB | 2121 | 332.136 | 15.660 | 717.078 | 140.508 | n/a | n/a |
| sandbox sandbox_agent_lsb-antigravity_0000_0000 memory_psi_full_pct | percent of wall time stalled | 2120 | 0.000 | 0.000 | 0.000 | 0.000 | n/a | n/a |
| sandbox sandbox_agent_lsb-antigravity_0000_0000 memory_psi_some_pct | percent of wall time stalled | 2120 | 0.000 | 0.000 | 0.000 | 0.000 | n/a | n/a |
| sandbox sandbox_agent_lsb-antigravity_0000_0000 net rx MB/s | MB/s | 2120 | 0.000 | 0.000 | 0.006 | 0.000 | 0.197354 MB | n/a |
| sandbox sandbox_agent_lsb-antigravity_0000_0000 net tx MB/s | MB/s | 2120 | 0.007 | 0.000 | 0.472 | 0.000 | 14.878266 MB | n/a |
| workload total CPU | percent | 2146 | 5.072 | 1.495 | 103.633 | 2.186 | 109.674269 CPU seconds | n/a |
| workload total memory | MB | 2147 | 5999.472 | 5229.000 | 6363.617 | 6358.328 | n/a | n/a |

## GPU lease metrics

_No GPU leases were recorded._
