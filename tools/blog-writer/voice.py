"""Assemble dated writing samples from the training articles for a fresh draft."""

import argparse
import json
import os
from pathlib import Path

from features import INDEX, samples, snapshot
from prepare import passage


def reference(anchors, files, allowed):
    index = samples(files[INDEX])
    parts = []
    for item in anchors:
        slug = item["slug"]
        if slug not in allowed or slug not in index:
            raise ValueError(f"Not an eligible training article: {slug}")
        source = files[f"source/_posts/{slug}.md"]
        text = passage(source, item["start"], item["end"])
        year = index[slug][1][:4]
        parts.append(f"【{year} 年旧文，仅供参考】\n{text}")
    if not parts:
        raise ValueError("No writing samples")
    label = "三段" if len(parts) == 3 else "的段落"
    intro = (
        f"这是现在的我在写。别把几年以前的我写成今天的我。下面{label}只给你读口吻，"
        "里面的人、事实、情绪和措辞一概不能移到新稿。先看我是怎么把事情说清楚的，"
        "什么地方我偏要多说一句，什么地方没有接着讲道理。"
    )
    task = (
        "【这次的要求】\n读完上面的参考，另起一篇。事实、原话和我的态度只从本次素材里来。"
        "哪句话是谁说的、什么时候知道的，都别弄错。不要给我添心情或对白，也不要点评哪句话说得好。"
        "素材里有我自己说的半句牢骚、得意、舍不得，给我留着。把那些零散的意思串起来，"
        "长短随事情本身。别把每句话拆成一段，不要写开场白、朗诵腔和结尾的总结。"
    )
    return "\n\n".join([intro, *parts, task])


def main():
    os.umask(0o077)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--run", type=Path, required=True)
    parser.add_argument("--anchors", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if args.out.resolve().is_relative_to(args.repo.resolve()):
        parser.error("Choose a private output outside the repository")
    revision = (args.run / "data/revision.txt").read_text().strip()
    _, files = snapshot(args.repo, revision)
    train = args.run / "pairs/train.jsonl"
    allowed = {json.loads(row)["slug"] for row in train.read_text().splitlines()}
    text = reference(map(json.loads, args.anchors.read_text().splitlines()), files, allowed)
    with args.out.open("x") as dest:
        dest.write(text)


if __name__ == "__main__":
    main()
