---
name: suggest-routine
description: Suggest which thinking routine from the routine bank fits the problem in the current conversation, then run the chosen one. Use when the user asks which routine, method or way of thinking to apply here.
argument-hint: "[problem, or empty to use the conversation]"
allowed-tools: Read(/${CLAUDE_PLUGIN_ROOT}/**), Write(~/.thinking-routines/runs/**), Edit(~/.thinking-routines/runs/**)
---

# Suggest a routine

Arguments: $ARGUMENTS

1. **Frame the problem** in one sentence from the arguments, or else from the current conversation.
   Note its kind (e.g. find a cause, choose between options, plan, generate ideas, review).
2. **Read the index** `${CLAUDE_SKILL_DIR}/../../INDEX.md`. Do not open routine folders yet.
3. **Pick 1–3 routines** whose "when to use" fits the problem. For each, one line: name, why it fits this problem,
   steps and loops. If none fits, say so and suggest adding one with the `add-routine` skill.
4. **Ask which to run** (or whether to run the best fit). Do not start before the user chooses, unless the user
   asked you to pick and run.
5. **Run it** with the `run-routine` skill, using the framed problem.
