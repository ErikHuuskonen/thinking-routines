# Source: five-whys

- Work: the "5 Whys" technique of the Toyota Production System
- Author: commonly attributed to Sakichi Toyoda; described by Taiichi Ohno in *Toyota Production System* (1978/1988)
- Location: general method, widely documented
- Link: —

## Move map

One row per step of the step map: which move of the source the step performs.

| step | move | location in source | explicit / inferred |
|---|---|---|---|
| 1 | state the problem as an observed fact | general method | explicit |
| 2 | ask why of the previous answer, until the cause is actionable | general method | explicit |
| 3 | check the chain backwards with "therefore" | — | inferred: guards against a broken causal link |
| 4 | choose one change that removes the root cause | general method (countermeasure) | explicit |
| 5 | define how to verify that the change worked | — | inferred: makes the routine end in a checkable action |
| 6 | name where the chain ends and what it rests on | Agrippa's trilemma (Sextus Empiricus, *Outlines of Pyrrhonism* I; Albert 1968, "Münchhausen trilemma") | inferred: added 15.12.2026 so that a chain without an actionable cause still yields a result |

## Interpretations

- The number five is a rule of thumb, not a requirement: the loop stops when the cause is actionable (MAX 7).
- Step 3 (backward "therefore" check, with a jump back) and step 5 (verification) are added to make the routine end in an action.
- This routine is the format example of the repo.
- Step 6 and the second stop condition of step 2 come from the owner's view that a why-chain which closes on itself
  is a result: it shows the foundation of the knowledge. The three kinds of end follow Agrippa's trilemma.
