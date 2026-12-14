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

Run this routine with the rules in `${CLAUDE_SKILL_DIR}/../run-routine/SKILL.md` on this problem: $ARGUMENTS
(If no problem is given above, use the problem being discussed in the current conversation.)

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
