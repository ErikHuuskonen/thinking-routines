# Source: pre-mortem

- Work: "Performing a Project Premortem", Harvard Business Review, September 2007
- Author: Gary Klein
- Location: whole article; this routine was built from secondary notes on it, not from the article's full text
- Link: https://hbr.org/2007/09/performing-a-project-premortem

## Move map

One row per step of the step map: which move of the source the step performs.

| step | move | location in source | explicit / inferred |
|---|---|---|---|
| 1 | pin down the plan, its success outcome and the judgement date | — | inferred: the source assumes a known plan |
| 2 | imagine the plan has already failed | the leader's framing for the meeting (via notes) | explicit |
| 3 | choose distinct viewpoints | — | inferred: stands in for the people in the room |
| 4 | explain the failure from each viewpoint, independently | each person writes reasons alone (via notes) | explicit |
| 5 | collect further reasons round by round until none are new | going round the room one reason at a time (via notes) | explicit |
| 6 | select the most serious threats | the project manager reviews the list (via notes) | explicit; rating inferred |
| 7 | change the plan against each threat | strengthening the plan (via notes) | explicit |
| 8 | check whether the changes create new ways to fail | — | inferred |
| 9 | set early signs and review dates | revisiting the list during the project (via notes) | explicit; early signs inferred |

## Interpretations

- Step 1 (stating the plan, a success outcome and a judgement date) is inferred: the method assumes a known plan and
  a point in time at which failure is imagined.
- Step 3 (viewpoints) is inferred: the source runs the method with a team whose members write independently. A single
  thinker or a model replaces the team members with distinct viewpoints; the step file keeps the team variant.
- Step 5 mirrors the source's round of collecting one reason at a time until all are recorded, turned into a loop that
  ends when a round adds nothing new.
- Step 6: the source says the most serious threats are picked; the criteria (likelihood and damage) and the limit of
  five are added.
- Step 8 (checking whether the changes create new failure reasons) is inferred, added so that strengthening the plan
  does not introduce untested weaknesses.
- Step 9 turns the source's advice to revisit the list during the project into early signs and review dates.
- Added after the transfer test: the option to mark a threat as unsolvable, and the output decision "rethink the
  plan", for cases where the plan should not go ahead as it is; and the explicit maximum of five selected threats.
- The source's arguments (why imagined certainty helps, lowering the social cost of voicing doubts) appear only in
  the purpose and as guidance in `step-guides/04-explain-failure.md`.
- Step 5 reworded by hand after generation for clarity.
- Generated with `add-routine` (its first real run) and reviewed before adding.
