#!/usr/bin/env python3
"""Routine memory: one local Markdown file per project (git repository) or, outside a project, per conversation.

Every routine loads it before step 1 (`load`, called from the run-rules block) and updates it after the run.
The memory has two layers:

- state: `## Frame`, `## Context`, `## Assumptions`, `## Questions`, `## Answered`, `## Next`; items `- [C3] …`
- log:   `## Runs`, one `### Run N · <routine> · <date> · <problem>` section per run; items `- [N.step] …`

Usage:
    python3 tools/memory.py load <routine-dir or -> <session-id>   print the memory for this run (creates it)
    python3 tools/memory.py path <session-id>                      print the memory file for the current directory
    python3 tools/memory.py count <file>                           print the number of state items

The files live under $THINKING_ROUTINES_HOME (default ~/.thinking-routines)/memory/, never in a repository.

If a clone of a knowledge-bucket library is on this machine ($KNOWLEDGE_BUCKET, ~/knowledge-bucket,
~/Desktop/knowledge-bucket, /home/user/knowledge-bucket), `load` also prints its shelves, so the run can use its
sources. Nothing from the library is stored here; the knowledge-bucket plugin finds this memory the same way.
"""
from __future__ import annotations

import hashlib
import os
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

STATE_SECTIONS = ["Frame", "Context", "Assumptions", "Questions", "Answered", "Next"]
STATE_ITEM_RE = re.compile(r"^- \[[A-Z]\d+\]", re.M)
LOG_ITEM_RE = re.compile(r"^- \[\d+\.\d+(?:r\d+)?\]", re.M)
RUN_RE = re.compile(r"^### Run (\d+) · ([a-z0-9-]+)", re.M)
NO_MEMORY = {"add-routine"}  # creating a routine is not a use of the bank: no memory

SKELETON = """# Routine memory

{key}
Created: {today}

Read by every routine before step 1 and updated after it. State items: `- [<letter><number>] text`;
log items: `- [<run>.<step>] answer in 1-3 lines`. Keep IDs stable; never delete items, mark them instead.

## Frame
## Context
## Assumptions
## Questions
## Answered
## Next
## Runs
"""


def home() -> Path:
    return Path(os.environ.get("THINKING_ROUTINES_HOME", "~/.thinking-routines")).expanduser() / "memory"


def project_root(cwd: Path) -> Path | None:
    """The git repository that contains cwd, if any."""
    try:
        out = subprocess.run(["git", "-C", str(cwd), "rev-parse", "--show-toplevel"],
                             capture_output=True, text=True, timeout=5)
    except (OSError, subprocess.SubprocessError):
        return None
    return Path(out.stdout.strip()) if out.returncode == 0 and out.stdout.strip() else None


def memory_path(cwd: Path, session_id: str) -> tuple[Path, str]:
    """Memory file for a run in cwd: per project inside a git repository, otherwise per conversation."""
    root = project_root(cwd)
    if root is not None:
        digest = hashlib.sha1(str(root).encode()).hexdigest()[:8]
        return home() / "projects" / f"{root.name}-{digest}.md", f"Project: {root}"
    session = re.sub(r"[^A-Za-z0-9-]", "", session_id) or "unknown-session"
    return home() / "conversations" / f"{session}.md", f"Conversation: {session}"


def knowledge_bucket() -> Path | None:
    """A local clone of a knowledge-bucket library (tools/kb.py and TAXONOMY.md); $KNOWLEDGE_BUCKET, if set, is the only place looked at."""
    explicit = os.environ.get("KNOWLEDGE_BUCKET", "")
    paths = [explicit] if explicit else ["~/knowledge-bucket", "~/Desktop/knowledge-bucket", "/home/user/knowledge-bucket"]
    for raw in paths:
        path = Path(raw).expanduser()
        if (path / "tools" / "kb.py").is_file() and (path / "TAXONOMY.md").is_file():
            return path
    return None


def bucket_view(clone: Path) -> str:
    """The library's shelf lines (one per shelf), with the path to read entries from."""
    shelves = [line for line in (clone / "TAXONOMY.md").read_text(encoding="utf-8").splitlines()
               if line.lstrip().startswith("- [")]
    body = "\n".join(shelves) if shelves else "(no shelves yet)"
    return (f"Knowledge bucket: {clone} (shelf · sources · scope; read library/<shelf>/INDEX.md, then entry.md)\n"
            f"{body}")


def count_state(text: str) -> int:
    """Number of state items (the part of the memory that grows with new knowledge)."""
    state = text.split("\n## Runs", 1)[0]
    return len(STATE_ITEM_RE.findall(state))


def view(text: str, routine: str | None) -> str:
    """The state in full; the log in full for runs of `routine`, as headers only for other runs."""
    state, _, runs = text.partition("\n## Runs")
    lines, keep = [], True
    for line in runs.splitlines():
        match = RUN_RE.match(line)
        if match:
            keep = routine is not None and match.group(2) == routine
            lines.append(line if keep else line + "  (log not shown)")
        elif keep and line.strip():
            lines.append(line)
    return state.rstrip() + "\n\n## Runs" + ("\n" + "\n".join(lines) if lines else "\n(no runs yet)")


def load(routine_dir: str, session_id: str, cwd: Path | None = None) -> str:
    """Create the memory if missing, remember its size for the Stop hook, and return the text to show."""
    if Path(routine_dir).name in NO_MEMORY:
        return "This routine uses no memory: write `Builds on: no memory` and skip the memory rules."
    path, key = memory_path(cwd or Path.cwd(), session_id)
    created = not path.exists()
    if created:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(SKELETON.format(key=key, today=date.today().isoformat()), encoding="utf-8")
    text = path.read_text(encoding="utf-8")
    items, runs = count_state(text), len(RUN_RE.findall(text))
    path.with_suffix(".loaded").write_text(f"{items}\n", encoding="utf-8")
    routine = None if routine_dir in ("", "-") else Path(routine_dir).name
    head = (f"Memory file: {path}\n{key} · state items: {items} · runs: {runs}"
            + (" · created now (empty)" if created else ""))
    shown = f"{head}\n\n````markdown\n{view(text, routine)}\n````"
    clone = knowledge_bucket()
    return shown + ("\n\n" + bucket_view(clone) if clone else "")


def main(argv: list[str]) -> int:
    if len(argv) >= 3 and argv[0] == "load":
        try:
            print(load(argv[1], argv[2]))
        except OSError as exc:  # never block a run: it can go on without memory
            print(f"Memory unavailable ({exc}); run without it.")
        return 0
    if len(argv) == 2 and argv[0] == "path":
        print(memory_path(Path.cwd(), argv[1])[0])
        return 0
    if len(argv) == 2 and argv[0] == "count":
        print(count_state(Path(argv[1]).read_text(encoding="utf-8")))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
