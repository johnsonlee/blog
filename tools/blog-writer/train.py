"""Train a prompt-masked LoRA on a local MLX model and local writing samples."""

import argparse
import json
import os
from pathlib import Path

from prompts import encode


def examples(path, tokenizer, limit=2048):
    rows = []
    for i, line in enumerate(path.read_text().splitlines(), 1):
        tokens, offset = encode(tokenizer, json.loads(line)["messages"])
        if len(tokens) > limit:
            raise ValueError(f"{path}:{i} exceeds {limit} tokens")
        rows.append((tokens, offset))
    if not rows:
        raise ValueError(f"{path} has no examples")
    return rows


def settings(model_type, count):
    keys = ["self_attn.q_proj", "self_attn.v_proj", "self_attn.o_proj"]
    if model_type == "qwen3_5_moe":
        layers, rank, lr = 1, 16, 0.00008
        keys += ["self_attn.k_proj", "mlp.shared_expert.gate_proj",
                 "mlp.shared_expert.up_proj", "mlp.shared_expert.down_proj"]
    elif model_type == "qwen3":
        layers, rank, lr = 12, 8, 0.00003
    else:
        raise ValueError(f"No training configuration for {model_type}")
    return dict(num_layers=layers, learning_rate=lr, seed=42, iters=count,
                fine_tune_type="lora", lora_parameters=dict(rank=rank, scale=10.0,
                                                           dropout=0.0, keys=keys))


def train(run):
    import mlx.core as mx
    import mlx.nn as nn
    import mlx.optimizers as optim
    import numpy as np
    from mlx.utils import tree_flatten
    from mlx_lm import load
    from mlx_lm.tuner.utils import linear_to_lora_layers

    out = run / "adapters"
    if out.exists() or not (run / "base/config.json").is_file():
        raise ValueError("Use a fresh run with a local base model")
    model_type = json.loads((run / "base/config.json").read_text())["model_type"]
    model, tokenizer = load(str(run / "base"))
    training = examples(run / "data/train.jsonl", tokenizer)
    validation = examples(run / "data/valid.jsonl", tokenizer)
    config = settings(model_type, len(training))
    mx.random.seed(config["seed"])
    model.freeze()
    linear_to_lora_layers(model, config["num_layers"], config["lora_parameters"])
    # For the hybrid model the only trainable block is after the recurrent
    # prefix. Keep its fast inference kernels active. LoRA dropout is zero.
    model.eval()
    tuned = tree_flatten(model.trainable_parameters())
    if not tuned or any("lora_" not in key for key, _ in tuned):
        raise ValueError("Expected trainable LoRA layers only")
    print("Trainable parameters", sum(v.size for _, v in tuned), flush=True)
    out.mkdir(mode=0o700)
    (out / "adapter_config.json").write_text(json.dumps(config, indent=2))
    optimizer = optim.Adam(learning_rate=config["learning_rate"])

    def loss(model, ids, offset):
        logits = model(ids[:, :-1])[:, offset - 1:].astype(mx.float32)
        return nn.losses.cross_entropy(logits, ids[:, offset:], reduction="mean")

    grad = nn.value_and_grad(model, loss)
    order = np.random.default_rng(config["seed"]).permutation(len(training))
    for step, idx in enumerate(order, 1):
        tokens, offset = training[idx]
        value, gradients = grad(model, mx.array([tokens]), offset)
        optimizer.update(model, gradients)
        mx.eval(model.trainable_parameters(), optimizer.state, value)
        if step == 1 or step % 5 == 0:
            print("step", step, "loss", round(value.item(), 4), flush=True)
        if step % 25 == 0 or step == len(order):
            weights = dict(tree_flatten(model.trainable_parameters()))
            mx.save_safetensors(str(out / f"{step:07d}_adapters.safetensors"), weights)
            total = count = 0
            for sample, n in validation:
                size = len(sample) - n
                total += loss(model, mx.array([sample]), n).item() * size
                count += size
            print("valid", step, total / count, flush=True)


if __name__ == "__main__":
    os.umask(0o077)
    os.environ["HF_HUB_OFFLINE"] = "1"
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", type=Path, required=True)
    train(parser.parse_args().run.resolve())
