# Theory: thinking methods as executable cognitive protocols

The idea of this repository: a way of thinking described in a book, essay, paper, video, podcast or conversation is
**formalized into an ordered series of questions** with which a language model can apply that method to new problems.
The method becomes explicit, reusable and executable. The meta-routine
[`add-routine`](../skills/add-routine/SKILL.md) performs this conversion; [`run-routine`](../skills/run-routine/SKILL.md)
executes the result.

## Concepts

| concept | meaning | where it appears here |
|---|---|---|
| **Thinking routines** | Repeatable sets of questions or short sequences of steps that guide thinking. Harvard's Project Zero defines them as simple structures that scaffold and support thinking, and keeps a Thinking Routines Toolbox (Ritchhart, Church & Morrison 2011). | the unit of this repo: one routine = one method |
| **Proceduralization** | Turning conceptual or declarative knowledge into an applicable procedure (Anderson 1982). | `add-routine` steps 2 and 5: description → ordered moves |
| **Cognitive task analysis** | Eliciting the mental moves, cues and decision points of expert performance, including the tacit ones (Crandall, Klein & Hoffman 2006). | `add-routine` step 6: explicit and inferred moves |
| **Guided inquiry** | Guiding thinking with systematic questions. | every step is one question |
| **Abduction** | Reasoning from an observed result to the explanation that would best account for it (Peirce); plausible, not certain, so it must be checked. | `add-routine` steps 5–6: the start state and result are fixed, the moves between them are inferred and replayed forward |
| **Socratic questioning** | A question-based method for examining assumptions, concepts and inferences (Paul & Elder). | question types in `add-routine` step 7 |
| **Cognitive scripting** | Representing a thought process as a predefined sequence of actions (cf. scripts, Schank & Abelson 1977). | the step map with `REPEAT` and `IF … GOTO` |
| **Cognitive scaffolding** | Supporting and guiding thinking with a predefined structure that the learner could not yet keep up alone (Wood, Bruner & Ross 1976). | `Done when:` criteria, step files, the state file |
| **Reasoning procedure** | A systematic method of reasoning. | the routine as executed by the model |
| **Craft knowledge and standards** | In a making process (design, writing) expertise includes the standard a result must meet, which apprentices learn from modelled examples and articulated criteria (Collins, Brown & Newman 1989); a pattern pairs a recurring problem with the core of its solution and the reasons it works (Alexander et al. 1977). | `kind: making`, `add-routine` step 11, `references/criteria.md` and `examples.md` |
| **Problem → solution indexes** | TRIZ maps a problem, recast in general terms, to the principles that solve that kind of problem (Altshuller); a pattern language links each pattern to the problem it solves and to the patterns that solve the new problems its solution creates (Alexander et al. 1977). | `docs/VOCABULARY.md`, `PROBLEM_MAP.md` (routines by output, chains), `suggest-routine` |
| **Knowing how vs. knowing that** | Knowing how to do something is not reducible to knowing facts about it (Ryle 1949); part of skill is tacit, known but not fully sayable (Polanyi 1966); rules help beginners, while experts act on recognised situations (Dreyfus & Dreyfus 1986). | routines are scaffolds, not the skill itself; `kind: practice` guides the person and asks for their report |
| **Move analysis of texts** | Every genre is a sequence of rhetorical moves that writers repeat (Swales 1990): any text, not only instructions, shows the moves of its author. | `add-routine` step 2: the three lenses (author, actor, reader) |
| **Argumentation schemes** | Everyday arguments follow recurring patterns (from analogy, from authority, from consequences …), each with critical questions that test it (Walton, Reed & Macagno 2008). | `add-routine` step 6: an argument's inferences become steps and their critical questions become checks |
| **Agrippa's trilemma** | A chain of justification ends in a circle, an accepted premise, or a regress cut off at some point (Sextus Empiricus; Albert 1968). Where it ends shows what the knowledge rests on. | `foundation` in `docs/VOCABULARY.md`; `five-whys` step 6 |
| **Making thinking visible** | Externalizing expert thinking so it can be observed and practised (Collins, Brown & Newman 1989; Ritchhart et al. 2011). | each step's answer is written under its own heading |
| **Transfer** | Applying what was learned to new, different situations (Perkins & Salomon 1992). | `add-routine` step 12: test on two unrelated problems |

## Why this suits language models

Explicit reasoning structures improve language-model reasoning: writing out intermediate steps (chain-of-thought,
Wei et al. 2022), planning before solving (Plan-and-Solve, Wang et al. 2023), decomposing into ordered subproblems
(Least-to-Most, Zhou et al. 2023), and selecting and composing reasoning modules into a task-specific structure
(Self-Discover, Zhou et al. 2024). A routine is such a structure, written once from a human source and reused:
`suggest-routine` selects one for the task, `run-routine` executes it against the conversation's problem.

## Design principles derived from the theory

1. **Algorithm only.** A routine holds questions and their order, never a problem or its context (transfer).
2. **One move, one question.** A step that needs two questions is two steps (guided inquiry, task analysis).
3. **Implicit moves are made explicit and marked as inferred** (task analysis; honesty about the source).
4. **Control flow is explicit and bounded**: loops and branches in a fixed syntax, every loop with a `MAX` (scripting).
5. **Completion criteria** make each step checkable (scaffolding).
6. **Transfer test before adding**: a routine must work on problems unlike its source's examples.
7. **A making process keeps its standard**: criteria and weak → good examples in our own words, and a final step that
   checks the result against them; otherwise the routine reproduces the process but not its quality.
8. **Any material can be mined**: read it through the author's, the actors' and the reader's lens; a story, an argument or a
   poem holds a method even when it teaches none on purpose. A practice keeps its cues and safety limits and asks the
   person for their report, because the skill itself cannot be written down whole.

## References

- Alexander, C., Ishikawa, S., & Silverstein, M. (1977). *A pattern language: Towns, buildings, construction*. Oxford University Press.
- Albert, H. (1968). *Traktat über kritische Vernunft*. Mohr Siebeck.
- Altshuller, G. (1984). *Creativity as an exact science: The theory of the solution of inventive problems*. Gordon and Breach.
- Anderson, J. R. (1982). Acquisition of cognitive skill. *Psychological Review*, 89(4), 369–406. https://doi.org/10.1037/0033-295X.89.4.369
- Dreyfus, H. L., & Dreyfus, S. E. (1986). *Mind over machine: The power of human intuition and expertise in the era of the computer*. Free Press.
- Collins, A., Brown, J. S., & Newman, S. E. (1989). Cognitive apprenticeship: Teaching the crafts of reading, writing, and mathematics. In L. B. Resnick (Ed.), *Knowing, learning, and instruction* (pp. 453–494). Erlbaum.
- Crandall, B., Klein, G., & Hoffman, R. R. (2006). *Working minds: A practitioner's guide to cognitive task analysis*. MIT Press. https://doi.org/10.7551/mitpress/7304.001.0001
- Polanyi, M. (1966). *The tacit dimension*. Doubleday.
- Peirce, C. S. (1903). Harvard lectures on pragmatism, lecture VII. In *Collected Papers*, vol. 5 (1934). Harvard University Press.
- Paul, R., & Elder, L. (2016). *The thinker's guide to Socratic questioning*. Foundation for Critical Thinking.
- Perkins, D. N., & Salomon, G. (1992). Transfer of learning. In *International encyclopedia of education* (2nd ed.). Pergamon.
- Ritchhart, R., Church, M., & Morrison, K. (2011). *Making thinking visible: How to promote engagement, understanding, and independence for all learners*. Jossey-Bass.
- Ryle, G. (1949). *The concept of mind*. Hutchinson.
- Schank, R. C., & Abelson, R. P. (1977).
- Sextus Empiricus. *Outlines of Pyrrhonism*, book I (the five modes of Agrippa).
- Swales, J. M. (1990). *Genre analysis: English in academic and research settings*. Cambridge University Press.
- Walton, D., Reed, C., & Macagno, F. (2008). *Argumentation schemes*. Cambridge University Press. *Scripts, plans, goals and understanding*. Erlbaum.
- Wang, L., et al. (2023). Plan-and-Solve prompting: Improving zero-shot chain-of-thought reasoning by large language models. *ACL 2023*. https://doi.org/10.18653/v1/2023.acl-long.147
- Wei, J., et al. (2022). Chain-of-thought prompting elicits reasoning in large language models. *NeurIPS 2022*.
- Wood, D., Bruner, J. S., & Ross, G. (1976). The role of tutoring in problem solving. *Journal of Child Psychology and Psychiatry*, 17(2), 89–100. https://doi.org/10.1111/j.1469-7610.1976.tb00381.x
- Zhou, D., et al. (2023). Least-to-most prompting enables complex reasoning in large language models. *ICLR 2023*.
- Zhou, P., et al. (2024). Self-Discover: Large language models self-compose reasoning structures. *NeurIPS 2024*.
- Project Zero, Harvard Graduate School of Education: Thinking Routines Toolbox, https://pz.harvard.edu/thinking-routines
