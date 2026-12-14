---
name: <name, same as the folder>
description: <When to use this routine, in one or two sentences (max ~200 characters). Shown in INDEX.md.>
argument-hint: "[problem, or empty to use the conversation]"
disable-model-invocation: true
allowed-tools: Read(/${CLAUDE_PLUGIN_ROOT}/**), Write(~/.thinking-routines/runs/**), Edit(~/.thinking-routines/runs/**)
tags: [<tag>, <tag>]
mode: <optional: interactive>
---

# <Routine title>

<!-- run-rules: generated from templates/RUN_RULES.md by tools/build_index.py; do not edit here -->
## How to run

Problem given with the command: $ARGUMENTS
(If none is given, use the problem being discussed in the current conversation. Ask only if it is missing or ambiguous.)

- Start with `Routine: <name>` (the `name:` of this file's frontmatter, e.g. `Routine: five-whys`), then `Problem: <one sentence>`, then the `## Input` items, taken from the conversation.
- Answer the steps in order, each under `### N. <short name>` (repeats: `### N (round r)`). Never skip, merge or reorder.
  If a step does not apply, write `Not applicable:` and one reason.
- `→ step-guides/…`: read that file in this routine's folder (`${CLAUDE_SKILL_DIR}`) when you reach the step, not before.
- `Done when:` must hold before you move on.
- `REPEAT a-b UNTIL c (MAX k)`: after step b, if c is false and fewer than k rounds are done, go back to step a.
- `IF c GOTO N` / `IF c GOTO END`: after the step, if c holds, jump. A backward jump has `(MAX k)`: take it at most k times.
- Ask the user only for what only they know; get anything else yourself (files, commands, the conversation).
- Finish with the `## Output`, then as the very last line `Trace: <step numbers in executed order, one per round> END`.
- If your turn ends before the routine is finished (you ask the user, or the user pauses) and the routine has more
  than 8 steps, first save the state file described in `${CLAUDE_SKILL_DIR}/../run-routine/SKILL.md` §4.
<!-- /run-rules -->

## Purpose

<What problem the routine solves. 1–3 sentences.>

## When not to use

- <situation where another routine fits better>

## Input

- <what must be known about the problem before step 1; taken from the conversation>

## Steps

1. <question>
   Done when: <condition>
2. <question>                                          → step-guides/02-<slug>.md
   REPEAT 2 UNTIL <condition> (MAX 5)
3. <question>
   IF <condition> GOTO END

## Output

<The form of the result: e.g. a table, a decision + rationale, an action list.>
