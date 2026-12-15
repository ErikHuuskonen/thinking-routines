# Source: system-design

- Work: *The System Design Primer*, sections "How to approach a system design interview question", the worked
  solution "Design Pastebin.com (or Bit.ly)", and the appendix (powers of two, latency numbers)
- Author: Donne Martin and contributors
- Location: README.md, "How to approach …" (steps 1–4, back-of-the-envelope); solutions/system_design/pastebin/README.md; README.md, "Appendix"
- Link: https://github.com/donnemartin/system-design-primer (licensed CC BY 4.0)

## Move map

One row per step of the step map: which move of the source the step performs.

| step | move | location in source | explicit / inferred |
|---|---|---|---|
| 1 | outline use cases and scope out what is not built | approach, step 1; example, step 1 (use cases, out of scope) | explicit |
| 2 | state constraints and assumptions | approach, step 1; example, "state assumptions" | explicit; split from step 1 so that qualities become measurable targets (inferred) |
| 3 | estimate usage by hand | approach, "back-of-the-envelope"; example, "calculate usage"; appendix | explicit |
| 4 | sketch the main components and connections, justify each | approach, step 2 | explicit; tracing each use case end to end is inferred from the example's per-use-case walk-throughs |
| 5 | design each core component in detail | approach, step 3; example, step 3 | explicit; naming a rejected alternative is inferred from "everything is a trade-off" and the example's SQL vs NoSQL discussion |
| 6 | identify the bottleneck given the constraints | approach, step 4; example, step 4 (benchmark, profile) | explicit |
| 7 | address it, weighing alternatives and trade-offs, and repeat | approach, step 4; example, step 4 (iterate, do not jump to the final design) | explicit |
| 8 | check the design against the standard | — | inferred: a making routine ends by checking its result against references/criteria.md |

## Interpretations

- The source frames the method as an interview conversation; the routine drops the interviewer and keeps the design
  process. Where the source says "clarify with your interviewer", the routine marks the item as an assumption to confirm.
- Step 2 separates qualities from use cases so they can be checked in step 8.
- The source's example is read-heavy. The transfer test (add-routine step 11) on a write-heavy problem showed that
  its scaling advice is one-sided; the criterion "scaling follows the read:write ratio" and the matching example were
  added in a second round of step 10.
- The source's component catalogue (DNS, CDN, load balancer, cache patterns …) is not copied: the routine asks for a
  reason per component instead; the catalogue stays in the source.
- All criteria, rules and examples are in our own words; the example systems are invented.
