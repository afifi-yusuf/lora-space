# agprof summary

- Duration: **1590.170 s**
- Runs: **1/1 completed**, 1 succeeded, 0 failed, 0 interrupted
- Completed throughput: **0.001 runs/s**
- LLM: **54 calls**, 54 succeeded, 0 failed, 0 interrupted, n/a reported retries, 1410.634 s total wait
- Tools: **100/100 completed**, 0 failed, 0 interrupted
- Automatic Python calls: **disabled**
- Raw resource samples: **147484** at 1.981 Hz effective (1 Hz configured)
- GPU sampling: **available** (requested)

## Run, LLM, and tool metrics

| Metric | Value |
|---|---:|
| Run latency p50 / p95 | 1589310.172 / 1589310.172 ms |
| LLM latency p50 / p95 | 19917.990 / 61859.143 ms |
| LLM TTFT p50 / p95 | 3935.762 / 5447.358 ms |
| LLM input / output tokens | 7302236 / 172851 |
| LLM output throughput | n/a tokens/s |
| LLM attempts | 54 total, 54 succeeded, 0 failed, 0 interrupted |
| Tool latency p50 / p95 | 451.409 / 3649.512 ms |

### Tool outcomes


### Coverage

Tool latency percentiles include exact intervals only; other timings are separated in JSON.
Unknown tool outcomes: 0. Missing measurements are not zero.
Resources are sampled; per-process GPU power is estimated. Telemetry is not lossless.
Telemetry errors: {}
- native: {"automatic_functions": "disabled", "llm": "host_observed", "reason": "External harness internals require cooperative events; no transcript timing inference.", "retries": "container_reported", "tools": "admission_completion_boundaries", "turns": "container_asserted"}
| Tool | Completed/started | Succeeded | Failed | Interrupted | p50 latency | p95 latency |
|---|---:|---:|---:|---:|---:|---:|
| attention | 2/2 | 2 | 0 | 0 | 315.742 ms | 331.113 ms |
| attribution | 4/4 | 4 | 0 | 0 | 317.627 ms | 360.227 ms |
| bash | 29/29 | 29 | 0 | 0 | 587.529 ms | 13522.472 ms |
| commit_adapter | 1/1 | 1 | 0 | 0 | 384.423 ms | 384.423 ms |
| edit | 1/1 | 1 | 0 | 0 | 0.784 ms | 0.784 ms |
| generate | 10/10 | 10 | 0 | 0 | 542.398 ms | 1138.699 ms |
| inspect | 6/6 | 6 | 0 | 0 | 1518.873 ms | 1856.646 ms |
| inspect_module_inputs | 7/7 | 7 | 0 | 0 | 1546.386 ms | 1961.828 ms |
| patch | 20/20 | 20 | 0 | 0 | 426.726 ms | 434.502 ms |
| read | 5/5 | 5 | 0 | 0 | 0.359 ms | 0.579 ms |
| submit_output | 1/1 | 1 | 0 | 0 | 239.034 ms | 239.034 ms |
| top_activations | 8/8 | 8 | 0 | 0 | 3490.922 ms | 3517.168 ms |
| trace | 4/4 | 4 | 0 | 0 | 381.584 ms | 567.219 ms |
| write | 2/2 | 2 | 0 | 0 | 0.545 ms | 0.573 ms |

## Workload aggregate

| CPU avg | CPU peak | CPU time | Memory avg | Memory peak | Disk read | Disk write |
|---:|---:|---:|---:|---:|---:|---:|
| 5.711% | 102.049% | 90.909 s | 9054.034 MB | 9274.766 MB | n/a MB | n/a MB |

## Per-process metrics

| Process | PID | Sandbox | Samples | CPU avg | CPU peak | CPU time | RSS avg | RSS peak | VMS avg | VMS peak | Disk read | Disk write |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| python | 2608 |  | 1581 | 0.000% | 0.000% | 0.000 s | 12.371 MB | 12.371 MB | 19.605 MB | 19.605 MB | 0.000000 MB | 0.000000 MB |
| lsb_grid_worker | 2560 |  | 1581 | 0.000% | 0.000% | 0.000 s | 3.328 MB | 3.328 MB | 7.570 MB | 7.570 MB | 0.000000 MB | 0.000000 MB |
| python | 2569 |  | 1581 | 4.465% | 102.011% | 71.110 s | 3099.137 MB | 3263.871 MB | 16346.635 MB | 16697.004 MB | 79.367188 MB | 464.558594 MB |
| vllm | 2574 |  | 1581 | 0.110% | 8.919% | 1.750 s | 1779.558 MB | 1779.582 MB | 11034.674 MB | 11036.383 MB | 0.007812 MB | 0.039062 MB |
| VLLM::EngineCor | 2609 |  | 1581 | 1.112% | 45.622% | 17.680 s | 2313.782 MB | 2313.797 MB | 21204.810 MB | 21204.977 MB | 0.000000 MB | 0.007812 MB |
| tail | 2861 | sandbox_agent_lsb-native_0000_0000 | 1579 | 0.002% | 0.995% | 0.030 s | 1.227 MB | 1.227 MB | 2.883 MB | 2.883 MB | n/a MB | n/a MB |
| python3 | 2959 | sandbox_agent_lsb-native_0000_0000 | 3 | 56.336% | 62.957% | 1.140 s | 46.802 MB | 76.824 MB | 57.100 MB | 92.625 MB | n/a MB | n/a MB |
| bash | 2953 | sandbox_agent_lsb-native_0000_0000 | 1579 | 3.457% | 84.408% | 54.930 s | 105.617 MB | 112.277 MB | 968.872 MB | 974.645 MB | n/a MB | n/a MB |
| docker-init | 2825 | sandbox_agent_lsb-native_0000_0000 | 1579 | 0.002% | 0.995% | 0.030 s | 0.551 MB | 0.551 MB | 1.039 MB | 1.039 MB | n/a MB | n/a MB |
| python3 | 2971 | sandbox_agent_lsb-native_0000_0000 | 1552 | 0.305% | 68.540% | 4.760 s | 73.752 MB | 77.121 MB | 88.297 MB | 93.840 MB | n/a MB | n/a MB |
| python3 | 3164 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 13.902 MB | 13.902 MB | 207.285 MB | 207.285 MB | n/a MB | n/a MB |
| bash | 3183 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 3.031 MB | 3.031 MB | 4.215 MB | 4.215 MB | n/a MB | n/a MB |
| python3 | 3184 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 7.359 MB | 7.359 MB | 11.918 MB | 11.918 MB | n/a MB | n/a MB |
| python3 | 3458 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 20.031 MB | 20.031 MB | 212.164 MB | 212.164 MB | n/a MB | n/a MB |
| bash | 3457 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.934 MB | 2.934 MB | 4.219 MB | 4.219 MB | n/a MB | n/a MB |
| bash | 3466 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.816 MB | 2.816 MB | 4.215 MB | 4.215 MB | n/a MB | n/a MB |
| python3 | 3467 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 18.230 MB | 18.230 MB | 210.121 MB | 210.121 MB | n/a MB | n/a MB |
| python3 | 3478 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 52.691 MB | 52.691 MB | 273.301 MB | 273.301 MB | n/a MB | n/a MB |
| bash | 3477 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.879 MB | 2.879 MB | 4.215 MB | 4.215 MB | n/a MB | n/a MB |
| bash | 3551 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.996 MB | 2.996 MB | 4.215 MB | 4.215 MB | n/a MB | n/a MB |
| python3 | 3552 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 21.195 MB | 21.195 MB | 213.668 MB | 213.668 MB | n/a MB | n/a MB |
| bash | 3601 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.758 MB | 2.758 MB | 4.219 MB | 4.219 MB | n/a MB | n/a MB |
| python3 | 3602 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 55.703 MB | 55.703 MB | 277.879 MB | 277.879 MB | n/a MB | n/a MB |
| python3 | 3613 | sandbox_agent_lsb-native_0000_0000 | 2 | 195.858% | 195.858% | 1.970 s | 95.566 MB | 123.785 MB | 316.697 MB | 344.695 MB | n/a MB | n/a MB |
| bash | 3612 | sandbox_agent_lsb-native_0000_0000 | 2 | 0.000% | 0.000% | 0.000 s | 2.906 MB | 2.906 MB | 4.219 MB | 4.219 MB | n/a MB | n/a MB |
| python3 | 3624 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 59.191 MB | 59.191 MB | 285.508 MB | 285.508 MB | n/a MB | n/a MB |
| bash | 3623 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.773 MB | 2.773 MB | 4.219 MB | 4.219 MB | n/a MB | n/a MB |
| bash | 3657 | sandbox_agent_lsb-native_0000_0000 | 3 | 0.000% | 0.000% | 0.000 s | 2.926 MB | 2.926 MB | 4.219 MB | 4.219 MB | n/a MB | n/a MB |
| python3 | 3658 | sandbox_agent_lsb-native_0000_0000 | 3 | 181.171% | 190.676% | 3.650 s | 143.527 MB | 258.031 MB | 354.513 MB | 478.070 MB | n/a MB | n/a MB |
| python3 | 3676 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 54.926 MB | 54.926 MB | 255.551 MB | 255.551 MB | n/a MB | n/a MB |
| bash | 3675 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 3.023 MB | 3.023 MB | 4.219 MB | 4.219 MB | n/a MB | n/a MB |
| bash | 3686 | sandbox_agent_lsb-native_0000_0000 | 6 | 0.000% | 0.000% | 0.000 s | 2.660 MB | 2.660 MB | 4.219 MB | 4.219 MB | n/a MB | n/a MB |
| python3 | 3687 | sandbox_agent_lsb-native_0000_0000 | 6 | 196.258% | 202.247% | 9.890 s | 219.390 MB | 230.824 MB | 438.143 MB | 449.641 MB | n/a MB | n/a MB |
| python3 | 3725 | sandbox_agent_lsb-native_0000_0000 | 2 | 156.780% | 156.780% | 1.580 s | 37.404 MB | 50.898 MB | 245.438 MB | 274.820 MB | n/a MB | n/a MB |
| bash | 3724 | sandbox_agent_lsb-native_0000_0000 | 2 | 0.000% | 0.000% | 0.000 s | 3.094 MB | 3.094 MB | 4.219 MB | 4.219 MB | n/a MB | n/a MB |
| python3 | 3738 | sandbox_agent_lsb-native_0000_0000 | 10 | 196.135% | 201.726% | 17.780 s | 1133.618 MB | 1216.043 MB | 1359.706 MB | 1497.719 MB | n/a MB | n/a MB |
| bash | 3737 | sandbox_agent_lsb-native_0000_0000 | 10 | 0.000% | 0.000% | 0.000 s | 2.727 MB | 2.727 MB | 4.219 MB | 4.219 MB | n/a MB | n/a MB |
| bash | 3770 | sandbox_agent_lsb-native_0000_0000 | 13 | 0.000% | 0.000% | 0.000 s | 3.035 MB | 3.035 MB | 4.355 MB | 4.355 MB | n/a MB | n/a MB |
| python3 | 3771 | sandbox_agent_lsb-native_0000_0000 | 13 | 188.011% | 201.705% | 22.740 s | 901.133 MB | 1174.461 MB | 1120.665 MB | 1394.855 MB | n/a MB | n/a MB |
| bash | 3792 | sandbox_agent_lsb-native_0000_0000 | 14 | 191.326% | 201.454% | 25.050 s | 1078.720 MB | 1339.375 MB | 1283.955 MB | 1567.363 MB | n/a MB | n/a MB |
| bash | 3822 | sandbox_agent_lsb-native_0000_0000 | 13 | 0.000% | 0.000% | 0.000 s | 2.723 MB | 2.723 MB | 4.215 MB | 4.215 MB | n/a MB | n/a MB |
| python3 | 3823 | sandbox_agent_lsb-native_0000_0000 | 13 | 196.659% | 201.773% | 23.750 s | 1214.849 MB | 2087.004 MB | 1462.332 MB | 2653.852 MB | n/a MB | n/a MB |
| docker | 3874 |  | 22 | 0.000% | 0.000% | 0.000 s | 30.422 MB | 30.422 MB | 1907.340 MB | 1907.340 MB | 0.000000 MB | 0.000000 MB |

## GPU metrics

| GPU | Util avg | Util peak | VRAM avg | VRAM peak | Power avg | Power peak | Energy |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1.461% | 100.000% | 11890.238 MB | 12160.000 MB | 29.177 W | 65.243 W | 46360.260 J |

## Sandbox metrics

| Sandbox | CPU avg | CPU peak | CPU time | Memory avg | Memory peak | Disk read | Disk write | Net receive | Net transmit |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| sandbox_agent_lsb-native_0000_0000 | 12.004% | 209.665% | 190.762 s | 257.650 MB | 2343.840 MB | 57.230469 MB | 1.171875 MB | 0.001255 MB | 0.000080 MB |

## Incomplete spans

| Label | Thread | Elapsed at stop (s) | Outcome |
|---|---:|---:|---|
| orchestrator:scheduler | 2716 | 1590.108 | interrupted |

## Span metrics

| Label | Completed/started | Failed | Interrupted | Wall (s) | CPU (s) | Blocked (s) | Disk read (MB) | Mean (ms) | p50 (ms) | p95 (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| run:write_lora_adapter | 1/1 | 0 | 0 | 1589.310 | n/a | n/a | 57.230 | 1589310.172 | 1589310.172 | 1589310.172 |
| engine:execute | 1/1 | 0 | 0 | 1589.308 | 2.440 | 1586.866 | 57.230 | 1589308.430 | 1589308.430 | 1589308.430 |
| harness:attempt_rpc | 1/1 | 0 | 0 | 1561.403 | 0.003 | 1561.400 | 23.497 | 1561403.008 | 1561403.008 | 1561403.008 |
| turn | 54/54 | 0 | 0 | 1558.570 | n/a | n/a | 22.437 | 28862.401 | 23453.440 | 67245.431 |
| llm:attempt | 54/54 | 0 | 0 | 1410.634 | 3.091 | 1407.542 | 10.847 | 26122.859 | 19917.990 | 61859.143 |
| tool:bash | 29/29 | 0 | 0 | 73.236 | n/a | n/a | 10.156 | 2525.383 | 587.529 | 13522.472 |
| process:bash | 29/29 | 7 | 0 | 72.866 | n/a | n/a | 10.024 | 2512.626 | 578.468 | 13493.981 |
| tool:top_activations | 8/8 | 0 | 0 | 27.944 | n/a | n/a | 0.000 | 3493.041 | 3490.922 | 3517.168 |
| run:container_call | 13/13 | 0 | 0 | 22.486 | 0.002 | 22.483 | 0.013 | 1729.677 | 37.411 | 8878.015 |
| teardown:commit | 1/1 | 0 | 0 | 21.833 | 0.004 | 21.829 | 0.013 | 21832.772 | 21832.772 | 21832.772 |
| sandbox:commit | 1/1 | 0 | 0 | 21.645 | 0.002 | 21.642 | 0.013 | 21644.849 | 21644.849 | 21644.849 |
| checkpoint.total | 1/1 | 0 | 0 | 21.645 | 0.002 | 21.642 | 0.013 | 21644.693 | 21644.693 | 21644.693 |
| checkpoint.fs_snapshot | 1/1 | 0 | 0 | 21.645 | 0.002 | 21.642 | 0.013 | 21644.531 | 21644.531 | 21644.531 |
| tool:inspect_module_inputs | 7/7 | 0 | 0 | 11.554 | n/a | n/a | 0.000 | 1650.630 | 1546.386 | 1961.828 |
| tool:inspect | 6/6 | 0 | 0 | 8.924 | n/a | n/a | 0.000 | 1487.396 | 1518.873 | 1856.646 |
| tool:patch | 20/20 | 0 | 0 | 8.519 | n/a | n/a | 0.000 | 425.944 | 426.726 | 434.502 |
| tool:generate | 10/10 | 0 | 0 | 6.597 | n/a | n/a | 0.000 | 659.671 | 542.398 | 1138.699 |
| syscall:sendto | 2245/2245 | 0 | 0 | 5.164 | n/a | n/a | 0.517 | 2.300 | 1.993 | 4.335 |
| sandbox:ensure_daemon | 1/1 | 0 | 0 | 4.757 | 1.106 | 3.651 | 33.616 | 4756.951 | 4756.951 | 4756.951 |
| runtime.harness_start | 1/1 | 0 | 0 | 4.757 | 1.105 | 3.651 | 33.616 | 4756.607 | 4756.607 | 4756.607 |
| tool:trace | 4/4 | 0 | 0 | 1.594 | n/a | n/a | 0.000 | 398.476 | 381.584 | 567.219 |
| tool:attribution | 4/4 | 0 | 0 | 1.313 | n/a | n/a | 0.000 | 328.243 | 317.627 | 360.227 |
| syscall:connect | 553/553 | 0 | 0 | 1.241 | n/a | n/a | 0.127 | 2.244 | 1.883 | 4.300 |
| sandbox:create | 1/1 | 0 | 0 | 0.981 | 0.250 | 0.731 | 0.000 | 980.683 | 980.683 | 980.683 |
| run:detect | 1/1 | 0 | 0 | 0.675 | 0.001 | 0.674 | 0.000 | 675.081 | 675.081 | 675.081 |
| tool:attention | 2/2 | 0 | 0 | 0.631 | n/a | n/a | 0.000 | 315.742 | 315.742 | 331.113 |
| sandbox:start | 1/1 | 0 | 0 | 0.584 | 0.003 | 0.581 | 0.000 | 583.552 | 583.552 | 583.552 |
| runtime.container_create | 1/1 | 0 | 0 | 0.583 | 0.002 | 0.581 | 0.000 | 583.409 | 583.409 | 583.409 |
| tool:commit_adapter | 1/1 | 0 | 0 | 0.384 | n/a | n/a | 0.000 | 384.423 | 384.423 | 384.423 |
| tool:submit_output | 1/1 | 0 | 0 | 0.239 | n/a | n/a | 0.000 | 239.034 | 239.034 | 239.034 |
| sandbox:stop | 1/1 | 0 | 0 | 0.188 | 0.002 | 0.186 | 0.000 | 187.657 | 187.657 | 187.657 |
| agency:services_close | 1/1 | 0 | 0 | 0.139 | 0.001 | 0.139 | 0.010 | 139.150 | 139.150 | 139.150 |
| syscall:execve | 89/89 | 0 | 0 | 0.125 | n/a | n/a | 0.073 | 1.407 | 1.189 | 2.523 |
| agency:services_start | 1/1 | 0 | 0 | 0.102 | 0.044 | 0.058 | 0.000 | 102.013 | 102.013 | 102.013 |
| agent:create | 1/1 | 0 | 0 | 0.046 | 0.008 | 0.037 | 0.000 | 45.717 | 45.717 | 45.717 |
| agency:decode_harness_result | 1/1 | 0 | 0 | 0.002 | 0.002 | 0.000 | 0.000 | 2.140 | 2.140 | 2.140 |
| tool:read | 5/5 | 0 | 0 | 0.002 | n/a | n/a | 0.000 | 0.344 | 0.359 | 0.579 |
| sync:submission | 1/1 | 0 | 0 | 0.001 | 0.000 | 0.001 | 0.000 | 1.262 | 1.262 | 1.262 |
| tool:write | 2/2 | 0 | 0 | 0.001 | n/a | n/a | 0.000 | 0.545 | 0.545 | 0.573 |
| sync:container | 13/13 | 0 | 0 | 0.001 | 0.001 | 0.000 | 0.000 | 0.079 | 0.076 | 0.115 |
| tool:edit | 1/1 | 0 | 0 | 0.001 | n/a | n/a | 0.000 | 0.784 | 0.784 | 0.784 |
| sync:scheduler_queue | 1/1 | 0 | 0 | 0.000 | n/a | n/a | 0.000 | 0.174 | 0.174 | 0.174 |
| resolve | 1/1 | 0 | 0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.091 | 0.091 | 0.091 |
| orchestrator:scheduler | 0/1 | 0 | 1 | 0.000 | n/a | n/a | n/a | n/a | n/a | n/a |

## Resource metrics

| Metric | Unit | Samples | Mean | Min | Max | Last | Total | Energy |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| dockerd CPU | percent | 1579 | 0.401 | 0.036 | 36.359 | 36.359 | 6.369487 CPU seconds | n/a |
| GPU 0 memory | MB | 1581 | 11890.238 | 11670.000 | 12160.000 | 11844.000 | n/a | n/a |
| GPU 0 power | W | 1581 | 29.177 | 27.786 | 65.243 | 28.506 | n/a | 46360.260 J |
| GPU 0 proc / 2569-18580 / sandbox / ~ / device / GPU-7b3f7bc7-757a-0e29-2ee7-de285dff2ecc memory | MB | 1581 | 3262.329 | 3118.000 | 3530.000 | 3214.000 | n/a | n/a |
| GPU 0 proc / 2569-18580 / sandbox / ~ / device / GPU-7b3f7bc7-757a-0e29-2ee7-de285dff2ecc estimated power | W | 1443 | 1.978 | 0.000 | 57.240 | 0.000 | n/a | n/a |
| GPU 0 proc / 2569-18580 / sandbox / ~ / device / GPU-7b3f7bc7-757a-0e29-2ee7-de285dff2ecc utilization | percent | 1443 | 1.444 | 0.000 | 47.000 | 0.000 | n/a | n/a |
| GPU 0 proc / 2609-22583 / sandbox / ~ / device / GPU-7b3f7bc7-757a-0e29-2ee7-de285dff2ecc memory | MB | 1581 | 8145.909 | 8070.000 | 8148.000 | 8148.000 | n/a | n/a |
| GPU 0 proc / 2609-22583 / sandbox / ~ / device / GPU-7b3f7bc7-757a-0e29-2ee7-de285dff2ecc estimated power | W | 124 | 3.002 | 0.000 | 51.427 | 0.000 | n/a | n/a |
| GPU 0 proc / 2609-22583 / sandbox / ~ / device / GPU-7b3f7bc7-757a-0e29-2ee7-de285dff2ecc utilization | percent | 124 | 2.452 | 0.000 | 78.000 | 0.000 | n/a | n/a |
| GPU 0 processes memory | MB | 1581 | 11408.238 | 11188.000 | 11678.000 | 11362.000 | n/a | n/a |
| GPU 0 utilization | percent | 1581 | 1.461 | 0.000 | 100.000 | 0.000 | n/a | n/a |
| host cpu_count | CPUs | 1581 | 4.000 | 4.000 | 4.000 | 4.000 | n/a | n/a |
| host cpu_psi_some_pct | percent of wall time stalled | 1580 | 2.344 | 0.032 | 53.768 | 4.433 | n/a | n/a |
| host cpu_util_pct | percent of all host CPUs | 1580 | 4.422 | 0.000 | 53.234 | 15.522 | n/a | n/a |
| host disk_read_mb_s | MB/s | 1580 | 1.133 | 0.000 | 210.506 | 1.340 | n/a | n/a |
| host disk_write_mb_s | MB/s | 1580 | 0.324 | 0.000 | 16.081 | 16.081 | n/a | n/a |
| host io_psi_full_pct | percent of wall time stalled | 1580 | 0.510 | 0.000 | 56.740 | 5.651 | n/a | n/a |
| host io_psi_some_pct | percent of wall time stalled | 1580 | 0.514 | 0.000 | 56.865 | 6.140 | n/a | n/a |
| host mem_total_mb | MB | 1581 | 15363.547 | 15363.547 | 15363.547 | 15363.547 | n/a | n/a |
| host mem_used_mb | MB | 1581 | 7192.595 | 6613.660 | 9354.723 | 7287.246 | n/a | n/a |
| host memory_psi_full_pct | percent of wall time stalled | 1580 | 0.000 | 0.000 | 0.000 | 0.000 | n/a | n/a |
| host memory_psi_some_pct | percent of wall time stalled | 1580 | 0.000 | 0.000 | 0.000 | 0.000 | n/a | n/a |
| host net_rx_mb_s | MB/s | 1580 | 0.001 | 0.000 | 0.122 | 0.000 | n/a | n/a |
| host net_tx_mb_s | MB/s | 1580 | 0.023 | 0.000 | 1.379 | 0.000 | n/a | n/a |
| bash lsb_grid_worker.sh (PID 2560) CPU | percent | 1580 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| bash lsb_grid_worker.sh (PID 2560) io read MB/s | MB/s | 1580 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| bash lsb_grid_worker.sh (PID 2560) io write MB/s | MB/s | 1580 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| bash lsb_grid_worker.sh (PID 2560) rss_mb | MB | 1581 | 3.328 | 3.328 | 3.328 | 3.328 | n/a | n/a |
| bash lsb_grid_worker.sh (PID 2560) main thread run-queue wait | percent | 1580 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| bash lsb_grid_worker.sh (PID 2560) vms_mb | MB | 1581 | 7.570 | 7.570 | 7.570 | 7.570 | n/a | n/a |
| Agency harness — python -m lsbench (PID 2569) CPU | percent | 1580 | 4.465 | 0.000 | 102.011 | 2.984 | 71.110000 CPU seconds | n/a |
| Agency harness — python -m lsbench (PID 2569) io read MB/s | MB/s | 1580 | 0.050 | 0.000 | 39.932 | 0.093 | 79.367188 MB | n/a |
| Agency harness — python -m lsbench (PID 2569) io write MB/s | MB/s | 1580 | 0.292 | 0.016 | 15.549 | 8.439 | 464.558594 MB | n/a |
| Agency harness — python -m lsbench (PID 2569) rss_mb | MB | 1581 | 3099.137 | 2469.230 | 3263.871 | 3263.871 | n/a | n/a |
| Agency harness — python -m lsbench (PID 2569) main thread run-queue wait | percent | 1580 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000005 run-queue seconds | n/a |
| Agency harness — python -m lsbench (PID 2569) vms_mb | MB | 1581 | 16346.635 | 14030.977 | 16697.004 | 16485.836 | n/a | n/a |
| Python — vllm (PID 2574) CPU | percent | 1580 | 0.110 | 0.000 | 8.919 | 0.000 | 1.750000 CPU seconds | n/a |
| Python — vllm (PID 2574) io read MB/s | MB/s | 1580 | 0.000 | 0.000 | 0.004 | 0.000 | 0.007812 MB | n/a |
| Python — vllm (PID 2574) io write MB/s | MB/s | 1580 | 0.000 | 0.000 | 0.008 | 0.000 | 0.039062 MB | n/a |
| Python — vllm (PID 2574) rss_mb | MB | 1581 | 1779.558 | 1778.707 | 1779.582 | 1779.582 | n/a | n/a |
| Python — vllm (PID 2574) main thread run-queue wait | percent | 1580 | 0.003 | 0.000 | 0.451 | 0.004 | 0.049804 run-queue seconds | n/a |
| Python — vllm (PID 2574) vms_mb | MB | 1581 | 11034.674 | 10963.363 | 11036.383 | 11036.383 | n/a | n/a |
| Python — python -c (PID 2608) CPU | percent | 1580 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| Python — python -c (PID 2608) io read MB/s | MB/s | 1580 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| Python — python -c (PID 2608) io write MB/s | MB/s | 1580 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| Python — python -c (PID 2608) rss_mb | MB | 1581 | 12.371 | 12.371 | 12.371 | 12.371 | n/a | n/a |
| Python — python -c (PID 2608) main thread run-queue wait | percent | 1580 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| Python — python -c (PID 2608) vms_mb | MB | 1581 | 19.605 | 19.605 | 19.605 | 19.605 | n/a | n/a |
| VLLM::EngineCore (PID 2609) CPU | percent | 1580 | 1.112 | 0.000 | 45.622 | 0.000 | 17.680000 CPU seconds | n/a |
| VLLM::EngineCore (PID 2609) io read MB/s | MB/s | 1580 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| VLLM::EngineCore (PID 2609) io write MB/s | MB/s | 1580 | 0.000 | 0.000 | 0.004 | 0.000 | 0.007812 MB | n/a |
| VLLM::EngineCore (PID 2609) rss_mb | MB | 1581 | 2313.782 | 2313.422 | 2313.797 | 2313.797 | n/a | n/a |
| VLLM::EngineCore (PID 2609) main thread run-queue wait | percent | 1580 | 0.000 | 0.000 | 0.083 | 0.000 | 0.003171 run-queue seconds | n/a |
| VLLM::EngineCore (PID 2609) vms_mb | MB | 1581 | 21204.810 | 21203.977 | 21204.977 | 21204.977 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — docker-init (PID 2825) CPU | percent | 1578 | 0.002 | 0.000 | 0.995 | 0.000 | 0.030000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — docker-init (PID 2825) rss_mb | MB | 1579 | 0.551 | 0.551 | 0.551 | 0.551 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — docker-init (PID 2825) main thread run-queue wait | percent | 1578 | 0.006 | 0.000 | 5.189 | 0.000 | 0.101790 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — docker-init (PID 2825) vms_mb | MB | 1579 | 1.039 | 1.039 | 1.039 | 1.039 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — tail (PID 2861) CPU | percent | 1578 | 0.002 | 0.000 | 0.995 | 0.000 | 0.030000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — tail (PID 2861) rss_mb | MB | 1579 | 1.227 | 1.227 | 1.227 | 1.227 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — tail (PID 2861) main thread run-queue wait | percent | 1578 | 0.007 | 0.000 | 5.235 | 0.000 | 0.106501 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — tail (PID 2861) vms_mb | MB | 1579 | 2.883 | 2.883 | 2.883 | 2.883 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 2953) CPU | percent | 1578 | 3.457 | 0.000 | 84.408 | 0.000 | 54.930000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 2953) rss_mb | MB | 1579 | 105.617 | 2.883 | 112.277 | 112.277 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 2953) main thread run-queue wait | percent | 1578 | 0.000 | 0.000 | 0.004 | 0.000 | 0.000087 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 2953) vms_mb | MB | 1579 | 968.872 | 4.258 | 974.645 | 973.602 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 2959) CPU | percent | 2 | 56.336 | 49.715 | 62.957 | 62.957 | 1.140000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 2959) rss_mb | MB | 3 | 46.802 | 16.242 | 76.824 | 76.824 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 2959) main thread run-queue wait | percent | 2 | 0.017 | 0.014 | 0.020 | 0.014 | 0.000343 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 2959) vms_mb | MB | 3 | 57.100 | 22.539 | 92.625 | 92.625 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -m native_harness.cli (PID 2971) CPU | percent | 1551 | 0.305 | 0.000 | 68.540 | 0.000 | 4.760000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -m native_harness.cli (PID 2971) rss_mb | MB | 1552 | 73.752 | 8.461 | 77.121 | 75.832 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -m native_harness.cli (PID 2971) main thread run-queue wait | percent | 1551 | 0.020 | 0.000 | 3.874 | 0.000 | 0.309151 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -m native_harness.cli (PID 2971) vms_mb | MB | 1552 | 88.297 | 13.145 | 93.840 | 91.227 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 3164) rss_mb | MB | 1 | 13.902 | 13.902 | 13.902 | 13.902 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 3164) vms_mb | MB | 1 | 207.285 | 207.285 | 207.285 | 207.285 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3183) rss_mb | MB | 1 | 3.031 | 3.031 | 3.031 | 3.031 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3183) vms_mb | MB | 1 | 4.215 | 4.215 | 4.215 | 4.215 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3184) rss_mb | MB | 1 | 7.359 | 7.359 | 7.359 | 7.359 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3184) vms_mb | MB | 1 | 11.918 | 11.918 | 11.918 | 11.918 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3457) rss_mb | MB | 1 | 2.934 | 2.934 | 2.934 | 2.934 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3457) vms_mb | MB | 1 | 4.219 | 4.219 | 4.219 | 4.219 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3458) rss_mb | MB | 1 | 20.031 | 20.031 | 20.031 | 20.031 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3458) vms_mb | MB | 1 | 212.164 | 212.164 | 212.164 | 212.164 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3466) rss_mb | MB | 1 | 2.816 | 2.816 | 2.816 | 2.816 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3466) vms_mb | MB | 1 | 4.215 | 4.215 | 4.215 | 4.215 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3467) rss_mb | MB | 1 | 18.230 | 18.230 | 18.230 | 18.230 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3467) vms_mb | MB | 1 | 210.121 | 210.121 | 210.121 | 210.121 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3477) rss_mb | MB | 1 | 2.879 | 2.879 | 2.879 | 2.879 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3477) vms_mb | MB | 1 | 4.215 | 4.215 | 4.215 | 4.215 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3478) rss_mb | MB | 1 | 52.691 | 52.691 | 52.691 | 52.691 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3478) vms_mb | MB | 1 | 273.301 | 273.301 | 273.301 | 273.301 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3551) rss_mb | MB | 1 | 2.996 | 2.996 | 2.996 | 2.996 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3551) vms_mb | MB | 1 | 4.215 | 4.215 | 4.215 | 4.215 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3552) rss_mb | MB | 1 | 21.195 | 21.195 | 21.195 | 21.195 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3552) vms_mb | MB | 1 | 213.668 | 213.668 | 213.668 | 213.668 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3601) rss_mb | MB | 1 | 2.758 | 2.758 | 2.758 | 2.758 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3601) vms_mb | MB | 1 | 4.219 | 4.219 | 4.219 | 4.219 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3602) rss_mb | MB | 1 | 55.703 | 55.703 | 55.703 | 55.703 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3602) vms_mb | MB | 1 | 277.879 | 277.879 | 277.879 | 277.879 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3612) CPU | percent | 1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3612) rss_mb | MB | 2 | 2.906 | 2.906 | 2.906 | 2.906 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3612) main thread run-queue wait | percent | 1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3612) vms_mb | MB | 2 | 4.219 | 4.219 | 4.219 | 4.219 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3613) CPU | percent | 1 | 195.858 | 195.858 | 195.858 | 195.858 | 1.970000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3613) rss_mb | MB | 2 | 95.566 | 67.348 | 123.785 | 123.785 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3613) main thread run-queue wait | percent | 1 | 50.346 | 50.346 | 50.346 | 50.346 | 0.506396 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3613) vms_mb | MB | 2 | 316.697 | 288.699 | 344.695 | 344.695 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3623) rss_mb | MB | 1 | 2.773 | 2.773 | 2.773 | 2.773 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3623) vms_mb | MB | 1 | 4.219 | 4.219 | 4.219 | 4.219 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3624) rss_mb | MB | 1 | 59.191 | 59.191 | 59.191 | 59.191 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3624) vms_mb | MB | 1 | 285.508 | 285.508 | 285.508 | 285.508 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3657) CPU | percent | 2 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3657) rss_mb | MB | 3 | 2.926 | 2.926 | 2.926 | 2.926 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3657) main thread run-queue wait | percent | 2 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3657) vms_mb | MB | 3 | 4.219 | 4.219 | 4.219 | 4.219 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3658) CPU | percent | 2 | 181.171 | 171.665 | 190.676 | 190.676 | 3.650000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3658) rss_mb | MB | 3 | 143.527 | 29.012 | 258.031 | 258.031 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3658) main thread run-queue wait | percent | 2 | 48.788 | 43.329 | 54.247 | 54.247 | 0.982900 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3658) vms_mb | MB | 3 | 354.513 | 220.398 | 478.070 | 478.070 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3675) rss_mb | MB | 1 | 3.023 | 3.023 | 3.023 | 3.023 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3675) vms_mb | MB | 1 | 4.219 | 4.219 | 4.219 | 4.219 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3676) rss_mb | MB | 1 | 54.926 | 54.926 | 54.926 | 54.926 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3676) vms_mb | MB | 1 | 255.551 | 255.551 | 255.551 | 255.551 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3686) CPU | percent | 5 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3686) rss_mb | MB | 6 | 2.660 | 2.660 | 2.660 | 2.660 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3686) main thread run-queue wait | percent | 5 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3686) vms_mb | MB | 6 | 4.219 | 4.219 | 4.219 | 4.219 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3687) CPU | percent | 5 | 196.258 | 183.165 | 202.247 | 183.165 | 9.890000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3687) rss_mb | MB | 6 | 219.390 | 207.781 | 230.824 | 230.824 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3687) main thread run-queue wait | percent | 5 | 52.384 | 50.811 | 55.157 | 52.355 | 2.639854 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3687) vms_mb | MB | 6 | 438.143 | 424.645 | 449.641 | 449.641 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3724) CPU | percent | 1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3724) rss_mb | MB | 2 | 3.094 | 3.094 | 3.094 | 3.094 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3724) main thread run-queue wait | percent | 1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3724) vms_mb | MB | 2 | 4.219 | 4.219 | 4.219 | 4.219 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3725) CPU | percent | 1 | 156.780 | 156.780 | 156.780 | 156.780 | 1.580000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3725) rss_mb | MB | 2 | 37.404 | 23.910 | 50.898 | 50.898 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3725) main thread run-queue wait | percent | 1 | 57.208 | 57.208 | 57.208 | 57.208 | 0.576528 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3725) vms_mb | MB | 2 | 245.438 | 216.055 | 274.820 | 274.820 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3737) CPU | percent | 9 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3737) rss_mb | MB | 10 | 2.727 | 2.727 | 2.727 | 2.727 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3737) main thread run-queue wait | percent | 9 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3737) vms_mb | MB | 10 | 4.219 | 4.219 | 4.219 | 4.219 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3738) CPU | percent | 9 | 196.135 | 181.890 | 201.726 | 191.965 | 17.780000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3738) rss_mb | MB | 10 | 1133.618 | 559.719 | 1216.043 | 1120.332 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3738) main thread run-queue wait | percent | 9 | 48.511 | 34.414 | 54.070 | 54.070 | 4.397462 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3738) vms_mb | MB | 10 | 1359.706 | 780.711 | 1497.719 | 1340.613 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3770) CPU | percent | 12 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3770) rss_mb | MB | 13 | 3.035 | 3.035 | 3.035 | 3.035 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3770) main thread run-queue wait | percent | 12 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3770) vms_mb | MB | 13 | 4.355 | 4.355 | 4.355 | 4.355 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3771) CPU | percent | 12 | 188.011 | 148.848 | 201.705 | 197.171 | 22.740000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3771) rss_mb | MB | 13 | 901.133 | 32.031 | 1174.461 | 1174.461 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3771) main thread run-queue wait | percent | 12 | 49.064 | 25.056 | 55.588 | 54.052 | 5.935537 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3771) vms_mb | MB | 13 | 1120.665 | 223.648 | 1394.855 | 1394.855 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash build_adapter.py (PID 3792) CPU | percent | 13 | 191.326 | 123.824 | 201.454 | 201.454 | 25.050000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash build_adapter.py (PID 3792) rss_mb | MB | 14 | 1078.720 | 0.000 | 1339.375 | 1123.504 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash build_adapter.py (PID 3792) main thread run-queue wait | percent | 13 | 47.939 | 14.136 | 56.508 | 47.292 | 6.276625 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash build_adapter.py (PID 3792) vms_mb | MB | 14 | 1283.955 | 1.617 | 1567.363 | 1342.227 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3822) CPU | percent | 12 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3822) rss_mb | MB | 13 | 2.723 | 2.723 | 2.723 | 2.723 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3822) main thread run-queue wait | percent | 12 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3822) vms_mb | MB | 13 | 4.215 | 4.215 | 4.215 | 4.215 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — build_adapter.py (PID 3823) CPU | percent | 12 | 196.659 | 179.036 | 201.773 | 200.239 | 23.750000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — build_adapter.py (PID 3823) rss_mb | MB | 13 | 1214.849 | 1098.180 | 2087.004 | 1123.562 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — build_adapter.py (PID 3823) main thread run-queue wait | percent | 12 | 50.012 | 41.772 | 58.594 | 52.905 | 6.039537 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — build_adapter.py (PID 3823) vms_mb | MB | 13 | 1462.332 | 1318.234 | 2653.852 | 1342.234 | n/a | n/a |
| docker commit (PID 3874) CPU | percent | 21 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| docker commit (PID 3874) io read MB/s | MB/s | 21 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| docker commit (PID 3874) io write MB/s | MB/s | 21 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| docker commit (PID 3874) rss_mb | MB | 22 | 30.422 | 30.422 | 30.422 | 30.422 | n/a | n/a |
| docker commit (PID 3874) main thread run-queue wait | percent | 21 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| docker commit (PID 3874) vms_mb | MB | 22 | 1907.340 | 1907.340 | 1907.340 | 1907.340 | n/a | n/a |
| sandbox sandbox_agent_lsb-native_0000_0000 CPU | percent | 1578 | 12.004 | 0.000 | 209.665 | 0.000 | 190.762054 CPU seconds | n/a |
| sandbox sandbox_agent_lsb-native_0000_0000 cpu_psi_full_pct | percent of wall time stalled | 1578 | 2.112 | 0.000 | 50.329 | 0.000 | n/a | n/a |
| sandbox sandbox_agent_lsb-native_0000_0000 cpu_psi_some_pct | percent of wall time stalled | 1578 | 2.227 | 0.000 | 53.349 | 0.000 | n/a | n/a |
| sandbox sandbox_agent_lsb-native_0000_0000 io_psi_full_pct | percent of wall time stalled | 1578 | 0.042 | 0.000 | 34.073 | 0.000 | n/a | n/a |
| sandbox sandbox_agent_lsb-native_0000_0000 io_psi_some_pct | percent of wall time stalled | 1578 | 0.043 | 0.000 | 34.073 | 0.000 | n/a | n/a |
| sandbox sandbox_agent_lsb-native_0000_0000 io read MB/s | MB/s | 1578 | 0.036 | 0.000 | 16.577 | 0.000 | 57.230469 MB | n/a |
| sandbox sandbox_agent_lsb-native_0000_0000 io write MB/s | MB/s | 1578 | 0.001 | 0.000 | 0.746 | 0.000 | 1.171875 MB | n/a |
| sandbox sandbox_agent_lsb-native_0000_0000 memory | MB | 1579 | 257.650 | 28.359 | 2343.840 | 178.785 | n/a | n/a |
| sandbox sandbox_agent_lsb-native_0000_0000 memory_psi_full_pct | percent of wall time stalled | 1578 | 0.000 | 0.000 | 0.000 | 0.000 | n/a | n/a |
| sandbox sandbox_agent_lsb-native_0000_0000 memory_psi_some_pct | percent of wall time stalled | 1578 | 0.000 | 0.000 | 0.000 | 0.000 | n/a | n/a |
| sandbox sandbox_agent_lsb-native_0000_0000 net rx MB/s | MB/s | 1578 | 0.000 | 0.000 | 0.000 | 0.000 | 0.001255 MB | n/a |
| sandbox sandbox_agent_lsb-native_0000_0000 net tx MB/s | MB/s | 1578 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000080 MB | n/a |
| workload total CPU | percent | 1580 | 5.711 | 1.356 | 102.049 | 14.168 | 90.909130 CPU seconds | n/a |
| workload total memory | MB | 1581 | 9054.034 | 8366.672 | 9274.766 | 9274.766 | n/a | n/a |

## GPU lease metrics

_No GPU leases were recorded._
