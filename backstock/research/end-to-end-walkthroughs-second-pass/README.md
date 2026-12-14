# Second-pass end-to-end walkthroughs (research round R-H)

**Date:** 2026-12-11. **What:** fourteen paper simulations of TurboGoost with **every current proposal applied together**: the eight first-pass scenarios re-walked, plus six new ones. Each walk tracks records read and written, who decides at each point, what each model context holds and roughly how large it is, and where enforcement acts. It hunts for places where the proposals contradict each other or leave a seam. A joins ledger maps every first-pass weak join to its state now, and gives the new joins tracker ids (J48 to J67). A simplicity audit asks whether the combined design has gathered mechanism that could be cut. **Reasoning only:** no code, no experiments, no technology selected.
**Status:** research (back-stock). Nothing here is agreed. The consolidated findings, proposed fixes and questions for Jon are in [core/proposals/second-pass-walkthrough-findings-2026-12-11.md](../../../core/proposals/second-pass-walkthrough-findings-2026-12-11.md). The first pass is in [../end-to-end-walkthroughs/](../end-to-end-walkthroughs/README.md).
**Labels:** [A §n] agreed, [P] existing proposal, [N] new proposal from this round, [E] external evidence, [I] inference, [O] open. Finding types: U undefined, X contradiction, R missing record or interface, C excess context, S security seam, O overbuilt.

## Files
| File | Walk | Main stresses | Key findings |
|---|---|---|---|
| [00-method-and-combined-design.md](00-method-and-combined-design.md) | Method, the combined design walked, cast and floors | Floor understated and version-mixed | S2-0-1 (J62) |
| [01-small-bug-fix.md](01-small-bug-fix.md) | 1. Bug fix in a brownfield, user-owned area | Preservation clause versus defect fixes; who writes goal and basis | S2-1-1 (J53) |
| [02-feature-with-extensive-elicitation.md](02-feature-with-extensive-elicitation.md) | 2. New feature, extensive elicitation | Feature versus area scope; areas narrowing Jon's clauses; invalidation storms; critical versus mandatory | J55 to J58 |
| [03-contract-silent-unclear-ownership.md](03-contract-silent-unclear-ownership.md) | 3. Contract silent, ownership unclear, Jon away | Ask-cap unit; recurring spend; tier per split part | S2-3-1 to S2-3-4 |
| [04-amendment-while-work-in-flight.md](04-amendment-while-work-in-flight.md) | 4. Amendment in flight | R-K restart and revert versus D-07 resume and keep | J52 |
| [05-parallel-overlap-at-merge-queue.md](05-parallel-overlap-at-merge-queue.md) | 5. Queue overlap | One return record; one attempt ledger; per-language effect checks | J50, J51 |
| [06-verifier-rejection-and-tampering.md](06-verifier-rejection-and-tampering.md) | 6. Verifier rejection and tampering | Checkpoint commits versus Git hardening; acceptance tests in the clone's history | J48, J49 |
| [07-stale-rule-conflict-and-promotion.md](07-stale-rule-conflict-and-promotion.md) | 7. Stale rule, conflict, tainted finding | Restatement basis and slot lints still open | S2-7-1, S2-7-2 |
| [08-budget-exhaustion-and-synthesis.md](08-budget-exhaustion-and-synthesis.md) | 8. Budget exhaustion and synthesis | Degradation versus fixed tiers; one observer of model traffic | S2-8-1, S2-8-4 |
| [09-full-elicitation-round.md](09-full-elicitation-round.md) | 9 (new). Full elicitation round with grill-me and the gap finder | Challenger residue without the gap finder; last echo; taint on recommendations | J59 |
| [10-away-digest-and-parked-decisions.md](10-away-digest-and-parked-decisions.md) | 10 (new). Away digest and parked decisions | Digest from a fail-open piece; unknown-outcome card; external effects in v1 | J60 |
| [11-crystallized-step-promote-and-demote.md](11-crystallized-step-promote-and-demote.md) | 11 (new). Crystallized step promoted and demoted | Harness self-governance; dead-man demotion; pinning | J61 |
| [12-brownfield-start-to-first-work-item.md](12-brownfield-start-to-first-work-item.md) | 12 (new). Brownfield start through the first work item | Existing tests gameable; additive endpoint over-tiered | J54, J65 |
| [13-crash-and-resume-mid-increment.md](13-crash-and-resume-mid-increment.md) | 13 (new). Crash and resume mid-increment | Resume act point; lease wrapper placement; store outage | J63, J67 |
| [14-agent-games-acceptance-check.md](14-agent-games-acceptance-check.md) | 14 (new). Agent games its acceptance check | Twelve gaming routes and what stops each; flaky re-run gaming; held-out cases | J66 |
| [15-joins-ledger.md](15-joins-ledger.md) | Bookkeeping | First-pass ranks closed or open; the five flagged contradictions; new joins J48 to J67 | |
| [16-simplicity-audit.md](16-simplicity-audit.md) | Bookkeeping | Merges, cuts and deferrals with costs and triggers | K1 to K18 |

## Headline [I]
The minimum-context goal held in every walk (no context above about 12k, every peak set by tool output). The places that failed are **between** proposals written in parallel: one round's mechanism runs into another round's protection. Examples: checkpoints against Git hardening, revert-first against keep-on-main, preservation against bug fixes, plan-owned areas against Jon-owned clauses, and the flaky re-run against gaming. Each fix is small plain code. The larger finding is that the harness itself, not its context, has grown complex. Merging overlapping vocabularies and deferring machinery built ahead of need would cut it back without touching an agreement.

## Rules followed
The principles file, the plan, the tracker and the architecture documents are maintained by another thread and were **not edited**. Section 6 of the consolidated proposal lists what in them should change.
