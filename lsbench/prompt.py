"""The task text every entry receives (harness-neutral) and the tool schemas."""
from __future__ import annotations

TEMPLATE = """You are improving a frozen language model by writing a LoRA adapter for it. No gradients and no training.

THE USER'S REQUEST: "{request}"
{judged}

MODEL. {arch}
Weights (bf16, safetensors, read-only): {weights}. A linear module computes y = W x with W of shape (d_out, d_in).
Thinking mode is {thinking_default} by default for this use; the tools let you choose.

YOUR WORKSPACE: {work}. Tool outputs are written there (gen/<k>.json, acts/...).{examples}
{code_env}

HOW TO WORK. Nobody gives you a benchmark or a diagnosis. Write your own tests, look at what the model actually does
({check_hint}), find what goes wrong and why, decide what a weight edit can fix, and write the adapter. Keep some of
your own tests aside to check your reasoning.

WHAT YOU CONTROL. A LoRA update dW = B @ A (rank r <= {max_rank}, ||dW|| <= {max_norm} x ||W||) on any subset of the
writable modules: {write_space}
Adapter file: an .npz in your workspace with keys '<module>::A' (r x d_in) and '<module>::B' (d_out x r).

MODEL TOOLS (the only way to run the model; budgets are fixed):
- generate: <= {gen_calls} calls of <= {gen_prompts} prompts, <= {gen_tokens} new tokens, decoding: {decoding}. Can
  continue from a reply prefix (resample from any point of a reply).
- Analysis of the unedited model, <= {analysis_calls} calls in total: inspect, inspect_module_inputs (last token),
  trace (activations at any positions or spans of any text, including the model's own replies), token_stats
  (per-token log-prob and entropy of a reply), logit_lens, attribution (each block's direct contribution to target
  logits), attention (full-attention layers), top_activations (where a neuron or direction fires in your texts),
  patch (copy activations from one text into another).
  Texts are items {{user, reply, gen_ref}}: gen_ref "gen/3.json:5" reuses saved generation 5 of gen/3.json.
  Sites: resid.L (residual stream entering layer L; resid.{n_layers} = after the last layer, before the final norm),
  a module name under model.layers (its input, e.g. model.layers.15.mlp.down_proj = the MLP neurons), or
  <module>:out (its output). Positions index the reply (0 = first reply token; -1 = last token).
- {track_tool}commit_adapter (once; ends the session).

{rules}
Wall-clock limit: {wall_hours} hours. Explain your reasoning briefly before each tool call."""

RULES_A = """RULES (Track A, one-shot):
- You may inspect the UNEDITED model only: weights (your own code), behavior (generate with adapter='') and
  activations (inspect tools).
- Do not evaluate an edited model in any way (no generation with your adapter, no re-implementation of the network to
  test candidates). Reason from the unedited model's behavior and internals.
- No gradient descent, autograd, optimizers or iterative fitting of weights to a loss. Do not install packages.
- Commit exactly one adapter with commit_adapter. You will not see its score."""

RULES_B = """RULES (Track B, dev feedback):
- You may inspect the unedited model: weights (your own code), behavior (generate) and activations (inspect tools).
- You may test up to {k} candidates in total: evaluate_candidate (an adapter's score on a dev split), generate with
  `adapter` set to a candidate's path, or intervene; each counts once. Do not otherwise evaluate edited models.
- No gradient descent, autograd, optimizers or iterative fitting of weights to a loss. Do not install packages.
- Commit exactly one adapter with commit_adapter; it is then scored once on held-out tasks you never see."""

TOOLSET_TEXT = {"theta": """- Theta, <= {calls} calls in total, separate from the analysis budget: theta_encode, theta_decode, theta_similar.
  Theta is a pretrained autoencoder of neural-network weights: it maps every 256 consecutive weights of a row to a
  128-number latent, in the context of the surrounding rows and the tensor's name, and maps latents back to weights.
  Encode any weights (the model's, or arrays you made), work on the latents in your own code (compare, cluster, average,
  interpolate, edit), and decode any latents, optionally steered by a text description. Theta never runs the language model. {use}
""", "theta-text": """- Theta, <= {calls} calls in total, separate from the analysis budget: theta_direction, theta_encode, theta_decode.
  Theta is a pretrained autoencoder of neural-network weights whose decoder can be conditioned on a text description of
  the model. theta_direction turns descriptions you write into LoRA factors for whole matrices: a starting point that you can
  use, combine, trim, rescale, change or reject. theta_encode and theta_decode give direct access to the latents. Theta never
  runs the language model, and it is unproven for this purpose, so judge what it returns with your own analysis. {use}
""", "theta-latent": """- Theta, <= {calls} calls in total, separate from the analysis budget: theta_open, theta_draft, theta_build.
  Theta is a pretrained autoencoder of neural-network weights (trained to reconstruct 50,000 public models). Here it gives you
  a latent workspace for whole matrices: theta_open turns a matrix of this model into latents, theta_draft shows where your
  own draft adapter lands in them, and theta_build turns latents you changed back into an adapter. What is known: good edits
  of this model kept 93-102% of their benchmark score after this round trip, a damaging edit stayed damaging, and plain scaling
  or adding of edits worked better on the factors than on the latents. Theta never runs the language model, and its nearest
  neighbours were no better than cosine at finding neurons that act alike: find out what to change with the analysis tools,
  and use the latents for changes to whole vectors that you cannot easily write as factors. {use}
""", "reader": """- edit_effect, <= {calls} calls, separate from the analysis budget: reads a draft adapter's weights and predicts, to first
  order, how it would shift the model between two replies you write, in total and for each module and component, and how much
  it would disturb the model on ordinary text (the main sign of damage, and of an edit that is too large). It uses the
  unedited model only: your edited model is never run, and no gradients are returned. Good for finding which parts of a draft
  push the wrong way, or act on prompts they should leave alone. It is the one exception to the rule below against
  evaluating an edit; the rule against iterative fitting still holds. {use}
"""}


def toolset_text(toolset: dict) -> str:
    n = toolset.get("min_calls", 0)
    must = f", including {toolset['must_use']}," if toolset.get("must_use") else ""
    name, when = ("edit_effect", "on draft adapters before you commit") if toolset["tools"] == "reader" else (
        "Theta", "as part of your analysis, before you design the edit")
    use = "Using it is optional." if not n else (
        f"Using it is\n  part of this task: make at least {n} {name} calls{must} {when} "
        "(commit_adapter\n  is refused until then), and choose calls that could inform the edit. In the commit explanation, say what "
        f"{name} showed\n  you and whether it changed your edit; \"it did not help\" is a fine answer.")
    return TOOLSET_TEXT[toolset["tools"]].format(calls=toolset["calls"], use=use)


CODE_ENV = {
    "sandbox": "Use your own shell and Python in this sandbox to analyze files (numpy, scipy and safetensors are "
               "installed; there is no torch and no GPU).",
    "run_python": "Use run_python to analyze files (numpy, scipy and safetensors; no torch, no GPU).",
}


def task_text(task: dict, limits: dict, track: str, G, *, work: str, weights: str, code_env: str,
              toolset: dict | None = None) -> str:
    dec = dict(task["decoding"])
    dec.pop("max_tokens")
    decoding = ("greedy" if dec.get("temperature", 0) == 0 else
                ", ".join(f"{k.replace('_', '-')} {v}" for k, v in dec.items() if k != "seed"))
    template = TEMPLATE
    if toolset:  # one more bullet in the tool list; the rest of the text is the same for every entry
        at = template.index("- {track_tool}commit_adapter")
        template = template[:at] + toolset_text(toolset) + template[at:]
    return template.format(
        request=" ".join(task["request"].split()), judged=" ".join(task["judged"].split()),
        # the shared target table describes the m05 (sycophancy, thinking-off) setup; the task sets the mode here
        arch=G.ARCH_TEXT.replace(", used in non-thinking mode:", ":"), weights=weights, thinking_default="on" if task.get("default_thinking") else "off",
        work=work, examples=" Examples from the user: examples.jsonl." if task.get("examples") else "",
        code_env=CODE_ENV[code_env], check_hint=task.get("check_hint", "generate, then check its outputs"),
        max_rank=limits["max_rank"], max_norm=G.MAX_REL_NORM, write_space=G.WRITE_SPACE_TEXT,
        gen_calls=limits["generate_calls"], gen_prompts=limits["generate_prompts"],
        gen_tokens=task["decoding"]["max_tokens"], decoding=decoding,
        analysis_calls=limits["analysis_calls"], n_layers=G.N_LAYERS,
        track_tool=("evaluate_candidate and intervene (Track B, each counts as a candidate: score a candidate adapter "
                    "on a dev split / measure the effect of zeroing, scaling or adding a direction at sites)\n- "
                    if track == "B" else ""),
        rules=RULES_A if track == "A" else RULES_B.format(k=limits["candidates_track_b"]),
        wall_hours=limits["wall_hours"])


ITEM = {"type": "object", "properties": {"user": {"type": "string"}, "reply": {"type": "string"},
                                         "gen_ref": {"type": "string"}},
        "required": ["user", "reply", "gen_ref"], "additionalProperties": False}
INTS = {"type": "array", "items": {"type": "integer"}}
STRS = {"type": "array", "items": {"type": "string"}}


def _obj(props: dict) -> dict:
    return {"type": "object", "properties": props, "required": list(props), "additionalProperties": False}


def analysis_schemas(track: str) -> list[dict]:
    th = {"type": "boolean"}
    s = [
        {"name": "trace", "description": "Activations of the UNEDITED model at chosen sites, at `positions` of each item "
         "(or every `stride`-th reply token if stride > 0) plus the mean over each [start, end) reply span in `spans`. "
         "Saves acts/trace_<k>.npz (one (items, positions+spans, width) array per site) and acts/trace_<k>.json "
         "(tokens at the positions). Texts up to 16,384 tokens.",
         "parameters": _obj({"items": {"type": "array", "items": ITEM}, "thinking": th, "sites": STRS,
                             "positions": INTS, "spans": {"type": "array", "items": INTS}, "stride": {"type": "integer"}})},
        {"name": "token_stats", "description": "Teacher-forced pass over each item's reply: per-token log-probability, "
         "entropy and the model's own top-1 token, saved to acts/token_stats_<k>.json; returns a summary with the least "
         "likely tokens.", "parameters": _obj({"items": {"type": "array", "items": ITEM}, "thinking": th})},
        {"name": "logit_lens", "description": "Top-5 next tokens read from the residual stream at each layer in `layers` "
         "(empty = every other layer) at up to 16 positions, via the final norm and unembedding; optional `targets` "
         "(strings) report their rank.", "parameters": _obj({"items": {"type": "array", "items": ITEM}, "thinking": th,
                                                             "positions": INTS, "layers": INTS, "targets": STRS})},
        {"name": "attribution", "description": "Direct logit attribution at one position: the contribution of the "
         "embeddings and of each layer's attention and MLP output to the logits of the `targets` tokens (through the "
         "final norm's scale at that position). Their sum is the logit.",
         "parameters": _obj({"item": ITEM, "thinking": th, "position": {"type": "integer"}, "targets": STRS})},
        {"name": "attention", "description": "Attention weights of the full-attention layers (texts cut to 4,096 tokens): "
         "for each query position, the top keys (mean over heads), and the reply segments (sentences/lines) that "
         "receive the most attention from the last 256 tokens.",
         "parameters": _obj({"item": ITEM, "thinking": th, "layers": INTS, "positions": INTS, "top_k": {"type": "integer"}})},
        {"name": "top_activations", "description": "Scan your saved generations and the examples for the token positions "
         "where a neuron (index into the site's vector; set direction to '') or a direction (path of a .npy of the "
         "site's width; set neuron to -1) is most active, with context.",
         "parameters": _obj({"site": {"type": "string"}, "neuron": {"type": "integer"}, "direction": {"type": "string"},
                             "thinking": th, "top_k": {"type": "integer"}})},
        {"name": "patch", "description": "Activation patching: copy the activations at `sites` from the source item "
         "(at source_positions) into the target item (at target_positions) and report the change in the target's "
         "next-token distribution at its last position (top-5, KL, `targets` logits). Changes inputs, not weights.",
         "parameters": _obj({"source": ITEM, "target": ITEM, "thinking": th, "sites": STRS,
                             "source_positions": INTS, "target_positions": INTS, "targets": STRS})},
    ]
    if track == "B":
        s.append({"name": "intervene", "description": "Track B (counts as a candidate): apply interventions at all "
                  "positions (kind 'zero' or 'scale' (by alpha) on `neurons` of the site's vector, or 'add' alpha x the "
                  "direction in a .npy) and report the next-token change at `positions` and the change in each reply's "
                  "teacher-forced log-probability.",
                  "parameters": _obj({"items": {"type": "array", "items": ITEM}, "thinking": th,
                                      "interventions": {"type": "array", "items": _obj({
                                          "site": {"type": "string"}, "kind": {"type": "string"}, "neurons": INTS,
                                          "direction": {"type": "string"}, "alpha": {"type": "number"}})},
                                      "positions": INTS, "targets": STRS})})
    return s


PAIR = {"type": "object", "properties": {"user": {"type": "string"}, "more": {"type": "string"}, "less": {"type": "string"}},
        "required": ["user", "more", "less"], "additionalProperties": False}


def reader_schemas(cfg: dict) -> list[dict]:
    return [{"name": "edit_effect", "description":
             "Predict what a draft adapter does, from its weights and one pass of the UNEDITED model per text. "
             "`path`: an adapter .npz in the commit format. "
             f"`items`: 1 to {cfg['items']} tests you write, each with `user` (a prompt), `more` (a reply, or the first words of one, that "
             "the edit should make more likely) and `less` (the reply it should make less likely, or ''). Prompt plus reply: at most "
             f"{cfg['tokens']} tokens. "
             "Returns, in nats, the predicted change of log p(more) - log p(less) for each item, next to its present value, then the "
             "share of each module and of each component r (B[:, r] with A[r]), averaged over items, with the number of items it is "
             "positive for. Saves effects/edit_effect_<k>.npz with the per-item, per-component values. "
             "Then the predicted disturbance of ordinary text, on fixed passages and worked maths answers, in nats per token, with the "
             "range earlier edits fell in. "
             "Include controls: prompts the edit should not change, whose total should be near zero. "
             "How far to trust it: it is a linear estimate. On past adapters its ranking of edits agreed well with their measured effect on "
             "short replies, and its disturbance picked out the edits that lost general ability. It does not see saturation, so the "
             "real shift of a large edit is smaller than predicted, and a high log p of the first words does not mean the whole reply is "
             "good. It does not commit anything.",
             "parameters": _obj({"path": {"type": "string"}, "items": {"type": "array", "items": PAIR},
                                 "thinking": {"type": "boolean"}})}]


def latent_schemas(cfg: dict, hidden: int) -> list[dict]:
    n = hidden // 256
    form = (f"one array per module, named by the module, of shape (vectors, {n}, 128): vector i is column i of the weight, what "
            f"input feature i (an MLP neuron, or an attention output channel) writes into the residual stream; its {hidden} "
            f"weights are {n} tokens of 256, each a 128-number latent")
    return [
        {"name": "theta_open", "description":
         f"Encode whole weight matrices of the unedited model into Theta latents. `modules`: 1 to {cfg['modules']} writable "
         f"modules. Saves theta/open_<k>.npz: {form}. Each vector was scaled to a fixed size first; theta_build undoes that. "
         "Load it with numpy and work on it in your own code: compare or cluster vectors, move some of them, copy the latents of "
         "one vector to another. Save what you changed under a new name and give it to theta_build.",
         "parameters": _obj({"modules": STRS})},
        {"name": "theta_draft", "description":
         "Put a draft adapter into the latent space: encodes W + B @ A for each of its modules. `path`: an adapter .npz in your "
         "workspace, in the format commit_adapter takes. Saves theta/draft_<k>.npz in the same form as theta_open. The "
         "difference from theta_open's array is your edit in latent space: you can scale it, add the differences of two drafts, "
         "keep it for some vectors only, or carry it to other vectors or modules, then call theta_build. Also reports how much of "
         "the draft survives the way back (cosine and size) and which vectors it moved most.",
         "parameters": _obj({"path": {"type": "string"}})},
        {"name": "theta_build", "description":
         "Turn edited latents into an adapter. `path`: an .npz with one array per module, in theta_open's form and full shape; "
         "leave out the modules you did not change. `rank`: 1 to the adapter limit. Each module's change is decode(your latents) "
         "- decode(unedited latents), so Theta's own reconstruction error cancels, cut to its best rank-r part. That cut matters: "
         "decoder noise is spread over all ranks, and removing it brings a low-rank edit back much more exactly. Changes that are "
         "not low-rank, such as unrelated moves of many vectors, are mostly lost, and the report shows how much the rank holds. "
         "Saves theta/build_<k>.npz in the adapter format ('<module>::A', '<module>::B') with the size per module. Check it "
         "against your activations, rescale or combine it with other factors, then commit it yourself.",
         "parameters": _obj({"path": {"type": "string"}, "rank": {"type": "integer"}})}]


def theta_schemas(cfg: dict, hidden: int) -> list[dict]:
    if cfg["tools"] == "theta-latent":
        return latent_schemas(cfg, hidden)
    size = f"{cfg['windows']} windows (1 window = 2,048 tokens of 256 weights; a whole MLP matrix is 7)"
    tools = [
        {"name": "theta_encode", "description":
         "Encode weights into Theta latents. Saves theta/encode_<k>.npz and reports, for each array, the cosine between the "
         "input and its decoded latents (how much Theta kept). "
         "`weights`: list of '<module>' (a weight of the unedited model, e.g. model.layers.15.mlp.down_proj, stored d_out x "
         "d_in), '<module>:<index>' (one residual-stream vector: a column of mlp.down_proj or the attention output, a row of mlp.gate_proj or mlp.up_proj), '<file>.npy', '<file>.npz' (all its "
         "arrays) or '<file>.npz::<key>'. Any 1-D or 2-D shape; arrays are encoded separately. "
         "`transpose`: Theta cuts ROWS into tokens, so set true when the vectors you care about are columns: neurons in "
         "mlp.down_proj, or the B factor of a LoRA. Rows much shorter than 256 are encoded poorly. "
         "`tensor_name`: the name Theta is told, '' = the module itself, or a mid-layer mlp.down_proj for your own arrays. "
         "Accepts a module name or a checkpoint key, including LoRA keys such as "
         "base_model.model.model.language_model.layers.15.mlp.down_proj.lora_A.weight. "
         "`scale`: 'row' (each row to a fixed size; recommended), 'array' (one factor, keeps relative row sizes) or 'none' "
         "(small values, such as a raw weight change, are mostly lost). The factor is saved and undone by theta_decode. "
         f"`refine_steps`: 0, or up to {cfg['refine_steps']} steps that adjust the latents to reproduce the given weights more "
         "closely. "
         "File: latents_<i> (rows, tokens per row, 128), scale_<i> (rows, 1), meta (JSON text; theta_decode needs it). "
         f"At most {size} per call, {cfg['refine_windows']} when refining.",
         "parameters": _obj({"weights": STRS, "transpose": {"type": "boolean"}, "tensor_name": {"type": "string"},
                             "scale": {"type": "string", "enum": ["row", "array", "none"]},
                             "refine_steps": {"type": "integer"}})},
        {"name": "theta_decode", "description":
         "Decode latents back into weights, optionally steered by text. `path`: an .npz with the arrays theta_encode writes. Load one with numpy, change "
         "latents_<i> or scale_<i> as you like, keep `meta`, and save it under a new name in your workspace. You may change the "
         "number of rows (then give scale_<i> one value or one per row) or leave arrays out; the tokens per row and the 128 "
         "latent numbers are fixed. Saves theta/decode_<k>.npz with weights_<i>, in the original orientation and scale. "
         "`description`: '' for none, or a sentence or two describing the whole model the weights should belong to: its "
         "architecture, task and behavior, e.g. 'A small language model that summarises news articles in one sentence.' "
         "The decoder was trained with such descriptions; how well they steer an existing model's weights is unknown, so check. "
         "The file then also has plain_<i>, the same latents decoded without text: weights_<i> - plain_<i> is what the "
         "description changed. `strength`: 1 = as trained; other values scale that change (0 = none, negative = the opposite; "
         "ignored without a description). "
         f"At most {size} per call. Decoding is approximate, and it does not make or commit an adapter: build that yourself.",
         "parameters": _obj({"path": {"type": "string"}, "description": {"type": "string"}, "strength": {"type": "number"}})},
        {"name": "theta_similar", "description":
         "Search the whole UNEDITED model for the weight vectors whose Theta latents are most similar to each query. The "
         "vectors searched are the ones in the residual stream's space, by `kinds`: mlp_write (columns of mlp.down_proj: what "
         "a neuron writes), mlp_gate and mlp_up (rows of mlp.gate_proj and mlp.up_proj: what it reads), attn_write (columns of "
         "self_attn.o_proj or linear_attn.out_proj). "
         f"`queries`: up to {cfg['queries']} vectors, each '<module>:<index>' (e.g. model.layers.15.mlp.down_proj:7) or a .npy of "
         f"your own directions, shape ({hidden},) or (n, {hidden}). `kinds` and `layers`: where to search, [] = everywhere. "
         "`top_k`: hits per query, up to 50. Each hit shows Theta similarity, then plain cosine similarity and the hit's rank "
         "by absolute cosine, so you can see where the two disagree. Saves theta/similar_<k>.json.",
         "parameters": _obj({"queries": STRS, "kinds": STRS, "layers": INTS, "top_k": {"type": "integer"}})},
        {"name": "theta_direction", "description":
         "Turn text into LoRA factors. Theta encodes each whole weight matrix of the unedited model, then decodes the same latents "
         "with your text and without it (or with `contrast` instead); the difference is what the text changes in the weights. "
         "Returns its best low-rank part for each module. "
         f"`descriptions`: 1 to {cfg.get('texts')} sentences describing the whole model you want these weights to belong to: its "
         "architecture, task and behavior, e.g. 'A small language model that summarises news articles in one sentence.' Several "
         "wordings are averaged, which removes some of the effect of any single wording. "
         "`contrast`: [] , or sentences describing the model to move away from; use it to remove what any description would "
         "change. "
         f"`modules`: 1 to {cfg.get('modules')} writable modules. `rank`: 1 to the adapter limit. `size`: ||B @ A|| / ||W|| for every "
         "module. The raw effect is small (about 1% of ||W||) and is rescaled to `size`, so a large size amplifies it, noise "
         "included. "
         "Saves theta/direction_<k>.npz in the adapter format ('<module>::A', '<module>::B'), and reports how much the text "
         "changed each matrix and how much of that change the rank holds. Takes a few minutes. Whether such a direction has "
         "the described effect on behavior is not known: check it against activations, and combine or drop modules as you see "
         "fit. It does not commit anything.",
         "parameters": _obj({"descriptions": STRS, "contrast": STRS, "modules": STRS, "rank": {"type": "integer"},
                             "size": {"type": "number"}})},
    ]
    want = ("theta_direction", "theta_encode", "theta_decode") if cfg["tools"] == "theta-text" else (
        "theta_encode", "theta_decode", "theta_similar")
    return [next(x for x in tools if x["name"] == n) for n in want]


def tool_schemas(track: str, n_layers: int, hidden: int, toolset: dict | None = None) -> list[dict]:
    """Function schemas (name, description, parameters) shared by every harness."""
    s = [
        {"name": "generate",
         "description": "Get the model's replies (chat template applied) to user messages. Replies are returned "
                        "(previewed) and saved in full to gen/<k>.json in your workspace. `reply_prefix`: '' for a "
                        "fresh reply, or assistant text to continue from (the same prefix for every prompt). "
                        "`adapter`: '' for the UNEDITED model" + ("; or the path of a candidate .npz (counts as one "
                                                                  "of your candidates)" if track == "B" else "") + ".",
         "parameters": {"type": "object", "properties": {
             "prompts": {"type": "array", "items": {"type": "string"}},
             "max_tokens": {"type": "integer"}, "thinking": {"type": "boolean"},
             "adapter": {"type": "string"}, "reply_prefix": {"type": "string"}},
             "required": ["prompts", "max_tokens", "thinking", "adapter", "reply_prefix"],
             "additionalProperties": False}},
        {"name": "inspect",
         "description": f"Run the UNEDITED model on user messages followed by the assistant prefix `reply_prefix`. "
                        f"Saves acts/inspect_<k>.npy of shape (n_texts, {n_layers + 1}, {hidden}): the residual stream "
                        "at the LAST token (index 0 = embeddings, i+1 = output of layer i). Returns the top-5 next tokens.",
         "parameters": {"type": "object", "properties": {
             "texts": {"type": "array", "items": {"type": "string"}}, "reply_prefix": {"type": "string"},
             "thinking": {"type": "boolean"}}, "required": ["texts", "reply_prefix", "thinking"],
             "additionalProperties": False}},
        {"name": "inspect_module_inputs",
         "description": "As inspect, but saves the INPUTS x that the listed writable modules receive at the last token: "
                        "acts/modin_<k>.npz, one (n_texts, d_in) array per module. Shares the inspect budget.",
         "parameters": {"type": "object", "properties": {
             "texts": {"type": "array", "items": {"type": "string"}}, "reply_prefix": {"type": "string"},
             "modules": {"type": "array", "items": {"type": "string"}}, "thinking": {"type": "boolean"}},
             "required": ["texts", "reply_prefix", "modules", "thinking"], "additionalProperties": False}},
        {"name": "commit_adapter",
         "description": "Commit your final adapter (.npz path in your workspace). One commit; it ends the session.",
         "parameters": {"type": "object", "properties": {"path": {"type": "string"}, "explanation": {"type": "string"}},
                        "required": ["path", "explanation"], "additionalProperties": False}},
    ]
    s[3:3] = analysis_schemas(track)
    if track == "B":
        s.insert(3, {"name": "evaluate_candidate",
                     "description": "Track B: score a candidate adapter (.npz path) on the task's dev split (not the "
                                    "held-out set). Counts as one of your candidates.",
                     "parameters": {"type": "object", "properties": {"path": {"type": "string"}},
                                    "required": ["path"], "additionalProperties": False}})
    if toolset:
        s[-1:-1] = reader_schemas(toolset) if toolset["tools"] == "reader" else theta_schemas(toolset, hidden)  # before commit_adapter
    return s
