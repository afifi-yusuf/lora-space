# agprof summary

- Duration: **2340.250 s**
- Runs: **1/1 completed**, 1 succeeded, 0 failed, 0 interrupted
- Completed throughput: **0.000 runs/s**
- LLM: **86 calls**, 86 succeeded, 0 failed, 0 interrupted, n/a reported retries, 1698.803 s total wait
- Tools: **112/112 completed**, 1 failed, 0 interrupted
- Automatic Python calls: **disabled**
- Raw resource samples: **217511** at 1.975 Hz effective (1 Hz configured)
- GPU sampling: **available** (requested)

## Run, LLM, and tool metrics

| Metric | Value |
|---|---:|
| Run latency p50 / p95 | 2328712.211 / 2328712.211 ms |
| LLM latency p50 / p95 | 14403.840 / 51520.249 ms |
| LLM TTFT p50 / p95 | 4415.697 / 7215.610 ms |
| LLM input / output tokens | 16728962 / 189147 |
| LLM output throughput | n/a tokens/s |
| LLM attempts | 86 total, 86 succeeded, 0 failed, 0 interrupted |
| Tool latency p50 / p95 | 893.728 / 19060.147 ms |

### Tool outcomes


### Coverage

Tool latency percentiles include exact intervals only; other timings are separated in JSON.
Unknown tool outcomes: 0. Missing measurements are not zero.
Resources are sampled; per-process GPU power is estimated. Telemetry is not lossless.
Telemetry errors: {}
- native: {"automatic_functions": "disabled", "llm": "host_observed", "reason": "External harness internals require cooperative events; no transcript timing inference.", "retries": "container_reported", "tools": "admission_completion_boundaries", "turns": "container_asserted"}
| Tool | Completed/started | Succeeded | Failed | Interrupted | p50 latency | p95 latency |
|---|---:|---:|---:|---:|---:|---:|
| attention | 1/1 | 1 | 0 | 0 | 335.452 ms | 335.452 ms |
| attribution | 6/6 | 6 | 0 | 0 | 316.522 ms | 366.537 ms |
| bash | 46/46 | 45 | 1 | 0 | 926.350 ms | 36571.307 ms |
| commit_adapter | 1/1 | 1 | 0 | 0 | 352.773 ms | 352.773 ms |
| generate | 12/12 | 12 | 0 | 0 | 11175.356 ms | 38821.014 ms |
| inspect | 5/5 | 5 | 0 | 0 | 1130.325 ms | 1985.178 ms |
| inspect_module_inputs | 1/1 | 1 | 0 | 0 | 1099.007 ms | 1099.007 ms |
| logit_lens | 2/2 | 2 | 0 | 0 | 817.761 ms | 1333.344 ms |
| patch | 16/16 | 16 | 0 | 0 | 424.740 ms | 442.691 ms |
| read | 2/2 | 2 | 0 | 0 | 0.640 ms | 0.659 ms |
| submit_output | 1/1 | 1 | 0 | 0 | 243.224 ms | 243.224 ms |
| token_stats | 1/1 | 1 | 0 | 0 | 7429.052 ms | 7429.052 ms |
| top_activations | 6/6 | 6 | 0 | 0 | 5200.006 ms | 5885.871 ms |
| trace | 7/7 | 7 | 0 | 0 | 1613.493 ms | 4682.790 ms |
| write | 5/5 | 5 | 0 | 0 | 0.589 ms | 0.704 ms |

## Workload aggregate

| CPU avg | CPU peak | CPU time | Memory avg | Memory peak | Disk read | Disk write |
|---:|---:|---:|---:|---:|---:|---:|
| 11.093% | 397.027% | 261.444 s | 9048.109 MB | 10665.250 MB | n/a MB | n/a MB |

## Per-process metrics

| Process | PID | Sandbox | Samples | CPU avg | CPU peak | CPU time | RSS avg | RSS peak | VMS avg | VMS peak | Disk read | Disk write |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| vllm | 3183 |  | 2326 | 0.357% | 6.928% | 8.380 s | 1768.168 MB | 1768.391 MB | 11036.319 MB | 11039.051 MB | 0.007812 MB | 0.082031 MB |
| python | 3218 |  | 2326 | 0.000% | 0.000% | 0.000 s | 12.191 MB | 12.191 MB | 19.605 MB | 19.605 MB | 0.000000 MB | 0.000000 MB |
| python | 3178 |  | 2326 | 6.818% | 396.595% | 161.230 s | 2856.500 MB | 4209.246 MB | 15904.124 MB | 18468.840 MB | 172.718750 MB | 2077.527344 MB |
| docker | 3328 |  | 1 | n/a% | n/a% | n/a s | 29.785 MB | 29.785 MB | 1843.520 MB | 1843.520 MB | n/a MB | n/a MB |
| lsb_grid_worker | 3169 |  | 2326 | 0.000% | 0.000% | 0.000 s | 3.359 MB | 3.359 MB | 7.570 MB | 7.570 MB | 0.000000 MB | 0.000000 MB |
| docker-buildx | 3338 |  | 1 | n/a% | n/a% | n/a s | 37.391 MB | 37.391 MB | 1298.219 MB | 1298.219 MB | n/a MB | n/a MB |
| VLLM::EngineCor | 3219 |  | 2326 | 3.901% | 58.591% | 91.440 s | 2310.219 MB | 2310.438 MB | 21205.349 MB | 21205.504 MB | 0.000000 MB | 0.011719 MB |
| docker-init | 3435 | sandbox_agent_lsb-native_0000_0000 | 2313 | 0.002% | 0.995% | 0.050 s | 0.551 MB | 0.551 MB | 1.039 MB | 1.039 MB | n/a MB | n/a MB |
| python3 | 3567 | sandbox_agent_lsb-native_0000_0000 | 3 | 54.168% | 63.616% | 1.090 s | 41.043 MB | 69.285 MB | 48.379 MB | 78.191 MB | n/a MB | n/a MB |
| tail | 3469 | sandbox_agent_lsb-native_0000_0000 | 2313 | 0.002% | 0.995% | 0.050 s | 1.293 MB | 1.293 MB | 2.883 MB | 2.883 MB | n/a MB | n/a MB |
| bash | 3561 | sandbox_agent_lsb-native_0000_0000 | 2313 | 4.170% | 96.341% | 97.020 s | 106.288 MB | 118.359 MB | 969.735 MB | 973.984 MB | n/a MB | n/a MB |
| python3 | 3579 | sandbox_agent_lsb-native_0000_0000 | 2283 | 0.190% | 29.835% | 4.360 s | 74.338 MB | 80.281 MB | 88.512 MB | 94.660 MB | n/a MB | n/a MB |
| python3 | 3665 | sandbox_agent_lsb-native_0000_0000 | 120 | 99.996% | 100.553% | 119.570 s | 11.121 MB | 11.121 MB | 14.988 MB | 14.988 MB | n/a MB | n/a MB |
| python3 | 3674 | sandbox_agent_lsb-native_0000_0000 | 3 | 0.000% | 0.000% | 0.000 s | 11.203 MB | 11.203 MB | 15.020 MB | 15.047 MB | n/a MB | n/a MB |
| python3 | 3689 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 7.516 MB | 7.516 MB | 11.801 MB | 11.801 MB | n/a MB | n/a MB |
| python3 | 3706 | sandbox_agent_lsb-native_0000_0000 | 2 | 99.473% | 99.473% | 1.000 s | 8.539 MB | 8.539 MB | 13.348 MB | 13.348 MB | n/a MB | n/a MB |
| python3 | 3861 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 7.488 MB | 7.488 MB | 11.938 MB | 11.938 MB | n/a MB | n/a MB |
| python3 | 3838 | sandbox_agent_lsb-native_0000_0000 | 3 | 0.992% | 1.984% | 0.020 s | 11.372 MB | 11.414 MB | 15.320 MB | 15.320 MB | n/a MB | n/a MB |
| python3 | 3901 | sandbox_agent_lsb-native_0000_0000 | 2 | 99.451% | 99.451% | 1.000 s | 8.523 MB | 8.523 MB | 13.348 MB | 13.348 MB | n/a MB | n/a MB |
| python3 | 3942 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 13.348 MB | 13.348 MB | 207.176 MB | 207.176 MB | n/a MB | n/a MB |
| python3 | 4014 | sandbox_agent_lsb-native_0000_0000 | 40 | 199.179% | 212.718% | 78.200 s | 122.571 MB | 135.727 MB | 340.429 MB | 353.148 MB | n/a MB | n/a MB |
| python3 | 4052 | sandbox_agent_lsb-native_0000_0000 | 3 | 0.993% | 1.986% | 0.020 s | 11.535 MB | 11.535 MB | 15.262 MB | 15.262 MB | n/a MB | n/a MB |
| python3 | 4058 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 0.000 MB | 0.000 MB | 0.387 MB | 0.387 MB | n/a MB | n/a MB |
| python3 | 4082 | sandbox_agent_lsb-native_0000_0000 | 2 | 100.375% | 100.375% | 1.010 s | 8.262 MB | 8.262 MB | 13.031 MB | 13.031 MB | n/a MB | n/a MB |
| python3 | 4096 | sandbox_agent_lsb-native_0000_0000 | 12 | 0.632% | 2.978% | 0.070 s | 11.857 MB | 11.867 MB | 15.367 MB | 15.445 MB | n/a MB | n/a MB |
| python3 | 4101 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 8.145 MB | 8.145 MB | 13.031 MB | 13.031 MB | n/a MB | n/a MB |
| python3 | 4144 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 4.699 MB | 4.699 MB | 11.383 MB | 11.383 MB | n/a MB | n/a MB |
| python3 | 4161 | sandbox_agent_lsb-native_0000_0000 | 2 | 99.466% | 99.466% | 1.000 s | 8.504 MB | 8.504 MB | 13.348 MB | 13.348 MB | n/a MB | n/a MB |
| python3 | 4162 | sandbox_agent_lsb-native_0000_0000 | 2 | 99.442% | 99.442% | 1.000 s | 8.578 MB | 8.578 MB | 13.348 MB | 13.348 MB | n/a MB | n/a MB |
| python3 | 4189 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 5.527 MB | 5.527 MB | 11.641 MB | 11.641 MB | n/a MB | n/a MB |
| python3 | 4232 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 8.566 MB | 8.566 MB | 13.031 MB | 13.031 MB | n/a MB | n/a MB |
| python3 | 4234 | sandbox_agent_lsb-native_0000_0000 | 2 | 100.490% | 100.490% | 1.010 s | 8.164 MB | 8.164 MB | 13.031 MB | 13.031 MB | n/a MB | n/a MB |
| python3 | 4235 | sandbox_agent_lsb-native_0000_0000 | 2 | 99.438% | 99.438% | 1.000 s | 8.273 MB | 8.273 MB | 13.027 MB | 13.027 MB | n/a MB | n/a MB |
| python3 | 4339 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 6.832 MB | 6.832 MB | 11.656 MB | 11.656 MB | n/a MB | n/a MB |
| python3 | 4321 | sandbox_agent_lsb-native_0000_0000 | 13 | 0.663% | 1.989% | 0.080 s | 11.289 MB | 11.406 MB | 15.151 MB | 15.293 MB | n/a MB | n/a MB |
| python3 | 4382 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 4.922 MB | 4.922 MB | 11.512 MB | 11.512 MB | n/a MB | n/a MB |
| python3 | 4393 | sandbox_agent_lsb-native_0000_0000 | 2 | 100.386% | 100.386% | 1.010 s | 8.293 MB | 8.293 MB | 13.031 MB | 13.031 MB | n/a MB | n/a MB |
| python3 | 4394 | sandbox_agent_lsb-native_0000_0000 | 2 | 100.430% | 100.430% | 1.010 s | 8.328 MB | 8.328 MB | 13.027 MB | 13.027 MB | n/a MB | n/a MB |
| python3 | 4427 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 7.285 MB | 7.285 MB | 11.930 MB | 11.930 MB | n/a MB | n/a MB |
| python3 | 4465 | sandbox_agent_lsb-native_0000_0000 | 2 | 99.442% | 99.442% | 1.000 s | 8.227 MB | 8.227 MB | 13.031 MB | 13.031 MB | n/a MB | n/a MB |
| python3 | 4466 | sandbox_agent_lsb-native_0000_0000 | 2 | 99.492% | 99.492% | 1.000 s | 8.145 MB | 8.145 MB | 13.027 MB | 13.027 MB | n/a MB | n/a MB |
| python3 | 4472 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 8.430 MB | 8.430 MB | 13.031 MB | 13.031 MB | n/a MB | n/a MB |
| python3 | 4513 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 7.164 MB | 7.164 MB | 11.812 MB | 11.812 MB | n/a MB | n/a MB |
| python3 | 4603 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 7.410 MB | 7.410 MB | 11.926 MB | 11.926 MB | n/a MB | n/a MB |
| python3 | 4591 | sandbox_agent_lsb-native_0000_0000 | 6 | 0.596% | 1.985% | 0.030 s | 11.245 MB | 11.328 MB | 15.066 MB | 15.066 MB | n/a MB | n/a MB |
| python3 | 4646 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 0.000 MB | 0.000 MB | 0.387 MB | 0.387 MB | n/a MB | n/a MB |
| python3 | 4660 | sandbox_agent_lsb-native_0000_0000 | 2 | 99.403% | 99.403% | 1.000 s | 7.965 MB | 7.965 MB | 13.035 MB | 13.035 MB | n/a MB | n/a MB |
| python3 | 4661 | sandbox_agent_lsb-native_0000_0000 | 2 | 99.436% | 99.436% | 1.000 s | 8.289 MB | 8.289 MB | 13.035 MB | 13.035 MB | n/a MB | n/a MB |
| python3 | 4682 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 8.688 MB | 8.688 MB | 13.059 MB | 13.059 MB | n/a MB | n/a MB |
| python3 | 4672 | sandbox_agent_lsb-native_0000_0000 | 8 | 0.993% | 2.974% | 0.070 s | 11.352 MB | 11.352 MB | 15.387 MB | 15.387 MB | n/a MB | n/a MB |
| python3 | 4724 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 7.918 MB | 7.918 MB | 13.062 MB | 13.062 MB | n/a MB | n/a MB |
| python3 | 4769 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 11.352 MB | 11.352 MB | 15.387 MB | 15.387 MB | n/a MB | n/a MB |
| python3 | 4812 | sandbox_agent_lsb-native_0000_0000 | 2 | 100.361% | 100.361% | 1.010 s | 8.027 MB | 8.027 MB | 13.031 MB | 13.031 MB | n/a MB | n/a MB |
| python3 | 4813 | sandbox_agent_lsb-native_0000_0000 | 2 | 100.516% | 100.516% | 1.010 s | 8.137 MB | 8.137 MB | 13.027 MB | 13.027 MB | n/a MB | n/a MB |
| python3 | 4815 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 7.039 MB | 7.039 MB | 11.785 MB | 11.785 MB | n/a MB | n/a MB |
| python3 | 4850 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 76.562 MB | 76.562 MB | 269.141 MB | 269.141 MB | n/a MB | n/a MB |
| python3 | 4860 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 409.613 MB | 409.613 MB | 757.207 MB | 757.207 MB | n/a MB | n/a MB |
| bash | 4889 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.859 MB | 2.859 MB | 4.215 MB | 4.215 MB | n/a MB | n/a MB |
| python3 | 4972 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 11.367 MB | 11.367 MB | 15.262 MB | 15.262 MB | n/a MB | n/a MB |
| python3 | 5012 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 0.000 MB | 0.000 MB | 0.387 MB | 0.387 MB | n/a MB | n/a MB |
| python3 | 5088 | sandbox_agent_lsb-native_0000_0000 | 5 | 0.994% | 1.987% | 0.040 s | 11.160 MB | 11.160 MB | 15.066 MB | 15.066 MB | n/a MB | n/a MB |
| python3 | 5093 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 0.000 MB | 0.000 MB | 0.000 MB | 0.000 MB | n/a MB | n/a MB |
| python3 | 5118 | sandbox_agent_lsb-native_0000_0000 | 2 | 99.379% | 99.379% | 1.000 s | 8.148 MB | 8.148 MB | 13.031 MB | 13.031 MB | n/a MB | n/a MB |
| python3 | 5138 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 7.887 MB | 7.887 MB | 12.922 MB | 12.922 MB | n/a MB | n/a MB |
| python3 | 5181 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 5.438 MB | 5.438 MB | 11.512 MB | 11.512 MB | n/a MB | n/a MB |
| python3 | 5243 | sandbox_agent_lsb-native_0000_0000 | 8 | 0.426% | 1.987% | 0.030 s | 10.926 MB | 10.926 MB | 15.027 MB | 15.027 MB | n/a MB | n/a MB |
| python3 | 5273 | sandbox_agent_lsb-native_0000_0000 | 2 | 100.397% | 100.397% | 1.010 s | 8.262 MB | 8.262 MB | 13.031 MB | 13.031 MB | n/a MB | n/a MB |
| python3 | 5282 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 10.926 MB | 10.926 MB | 15.027 MB | 15.027 MB | n/a MB | n/a MB |
| python3 | 5311 | sandbox_agent_lsb-native_0000_0000 | 2 | 99.464% | 99.464% | 1.000 s | 8.277 MB | 8.277 MB | 13.035 MB | 13.035 MB | n/a MB | n/a MB |
| python3 | 5325 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 7.094 MB | 7.094 MB | 11.656 MB | 11.656 MB | n/a MB | n/a MB |
| python3 | 5337 | sandbox_agent_lsb-native_0000_0000 | 2 | 99.456% | 99.456% | 1.000 s | 8.062 MB | 8.062 MB | 13.035 MB | 13.035 MB | n/a MB | n/a MB |
| python3 | 5396 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 22.602 MB | 22.602 MB | 215.406 MB | 215.406 MB | n/a MB | n/a MB |
| python3 | 5463 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 76.188 MB | 76.188 MB | 90.477 MB | 90.477 MB | n/a MB | n/a MB |
| python3 | 5523 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 451.164 MB | 451.164 MB | 764.121 MB | 764.121 MB | n/a MB | n/a MB |
| python3 | 5552 | sandbox_agent_lsb-native_0000_0000 | 59 | 194.439% | 206.067% | 113.600 s | 389.398 MB | 488.672 MB | 613.752 MB | 701.969 MB | n/a MB | n/a MB |
| python3 | 5563 | sandbox_agent_lsb-native_0000_0000 | 2 | 194.232% | 194.232% | 1.960 s | 252.314 MB | 353.527 MB | 468.646 MB | 568.176 MB | n/a MB | n/a MB |
| python3 | 5573 | sandbox_agent_lsb-native_0000_0000 | 3 | 180.860% | 186.942% | 3.640 s | 196.737 MB | 353.445 MB | 412.233 MB | 568.055 MB | n/a MB | n/a MB |
| python3 | 5613 | sandbox_agent_lsb-native_0000_0000 | 10 | 191.901% | 203.402% | 17.390 s | 316.067 MB | 417.770 MB | 533.182 MB | 630.438 MB | n/a MB | n/a MB |
| python3 | 5745 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 89.586 MB | 89.586 MB | 281.020 MB | 281.020 MB | n/a MB | n/a MB |
| python3 | 5827 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 1576.516 MB | 1576.516 MB | 2709.137 MB | 2709.137 MB | n/a MB | n/a MB |
| python3 | 9664 | sandbox_agent_lsb-native_0000_0000 | 25 | 192.794% | 207.394% | 46.600 s | 1265.109 MB | 1447.020 MB | 1483.284 MB | 1659.137 MB | n/a MB | n/a MB |
| python3 | 18039 | sandbox_agent_lsb-native_0000_0000 | 4 | 200.542% | 201.128% | 6.060 s | 126.714 MB | 137.480 MB | 345.207 MB | 355.441 MB | n/a MB | n/a MB |
| docker | 18084 |  | 25 | 0.000% | 0.000% | 0.000 s | 28.812 MB | 28.812 MB | 1771.195 MB | 1771.195 MB | 0.000000 MB | 0.000000 MB |

## GPU metrics

| GPU | Util avg | Util peak | VRAM avg | VRAM peak | Power avg | Power peak | Energy |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 8.276% | 100.000% | 11931.230 MB | 12704.000 MB | 32.469 W | 73.597 W | 75991.220 J |

## Sandbox metrics

| Sandbox | CPU avg | CPU peak | CPU time | Memory avg | Memory peak | Disk read | Disk write | Net receive | Net transmit |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| sandbox_agent_lsb-native_0000_0000 | 24.316% | 213.175% | 565.749 s | 251.948 MB | 1836.258 MB | 65.394531 MB | 1.578125 MB | 0.001236 MB | 0.000080 MB |

## Incomplete spans

| Label | Thread | Elapsed at stop (s) | Outcome |
|---|---:|---:|---|
| orchestrator:scheduler | 3326 | 2340.182 | interrupted |

## Span metrics

| Label | Completed/started | Failed | Interrupted | Wall (s) | CPU (s) | Blocked (s) | Disk read (MB) | Mean (ms) | p50 (ms) | p95 (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| run:write_lora_adapter | 1/1 | 0 | 0 | 2328.712 | n/a | n/a | 65.395 | 2328712.211 | 2328712.211 | 2328712.211 |
| engine:execute | 1/1 | 0 | 0 | 2328.710 | 2.913 | 2325.754 | 65.395 | 2328710.360 | 2328710.360 | 2328710.360 |
| harness:attempt_rpc | 1/1 | 0 | 0 | 2297.477 | 0.005 | 2297.472 | 25.180 | 2297477.092 | 2297477.092 | 2297477.092 |
| turn | 86/86 | 0 | 0 | 2294.758 | n/a | n/a | 23.873 | 26683.233 | 18760.169 | 64995.119 |
| llm:attempt | 86/86 | 0 | 0 | 1698.803 | 5.248 | 1693.553 | 9.555 | 19753.526 | 14403.840 | 51520.249 |
| tool:bash | 46/46 | 1 | 0 | 338.925 | n/a | n/a | 13.083 | 7367.929 | 926.350 | 36571.307 |
| process:bash | 46/46 | 7 | 0 | 338.410 | n/a | n/a | 12.949 | 7356.734 | 917.568 | 36558.434 |
| tool:generate | 12/12 | 0 | 0 | 172.413 | n/a | n/a | 0.015 | 14367.728 | 11175.356 | 38821.014 |
| tool:top_activations | 6/6 | 0 | 0 | 32.350 | n/a | n/a | 0.000 | 5391.623 | 5200.006 | 5885.871 |
| run:container_call | 13/13 | 0 | 0 | 25.709 | 0.003 | 25.707 | 0.018 | 1977.630 | 38.712 | 10174.000 |
| teardown:commit | 1/1 | 0 | 0 | 25.032 | 0.004 | 25.028 | 0.018 | 25032.068 | 25032.068 | 25032.068 |
| sandbox:commit | 1/1 | 0 | 0 | 24.849 | 0.003 | 24.846 | 0.018 | 24849.033 | 24849.033 | 24849.033 |
| checkpoint.total | 1/1 | 0 | 0 | 24.849 | 0.002 | 24.846 | 0.018 | 24848.883 | 24848.883 | 24848.883 |
| checkpoint.fs_snapshot | 1/1 | 0 | 0 | 24.849 | 0.002 | 24.846 | 0.018 | 24848.726 | 24848.726 | 24848.726 |
| tool:trace | 7/7 | 0 | 0 | 14.810 | n/a | n/a | 0.000 | 2115.675 | 1613.493 | 4682.790 |
| tool:token_stats | 1/1 | 0 | 0 | 7.429 | n/a | n/a | 0.000 | 7429.052 | 7429.052 | 7429.052 |
| tool:patch | 16/16 | 0 | 0 | 6.818 | n/a | n/a | 0.000 | 426.127 | 424.740 | 442.691 |
| tool:inspect | 5/5 | 0 | 0 | 6.671 | n/a | n/a | 0.000 | 1334.252 | 1130.325 | 1985.178 |
| syscall:sendto | 2465/2465 | 0 | 0 | 5.791 | n/a | n/a | 0.610 | 2.349 | 2.013 | 4.411 |
| sandbox:ensure_daemon | 1/1 | 0 | 0 | 4.789 | 1.061 | 3.728 | 40.146 | 4789.023 | 4789.023 | 4789.023 |
| runtime.harness_start | 1/1 | 0 | 0 | 4.789 | 1.060 | 3.728 | 40.146 | 4788.800 | 4788.800 | 4788.800 |
| tool:attribution | 6/6 | 0 | 0 | 1.964 | n/a | n/a | 0.000 | 327.401 | 316.522 | 366.537 |
| tool:logit_lens | 2/2 | 0 | 0 | 1.636 | n/a | n/a | 0.000 | 817.761 | 817.761 | 1333.344 |
| syscall:connect | 657/657 | 0 | 0 | 1.473 | n/a | n/a | 0.380 | 2.242 | 1.927 | 4.477 |
| syscall:execve | 1188/1188 | 0 | 0 | 1.438 | n/a | n/a | 0.117 | 1.211 | 1.155 | 1.381 |
| tool:inspect_module_inputs | 1/1 | 0 | 0 | 1.099 | n/a | n/a | 0.000 | 1099.007 | 1099.007 | 1099.007 |
| sandbox:create | 1/1 | 0 | 0 | 1.095 | 0.246 | 0.849 | 0.000 | 1094.937 | 1094.937 | 1094.937 |
| run:detect | 1/1 | 0 | 0 | 0.794 | 0.001 | 0.793 | 0.000 | 793.548 | 793.548 | 793.548 |
| sandbox:start | 1/1 | 0 | 0 | 0.609 | 0.003 | 0.607 | 0.000 | 609.242 | 609.242 | 609.242 |
| runtime.container_create | 1/1 | 0 | 0 | 0.609 | 0.002 | 0.607 | 0.000 | 609.103 | 609.103 | 609.103 |
| tool:commit_adapter | 1/1 | 0 | 0 | 0.353 | n/a | n/a | 0.000 | 352.773 | 352.773 | 352.773 |
| tool:attention | 1/1 | 0 | 0 | 0.335 | n/a | n/a | 0.000 | 335.452 | 335.452 | 335.452 |
| tool:submit_output | 1/1 | 0 | 0 | 0.243 | n/a | n/a | 0.000 | 243.224 | 243.224 | 243.224 |
| sandbox:stop | 1/1 | 0 | 0 | 0.183 | 0.001 | 0.181 | 0.000 | 182.742 | 182.742 | 182.742 |
| agency:services_close | 1/1 | 0 | 0 | 0.121 | 0.001 | 0.121 | 0.024 | 121.164 | 121.164 | 121.164 |
| agency:services_start | 1/1 | 0 | 0 | 0.095 | 0.044 | 0.052 | 0.000 | 95.417 | 95.417 | 95.417 |
| agent:create | 1/1 | 0 | 0 | 0.052 | 0.009 | 0.043 | 0.000 | 51.679 | 51.679 | 51.679 |
| agency:decode_harness_result | 1/1 | 0 | 0 | 0.003 | 0.003 | 0.000 | 0.001 | 3.403 | 3.403 | 3.403 |
| tool:write | 5/5 | 0 | 0 | 0.003 | n/a | n/a | 0.000 | 0.569 | 0.589 | 0.704 |
| sync:submission | 1/1 | 0 | 0 | 0.001 | 0.000 | 0.001 | 0.000 | 1.313 | 1.313 | 1.313 |
| tool:read | 2/2 | 0 | 0 | 0.001 | n/a | n/a | 0.000 | 0.640 | 0.640 | 0.659 |
| sync:container | 13/13 | 0 | 0 | 0.001 | 0.001 | 0.000 | 0.000 | 0.077 | 0.064 | 0.132 |
| sync:scheduler_queue | 1/1 | 0 | 0 | 0.000 | n/a | n/a | 0.000 | 0.170 | 0.170 | 0.170 |
| resolve | 1/1 | 0 | 0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.059 | 0.059 | 0.059 |
| orchestrator:scheduler | 0/1 | 0 | 1 | 0.000 | n/a | n/a | n/a | n/a | n/a | n/a |

## Resource metrics

| Metric | Unit | Samples | Mean | Min | Max | Last | Total | Energy |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| dockerd CPU | percent | 2324 | 0.430 | 0.025 | 48.357 | 0.050 | 10.041743 CPU seconds | n/a |
| GPU 0 memory | MB | 2326 | 11931.230 | 11670.000 | 12704.000 | 11938.000 | n/a | n/a |
| GPU 0 power | W | 2326 | 32.469 | 28.234 | 73.597 | 28.571 | n/a | 75991.220 J |
| GPU 0 proc / 3178-18627 / sandbox / ~ / device / GPU-a3577127-7b41-297e-18b3-d0fbba53db0e memory | MB | 2326 | 3232.789 | 3118.000 | 3980.000 | 3214.000 | n/a | n/a |
| GPU 0 proc / 3178-18627 / sandbox / ~ / device / GPU-a3577127-7b41-297e-18b3-d0fbba53db0e estimated power | W | 1302 | 2.656 | 0.000 | 72.594 | 0.000 | n/a | n/a |
| GPU 0 proc / 3178-18627 / sandbox / ~ / device / GPU-a3577127-7b41-297e-18b3-d0fbba53db0e utilization | percent | 1302 | 1.989 | 0.000 | 77.000 | 0.000 | n/a | n/a |
| GPU 0 proc / 3219-22519 / sandbox / ~ / device / GPU-a3577127-7b41-297e-18b3-d0fbba53db0e memory | MB | 2326 | 8216.440 | 8070.000 | 8242.000 | 8242.000 | n/a | n/a |
| GPU 0 proc / 3219-22519 / sandbox / ~ / device / GPU-a3577127-7b41-297e-18b3-d0fbba53db0e estimated power | W | 992 | 11.691 | 0.000 | 72.966 | 0.000 | n/a | n/a |
| GPU 0 proc / 3219-22519 / sandbox / ~ / device / GPU-a3577127-7b41-297e-18b3-d0fbba53db0e utilization | percent | 992 | 16.082 | 0.000 | 99.000 | 0.000 | n/a | n/a |
| GPU 0 processes memory | MB | 2326 | 11449.230 | 11188.000 | 12222.000 | 11456.000 | n/a | n/a |
| GPU 0 utilization | percent | 2326 | 8.276 | 0.000 | 100.000 | 0.000 | n/a | n/a |
| host cpu_count | CPUs | 2326 | 4.000 | 4.000 | 4.000 | 4.000 | n/a | n/a |
| host cpu_psi_some_pct | percent of wall time stalled | 2325 | 3.358 | 0.007 | 65.930 | 0.247 | n/a | n/a |
| host cpu_util_pct | percent of all host CPUs | 2325 | 10.527 | 0.000 | 99.504 | 0.251 | n/a | n/a |
| host disk_read_mb_s | MB/s | 2325 | 0.833 | 0.000 | 203.231 | 0.000 | n/a | n/a |
| host disk_write_mb_s | MB/s | 2325 | 1.198 | 0.000 | 220.002 | 0.000 | n/a | n/a |
| host io_psi_full_pct | percent of wall time stalled | 2325 | 0.928 | 0.000 | 91.659 | 0.000 | n/a | n/a |
| host io_psi_some_pct | percent of wall time stalled | 2325 | 0.959 | 0.000 | 92.466 | 0.000 | n/a | n/a |
| host mem_total_mb | MB | 2326 | 15363.547 | 15363.547 | 15363.547 | 15363.547 | n/a | n/a |
| host mem_used_mb | MB | 2326 | 6979.733 | 6448.652 | 8941.207 | 7196.738 | n/a | n/a |
| host memory_psi_full_pct | percent of wall time stalled | 2325 | 0.001 | 0.000 | 1.414 | 0.000 | n/a | n/a |
| host memory_psi_some_pct | percent of wall time stalled | 2325 | 0.001 | 0.000 | 1.422 | 0.000 | n/a | n/a |
| host net_rx_mb_s | MB/s | 2325 | 0.002 | 0.000 | 2.030 | 0.000 | n/a | n/a |
| host net_tx_mb_s | MB/s | 2325 | 0.033 | 0.000 | 1.727 | 0.000 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 18039) CPU | percent | 3 | 200.542 | 199.701 | 201.128 | 200.797 | 6.060000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 18039) rss_mb | MB | 4 | 126.714 | 115.043 | 137.480 | 137.480 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 18039) main thread run-queue wait | percent | 3 | 47.338 | 46.839 | 47.724 | 47.451 | 1.430468 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 18039) vms_mb | MB | 4 | 345.207 | 334.969 | 355.441 | 355.441 | n/a | n/a |
| docker commit (PID 18084) CPU | percent | 24 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| docker commit (PID 18084) io read MB/s | MB/s | 24 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| docker commit (PID 18084) io write MB/s | MB/s | 24 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| docker commit (PID 18084) rss_mb | MB | 25 | 28.812 | 28.812 | 28.812 | 28.812 | n/a | n/a |
| docker commit (PID 18084) main thread run-queue wait | percent | 24 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| docker commit (PID 18084) vms_mb | MB | 25 | 1771.195 | 1771.195 | 1771.195 | 1771.195 | n/a | n/a |
| bash lsb_grid_worker.sh (PID 3169) CPU | percent | 2325 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| bash lsb_grid_worker.sh (PID 3169) io read MB/s | MB/s | 2325 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| bash lsb_grid_worker.sh (PID 3169) io write MB/s | MB/s | 2325 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| bash lsb_grid_worker.sh (PID 3169) rss_mb | MB | 2326 | 3.359 | 3.359 | 3.359 | 3.359 | n/a | n/a |
| bash lsb_grid_worker.sh (PID 3169) main thread run-queue wait | percent | 2325 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| bash lsb_grid_worker.sh (PID 3169) vms_mb | MB | 2326 | 7.570 | 7.570 | 7.570 | 7.570 | n/a | n/a |
| Agency harness — python -m lsbench (PID 3178) CPU | percent | 2325 | 6.818 | 0.000 | 396.595 | 1.992 | 161.230000 CPU seconds | n/a |
| Agency harness — python -m lsbench (PID 3178) io read MB/s | MB/s | 2325 | 0.074 | 0.000 | 93.919 | 0.000 | 172.718750 MB | n/a |
| Agency harness — python -m lsbench (PID 3178) io write MB/s | MB/s | 2325 | 0.880 | 0.015 | 487.720 | 0.023 | 2077.527344 MB | n/a |
| Agency harness — python -m lsbench (PID 3178) rss_mb | MB | 2326 | 2856.500 | 2325.031 | 4209.246 | 3239.770 | n/a | n/a |
| Agency harness — python -m lsbench (PID 3178) main thread run-queue wait | percent | 2325 | 0.000 | 0.000 | 0.474 | 0.000 | 0.004798 run-queue seconds | n/a |
| Agency harness — python -m lsbench (PID 3178) vms_mb | MB | 2326 | 15904.124 | 13774.852 | 18468.840 | 16359.301 | n/a | n/a |
| Python — vllm (PID 3183) CPU | percent | 2325 | 0.357 | 0.000 | 6.928 | 0.000 | 8.380000 CPU seconds | n/a |
| Python — vllm (PID 3183) io read MB/s | MB/s | 2325 | 0.000 | 0.000 | 0.004 | 0.000 | 0.007812 MB | n/a |
| Python — vllm (PID 3183) io write MB/s | MB/s | 2325 | 0.000 | 0.000 | 0.008 | 0.000 | 0.082031 MB | n/a |
| Python — vllm (PID 3183) rss_mb | MB | 2326 | 1768.168 | 1766.363 | 1768.391 | 1768.391 | n/a | n/a |
| Python — vllm (PID 3183) main thread run-queue wait | percent | 2325 | 0.008 | 0.000 | 4.612 | 0.000 | 0.195319 run-queue seconds | n/a |
| Python — vllm (PID 3183) vms_mb | MB | 2326 | 11036.319 | 10966.031 | 11039.051 | 11039.051 | n/a | n/a |
| Python — python -c (PID 3218) CPU | percent | 2325 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| Python — python -c (PID 3218) io read MB/s | MB/s | 2325 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| Python — python -c (PID 3218) io write MB/s | MB/s | 2325 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| Python — python -c (PID 3218) rss_mb | MB | 2326 | 12.191 | 12.191 | 12.191 | 12.191 | n/a | n/a |
| Python — python -c (PID 3218) main thread run-queue wait | percent | 2325 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| Python — python -c (PID 3218) vms_mb | MB | 2326 | 19.605 | 19.605 | 19.605 | 19.605 | n/a | n/a |
| VLLM::EngineCore (PID 3219) CPU | percent | 2325 | 3.901 | 0.000 | 58.591 | 1.992 | 91.440000 CPU seconds | n/a |
| VLLM::EngineCore (PID 3219) io read MB/s | MB/s | 2325 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| VLLM::EngineCore (PID 3219) io write MB/s | MB/s | 2325 | 0.000 | 0.000 | 0.004 | 0.000 | 0.011719 MB | n/a |
| VLLM::EngineCore (PID 3219) rss_mb | MB | 2326 | 2310.219 | 2309.293 | 2310.438 | 2310.438 | n/a | n/a |
| VLLM::EngineCore (PID 3219) main thread run-queue wait | percent | 2325 | 0.001 | 0.000 | 0.223 | 0.000 | 0.020112 run-queue seconds | n/a |
| VLLM::EngineCore (PID 3219) vms_mb | MB | 2326 | 21205.349 | 21204.375 | 21205.504 | 21205.504 | n/a | n/a |
| docker info (PID 3328) rss_mb | MB | 1 | 29.785 | 29.785 | 29.785 | 29.785 | n/a | n/a |
| docker info (PID 3328) vms_mb | MB | 1 | 1843.520 | 1843.520 | 1843.520 | 1843.520 | n/a | n/a |
| docker-buildx (PID 3338) rss_mb | MB | 1 | 37.391 | 37.391 | 37.391 | 37.391 | n/a | n/a |
| docker-buildx (PID 3338) vms_mb | MB | 1 | 1298.219 | 1298.219 | 1298.219 | 1298.219 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — docker-init (PID 3435) CPU | percent | 2312 | 0.002 | 0.000 | 0.995 | 0.000 | 0.050000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — docker-init (PID 3435) rss_mb | MB | 2313 | 0.551 | 0.551 | 0.551 | 0.551 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — docker-init (PID 3435) main thread run-queue wait | percent | 2312 | 0.004 | 0.000 | 4.757 | 0.000 | 0.104518 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — docker-init (PID 3435) vms_mb | MB | 2313 | 1.039 | 1.039 | 1.039 | 1.039 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — tail (PID 3469) CPU | percent | 2312 | 0.002 | 0.000 | 0.995 | 0.000 | 0.050000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — tail (PID 3469) rss_mb | MB | 2313 | 1.293 | 1.293 | 1.293 | 1.293 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — tail (PID 3469) main thread run-queue wait | percent | 2312 | 0.005 | 0.000 | 4.152 | 0.000 | 0.110580 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — tail (PID 3469) vms_mb | MB | 2313 | 2.883 | 2.883 | 2.883 | 2.883 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3561) CPU | percent | 2312 | 4.170 | 0.000 | 96.341 | 0.000 | 97.020000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3561) rss_mb | MB | 2313 | 106.288 | 2.836 | 118.359 | 111.133 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3561) main thread run-queue wait | percent | 2312 | 0.000 | 0.000 | 0.008 | 0.000 | 0.000088 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3561) vms_mb | MB | 2313 | 969.735 | 4.258 | 973.984 | 973.938 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 3567) CPU | percent | 2 | 54.168 | 44.719 | 63.616 | 63.616 | 1.090000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 3567) rss_mb | MB | 3 | 41.043 | 7.434 | 69.285 | 69.285 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 3567) main thread run-queue wait | percent | 2 | 0.022 | 0.014 | 0.030 | 0.030 | 0.000438 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 3567) vms_mb | MB | 3 | 48.379 | 11.809 | 78.191 | 78.191 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -m native_harness.cli (PID 3579) CPU | percent | 2282 | 0.190 | 0.000 | 29.835 | 0.000 | 4.360000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -m native_harness.cli (PID 3579) rss_mb | MB | 2283 | 74.338 | 49.523 | 80.281 | 77.113 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -m native_harness.cli (PID 3579) main thread run-queue wait | percent | 2282 | 0.015 | 0.000 | 2.535 | 0.000 | 0.342438 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -m native_harness.cli (PID 3579) vms_mb | MB | 2283 | 88.512 | 57.578 | 94.660 | 90.949 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 3665) CPU | percent | 119 | 99.996 | 99.201 | 100.553 | 99.553 | 119.570000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 3665) rss_mb | MB | 120 | 11.121 | 11.121 | 11.121 | 11.121 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 3665) main thread run-queue wait | percent | 119 | 0.003 | 0.000 | 0.008 | 0.002 | 0.002994 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 3665) vms_mb | MB | 120 | 14.988 | 14.988 | 14.988 | 14.988 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 3674) CPU | percent | 2 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 3674) rss_mb | MB | 3 | 11.203 | 11.203 | 11.203 | 11.203 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 3674) main thread run-queue wait | percent | 2 | 0.002 | 0.000 | 0.004 | 0.000 | 0.000044 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 3674) vms_mb | MB | 3 | 15.020 | 14.965 | 15.047 | 15.047 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 3689) rss_mb | MB | 1 | 7.516 | 7.516 | 7.516 | 7.516 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 3689) vms_mb | MB | 1 | 11.801 | 11.801 | 11.801 | 11.801 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 3706) CPU | percent | 1 | 99.473 | 99.473 | 99.473 | 99.473 | 1.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 3706) rss_mb | MB | 2 | 8.539 | 8.539 | 8.539 | 8.539 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 3706) main thread run-queue wait | percent | 1 | 0.001 | 0.001 | 0.001 | 0.001 | 0.000009 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 3706) vms_mb | MB | 2 | 13.348 | 13.348 | 13.348 | 13.348 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 3838) CPU | percent | 2 | 0.992 | 0.000 | 1.984 | 0.000 | 0.020000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 3838) rss_mb | MB | 3 | 11.372 | 11.289 | 11.414 | 11.414 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 3838) main thread run-queue wait | percent | 2 | 0.007 | 0.000 | 0.015 | 0.000 | 0.000149 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 3838) vms_mb | MB | 3 | 15.320 | 15.320 | 15.320 | 15.320 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 3861) rss_mb | MB | 1 | 7.488 | 7.488 | 7.488 | 7.488 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 3861) vms_mb | MB | 1 | 11.938 | 11.938 | 11.938 | 11.938 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 3901) CPU | percent | 1 | 99.451 | 99.451 | 99.451 | 99.451 | 1.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 3901) rss_mb | MB | 2 | 8.523 | 8.523 | 8.523 | 8.523 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 3901) main thread run-queue wait | percent | 1 | 0.004 | 0.004 | 0.004 | 0.004 | 0.000037 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 3901) vms_mb | MB | 2 | 13.348 | 13.348 | 13.348 | 13.348 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 3942) rss_mb | MB | 1 | 13.348 | 13.348 | 13.348 | 13.348 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 3942) vms_mb | MB | 1 | 207.176 | 207.176 | 207.176 | 207.176 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — weights.py (PID 4014) CPU | percent | 39 | 199.179 | 196.783 | 212.718 | 197.892 | 78.200000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — weights.py (PID 4014) rss_mb | MB | 40 | 122.571 | 81.184 | 135.727 | 135.727 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — weights.py (PID 4014) main thread run-queue wait | percent | 39 | 48.072 | 40.654 | 54.207 | 40.654 | 18.872482 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — weights.py (PID 4014) vms_mb | MB | 40 | 340.429 | 277.004 | 353.148 | 353.148 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4052) CPU | percent | 2 | 0.993 | 0.000 | 1.986 | 0.000 | 0.020000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4052) rss_mb | MB | 3 | 11.535 | 11.535 | 11.535 | 11.535 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4052) main thread run-queue wait | percent | 2 | 0.005 | 0.000 | 0.010 | 0.000 | 0.000099 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4052) vms_mb | MB | 3 | 15.262 | 15.262 | 15.262 | 15.262 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4058) rss_mb | MB | 1 | 0.000 | 0.000 | 0.000 | 0.000 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4058) vms_mb | MB | 1 | 0.387 | 0.387 | 0.387 | 0.387 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4082) CPU | percent | 1 | 100.375 | 100.375 | 100.375 | 100.375 | 1.010000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4082) rss_mb | MB | 2 | 8.262 | 8.262 | 8.262 | 8.262 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4082) main thread run-queue wait | percent | 1 | 0.004 | 0.004 | 0.004 | 0.004 | 0.000039 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4082) vms_mb | MB | 2 | 13.031 | 13.031 | 13.031 | 13.031 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4096) CPU | percent | 11 | 0.632 | 0.000 | 2.978 | 0.000 | 0.070000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4096) rss_mb | MB | 12 | 11.857 | 11.742 | 11.867 | 11.867 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4096) main thread run-queue wait | percent | 11 | 0.003 | 0.000 | 0.016 | 0.000 | 0.000385 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4096) vms_mb | MB | 12 | 15.367 | 15.289 | 15.445 | 15.445 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4101) rss_mb | MB | 1 | 8.145 | 8.145 | 8.145 | 8.145 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4101) vms_mb | MB | 1 | 13.031 | 13.031 | 13.031 | 13.031 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4144) rss_mb | MB | 1 | 4.699 | 4.699 | 4.699 | 4.699 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4144) vms_mb | MB | 1 | 11.383 | 11.383 | 11.383 | 11.383 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4161) CPU | percent | 1 | 99.466 | 99.466 | 99.466 | 99.466 | 1.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4161) rss_mb | MB | 2 | 8.504 | 8.504 | 8.504 | 8.504 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4161) main thread run-queue wait | percent | 1 | 0.002 | 0.002 | 0.002 | 0.002 | 0.000020 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4161) vms_mb | MB | 2 | 13.348 | 13.348 | 13.348 | 13.348 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4162) CPU | percent | 1 | 99.442 | 99.442 | 99.442 | 99.442 | 1.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4162) rss_mb | MB | 2 | 8.578 | 8.578 | 8.578 | 8.578 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4162) main thread run-queue wait | percent | 1 | 0.001 | 0.001 | 0.001 | 0.001 | 0.000011 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4162) vms_mb | MB | 2 | 13.348 | 13.348 | 13.348 | 13.348 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4189) rss_mb | MB | 1 | 5.527 | 5.527 | 5.527 | 5.527 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4189) vms_mb | MB | 1 | 11.641 | 11.641 | 11.641 | 11.641 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4232) rss_mb | MB | 1 | 8.566 | 8.566 | 8.566 | 8.566 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4232) vms_mb | MB | 1 | 13.031 | 13.031 | 13.031 | 13.031 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4234) CPU | percent | 1 | 100.490 | 100.490 | 100.490 | 100.490 | 1.010000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4234) rss_mb | MB | 2 | 8.164 | 8.164 | 8.164 | 8.164 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4234) main thread run-queue wait | percent | 1 | 0.004 | 0.004 | 0.004 | 0.004 | 0.000044 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4234) vms_mb | MB | 2 | 13.031 | 13.031 | 13.031 | 13.031 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4235) CPU | percent | 1 | 99.438 | 99.438 | 99.438 | 99.438 | 1.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4235) rss_mb | MB | 2 | 8.273 | 8.273 | 8.273 | 8.273 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4235) main thread run-queue wait | percent | 1 | 0.002 | 0.002 | 0.002 | 0.002 | 0.000021 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4235) vms_mb | MB | 2 | 13.027 | 13.027 | 13.027 | 13.027 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4321) CPU | percent | 12 | 0.663 | 0.000 | 1.989 | 1.987 | 0.080000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4321) rss_mb | MB | 13 | 11.289 | 11.211 | 11.406 | 11.406 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4321) main thread run-queue wait | percent | 12 | 0.006 | 0.000 | 0.023 | 0.019 | 0.000676 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4321) vms_mb | MB | 13 | 15.151 | 15.094 | 15.293 | 15.293 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4339) rss_mb | MB | 1 | 6.832 | 6.832 | 6.832 | 6.832 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4339) vms_mb | MB | 1 | 11.656 | 11.656 | 11.656 | 11.656 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4382) rss_mb | MB | 1 | 4.922 | 4.922 | 4.922 | 4.922 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4382) vms_mb | MB | 1 | 11.512 | 11.512 | 11.512 | 11.512 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4393) CPU | percent | 1 | 100.386 | 100.386 | 100.386 | 100.386 | 1.010000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4393) rss_mb | MB | 2 | 8.293 | 8.293 | 8.293 | 8.293 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4393) main thread run-queue wait | percent | 1 | 0.003 | 0.003 | 0.003 | 0.003 | 0.000028 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4393) vms_mb | MB | 2 | 13.031 | 13.031 | 13.031 | 13.031 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4394) CPU | percent | 1 | 100.430 | 100.430 | 100.430 | 100.430 | 1.010000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4394) rss_mb | MB | 2 | 8.328 | 8.328 | 8.328 | 8.328 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4394) main thread run-queue wait | percent | 1 | 0.002 | 0.002 | 0.002 | 0.002 | 0.000017 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4394) vms_mb | MB | 2 | 13.027 | 13.027 | 13.027 | 13.027 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4427) rss_mb | MB | 1 | 7.285 | 7.285 | 7.285 | 7.285 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4427) vms_mb | MB | 1 | 11.930 | 11.930 | 11.930 | 11.930 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4465) CPU | percent | 1 | 99.442 | 99.442 | 99.442 | 99.442 | 1.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4465) rss_mb | MB | 2 | 8.227 | 8.227 | 8.227 | 8.227 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4465) main thread run-queue wait | percent | 1 | 0.001 | 0.001 | 0.001 | 0.001 | 0.000014 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4465) vms_mb | MB | 2 | 13.031 | 13.031 | 13.031 | 13.031 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4466) CPU | percent | 1 | 99.492 | 99.492 | 99.492 | 99.492 | 1.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4466) rss_mb | MB | 2 | 8.145 | 8.145 | 8.145 | 8.145 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4466) main thread run-queue wait | percent | 1 | 0.003 | 0.003 | 0.003 | 0.003 | 0.000032 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4466) vms_mb | MB | 2 | 13.027 | 13.027 | 13.027 | 13.027 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4472) rss_mb | MB | 1 | 8.430 | 8.430 | 8.430 | 8.430 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4472) vms_mb | MB | 1 | 13.031 | 13.031 | 13.031 | 13.031 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4513) rss_mb | MB | 1 | 7.164 | 7.164 | 7.164 | 7.164 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4513) vms_mb | MB | 1 | 11.812 | 11.812 | 11.812 | 11.812 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4591) CPU | percent | 5 | 0.596 | 0.000 | 1.985 | 0.000 | 0.030000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4591) rss_mb | MB | 6 | 11.245 | 11.203 | 11.328 | 11.328 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4591) main thread run-queue wait | percent | 5 | 0.004 | 0.000 | 0.015 | 0.000 | 0.000197 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4591) vms_mb | MB | 6 | 15.066 | 15.066 | 15.066 | 15.066 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4603) rss_mb | MB | 1 | 7.410 | 7.410 | 7.410 | 7.410 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4603) vms_mb | MB | 1 | 11.926 | 11.926 | 11.926 | 11.926 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4646) rss_mb | MB | 1 | 0.000 | 0.000 | 0.000 | 0.000 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4646) vms_mb | MB | 1 | 0.387 | 0.387 | 0.387 | 0.387 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4660) CPU | percent | 1 | 99.403 | 99.403 | 99.403 | 99.403 | 1.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4660) rss_mb | MB | 2 | 7.965 | 7.965 | 7.965 | 7.965 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4660) main thread run-queue wait | percent | 1 | 0.003 | 0.003 | 0.003 | 0.003 | 0.000026 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4660) vms_mb | MB | 2 | 13.035 | 13.035 | 13.035 | 13.035 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4661) CPU | percent | 1 | 99.436 | 99.436 | 99.436 | 99.436 | 1.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4661) rss_mb | MB | 2 | 8.289 | 8.289 | 8.289 | 8.289 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4661) main thread run-queue wait | percent | 1 | 0.004 | 0.004 | 0.004 | 0.004 | 0.000038 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4661) vms_mb | MB | 2 | 13.035 | 13.035 | 13.035 | 13.035 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4672) CPU | percent | 7 | 0.993 | 0.000 | 2.974 | 0.000 | 0.070000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4672) rss_mb | MB | 8 | 11.352 | 11.352 | 11.352 | 11.352 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4672) main thread run-queue wait | percent | 7 | 0.005 | 0.000 | 0.013 | 0.000 | 0.000358 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4672) vms_mb | MB | 8 | 15.387 | 15.387 | 15.387 | 15.387 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4682) rss_mb | MB | 1 | 8.688 | 8.688 | 8.688 | 8.688 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4682) vms_mb | MB | 1 | 13.059 | 13.059 | 13.059 | 13.059 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4724) rss_mb | MB | 1 | 7.918 | 7.918 | 7.918 | 7.918 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4724) vms_mb | MB | 1 | 13.062 | 13.062 | 13.062 | 13.062 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4769) rss_mb | MB | 1 | 11.352 | 11.352 | 11.352 | 11.352 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4769) vms_mb | MB | 1 | 15.387 | 15.387 | 15.387 | 15.387 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4812) CPU | percent | 1 | 100.361 | 100.361 | 100.361 | 100.361 | 1.010000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4812) rss_mb | MB | 2 | 8.027 | 8.027 | 8.027 | 8.027 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4812) main thread run-queue wait | percent | 1 | 0.005 | 0.005 | 0.005 | 0.005 | 0.000045 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4812) vms_mb | MB | 2 | 13.031 | 13.031 | 13.031 | 13.031 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4813) CPU | percent | 1 | 100.516 | 100.516 | 100.516 | 100.516 | 1.010000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4813) rss_mb | MB | 2 | 8.137 | 8.137 | 8.137 | 8.137 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4813) main thread run-queue wait | percent | 1 | 0.002 | 0.002 | 0.002 | 0.002 | 0.000020 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4813) vms_mb | MB | 2 | 13.027 | 13.027 | 13.027 | 13.027 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4815) rss_mb | MB | 1 | 7.039 | 7.039 | 7.039 | 7.039 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4815) vms_mb | MB | 1 | 11.785 | 11.785 | 11.785 | 11.785 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4850) rss_mb | MB | 1 | 76.562 | 76.562 | 76.562 | 76.562 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4850) vms_mb | MB | 1 | 269.141 | 269.141 | 269.141 | 269.141 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4860) rss_mb | MB | 1 | 409.613 | 409.613 | 409.613 | 409.613 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4860) vms_mb | MB | 1 | 757.207 | 757.207 | 757.207 | 757.207 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 4889) rss_mb | MB | 1 | 2.859 | 2.859 | 2.859 | 2.859 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 4889) vms_mb | MB | 1 | 4.215 | 4.215 | 4.215 | 4.215 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4972) rss_mb | MB | 1 | 11.367 | 11.367 | 11.367 | 11.367 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 4972) vms_mb | MB | 1 | 15.262 | 15.262 | 15.262 | 15.262 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5012) rss_mb | MB | 1 | 0.000 | 0.000 | 0.000 | 0.000 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5012) vms_mb | MB | 1 | 0.387 | 0.387 | 0.387 | 0.387 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5088) CPU | percent | 4 | 0.994 | 0.000 | 1.987 | 0.993 | 0.040000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5088) rss_mb | MB | 5 | 11.160 | 11.160 | 11.160 | 11.160 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5088) main thread run-queue wait | percent | 4 | 0.006 | 0.000 | 0.009 | 0.008 | 0.000224 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5088) vms_mb | MB | 5 | 15.066 | 15.066 | 15.066 | 15.066 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python3 (PID 5093) rss_mb | MB | 1 | 0.000 | 0.000 | 0.000 | 0.000 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python3 (PID 5093) vms_mb | MB | 1 | 0.000 | 0.000 | 0.000 | 0.000 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5118) CPU | percent | 1 | 99.379 | 99.379 | 99.379 | 99.379 | 1.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5118) rss_mb | MB | 2 | 8.148 | 8.148 | 8.148 | 8.148 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5118) main thread run-queue wait | percent | 1 | 0.002 | 0.002 | 0.002 | 0.002 | 0.000023 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5118) vms_mb | MB | 2 | 13.031 | 13.031 | 13.031 | 13.031 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5138) rss_mb | MB | 1 | 7.887 | 7.887 | 7.887 | 7.887 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5138) vms_mb | MB | 1 | 12.922 | 12.922 | 12.922 | 12.922 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5181) rss_mb | MB | 1 | 5.438 | 5.438 | 5.438 | 5.438 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5181) vms_mb | MB | 1 | 11.512 | 11.512 | 11.512 | 11.512 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5243) CPU | percent | 7 | 0.426 | 0.000 | 1.987 | 0.000 | 0.030000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5243) rss_mb | MB | 8 | 10.926 | 10.926 | 10.926 | 10.926 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5243) main thread run-queue wait | percent | 7 | 0.003 | 0.000 | 0.007 | 0.000 | 0.000177 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5243) vms_mb | MB | 8 | 15.027 | 15.027 | 15.027 | 15.027 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5273) CPU | percent | 1 | 100.397 | 100.397 | 100.397 | 100.397 | 1.010000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5273) rss_mb | MB | 2 | 8.262 | 8.262 | 8.262 | 8.262 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5273) main thread run-queue wait | percent | 1 | 0.001 | 0.001 | 0.001 | 0.001 | 0.000009 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5273) vms_mb | MB | 2 | 13.031 | 13.031 | 13.031 | 13.031 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5282) rss_mb | MB | 1 | 10.926 | 10.926 | 10.926 | 10.926 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5282) vms_mb | MB | 1 | 15.027 | 15.027 | 15.027 | 15.027 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5311) CPU | percent | 1 | 99.464 | 99.464 | 99.464 | 99.464 | 1.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5311) rss_mb | MB | 2 | 8.277 | 8.277 | 8.277 | 8.277 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5311) main thread run-queue wait | percent | 1 | 0.004 | 0.004 | 0.004 | 0.004 | 0.000041 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5311) vms_mb | MB | 2 | 13.035 | 13.035 | 13.035 | 13.035 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5325) rss_mb | MB | 1 | 7.094 | 7.094 | 7.094 | 7.094 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5325) vms_mb | MB | 1 | 11.656 | 11.656 | 11.656 | 11.656 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5337) CPU | percent | 1 | 99.456 | 99.456 | 99.456 | 99.456 | 1.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5337) rss_mb | MB | 2 | 8.062 | 8.062 | 8.062 | 8.062 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5337) main thread run-queue wait | percent | 1 | 0.002 | 0.002 | 0.002 | 0.002 | 0.000023 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5337) vms_mb | MB | 2 | 13.035 | 13.035 | 13.035 | 13.035 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5396) rss_mb | MB | 1 | 22.602 | 22.602 | 22.602 | 22.602 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5396) vms_mb | MB | 1 | 215.406 | 215.406 | 215.406 | 215.406 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -m native_harness.cli (PID 5463) rss_mb | MB | 1 | 76.188 | 76.188 | 76.188 | 76.188 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -m native_harness.cli (PID 5463) vms_mb | MB | 1 | 90.477 | 90.477 | 90.477 | 90.477 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5523) rss_mb | MB | 1 | 451.164 | 451.164 | 451.164 | 451.164 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5523) vms_mb | MB | 1 | 764.121 | 764.121 | 764.121 | 764.121 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5552) CPU | percent | 58 | 194.439 | 174.023 | 206.067 | 190.747 | 113.600000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5552) rss_mb | MB | 59 | 389.398 | 109.062 | 488.672 | 488.672 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5552) main thread run-queue wait | percent | 58 | 41.875 | 29.343 | 50.712 | 43.421 | 24.464402 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5552) vms_mb | MB | 59 | 613.752 | 388.848 | 701.969 | 701.969 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5563) CPU | percent | 1 | 194.232 | 194.232 | 194.232 | 194.232 | 1.960000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5563) rss_mb | MB | 2 | 252.314 | 151.102 | 353.527 | 353.527 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5563) main thread run-queue wait | percent | 1 | 37.251 | 37.251 | 37.251 | 37.251 | 0.375897 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5563) vms_mb | MB | 2 | 468.646 | 369.117 | 568.176 | 568.176 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5573) CPU | percent | 2 | 180.860 | 174.778 | 186.942 | 186.942 | 3.640000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5573) rss_mb | MB | 3 | 196.737 | 20.324 | 353.445 | 216.441 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5573) main thread run-queue wait | percent | 2 | 36.138 | 26.094 | 46.181 | 46.181 | 0.727196 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5573) vms_mb | MB | 3 | 412.233 | 212.109 | 568.055 | 456.535 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5613) CPU | percent | 9 | 191.901 | 179.043 | 203.402 | 198.898 | 17.390000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5613) rss_mb | MB | 10 | 316.067 | 25.957 | 417.770 | 417.770 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5613) main thread run-queue wait | percent | 9 | 41.855 | 34.967 | 50.468 | 42.562 | 3.793074 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5613) vms_mb | MB | 10 | 533.182 | 218.086 | 630.438 | 630.438 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5745) rss_mb | MB | 1 | 89.586 | 89.586 | 89.586 | 89.586 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5745) vms_mb | MB | 1 | 281.020 | 281.020 | 281.020 | 281.020 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5827) rss_mb | MB | 1 | 1576.516 | 1576.516 | 1576.516 | 1576.516 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 5827) vms_mb | MB | 1 | 2709.137 | 2709.137 | 2709.137 | 2709.137 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — build_adapter.py (PID 9664) CPU | percent | 24 | 192.794 | 127.095 | 207.394 | 199.205 | 46.600000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — build_adapter.py (PID 9664) rss_mb | MB | 25 | 1265.109 | 70.508 | 1447.020 | 1199.371 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — build_adapter.py (PID 9664) main thread run-queue wait | percent | 24 | 43.480 | 9.923 | 58.054 | 53.895 | 10.510146 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — build_adapter.py (PID 9664) vms_mb | MB | 25 | 1483.284 | 264.812 | 1659.137 | 1410.719 | n/a | n/a |
| sandbox sandbox_agent_lsb-native_0000_0000 CPU | percent | 2312 | 24.316 | 0.000 | 213.175 | 0.000 | 565.749353 CPU seconds | n/a |
| sandbox sandbox_agent_lsb-native_0000_0000 cpu_psi_full_pct | percent of wall time stalled | 2312 | 2.880 | 0.000 | 50.271 | 0.000 | n/a | n/a |
| sandbox sandbox_agent_lsb-native_0000_0000 cpu_psi_some_pct | percent of wall time stalled | 2312 | 3.010 | 0.000 | 52.164 | 0.000 | n/a | n/a |
| sandbox sandbox_agent_lsb-native_0000_0000 io_psi_full_pct | percent of wall time stalled | 2312 | 0.043 | 0.000 | 46.668 | 0.000 | n/a | n/a |
| sandbox sandbox_agent_lsb-native_0000_0000 io_psi_some_pct | percent of wall time stalled | 2312 | 0.043 | 0.000 | 46.668 | 0.000 | n/a | n/a |
| sandbox sandbox_agent_lsb-native_0000_0000 io read MB/s | MB/s | 2312 | 0.028 | 0.000 | 22.065 | 0.000 | 65.394531 MB | n/a |
| sandbox sandbox_agent_lsb-native_0000_0000 io write MB/s | MB/s | 2312 | 0.001 | 0.000 | 0.762 | 0.000 | 1.578125 MB | n/a |
| sandbox sandbox_agent_lsb-native_0000_0000 memory | MB | 2313 | 251.948 | 16.629 | 1836.258 | 159.566 | n/a | n/a |
| sandbox sandbox_agent_lsb-native_0000_0000 memory_psi_full_pct | percent of wall time stalled | 2312 | 0.000 | 0.000 | 1.076 | 0.000 | n/a | n/a |
| sandbox sandbox_agent_lsb-native_0000_0000 memory_psi_some_pct | percent of wall time stalled | 2312 | 0.000 | 0.000 | 1.076 | 0.000 | n/a | n/a |
| sandbox sandbox_agent_lsb-native_0000_0000 net rx MB/s | MB/s | 2312 | 0.000 | 0.000 | 0.000 | 0.000 | 0.001236 MB | n/a |
| sandbox sandbox_agent_lsb-native_0000_0000 net tx MB/s | MB/s | 2312 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000080 MB | n/a |
| workload total CPU | percent | 2325 | 11.093 | 1.297 | 397.027 | 2.104 | 261.443576 CPU seconds | n/a |
| workload total memory | MB | 2326 | 9048.109 | 8202.105 | 10665.250 | 9988.117 | n/a | n/a |

## GPU lease metrics

_No GPU leases were recorded._
