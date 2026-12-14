# Walk 10 (new). The "while you were away" digest and parked decisions

**Scenario:** Jon is away for two days. Five work items run. While he is away: WI-301 parks on a reserved question (a new recurring service cost, walk 3); WI-302 meets an unowned area and proceeds tentatively on a branch; a question Jon deferred ("ask me when work reaches Retention") has its trigger fire; WI-304's host dies twice and its run is resumed both times; a merged increment breaks main's gates and is reverted first; WI-305 published a package to the team's private registry and the host died before the receipt, so the outcome is unknown; agents on WI-302 raise four further asks, one more than the cap.

## Step table
| # | Event | Piece | Who decides | Records written | Model sees | Enforcement |
|---|---|---|---|---|---|---|
| 1 | WI-301 parks | Authority, Channel | Code (P3) | Question (class blocking), work item state `blocked_on_owner` | none | Independent work continues |
| 2 | WI-302 unowned area | Authority | Code (D-02) | Ownership question; partial work `tentative`; tentative budget line | Builder about 12k | Branch only; no promotion |
| 3 | Deferred trigger fires | Channel | Code | Deferred question re-queued (class elicitation frontier) | none | |
| 4 | WI-304 crashes twice | Orchestrator sweep | Code (resume rule) | Two `interrupted` termination records; epochs 2 and 3; attempt ledger (crash) 2 of 2 | Resume brief about 3.6k each | Epoch fencing |
| 5 | Revert on main | Integration | Code (D-83: nothing released) | Revert merge; evidence `revoked`; dependants stale at next act point | none | Revert runs through the gates |
| 6 | WI-305 unknown publish | Orchestrator sweep | Code: never retried (D-81) | Effect intent status `unknown`; question to Jon | none | Reserved class (external action) |
| 7 | Ask cap reached on WI-302 | Channel | Code | Fourth ask held | none | T37 cap |
| 8 | Jon opens the Channel | Channel | Code builds the digest; Jon acts | Digest (see below) | none | |

**Digest Jon sees (layout from R-F C2, filled from this walk):**
```
 SINCE TUESDAY 18:40 · 4 questions wait for you · 2 tasks blocked · 1 proceeding tentatively
 ANSWER NOW (blocking first)
 1. A publish of export-sdk 1.4.0 may or may not have happened (host lost). Check and tell me.   blocks 1
 2. New export job service costs about $40 a month, recurring. Approve?                          blocks 1
 3. Who owns "notification emails"? (no owner on record)                     tentative work on branch
 4. Retention period for exports (you asked to be asked when work reached Retention)
 HELD   1 more request from agents on WI-302 (limit reached)                             [show]
 PROCEEDING TENTATIVELY   notification-emails branch · tentative budget 35% of cap
 DONE OR HANDLED WHILE AWAY   3 increments merged · 2 runs interrupted and resumed, at most one tool call lost · 1 revert on main (gates failed), re-verification pending
```

## Findings
| Id | Type | Finding | Bears on |
|---|---|---|---|
| S2-10-1 | X | **The digest is built by a fail-open piece.** R-F makes the digest a report; R-C makes Instrumentation (which builds reports) fail-open, catching up later. If Instrumentation lags, Jon could open the Channel and see "nothing waiting" while work is blocked on him. The "Answer now" part must be as reliable as the queue. | J15, J60 (new); D-60; R-C piece 13 |
| S2-10-2 | U | **What "the first time you return" means.** D-60 shows the digest the first time Jon returns after something parked. The Channel needs a definition of a return (first open after the last answer plus some idle period) or the digest shows on every open or never. | D-60 |
| S2-10-3 | U | **The unknown-outcome card needs its own options.** D-81 parks an unknown external effect for Jon, but the question record's options are generic. Jon must be able to answer "it happened" (writes a receipt with owner taint), "it did not, retry once" (a new intent with the same key) or "investigate" (an investigator task). | J44, D-81 |
| S2-10-4 | O | **The whole external-effect machinery serves a case the pilot may not have.** Effect intents, receipts, unknown outcomes and keyed retries exist for deploys, publishes, sends and payments. If TurboGoost's first versions never perform external effects themselves (Jon deploys and publishes), this machinery can wait. | J44; D-81; simplicity audit |
| S2-10-5 | — | **Nothing in the digest cost a model token**, and the grouped crash line ("2 runs interrupted and resumed") matched R-K §10. Parked partial work was not reaped (D-44, J-RK6). | J47 |

## Proposed fixes [N]
- **S2-10-1:** split the digest by source. The "Answer now" and "Held" sections are built by the Human Channel from the question queue in Records (fail-closed, current at the watermark shown). The "Done while away" section comes from Instrumentation and carries its own watermark, labelled "as of" when it lags.
- **S2-10-2:** a return is the first open of the Channel after at least one hour without Jon answering anything, if at least one question was admitted in that time. Parameter, not a principle.
- **S2-10-3:** a fixed card template for `unknown` effects with the three options above.
- **S2-10-4:** in v1, TurboGoost performs no external effect itself: deploys, publishes, sends and payments stay with Jon or his existing release pipeline, outside the harness. The intent-and-receipt machinery is built when Jon first approves an automated external effect. Merges to main stay in scope (they are internal and already exactly-once inside the queue). Question for Jon, inside the cut list.
