# Grill-me flow, sufficiency threshold and reports (research round R-F, 2026-12-11)

**What this is:** the research behind round R-F in [core/synthesis/completion-tracker.md](../../../core/synthesis/completion-tracker.md): the question/ask flow Jon described as grill-me, a threshold for when enough is agreed before implementation (open question Q09, parts T27, T30, joins J15, J33), and the layouts of the reports the design implies. The proposal drawn from it is [core/proposals/grill-me-flow-sufficiency-and-reports-2026-12-11.md](../../../core/proposals/grill-me-flow-sufficiency-and-reports-2026-12-11.md). Nothing here is an agreement or selects a technology.

**Jon's words this round answers to** [A §11, §12]: "the agent must elicit as many possible answers from the user about the things that are in user ownership domains as possible UP FRONT"; "I prefer as a user to be asked one question at a time, but this could be in the format of a list of questions being asked through a question/ask tool so they are presented to me one at a time but batched for the agent. That's the grill-me / grilling method."; "No limit on questions in that early stage for users. We need to figure out a way to make sure we close as many gaps as possible before implementation starts."; "Take elements from concord and charcoal and their research, not necessarily their practice."

## Labels used in every file
| Tag | Meaning |
|---|---|
| [A §n] | Agreed, principles file section n |
| [P] | An existing TurboGoost proposal, not approved |
| [R] | Read in Charcoal or Concord by an earlier project round |
| [E H/M/L/J] | External evidence: strong, moderate, weak, or judgment/practice only. Read depth is stated per source |
| [I] | My inference |
| [N] | New proposal |

## Files
| File | Question it answers |
|---|---|
| [01-external-evidence.md](01-external-evidence.md) | What existing work says about question sessions, question selection, presenting questions, readiness and sufficiency, decision logs and change summaries; read depth and grade per source |
| [02-precedents-compared.md](02-precedents-compared.md) | Grilling, Spec Kit clarify, Charcoal, Concord, the Claude SDK ask tool, START and ecADR, substitution requests and changelogs compared, with the element TurboGoost could take from each |

## What was read, and how deeply
- **Read in full (project files):** README, core/README, principles-and-decisions (all sections), turbogoost-architecture-plan, the R-F, T27, T30, J15 rows of the completion tracker, intent-contract-elicitation proposal, elicitation gap-finder proposal, reserved-class-7 proposal v2, Charcoal research files 02, 03, 04 and README.
- **Read in part (project files):** piece-contracts proposal (Human Channel, Elicitation, Gap Finder, Instrumentation contracts, act points A3 and A4, questions), end-to-end walkthrough findings (rows 9, 16, 17, 18 and questions), minimum record schema (kinds, writer table, worked example), architecture-components-and-flows (report and coverage-report rows, lifecycle step 1), concord-best-parts (asking protocol), open-questions Q09, gap list A8.
- **External:** see file 01; every source has its depth stated. Most are fetch summaries or abstracts. Only the Claude SDK documentation page was read as full text.

## Headline [I]
1. **Grill-me already exists as a round over a dependency frontier**, and Jon's version only changes the presentation: the frontier is the batch the agent produces; the person sees it one item at a time. The precedents all keep the dialogue inside one model conversation, which is what TurboGoost must not do with no question cap.
2. **No precedent stops on coverage alone**, and requirements completeness cannot be proved. The defensible threshold is coverage of a stated reference set, checked by plain code, plus the owner's declaration; plus a separate, risk-scaled readiness check per increment (START and ecADR give the shape).
3. **Recommended answers are defaults, and defaults pull.** They make an extensive session affordable in Jon's time and also bias answers. Measure the acceptance rate and add friction only where a clause is critical.
4. **Reports should lead with what the reader must do**, group by action rather than by component, and link every line to its record. Substitution requests in construction are the closest mature precedent for the substitution lines.
