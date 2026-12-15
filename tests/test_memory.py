"""Tests for tools/memory.py and the memory part of the Stop hook."""
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import check_trace  # noqa: E402
import memory  # noqa: E402

FILLED = """# Routine memory
## Frame
- [F1] old framing (superseded by F2)
- [F2] new framing
## Context
- [C1] a term
## Assumptions
## Questions
- [Q1] open question
## Answered
## Next
## Runs
### Run 1 · five-whys · 2026-12-14 · a problem
- [1.1] answer one
### Run 2 · essence-analogy · 2026-12-14 · a problem
- [2.4] the essence
"""


class MemoryTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.env = mock.patch.dict(os.environ, {"THINKING_ROUTINES_HOME": str(self.root / "home"),
                                                "KNOWLEDGE_BUCKET": str(self.root / "no-bucket")})
        self.env.start()
        self.work = self.root / "work"
        self.work.mkdir()

    def tearDown(self):
        self.env.stop()
        self.tmp.cleanup()

    def test_outside_a_project_the_memory_belongs_to_the_conversation(self):
        path, key = memory.memory_path(self.work, "abc-123")
        self.assertEqual(path, self.root / "home" / "memory" / "conversations" / "abc-123.md")
        self.assertIn("Conversation", key)

    def test_inside_a_git_repository_the_memory_belongs_to_the_project(self):
        subprocess.run(["git", "init", "-q", str(self.work)], check=True)
        (self.work / "sub").mkdir()
        path, key = memory.memory_path(self.work / "sub", "abc-123")
        self.assertEqual(path.parent.name, "projects")
        self.assertTrue(path.name.startswith("work-"))
        self.assertEqual(memory.memory_path(self.work, "other-session")[0], path)
        self.assertIn("Project", key)

    def test_load_creates_an_empty_memory_once_and_records_its_size(self):
        shown = memory.load("-", "s1", cwd=self.work)
        path, _ = memory.memory_path(self.work, "s1")
        self.assertTrue(path.is_file())
        self.assertIn("created now", shown)
        self.assertEqual(path.with_suffix(".loaded").read_text().strip(), "0")
        self.assertNotIn("created now", memory.load("-", "s1", cwd=self.work))

    def test_add_routine_creates_no_memory(self):
        shown = memory.load("/x/skills/add-routine", "s3", cwd=self.work)
        self.assertIn("no memory", shown)
        self.assertFalse(memory.memory_path(self.work, "s3")[0].exists())

    def test_load_shows_the_knowledge_bucket_shelves_when_a_clone_exists(self):
        self.assertNotIn("Knowledge bucket", memory.load("-", "s4", cwd=self.work))
        bucket = self.root / "no-bucket"
        (bucket / "tools").mkdir(parents=True)
        (bucket / "tools" / "kb.py").write_text("")
        (bucket / "TAXONOMY.md").write_text("# Taxonomy\n\nintro line\n- [analogy](library/analogy/INDEX.md) · 1 · scope\n")
        shown = memory.load("-", "s4", cwd=self.work)
        self.assertIn(f"Knowledge bucket: {bucket}", shown)
        self.assertIn("- [analogy](library/analogy/INDEX.md) · 1 · scope", shown)
        self.assertNotIn("intro line", shown)

    def test_state_items_are_counted_without_the_log(self):
        self.assertEqual(memory.count_state(FILLED), 4)

    def test_view_shows_the_log_only_for_the_same_routine(self):
        shown = memory.view(FILLED, "essence-analogy")
        self.assertIn("[2.4] the essence", shown)
        self.assertNotIn("[1.1] answer one", shown)
        self.assertIn("Run 1 · five-whys", shown)
        self.assertNotIn("[2.4]", memory.view(FILLED, None))

    def test_hook_note_reports_growth_and_its_absence(self):
        path, _ = memory.memory_path(self.work, "s2")
        self.assertIn("not loaded", check_trace.memory_note(self.work, "s2"))
        memory.load("-", "s2", cwd=self.work)
        self.assertIn("did not grow", check_trace.memory_note(self.work, "s2"))
        path.write_text(FILLED, encoding="utf-8")
        self.assertEqual(check_trace.memory_note(self.work, "s2"), "memory 0 → 4")


if __name__ == "__main__":
    unittest.main()
