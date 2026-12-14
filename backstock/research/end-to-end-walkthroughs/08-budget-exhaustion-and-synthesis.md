# Walk 8. Budget exhaustion during a parallel investigation; synthesis of conflicting results; termination and resume

**Stresses:** budgets and stopping [P round 8 J9, D-11]; result synthesis [P round 8 J8]; termination records and resume; event-log retention (J14).

## Scenario and starting state
Before architecting a search feature, the architect needs to know whether the database's built-in full-text search meets a clause "search returns in under 300 ms for 1M records". C4 spawns three investigators in parallel: I1 reads the database documentation, I2 benchmarks on a synthetic dataset, I3 looks at how two similar open-source projects solved it. The work item's budget (Jon's ceiling, P1) is 400k total tokens and 2 hours wall-clock. I2's benchmark loops on data generation and burns budget.

## Step table
| # | Step | Component | Who decides | Reads | Writes | What a model sees, peak | Enforcement |
|---|---|---|---|---|---|---|---|
| a | Allocate | C4 | Plain code within Jon's ceiling | Work-item budget | Allocation per investigator | none | |
| b | Run | I1, I2, I3 | Agents | Docs, repo, web | Partial evidence | I1 ~12k, I2 **grows to the context cap** with benchmark output, I3 ~14k | C9 counts and caps |
| c | I2 overshoots its allocation | C10 counts, C9 enforces | Plain code | Usage | Forced stop | | C9 |
| d | Termination record for I2 | C9/C4 | **Plain code from observable facts** [P round 8] | Branch, evidence ids | Outcome `budget_exhausted_partial`; resume handle; "left undone" line: **who writes it?** | none | |
| e | Results conflict | C4 reduce | Plain code dedups by evidence root | F(I1): "meets 300 ms with index type X" (docs); F(I3): "both projects moved to an external engine" | Claim records | none | |
| f | Adjudicate | C6 fresh context | Agent | Two claims + evidence pointers, I2's partial numbers | Adjudication: "insufficient; I2's partial run shows 450 ms at 200k records" | 1.3k + claims 1k + evidence excerpts 3k: **~5k** | |
| g | Re-allocate or escalate | C4 | Plain code: inside the ceiling? | Remaining budget 90k | Retry I2 with a fixed dataset, or replan | | Raising the ceiling is P1 |
| h | Report | C10 | Plain code | Events | Report lines | none | |

## Findings
| Id | Type | Finding | Bears on |
|---|---|---|---|
| W8-1 | X | **"Left undone" cannot be written from observable facts.** Round 8 says termination records are written by harness code, never the stopping agent, and include "left undone in one bounded line". What is left undone is semantic; code can only list unfinished *checkable* items. Proposed: left-undone is derived from the work item's acceptance items or plan sub-items not yet passing (observable), plus an optional agent note labelled as a claim. That needs the work item to carry checkable sub-items (walk 1, W1-1). | J9; D-11 (correction) |
| W8-2 | U | **Budgets have no record.** Allocation, remaining and used must live somewhere C4 reads, C9 enforces and C10 counts. The work-item record (W1-1) is the natural home, with the ceiling as a separate Jon-owned record that C4 cannot write. | J9; schema-dependent |
| W8-3 | C | **The context cap is the real budget for peak context.** I2 hit the per-increment context-length cap (J21) before its token allocation. Under Jon's measure the context cap is the binding constraint and the token allocation is secondary. The design names both but does not say which wins or what the agent sees as its countdown. Proposed: the harness shows one countdown (whichever runs out first), a few tokens [P round 8]. | J21, J9; D-08 |
| W8-4 | U | **Reduce needs evidence roots that exist.** "Deduplicate by evidence root" [P J8] requires every finding to carry the identity of its sources, set by the harness, not claimed by the investigator. That is the same origin tagging as taint [P J11]: one mechanism, two uses. Should be stated once. | J8, J11 |
| W8-5 | U | **Partial results as evidence.** I2's partial benchmark (450 ms at 200k) decided the adjudication. Round 8 requires partial work to be preserved; the adjudicator needs it as an evidence record with its incompleteness stated. The termination record's partial-work refs must point to evidence records, not just a branch. | J8, J9 |
| W8-6 | U | **Wall-clock.** D-11 proposes wall-clock as a soft limit. With three investigators in parallel, wall-clock and tokens diverge; Jon's ceiling here names both. Whether wall-clock is Jon's to set per work item or a harness default is open (round 8 already asks). | J9; D-11 |
| W8-7 | U | **Degradation ladder and quality.** Round 8's default on exhaustion is "degrade (cheaper model tier, read-only), then stop". A cheaper tier for a benchmark is harmless; for an adjudicator it lowers the quality of a decision. Proposed: degradation never applies to C6 (verification and adjudication) or to anything whose output is promoted. | J9 |
| W8-8 | R | **Event-log retention (J14).** This walk needed: usage events (for C9 and C10), termination records, claim and adjudication records, and raw tool output (benchmark logs). Retention needs differ: authority events and termination records are audit; raw tool output is diagnosis. See the J14 note in this folder ([09-event-log-retention.md](09-event-log-retention.md)). | J14 |

## What worked
- C4 allocating, C9 enforcing and C10 counting meant no component judged its own limit [P round 8].
- The forced stop lost at most one step because the investigator's state was on a branch and in evidence records.
- The adjudicator saw ~5k, not three transcripts.

## Proposed fixes ([N])
- **Left-undone derived from unmet checkable items** (W8-1).
- **Budget lines on the work item; ceiling as a separate Jon-owned record** (W8-2).
- **One countdown, whichever limit binds first** (W8-3).
- **One origin-tagging mechanism serves taint and evidence-root dedup** (W8-4).
- **No degradation for verification, adjudication or promoted output** (W8-7).
