"""Draft from a brief using a local MLX model. No retrieval from published test posts."""

import argparse
import os
import re
import shutil
import sys
import tempfile
from pathlib import Path

from prompts import messages, prefix_ids


def checked_draft(text, reason):
    draft = text.strip()
    if not draft or "<think>" in draft or "</think>" in draft:
        raise ValueError("Invalid draft. Check the chat template.")
    if reason == "length":
        raise ValueError("Draft hit the token limit. Check for repetition or adjust --max-tokens.")
    body = re.sub(r"(?m)^[ \t]*#{1,6}[ \t]+.*$", "", draft)
    if not re.search(r"\w", body):
        raise ValueError("Only headings, no body text. Review this attempt as a failed draft.")
    if re.search(r"(?m)^(#{1,6})[ \t]+[^\n]+\n\s*(?:^\1[ \t]+[^\n]+\n\s*){2}", draft + "\n"):
        raise ValueError("Repeated empty sections. Review this attempt as a failed draft.")
    return draft


def compose(model, tokenizer, brief, *, voice="", passage=False, seed=42, limit=2048):
    import mlx.core as mx
    from mlx_lm import stream_generate
    from mlx_lm.sample_utils import make_logits_processors, make_sampler

    mx.random.seed(seed)
    task = "把这些素材写成一段或几段中文博客正文。" if passage else "把我的笔记写成一篇可以独立阅读的中文 blog 初稿。"
    chat = messages(brief, task, voice)
    prompt = prefix_ids(tokenizer, chat)
    tokens = stream_generate(
        model, tokenizer, prompt=prompt, max_tokens=limit,
        sampler=make_sampler(temp=0.52, top_p=0.9),
        logits_processors=make_logits_processors(repetition_penalty=1.04, repetition_context_size=96),
    )
    parts, reason = [], None
    for token in tokens:
        parts.append(token.text)
        reason = token.finish_reason
    return checked_draft("".join(parts), reason)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", type=Path, required=True)
    weights = parser.add_mutually_exclusive_group()
    weights.add_argument("--base-only", action="store_true", help="compare without the adapter")
    weights.add_argument("--checkpoint", help="draft before scoring the test set")
    parser.add_argument("--passage", action="store_true", help="write a passage instead of a post")
    parser.add_argument("--voice", type=Path, help="current editorial preferences, as plain text")
    parser.add_argument("--max-tokens", type=int, default=2048)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    run = args.run.resolve()
    brief = sys.stdin.read().strip()
    if not brief or args.max_tokens <= 0:
        parser.error("Supply a brief on stdin and a positive token limit")
    adapter = None if args.base_only else str(run / "selected")
    if not (run / "base/config.json").is_file():
        parser.error("Missing local base model")
    if args.checkpoint:
        candidates = {p.name: p for p in (run / "adapters").glob("[0-9]*_adapters.safetensors")}
        if args.checkpoint not in candidates:
            parser.error("Unknown checkpoint")
    elif adapter and not (run / "selected/metrics.json").is_file():
        parser.error("Specify a development checkpoint or evaluate an adapter first")
    voice = args.voice.read_text() if args.voice else ""
    os.environ["HF_HUB_OFFLINE"] = "1"
    from mlx_lm import load

    with tempfile.TemporaryDirectory() as tmp:
        if args.checkpoint:
            adapter = tmp
            shutil.copyfile(run / "adapters/adapter_config.json", Path(tmp, "adapter_config.json"))
            Path(tmp, "adapters.safetensors").symlink_to(candidates[args.checkpoint])
        model, tokenizer = load(str(run / "base"), adapter_path=adapter)
    try:
        print(compose(model, tokenizer, brief, voice=voice, seed=args.seed,
                      passage=args.passage, limit=args.max_tokens))
    except ValueError as error:
        sys.exit(str(error))


if __name__ == "__main__":
    main()
