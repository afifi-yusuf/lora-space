"""Text embeddings for Theta's description signal: Qwen3-Embedding-8B, last-token pooling, as in Theta's quickstart.

The model (16 GB) is streamed through the GPU one layer at a time, so it fits beside a running session. Vectors are cached in
runs/theta_index/text. Texts never leave the host."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np

from .spec import ROOT

CACHE = ROOT / "runs/theta_index/text"


def embed(texts: list[str], model: str, revision: str) -> list[np.ndarray]:
    files = [CACHE / f"{hashlib.sha256(json.dumps([model, revision, t]).encode()).hexdigest()[:24]}.npy" for t in texts]
    todo = [i for i, f in enumerate(files) if not f.exists()]
    if todo:
        CACHE.mkdir(parents=True, exist_ok=True)
        for i, v in zip(todo, _forward([texts[i] for i in todo], model, revision)):
            np.save(files[i], v)
    return [np.load(f) for f in files]


def _forward(texts: list[str], model: str, revision: str) -> list[np.ndarray]:
    import torch
    from huggingface_hub import snapshot_download
    from safetensors import safe_open
    from transformers import AutoConfig, AutoTokenizer
    from transformers.models.qwen3.modeling_qwen3 import Qwen3DecoderLayer, Qwen3RMSNorm, Qwen3RotaryEmbedding
    d = Path(snapshot_download(model, revision=revision, local_files_only=True))
    cfg = AutoConfig.from_pretrained(d)
    cfg._attn_implementation = "sdpa"
    where = json.loads((d / "model.safetensors.index.json").read_text())["weight_map"]
    pre = "model." if "model.norm.weight" in where else ""

    def load(prefix: str) -> dict:
        out = {}
        for f in {v for k, v in where.items() if k.startswith(prefix)}:
            with safe_open(d / f, "pt", device="cuda") as st:
                out |= {k[len(prefix):]: st.get_tensor(k).to(torch.bfloat16) for k in st.keys() if k.startswith(prefix)}
        return out

    def build(cls, state, *a):
        with torch.device("meta"):
            m = cls(*a)
        m.load_state_dict(state, assign=True)
        return m.eval()

    tok = AutoTokenizer.from_pretrained(d)
    ids = [tok(t, return_tensors="pt", truncation=True, max_length=2048).input_ids for t in texts]
    with torch.no_grad():
        with safe_open(d / where[f"{pre}embed_tokens.weight"], "pt") as st:   # stays on the CPU: only a few rows are needed
            E = st.get_tensor(f"{pre}embed_tokens.weight")
        h = [E[i[0]][None].to("cuda", torch.bfloat16) for i in ids]
        del E
        rot = Qwen3RotaryEmbedding(cfg).to("cuda")
        pos = [rot(x, torch.arange(x.shape[1], device="cuda")[None]) for x in h]
        for n in range(cfg.num_hidden_layers):
            layer = build(Qwen3DecoderLayer, load(f"{pre}layers.{n}."), cfg, n)
            for j, x in enumerate(h):   # one unpadded text at a time: no mask, causal attention
                y = layer(x, attention_mask=None, position_embeddings=pos[j])
                h[j] = y[0] if isinstance(y, tuple) else y
            del layer
        norm = build(Qwen3RMSNorm, load(f"{pre}norm."), cfg.hidden_size, cfg.rms_norm_eps)
        out = [norm(x)[0, -1].float().cpu().numpy() for x in h]
    torch.cuda.empty_cache()
    return out
