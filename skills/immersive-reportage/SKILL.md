---
name: immersive-reportage
description: Report on a designed world (a game, platform, theme park, festival, institution) from inside it, as a traveller in a foreign place, and show what it values through what it rewards.
argument-hint: "[the world to visit, or empty to use the conversation]"
disable-model-invocation: true
allowed-tools: Read(/${CLAUDE_PLUGIN_ROOT}/**), Write(~/.thinking-routines/memory/**), Edit(~/.thinking-routines/memory/**), Bash(python3 "${CLAUDE_SKILL_DIR}/../../tools/memory.py" load:*), Read(~/knowledge-bucket/**), Read(~/Desktop/knowledge-bucket/**), Read(//home/user/knowledge-bucket/**)
tags: [journalism, reportage, cultural-criticism, writing, games]
needs: [goal]
output-kind: [text]
signals: ["I want to write about a game, app, theme park or other made world, not review it", "everyone talks about something and I want to report from inside it", "I spend time inside a system and want to understand what it really values"]
kind: making
---

# Immersive reportage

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

A designed world, built by someone to be entered, can be reported on the way a correspondent reports on a foreign
country: by going there for a set time, saying who is going, recording what is seen and done, finding where it
differs from its promise, and reading its values from what it makes visitors do and what it pays them for. The
result is a first-person piece that reveals the world's logic instead of reviewing it.

## When not to use

- A buying guide, rating or review is wanted: that judges the product; this routine reports on the place.
- Neutral news is needed: the method depends on the writer's presence and position.
- The world is a real place with real people: the visit must stay legal and respect their privacy; transgressions
  belong only in worlds where they harm no one.

## Input

- The world to visit and why now; who the piece is for.
- The time available, and what the writer already knows of the world and its makers.
- The person makes the visits: the routine prepares them, takes the log after each, and turns it into the piece.

## References

- references/criteria.md: what the finished piece must satisfy, per step; step 11 checks the draft against it
- references/examples.md: weak → good pairs for the opening, the reading of values, the use of theory and the ending

## Steps

1. What is the assignment: which world, for how long, under what licence, and what lead or rumour might carry the story?
   Done when: a time box, the one question the visit should answer, and any lead to follow are written down.
2. Who is going: what is the writer's history with this world, their age, stake and outsider position?
   Done when: the facts a reader needs to weigh the writer's view are stated, including any irony in the assignment.
3. What are the world's facts: who made it, at what cost, how large, and compared with a place the readers know?
   Done when: every figure has a source, kept for side notes rather than the narrative.
4. What did this visit hold: sights, sounds, things done, encounters, oddities?            → step-guides/04-log.md
   REPEAT 4 UNTIL the time box is used (MAX 7)
5. What have other visitors seen or done that the writer has not?
6. Where did the world differ from what it promised or what the writer expected?
   Done when: at least one concrete scene where the expected freedom, danger or pleasure turned out otherwise.
7. What do the world's rules and rewards make visitors do, and what values does that reveal? → step-guides/07-values.md
   Done when: at least three lines "rule or reward → what it makes you do → the value it shows".
8. Which thinkers or works illuminate what was found, and which concrete scene tests each?
   Done when: every thinker is paired with a scene from the log; one with no scene is dropped.
9. Where did the lead go when followed to its end, and what did it show?
   Done when: the lead is resolved, or left open with what was found and why it stops there.
10. How will the piece open, move and close?                                               → step-guides/10-write.md
    Done when: a full draft exists, with side notes for facts and sources.
11. Does the draft meet every criterion in `references/criteria.md`?
    Done when: each criterion is marked pass or fail with a line of evidence from the draft.
    IF a criterion fails GOTO 10 (MAX 2)

## Output

1. **The draft**, in sections, with side notes for facts and sources.
2. **The log** (step 4) and the other visitors' finds (step 5).
3. **Table:** rule or reward · what it makes you do · value it shows (step 7).
4. **Table:** thinker or work · the scene that tests it · what the scene confirms or complicates (step 8).
5. **Criteria check** (step 11) and what the writer still could not put into words.
