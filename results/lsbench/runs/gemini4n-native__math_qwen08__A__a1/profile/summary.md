# agprof summary

- Duration: **3930.371 s**
- Runs: **1/1 completed**, 1 succeeded, 0 failed, 0 interrupted
- Completed throughput: **0.000 runs/s**
- LLM: **76 calls**, 76 succeeded, 0 failed, 0 interrupted, n/a reported retries, 1755.250 s total wait
- Tools: **125/125 completed**, 0 failed, 0 interrupted
- Automatic Python calls: **disabled**
- Raw resource samples: **363126** at 1.968 Hz effective (1 Hz configured)
- GPU sampling: **available** (requested)

## Run, LLM, and tool metrics

| Metric | Value |
|---|---:|
| Run latency p50 / p95 | 3913172.763 / 3913172.763 ms |
| LLM latency p50 / p95 | 16270.962 / 63128.400 ms |
| LLM TTFT p50 / p95 | 4524.837 / 11895.282 ms |
| LLM input / output tokens | 14829164 / 186817 |
| LLM output throughput | n/a tokens/s |
| LLM attempts | 76 total, 76 succeeded, 0 failed, 0 interrupted |
| Tool latency p50 / p95 | 869.353 / 93134.798 ms |

### Tool outcomes


### Coverage

Tool latency percentiles include exact intervals only; other timings are separated in JSON.
Unknown tool outcomes: 0. Missing measurements are not zero.
Resources are sampled; per-process GPU power is estimated. Telemetry is not lossless.
Telemetry errors: {}
- native: {"automatic_functions": "disabled", "llm": "host_observed", "reason": "External harness internals require cooperative events; no transcript timing inference.", "retries": "container_reported", "tools": "admission_completion_boundaries", "turns": "container_asserted"}
| Tool | Completed/started | Succeeded | Failed | Interrupted | p50 latency | p95 latency |
|---|---:|---:|---:|---:|---:|---:|
| attribution | 4/4 | 4 | 0 | 0 | 2587.547 ms | 4977.197 ms |
| bash | 64/64 | 64 | 0 | 0 | 87.247 ms | 5419.831 ms |
| commit_adapter | 1/1 | 1 | 0 | 0 | 326.695 ms | 326.695 ms |
| generate | 14/14 | 14 | 0 | 0 | 82037.794 ms | 293772.651 ms |
| inspect | 2/2 | 2 | 0 | 0 | 1144.264 ms | 1176.523 ms |
| inspect_module_inputs | 4/4 | 4 | 0 | 0 | 1537.810 ms | 1985.382 ms |
| logit_lens | 5/5 | 5 | 0 | 0 | 1326.417 ms | 16173.058 ms |
| read | 5/5 | 5 | 0 | 0 | 0.550 ms | 0.921 ms |
| submit_output | 1/1 | 1 | 0 | 0 | 235.097 ms | 235.097 ms |
| submitted_output | 1/1 | 1 | 0 | 0 | 243.102 ms | 243.102 ms |
| token_stats | 4/4 | 4 | 0 | 0 | 16410.497 ms | 179742.399 ms |
| top_activations | 14/14 | 14 | 0 | 0 | 15378.538 ms | 15580.306 ms |
| trace | 6/6 | 6 | 0 | 0 | 1816.906 ms | 3347.538 ms |

## Workload aggregate

| CPU avg | CPU peak | CPU time | Memory avg | Memory peak | Disk read | Disk write |
|---:|---:|---:|---:|---:|---:|---:|
| 33.774% | 299.523% | 1330.522 s | 8991.581 MB | 10473.117 MB | n/a MB | n/a MB |

## Per-process metrics

| Process | PID | Sandbox | Samples | CPU avg | CPU peak | CPU time | RSS avg | RSS peak | VMS avg | VMS peak | Disk read | Disk write |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| VLLM::EngineCor | 2923 |  | 3899 | 11.942% | 53.549% | 469.980 s | 2332.001 MB | 2332.484 MB | 21243.448 MB | 21243.910 MB | 0.132812 MB | 0.023438 MB |
| docker | 3033 |  | 1 | n/a% | n/a% | n/a s | 29.555 MB | 29.555 MB | 1843.520 MB | 1843.520 MB | n/a MB | n/a MB |
| lsb_grid_worker | 2874 |  | 3899 | 0.000% | 0.000% | 0.000 s | 3.414 MB | 3.414 MB | 7.570 MB | 7.570 MB | 0.000000 MB | 0.000000 MB |
| python | 2922 |  | 3899 | 0.000% | 0.000% | 0.000 s | 12.214 MB | 12.227 MB | 19.605 MB | 19.605 MB | 0.000000 MB | 0.000000 MB |
| docker-buildx | 3042 |  | 1 | n/a% | n/a% | n/a s | 37.254 MB | 37.254 MB | 1298.477 MB | 1298.477 MB | n/a MB | n/a MB |
| vllm | 2888 |  | 3899 | 1.079% | 4.972% | 42.480 s | 1791.768 MB | 1792.746 MB | 11058.205 MB | 11061.594 MB | 0.007812 MB | 0.246094 MB |
| python | 2883 |  | 3899 | 20.744% | 299.908% | 817.640 s | 3036.541 MB | 4507.359 MB | 16333.834 MB | 20622.496 MB | 172.410156 MB | 786.851562 MB |
| tail | 3176 | sandbox_agent_lsb-native_0000_0000 | 3880 | 0.003% | 0.995% | 0.100 s | 1.305 MB | 1.305 MB | 2.883 MB | 2.883 MB | n/a MB | n/a MB |
| python3 | 3273 | sandbox_agent_lsb-native_0000_0000 | 3 | 55.185% | 63.634% | 1.110 s | 40.272 MB | 67.863 MB | 47.579 MB | 76.793 MB | n/a MB | n/a MB |
| bash | 3267 | sandbox_agent_lsb-native_0000_0000 | 3880 | 2.561% | 90.175% | 100.120 s | 106.461 MB | 119.004 MB | 971.067 MB | 974.215 MB | n/a MB | n/a MB |
| docker-init | 3142 | sandbox_agent_lsb-native_0000_0000 | 3880 | 0.003% | 0.996% | 0.100 s | 0.551 MB | 0.551 MB | 1.039 MB | 1.039 MB | n/a MB | n/a MB |
| python3 | 3285 | sandbox_agent_lsb-native_0000_0000 | 3852 | 0.113% | 34.741% | 4.390 s | 74.339 MB | 79.832 MB | 88.987 MB | 95.465 MB | n/a MB | n/a MB |
| python3 | 3354 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 21.867 MB | 21.867 MB | 214.535 MB | 214.535 MB | n/a MB | n/a MB |
| bash | 3353 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 3.027 MB | 3.027 MB | 4.215 MB | 4.215 MB | n/a MB | n/a MB |
| python3 | 3612 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 5.840 MB | 5.840 MB | 11.656 MB | 11.656 MB | n/a MB | n/a MB |
| bash | 3611 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.738 MB | 2.738 MB | 4.215 MB | 4.215 MB | n/a MB | n/a MB |
| bash | 3635 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.832 MB | 2.832 MB | 4.215 MB | 4.215 MB | n/a MB | n/a MB |
| python3 | 3636 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 240.074 MB | 240.074 MB | 748.922 MB | 748.922 MB | n/a MB | n/a MB |
| bash | 3822 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.988 MB | 2.988 MB | 4.215 MB | 4.215 MB | n/a MB | n/a MB |
| python3 | 3823 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 9.328 MB | 9.328 MB | 13.238 MB | 13.238 MB | n/a MB | n/a MB |
| python3 | 3832 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 7.578 MB | 7.578 MB | 11.918 MB | 11.918 MB | n/a MB | n/a MB |
| bash | 3831 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 3.004 MB | 3.004 MB | 4.215 MB | 4.215 MB | n/a MB | n/a MB |
| python3 | 3858 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 1365.895 MB | 1365.895 MB | 1670.988 MB | 1670.988 MB | n/a MB | n/a MB |
| bash | 3857 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.910 MB | 2.910 MB | 4.215 MB | 4.215 MB | n/a MB | n/a MB |
| python3 | 3883 | sandbox_agent_lsb-native_0000_0000 | 9 | 197.688% | 200.151% | 15.930 s | 83.007 MB | 104.680 MB | 299.238 MB | 323.902 MB | n/a MB | n/a MB |
| bash | 3882 | sandbox_agent_lsb-native_0000_0000 | 9 | 0.000% | 0.000% | 0.000 s | 2.715 MB | 2.715 MB | 4.215 MB | 4.215 MB | n/a MB | n/a MB |
| python3 | 4328 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 2072.984 MB | 2072.984 MB | 2640.957 MB | 2640.957 MB | n/a MB | n/a MB |
| bash | 4327 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.914 MB | 2.914 MB | 4.215 MB | 4.215 MB | n/a MB | n/a MB |
| bash | 4340 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.871 MB | 2.871 MB | 4.215 MB | 4.215 MB | n/a MB | n/a MB |
| python3 | 4341 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 1047.336 MB | 1047.336 MB | 1239.180 MB | 1239.180 MB | n/a MB | n/a MB |
| python3 | 4425 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 1.531 MB | 1.531 MB | 9.512 MB | 9.512 MB | n/a MB | n/a MB |
| bash | 4424 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.965 MB | 2.965 MB | 4.215 MB | 4.215 MB | n/a MB | n/a MB |
| python3 | 5071 | sandbox_agent_lsb-native_0000_0000 | 2 | 121.091% | 121.091% | 1.220 s | 533.498 MB | 1052.816 MB | 741.723 MB | 1275.996 MB | n/a MB | n/a MB |
| bash | 5070 | sandbox_agent_lsb-native_0000_0000 | 2 | 0.000% | 0.000% | 0.000 s | 2.922 MB | 2.922 MB | 4.215 MB | 4.215 MB | n/a MB | n/a MB |
| bash | 5098 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.961 MB | 2.961 MB | 4.215 MB | 4.215 MB | n/a MB | n/a MB |
| python3 | 5099 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 8.828 MB | 8.828 MB | 13.242 MB | 13.242 MB | n/a MB | n/a MB |
| bash | 5152 | sandbox_agent_lsb-native_0000_0000 | 2 | 0.000% | 0.000% | 0.000 s | 2.949 MB | 2.949 MB | 4.215 MB | 4.215 MB | n/a MB | n/a MB |
| python3 | 5153 | sandbox_agent_lsb-native_0000_0000 | 2 | 123.282% | 123.282% | 1.240 s | 548.529 MB | 1077.301 MB | 755.266 MB | 1298.754 MB | n/a MB | n/a MB |
| python3 | 5176 | sandbox_agent_lsb-native_0000_0000 | 13 | 194.616% | 207.594% | 23.550 s | 427.368 MB | 522.969 MB | 644.300 MB | 735.332 MB | n/a MB | n/a MB |
| bash | 5175 | sandbox_agent_lsb-native_0000_0000 | 13 | 0.000% | 0.000% | 0.000 s | 2.883 MB | 2.883 MB | 4.215 MB | 4.215 MB | n/a MB | n/a MB |
| python3 | 5189 | sandbox_agent_lsb-native_0000_0000 | 2 | 191.807% | 191.807% | 1.930 s | 434.004 MB | 448.969 MB | 689.434 MB | 690.961 MB | n/a MB | n/a MB |
| bash | 5188 | sandbox_agent_lsb-native_0000_0000 | 2 | 0.000% | 0.000% | 0.000 s | 2.824 MB | 2.824 MB | 4.215 MB | 4.215 MB | n/a MB | n/a MB |
| bash | 5262 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.871 MB | 2.871 MB | 4.215 MB | 4.215 MB | n/a MB | n/a MB |
| python3 | 5263 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 27.039 MB | 27.039 MB | 218.258 MB | 218.258 MB | n/a MB | n/a MB |
| python3 | 5285 | sandbox_agent_lsb-native_0000_0000 | 2 | 132.921% | 132.921% | 1.340 s | 3018.527 MB | 3985.492 MB | 3667.562 MB | 4209.152 MB | n/a MB | n/a MB |
| bash | 5284 | sandbox_agent_lsb-native_0000_0000 | 2 | 0.000% | 0.000% | 0.000 s | 2.797 MB | 2.797 MB | 4.215 MB | 4.215 MB | n/a MB | n/a MB |
| python3 | 5314 | sandbox_agent_lsb-native_0000_0000 | 95 | 197.393% | 203.416% | 187.120 s | 2507.495 MB | 2579.832 MB | 2719.610 MB | 2792.965 MB | n/a MB | n/a MB |
| bash | 5313 | sandbox_agent_lsb-native_0000_0000 | 95 | 0.000% | 0.000% | 0.000 s | 3.051 MB | 3.051 MB | 4.355 MB | 4.355 MB | n/a MB | n/a MB |
| python3 | 5335 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 16.762 MB | 16.762 MB | 209.605 MB | 209.605 MB | n/a MB | n/a MB |
| bash | 5334 | sandbox_agent_lsb-native_0000_0000 | 1 | n/a% | n/a% | n/a s | 2.695 MB | 2.695 MB | 4.215 MB | 4.215 MB | n/a MB | n/a MB |
| bash | 5345 | sandbox_agent_lsb-native_0000_0000 | 6 | 0.000% | 0.000% | 0.000 s | 2.926 MB | 2.926 MB | 4.219 MB | 4.219 MB | n/a MB | n/a MB |
| python3 | 5346 | sandbox_agent_lsb-native_0000_0000 | 6 | 177.775% | 202.086% | 8.970 s | 1985.415 MB | 2479.336 MB | 2191.159 MB | 2691.828 MB | n/a MB | n/a MB |
| docker | 5393 |  | 22 | 0.000% | 0.000% | 0.000 s | 30.301 MB | 30.301 MB | 1843.520 MB | 1843.520 MB | 0.000000 MB | 0.000000 MB |
| docker | 5462 |  | 1 | n/a% | n/a% | n/a s | 30.309 MB | 30.309 MB | 1771.508 MB | 1771.508 MB | n/a MB | n/a MB |

## GPU metrics

| GPU | Util avg | Util peak | VRAM avg | VRAM peak | Power avg | Power peak | Energy |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 43.412% | 100.000% | 12138.160 MB | 14986.000 MB | 50.081 W | 78.035 W | 196979.377 J |

## Sandbox metrics

| Sandbox | CPU avg | CPU peak | CPU time | Memory avg | Memory peak | Disk read | Disk write | Net receive | Net transmit |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| sandbox_agent_lsb-native_0000_0000 | 9.473% | 205.975% | 370.498 s | 294.459 MB | 4197.680 MB | 65.437500 MB | 1.597656 MB | 0.001471 MB | 0.000080 MB |

## Incomplete spans

| Label | Thread | Elapsed at stop (s) | Outcome |
|---|---:|---:|---|
| orchestrator:scheduler | 3031 | 3930.304 | interrupted |

## Span metrics

| Label | Completed/started | Failed | Interrupted | Wall (s) | CPU (s) | Blocked (s) | Disk read (MB) | Mean (ms) | p50 (ms) | p95 (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| run:write_lora_adapter | 1/1 | 0 | 0 | 3913.173 | n/a | n/a | 65.438 | 3913172.763 | 3913172.763 | 3913172.763 |
| engine:execute | 1/1 | 0 | 0 | 3913.171 | 4.135 | 3908.977 | 65.438 | 3913171.110 | 3913171.110 | 3913171.110 |
| harness:attempt_rpc | 1/1 | 0 | 0 | 3883.699 | 0.003 | 3883.696 | 25.900 | 3883698.664 | 3883698.664 | 3883698.664 |
| turn | 76/76 | 0 | 0 | 3881.051 | n/a | n/a | 23.809 | 51066.464 | 25003.322 | 182746.989 |
| llm:attempt | 76/76 | 0 | 0 | 1755.250 | 4.849 | 1750.397 | 10.731 | 23095.399 | 16270.962 | 63128.400 |
| tool:generate | 14/14 | 0 | 0 | 1458.331 | n/a | n/a | 0.008 | 104166.488 | 82037.794 | 293772.651 |
| tool:token_stats | 4/4 | 0 | 0 | 241.881 | n/a | n/a | 0.011 | 60470.202 | 16410.497 | 179742.399 |
| tool:top_activations | 14/14 | 0 | 0 | 215.204 | n/a | n/a | 0.000 | 15371.708 | 15378.538 | 15580.306 |
| tool:bash | 64/64 | 0 | 0 | 143.631 | n/a | n/a | 11.273 | 2244.228 | 87.247 | 5419.831 |
| process:bash | 64/64 | 4 | 0 | 143.015 | n/a | n/a | 11.075 | 2234.616 | 78.324 | 5407.602 |
| tool:logit_lens | 5/5 | 0 | 0 | 24.594 | n/a | n/a | 0.000 | 4918.844 | 1326.417 | 16173.058 |
| run:container_call | 13/13 | 0 | 0 | 23.832 | 0.002 | 23.829 | 0.000 | 1833.222 | 38.792 | 9416.846 |
| teardown:commit | 1/1 | 0 | 0 | 23.159 | 0.004 | 23.155 | 0.000 | 23159.003 | 23159.003 | 23159.003 |
| sandbox:commit | 1/1 | 0 | 0 | 22.959 | 0.003 | 22.956 | 0.000 | 22958.570 | 22958.570 | 22958.570 |
| checkpoint.total | 1/1 | 0 | 0 | 22.958 | 0.002 | 22.956 | 0.000 | 22958.419 | 22958.419 | 22958.419 |
| checkpoint.fs_snapshot | 1/1 | 0 | 0 | 22.958 | 0.002 | 22.956 | 0.000 | 22958.200 | 22958.200 | 22958.200 |
| tool:trace | 6/6 | 0 | 0 | 12.213 | n/a | n/a | 0.000 | 2035.517 | 1816.906 | 3347.538 |
| tool:attribution | 4/4 | 0 | 0 | 10.528 | n/a | n/a | 0.065 | 2631.982 | 2587.547 | 4977.197 |
| tool:inspect_module_inputs | 4/4 | 0 | 0 | 6.000 | n/a | n/a | 0.000 | 1499.924 | 1537.810 | 1985.382 |
| syscall:sendto | 2463/2463 | 0 | 0 | 5.825 | n/a | n/a | 0.888 | 2.365 | 2.063 | 4.353 |
| sandbox:ensure_daemon | 1/1 | 0 | 0 | 4.879 | 1.108 | 3.770 | 39.481 | 4878.896 | 4878.896 | 4878.896 |
| runtime.harness_start | 1/1 | 0 | 0 | 4.879 | 1.108 | 3.770 | 39.481 | 4878.598 | 4878.598 | 4878.598 |
| tool:inspect | 2/2 | 0 | 0 | 2.289 | n/a | n/a | 0.000 | 1144.264 | 1144.264 | 1176.523 |
| syscall:connect | 661/661 | 0 | 0 | 1.577 | n/a | n/a | 0.269 | 2.386 | 2.019 | 4.715 |
| sandbox:create | 1/1 | 0 | 0 | 1.090 | 0.244 | 0.846 | 0.000 | 1090.067 | 1090.067 | 1090.067 |
| run:detect | 1/1 | 0 | 0 | 0.787 | 0.001 | 0.787 | 0.000 | 787.491 | 787.491 | 787.491 |
| sandbox:start | 1/1 | 0 | 0 | 0.605 | 0.002 | 0.603 | 0.000 | 605.166 | 605.166 | 605.166 |
| runtime.container_create | 1/1 | 0 | 0 | 0.605 | 0.002 | 0.603 | 0.000 | 605.023 | 605.023 | 605.023 |
| tool:commit_adapter | 1/1 | 0 | 0 | 0.327 | n/a | n/a | 0.000 | 326.695 | 326.695 | 326.695 |
| syscall:execve | 195/195 | 0 | 0 | 0.287 | n/a | n/a | 0.105 | 1.470 | 1.147 | 3.101 |
| tool:submitted_output | 1/1 | 0 | 0 | 0.243 | n/a | n/a | 0.000 | 243.102 | 243.102 | 243.102 |
| tool:submit_output | 1/1 | 0 | 0 | 0.235 | n/a | n/a | 0.000 | 235.097 | 235.097 | 235.097 |
| sandbox:stop | 1/1 | 0 | 0 | 0.200 | 0.001 | 0.199 | 0.000 | 200.179 | 200.179 | 200.179 |
| agency:services_close | 1/1 | 0 | 0 | 0.118 | 0.001 | 0.117 | 0.005 | 117.729 | 117.729 | 117.729 |
| agency:services_start | 1/1 | 0 | 0 | 0.108 | 0.044 | 0.063 | 0.000 | 107.523 | 107.523 | 107.523 |
| agent:create | 1/1 | 0 | 0 | 0.051 | 0.009 | 0.042 | 0.000 | 50.584 | 50.584 | 50.584 |
| agency:decode_harness_result | 1/1 | 0 | 0 | 0.004 | 0.004 | 0.000 | 0.001 | 3.582 | 3.582 | 3.582 |
| tool:read | 5/5 | 0 | 0 | 0.003 | n/a | n/a | 0.000 | 0.530 | 0.550 | 0.921 |
| sync:submission | 1/1 | 0 | 0 | 0.001 | 0.000 | 0.001 | 0.000 | 1.287 | 1.287 | 1.287 |
| sync:container | 13/13 | 0 | 0 | 0.001 | 0.001 | 0.000 | 0.000 | 0.073 | 0.075 | 0.110 |
| sync:scheduler_queue | 1/1 | 0 | 0 | 0.000 | n/a | n/a | 0.000 | 0.171 | 0.171 | 0.171 |
| resolve | 1/1 | 0 | 0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.066 | 0.066 | 0.066 |
| orchestrator:scheduler | 0/1 | 0 | 1 | 0.000 | n/a | n/a | n/a | n/a | n/a | n/a |

## Resource metrics

| Metric | Unit | Samples | Mean | Min | Max | Last | Total | Energy |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| dockerd CPU | percent | 3897 | 0.259 | 0.026 | 53.402 | 0.030 | 10.148322 CPU seconds | n/a |
| GPU 0 memory | MB | 3899 | 12138.160 | 11670.000 | 14986.000 | 11994.000 | n/a | n/a |
| GPU 0 power | W | 3899 | 50.081 | 29.532 | 78.035 | 30.833 | n/a | 196979.377 J |
| GPU 0 proc / 2883-18642 / sandbox / ~ / device / GPU-8091f1f0-5e9e-a274-abae-5b51758a0a59 memory | MB | 3899 | 3432.802 | 3118.000 | 6306.000 | 3186.000 | n/a | n/a |
| GPU 0 proc / 2883-18642 / sandbox / ~ / device / GPU-8091f1f0-5e9e-a274-abae-5b51758a0a59 estimated power | W | 1714 | 14.024 | 0.000 | 76.458 | 0.000 | n/a | n/a |
| GPU 0 proc / 2883-18642 / sandbox / ~ / device / GPU-8091f1f0-5e9e-a274-abae-5b51758a0a59 utilization | percent | 1714 | 14.417 | 0.000 | 99.000 | 0.000 | n/a | n/a |
| GPU 0 proc / 2923-22514 / sandbox / ~ / device / GPU-8091f1f0-5e9e-a274-abae-5b51758a0a59 memory | MB | 3899 | 8223.358 | 8070.000 | 8326.000 | 8326.000 | n/a | n/a |
| GPU 0 proc / 2923-22514 / sandbox / ~ / device / GPU-8091f1f0-5e9e-a274-abae-5b51758a0a59 estimated power | W | 2122 | 47.545 | 0.000 | 72.606 | 0.000 | n/a | n/a |
| GPU 0 proc / 2923-22514 / sandbox / ~ / device / GPU-8091f1f0-5e9e-a274-abae-5b51758a0a59 utilization | percent | 2122 | 65.870 | 0.000 | 100.000 | 0.000 | n/a | n/a |
| GPU 0 processes memory | MB | 3899 | 11656.160 | 11188.000 | 14504.000 | 11512.000 | n/a | n/a |
| GPU 0 utilization | percent | 3899 | 43.412 | 0.000 | 100.000 | 0.000 | n/a | n/a |
| host cpu_count | CPUs | 3899 | 4.000 | 4.000 | 4.000 | 4.000 | n/a | n/a |
| host cpu_psi_some_pct | percent of wall time stalled | 3898 | 2.028 | 0.009 | 52.453 | 0.224 | n/a | n/a |
| host cpu_util_pct | percent of all host CPUs | 3898 | 11.027 | 0.000 | 76.794 | 0.500 | n/a | n/a |
| host disk_read_mb_s | MB/s | 3898 | 0.522 | 0.000 | 193.758 | 0.000 | n/a | n/a |
| host disk_write_mb_s | MB/s | 3898 | 0.333 | 0.000 | 149.042 | 0.000 | n/a | n/a |
| host io_psi_full_pct | percent of wall time stalled | 3898 | 0.247 | 0.000 | 49.603 | 0.000 | n/a | n/a |
| host io_psi_some_pct | percent of wall time stalled | 3898 | 0.250 | 0.000 | 49.795 | 0.000 | n/a | n/a |
| host mem_total_mb | MB | 3899 | 15363.539 | 15363.539 | 15363.539 | 15363.539 | n/a | n/a |
| host mem_used_mb | MB | 3899 | 7243.252 | 6518.176 | 11409.059 | 7516.734 | n/a | n/a |
| host memory_psi_full_pct | percent of wall time stalled | 3898 | 0.004 | 0.000 | 16.021 | 0.000 | n/a | n/a |
| host memory_psi_some_pct | percent of wall time stalled | 3898 | 0.004 | 0.000 | 16.034 | 0.000 | n/a | n/a |
| host net_rx_mb_s | MB/s | 3898 | 0.019 | 0.000 | 50.623 | 0.000 | n/a | n/a |
| host net_tx_mb_s | MB/s | 3898 | 0.018 | 0.000 | 1.967 | 0.000 | n/a | n/a |
| bash lsb_grid_worker.sh (PID 2874) CPU | percent | 3898 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| bash lsb_grid_worker.sh (PID 2874) io read MB/s | MB/s | 3898 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| bash lsb_grid_worker.sh (PID 2874) io write MB/s | MB/s | 3898 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| bash lsb_grid_worker.sh (PID 2874) rss_mb | MB | 3899 | 3.414 | 3.414 | 3.414 | 3.414 | n/a | n/a |
| bash lsb_grid_worker.sh (PID 2874) main thread run-queue wait | percent | 3898 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| bash lsb_grid_worker.sh (PID 2874) vms_mb | MB | 3899 | 7.570 | 7.570 | 7.570 | 7.570 | n/a | n/a |
| Agency harness — python -m lsbench (PID 2883) CPU | percent | 3898 | 20.744 | 0.000 | 299.908 | 0.996 | 817.640000 CPU seconds | n/a |
| Agency harness — python -m lsbench (PID 2883) io read MB/s | MB/s | 3898 | 0.044 | 0.000 | 93.656 | 0.000 | 172.410156 MB | n/a |
| Agency harness — python -m lsbench (PID 2883) io write MB/s | MB/s | 3898 | 0.200 | 0.015 | 124.011 | 0.023 | 786.851562 MB | n/a |
| Agency harness — python -m lsbench (PID 2883) rss_mb | MB | 3899 | 3036.541 | 2356.883 | 4507.359 | 3533.785 | n/a | n/a |
| Agency harness — python -m lsbench (PID 2883) main thread run-queue wait | percent | 3898 | 0.000 | 0.000 | 0.504 | 0.000 | 0.010316 run-queue seconds | n/a |
| Agency harness — python -m lsbench (PID 2883) vms_mb | MB | 3899 | 16333.834 | 13839.832 | 20622.496 | 16302.926 | n/a | n/a |
| Python — vllm (PID 2888) CPU | percent | 3898 | 1.079 | 0.000 | 4.972 | 0.000 | 42.480000 CPU seconds | n/a |
| Python — vllm (PID 2888) io read MB/s | MB/s | 3898 | 0.000 | 0.000 | 0.004 | 0.000 | 0.007812 MB | n/a |
| Python — vllm (PID 2888) io write MB/s | MB/s | 3898 | 0.000 | 0.000 | 0.008 | 0.000 | 0.246094 MB | n/a |
| Python — vllm (PID 2888) rss_mb | MB | 3899 | 1791.768 | 1786.621 | 1792.746 | 1791.750 | n/a | n/a |
| Python — vllm (PID 2888) main thread run-queue wait | percent | 3898 | 0.008 | 0.000 | 0.475 | 0.001 | 0.313397 run-queue seconds | n/a |
| Python — vllm (PID 2888) vms_mb | MB | 3899 | 11058.205 | 10983.574 | 11061.594 | 11059.594 | n/a | n/a |
| Python — python -c (PID 2922) CPU | percent | 3898 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| Python — python -c (PID 2922) io read MB/s | MB/s | 3898 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| Python — python -c (PID 2922) io write MB/s | MB/s | 3898 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| Python — python -c (PID 2922) rss_mb | MB | 3899 | 12.214 | 12.094 | 12.227 | 12.094 | n/a | n/a |
| Python — python -c (PID 2922) main thread run-queue wait | percent | 3898 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| Python — python -c (PID 2922) vms_mb | MB | 3899 | 19.605 | 19.605 | 19.605 | 19.605 | n/a | n/a |
| VLLM::EngineCore (PID 2923) CPU | percent | 3898 | 11.942 | 0.000 | 53.549 | 1.992 | 469.980000 CPU seconds | n/a |
| VLLM::EngineCore (PID 2923) io read MB/s | MB/s | 3898 | 0.000 | 0.000 | 0.132 | 0.000 | 0.132812 MB | n/a |
| VLLM::EngineCore (PID 2923) io write MB/s | MB/s | 3898 | 0.000 | 0.000 | 0.004 | 0.000 | 0.023438 MB | n/a |
| VLLM::EngineCore (PID 2923) rss_mb | MB | 3899 | 2332.001 | 2323.707 | 2332.484 | 2332.098 | n/a | n/a |
| VLLM::EngineCore (PID 2923) main thread run-queue wait | percent | 3898 | 0.002 | 0.000 | 0.163 | 0.000 | 0.095014 run-queue seconds | n/a |
| VLLM::EngineCore (PID 2923) vms_mb | MB | 3899 | 21243.448 | 21235.145 | 21243.910 | 21243.895 | n/a | n/a |
| docker info (PID 3033) rss_mb | MB | 1 | 29.555 | 29.555 | 29.555 | 29.555 | n/a | n/a |
| docker info (PID 3033) vms_mb | MB | 1 | 1843.520 | 1843.520 | 1843.520 | 1843.520 | n/a | n/a |
| docker-buildx (PID 3042) rss_mb | MB | 1 | 37.254 | 37.254 | 37.254 | 37.254 | n/a | n/a |
| docker-buildx (PID 3042) vms_mb | MB | 1 | 1298.477 | 1298.477 | 1298.477 | 1298.477 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — docker-init (PID 3142) CPU | percent | 3879 | 0.003 | 0.000 | 0.996 | 0.000 | 0.100000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — docker-init (PID 3142) rss_mb | MB | 3880 | 0.551 | 0.551 | 0.551 | 0.551 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — docker-init (PID 3142) main thread run-queue wait | percent | 3879 | 0.004 | 0.000 | 4.837 | 0.000 | 0.157276 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — docker-init (PID 3142) vms_mb | MB | 3880 | 1.039 | 1.039 | 1.039 | 1.039 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — tail (PID 3176) CPU | percent | 3879 | 0.003 | 0.000 | 0.995 | 0.000 | 0.100000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — tail (PID 3176) rss_mb | MB | 3880 | 1.305 | 1.305 | 1.305 | 1.305 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — tail (PID 3176) main thread run-queue wait | percent | 3879 | 0.002 | 0.000 | 4.979 | 0.000 | 0.075246 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — tail (PID 3176) vms_mb | MB | 3880 | 2.883 | 2.883 | 2.883 | 2.883 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3267) CPU | percent | 3879 | 2.561 | 0.000 | 90.175 | 0.000 | 100.120000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3267) rss_mb | MB | 3880 | 106.461 | 2.852 | 119.004 | 118.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3267) main thread run-queue wait | percent | 3879 | 0.000 | 0.000 | 0.004 | 0.000 | 0.000092 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3267) vms_mb | MB | 3880 | 971.067 | 4.258 | 974.215 | 974.168 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 3273) CPU | percent | 2 | 55.185 | 46.736 | 63.634 | 63.634 | 1.110000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 3273) rss_mb | MB | 3 | 40.272 | 7.340 | 67.863 | 67.863 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 3273) main thread run-queue wait | percent | 2 | 0.031 | 0.031 | 0.032 | 0.031 | 0.000631 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -c (PID 3273) vms_mb | MB | 3 | 47.579 | 11.809 | 76.793 | 76.793 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -m native_harness.cli (PID 3285) CPU | percent | 3851 | 0.113 | 0.000 | 34.741 | 0.000 | 4.390000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -m native_harness.cli (PID 3285) rss_mb | MB | 3852 | 74.339 | 46.859 | 79.832 | 78.105 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -m native_harness.cli (PID 3285) main thread run-queue wait | percent | 3851 | 0.008 | 0.000 | 5.032 | 0.000 | 0.304155 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python -m native_harness.cli (PID 3285) vms_mb | MB | 3852 | 88.987 | 55.473 | 95.465 | 92.934 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3353) rss_mb | MB | 1 | 3.027 | 3.027 | 3.027 | 3.027 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3353) vms_mb | MB | 1 | 4.215 | 4.215 | 4.215 | 4.215 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3354) rss_mb | MB | 1 | 21.867 | 21.867 | 21.867 | 21.867 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3354) vms_mb | MB | 1 | 214.535 | 214.535 | 214.535 | 214.535 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3611) rss_mb | MB | 1 | 2.738 | 2.738 | 2.738 | 2.738 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3611) vms_mb | MB | 1 | 4.215 | 4.215 | 4.215 | 4.215 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3612) rss_mb | MB | 1 | 5.840 | 5.840 | 5.840 | 5.840 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3612) vms_mb | MB | 1 | 11.656 | 11.656 | 11.656 | 11.656 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3635) rss_mb | MB | 1 | 2.832 | 2.832 | 2.832 | 2.832 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3635) vms_mb | MB | 1 | 4.215 | 4.215 | 4.215 | 4.215 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3636) rss_mb | MB | 1 | 240.074 | 240.074 | 240.074 | 240.074 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3636) vms_mb | MB | 1 | 748.922 | 748.922 | 748.922 | 748.922 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3822) rss_mb | MB | 1 | 2.988 | 2.988 | 2.988 | 2.988 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3822) vms_mb | MB | 1 | 4.215 | 4.215 | 4.215 | 4.215 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3823) rss_mb | MB | 1 | 9.328 | 9.328 | 9.328 | 9.328 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3823) vms_mb | MB | 1 | 13.238 | 13.238 | 13.238 | 13.238 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3831) rss_mb | MB | 1 | 3.004 | 3.004 | 3.004 | 3.004 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3831) vms_mb | MB | 1 | 4.215 | 4.215 | 4.215 | 4.215 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3832) rss_mb | MB | 1 | 7.578 | 7.578 | 7.578 | 7.578 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3832) vms_mb | MB | 1 | 11.918 | 11.918 | 11.918 | 11.918 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3857) rss_mb | MB | 1 | 2.910 | 2.910 | 2.910 | 2.910 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3857) vms_mb | MB | 1 | 4.215 | 4.215 | 4.215 | 4.215 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3858) rss_mb | MB | 1 | 1365.895 | 1365.895 | 1365.895 | 1365.895 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3858) vms_mb | MB | 1 | 1670.988 | 1670.988 | 1670.988 | 1670.988 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3882) CPU | percent | 8 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3882) rss_mb | MB | 9 | 2.715 | 2.715 | 2.715 | 2.715 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3882) main thread run-queue wait | percent | 8 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 3882) vms_mb | MB | 9 | 4.215 | 4.215 | 4.215 | 4.215 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3883) CPU | percent | 8 | 197.688 | 194.976 | 200.151 | 194.976 | 15.930000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3883) rss_mb | MB | 9 | 83.007 | 21.785 | 104.680 | 104.680 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3883) main thread run-queue wait | percent | 8 | 50.790 | 45.767 | 53.661 | 53.213 | 4.092542 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 3883) vms_mb | MB | 9 | 299.238 | 213.922 | 323.902 | 323.902 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 4327) rss_mb | MB | 1 | 2.914 | 2.914 | 2.914 | 2.914 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 4327) vms_mb | MB | 1 | 4.215 | 4.215 | 4.215 | 4.215 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 4328) rss_mb | MB | 1 | 2072.984 | 2072.984 | 2072.984 | 2072.984 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 4328) vms_mb | MB | 1 | 2640.957 | 2640.957 | 2640.957 | 2640.957 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 4340) rss_mb | MB | 1 | 2.871 | 2.871 | 2.871 | 2.871 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 4340) vms_mb | MB | 1 | 4.215 | 4.215 | 4.215 | 4.215 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 4341) rss_mb | MB | 1 | 1047.336 | 1047.336 | 1047.336 | 1047.336 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 4341) vms_mb | MB | 1 | 1239.180 | 1239.180 | 1239.180 | 1239.180 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 4424) rss_mb | MB | 1 | 2.965 | 2.965 | 2.965 | 2.965 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 4424) vms_mb | MB | 1 | 4.215 | 4.215 | 4.215 | 4.215 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 4425) rss_mb | MB | 1 | 1.531 | 1.531 | 1.531 | 1.531 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 4425) vms_mb | MB | 1 | 9.512 | 9.512 | 9.512 | 9.512 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 5070) CPU | percent | 1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 5070) rss_mb | MB | 2 | 2.922 | 2.922 | 2.922 | 2.922 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 5070) main thread run-queue wait | percent | 1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 5070) vms_mb | MB | 2 | 4.215 | 4.215 | 4.215 | 4.215 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 5071) CPU | percent | 1 | 121.091 | 121.091 | 121.091 | 121.091 | 1.220000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 5071) rss_mb | MB | 2 | 533.498 | 14.180 | 1052.816 | 1052.816 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 5071) main thread run-queue wait | percent | 1 | 10.421 | 10.421 | 10.421 | 10.421 | 0.104988 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 5071) vms_mb | MB | 2 | 741.723 | 207.449 | 1275.996 | 1275.996 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 5098) rss_mb | MB | 1 | 2.961 | 2.961 | 2.961 | 2.961 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 5098) vms_mb | MB | 1 | 4.215 | 4.215 | 4.215 | 4.215 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 5099) rss_mb | MB | 1 | 8.828 | 8.828 | 8.828 | 8.828 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 5099) vms_mb | MB | 1 | 13.242 | 13.242 | 13.242 | 13.242 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 5152) CPU | percent | 1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 5152) rss_mb | MB | 2 | 2.949 | 2.949 | 2.949 | 2.949 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 5152) main thread run-queue wait | percent | 1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 5152) vms_mb | MB | 2 | 4.215 | 4.215 | 4.215 | 4.215 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 5153) CPU | percent | 1 | 123.282 | 123.282 | 123.282 | 123.282 | 1.240000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 5153) rss_mb | MB | 2 | 548.529 | 19.758 | 1077.301 | 1077.301 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 5153) main thread run-queue wait | percent | 1 | 17.924 | 17.924 | 17.924 | 17.924 | 0.180286 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 5153) vms_mb | MB | 2 | 755.266 | 211.777 | 1298.754 | 1298.754 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 5175) CPU | percent | 12 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 5175) rss_mb | MB | 13 | 2.883 | 2.883 | 2.883 | 2.883 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 5175) main thread run-queue wait | percent | 12 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 5175) vms_mb | MB | 13 | 4.215 | 4.215 | 4.215 | 4.215 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 5176) CPU | percent | 12 | 194.616 | 170.651 | 207.594 | 198.973 | 23.550000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 5176) rss_mb | MB | 13 | 427.368 | 20.391 | 522.969 | 303.250 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 5176) main thread run-queue wait | percent | 12 | 41.293 | 28.682 | 47.146 | 42.546 | 4.995532 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 5176) vms_mb | MB | 13 | 644.300 | 212.180 | 735.332 | 515.246 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 5188) CPU | percent | 1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 5188) rss_mb | MB | 2 | 2.824 | 2.824 | 2.824 | 2.824 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 5188) main thread run-queue wait | percent | 1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 5188) vms_mb | MB | 2 | 4.215 | 4.215 | 4.215 | 4.215 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 5189) CPU | percent | 1 | 191.807 | 191.807 | 191.807 | 191.807 | 1.930000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 5189) rss_mb | MB | 2 | 434.004 | 419.039 | 448.969 | 419.039 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 5189) main thread run-queue wait | percent | 1 | 44.150 | 44.150 | 44.150 | 44.150 | 0.444243 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 5189) vms_mb | MB | 2 | 689.434 | 687.906 | 690.961 | 690.961 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 5262) rss_mb | MB | 1 | 2.871 | 2.871 | 2.871 | 2.871 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 5262) vms_mb | MB | 1 | 4.215 | 4.215 | 4.215 | 4.215 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 5263) rss_mb | MB | 1 | 27.039 | 27.039 | 27.039 | 27.039 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 5263) vms_mb | MB | 1 | 218.258 | 218.258 | 218.258 | 218.258 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 5284) CPU | percent | 1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 5284) rss_mb | MB | 2 | 2.797 | 2.797 | 2.797 | 2.797 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 5284) main thread run-queue wait | percent | 1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 5284) vms_mb | MB | 2 | 4.215 | 4.215 | 4.215 | 4.215 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 5285) CPU | percent | 1 | 132.921 | 132.921 | 132.921 | 132.921 | 1.340000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 5285) rss_mb | MB | 2 | 3018.527 | 2051.562 | 3985.492 | 3985.492 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 5285) main thread run-queue wait | percent | 1 | 5.511 | 5.511 | 5.511 | 5.511 | 0.055558 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 5285) vms_mb | MB | 2 | 3667.562 | 3125.973 | 4209.152 | 4209.152 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 5313) CPU | percent | 94 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 5313) rss_mb | MB | 95 | 3.051 | 3.051 | 3.051 | 3.051 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 5313) main thread run-queue wait | percent | 94 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 5313) vms_mb | MB | 95 | 4.355 | 4.355 | 4.355 | 4.355 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 5314) CPU | percent | 94 | 197.393 | 103.271 | 203.416 | 197.948 | 187.120000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 5314) rss_mb | MB | 95 | 2507.495 | 21.961 | 2579.832 | 2534.703 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 5314) main thread run-queue wait | percent | 94 | 49.780 | 0.028 | 57.048 | 50.927 | 47.187773 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 5314) vms_mb | MB | 95 | 2719.610 | 214.262 | 2792.965 | 2746.910 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 5334) rss_mb | MB | 1 | 2.695 | 2.695 | 2.695 | 2.695 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 5334) vms_mb | MB | 1 | 4.215 | 4.215 | 4.215 | 4.215 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 5335) rss_mb | MB | 1 | 16.762 | 16.762 | 16.762 | 16.762 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 5335) vms_mb | MB | 1 | 209.605 | 209.605 | 209.605 | 209.605 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 5345) CPU | percent | 5 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 5345) rss_mb | MB | 6 | 2.926 | 2.926 | 2.926 | 2.926 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 5345) main thread run-queue wait | percent | 5 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — bash (PID 5345) vms_mb | MB | 6 | 4.219 | 4.219 | 4.219 | 4.219 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 5346) CPU | percent | 5 | 177.775 | 99.272 | 202.086 | 202.086 | 8.970000 CPU seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 5346) rss_mb | MB | 6 | 1985.415 | 14.410 | 2479.336 | 2443.391 | n/a | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 5346) main thread run-queue wait | percent | 5 | 37.112 | 7.881 | 50.849 | 50.849 | 1.873276 run-queue seconds | n/a |
| sandbox:sandbox_agent_lsb-native_0000_0000 — python stdin (PID 5346) vms_mb | MB | 6 | 2191.159 | 208.871 | 2691.828 | 2655.023 | n/a | n/a |
| docker commit (PID 5393) CPU | percent | 21 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 CPU seconds | n/a |
| docker commit (PID 5393) io read MB/s | MB/s | 21 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| docker commit (PID 5393) io write MB/s | MB/s | 21 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 MB | n/a |
| docker commit (PID 5393) rss_mb | MB | 22 | 30.301 | 30.301 | 30.301 | 30.301 | n/a | n/a |
| docker commit (PID 5393) main thread run-queue wait | percent | 21 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000000 run-queue seconds | n/a |
| docker commit (PID 5393) vms_mb | MB | 22 | 1843.520 | 1843.520 | 1843.520 | 1843.520 | n/a | n/a |
| docker stop (PID 5462) rss_mb | MB | 1 | 30.309 | 30.309 | 30.309 | 30.309 | n/a | n/a |
| docker stop (PID 5462) vms_mb | MB | 1 | 1771.508 | 1771.508 | 1771.508 | 1771.508 | n/a | n/a |
| sandbox sandbox_agent_lsb-native_0000_0000 CPU | percent | 3879 | 9.473 | 0.000 | 205.975 | 0.000 | 370.497981 CPU seconds | n/a |
| sandbox sandbox_agent_lsb-native_0000_0000 cpu_psi_full_pct | percent of wall time stalled | 3879 | 1.825 | 0.000 | 50.328 | 0.000 | n/a | n/a |
| sandbox sandbox_agent_lsb-native_0000_0000 cpu_psi_some_pct | percent of wall time stalled | 3879 | 1.871 | 0.000 | 51.618 | 0.000 | n/a | n/a |
| sandbox sandbox_agent_lsb-native_0000_0000 io_psi_full_pct | percent of wall time stalled | 3879 | 0.024 | 0.000 | 38.840 | 0.000 | n/a | n/a |
| sandbox sandbox_agent_lsb-native_0000_0000 io_psi_some_pct | percent of wall time stalled | 3879 | 0.024 | 0.000 | 38.840 | 0.000 | n/a | n/a |
| sandbox sandbox_agent_lsb-native_0000_0000 io read MB/s | MB/s | 3879 | 0.017 | 0.000 | 21.764 | 0.000 | 65.437500 MB | n/a |
| sandbox sandbox_agent_lsb-native_0000_0000 io write MB/s | MB/s | 3879 | 0.000 | 0.000 | 0.591 | 0.000 | 1.597656 MB | n/a |
| sandbox sandbox_agent_lsb-native_0000_0000 memory | MB | 3880 | 294.459 | 16.191 | 4197.680 | 167.145 | n/a | n/a |
| sandbox sandbox_agent_lsb-native_0000_0000 memory_psi_full_pct | percent of wall time stalled | 3879 | 0.004 | 0.000 | 15.882 | 0.000 | n/a | n/a |
| sandbox sandbox_agent_lsb-native_0000_0000 memory_psi_some_pct | percent of wall time stalled | 3879 | 0.004 | 0.000 | 15.882 | 0.000 | n/a | n/a |
| sandbox sandbox_agent_lsb-native_0000_0000 net rx MB/s | MB/s | 3879 | 0.000 | 0.000 | 0.000 | 0.000 | 0.001471 MB | n/a |
| sandbox sandbox_agent_lsb-native_0000_0000 net tx MB/s | MB/s | 3879 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000080 MB | n/a |
| workload total CPU | percent | 3898 | 33.774 | 1.347 | 299.523 | 1.999 | 1330.521790 CPU seconds | n/a |
| workload total memory | MB | 3899 | 8991.581 | 8265.281 | 10473.117 | 9295.332 | n/a | n/a |

## GPU lease metrics

_No GPU leases were recorded._
