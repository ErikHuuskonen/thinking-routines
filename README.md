# thinking-routines

Thinking routines collected from books and videos and rewritten so that Claude can execute them step by step:
every routine is an ordered list of questions, with explicit loops and branches.

- **Index:** [`INDEX.md`](INDEX.md), one line per routine
- **Format:** each routine is `routines/<name>/SKILL.md` (a step map), with optional `steps/` files for long steps
  and a `SOURCE.md`
- **Instructions for Claude:** [`CLAUDE.md`](CLAUDE.md) and the skills in [`.claude/skills/`](.claude/skills/)

Usage in Claude Code: open the repo and ask e.g. "run five-whys on this problem: …". Runs keep their state in
`.runs/` (not committed), so long routines can be resumed.

Check the format and rebuild the index: `python3 tools/build_index.py`.
