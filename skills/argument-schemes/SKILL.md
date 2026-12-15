---
name: argument-schemes
description: Test an argument, your own or someone else's, by naming the reasoning pattern of each step and asking the questions that pattern must survive. Use before accepting, rejecting or making a case.
argument-hint: "[the argument, or empty to use the conversation]"
disable-model-invocation: true
allowed-tools: Read(/${CLAUDE_PLUGIN_ROOT}/**), Write(~/.thinking-routines/memory/**), Edit(~/.thinking-routines/memory/**), Bash(python3 "${CLAUDE_SKILL_DIR}/../../tools/memory.py" load:*), Read(~/knowledge-bucket/**), Read(~/Desktop/knowledge-bucket/**), Read(//home/user/knowledge-bucket/**)
tags: [argumentation, reasoning, critical-thinking, evidence]
needs: [claim]
output-kind: [assessment]
signals: ["someone argues for something and I am not sure it holds", "an expert, a study, a statistic or an analogy is used to settle a question", "I need to make a case and want to find its weak points first", "a debate goes round in circles"]
kind: thinking
---

# Argument schemes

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

Everyday arguments reuse a few dozen patterns of inference (from an expert, from cause, from analogy, from
consequences …). Each pattern is reasonable only if it survives a known set of critical questions. Naming the
pattern of every step and asking its questions shows where an argument is strong, where it fails, and what would
settle it, without having to know the topic as well as its author.

## When not to use

- The question is settled by data or a calculation that can simply be done: do it.
- A formal proof is to be checked: that needs the rules of logic or mathematics, not plausibility patterns.
- There is no argument yet, only a feeling or a topic: first state what is claimed.

## Input

- The argument: what is claimed and the reasons given, in the speaker's words if available, and who makes it.
- Whose side the user is on, if any (testing an opponent's case, or strengthening their own).

## References

- references/schemes.md: the library of 26 common schemes, each with its pattern and critical questions; used in steps 4–5

## Steps

1. What exactly is claimed, and by whom?
   Done when: the conclusion is one sentence and its source is named.
2. Which reasons are given for it, including those taken for granted?
   Done when: the premises are numbered, and unstated ones that the argument needs are marked implicit.
3. How do the reasons lead to the claim: which inferences, in which order?
   Done when: every inference is written as "premises → conclusion", sub-arguments chained up to the main claim.
4. Which scheme does the next unchecked inference follow?                             → step-guides/04-identify.md
   Done when: one scheme from `references/schemes.md` is named, or "none fits" with its pattern and its warrant.
5. How does the inference answer each critical question of its scheme?
   REPEAT 4-5 UNTIL every inference from step 3 has been checked (MAX 8)
6. Which premises rest on nothing further, and is each accepted, testable or contested?
   Done when: every unsupported premise is marked, and a contested one names who would reject it.
7. How strong is the argument as a whole, and what would make it stronger or overturn it?
   Done when: a verdict (holds, holds on conditions, open, fails) and the single most decisive open question.

## Output

1. **Argument map:** the numbered premises (implicit ones marked) and the inferences up to the claim.
2. **Table:** inference · scheme · each critical question with ✓ answered, ✗ fails, or ? open, and one line why.
3. **Foundation:** the premises that rest on nothing further, marked accepted, testable or contested.
4. **Verdict** and the most decisive open question; the strongest objection; and what evidence or change of
   premise would make the argument hold (useful when the argument is the user's own).
