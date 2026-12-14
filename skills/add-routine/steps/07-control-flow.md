# Step 07: Control flow

**Question:** Where does the method repeat or branch, and what ends each loop?

## How to answer

- Look for: "repeat until", "keep going", "for each …", "if …, go back", "if …, skip", "stop when".
- Write loops and branches only in the step map syntax (`skills/run-routine/SKILL.md` §3):
  - `REPEAT a-b UNTIL <condition> (MAX k)` under the last step of the loop.
  - `IF <condition> GOTO N` forward, `IF <condition> GOTO N (MAX k)` backward, `IF <condition> GOTO END`.
- Every loop needs an ending condition that can be checked from the answers, and a `MAX`.
  Choose `MAX` from the method (e.g. "five whys" → 5–7); if the method gives none, use 3.
- "For each item" loops: write one step that answers for all items in a list, unless each item needs several steps;
  then use `REPEAT` with "UNTIL every item is done (MAX n)".
- No control flow is a valid answer; most methods are linear.
