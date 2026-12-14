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


if __name__ == "__main__":
    unittest.main()
