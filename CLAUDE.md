# CLAUDE.md: thinking-routines

A collection of **thinking routines**: workflow-style methods collected from books and videos, rewritten so that
Claude can execute them step by step. Every routine is an ordered list of questions, answered in order.

## Where to look (cheapest first)

1. [`INDEX.md`](INDEX.md): one line per routine. Read this to choose a routine; do not open routine folders to browse.
2. `routines/<name>/SKILL.md`: the routine itself (purpose, input, step map, output). Read only the chosen one.
3. `routines/<name>/steps/*.md`: long instructions for single steps. Read only when the step map links to it, and only at that step.
4. `routines/<name>/SOURCE.md`: source and interpretations. Not needed to run a routine.

## What to do

- **Run a routine:** use the skill [`run-routine`](.claude/skills/run-routine/SKILL.md). It defines the step map syntax,
  loops, branches and the run state file in `.runs/`.
- **Add a routine from a book, video or notes:** use the skill [`add-routine`](.claude/skills/add-routine/SKILL.md).
- **After any change under `routines/`:** run `python3 tools/build_index.py`, which rewrites `INDEX.md` and fails on
  format errors. `python3 tools/build_index.py --check` only checks (also run in CI).

## Layout

| path | contents |
|---|---|
| `INDEX.md` | generated index; never edit by hand |
| `routines/<name>/SKILL.md` | one routine; folder name = `name` in frontmatter (lowercase, hyphens) |
| `routines/<name>/steps/NN-<slug>.md` | optional long instructions for step NN |
| `routines/<name>/SOURCE.md` | source, interpretations |
| `templates/` | templates for `SKILL.md`, step files and `SOURCE.md` |
| `tools/build_index.py` | index generator and format checker (Python 3 standard library only) |
| `.runs/` | state of runs in progress; gitignored, never committed |

## Rules

- The repo is **public**. Routines are written in our own words; no long quotations from sources. No personal run data in git.
- Routine files are in English. Reply to the user in their language.
- Changes are committed directly to `main` (owner's decision, 14.12.2026). Commit messages: `routine: <name>` for a new
  routine, `change: …` for anything else.
