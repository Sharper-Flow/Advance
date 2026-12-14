# Walk 8 (second pass). Budget exhaustion, conflicting results, termination

**Scenario (as in the first pass):** before architecting search, three investigators run in parallel: I1 reads database documentation, I2 benchmarks on synthetic data, I3 studies two open-source projects. Clause: "search returns in under 300 ms for 1M records". Work-item budget (Jon's ceiling): 400k total tokens and 2 hours wall-clock. I2 loops on data generation and burns its budget.

## Step table
| # | Step | Piece | Who decides | Reads | Writes | Model sees (peak) | Enforcement |
|---|---|---|---|---|---|---|---|
| 1 | Allocation | Orchestrator | Agent-owned allocation inside Jon's ceiling (D-11) | Ceiling record, work item | Budget lines: I1 60k, I2 80k, I3 60k, reserve | none | Counting in Enforcement (D-11) |
| 2 | I2 loops | Enforcement | Code counts per model request | Request sizes | At 80k: run ends `budget_exhausted_partial`; partial result as a finding | I2 peak about 12k | Cap enforced outside the model; ideally at a model-call gateway (T31) |
| 3 | Consequence table | Orchestrator | **Round 8: "exhausted means degrade (cheaper model tier, read-only), then stop"** versus D-46: "a fixed tier per role, a cheaper tier only after a slot test" | | | | |
| 4 | Reduce | Orchestrator (C4) plus adjudicator S40 | Agent-owned; claims deduplicated by evidence root (`origin.source`) | Three findings | Typed claims; I1 and I3 disagree on index type; adjudicator picks with a checkable claim first | Adjudicator about 3k | |
| 5 | Termination record and report | Instrumentation | Code | Work item, findings | Left-undone derived from unmet sub-items | none | |

## Findings
| Id | Type | Finding | Bears on |
|---|---|---|---|
| S2-8-1 | X | **Degradation versus fixed tiers.** Round 8's default consequence table degrades to a cheaper tier on exhaustion. D-46 (R-D) fixes one tier per role and admits a cheaper tier only after a slot test; rank 13 already said no degradation for verification or anything promoted. A role that silently drops to an untested tier when money runs low is the opposite of D-46. | J9; D-11, D-46 |
| S2-8-2 | U | **Wall-clock and the lease use the same clock differently.** D-11 makes wall-clock a soft limit; R-K's lease uses time for liveness only. Fine as specified, but the two must not be confused in code: an investigator past its soft wall-clock is not dead. | D-11, J43 |
| S2-8-3 | C | Investigator peaks (about 12k) are the item's peak, and since plan item 11a they count in M2. The lever is still paged reads and output caps (rank 10), not yet adopted beyond D-08's calibration. | J21, J22 |
| S2-8-4 | O | **Where counting happens.** D-11 moved counting to Enforcement so it does not fail open; R-J's model-call gateway (an option for key custody) is the natural place: every request passes it, so it can count, cap and measure the leading measure without trusting the base harness. Today these are three mechanisms in three proposals (counting in Enforcement, M2 measurement in Instrumentation through the base's events, key custody in a gateway). | J21, J12, J23; D-11, T31 |

## Proposed fixes [N]
- **S2-8-1:** remove degradation from the consequence table: exhaustion stops with a termination record and a resume handle; a cheaper tier is used only where a slot passed its test, and then it is simply that slot's tier.
- **S2-8-4:** if Jon accepts the gateway (question in the findings proposal), make it the one trusted observation point for model traffic: key custody (TM-2), per-request size measurement (M2, M3), budget counting and caps (D-11), the manifest check against the serialized prompt (J12, J23), and the checkpoint trigger (S2-6-2). That removes the dependency on a base-harness pre-call hook. No technology is implied.

## First-pass findings in this walk
| First pass | Now |
|---|---|
| Rank 13 left-undone from facts | Closed: derived from unmet sub-items (R-K resume block uses the same) |
| Rank 13 budget records | Closed: budget lines on the work item, ceiling as Jon's record |
| Rank 13 degradation | **Contradiction remains** (S2-8-1) |
| Rank 13 counting placement | Closed (D-11, Enforcement) |
| Rank 21 origin tagging twice | Closed (R-A `origin.source` for deduplication) |
| Rank 10 peak measure holes | Half closed (investigators count); output caps open |
