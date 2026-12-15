---
name: pre-mortem
description: Find the weak points of a plan before committing to it by assuming it has already failed and explaining why. Use for projects, launches, decisions and changes that can still be adjusted.
argument-hint: "[problem, or empty to use the conversation]"
disable-model-invocation: true
allowed-tools: Read(/${CLAUDE_PLUGIN_ROOT}/**), Write(~/.thinking-routines/memory/**), Edit(~/.thinking-routines/memory/**), Bash(python3 "${CLAUDE_SKILL_DIR}/../../tools/memory.py" load:*), Read(~/knowledge-bucket/**), Read(~/Desktop/knowledge-bucket/**), Read(//home/user/knowledge-bucket/**)
tags: [risk, planning, decision-making]
needs: [plan]
output-kind: [risk-list]
signals: ["about to commit to a plan, launch or change", "everyone agrees with the plan too easily", "the plan can still be adjusted"]
---

# Pre-mortem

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

Expose the ways a plan is likely to fail while it can still be changed. Treating the failure as already certain,
and explaining it after the fact, finds more and more candid causes than asking what might go wrong.

## When not to use

- The failure has already happened: look for its cause instead (e.g. `five-whys`).
- There is no concrete plan yet, only a goal: make the plan first.
- The plan can no longer be changed or stopped: there is nothing to strengthen.

## Input

- The plan: what will be done, by whom, and what it is meant to achieve.
- Who or what is involved or affected (people, systems, outside parties), if known.

## Steps

1. What is the plan, what outcome would count as success, and on what date will that be judged?
   Done when: the main actions, an observable success outcome and a judgement date are written down.
2. It is now that date; the plan was carried out as written and failed badly. What does the failure look like?
   Done when: the failure is described in the past tense as an observed outcome, not as a risk.
3. From which distinct viewpoints could the failure be explained?
   Done when: at least three viewpoints that would see the plan differently (roles, affected parties, a sceptic).
4. Looking back from each viewpoint, separately, why did the plan fail?        → step-guides/04-explain-failure.md
   Done when: every viewpoint has its own list of reasons, each stated as something that happened.
5. Which further reasons, including ones awkward to say aloud, are still missing from every list?
   REPEAT 5 UNTIL a round adds no new reason that differs in substance (MAX 3)
6. Which reasons are the most serious threats to the plan?
   Done when: duplicates are merged, each reason is rated for likelihood and damage, and at most five are selected.
   IF no reason is both plausible and damaging GOTO 9
7. What change to the plan prevents each selected threat or limits its damage?
   Done when: each threat has a concrete change, or is accepted with a stated reason, or is marked as unsolvable.
8. If the changed plan failed, would any of the changes be among the reasons?
   IF a change introduces a new serious threat GOTO 6 (MAX 1)
9. What early sign would show each remaining threat starting to happen, and when will the list be reviewed?
   Done when: each selected threat has an observable sign, and review dates during the plan are set.

## Output

1. The failure as imagined in step 2, in one sentence.
2. A table *reason · viewpoint · likelihood · damage · selected?*.
3. A table *threat · change to the plan (or accepted / unsolvable) · early sign*.
4. A decision: proceed as changed, or rethink the plan (if a threat is unsolvable and would defeat the goal), with
   the reasons, and the review dates.
