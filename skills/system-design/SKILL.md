---
name: system-design
description: Design a software system (a service, backend or data pipeline) from requirements to an architecture that holds its expected load, with every component justified and every scaling choice's trade-off stated.
argument-hint: "[problem, or empty to use the conversation]"
disable-model-invocation: true
allowed-tools: Read(/${CLAUDE_PLUGIN_ROOT}/**), Write(~/.thinking-routines/memory/**), Edit(~/.thinking-routines/memory/**), Bash(python3 "${CLAUDE_SKILL_DIR}/../../tools/memory.py" load:*), Read(~/knowledge-bucket/**), Read(~/Desktop/knowledge-bucket/**), Read(//home/user/knowledge-bucket/**)
tags: [architecture, scalability, design, estimation]
needs: [goal]
output-kind: [design]
signals: ["a service, backend or data pipeline has to be built", "nobody knows how much load the system must take", "an architecture is proposed without numbers"]
kind: making
---

# System design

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

Turn a loosely stated need ("we need a service that …") into a system design that is scoped, sized by explicit
estimates, traced use case by use case, and scaled only where the numbers show a bottleneck, so that every part of
the architecture has a reason and every scaling choice a named cost.

## When not to use

- The task is the design of one class, function or algorithm with no components or load to reason about.
- The system already exists and is failing: find the cause first (e.g. five-whys), then redesign the part.
- Choosing between two given architectures: a decision routine fits better; use this one to produce the options.

## Input

- What the system is for and who asked for it, from the conversation.
- Any known numbers (users, traffic, data size, deadlines, budget) and fixed constraints (platform, team, existing systems).

## References

- references/criteria.md: what a finished design must satisfy, per step; step 8 checks the design against it
- references/examples.md: weak → good pairs for the criteria most often missed

## Steps

1. Who uses the system, what does each of them do with it, and what is left out?
   Done when: 3–7 use cases written as "<actor> <does what>", and an explicit out-of-scope list.
2. Which qualities and constraints bind the design (availability, latency, consistency, durability, cost, team)?
   Done when: each is a measurable target or marked as an assumption to confirm.
3. How large is the load: users, reads and writes per second (average and peak), read:write ratio, data over time? → step-guides/03-estimate.md
   Done when: every figure shows its arithmetic and every input is either given or marked assumed.
4. Which components and connections carry each use case from end to end?
   Done when: every use case from step 1 is traced through named components, and each component has a one-line reason.
5. For each core component: what data model, interface and key mechanism does it need, and which alternative was rejected and why?
   REPEAT 5 UNTIL every component on the path of a use case is designed (MAX 6)
6. At the load from step 3, which part of the design reaches its limit first, and at what number?
7. What change relieves that bottleneck, and what does it cost or make worse?
   REPEAT 6-7 UNTIL no part reaches its limit below the peak load of step 3 with headroom (MAX 4)
8. Does the design meet every criterion in `references/criteria.md`?
   Done when: each criterion is marked pass or fail with one line of evidence from the design.
   IF a criterion fails GOTO 4 (MAX 2)

## Output

A design document, in this order:

1. **Scope:** use cases and out-of-scope list (step 1); qualities and constraints (step 2).
2. **Estimates:** a table of figures with their arithmetic, assumptions marked (step 3).
3. **Architecture:** the components and connections as a list or a Mermaid diagram, with each use case's path (step 4).
4. **Core components:** data model, interface, mechanism and rejected alternative for each (step 5).
5. **Scaling:** a table *bottleneck · at what load · change · trade-off*, in the order found (steps 6–7).
6. **Check:** the criteria with pass or fail (step 8), and the assumptions still to confirm with the person who asked.
