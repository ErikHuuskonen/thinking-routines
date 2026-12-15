"""Tests for the run-rules block handling in tools/build_index.py."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import build_index  # noqa: E402


class RunRulesBlockTests(unittest.TestCase):
    """Every routine carries the block generated from templates/RUN_RULES.md."""

    def test_all_routines_carry_the_current_block(self):
        for skill in build_index.ROUTINES.glob("*/SKILL.md"):
            if skill.parent.name in build_index.ENGINE_SKILLS:
                continue
            with self.subTest(routine=skill.parent.name):
                self.assertIn(build_index.rules_block(), skill.read_text(encoding="utf-8"))

    def test_edited_block_is_reported_and_sync_restores_it(self):
        source = build_index.ROUTINES / "five-whys"
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "five-whys"
            folder.mkdir()
            for name in ("SKILL.md", "SOURCE.md"):
                (folder / name).write_text((source / name).read_text(encoding="utf-8"), encoding="utf-8")
            (folder / "step-guides").mkdir()
            for guide in (source / "step-guides").iterdir():
                (folder / "step-guides" / guide.name).write_text(guide.read_text(encoding="utf-8"), encoding="utf-8")
            skill = folder / "SKILL.md"
            skill.write_text(skill.read_text(encoding="utf-8").replace("Never skip", "Feel free to skip"), encoding="utf-8")
            self.assertTrue(any("out of date" in e for e in build_index.load(folder).errors))
            build_index.sync_rules(skill)
            self.assertEqual(build_index.load(folder).errors, [])


class AnswerRuleTests(unittest.TestCase):
    """Every step guide ends with the generated rule to answer the step in visible text."""

    def test_all_step_guides_end_with_their_rule(self):
        for guide in build_index.ROUTINES.glob("*/step-guides/*.md"):
            with self.subTest(guide=str(guide)):
                text = guide.read_text(encoding="utf-8")
                self.assertTrue(text.endswith(build_index.answer_footer(guide)))
                self.assertEqual(text.count(build_index.ANSWER_START), 1)

    def test_missing_rule_is_reported_and_sync_adds_it_once(self):
        source = build_index.ROUTINES / "five-whys"
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "five-whys"
            (folder / "step-guides").mkdir(parents=True)
            for name in ("SKILL.md", "SOURCE.md"):
                (folder / name).write_text((source / name).read_text(encoding="utf-8"), encoding="utf-8")
            for guide in (source / "step-guides").iterdir():
                body = guide.read_text(encoding="utf-8").split(build_index.ANSWER_START)[0]
                (folder / "step-guides" / guide.name).write_text(body, encoding="utf-8")
            self.assertTrue(any("answer rule" in e for e in build_index.load(folder).errors))
            for guide in (folder / "step-guides").iterdir():
                build_index.sync_answer_footer(guide)
                build_index.sync_answer_footer(guide)
                self.assertIn("step 2", guide.read_text(encoding="utf-8"))
            self.assertEqual(build_index.load(folder).errors, [])


if __name__ == "__main__":
    unittest.main()
