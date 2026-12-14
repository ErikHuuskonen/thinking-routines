---
name: run-routine
description: Run or resume a routine from the thinking-routines bank by its name. Use only when the user names a routine of the bank (or says "the routine") and asks to run or continue it.
argument-hint: <routine-name> [problem, or empty to use the conversation]
allowed-tools: Read(/${CLAUDE_PLUGIN_ROOT}/**), Write(~/.thinking-routines/runs/**), Edit(~/.thinking-routines/runs/**)
---

# Run a routine

A routine is an **algorithm only**: an ordered list of questions with loops and branches. It contains no problem.
The problem and all its context come from **the current conversation**. The routine decides *what* to ask and
*in which order*; the conversation supplies *what about*.

Paths: the routine bank is `${CLAUDE_SKILL_DIR}/..` (one folder per routine); the index is `${CLAUDE_SKILL_DIR}/../../INDEX.md`.

Arguments: $ARGUMENTS

## 1. Choose the routine

- A routine invoked directly (e.g. `/five-whys`) carries the essential rules in its own `## How to run` block
  (generated from `templates/RUN_RULES.md`); this file is then needed only for its §4 state file.
- Otherwise the first argument is the routine name: read `${CLAUDE_SKILL_DIR}/../<name>/SKILL.md`.
  If the name is missing or unknown, read the index and use the `suggest-routine` skill instead.
- Read the routine's `SKILL.md` in full. Do **not** read its `step-guides/` files or `SOURCE.md` yet.

## 2. Frame the problem from the conversation

- The problem is the text after the routine name, if any; otherwise the problem being discussed in this conversation.
- Before step 1, write `Routine: <name>` on its own line, then `Problem: <the problem in one sentence>`, followed by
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
| `→ step-guides/NN-<slug>.md` | read this file (in the routine's folder) **when you reach step N**, not before, and follow it |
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

## 4. State (long runs only)

The conversation holds the state while the run continues. Write the state file only when your turn ends before the
routine is finished (you ask the user something, or the user pauses) and the routine has more than 8 steps:
`~/.thinking-routines/runs/<YYYYMMDD-HHMM>-<name>.md`, never inside the project repository. Rewrite it each time
the turn ends mid-run; a run finished in one turn needs no state file.

```
# Run: <name>
started: <YYYY-MM-DD HH:MM>
problem: <the framed problem, one line>
current: <step number, or END>
rounds: <step: count, …>

## Answers
1. <answer in at most 2 sentences>
2.1 <round 1>
```

To resume ("continue the routine"): read the newest unfinished state file and the routine's `SKILL.md`, continue from `current`.

## 5. Finish

Produce the result exactly as the routine's `## Output` describes. If a state file exists, set `current: END`.

Then write the **trace** as the very last line: the step numbers in the order they were executed, one entry per
round, then `END`, e.g. `Trace: 1 2 2 2 3 4 5 END`. Write it from what you actually did, not from the step map.
A run that stopped early through `IF … GOTO END` ends its trace there. The plugin checks the trace against the step
map when you finish (see `tools/check_trace.py`) and shows the user whether every step was executed.
