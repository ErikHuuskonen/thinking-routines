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
- "Which routine fits this?" or `/thinking-routines:suggest-routine` suggests routines from [`INDEX.md`](INDEX.md)
- `/add-routine <material>` turns the thinking method in a book, essay, paper, transcript or conversation into a new routine (from a local clone)

After every run the plugin checks that all steps were executed in an order the routine allows and shows
`✓ five-whys: 5/5 steps, path valid` or a warning naming the skipped steps.

Theory: [`docs/THEORY.md`](docs/THEORY.md).

Format and contribution rules: [`CLAUDE.md`](CLAUDE.md).

## License

MIT, see [`LICENSE`](LICENSE). The methods belong to their authors; the routines are our own wording, with sources in each `SOURCE.md`.
