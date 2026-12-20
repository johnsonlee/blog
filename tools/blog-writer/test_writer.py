"""Regression tests run without MLX or a copy of the private dataset."""

import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from blind import packet, render
from draft import checked_draft
from evaluate import evaluate
from features import INDEX, extract, features, snapshot
from prepare import collect, passage
from prompts import encode, messages
from train import settings
from voice import reference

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
                self.kwargs = kwargs
                return [1, 2] if chat[-1]["role"] == "user" else [1, 2, 99]

            def encode(self, text, **kwargs):
                return [3]

        chat = messages("想法") + [{"role": "assistant", "content": "正文"}]
        tokenizer = Tokenizer()
        self.assertEqual(encode(tokenizer, chat), ([1, 2, 3, 4], 2))
        self.assertIs(tokenizer.kwargs["enable_thinking"], False)

    def test_dated_samples_only_from_training_articles(self):
        slug = "sample"
        files = {INDEX: "| 2024-12-31 | [标题](a/sample.md) | 开头 | 场景 |",
                 "source/_posts/sample.md": POST % "什么"}
        row = dict(slug=slug, start=5, end=5)
        voice = reference([row], files, {slug})
        self.assertIn("2024 年旧文", voice)
        self.assertIn("我在想，什么？", voice)
        self.assertNotIn("第二段", voice)
        with self.assertRaises(ValueError):
            reference([row], files, set())
        with self.assertRaises(ValueError):
            snapshot(ROOT, "--help")

    def test_training_scope(self):
        config = settings("qwen3_5_moe", 37)
        self.assertEqual(config["iters"], 37)
        self.assertEqual(config["num_layers"], 1)
        self.assertIn("mlp.shared_expert.down_proj", config["lora_parameters"]["keys"])
        with self.assertRaises(ValueError):
            settings("unknown", 1)

    def test_empty_outlines_are_failed_drafts(self):
        for text in ("## 背景\n\n### 问题\n\n### 总结", "", "<think>草稿</think>",
                     "标题\n\n## 背景\n\n## 问题\n\n## 解决",
                     "开头。\n\n" + "## 一\n\n" * 100 + "还没写完"):
            with self.assertRaises(ValueError):
                checked_draft(text, "stop")
        with self.assertRaises(ValueError):
            checked_draft("写了一半", "length")
        self.assertEqual(checked_draft("## 标题\n\n正文。\n", "stop"), "## 标题\n\n正文。")

    def test_evaluation_only_promotes_complete_results(self):
        with tempfile.TemporaryDirectory() as folder:
            run = Path(folder)
            src = run / "adapters"
            src.mkdir()
            checkpoint = "0000025_adapters.safetensors"
            (src / checkpoint).write_bytes(b"first")
            (src / "0000050_adapters.safetensors").write_bytes(b"second")
            (src / "adapter_config.json").write_text('{"lora_parameters":{"scale":4}}')
            with self.assertRaisesRegex(ValueError, "matching"):
                evaluate(run, "unknown")
            with patch("evaluate.score", side_effect=RuntimeError("interrupted")):
                with self.assertRaises(RuntimeError):
                    evaluate(run)
            selected = run / "selected"
            self.assertFalse(selected.exists())
            scores = [{"nll": value} for value in (2.5, 2.0, 2.1, 1.9)]
            with patch("evaluate.score", side_effect=scores), patch("builtins.print"):
                evaluate(run, checkpoint)
            self.assertEqual((selected / "adapters.safetensors").read_bytes(), b"first")
            result = json.loads((selected / "metrics.json").read_text())
            self.assertEqual(result["inference_scale"], 4)
            self.assertEqual(result["selection"], "explicit")
            with self.assertRaisesRegex(ValueError, "already"):
                evaluate(run)

    def test_blind_comparison(self):
        with tempfile.TemporaryDirectory() as folder:
            paths = {name: Path(folder, name) for name in ("original", "updated")}
            for path in paths.values():
                path.mkdir()
            (paths["original"] / "one.md").write_text("等了 3 天。")
            (paths["updated"] / "one.md").write_text("等了5天，怎么还不来？")
            tasks = [dict(id="one", brief="等了3天", slug="withheld", checks=["private"])]
            pages, key, checks = packet(tasks, paths, list.reverse)
            self.assertEqual(set(pages[0]), {"id", "brief", "options"})
            self.assertEqual(key["one"]["A"], "updated")
            self.assertEqual(pages[0]["options"]["B"], "等了 3 天。")
            self.assertTrue(checks["one"]["B"]["verbatim"])
            self.assertEqual(checks["one"]["A"]["new_numbers"], ["5"])
            with self.assertRaises(ValueError):
                packet(tasks + tasks, paths, list.reverse)
            with self.assertRaises(ValueError):
                packet([dict(id="../one", brief="素材")], paths, list.reverse)

    def test_review_inserts_text_without_markup(self):
        sample = "</script><img src='example.com'>"
        page = render([{"brief": sample}], "trial")
        self.assertNotIn(sample, page)
        self.assertNotIn("BLIND_DATA", page)
        payload = page.split('id="data">')[1].split("</script>")[0]
        self.assertEqual(json.loads(payload)["pages"][0]["brief"], sample)


if __name__ == "__main__":
    unittest.main()
