"""Tests for tools/check_trace.py against the routines in skills/."""
import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import check_trace  # noqa: E402


def run_text(name: str, trace: str, headings: list[int] | None = None) -> str:
    """A minimal routine answer: marker, one heading per step, trace line."""
    steps = headings if headings is not None else sorted({int(x) for x in trace.split() if x.isdigit()})
    body = "\n".join(f"### {n}. answer\ntext" for n in steps)
    return f"Routine: {name}\nProblem: x\n\n{body}\n\nTrace: {trace}\n"


class FiveWhysTraceTests(unittest.TestCase):
    """five-whys: REPEAT 2 (MAX 7) and a backward GOTO 2 (MAX 2) from step 3."""

    def verdict(self, trace, headings=None):
        return check_trace.report(run_text("five-whys", trace, headings))

    def test_valid_run_with_loop(self):
        text, warn = self.verdict("1 2 2 2 3 4 5 END")
        self.assertFalse(warn, text)
        self.assertIn("5/6 steps", text)

    def test_foundation_path_skips_the_fix(self):
        text, warn = self.verdict("1 2 2 2 3 6 END")
        self.assertFalse(warn, text)
        self.assertIn("skipped by branch: 4, 5", text)

    def test_skipped_step_is_reported(self):
        text, warn = self.verdict("1 2 4 5 END")
        self.assertTrue(warn)
        self.assertIn("2 → 4", text)

    def test_unfinished_run_is_reported(self):
        self.assertTrue(self.verdict("1 2 3")[1])

    def test_repeat_over_max_is_reported(self):
        text, warn = self.verdict("1 " + "2 " * 8 + "3 4 5 END")
        self.assertTrue(warn)
        self.assertIn("MAX is 7", text)

    def test_backward_goto_within_max_is_valid(self):
        self.assertFalse(self.verdict("1 2 3 2 3 4 5 END")[1])

    def test_backward_goto_over_max_is_reported(self):
        text, warn = self.verdict("1 2 3 2 3 2 3 2 3 4 5 END")
        self.assertTrue(warn)
        self.assertIn("GOTO 2", text)

    def test_missing_answer_heading_is_reported(self):
        text, warn = self.verdict("1 2 3 4 5 END", headings=[1, 2, 4, 5])
        self.assertTrue(warn)
        self.assertIn("heading for step(s) 3", text)

    def test_early_end_is_not_allowed_without_goto_end(self):
        self.assertTrue(self.verdict("1 2 3 END")[1])


class PreMortemTraceTests(unittest.TestCase):
    """pre-mortem: IF … GOTO 9 from step 6 skips steps 7 and 8."""

    def test_forward_branch_reports_skipped_steps(self):
        text, warn = check_trace.report(run_text("pre-mortem", "1 2 3 4 5 6 9 END"))
        self.assertFalse(warn, text)
        self.assertIn("skipped by branch: 7, 8", text)


class RoutineNameTests(unittest.TestCase):
    """The 'Routine:' line may name the folder, 'plugin:folder' or the routine's title."""

    def test_folder_prefixed_and_title_forms_resolve(self):
        for label in ("five-whys", "`thinking-routines:five-whys`", "Five Whys", "**Five whys**"):
            self.assertEqual(check_trace.resolve_name(label), "five-whys", label)

    def test_title_with_apostrophe_is_checked(self):
        verdict, _ = check_trace.report(run_text("Polya's four phases", "1 2 3 4 5 6 7 13 14 15 16 17 END"))
        self.assertTrue(verdict.startswith("✓ polya-four-phases"), verdict)

    def test_unknown_label_resolves_to_none(self):
        self.assertIsNone(check_trace.resolve_name("Not a routine"))


class InProgressAndHookTests(unittest.TestCase):
    """No trace yet, unknown routines, and the Stop hook entry point."""

    def test_no_trace_reports_progress(self):
        text, warn = check_trace.report("Routine: five-whys\n### 1. a\n### 2. b\n")
        self.assertFalse(warn)
        self.assertIn("in progress, answered steps 1, 2 of 6", text)

    def test_unknown_routine_is_ignored(self):
        self.assertIsNone(check_trace.report("Routine: no-such-routine\nTrace: 1 END\n"))

    def test_hook_prints_system_message_for_routine_turn(self):
        entries = [
            {"type": "user", "message": {"role": "user", "content": "/five-whys disk full"}},
            {"type": "assistant", "message": {"content": [{"type": "text", "text": run_text("five-whys", "1 2 3 4 5 END")}]}},
        ]
        output = self.run_hook(entries)
        self.assertIn("✓ five-whys", json.loads(output)["systemMessage"])

    def test_hook_is_silent_for_unrelated_turn(self):
        entries = [
            {"type": "user", "message": {"role": "user", "content": "/five-whys disk full"}},
            {"type": "assistant", "message": {"content": [{"type": "text", "text": run_text("five-whys", "1 2 3 4 5 END")}]}},
            {"type": "user", "message": {"role": "user", "content": "thanks, now something else"}},
            {"type": "assistant", "message": {"content": [{"type": "text", "text": "Sure."}]}},
        ]
        self.assertEqual(self.run_hook(entries), "")

    def run_hook(self, entries):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "t.jsonl"
            path.write_text("\n".join(json.dumps(e) for e in entries), encoding="utf-8")
            stdin, out = sys.stdin, io.StringIO()
            sys.stdin = io.StringIO(json.dumps({"transcript_path": str(path)}))
            try:
                with redirect_stdout(out):
                    check_trace.main(["--hook"])
            finally:
                sys.stdin = stdin
            return out.getvalue().strip()


if __name__ == "__main__":
    unittest.main()
