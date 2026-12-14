# 00. Method, the combined design that was walked, cast and yardstick

**Round:** R-H, second-pass end-to-end walkthroughs ([completion tracker](../../../core/synthesis/completion-tracker.md) section 10, item 1). **Date:** 2026-12-11. **Kind:** reasoning only. No code, no experiments, no technology selected. omp.sh appears only as the working assumption behind the measured floor figures [A §11]; nothing below depends on it.
**Labels:** [A §n] agreed; [P name] existing proposal, not approved; **[N] new in this round (a proposal)**; [E] external evidence; [I] inference; [O] open. Finding ids are `S2-<walk>-<n>`; first-pass ids (W1-1 and so on) and first-pass ranks (rank 1 to 23) refer to [../end-to-end-walkthroughs/](../end-to-end-walkthroughs/README.md) and [the first-pass findings](../../../core/proposals/end-to-end-walkthrough-findings-2026-12-11.md).

## Why a second pass
The first pass ran before the record schema (R-A) was reconciled, and before the model slots (R-D), grill-me flow (R-F), brownfield bring-up (R-I), threat model (R-J) and crash recovery (R-K) existed. Each of those proposals was written against the design as it stood then, and each reads only parts of the others (they say so in their "what I read" lines). This pass assumes **all of them approved together, with the recommended answer to every D item in the tracker**, and looks for the places where they contradict each other or leave a seam. Where a proposal and an agreement disagree, the agreement wins and the disagreement is a finding.

## The combined design that was walked (one screen)
| Layer | What is assumed | Source |
|---|---|---|
| Records | Envelope of eleven authored fields plus `rev`, `seq`, `origin` with taint; kinds clause, ownership, answer, rule, decision, waiver, check, finding, evidence, amendment; derived enforcement, durability, change control, retention, load (always, task, on-demand, on-violation, never); supersede only; phantom rule | P R-A, D-25 to D-29 |
| Records added by later rounds | work item, area, question, readiness declaration, capability request, intake manifest, check baseline, base-harness profile, isolation profile, lease, effect intent and receipt, partial-work refs, termination record, deployed-configuration record, basis sidecar | P R-B ranks 1, 2, 7, 9; R-F A2; R-I; R-J TM-5; R-K §3; R-C §2 |
| Pieces | Thirteen pieces plus one shared scope resolver; one home per fact; basis beside every output, never in a context; eight act points A1 to A8 checked atomically; mismatch classes M0 to M5; about three trust zones | P R-C, D-16 |
| Decisions | Five-layer ladder L0 to L4; ownership sets the highest layer that may settle; models never decide in the authority and enforcement path; fixed model tier per role; crystallization as the first form of self-evolution | P R-D, D-19, D-45 to D-47 |
| Intent | Ownership pass, catalogue with dispositions, elicitor rounds over the dependency frontier, model-free Human Channel, verbatim answers, clause drafter, divergence readers on critical clauses, gap finder (fail-open), eight hard coverage conditions plus Jon's declaration, risk tiers T0 to T3 per increment, three reports | P R-F, gap finder, D-03, D-04, D-35, D-56 to D-61 |
| Bring-up | Stages S0 to S6; found material is evidence; five classes of found statement; preservation clause; first-touch adoption; ratchet gates | P R-I, D-62 to D-70 |
| Security | Trusted domain TM-1; credentials TM-2 (per-run, branch-scoped, epoch-bound tokens; model key outside); clean credential-free gate runner and clean clone for trusted Git work TM-3; protected set TM-4; base-harness profile TM-5; Rule of Two per role; decision-card integrity TM-7; "check appears wrong" emit TM-8; canaries | P R-J, D-71 to D-79 |
| Recovery | Rebuild not replay; checkpoint commit after every file-changing tool call; lease and epoch; ninth outcome `interrupted`; resume brief (normal brief plus about 1k); resume rule; partial-work labels; intent-then-receipt for effects; right of way after two queue losses; revert first | P R-K, D-80 to D-85 |
| Earlier fixes | Work-item record, area indirection, declared effects that only raise a classification, divergence check on clause-citing defects, suite run from the protected store, untrusted triggers, capability requests approved by the ceiling owner, M2 counts investigators | P R-B, D-39 to D-44 |

## How each walk is recorded
Same shape as the first pass, so the two can be compared row by row: scenario and starting records; a step table (piece, who decides, records read and written, what any model sees and roughly how large, where enforcement acts); findings typed **U** undefined, **X** contradiction between proposals, **R** missing record or interface, **C** excess context, **S** security seam, **O** overbuilt (mechanism that could be cut); and the first-pass findings the walk now shows closed or still open.

## Cast and context floors
| Role | Floor used | Basis |
|---|---|---|
| Builder, architect | about 2.2k: 1.9k measured for four tools and a replaced prompt, plus about 0.3k for the two agent-facing actions (lookup, emit) and the TM-8 enum value | [E MEASURED on omp 19.4.11] plus [I est]; see finding S2-0-1 |
| Verifier, acceptance author, investigator, elicitor, drafter, divergence reader, challenger | about 1.3k to 1.6k | [E MEASURED, two tools] plus [I] |
| Harness code (Records, Delivery, Authority, Human Channel, Integration, Promotion, Enforcement, Instrumentation, scope resolver) | none | no model |
Item sizes (brief line about 25 to 50 tokens, file read 1k to 4k, test output 0.3k to 3k, payload about 0.5k, finding 0.2k to 0.4k) are the first pass's yardstick, unchanged [I].

## S2-0-1, applies to every walk: the floor figure is understated and version-mixed (type C, X)
The measured floor (1.9k with four tools and a replaced prompt; 7.9k default) is for omp 19.4.11 [E MEASURED]. The threat model re-checked omp 19.5.1 [E-H SOURCE]. The combined design adds to the measured configuration: the TM-5 profile (discovery off, non-interactive approval failing closed; probably neutral or smaller), the two agent-facing actions of D-36 or the outbox format text, and the TM-8 enum value. None of that was measured together, on one pinned version. Every peak in this round therefore uses about 2.2k and should be read as an estimate with a lower bound of 1.9k. Proposed fix [N]: the floor is measured once per **base-harness profile revision** (TM-5's profile record, which pins version and hash), as the first model-free step of pilot Block 0, and every context figure in a report cites `profile@rev`. A base-harness upgrade (already reserved under D-78) re-measures the floor before use, alongside the canaries (D-79). Tracker: T34, T18, D-52, D-78; new join J62.

## Limits
Paper walks find joins that are missing or contradictory; they cannot show a filled join works. Sizes compare designs; they are not predictions. Every proposal walked is unapproved, so a changed answer from Jon changes the walk.
