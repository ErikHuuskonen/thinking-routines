#!/usr/bin/env python3
"""Check that a routine run executed its steps along a path the step map allows.

The engine (skills/run-routine) writes `Routine: <name>` before step 1, a `### N.` heading per answer and, last,
`Trace: 1 2 2 3 4 END`. This script compares the trace with the routine's step map and reports in one line.

Usage:
    python3 tools/check_trace.py FILE      FILE is a text file or a Claude Code transcript (.jsonl); exit 1 on a warning
    python3 tools/check_trace.py --hook    Stop hook: reads the hook JSON on stdin, prints {"systemMessage": …}

Standard library only. In hook mode it never fails the session: any error is swallowed.
"""
from __future__ import annotations

import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_index import IF_RE, REPEAT_RE, ROUTINES, STEP_RE, split_sections  # noqa: E402
from memory import NO_MEMORY, count_state, memory_path  # noqa: E402

ROUTINE_RE = re.compile(r"^\s*\**Routine:?\**:?\s*(.+?)\s*$", re.M)
TRACE_RE = re.compile(r"^\s*\**Trace:?\**:?\s*`?([0-9 ,→>END\-]+?)`?\s*$", re.M)


@dataclass
class StepMap:
    """Steps of one routine and the control lines written under each step."""

    count: int = 0
    repeats: dict[int, tuple[int, int]] = field(default_factory=dict)  # last step -> (first step, MAX)
    jumps: dict[int, list[tuple[str, int | None]]] = field(default_factory=dict)  # step -> [(target, MAX)]


def _norm(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", text.lower())


def resolve_name(label: str) -> str | None:
    """Folder name of the routine a 'Routine:' line names: folder name, 'plugin:name' or its '# Title'."""
    label = label.strip("`* ").split(":")[-1].strip("`* ")
    if (ROUTINES / label / "SKILL.md").is_file():
        return label
    wanted = _norm(label)
    for skill in sorted(ROUTINES.glob("*/SKILL.md")):
        title = re.search(r"^# (.+)$", skill.read_text(encoding="utf-8"), re.M)
        if wanted in (_norm(skill.parent.name), _norm(title.group(1)) if title else None):
            return skill.parent.name
    return None


def load_map(name: str) -> StepMap | None:
    """Parse skills/<name>/SKILL.md into a StepMap; None if there is no such routine."""
    path = ROUTINES / name / "SKILL.md"
    if not path.is_file():
        return None
    text = path.read_text(encoding="utf-8")
    body = text.split("\n---\n", 1)[1] if text.startswith("---\n") else text
    step_map, step = StepMap(), 0
    for raw in split_sections(body).get("Steps", []):
        line = raw.strip()
        match = STEP_RE.match(line) if not raw.startswith(" ") else None
        if match:
            step = int(match.group(1))
            step_map.count = step
            continue
        repeat = REPEAT_RE.match(line)
        if repeat and step:
            step_map.repeats[step] = (int(repeat.group(1)), int(repeat.group(3)))
        branch = IF_RE.match(line)
        if branch and step:
            limit = int(branch.group(2)) if branch.group(2) else None
            step_map.jumps.setdefault(step, []).append((branch.group(1), limit))
    return step_map


def parse_trace(raw: str) -> list[str]:
    """'1 2 2 → 3, END' -> ['1', '2', '2', '3', 'END']."""
    return re.findall(r"\d+|END", raw)


def check_path(trace: list[str], step_map: StepMap) -> list[str]:
    """Return problems with the trace as a path through the step map (empty list = valid)."""
    problems: list[str] = []
    if not trace or trace[0] != "1":
        problems.append("the trace does not start at step 1")
    if not trace or trace[-1] != "END":
        problems.append("the trace does not end with END (run not finished?)")
    rounds: dict[int, int] = {}
    taken: dict[tuple[int, str], int] = {}
    for prev, nxt in zip(trace, trace[1:]):
        if prev == "END":
            problems.append("steps were run after END")
            break
        s = int(prev)
        targets = dict(step_map.jumps.get(s, []))
        if nxt == "END":
            if s != step_map.count and "END" not in targets:
                problems.append(f"ended after step {s}, but the step map allows END only after step {step_map.count}")
            continue
        t = int(nxt)
        if not 1 <= t <= step_map.count:
            problems.append(f"step {t} does not exist")
        elif t == s + 1:
            continue
        elif s in step_map.repeats and step_map.repeats[s][0] == t:
            rounds[s] = rounds.get(s, 1) + 1
            if rounds[s] > step_map.repeats[s][1]:
                problems.append(f"REPEAT at step {s} ran {rounds[s]} rounds, MAX is {step_map.repeats[s][1]}")
        elif nxt in targets:
            limit = targets[nxt]
            taken[(s, nxt)] = taken.get((s, nxt), 0) + 1
            if t <= s:
                rounds.clear()
                if limit is not None and taken[(s, nxt)] > limit:
                    problems.append(f"GOTO {t} from step {s} taken {taken[(s, nxt)]} times, MAX is {limit}")
        else:
            problems.append(f"{s} → {t} is not allowed by the step map (skipped or reordered steps)")
    return problems


def answered_steps(text: str) -> set[int]:
    """Step numbers that have an answer heading like '### 3. …' or '### 2 (round 2)'."""
    return {int(n) for n in re.findall(r"^#{2,4}\s*(?:Step\s+)?(\d+)\b", text, re.M)}


def report(text: str) -> tuple[str, bool] | None:
    """One-line verdict for the last routine run in `text`; None if no routine run is found."""
    markers = list(ROUTINE_RE.finditer(text))
    if not markers:
        return None
    name = resolve_name(markers[-1].group(1))
    step_map = load_map(name) if name else None
    if step_map is None or step_map.count == 0:
        return None
    run = text[markers[-1].end():]
    answered = answered_steps(run)
    traces = TRACE_RE.findall(run)
    if not traces:
        done = ", ".join(map(str, sorted(answered))) or "none"
        return f"… {name}: in progress, answered steps {done} of {step_map.count} (no trace yet)", False
    trace = parse_trace(traces[-1])
    problems = check_path(trace, step_map)
    visited = {int(x) for x in trace if x != "END"}
    unanswered = sorted(visited - answered)
    if unanswered:
        problems.append(f"no answer heading for step(s) {', '.join(map(str, unanswered))}")
    skipped = sorted(set(range(1, step_map.count + 1)) - visited)
    if problems:
        return f"⚠ {name}: " + "; ".join(problems) + f". Trace: {' '.join(trace)}", True
    note = f", skipped by branch: {', '.join(map(str, skipped))}" if skipped else ""
    loops = len(trace) - 1 - len(visited)
    loop_note = f", {loops} extra round(s)" if loops > 0 else ""
    return f"✓ {name}: {len(visited)}/{step_map.count} steps, path valid{loop_note}{note}", False


def transcript_text(path: Path, last_turn_only: bool) -> str:
    """Assistant text from a Claude Code .jsonl transcript (all of it, or only since the last user prompt)."""
    chunks: list[str] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        try:
            entry = json.loads(line)
        except json.JSONDecodeError:
            continue
        message = entry.get("message") or {}
        content = message.get("content")
        if entry.get("type") == "user" and last_turn_only:
            is_prompt = isinstance(content, str) or any(
                isinstance(c, dict) and c.get("type") == "text" for c in content or []
            )
            if is_prompt:
                chunks = []
        if entry.get("type") == "assistant" and isinstance(content, list):
            chunks += [c.get("text", "") for c in content if isinstance(c, dict) and c.get("type") == "text"]
    return "\n".join(chunks)


def memory_note(cwd: Path, session_id: str) -> str:
    """How the memory changed during the run: state items at load (from the .loaded marker) and now."""
    path, _ = memory_path(cwd, session_id)
    marker = path.with_suffix(".loaded")
    if not path.is_file() or not marker.is_file():
        return "⚠ memory was not loaded"
    before = int(marker.read_text(encoding="utf-8").strip() or 0)
    after = count_state(path.read_text(encoding="utf-8"))
    if after > before:
        return f"memory {before} → {after}"
    return f"⚠ memory did not grow ({before} → {after}): saved? or nothing new from this routine"


def hook() -> None:
    """Stop hook: report only if the turn that just ended worked on a routine."""
    try:
        payload = json.load(sys.stdin)
        path = Path(payload["transcript_path"]).expanduser()
        last_turn = transcript_text(path, last_turn_only=True)
        if not (ROUTINE_RE.search(last_turn) or TRACE_RE.search(last_turn) or answered_steps(last_turn)):
            return
        verdict = report(transcript_text(path, last_turn_only=False))
        if verdict:
            message = verdict[0]
            marker = ROUTINE_RE.findall(last_turn)
            name = resolve_name(marker[-1]) if marker else None
            if TRACE_RE.search(last_turn) and name not in NO_MEMORY:
                message += " · " + memory_note(Path(payload.get("cwd") or "."), payload.get("session_id", ""))
            print(json.dumps({"systemMessage": message}))
    except Exception:  # never break the user's session
        return


def main(argv: list[str]) -> int:
    """CLI entry point."""
    if argv[:1] == ["--hook"]:
        hook()
        return 0
    if len(argv) != 1:
        print(__doc__)
        return 2
    path = Path(argv[0])
    text = transcript_text(path, False) if path.suffix == ".jsonl" else path.read_text(encoding="utf-8")
    verdict = report(text)
    if verdict is None:
        print("no routine run found (missing 'Routine: <name>' line?)")
        return 1
    print(verdict[0])
    return 1 if verdict[1] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
