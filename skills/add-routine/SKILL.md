---
name: add-routine
description: Turn the thinking method or making process in material the user gives (book, essay, paper, video or podcast transcript, notes, conversation) into a new executable routine in this bank.
argument-hint: "<the material, a file path, or 'this conversation'>"
disable-model-invocation: true
allowed-tools: Read(/${CLAUDE_PLUGIN_ROOT}/**), Write(~/.thinking-routines/memory/**), Edit(~/.thinking-routines/memory/**), Bash(python3 "${CLAUDE_SKILL_DIR}/../../tools/memory.py" load:*), Read(~/knowledge-bucket/**), Read(~/Desktop/knowledge-bucket/**), Read(//home/user/knowledge-bucket/**)
tags: [meta, proceduralization, routine-design, craft-knowledge]
needs: [material]
output-kind: [routine]
signals: ["a book, video or podcast teaches a method worth repeating", "a way of working should become reusable"]
---

# Add a routine (proceduralize a thinking method or a making process)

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

Here "the problem" is **the material**: the routine turns the way of thinking or working described in it into an
ordered question list (a cognitive protocol) that a language model can apply to new problems. Theory: `docs/THEORY.md`.

Any material can be mined, not only material written as instructions: a tutorial, an essay, a philosophical
argument, a news story, a conversation, a poem. Step 2 reads it through three lenses (what its author does, what the
people in it do, what it asks of its reader) and keeps the method that transfers. The method is of one of three kinds:

- **thinking**: the questions alone carry the method (five whys, pre-mortem). The routine keeps the method and drops
  the material's content.
- **making**: doing it well also depends on craft knowledge in the material: quality criteria, rules of thumb and
  what good and weak results look like (designing a web page, writing a pitch). The routine keeps the process as
  questions and the craft knowledge, in our own words, as `references/` files the run checks its result against.
- **practice**: a person does it with their body or in the physical world (a movement, a hand skill, a breathing
  or attention exercise). Claude cannot perform or observe it: the routine guides the person through cue → action →
  what to notice, asks them to report, and keeps the cues, feedback signs and safety limits in `references/`.

## Purpose

Make a method explicit, reusable and executable: find the method in the material, establish what it started from
(the resources it presupposes, its maker, what making it required), reverse-engineer the moves that turned that start
into the result, including the tacit ones, give each move one triggering question, add the control flow, capture the craft knowledge a making
process depends on, test transfer to unrelated problems, and store the result as a routine. The routine keeps the
method (and, for a making process, its standards) and drops the material's specific content and context.

## When not to use

- No material has been given: ask for it first; never build a routine from memory of a source.
- Never only because the material is a story, a news item, an argument or a poem: step 2 looks for the method
  behind it. End there only if none of the three lenses finds one that works beyond this material.
- The method already exists in the bank: edit that routine instead.

## Input

- **The material** (required, given by the user): text, transcript, notes, a file, or "this conversation".
  A title or a link alone is not enough unless its full text can be read here.
- Optional: which method in the material, if there are several; the intended use; a name.

## Steps

1. What is the material, and where exactly does the method appear in it?           → step-guides/01-material.md
   Done when: the method's passages are readable here and the source is recorded (work, author, location).
2. Through which lens does the material hold a method that transfers, what is it in one sentence, and of which kind?  → step-guides/02-lens.md
   Done when: lens, sentence "to <goal>, <what one does>" and kind (thinking, making or practice) are chosen, with the reason.
   IF no lens yields a method that works beyond this material GOTO END
3. Does the bank already contain this method? (read `INDEX.md`)
   IF an existing routine covers it GOTO END
4. For what kind of problem is the method meant, and when does it not fit?
   Done when: a "use when" sentence, 2–4 signals in a user's words, a "not when" case, and what it needs as a term of `docs/VOCABULARY.md`.
5. What did the material presuppose, who made it, and what had to exist before it could be started?  → step-guides/05-presuppositions.md
   Done when: a start state (resources, maker, prerequisites) and the result's distinctive features are listed, each sourced or marked inferred.
6. Which moves turned that start state into the result, reasoned back from the result's features? → step-guides/06-moves.md
   Done when: every move is explicit (location) or inferred (which resource and feature it links), and replaying them forward reaches the result.
7. Which single question triggers each move?                                       → step-guides/07-questions.md
   Done when: one answerable question per move, naming nothing from the material.
8. Where does the method repeat or branch, and what ends each loop?                → step-guides/08-control-flow.md
9. How can one tell that each step is done?
   Done when: every step whose end is not obvious has an observable `Done when:`.
10. What should the routine produce at the end?
   Done when: a concrete form from the answers and its term in `docs/VOCABULARY.md` (add a term only if none fits); steps feed the memory.
   IF the kind from step 2 is thinking GOTO 12
11. Which criteria, cues, rules and examples does doing it well depend on?          → step-guides/11-craft.md
    Done when: every criterion is observable, every example shows a good and a weak result, and a step checks the result.
12. Does the draft work on two unrelated problems of the kind from step 4?         → step-guides/12-transfer.md
    IF a step was unclear, missing, redundant or out of order GOTO 7 (MAX 2)
    IF a criterion or example from step 11 was unclear, missing or one-sided GOTO 11 (MAX 1)
13. Is the draft faithful to the method yet free of the material's wording, examples and context?
    IF not GOTO 7 (MAX 1)
14. Write the routine files, check them and add them to the bank.                  → step-guides/14-write.md
    Done when: `python3 tools/build_index.py` reports 0 errors.

## Output

- **Ended at step 2:** why the material has no repeatable method, and what material would.
- **Ended at step 3:** the existing routine, and a proposed edit if the material adds something.
- **Otherwise:** the new routine's path and slash command; a table *source move → step → explicit/inferred*;
  for a making process, the `references/` files and which step checks against them; the transfer-test findings;
  the interpretations recorded in `SOURCE.md`; and the update commands from step 14.
