---
name: run-routine
description: Run a thinking routine from this repo step by step, in order, with loops, branches and a resumable state file. Use when the user asks to run, apply or continue a routine, or to work through a problem with one.
---

# Run a routine

## 1. Choose

- Read `INDEX.md`. Pick the routine whose description fits the request. If several or none fit, ask the user.
- Read `routines/<name>/SKILL.md` in full. Do **not** read `steps/` files or `SOURCE.md` yet.
- Check `.runs/` for an unfinished run of the same routine. If one exists, ask whether to resume it (see §5).

## 2. Start

- Collect everything listed under `## Input`. Ask for anything missing before step 1.
- Create the state file `.runs/<YYYYMMDD-HHMM>-<name>.md` (format in §4).

## 3. Execute the step map

The `## Steps` section is the step map. Its syntax:

```
1. <question>
   Done when: <condition>
2. <question>                          → steps/02-<slug>.md
   REPEAT 2 UNTIL <condition> (MAX 5)
3. <question>
   IF <condition> GOTO 5
   IF <condition> GOTO 1 (MAX 2)
   IF <condition> GOTO END
```

| element | meaning |
|---|---|
| `N. <question>` | step N; answer exactly this question |
| `→ steps/NN-<slug>.md` | read this file **when you reach step N** (not before) and follow it |
| `Done when:` | do not leave the step until this holds |
| `REPEAT a UNTIL c (MAX k)` / `REPEAT a-b UNTIL c (MAX k)` | written under step b (or a). After finishing it: if `c` is false and fewer than `k` rounds are done, go back to step a. Each round counts; after `k` rounds continue and note that MAX was reached |
| `IF c GOTO N` / `IF c GOTO END` | after finishing the step: if `c` holds, jump to step N or to the output |
| `IF c GOTO N (MAX k)` | a jump back (N ≤ current step) always has a MAX: it is taken at most `k` times per run; after that, continue forward and note it. Jumping back into a `REPEAT` range starts its round count again |

Rules for every step:

- Steps run in order unless a `REPEAT` or `IF` sends you elsewhere. Never skip, merge or reorder.
- Heading per answer: `### N. <short name>`; for repeated steps `### N (round r)`.
- If a step does not apply, write `Not applicable:` with a one-sentence reason and continue.
- If a step needs information only the user has, stop and ask; continue from the same step.
- Later steps use earlier answers. Quote the relevant earlier answer briefly instead of re-reading files.
- **Interactive mode** (the user asks for it, or the routine's frontmatter says `mode: interactive`): show one step,
  wait for the user's answer, then continue.
- After each step, update the state file (§4) **before** starting the next step.

## 4. State file

```
# Run: <name>
started: <YYYY-MM-DD HH:MM>
input: <one-line summary of the input>
current: <step number, or END>
rounds: <step: count, …>          e.g. 2: 3

## Answers
1. <answer in at most 2 sentences>
2.1 <round 1>
2.2 <round 2>
```

Keep answers short: the state file is what you reread after context compaction or in a new session, so it must be
enough to continue without the earlier conversation.

## 5. Resume

Read the state file and the routine's `SKILL.md`, then continue from `current`. Do not redo finished steps unless the
user asks.

## 6. Finish

- Produce the result exactly as `## Output` describes.
- Set `current: END` in the state file. Do not commit `.runs/`.
