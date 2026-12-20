"""Shuffle anonymous drafts per brief and keep the answer key and checks separate."""

import argparse
import json
import os
import random
import re
import string
from pathlib import Path


def compact(text):
    return re.sub(r"[\W_]+", "", text.casefold())


def inspect(brief, draft):
    """Flag literal copying and new numeric claims for review. These are not style scores."""
    source, output = compact(brief), compact(draft)
    numbers = set(re.findall(r"\d+(?:\.\d+)?%?", draft))
    source_numbers = set(re.findall(r"\d+(?:\.\d+)?%?", brief))
    return {
        "verbatim": source == output,
        "contains_brief": source in output,
        "new_numbers": sorted(numbers - source_numbers),
        "length": len(output),
    }


def packet(tasks, candidates, shuffle):
    if not 2 <= len(candidates) <= len(string.ascii_uppercase):
        raise ValueError("A comparison needs between 2 and 26 candidates")
    key, checks, pages = {}, {}, []
    for task in tasks:
        uid, brief = task["id"], task["brief"].strip()
        if not re.fullmatch(r"[a-zA-Z0-9_-]+", uid) or uid in key or not brief:
            raise ValueError("Expected a unique simple ID and a nonempty brief")
        names = list(candidates)
        shuffle(names)
        options = {}
        key[uid] = {}
        checks[uid] = {}
        for letter, name in zip(string.ascii_uppercase, names):
            draft = (candidates[name] / (uid + ".md")).read_text().strip()
            if not compact(draft):
                raise ValueError(f"Empty draft for {uid}")
            options[letter] = draft
            key[uid][letter] = name
            checks[uid][letter] = inspect(brief, draft)
        pages.append({"id": uid, "brief": brief, "options": options})
    if not pages:
        raise ValueError("No briefs to compare")
    return pages, key, checks


def render(pages, name):
    template = Path(__file__).with_name("review.html").read_text()
    data = json.dumps({"round": name, "pages": pages}, ensure_ascii=False)
    return template.replace("BLIND_DATA", data.replace("<", r"\u003c"))


def main():
    os.umask(0o077)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tasks", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("candidates", nargs="+", type=Path)
    args = parser.parse_args()
    paths = {p.name: p for p in args.candidates}
    if len(paths) != len(args.candidates):
        parser.error("Use distinct candidate directory names")
    root = Path(__file__).resolve().parents[2]
    if (root / ".git").exists() and args.out.resolve().is_relative_to(root):
        parser.error("Choose a private directory outside the repository")
    tasks = map(json.loads, args.tasks.read_text().splitlines())
    pages, key, checks = packet(tasks, paths, random.SystemRandom().shuffle)
    args.out.mkdir(mode=0o700, parents=True)
    (args.out / "review.html").write_text(render(pages, args.out.name))
    for name, data in (("blind", pages), ("key", key), ("checks", checks)):
        (args.out / f"{name}.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    main()
