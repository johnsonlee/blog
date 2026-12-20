"""Train a prompt-masked LoRA on a local MLX model and local writing samples."""

import argparse
import json
import os
from pathlib import Path

from prompts import encode


class Examples(list):
    # MLX LM's CacheDataset asks the underlying dataset to process each row.
    @staticmethod
    def process(row):
        return row

    def __init__(self, path, tokenizer, limit):
        super().__init__()
        for i, line in enumerate(path.read_text().splitlines(), 1):
            tokens, offset = encode(tokenizer, json.loads(line)["messages"])
            if len(tokens) > limit:
                raise ValueError(f"{path}:{i} exceeds {limit} tokens")
            self.append((tokens, offset))


def train(run):
    import numpy as np
    from mlx_lm import load
    from mlx_lm.lora import CONFIG_DEFAULTS, train_model

    if (run / "adapters").exists() or not (run / "base/config.json").is_file():
        raise ValueError("Use a fresh run with a local base model")
    config = CONFIG_DEFAULTS.copy()
    config.update(model=str(run / "base"), data=str(run / "data"), train=True, mask_prompt=True,
                  adapter_path=str(run / "adapters"), seed=42, batch_size=1, num_layers=12,
                  iters=80, learning_rate=0.00008, steps_per_report=5, steps_per_eval=20,
                  val_batches=-1, save_every=20, max_seq_length=1024)
    args = argparse.Namespace(**config)
    np.random.seed(args.seed)
    model, tokenizer = load(args.model)
    training = Examples(run / "data/train.jsonl", tokenizer, args.max_seq_length)
    validation = Examples(run / "data/valid.jsonl", tokenizer, args.max_seq_length)
    train_model(args, model, training, validation)


if __name__ == "__main__":
    os.umask(0o077)
    os.environ["HF_HUB_OFFLINE"] = "1"
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", type=Path, required=True)
    train(parser.parse_args().run.resolve())
