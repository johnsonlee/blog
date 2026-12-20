"""Index committed Hexo posts at one Git revision. No article text is exported."""
import argparse
import io
import json
import os
import re
import statistics
import subprocess
import tarfile
import tempfile
from pathlib import Path

import yaml

INDEX = ".agents/skills/blog/references/early-posts.md"
ENGLISH = {"importance-of-mobile-app-monitoring", "an-email-to-my-boss"}
SPECIAL = {
    "living-in-seoul-1": "亲笔样本（作者确认）",
    "shanghai-still-shanghai-but-not-the-same-boy": "上海特例（大部分亲笔，AI 适度润色）",
    "importance-of-mobile-app-monitoring": "英文原稿",
    "an-email-to-my-boss": "英文邮件（含中文引言）",
    "steveys-google-platforms-rant": "译文（他人原作）",
    "steveys-google-platforms-rant.en": "英文转载（他人原作）",
    "education-for-independent-thought": "作者引言及译文",
    "design-system-mobile-engineering-perspective": "AI 成文（文末标明 GPT-4）",
}


def snapshot(repo, revision=None):
    git = ["git", "-C", str(repo)]
    if revision is not None and not re.fullmatch(r"[a-f0-9]{40}|[a-f0-9]{64}", revision):
        raise ValueError("Expected the full Git commit ID")
    rev = revision or subprocess.check_output(git + ["rev-parse", "HEAD"], text=True).strip()
    data = subprocess.check_output(git + ["archive", "--format=tar", rev, "--", INDEX, "source/_posts/*.md"])
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:") as archive:
        return rev, {f.name: archive.extractfile(f).read().decode("utf-8") for f in archive if f.isfile()}


def samples(index):
    result = {}
    genre = ""
    for line in index.splitlines():
        if line.startswith("## "):
            genre = line[3:].strip()
        if re.match(r"^\|\s*\d{4}-", line):
            date, link, phrase, note = map(str.strip, line.strip("|").split("|"))
            slug = link.rsplit("/", 1)[1].removesuffix(".md)")
            if slug in result or slug.endswith(".en"):
                raise ValueError(f"Unexpected sample: {slug}")
            result[slug] = genre, date, phrase, note
    return result


def metadata(source):
    """The repository uses scalar keys and flat lists, including scalar tags/categories."""
    _, front, body = re.split(r"(?m)^---[ \t]*\r?$", source, maxsplit=2)
    meta = yaml.load(front, Loader=yaml.BaseLoader)
    for key in ("tags", "categories"):
        value = meta.get(key) or []
        meta[key] = value if isinstance(value, list) else [value]
    return meta, body


def authorship(slug, date, candidate):
    if slug in SPECIAL:
        return SPECIAL[slug]
    if slug.endswith(".en"):
        return "英文配对稿"
    if candidate:
        return "亲笔样本（早期索引，未逐篇确认）"
    if slug.startswith("working-as-an-architect-at-didi-"):
        return "虚构技术故事或目录"
    if date >= "2026-02-11":
        return "AI 成文时期（未逐篇确认）"
    if date >= "2026-01-01":
        return "过渡期（未确认）"
    return "早期稿（未逐篇确认）"


def features(body, lang):
    """Approximate prose statistics. Lengths count non-space characters with punctuation."""
    body = re.sub(r"(?ms)^[ \t]*(```|~~~)[^\n]*\n.*?^[ \t]*\1[ \t]*$", "\n", body)
    body = re.sub(r"(?is)<!--.*?-->|{%\s*raw\s*%}.*?{%\s*endraw\s*%}|<(svg|div|pre|script|style|audio|table)\b.*?</\1>", "\n", body)
    body = re.split(r"(?im)^##\s+(?:references?|参考资料)[ \t]*$", body)[0]
    headings = len(re.findall(r"(?m)^#{1,6} +", body))
    quoted = re.findall(r"(?m)^[ \t]*>[ \t]*(\S.*)", body)
    bullets = r"(?m)^[ \t]*(?:[-*+] |\d+[.)] )(.*)$"
    items = len(re.findall(bullets, body))
    # Count full sentences in lists, excluding standalone navigation and labels.
    body = re.sub(bullets, lambda m: "\n" + m[1] if re.search(r"[。！？!?]|\.$", m[1]) else "", body)
    body = re.sub(r"(?m)^(?: {4}|\t|[ \t]*(?:#{1,6} |>|\||\[.*?\]:)).*", "", body)
    body = re.sub(r"`[^`\n]*`|{%.*?%}|!\[.*?\]\(.*?\)|<[^>\n]+>", "", body)
    body = re.sub(r"\[([^\]\n]+)\]\((?:[^()\n]|\([^()\n]*\))*\)", r"\1", body)
    body = re.sub(r"https?://[^\s，。！？）]+|[*_~]", "", body)
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", body) if re.search(r"[^\W_]", p)]
    text = "\n".join(paragraphs)
    sentences = [s for p in paragraphs for s in re.findall(r".*?(?:[。！？!?]+|\.+(?=\s|$)|$)", p, re.S) if re.search(r"\w", s)]
    plen = [len(re.sub(r"\s", "", p)) for p in paragraphs]
    slen = [len(re.sub(r"\s", "", s)) for s in sentences]
    first = r"(?<![自忘])我(?:们)?|咱(?:们)?" if lang == "zh" else r"(?i)\b(?:I|me|my|mine|we|us|our|ours|myself|ourselves)\b"
    return dict(chars=sum(plen), han_chars=len(re.findall(r"[\u3400-\u9fff]", text)), headings=headings,
                paragraphs=len(plen), sentences=len(slen), list_items=items,
                blockquote_lines=len(quoted),
                blockquote_questions=sum(len(re.findall(r"[?？]+", line)) for line in quoted),
                avg_paragraph_chars=round(statistics.mean(plen or [0]), 1),
                median_paragraph_chars=statistics.median(plen or [0]),
                avg_sentence_chars=round(statistics.mean(slen or [0]), 1),
                questions=len(re.findall(r"[?？]+", text)), exclamations=len(re.findall(r"[！!]+", text)),
                parentheses=len(re.findall(r"[（(][^()（）\n]+[）)]", text)),
                inline_quotes=len(re.findall(r'“[^”\n]+”|「[^」\n]+」|『[^』\n]+』|"[^"\n]+"', text)),
                first_person=len(re.findall(first, text)), ellipses=len(re.findall(r"…+|\.{3,}", text)))


def extract(repo):
    revision, files = snapshot(repo)
    index = samples(files.pop(INDEX))
    for path, source in sorted(files.items()):
        slug = Path(path).stem
        meta, body = metadata(source)
        lang = "en" if slug.endswith(".en") or slug in ENGLISH or meta.get("lang") == "en" else "zh"
        candidate = slug in index
        genre, note, line = (meta["categories"] or [""])[-1], "", None
        if candidate:
            genre, date, phrase, note = index.pop(slug)
            if lang != "zh" or not meta["date"].startswith(date):
                raise ValueError(f"Sample metadata mismatch: {slug}")
            line, = [i for i, row in enumerate(source.splitlines(), 1) if phrase in row]
        # Here the quoted passages themselves are the email or the translated post.
        if slug.removesuffix(".en") == "an-email-to-my-boss" or slug == "steveys-google-platforms-rant":
            body = "\n".join(re.findall(r"(?m)^>[ \t]?(.*)$", body))
        yield dict(slug=slug, title=meta["title"], date=meta["date"], lang=lang, genre=genre,
                   categories=meta["categories"], tags=meta.get("tags", []), candidate=candidate,
                   authorship=authorship(slug, meta["date"], candidate), note=note, path=path,
                   revision=revision, anchor_line=line, features=features(body, lang))
    if index or not files:
        raise ValueError(f"Missing tracked posts: {sorted(index)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if args.out.resolve().is_relative_to(args.repo.resolve()):
        parser.error("Choose an output file outside the repository")
    rows = [json.dumps(row, ensure_ascii=False) for row in extract(args.repo)]
    args.out.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=args.out.parent, delete=False) as fp:
        fp.write("\n".join(rows) + "\n")
    os.replace(fp.name, args.out)


if __name__ == "__main__":
    main()
