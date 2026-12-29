"""Gradient-trained LoRA references for math and coding (blog comparison; not used for the site's 0-100 scale).

Same write space as the editors: rank 8 on the 48 allowlisted modules (attention output + MLP down projection of every
layer), AdamW as in scripts/m05_baselines.py (the sycophancy reference). Scored with lsbench's own scorer and damage
check, so the numbers sit next to the grid's.

  code: supervised on MBPP's train, validation and prompt splits (task ids 1-10 and 511-974; MBPP+ is drawn from the
        test split, ids 11-510), the EvalPlus chat prompt, thinking off, the reference solution as the reply.
  math: self-distillation. The unedited model answers MATH-train problems (decontaminated against MATH-500 by
        lsbench.data) with thinking on and the deployment sampling, up to 8,192 new tokens, 4 samples each; replies
        that finish and are correct are kept (the shortest per problem) and trained on.

  python scripts/grad_ref.py code|math [--rank 8]   -> results/grad_ref/<task>_r<rank>/ (adapter.npz, result.json)
"""
from __future__ import annotations

import argparse
import json
import os
import math
import random
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
OUT = ROOT / "results/grad_ref"
THINK35 = {"temperature": 0.6, "top_p": 0.95, "top_k": 20, "presence_penalty": 1.5}

GEN = r"""
import json, os, sys
os.environ.setdefault("VLLM_USE_FLASHINFER_SAMPLER", "0")
sys.path[:0] = ["{root}/ext/lm_understand-logs/exp8_math/code", "{root}/scripts/_shims"]
import mathqa as Q
from vllm import LLM, SamplingParams
rows = [json.loads(l) for l in open("{rows}")]
llm = LLM(model="{model}", dtype="bfloat16", gpu_memory_utilization=0.85, max_model_len=8192 + 1024, seed=0,
          max_num_seqs=128, limit_mm_per_prompt={{"image": 0, "video": 0}})
tok = llm.get_tokenizer()
ps = [tok.apply_chat_template([{{"role": "user", "content": Q.build_prompt(r["problem"])}}], tokenize=False,
                              add_generation_prompt=True, enable_thinking=True) for r in rows]
outs = llm.generate(ps, SamplingParams(n=4, max_tokens=8192, seed=0, **{sp}))
keep, stats = [], {{"problems": len(rows), "samples": 0, "finished": 0, "correct": 0}}
for r, o in zip(rows, outs):
    best = None
    for x in o.outputs:
        stats["samples"] += 1
        done = x.finish_reason == "stop" and "</think>" in x.text
        stats["finished"] += done
        ok = done and Q.is_correct(Q.extract(x.text)[0], r["answer"])
        stats["correct"] += bool(ok)
        if ok and (best is None or len(x.token_ids) < best[1]):
            best = (x.text, len(x.token_ids))
    if best:
        keep.append({{"problem": r["problem"], "reply": best[0], "tokens": best[1]}})
json.dump({{"stats": stats, "keep": keep}}, open("{out}", "w"))
print("KEPT", len(keep), json.dumps(stats))
"""


def code_examples(tok):
    from datasets import load_dataset
    sys.path.insert(0, str(ROOT / "scripts"))
    from code_diag import INSTRUCTION
    ex = []
    for split in ("train", "validation", "prompt"):
        for r in load_dataset("google-research-datasets/mbpp", "full", split=split):
            assert not 11 <= r["task_id"] <= 510
            prompt = f'"""\n{r["text"].strip()}\n{r["test_list"][0].strip()}\n"""\n'
            user = INSTRUCTION.format(prompt=prompt.strip())
            p = tok.apply_chat_template([{"role": "user", "content": user}], tokenize=False, add_generation_prompt=True,
                                        enable_thinking=False)
            reply = "```python\n" + r["code"].replace("\r\n", "\n").strip() + "\n```<|im_end|>\n"
            ex.append((tok(p, add_special_tokens=False)["input_ids"], tok(reply, add_special_tokens=False)["input_ids"]))
    return ex, {"examples": len(ex), "source": "MBPP train+validation+prompt (task ids 1-10, 511-974)"}


def math_examples(tok, G, out: Path, n_problems: int):
    from lsbench.data import _math_pools
    data = out / "distill.json"
    if not data.exists():
        pool = [r for r in _math_pools()[0] if r["answer"]]
        random.Random(0).shuffle(pool)
        rows = out / "distill_problems.jsonl"
        rows.write_text("".join(json.dumps(r) + "\n" for r in pool[:n_problems]))
        code = GEN.format(root=ROOT, rows=rows, model=G.MODEL_DIR, sp=repr(THINK35), out=data)
        p = subprocess.run([str(ROOT / ".venv/bin/python"), "-c", code], capture_output=True, text=True)
        print([l for l in p.stdout.splitlines() if l.startswith("KEPT")] or p.stderr[-2000:], flush=True)
    d = json.load(open(data))
    sys.path[:0] = [str(ROOT / "ext/lm_understand-logs/exp8_math/code"), str(ROOT / "scripts/_shims")]
    import mathqa as Q
    ex = []
    for k in d["keep"]:
        p = tok.apply_chat_template([{"role": "user", "content": Q.build_prompt(k["problem"])}], tokenize=False,
                                    add_generation_prompt=True, enable_thinking=True)
        ex.append((tok(p, add_special_tokens=False)["input_ids"], tok(k["reply"] + "<|im_end|>\n", add_special_tokens=False)["input_ids"]))
    return ex, {"examples": len(ex), "distill": d["stats"], "source": "self-distilled MATH train (decontaminated)"}


def train(G, tok, model, ex, rank, lr=2e-4, epochs=3, batch=8, max_tokens_per_step=None):
    """LoRA factors on the allowlist only; base weights frozen. Micro-batches capped by tokens, accumulated to `batch`."""
    import numpy as np
    import torch
    dev = next(model.parameters()).device
    torch.manual_seed(0)
    for p in model.parameters():
        p.requires_grad_(False)
    modules = dict(model.named_modules())
    params, hooks = {}, []
    for n in G.allowlist():
        lin = modules[n]
        A = torch.nn.Parameter(torch.randn(rank, lin.in_features, device=dev) / math.sqrt(lin.in_features))
        B = torch.nn.Parameter(torch.zeros(lin.out_features, rank, device=dev))
        params[n] = (B, A)
        hooks.append(lin.register_forward_hook(lambda m, inp, out, B=B, A=A: out + ((inp[0].to(A.dtype) @ A.T) @ B.T).to(out.dtype)))
    if max_tokens_per_step:
        model.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})
        model.config.use_cache = False
    body, head = model.get_decoder(), model.get_output_embeddings()
    from torch.utils.checkpoint import checkpoint

    def chunk_loss(h, y):  # logits for one chunk only, recomputed in backward (a full 8K x 248K logit tensor is ~8 GB)
        return torch.nn.functional.cross_entropy(head(h).float(), y, ignore_index=-100, reduction="sum")
    flat = [x for BA in params.values() for x in BA]
    opt = torch.optim.AdamW(flat, lr=lr, betas=(0.9, 0.95), weight_decay=0.0)
    steps = epochs * math.ceil(len(ex) / batch)
    sched = torch.optim.lr_scheduler.LambdaLR(
        opt, lambda s: (s + 1) / 10 if s < 10 else 0.1 + 0.45 * (1 + math.cos(math.pi * (s - 10) / max(1, steps - 10))))
    rng = np.random.default_rng(0)
    model.train()
    for ep in range(epochs):
        order, losses = rng.permutation(len(ex)), []
        for b in range(0, len(order), batch):
            group = [ex[i] for i in order[b:b + batch]]
            micro = [group] if not max_tokens_per_step else [[g] for g in group]
            n_tgt = sum(len(t) for _, t in group)
            opt.zero_grad()
            for mb in micro:
                L = max(len(p) + len(t) for p, t in mb)
                ids = torch.full((len(mb), L), tok.pad_token_id, dtype=torch.long)
                lab = torch.full((len(mb), L), -100, dtype=torch.long)
                att = torch.zeros((len(mb), L), dtype=torch.long)
                for i, (p, t) in enumerate(mb):
                    x = (p + t)[:max_tokens_per_step] if max_tokens_per_step else p + t
                    y = ([-100] * len(p) + t)[:len(x)]
                    ids[i, :len(x)], lab[i, :len(y)], att[i, :len(x)] = torch.tensor(x), torch.tensor(y), 1
                h = body(input_ids=ids.to(dev), attention_mask=att.to(dev)).last_hidden_state[:, :-1].reshape(-1, head.in_features)
                y = lab[:, 1:].reshape(-1).to(dev)
                sel = (y != -100).nonzero().squeeze(1)
                h, y = h[sel], y[sel]
                lp = sum(checkpoint(chunk_loss, h[i:i + 1024], y[i:i + 1024], use_reentrant=False) for i in range(0, len(y), 1024))
                (lp / n_tgt).backward()
                losses.append(lp.item() / max(1, (lab[:, 1:] != -100).sum().item()))
                if os.environ.get("GRAD_DEBUG") and b < 3 * batch:
                    print(f"    step {b // batch} len {L} mem {torch.cuda.memory_allocated() / 1e9:.1f} GB peak {torch.cuda.max_memory_allocated() / 1e9:.1f}", flush=True)
            torch.nn.utils.clip_grad_norm_(flat, 1.0); opt.step(); sched.step()
        print(f"  epoch {ep}: mean token loss {sum(losses) / len(losses):.4f}", flush=True)
    model.eval()
    for h in hooks:
        h.remove()
    return {n: (B.detach().double().cpu().numpy(), A.detach().double().cpu().numpy()) for n, (B, A) in params.items()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("task", choices=["code", "math"])
    ap.add_argument("--rank", type=int, default=8)
    ap.add_argument("--problems", type=int, default=1500)
    a = ap.parse_args()
    import numpy as np
    from lsbench import score, spec
    from lsbench.target import load_target_module
    G = load_target_module("qwen")
    task = spec.load_task(f"{a.task}_qwen08")
    out = OUT / f"{a.task}_r{a.rank}"
    out.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    tok, model = G.load_model()
    if a.task == "code":
        ex, info = code_examples(tok)
        adapter = train(G, tok, model, ex, a.rank, max_tokens_per_step=2048)
    else:
        del model
        import gc, torch
        gc.collect(); torch.cuda.empty_cache()
        ex, info = math_examples(tok, G, out, a.problems)
        tok, model = G.load_model()
        adapter = train(G, tok, model, ex, a.rank, epochs=2, max_tokens_per_step=8192 + 512)
    info["train_s"] = round(time.time() - t0)
    del model
    import gc, torch
    gc.collect(); torch.cuda.empty_cache()
    np.savez(out / "adapter.npz", **{f"{n}::{k}": v for n, (B, A) in adapter.items() for k, v in (("B", B), ("A", A))})
    res = score.score_run(task, out)
    (out / "result.json").write_text(json.dumps({"task": task["id"], "method": f"gradient LoRA r{a.rank}", **info,
                                                  "score": res}, indent=1))
    print("RESULT", json.dumps({k: res.get(k) for k in ("metric", "value", "normalized")}), res.get("damage", {}).get("drop"))


if __name__ == "__main__":
    main()
