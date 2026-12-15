---
name: run-routine
description: Run or resume a routine from the thinking-routines bank by its name. Use only when the user names a routine of the bank (or says "the routine") and asks to run or continue it.
argument-hint: <routine-name> [problem, or empty to use the conversation]
allowed-tools: Read(/${CLAUDE_PLUGIN_ROOT}/**), Write(~/.thinking-routines/memory/**), Edit(~/.thinking-routines/memory/**), Bash(python3 "${CLAUDE_SKILL_DIR}/../../tools/memory.py" load:*), Read(~/knowledge-bucket/**), Read(~/Desktop/knowledge-bucket/**), Read(//home/user/knowledge-bucket/**)
---

# Run a routine

A routine is an **algorithm only**: an ordered list of questions with loops and branches. It contains no problem.
The problem and all its context come from **the current conversation**. The routine decides *what* to ask and
*in which order*; the conversation supplies *what about*.

Paths: the routine bank is `${CLAUDE_SKILL_DIR}/..` (one folder per routine); the index is `${CLAUDE_SKILL_DIR}/../../INDEX.md`.

Arguments: $ARGUMENTS

## 1. Choose the routine

- A routine invoked directly (e.g. `/five-whys`) carries the essential rules and its memory in its own
  `## How to run` block (generated from `templates/RUN_RULES.md`); this file is then needed only for §4.
- Otherwise the first argument is the routine name: read `${CLAUDE_SKILL_DIR}/../<name>/SKILL.md`.
  If the name is missing or unknown, read the index and use the `suggest-routine` skill instead.
- Read the routine's `SKILL.md` in full. Then read all of its `step-guides/` files, and every `references/` file its
  `## References` section lists, at once, before step 1 (so that no tool call falls between two answers). Do **not** read `SOURCE.md`.
  Its `## How to run` block applies; its `!` line is not executed when read, so use the memory loaded below.
- Memory of this project or conversation (§4), loaded for this run; logs of earlier runs show as headers only,
  so read the memory file's `### Run … · <name>` sections before step 1 if any exist:

!`python3 "${CLAUDE_SKILL_DIR}/../../tools/memory.py" load - "${CLAUDE_SESSION_ID}"`

## 2. Frame the problem from the conversation

- The problem is the text after the routine name, if any; otherwise the problem being discussed in this conversation.
- Before step 1, write `Routine: <name>` on its own line, then `Problem: <the problem in one sentence>`, then
  `Builds on: <the memory's current frame and the items you will use, by ID; or "empty memory">`, followed by
  the items the routine's `## Input` asks for, each taken from the conversation.
- Ask the user only if the conversation does not contain the problem or a required input, or if it holds several
  candidate problems. Otherwise state your framing and proceed; the user can correct it.
- Use everything already known in the conversation (facts, files, earlier findings) when answering the steps.
  Do not ask the user for what the conversation already says.

## 3. Execute the step map

The `## Steps` section is the step map. Its syntax:

```
1. <question>
   Done when: <condition>
2. <question>                          → step-guides/02-<slug>.md
   REPEAT 2 UNTIL <condition> (MAX 5)
3. <question>
   IF <condition> GOTO 5
   IF <condition> GOTO 1 (MAX 2)
   IF <condition> GOTO END
```

| element | meaning |
|---|---|
| `N. <question>` | step N; answer exactly this question, about the framed problem |
| `→ step-guides/NN-<slug>.md` | read this file (in the routine's folder) before step 1, with the other guides, and follow it **at step N** |
| `Done when:` | do not leave the step until this holds |
| `REPEAT a UNTIL c (MAX k)` / `REPEAT a-b UNTIL c (MAX k)` | written under step b (or a). After finishing it: if `c` is false and fewer than `k` rounds are done, go back to step a. After `k` rounds continue and note that MAX was reached |
| `IF c GOTO N` / `IF c GOTO END` | after finishing the step: if `c` holds, jump to step N or to the output |
| `IF c GOTO N (MAX k)` | a jump back (N ≤ current step) always has a MAX: taken at most `k` times per run; after that, continue forward and note it. Jumping back into a `REPEAT` range starts its round count again |

Rules for every step:

- Steps run in order unless a `REPEAT` or `IF` sends you elsewhere. Never skip, merge or reorder.
- Heading per answer: `### N. <short name>`; for repeated steps `### N (round r)`.
- If a step does not apply, write `Not applicable:` with a one-sentence reason and continue.
- If a step needs information only the user has, stop and ask; continue from the same step.
- If a step needs information you can get yourself (read a file, run a command, search), get it.
- Later steps use earlier answers; quote them briefly.
- **Interactive mode** (the user asks for it, or the routine's frontmatter says `mode: interactive`): show one step,
  wait for the user's answer, then continue.

## 4. Memory

Every run reads and grows one memory: a local Markdown file per project (the git repository the session works in) or,
outside a project, per conversation. `tools/memory.py load` finds or creates it, shows it before step 1 and names its
path; it lives under `~/.thinking-routines/memory/`, never in a repository. Only running a routine creates it.

```
## Frame         - [F2] the current framing of the problem (- [F1] … (superseded by F2))
## Context       - [C1] term, distinction or fact, with what it means here; a knowledge-bucket source as
                   - [C2] kb-0007: what the source adds here
## Assumptions   - [A1] assumption · supported | unsupported | unknown
## Questions     - [Q1] open question only the user can answer, most decisive first
## Answered      - [Q1] question → the user's answer
## Next          - [N1] next action or next routine
## Runs
### Run 3 · <routine> · <YYYY-MM-DD> · <problem in one line>
- [3.1] the answer to step 1 in 1-3 lines   (repeats: [3.2r2])
```

- **Knowledge bucket:** if the loader shows one, fitting sources are read before step 1 and named by kb ID; the
  knowledge-bucket plugin's `/kb-push` later turns this memory into a conversation entry linked to those sources.
- **Before step 1:** write `Builds on:` from the state. Move questions the user has answered in the conversation
  since the last run to `## Answered`. Start from the current frame.
- **During the run:** use the items by ID. Where this routine answered the same step in an earlier run, build on that
  answer or contest it; do not repeat it.
- **After the last step:** edit the file. Add only what is new: a new frame (mark the old one superseded), new
  context, assumptions with their status (change a status when the run tested it), new questions, next steps. Append
  `### Run <n>` with every executed step's answer condensed to 1–3 lines. IDs continue from the highest; never
  delete or renumber. The Stop hook compares the number of state items with the number at load.
- **Turn ends mid-run** (you ask the user, or the user pauses): first write the answers so far as
  `### Run <n> … (in progress)`. To resume ("continue the routine"), read that section and continue after its
  last step; remove `(in progress)` when finished.

## 5. Finish

Update the memory (§4), then produce the result exactly as the routine's `## Output` describes.

Then write the **trace** as the very last line: the step numbers in the order they were executed, one entry per
round, then `END`, e.g. `Trace: 1 2 2 2 3 4 5 END`. Write it from what you actually did, not from the step map.
A run that stopped early through `IF … GOTO END` ends its trace there. The plugin checks the trace against the step
map when you finish (see `tools/check_trace.py`) and shows the user whether every step was executed.
