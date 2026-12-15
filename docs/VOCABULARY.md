# Vocabulary of inputs and outputs

Every routine declares what it needs before step 1 (`needs:`) and what it produces (`output-kind:`), using only the
terms below. `tools/build_index.py` checks the terms and builds `PROBLEM_MAP.md` from them, and `suggest-routine`
finds routines by the output a problem needs. Keep the list short: add a term only when no existing one fits, and
describe it so that a problem can be sorted into it in one reading.

**Counts as:** an output that also satisfies another need. A routine that needs the second term can take the first.
It is not transitive: list every term it counts as.

| term | meaning | counts as |
|---|---|---|
| situation | something is happening or puzzling, not yet framed as a problem | |
| observed-problem | a concrete failure or symptom that has happened: what, where, when | situation |
| claim | a statement, belief or rule that someone holds or acts on | situation |
| goal | what should exist or be true at the end, stated loosely | |
| problem-statement | what is sought, what is given, and the requirements the answer must meet | goal |
| framing | an explicit account of what a situation essentially is, with comparisons to test it | problem-statement |
| root-cause | a cause of an observed problem that can be acted on | problem-statement |
| foundation | where a chain of why-questions stops producing new questions (a circle, an accepted premise or a bare observation), and which of these it is: what the knowledge rests on | |
| assessment | a judgement of how well a claim or argument holds: its premises, the patterns of its inferences, and which tests it passes, fails or leaves open | |
| options | two or more alternatives to choose between | |
| decision | a chosen option with its reasons | plan |
| plan | a course of action not yet carried out: what, by whom, to achieve what | |
| design | the structure of a system or artifact to be built, with the reason for each part | plan |
| solution | an answer to a problem statement, worked out and checked | |
| risk-list | the ways a plan is likely to fail, ranked, with changes to the plan | |
| text | a finished piece of writing for readers: an article, essay, report or reportage | |
| material | a book, transcript, notes or conversation that teaches a method | |
| routine | an executable routine in this bank | |
