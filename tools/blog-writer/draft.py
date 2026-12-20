"""Draft in Chinese from a brief on stdin. All model files are local."""

import argparse
import os
import sys
from pathlib import Path

from prompts import messages


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", type=Path, required=True)
    parser.add_argument("--base-only", action="store_true", help="compare without the adapter")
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
    if not (run / "base/config.json").is_file() or (adapter and not (run / "selected/metrics.json").is_file()):
        parser.error("Missing local base model or evaluated adapter")
    task = "整理成中文 blog 的一段或几段" if args.passage else "整理成中文 blog 短文"
    chat = messages(brief, task + "，按素材原意和先后顺序展开，保留第一人称、作者原话和最后一句。"
                                 "不扩写，不虚构，不补充例子，不总结。分自然段")
    if args.voice:
        chat[0]["content"] += "\n" + args.voice.read_text().strip()

    os.environ["HF_HUB_OFFLINE"] = "1"
    import mlx.core as mx
    from mlx_lm import load, stream_generate
    from mlx_lm.sample_utils import make_logits_processors, make_sampler

    model, tokenizer = load(str(run / "base"), adapter_path=adapter)
    mx.random.seed(args.seed)
    prompt = tokenizer.apply_chat_template(chat, tokenize=True, add_generation_prompt=True)
    # Bias towards words in this brief, including dates, product names and quotes.
    processors = make_logits_processors(
        logit_bias={i: 1.5 for i in set(tokenizer.encode(brief, add_special_tokens=False))},
        repetition_penalty=1.12, repetition_context_size=64,
    )
    parts, reason = [], None
    for token in stream_generate(model, tokenizer, prompt=prompt, max_tokens=args.max_tokens,
                                 sampler=make_sampler(temp=0.3, top_p=0.82), logits_processors=processors):
        parts.append(token.text)
        reason = token.finish_reason
    draft = "".join(parts).strip()
    if not draft or "<think>" in draft or "</think>" in draft:
        sys.exit("Invalid draft. Check the base model, chat template and adapter.")
    if reason == "length":
        sys.exit("Draft hit the token limit. Check for repetition before increasing --max-tokens.")
    print(draft)


if __name__ == "__main__":
    main()
