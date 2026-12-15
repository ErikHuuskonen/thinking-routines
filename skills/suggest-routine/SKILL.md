---
name: suggest-routine
description: Suggest which routine, or chain of routines, from the thinking-routines bank produces what the problem in the current conversation needs, then run the chosen one. Use when the user asks which routine (from the bank) fits or should be used.
argument-hint: "[problem, or empty to use the conversation]"
allowed-tools: Read(/${CLAUDE_PLUGIN_ROOT}/**), Write(~/.thinking-routines/memory/**), Edit(~/.thinking-routines/memory/**), Write(~/.thinking-routines/gaps.md), Edit(~/.thinking-routines/gaps.md), Bash(python3 "${CLAUDE_SKILL_DIR}/../../tools/memory.py" load:*), Read(~/knowledge-bucket/**), Read(~/Desktop/knowledge-bucket/**), Read(//home/user/knowledge-bucket/**)
---

# Suggest a routine

Arguments: $ARGUMENTS

Routines are found by **what the problem needs at the end**, not by its topic: two problems about different things
can need the same kind of output, and one topic can need different ones. The bank's map is
`${CLAUDE_SKILL_DIR}/../../PROBLEM_MAP.md`; its terms are defined in `${CLAUDE_SKILL_DIR}/../../docs/VOCABULARY.md`.

1. **Frame the problem in three lines**, from the arguments or else from the current conversation:
   - *Have:* what already exists (a situation, an observed failure, a goal, a plan, material …).
   - *Need:* what must exist when the work is done (a cause, a plan, a design, a decision, a list of risks …).
   - *Must:* requirements the result has to meet (time, quality, who will use it).
   Ask the user only if *Need* cannot be told from the conversation; that question comes first.
2. **Sort *Have* and *Need* into vocabulary terms.** Read `PROBLEM_MAP.md` (it lists every term with its meaning).
   Pick the one or two terms that match best; say which, in one line, so the user can correct it.
3. **Find the producers.** In *By output*, the row for the *Need* term lists the routines that produce it and what
   each needs first. A routine whose needs are already in *Have* (or something in *Have* counts as them) can run now.
   A routine with several output terms produces the one its run is aimed at (e.g. Polya's solution is a plan when
   a course of action is sought): name which.
4. **Chain backwards for a missing input.** If a producer needs something not in *Have*, look up that term's row
   the same way and put its producer in front (*Chains* lists the links that exist). At most three routines in a
   chain; prefer the shortest.
5. **Rank** the candidates (single routines and chains, at most three) by how well their *Signals* describe the
   user's situation and by their *When not to use* (read only the candidates' `SKILL.md` for it). For each, one line:
   the routine or chain (`five-whys → polya-four-phases`), why it fits this problem, and what the user will have at
   the end.
6. **Ask which to run** (or whether to run the best fit). Do not start before the user chooses, unless the user
   asked you to pick and run. Run a routine by invoking the `run-routine` skill (not by reading its file), so that
   the run loads its memory; in a chain, run the next one only after the user has seen the first one's output.
7. **No producer, or none that fits:** say so plainly and say which term is missing (e.g. *nothing in the bank
   produces "decision"*), give your best direct help instead, and suggest the kind of material that would fill the
   gap (a book, talk or practice that teaches that kind of work), to be turned into a routine with `add-routine`.
   Then append one line to `~/.thinking-routines/gaps.md` (create it if missing; never in a repository):
   `- <YYYY-MM-DD> · need: <term> · have: <term> · <the kind of problem in at most eight words, no names or details>`.
   Over time this file says which routines the bank lacks most.

Suggesting a routine never creates or changes the run memory.
