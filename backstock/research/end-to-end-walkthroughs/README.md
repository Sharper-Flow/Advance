# End-to-end walkthroughs (research round R-B)

**Date:** 2026-12-11. **What:** eight paper simulations of the TurboGoost architecture, each walked step by step through the ten components and the work-item lifecycle, recording which records are read and written, who decides, what each model sees and roughly how large it is, and where enforcement acts. Every point where the design is undefined, contradictory, missing a record or interface, or spending more context than it should is logged as a finding. **Reasoning only:** no code, no experiments, no technology selected.
**Status:** research (back-stock). Nothing here is agreed. The consolidated findings and the proposed fixes are in [core/proposals/end-to-end-walkthrough-findings-2026-12-11.md](../../../core/proposals/end-to-end-walkthrough-findings-2026-12-11.md).
**Labels:** [A §n] agreed, [P] existing proposal, [N] new proposal from this round, [E] external evidence, [I] inference, [O] open.

## Files
| File | Walk | Main stresses | Findings |
|---|---|---|---|
| [00-method-and-cast.md](00-method-and-cast.md) | Method, roles, the context yardstick | How walks are recorded; size estimates used | n/a |
| [01-small-bug-fix.md](01-small-bug-fix.md) | 1. Small bug fix | Minimum path, work-item intake, acceptance with no clause, untrusted trigger | 7 |
| [02-feature-with-extensive-elicitation.md](02-feature-with-extensive-elicitation.md) | 2. New feature, extensive up-front elicitation | Ownership pass, grill-me, gap finder, clause scope versus path scope, acceptance before an interface | 9 |
| [03-contract-silent-unclear-ownership.md](03-contract-silent-unclear-ownership.md) | 3. Contract silent, ownership unclear, Jon away | Classification before a diff exists, straddles, tentative work | 8 |
| [04-amendment-while-work-in-flight.md](04-amendment-while-work-in-flight.md) | 4. Intent amendment mid-flight | Clause stamps miss new clauses, boundaries, suspect work on main | 9 |
| [05-parallel-overlap-at-merge-queue.md](05-parallel-overlap-at-merge-queue.md) | 5. Two agents overlap at the queue | Undeclared read sets, interface changes as Plan changes, rejection routing, starvation, re-verification | 7 |
| [06-verifier-rejection-and-tampering.md](06-verifier-rejection-and-tampering.md) | 6. Verifier rejects; builder tampers and exceeds ceiling | Verifier reading becomes the Contract, suite location, persistence through extensions, self-granted capability | 10 |
| [07-stale-rule-conflict-and-promotion.md](07-stale-rule-conflict-and-promotion.md) | 7. Stale rule, conflict, tainted finding, promotion | Stale restatements, rule kind, comply or park, taint clearing | 9 |
| [08-budget-exhaustion-and-synthesis.md](08-budget-exhaustion-and-synthesis.md) | 8. Budget exhaustion, conflicting results, termination | Left-undone from facts, budget records, context cap as the binding budget | 8 |
| [09-event-log-retention.md](09-event-log-retention.md) | J14 note | Event-log classes and retention | proposal |
| [10-act-point-mismatch-paths.md](10-act-point-mismatch-paths.md) | The six mismatch paths asked for by the piece-contracts round (R-C) | Stale questions at Jon, phantoms, epoch fencing, enforcement drift, verified-then-amended, absent pieces | 4 |

## Headline ([I])
The deterministic spine (admission, context build, queue, promotion gate, report) held in every walk with no model and no human. The joins that failed are where *meaning* has to cross into *predicates*: what a work item is, which areas a path belongs to, what a plan will do before there is a diff, which clause a test checks, and which reading of a clause is Jon's. Most fixes are small records that let plain code do the crossing, and none raises any model's context.

## Dependencies
- Round R-A (minimum record schema) and round R-C (piece contracts) landed while this round ran. The consolidated proposal reconciles every finding with both: where they already fix a finding it becomes a check on them, and section 4 there lists what is still needed from the schema. Findings marked **schema-dependent** in the walk files were written before that reconciliation.
- The tracker, plan, principles and architecture documents are maintained by another thread and are **not edited here**; the consolidated proposal, section 5, lists what in them should change.
