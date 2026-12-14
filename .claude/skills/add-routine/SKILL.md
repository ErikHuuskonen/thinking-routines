---
name: add-routine
description: Turn a method from a book, video or the user's notes into a new routine in this repo (SKILL.md + optional step files + SOURCE.md), check it and add it to the index. Use when the user brings source material or asks to add or edit a routine.
---

# Add a routine

1. **Find the method.** From the material, state in one sentence what problem the method solves, then list its steps
   in order. Note where the source loops ("repeat until …") or branches ("if …, skip to …").
2. **Name it.** Short, lowercase, hyphens: `routines/<name>/`. Check `INDEX.md` for an existing routine with the same method;
   if one exists, propose editing it instead.
3. **Write `SKILL.md`** from `templates/SKILL_TEMPLATE.md`.
   - `description` (frontmatter) is what `INDEX.md` shows: say *when to use it*, in one or two sentences, max ~200 characters.
   - Each step is **one answerable question**. If the source step holds several questions, split it.
   - Add `Done when:` to every step whose end is not obvious.
   - Express loops and branches only with `REPEAT … UNTIL … (MAX k)` and `IF … GOTO N|END` (syntax in
     `.claude/skills/run-routine/SKILL.md` §3). Every `REPEAT` and every backward `GOTO` needs a `MAX`.
   - Keep the step map short: a step's line plus at most two sub-lines. If a step needs more than ~3 lines of instruction,
     move the instruction to `steps/NN-<slug>.md` (from `templates/STEP_TEMPLATE.md`) and link it with `→`.
4. **Write `SOURCE.md`** from `templates/SOURCE_TEMPLATE.md`: work, author, chapter/page or timestamp, link, and
   *Interpretations* (where the routine departs from or adds to the source).
5. **Copyright:** the repo is public. Write in your own words; at most a short quotation with a reference.
6. **Check and index:** run `python3 tools/build_index.py`. Fix every error it reports.
7. **Review:** if the source was unclear or there are several interpretations, show the routine to the user before committing.
8. **Commit** to `main`: `routine: <name>`.
