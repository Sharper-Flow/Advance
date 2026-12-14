# 02. Precedents compared, and which elements TurboGoost could take

Labels: see [README](README.md). Rows marked [R] come from the project's Charcoal and Concord reads; the rest from file 01. The last column is **[I]**: my reading of what an element would need to become in TurboGoost. Jon: "Take elements from concord and charcoal and their research, not necessarily their practice" [A §12]; the same rule is applied to every precedent here.

## 1. Question sessions side by side
| Dimension | Grilling (grill-me) | Spec Kit clarify | Charcoal `/coal` [R] | Concord asking [R] | AskUserQuestion (Claude SDK) | Element for TurboGoost [I] |
|---|---|---|---|---|---|---|
| Unit asked | A decision node in a design tree | One ambiguity from a 10-category scan | A decision evidence cannot settle | One question that changes the outcome | 1 to 4 multiple-choice questions | A **question record** owned by a user domain and a catalogue item or decision slot |
| Facts versus decisions | Facts looked up by a fresh sub-agent | Not explicit | Asking for a discoverable fact "is a violation" | "Do not ask for a fact you can look up" | Not addressed | Fact or decision is a hard admission filter, with the investigation's evidence ids on the record |
| Recommendation | Yes, phrased so "yes" accepts it | Recommended option or suggested answer | Recommended answer and consequence | Recommendation and material risks | Options with descriptions, no marked default | Recommendation **and the consequence of each option**; "accept recommended" is one action |
| Ordering | Frontier of the dependency tree | Impact times uncertainty | Dependency order; ask alone if it shapes the next | Not specified | Caller decides | Dependency frontier first, then a priority key (blocked work, foundation rank, expected value) |
| Batching | Whole frontier in one round | None (one at a time) | Group only independent ones (spec); one at a time (skills) | One at a time | Up to 4 per call | **Batch = the frontier, held by the Channel; shown to Jon one at a time** [A §12] |
| Cap | None; ends when frontier empty | 5 per session | None | None | 4 per call | None [A §12]; ends on coverage |
| Coverage | Every branch visited | Category table: Clear, Partial, Missing → Resolved, Deferred, Clear, Outstanding | Every concern gets a disposition; not-applicable shown with reason, reinstatable | None | None | Catalogue disposition per item plus a coverage report with statuses |
| Answers become | Shared understanding in the conversation | Bullets in the spec plus edited sections | Decision records with quoted wording, `replaces` chain | n/a | A string returned to the model | **Answer record captured verbatim by the Channel, never retyped by a model**; clause drafted from it and confirmed |
| Stop | Frontier empty and user confirms shared understanding | Cap, all resolved, or stop word | Sufficiency conditions plus challenge plus user review | n/a | n/a | Harness-computed sufficiency predicates plus Jon's declaration |
| Pause and resume | Conversation-bound | Session-bound; answers already saved | State held by server; resume returns phase, open items, settled decisions, next step | n/a | Callback may pend; hook may defer and resume from a persisted session | Queue and records are the state; no model context survives between questions |
| Model context | One growing conversation | One conversation | Server holds state; model context still conversational | n/a | Caller's context | **No model holds the dialogue.** Each elicitor round starts fresh from the frontier brief |

**Main gap in every precedent [I]:** each keeps the interview inside one model conversation. Even Charcoal, which stores state outside, runs the asking in the conversational context. Under TurboGoost's leading measure (size of what a model sees at once [A §11]) and with no question cap, that context would grow without bound. The design in the proposal removes the model from the presentation loop entirely: the Channel presents and records with no model, and models are called only to generate a round and to draft clauses.

## 2. Readiness gates compared
| Gate | Criteria | Who declares | Element for TurboGoost [I] |
|---|---|---|---|
| Spec Kit clarify end | Cap reached, all resolved, or user says stop | User or count | Rejected: count and fatigue are what Jon wants the stage not to end on |
| Grilling end | Frontier empty, branches visited, no assumed facts, user confirms shared understanding | User confirms | Keep "frontier empty" and "user confirms" |
| Charcoal final confirmation | No unresolved material decision; every critical requirement has an observable check; unknowns named with impact; user reviewed; every concern disposed | Server refuses until conditions hold; user confirms | Keep as the floor; split material decisions by owner |
| START (Definition of Ready for an architectural decision) | Stakeholders known; most responsible moment; two or more alternatives; requirements and drivers documented; template ready | Architect role | Per-increment readiness, agent-governed side |
| ecADR (Definition of Done) | Evidence; criteria and alternatives; agreement after challenge; documented; realization and review plan | Team after peer challenge | Per-increment, maps to P2 independent approval and evidence |
| Capture-recapture | Estimated remaining defects below a target | Inspection lead | A residual estimate shown in the coverage report, not a gate (needs four or more independent sources and underestimates) |

## 3. Reports compared
| Precedent | What it leads with | Detail model | Element for TurboGoost [I] |
|---|---|---|---|
| Spec Kit coverage summary | Category table with status | Spec file sections | The coverage table, with dispositions instead of four statuses |
| Construction substitution request | Specified item versus proposed substitute | Attached data sheets, tests, cost and time effects | The substitution line: from, to, why, effect on outcome, cost, risk, schedule; evidence link |
| ADR or MADR | Title and status | Context, drivers, options, outcome, consequences, confirmation | Each report line links to one decision record; the report never inlines it |
| Keep a Changelog style release notes | Grouped by change type (added, changed, removed, fixed) | Links to issues and commits | Group report lines by what Jon may want to do, not by component |
| PR description study (E3 in file 01) | Feedback type requested | Purpose and explanation for history | Open with "Needs you: n" |
| Spec Kit, Charcoal, grilling | No report for parked decisions | n/a | **No precedent found for a "while you were away" digest** in agent tools; the design draws on notification digests and the class-7 park rule [A §9 P3] |
