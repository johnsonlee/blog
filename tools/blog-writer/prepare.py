"""Build MLX chat examples from local briefs and the corresponding published passages."""

import argparse
import json
import os
import re
from pathlib import Path

from features import INDEX, samples, snapshot
from prompts import messages


def passage(source, start, end):
    lines = source.splitlines()
    first_line = lines.index("---", 1) + 2
    if not first_line <= start <= end <= len(lines):
        raise ValueError("invalid line range")
    text = "\n".join(lines[start - 1:end]).strip()
    if not text or re.search(r"^(?:---$|\s*```|\s*~~~|\||!\[)|\{%|<!--", text, re.M):
        raise ValueError("select prose, without front matter, tags, tables or code blocks")
    text = re.sub(r"\[([^\]\n]+)\]\((?:[^()\n]|\([^()\n]*\))*\)", r"\1", text)
    return re.sub(r"https?://([\w.-]+)\S*?(?=\s|[，。]|$)", r"\1", text)


def collect(briefs, sources):
    owners, used, seen = {}, set(), set()
    splits = {key: [] for key in ("train", "valid", "test")}
    for split in splits:
        file = briefs / f"{split}.jsonl"
        for line, raw in enumerate(file.read_text().splitlines(), 1):
            row = json.loads(raw)
            slug, start, end = row["slug"], row["start"], row["end"]
            loc = f"{file.name}:{line} ({slug})"
            if slug not in sources or not row["brief"].strip():
                raise ValueError(f"{loc}: unapproved source or empty brief")
            if owners.setdefault(slug, split) != split:
                raise ValueError(f"{loc}: article shared across splits")
            target = passage(sources[slug], start, end)
            key = re.sub(r"\W+", "", target)
            span = {(slug, n) for n in range(start, end + 1)}
            if not key or used & span or key in seen:
                raise ValueError(f"{loc}: overlapping or duplicate passage")
            used.update(span)
            seen.add(key)
            chat = messages(row["brief"])
            chat.append({"role": "assistant", "content": target})
            splits[split].append({"messages": chat})
    if not all(splits.values()):
        raise ValueError("each split requires examples")
    return splits


def save(splits, out):
    out.mkdir(mode=0o700, parents=True, exist_ok=False)
    for split, records in splits.items():
        with (out / f"{split}.jsonl").open("x") as f:
            for row in records:
                print(json.dumps(row, ensure_ascii=False), file=f)
        print(split, len(records))


if __name__ == "__main__":
    os.umask(0o077)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--briefs", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if args.out.resolve().is_relative_to(args.repo.resolve()):
        parser.error("Choose an output directory outside the repository")
    revision, files = snapshot(args.repo)
    sources = {s: files[f"source/_posts/{s}.md"] for s in samples(files[INDEX])}
    save(collect(args.briefs, sources), args.out)
    (args.out / "revision.txt").write_text(revision + "\n")
