# thinking-routines

A bank of thinking routines for Claude Code. A routine is an algorithm only: an ordered list of questions with
explicit loops and branches, collected from books, videos and practice. Run one in any conversation and Claude
applies it to the problem you are discussing; the routine decides what to ask and in which order.

## Install (once)

```
claude plugin marketplace add ErikHuuskonen/thinking-routines
claude plugin install thinking-routines@thinking-routines
```

Update after new routines are added:

```
claude plugin marketplace update thinking-routines
claude plugin update thinking-routines@thinking-routines
```

## Use

- `/five-whys` runs a routine on the current problem (also `/thinking-routines:five-whys`; add the problem after the command if you like)
- "Which routine fits this?" or `/thinking-routines:suggest-routine` asks what you have and what you need at the end,
  and finds the routine, or a chain of routines, that produces it from [`PROBLEM_MAP.md`](PROBLEM_MAP.md). Needs that
  nothing in the bank meets are logged locally to `~/.thinking-routines/gaps.md`: a list of what to learn next
- `/add-routine <material>` turns the thinking method in a book, essay, paper, transcript or conversation into a new routine (from a local clone).
  If the material teaches a **making process** (e.g. how to design a good-looking web page), the routine also keeps
  the craft's standard as criteria and examples in `references/`, and checks its result against them. Any material
  works, also an argument, a news story or a poem: the method is read from what its author does, what its people do,
  or what it asks of its reader. Bodily skills become `practice` routines that guide you and ask what you noticed

**Memory.** Every run builds on a local memory of the project (git repository) or, outside a project, of the
conversation, and adds to it: the current framing, terms and facts, assumptions and their status, open questions for
you, your answers, next steps, and each run's answers in brief. A second run therefore starts where the first ended.
The memory is created by the first run and lives in `~/.thinking-routines/memory/`, never in a repository.
If a private [knowledge-bucket](https://github.com/ErikHuuskonen) source library is cloned on the machine, runs also
draw on its sources, and its `/kb-push` can file the conversation and its memory next to them.

After every run the plugin checks that all steps were executed in an order the routine allows and that the memory
grew, and shows `✓ five-whys: 5/5 steps, path valid · memory 4 → 11` or a warning.

Theory: [`docs/THEORY.md`](docs/THEORY.md).

Format and contribution rules: [`CLAUDE.md`](CLAUDE.md).

## License

MIT, see [`LICENSE`](LICENSE). The methods belong to their authors; the routines are our own wording, with sources in each `SOURCE.md`.
