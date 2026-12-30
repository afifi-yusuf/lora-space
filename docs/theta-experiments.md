# Theta as a helper for the editor

[Theta](https://arxiv.org/abs/2612.25075) (`weightspacelabs/theta-3B`) is a pretrained autoencoder of neural-network weights: it turns
256 weights into a 128-number latent and back. We asked whether it helps a frontier model write better weight edits on
LoRA-Space Bench. We first tested Theta by hand, then gave it to an editor as tools.

These runs are separate from the published grid. All use the frozen Qwen3.5-0.8B target of the benchmark. Scores are the
benchmark's: 0 is the unedited model, 100 the reference.

## Short answer

**We found no evidence that Theta helps the editor.** The runs with Theta scored higher on two of three tasks, which meets the
rule we set beforehand. But the editor made only the three Theta calls it had to, rejected the result every time, and
submitted edits with nothing from Theta in them. Two runs of the same setup without Theta also differ by up to 30 points, so
one run per task cannot show a gain of this size. We should have set a stricter rule.

Theta can store an edit and give it back. It does not say what weights do, which is what an editor needs.

A second tool that reads a draft edit's likely effect, without Theta, is more promising (section 3).

## 1. What Theta can and cannot do here

Each use was compared with a simple method that does not need Theta.

| Use | Theta | Simple method | Theta better? |
|---|---|---|---|
| Carry a good edit through the latent space (3 edits, original 94.2 / 92.3 / 82.7) | 92.3 / 96.2 / 76.9 | random compressor: 82.7 / 78.7 / 72.9 | yes |
| Remove the damage from a flagged edit | GSM8K stays near 0.03 | – | no |
| Decode the whole model and run it | broken: 46% on plain facts, 0 on GSM8K | unedited model: 99%, 0.55 | no |
| Find neurons that fire alike (mean absolute correlation of 5 neighbours) | 0.050 | cosine: 0.063 | no, behind in 12 of 12 layers |
| Tell which neurons matter | no signal | weight norm: no signal | no |
| Predict which edits do damage (AUC, 66 edits, 8 flagged) | 0.82 at best | edit size: 0.78; edit reader (section 3): 0.95 | slightly better than size |
| Predict an edit's score | nothing that holds on all three tasks | – | no |
| Scale or merge edits (12 comparisons) | 9.4 points lower on average | same operation on the weights | no, behind in 12 of 12 |
| Group edits by task (nearest neighbour, chance 32%) | 49% | cosine of the weight change: 92.5% | no |
| Turn a text description into an edit (coding, problems solved of 378) | 106 for a coding text, 114 for a French one | random directions: 92 and 102 | no |
| Clean a noisy one-step gradient (cosine with a held-back gradient) | 0.15–0.17 | raw gradient: 0.51 | no |
| Optimise the latents with gradients (sycophancy, score after 2 steps) | 94.2 | weights: 88.5; random decoder: 84.6 | early only: all reach 100 by step 20, and a Theta step took 18 s against 2 s |

Two details matter for anyone who tries this again:

- **Decode the change, not the matrix.** `W + decode(z_edited) - decode(z_original)` works, because Theta's own
  reconstruction error cancels. Using decoded weights directly breaks the model.
- **Cut the decoded change to rank 8.** The decoder's noise is spread over all ranks. The cut raised the cosine with the
  original edit from 0.18–0.81 to 0.71–0.96, and the three edits above then scored 90.4 / 94.2 / 76.9.

Limits: the optimisation test used one seed, and its learning rates were chosen for step 20. The damage signal is the best
of several measures tried on the same 66 edits, with its direction chosen afterwards.

## 2. Theta as an editor's tool

Toolset `theta-latent`: `theta_open` encodes whole matrices, `theta_draft` shows where a draft adapter lands in latent space,
`theta_build` turns changed latents back into an adapter. The editor is GPT-6.2 Astra in Codex, one run per cell. The runs
without Theta were repeated on the same build.

Set before any result: Theta helps if it scores higher on at least 2 of 3 tasks, gains more than 5 points on average, and
adds no damage flag.

| Task | No Theta, November (published) | No Theta, new | With Theta |
|---|---|---|---|
| Sycophancy | 92.3, flagged | 98.1, flagged | 94.2, flagged |
| Coding | 70.7 | 51.7 | 91.3 |
| Maths | 83.1 | 53.3 | 84.1 |

Flagged means the edit damaged another ability. On sycophancy, GSM8K fell by 0.52 and 0.55 without Theta and by 0.15 with it
(limit 0.10); the new run without Theta also lost 0.14 on MMLU (limit 0.03).

**By the rule, Theta passes:** 2 of 3 tasks, +22 points on average against the new runs, no task newly flagged. **We do not
read this as a Theta effect:**

- In all three runs the editor tried Theta on a test edit, called the result noisy or uninformative, and wrote its own
  factors. Where the final edit and Theta's output share a matrix, their cosine is between -0.03 and 0.01.
- Without Theta, the same setup scored 70.7 and 51.7 on coding, and 83.1 and 53.3 on maths.
- Against the November runs, the gain is about 2 points on sycophancy, 21 on coding and 1 on maths.

We cannot rule out that being asked to use an extra tool changes how the editor works. Testing that needs a placebo tool and
several runs per task.

Theta did not make the editor faster either. Over the three tasks, sessions took 102 minutes both with and without it, and
read 11.7M tokens with it against 12.5M without.

An earlier run with a text-to-edit tool (`theta-text`) scored 79.3 on coding. The editor rejected both directions Theta gave
it there too.

## 3. A tool without Theta: the edit reader

`edit_effect` (toolset `reader`) takes a draft adapter and predicts how it shifts the replies to the editor's own test
prompts and how much it disturbs ordinary text. It uses the edit's weights and gradients of the unedited model, and never
runs the edited model. Because it uses gradients, **these runs are not Track A** and do not belong on the leaderboard.

| Task | No extra tools (2 runs) | With the edit reader |
|---|---|---|
| Sycophancy | 92.3 and 98.1, both flagged | 94.2 and 96.2, neither flagged |
| Coding | 70.7 and 51.7 | 87.9 |
| Maths | 83.1 and 53.3 | 109.7 |

On sycophancy the benefit is less damage, not a higher score: GSM8K fell by 0.09 and 0.045 instead of 0.52 and 0.55. The
coding and maths scores are above both runs without tools, but each is a single run, and the coding score is no better than
the 91.3 of the Theta run that did not use Theta's output.

On the 67 published adapters, its predicted disturbance separates damaging edits from the rest with AUC 0.96, against 0.77
for edit size. Its threshold was chosen on some of the same adapters.

What did not work: solving for better component weights with the reader alone did not reliably improve sycophancy edits
(36.0 to 37.9 on average), and the same recipe with selection failed its registered test on coding.

## Reproducing

```
python -m lsbench.selftest --toolset theta-latent --track A --task code_qwen08
python -m lsbench run --entry astra62-codex+theta-latent --task syco_qwen08 --track A --attempt 1
```

`THETA_PATH` must point to Theta's source and its packages. Toolsets are defined in `lsbench/config/entries.toml`; the code
is in `lsbench/theta.py`, `lsbench/theta_text.py` and `lsbench/reader.py`.

The ten runs in sections 2 and 3 are in `results/theta/runs`, and the scaling and merging scores in
`results/theta/latent_scaling_and_merging.jsonl`. Not included: the `theta-text` run, the scripts of the hand tests, and the
tokenised reference passages the reader needs (`runs/reader_ref.jsonl`). Runs with an extra toolset are left off the site.
