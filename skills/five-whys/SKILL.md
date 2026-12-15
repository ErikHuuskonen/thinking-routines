---
name: five-whys
description: Ask "why?" repeatedly until you reach a cause you can act on, or the point where no new why arises: what the problem or belief rests on. Use for incidents, recurring failures and unexamined beliefs.
argument-hint: "[problem, or empty to use the conversation]"
disable-model-invocation: true
allowed-tools: Read(/${CLAUDE_PLUGIN_ROOT}/**), Write(~/.thinking-routines/memory/**), Edit(~/.thinking-routines/memory/**), Bash(python3 "${CLAUDE_SKILL_DIR}/../../tools/memory.py" load:*), Read(~/knowledge-bucket/**), Read(~/Desktop/knowledge-bucket/**), Read(//home/user/knowledge-bucket/**)
tags: [root-cause, problem-solving]
needs: [situation]
output-kind: [root-cause, foundation]
signals: ["the same failure keeps coming back", "a fix treated the symptom, not the cause", "an incident needs a cause that can be acted on", "a belief or rule is taken for granted and nobody knows what it rests on"]
---

# Five Whys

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

Move from a visible symptom to a cause that can actually be fixed, so that the fix prevents the problem from
recurring instead of patching the symptom.

## When not to use

- The problem has many independent causes at once (use a cause map instead).
- There is no concrete, observed problem yet, only a vague worry.

## Input

- The concrete problem that has happened (what, where, when), or the belief or rule to be examined.

## Steps

1. What exactly happened, or what exactly is claimed, stated as one sentence?
   Done when: the sentence holds only what was observed or what is claimed, with no explanation or blame.
2. Why did the previous answer happen?                 → step-guides/02-ask-why.md
   REPEAT 2 UNTIL the cause can be acted on, or no new why arises (the answer circles back, is accepted, or is a bare observation) (MAX 7)
3. Read the chain backwards, joining the answers with "therefore": does every link hold?
   IF no GOTO 2 (MAX 2)
   IF the chain ended without a cause that can be acted on GOTO 6
4. What single change removes this cause?
   Done when: the change has an owner and can be checked.
5. How will we know the change worked?
   IF the chain ended at a cause that can be acted on GOTO END
6. Where does the chain stop: does it circle back, rest on an accepted premise, or end in a bare observation?  → step-guides/06-foundation.md
   Done when: the end is named as circle, premise or observation, and what the problem or belief rests on is stated in one sentence.

## Output

- **Ended at a cause that can be acted on:** the chain `problem → why 1 → … → root cause`, then the change, its owner
  and the check, in a short table.
- **Ended without one:** the chain down to its end, the kind of end (circle, premise or observation), and the
  foundation in one sentence: what the problem or belief rests on, and whether that is something to accept, test or
  question further.
