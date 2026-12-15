# CLAUDE.md: thinking-routines

A **routine bank**: thinking routines collected from books, videos and practice. A routine is an **algorithm only**:
an ordered list of questions with explicit loops and branches. It holds no problem and no context. When a routine is
run, the problem and its context come from the current conversation; the routine decides what to ask and in which order.

The repo is a Claude Code **plugin** (`.claude-plugin/`). Installed, every routine is a slash command in any project.

## Using the bank (in any project, plugin installed)

| want | how |
|---|---|
| run a known routine | `/five-whys` (or `/thinking-routines:five-whys`), optionally followed by the problem |
| get a suggestion for the current problem | ask "which routine fits this?" or `/thinking-routines:suggest-routine` |
| run any routine by name | `/thinking-routines:run-routine <name>` |
| add a routine | `/add-routine <material>` (the user must give the material; needs a local clone of this repo) |

## Layout

| path | contents |
|---|---|
| `.claude-plugin/plugin.json`, `marketplace.json` | plugin manifest; this repo is also its own marketplace (`source: "./"`) |
| `INDEX.md` | generated, one line per routine (with *needs → output*). Never edit by hand |
| `PROBLEM_MAP.md` | generated from each routine's `needs:`, `output-kind:`, `signals:` and `docs/VOCABULARY.md`: routines by the output they produce, chains, signals, and gaps (outputs nothing produces). What `suggest-routine` reads. Never edit by hand |
| `docs/VOCABULARY.md` | the fixed terms for what routines need and produce, and which term counts as which |
| `skills/run-routine/` | engine: step map syntax, framing the problem from the conversation, loops, state |
| `skills/suggest-routine/` | frames the current problem as *have → need*, finds routines (or a chain of up to three) in `PROBLEM_MAP.md` that produce the need, and logs unmet needs to `~/.thinking-routines/gaps.md` |
| `skills/add-routine/` | the meta-routine: turns the method in user-given material into a new routine (itself a routine, listed in `INDEX.md`); any material (tutorial, argument, news, poem …) is read through three lenses; a `thinking` method becomes questions only, a `making` process or a `practice` also gets `references/` |
| `skills/<name>/SKILL.md` | one routine: frontmatter, run-rules block, purpose, input, step map, output |
| `skills/<name>/step-guides/NN-<slug>.md` | optional long instructions for step NN; all guides are read before step 1 and applied at their step (a tool call between answers made models answer in hidden thinking) |
| `skills/<name>/references/*.md` | only for `kind: making` or `practice`: criteria, rules of thumb, anti-patterns and weak → good examples, in our own words; listed under `## References`, read before step 1, the result is checked against them |
| `skills/<name>/SOURCE.md` | source, **move map** (one row per step: which source move it performs, explicit or inferred), interpretations; not read when running |
| `docs/THEORY.md` | why routines look the way they do (proceduralization, thinking routines, scaffolding …) |
| `templates/` | templates for `SKILL.md`, step files, `SOURCE.md` and the `references/` files of a making routine; `RUN_RULES.md` is the run-rules block copied into every routine (edit it there, then run `build_index.py`) |
| `tools/build_index.py` | rebuilds `INDEX.md` and `PROBLEM_MAP.md`, checks every routine incl. the move map and vocabulary terms (`--check` only checks; runs in CI) |
| `tools/memory.py` | finds, creates and shows a run's memory (called from every routine's run-rules block) |
| `tools/check_trace.py` | checks a run's `Trace:` line against the step map; also `python3 tools/check_trace.py <file>` |
| `hooks/hooks.json` | Stop hook: after a turn that worked on a routine, shows `✓ name: n/n steps, path valid` or `⚠ …` |
| `tests/` | unit tests for the tools (`python3 -m unittest discover -s tests`; runs in CI) |

## Working in this repo

- After any change under `skills/`: `python3 tools/build_index.py`, then `claude plugin validate .`.
- Test the plugin without installing: `claude --plugin-dir <a copy of the repo>`. Claude Code blocks edits inside a
  loaded plugin folder, so do not load the plugin from the clone you are editing (e.g. when running `/add-routine`).
- A routine must never contain content from the conversation it came from (names, projects, data, findings).
- Every routine has `disable-model-invocation: true` (runs only when asked; discovery goes through `suggest-routine`) and
  the `allowed-tools` line of the template: it may read the engine and its step files, and write its run state, without
  a permission prompt. Memory lives in `~/.thinking-routines/memory/` because Claude Code protects `~/.claude/` from such writes.
- **Memory** (`tools/memory.py`, run-routine §4): running a routine loads or creates one local memory per project (git
  repository) or, outside a project, per conversation; the run builds on it and adds to it. Never in a repository;
  adding or suggesting a routine never creates it.
- **With knowledge-bucket** (a separate, private plugin and library): if a clone is on the machine, the memory loader
  also shows its shelves, a run reads fitting sources and names them by kb ID, and the memory records them; the
  knowledge-bucket plugin's `/kb-push` then turns the memory into a conversation entry linked to those sources. The
  memory's location rule is shared with knowledge-bucket's `tools/locate.py`: keep the two in step. Nothing from the
  library is ever written into this public repository.

## Run verification

The engine writes `Routine: <name>` before step 1, a `### N.` heading per answer, and `Trace: 1 2 2 3 … END` last.
The Stop hook checks that the trace is a path the step map allows (no skipped or reordered steps, loops within `MAX`)
and that every traced step has an answer heading. After a finished run it also compares the memory's state items with
the number at load (`memory 4 → 11`, or `⚠ memory did not grow`). It checks the path and growth, not the quality of the answers.

## Rules

- The repo is **public**. Routines are written in our own words; no long quotations from sources.
- Routine files are in English. Reply to the user in their language.
- Changes are committed directly to `main` (owner's decision, 14.12.2026). Commit messages: `routine: <name>` for a new
  routine, `change: …` for anything else. Bump `version` in `.claude-plugin/plugin.json` with every push that changes
  `skills/` (installed copies update only on a new version).
