---
name: polya-four-phases
description: Solve a problem where something is sought (an answer, design, plan or value) by understanding it, finding a plan through related problems, carrying it out and looking back.
argument-hint: "[problem, or empty to use the conversation]"
disable-model-invocation: true
allowed-tools: Read(/${CLAUDE_PLUGIN_ROOT}/**), Write(~/.thinking-routines/memory/**), Edit(~/.thinking-routines/memory/**), Bash(python3 "${CLAUDE_SKILL_DIR}/../../tools/memory.py" load:*), Read(~/knowledge-bucket/**), Read(~/Desktop/knowledge-bucket/**), Read(//home/user/knowledge-bucket/**)
tags: [problem-solving, heuristics, planning]
needs: [problem-statement]
output-kind: [solution, plan]
signals: ["it is clear what is sought but not how to get there", "no method comes to mind", "a first attempt failed and a new plan is needed"]
---

# Polya's four phases

<!-- run-rules: generated from templates/RUN_RULES.md by tools/build_index.py; do not edit here -->
## How to run

Problem given with the command: $ARGUMENTS
(If none is given, use the problem being discussed in the current conversation. Ask only if it is missing or ambiguous.)

Memory of this project or conversation (loaded for this run; rules in `${CLAUDE_SKILL_DIR}/../run-routine/SKILL.md` §4):
!`python3 "${CLAUDE_SKILL_DIR}/../../tools/memory.py" load "${CLAUDE_SKILL_DIR}" "${CLAUDE_SESSION_ID}"`

- Start with `Routine: <name>` (the `name:` of this file's frontmatter, e.g. `Routine: five-whys`), then `Problem: <one sentence>`,
  then `Builds on: <the memory's current frame and the items you will use, by ID; or "empty memory">`, then the `## Input` items.
- If a knowledge bucket is shown and a shelf fits the problem, read its `INDEX.md` and the fitting `entry.md` files
  before step 1; name the sources you use by kb ID in `Builds on:` (also sources pulled earlier in the conversation),
  cite them by ID in the answers, and record each in the memory as a context item `- [Cn] kb-NNNN: what it adds`.
- Work from the memory's current frame and items, and from the conversation since. Where the memory's log holds an
  earlier answer of this routine to the same step, build on it or contest it; do not repeat it.
- Answer the steps in order, each under `### N. <short name>` (repeats: `### N (round r)`). Never skip, merge or reorder.
  If a step does not apply, write `Not applicable:` and one reason.
- `→ step-guides/…`: before step 1, read every step guide the step map links (in this routine's folder,
  `${CLAUDE_SKILL_DIR}`), all at once; apply each one at its step. If the routine has a `## References` section,
  read every file it lists at the same time; they are the standard the result is made to and checked against.
- Write every answer as visible text under its heading, in one continuous reply. If a step needs a tool call (a file,
  a command), write the answers so far first. An answer only in your thinking does not count: the trace check looks for the headings.
- `Done when:` must hold before you move on.
- `REPEAT a-b UNTIL c (MAX k)`: after step b, if c is false and fewer than k rounds are done, go back to step a.
- `IF c GOTO N` / `IF c GOTO END`: after the step, if c holds, jump. A backward jump has `(MAX k)`: take it at most k times.
- Ask the user only for what only they know; get anything else yourself (files, commands, the conversation).
- After the last step, update the memory file (run-routine §4): new state items, and a `### Run` section with every
  step's answer in 1–3 lines. Then write the `## Output`, and as the very last line
  `Trace: <step numbers in executed order, one per round> END`.
- If your turn ends before the routine is finished (you ask the user, or the user pauses), first write the answers
  so far to the memory's `### Run` section, marked `(in progress)`.
<!-- /run-rules -->

## Purpose

Work a problem the way an experienced solver does: first see clearly what is sought, then find the connection
between what is given and what is sought (a plan), then carry the plan out checking every step, and finally review
the result and what can be reused. Most of the routine is about finding the plan when no idea comes at once.

## When not to use

- The task is to prove or refute a given claim rather than to find something (the questions differ).
- There is no clear "what is sought" yet: first decide what the problem is.
- A known recipe already solves the problem routinely: just apply it.

## Input

- The problem: what is sought, what is given, and any requirements the answer must meet.

## Steps

1. What is the unknown: what exactly is sought?
   Done when: the sought thing is stated precisely, with its type (a number, a choice, a design, a plan …).
2. What are the data: what is given or known?
3. What is the condition that links the unknown to the data?
4. Can the condition be satisfied: is it sufficient to determine the unknown, insufficient, redundant or contradictory?
   IF the condition is contradictory or cannot be satisfied GOTO END
5. How can the problem be represented so that unknown, data and condition are visible?       → step-guides/05-represent.md
6. What are the separate parts of the condition, each written down?
   Done when: every part of the condition is a separate line that can be checked on its own.
7. Has this problem, or the same problem in a slightly different form, been solved before?
   IF it has been solved before and its solution applies GOTO 13
8. Which known problem or result has the same or a similar unknown?                       → step-guides/08-related.md
9. Can that problem be used here: its result, its method, or with an auxiliary element added?
   IF this gives a workable plan GOTO 12
10. How else can the problem be stated, going back to the definitions of its terms?
11. Which related problem could be solved first, and what does solving it give?           → step-guides/11-auxiliary.md
    Done when: an auxiliary problem is chosen, worked on, and its use for the original problem is stated.
12. Does the plan use all the data, the whole condition and every essential notion of the problem?
    IF data or condition is unused, or there is still no plan GOTO 8 (MAX 3)
13. What is the plan: which steps, in which order, lead from the data to the unknown?
    Done when: the plan is a numbered list of steps that ends with the unknown.
14. Carrying out the plan, is each step clearly correct, and can it be shown to be correct?
    Done when: every step has been done and has a one-line justification.
    IF a step cannot be done or turns out wrong GOTO 8 (MAX 2)
15. Can the result and the argument be checked?                                           → step-guides/15-check.md
16. Can the result be reached differently, or seen at a glance?
17. Can the result, or the method, be used for some other problem?

## Output

A table with five rows: **Understanding** (unknown · data · parts of the condition) · **Plan** (numbered steps, and the
related or auxiliary problem it came from) · **Solution** (the result) · **Checks** (what was checked and how) ·
**Reuse** (where the result or method applies again). If the run ended at step 4: why the condition cannot be
satisfied, and which change to the data or condition would make the problem solvable.
