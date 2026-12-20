"""Choose a local LoRA checkpoint on validation data, then compare test loss."""

import argparse
import json
import os
import shutil
import tempfile
from pathlib import Path

from prompts import encode


def score(base, adapter, data):
    import mlx.core as mx
    import mlx.nn as nn
    from mlx_lm import load

    model, tokenizer = load(str(base), adapter_path=str(adapter) if adapter else None)
    model.eval()
    total_loss, count, per_sample = 0, 0, []
    for row in data.read_text().splitlines():
        messages = json.loads(row)["messages"]
        tokens, offset = encode(tokenizer, messages)
        ids = mx.array([tokens])
        logits = model(ids[:, :-1])[:, offset - 1:].astype(mx.float32)
        loss = nn.losses.cross_entropy(logits, ids[:, offset:], reduction="sum").item()
        total_loss += loss
        count += len(tokens) - offset
        per_sample.append(round(loss / (len(tokens) - offset), 5))
    return {"nll": total_loss / count, "tokens": count, "per_sample": per_sample}


def evaluate(run, checkpoint=None):
    dest = run / "selected"
    if dest.exists():
        raise ValueError("This run has already been evaluated")
    with tempfile.TemporaryDirectory(dir=run) as staging:
        staged = Path(staging) / "selected"
        score_checkpoints(run, staged, checkpoint)
        staged.rename(dest)


def score_checkpoints(run, dst, checkpoint):
    base = run / "base"
    src = run / "adapters"
    checkpoints = sorted(src.glob("[0-9]*_adapters.safetensors"))
    if not checkpoints or (checkpoint and checkpoint not in [p.name for p in checkpoints]):
        raise ValueError("No matching saved checkpoint")
    dst.mkdir(mode=0o700)
    shutil.copyfile(src / "adapter_config.json", dst / "adapter_config.json")
    weights = dst / "adapters.safetensors"
    valid = {}
    for path in checkpoints:
        shutil.copyfile(path, weights)
        valid[path] = score(base, dst, run / "data/valid.jsonl")["nll"]
        print(path.name, valid[path], flush=True)
    selected = src / checkpoint if checkpoint else min(valid, key=valid.get)
    shutil.copyfile(selected, weights)
    config = json.loads((dst / "adapter_config.json").read_text())
    results = {
        "validation": {k.name: v for k, v in valid.items()},
        "selected": selected.name,
        "selection": "explicit" if checkpoint else "validation_loss",
        "inference_scale": config["lora_parameters"]["scale"],
        "base": score(base, None, run / "data/test.jsonl"),
        "adapted": score(base, dst, run / "data/test.jsonl"),
    }
    (dst / "metrics.json").write_text(json.dumps(results, indent=2) + "\n")
    print(json.dumps(results))


if __name__ == "__main__":
    os.umask(0o077)
    os.environ["HF_HUB_OFFLINE"] = "1"
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", type=Path, required=True)
    parser.add_argument("--checkpoint", help="filename of a checkpoint chosen on development drafts")
    args = parser.parse_args()
    evaluate(args.run.resolve(), args.checkpoint)
