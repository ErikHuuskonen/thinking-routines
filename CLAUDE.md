# CLAUDE.md: thinking-routines

This repo is a collection of **thinking routines**: workflow-style methods collected from books and videos
and rewritten in a form Claude can execute step by step. Every routine is an **ordered list of questions**.
Running a routine means answering those questions in exactly the given order.

## Layout

| path | contents |
|---|---|
| `routines/<routine-name>/CLAUDE.md` | one routine (steps, source, output) |
| `routines/README.md` | index of all routines |
| `templates/ROUTINE_TEMPLATE.md` | template for a new routine |

Folder names are lowercase with hyphens, e.g. `routines/five-whys/`.

## When the user asks to run a routine

1. **Find the routine** in `routines/README.md` and read its `CLAUDE.md` in full before the first answer.
   If the request fits several routines or none, ask the user.
2. **Check the input.** The routine's *Input* section says what is needed. If anything is missing, ask for it before step 1.
3. **Go through the steps in order.** Give each step its own heading with the same number and name as in the routine
   (`### 1. …`). Answer the step's question and meet its *Done when* condition before moving on.
   - Do not skip, merge or reorder steps.
   - If a step does not apply, write `Not applicable:` under its heading with a one-sentence reason.
   - If a step needs information only the user has, stop and ask. Continue from the same step after the answer.
   - Use answers from earlier steps in later ones; routines build on previous steps.
4. **Assemble the result** as described in the routine's *Output* section.
5. Reply in the user's language.

If the user asks for an "interactive" run, present one step at a time and wait for the user's answer
before the next step.

## When the user brings a new source (book, video, notes)

1. Identify the method in the source: what problem it solves and in what order its steps are done.
2. Copy `templates/ROUTINE_TEMPLATE.md` to `routines/<name>/CLAUDE.md` and fill it in.
3. Phrase every step as **one answerable question**. Add a short instruction and a *Done when* condition.
   If a step in the source contains several questions, split it into several steps.
4. Record the source precisely: work, author, chapter/page or video timestamp.
5. **Copyright: the repo is public.** Write the steps in your own words. Do not copy the source's text in long quotations.
   A short quotation with a source reference is fine.
6. List under *Interpretations* the places where the wording departs from or adds to the source.
7. Add the routine to `routines/README.md`.
8. Show the finished routine to the user before committing if the source was unclear or there were many interpretations.

## Git

- Changes are committed directly to `main` (owner's decision, 14.12.2026).
- Commit messages in English: `routine: <name>` for a new routine, `change: …` for anything else.
