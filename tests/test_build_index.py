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
                self.assertIn(f"step {int(guide.name[:2])}", guide.read_text(encoding="utf-8"))
            self.assertEqual(build_index.load(folder).errors, [])


class ReferencesTests(unittest.TestCase):
    """A making routine lists its references/ files; the checker keeps the list and the folder in step."""

    def copy_five_whys(self, tmp: str) -> Path:
        source = build_index.ROUTINES / "five-whys"
        folder = Path(tmp) / "five-whys"
        (folder / "step-guides").mkdir(parents=True)
        for name in ("SKILL.md", "SOURCE.md"):
            (folder / name).write_text((source / name).read_text(encoding="utf-8"), encoding="utf-8")
        for guide in (source / "step-guides").iterdir():
            (folder / "step-guides" / guide.name).write_text(guide.read_text(encoding="utf-8"), encoding="utf-8")
        return folder

    def set_kind(self, folder: Path, kind: str, references: str | None) -> None:
        skill = folder / "SKILL.md"
        text = skill.read_text(encoding="utf-8").replace("\ntags:", f"\nkind: {kind}\ntags:", 1)
        if references is not None:
            text = text.replace("\n## Output", f"\n## References\n\n{references}\n\n## Output", 1)
        skill.write_text(text, encoding="utf-8")

    def test_thinking_routine_without_references_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = self.copy_five_whys(tmp)
            self.set_kind(folder, "thinking", None)
            self.assertEqual(build_index.load(folder).errors, [])

    def test_making_routine_needs_listed_criteria(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = self.copy_five_whys(tmp)
            self.set_kind(folder, "making", None)
            self.assertTrue(any("references/criteria.md" in e for e in build_index.load(folder).errors))

    def test_listed_files_must_exist_and_existing_files_must_be_listed(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = self.copy_five_whys(tmp)
            self.set_kind(folder, "making", "- references/criteria.md: what a good result satisfies")
            self.assertTrue(any("does not exist" in e for e in build_index.load(folder).errors))
            (folder / "references").mkdir()
            (folder / "references" / "criteria.md").write_text("# Criteria\n", encoding="utf-8")
            self.assertEqual(build_index.load(folder).errors, [])
            (folder / "references" / "examples.md").write_text("# Examples\n", encoding="utf-8")
            self.assertTrue(any("not listed" in e for e in build_index.load(folder).errors))

    def test_practice_routine_needs_listed_criteria(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = self.copy_five_whys(tmp)
            self.set_kind(folder, "practice", None)
            self.assertTrue(any("kind: practice needs" in e for e in build_index.load(folder).errors))

    def test_unknown_kind_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = self.copy_five_whys(tmp)
            self.set_kind(folder, "doing", None)
            self.assertTrue(any("kind" in e for e in build_index.load(folder).errors))

    def test_index_marks_making_routines(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = self.copy_five_whys(tmp)
            self.set_kind(folder, "making", "- references/criteria.md: what a good result satisfies")
            (folder / "references").mkdir()
            (folder / "references" / "criteria.md").write_text("# Criteria\n", encoding="utf-8")
            self.assertIn("· making ·", build_index.render([build_index.load(folder)]))


class ProblemMapTests(unittest.TestCase):
    """needs/output-kind/signals use the vocabulary, and PROBLEM_MAP.md finds routines by output and chains them."""

    VOCAB = {
        "observed-problem": ("a failure that happened", []),
        "root-cause": ("an actionable cause", ["problem-statement"]),
        "problem-statement": ("what is sought", ["goal"]),
        "goal": ("what should exist", []),
        "solution": ("an answer", []),
        "decision": ("a choice", []),
    }

    def routine(self, name: str, needs: str, output: str, signals: str = '["a signal"]') -> "build_index.Routine":
        r = build_index.Routine(Path("/tmp") / name)
        r.meta.update({"needs": needs, "output-kind": output, "signals": signals})
        return r

    def test_parse_list_handles_terms_and_quoted_phrases(self):
        self.assertEqual(build_index.parse_list("[a, b-c]"), ["a", "b-c"])
        self.assertEqual(build_index.parse_list('["x, y", "z"]'), ["x, y", "z"])
        self.assertEqual(build_index.parse_list("a, b"), [])

    def test_vocabulary_file_parses_with_counts_as(self):
        vocab = build_index.load_vocabulary()
        self.assertIn("root-cause", vocab)
        self.assertIn("problem-statement", vocab["root-cause"][1])

    def test_all_routines_declare_known_terms(self):
        vocab = build_index.load_vocabulary()
        for skill in build_index.ROUTINES.glob("*/SKILL.md"):
            if skill.parent.name in build_index.ENGINE_SKILLS:
                continue
            with self.subTest(routine=skill.parent.name):
                r = build_index.Routine(skill.parent)
                build_index.parse_frontmatter(skill.read_text(encoding="utf-8"), r)
                build_index.check_map_fields(r, vocab)
                self.assertEqual(r.errors, [])

    def test_unknown_or_missing_terms_are_reported(self):
        r = self.routine("x", "[nonsense]", "[]", "[]")
        build_index.check_map_fields(r, self.VOCAB)
        joined = " ".join(r.errors)
        self.assertIn("unknown term 'nonsense'", joined)
        self.assertIn("output-kind: is missing", joined)
        self.assertIn("signals: is missing", joined)

    def test_counts_as_is_one_level_only(self):
        self.assertTrue(build_index.satisfies("root-cause", "problem-statement", self.VOCAB))
        self.assertFalse(build_index.satisfies("root-cause", "goal", self.VOCAB))

    def test_map_lists_producers_chains_and_gaps(self):
        routines = [
            self.routine("why", "[observed-problem]", "[root-cause]"),
            self.routine("solve", "[problem-statement]", "[solution]"),
        ]
        text = build_index.render_map(routines, self.VOCAB)
        self.assertIn("| problem-statement | what is sought | why (as root-cause) | why: observed-problem |", text)
        self.assertIn("- why → solve (root-cause counts as problem-statement)", text)
        self.assertIn("| decision | a choice | — | — |", text)


if __name__ == "__main__":
    unittest.main()
