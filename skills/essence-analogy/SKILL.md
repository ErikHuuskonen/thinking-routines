---
name: essence-analogy
description: Understand a new or puzzling situation, or test an analogy already in use, by separating its surface from its essence and comparing it with situations from other domains that share that essence.
argument-hint: "[situation or analogy, or empty to use the conversation]"
disable-model-invocation: true
allowed-tools: Read(/${CLAUDE_PLUGIN_ROOT}/**), Write(~/.thinking-routines/memory/**), Edit(~/.thinking-routines/memory/**), Bash(python3 "${CLAUDE_SKILL_DIR}/../../tools/memory.py" load:*), Read(~/knowledge-bucket/**), Read(~/Desktop/knowledge-bucket/**), Read(//home/user/knowledge-bucket/**)
tags: [analogy, framing, understanding, creativity]
needs: [situation]
output-kind: [framing]
signals: ["it is unclear what is really going on", "a comparison or label is used for the situation without being checked", "stuck in the obvious way of seeing it"]
---

# Essence analogy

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

Every situation is understood through some comparison, usually one that came to mind unnoticed. Make that comparison
visible, strip the situation down to what is really going on, and then choose comparisons for that core instead of
for the look of the situation, so that they suggest ideas worth checking rather than conclusions taken on trust.

## When not to use

- A tested procedure, a rule or data already answers the question: apply it.
- The answer must rest on evidence alone (a proof, an audit, a diagnosis): an analogy can suggest what to check,
  not settle it.
- The situation is plainly a known case with known handling, and no one doubts the framing.

## Input

- The situation: what is happening, who or what is involved, and what is puzzling about it.
- What is wanted: to understand it, decide, explain it to someone, or find a new idea.
- Any comparison or label already being used for it.

## Steps

1. What is the situation in its own concrete terms, and what do you want from it?
   Done when: the parts, what happens between them, and the aim (understand, decide, explain, find an idea) are written.
2. Which comparison, label or familiar case came to mind first, and what conclusion does it already push?
   Done when: the first framing and its implied conclusion are written, or "none came to mind".
3. Which features are surface: particular to this case, and changeable without changing what is going on?
4. What is the essence: the roles, relations and aims that remain when the surface is removed? → step-guides/04-essence.md
   Done when: one sentence that keeps the situation recognisable with every concrete noun replaced by a role.
5. Exaggerated into a vivid, familiar scene, does the essence still feel like the original situation?
   IF the exaggerated scene feels different in kind GOTO 4 (MAX 2)
6. Of what is the situation an instance, from narrow to very general?                → step-guides/06-levels.md
   Done when: at least three labels from narrow to broad; a new name is coined if no existing word fits a level.
7. Which situations from other domains share this essence?                           → step-guides/07-analogues.md
   Done when: at least three candidates, at least one far from the situation's domain, each chosen for the essence.
8. For each candidate, what corresponds to what, and where does the correspondence break?
   Done when: each candidate maps the roles of step 4 and names at least one difference that matters here.
   IF no candidate maps the essence without a break that defeats the aim GOTO 6 (MAX 2)
9. Does the first framing from step 2 share the essence, or only the surface, and was its conclusion justified?
   Done when: the first framing is kept, corrected or dropped, with the reason.
10. What does the best analogue suggest here, and how can each suggestion be checked without the analogy?
    Done when: every suggestion (cause, prediction, action, explanation) has a check that does not rely on the analogy.

## Output

1. The essence in one sentence (step 4) and a short name for it (from step 6).
2. A table *analogue · what maps to what · where it breaks · kept?*.
3. The first framing: kept, corrected or dropped, and why (step 9).
4. A table *suggestion · from which analogue · how to check it*.
