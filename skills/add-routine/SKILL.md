---
name: add-routine
description: Add a thinking routine to the routine bank from a book, video, notes, or a way of working used in this conversation. Stores only the questions and their order, never the problem or context. Use when the user asks to add, save or edit a routine.
argument-hint: [source or description of the method]
allowed-tools: Read(/${CLAUDE_PLUGIN_ROOT}/**)
---

# Add a routine

Arguments: $ARGUMENTS

The bank is `${CLAUDE_SKILL_DIR}/..` (one folder per routine) in the repository `ErikHuuskonen/thinking-routines`.
Edit a local clone of that repository, not the installed plugin copy. If no clone is available, ask the user where it is.

## The rule: algorithm only

A routine stores **only questions and their order** (with loops and branches). It must work for any problem of its
kind. Nothing from the conversation the method was found in goes into the routine: no names, projects, files, data,
findings or examples from that conversation. Write examples, if any, as new generic ones.

## Steps

1. **Find the method.** From the material (or the way of working used in this conversation), state in one sentence
   what kind of problem the method solves, then list its steps in order. Note loops ("repeat until …") and
   branches ("if …, skip to …").
2. **Strip the context.** Rewrite every step so it refers to "the problem", "the options", "the cause" etc., not to
   anything specific. Check: would the step make sense for a stranger's problem of the same kind?
3. **Name it.** Short, lowercase, hyphens: `skills/<name>/`. Check `INDEX.md` for a routine with the same method;
   if one exists, propose editing it instead. Avoid names of common commands.
4. **Write `SKILL.md`** from `templates/SKILL_TEMPLATE.md`.
   - `description`: *when to use it*, one or two sentences, max ~200 characters. It is what `INDEX.md` and
     `suggest-routine` see.
   - Keep `disable-model-invocation: true`, `allowed-tools` and the run line under the title exactly as in the template.
   - Each step is **one answerable question**. If a source step holds several questions, split it.
   - Add `Done when:` to every step whose end is not obvious.
   - Loops and branches only with `REPEAT … UNTIL … (MAX k)` and `IF … GOTO N|END` (syntax in
     `skills/run-routine/SKILL.md` §3). Every `REPEAT` and every backward `GOTO` needs a `MAX`.
   - A step is its line plus at most two sub-lines. Longer instructions go to `steps/NN-<slug>.md`
     (from `templates/STEP_TEMPLATE.md`), linked with `→`.
5. **Write `SOURCE.md`** from `templates/SOURCE_TEMPLATE.md`: work, author, chapter/page or timestamp, link,
   *Interpretations*. For a method from a conversation, the source is "own practice" plus the date; no conversation content.
6. **Copyright:** the repo is public. Write in your own words; at most a short quotation with a reference.
7. **Check and index:** `python3 tools/build_index.py`. Fix every error it reports.
8. **Review:** show the routine to the user before committing if the source was unclear or there are several interpretations.
9. **Commit** to `main` as `routine: <name>`, bump `version` in `.claude-plugin/plugin.json` (minor for a new routine),
   push. Tell the user to run `claude plugin marketplace update thinking-routines` and `claude plugin update thinking-routines@thinking-routines`.
