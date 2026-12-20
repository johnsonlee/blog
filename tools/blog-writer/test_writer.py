"""Regression tests run without MLX or a copy of the private dataset."""

import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from features import extract, features
from prepare import collect, passage
from prompts import encode, messages

ROOT = Path(__file__).resolve().parents[2]
POST = "---\ntitle: demo\n---\n\n我在想，%s？\n\n第二段。"


class CorpusTests(unittest.TestCase):
    def test_committed_posts(self):
        rows = {row["slug"]: row for row in extract(ROOT)}
        paths = subprocess.check_output(
            ["git", "ls-tree", "-r", "--name-only", "HEAD", "source/_posts"], cwd=ROOT, text=True
        ).splitlines()
        self.assertEqual({p for p in paths if p.endswith(".md")}, {r["path"] for r in rows.values()})
        self.assertTrue(rows["living-in-seoul-1"]["candidate"])
        for slug in ("ai-writes-my-blog", "shanghai-still-shanghai-but-not-the-same-boy",
                     "steveys-google-platforms-rant", "design-system-mobile-engineering-perspective"):
            self.assertFalse(rows[slug]["candidate"])
        for r in rows.values():
            if r["candidate"]:
                self.assertEqual(r["lang"], "zh")
                self.assertGreater(r["anchor_line"], 0)

    def test_count_prose_and_quoted_questions_separately(self):
        result = features("我问（又来了），真的？\n\n> 那你呢？\n\n~~~\n我？\n~~~\n\n![我？](a.png)", "zh")
        for key in ("first_person", "parentheses", "questions", "blockquote_questions", "paragraphs"):
            self.assertEqual(result[key], 1, key)

    def test_select_body_and_drop_destinations(self):
        source = POST % "[甲](/post/)和[乙](https://example.com/a_(b))"
        self.assertEqual(passage(source, 5, 5), "我在想，甲和乙？")
        with self.assertRaises(ValueError):
            passage(source, 2, 2)

    def test_reject_leakage(self):
        sources = {k: POST % k for k in "abc"}
        with tempfile.TemporaryDirectory() as name:
            folder = Path(name)
            for key, split in zip(sources, ["train", "valid", "test"]):
                row = dict(slug=key, start=5, end=5, brief="想想" + key)
                (folder / (split + ".jsonl")).write_text(json.dumps(row) + "\n")
            data = collect(folder, sources)
            self.assertEqual(data["test"][0]["messages"][-1]["content"], "我在想，c？")
            for slug, error in (("a", "shared"), ("c", "overlapping"), ("d", "unapproved")):
                with (folder / "test.jsonl").open("a") as f:
                    f.write(json.dumps(dict(row, slug=slug)) + "\n")
                with self.assertRaisesRegex(ValueError, error):
                    collect(folder, sources)
                (folder / "test.jsonl").write_text(json.dumps(row) + "\n")

    def test_mask_covers_only_prompt(self):
        class Tokenizer:
            eos_token_id = 4

            def apply_chat_template(self, chat, **kwargs):
                return [1, 2] if chat[-1]["role"] == "user" else [1, 2, 99]

            def encode(self, text, **kwargs):
                return [3]

        chat = messages("想法") + [{"role": "assistant", "content": "正文"}]
        self.assertEqual(encode(Tokenizer(), chat), ([1, 2, 3, 4], 2))


if __name__ == "__main__":
    unittest.main()
