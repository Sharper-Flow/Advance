# 15. Joins ledger: first-pass weak joins now closed or still open, and new joins

**What this is:** the bookkeeping behind the consolidated proposal. Every first-pass rank (1 to 23) with its state after this pass, then the new joins this pass found, numbered from J48 because the tracker uses J1 to J47. States: **Closed** (a proposal now fills it and the walks crossed it), **Mostly closed** (filled, with a residue named), **Open** (no proposal adopted the fix), **Contradicted** (a later proposal undoes the fix). Closed means closed on paper, pending Jon's approval and the experiments.

## A. First-pass ranks
| Rank | Join (tracker id) | State | What closed it, or what remains | Walk |
|---|---|---|---|---|
| 1 | Work item has no fields (J30) | Mostly closed | Fields now come from R-B, R-F (`blocks`), R-K (lease, budget lines, partial-work refs, orchestration version) and R-C (epoch); one consolidated list is in the proposal's appendix A. Remains: who writes goal and basis (S2-1-2) | 1, 13 |
| 2 | Clause scope pinned to paths (J31) | Mostly closed | Area records adopted by R-I. New seams J55, J56, J57 | 2, 12 |
| 3 | Classification before a diff (J32) | Mostly closed | Declared effects used by R-F tiers and R-I preservation. Remains: per-language checking of declared against actual (S2-5-3) | 3, 5 |
| 4 | Verifier reading becomes the Contract (J7) | Closed | D-13 plus the divergence check; E10 tests the readers | 6 |
| 5 | Acceptance mechanics (J35) | Mostly closed | (a) suite from protected store closed and strengthened by TM-4; (b) D-32 still open, now implementable (J49); (c) verifier sees the declared interface: unchanged proposal; (d) closed by R-F interface-free examples; (e) closed by D-40 with the critical predicate (J58) | 2, 6, 14 |
| 6 | Effects outside records unfenced (T20, J13, J28, J29) | Closed | TM-2 epoch-bound tokens, D-37, TM-5; made stronger by J48 (no agent push at all) | 6 |
| 7 | Self-granted capability (J36) | Closed | D-43, R-J T8 | 6 |
| 8 | Stale restatements (J34) | **Open** | Not adopted by R-A; lint proposed again (S2-7-1) | 7 |
| 9 | Human asks from many sources (J33) | Closed | R-F question record, one queue, grouping. Residue: ask-cap unit (S2-3-1), card count (S2-2-5) | 3, 9, 10 |
| 10 | Peak measure holes (J21, J22) | Mostly closed | Investigators count in M2 (plan 11a). Remains: paged reads and per-call output caps not adopted beyond D-08's calibration; floor understated (J62) | 1, 8 |
| 11 | Queue treats every rejection alike (J6, J7) | Mostly closed | R-K classes, causes, right of way, flaky re-run. New: one return record (J50), one ledger (J51), flaky gaming (J66) | 5, 14 |
| 12 | Amendment mechanics (J5) | **Contradicted in part** | Boundary and suspect closed; R-K's revert trigger and restart rule contradict D-07 (J52) | 4 |
| 13 | Termination and budget (J9) | Mostly closed | Counting in Enforcement, budget lines, left-undone. **Degradation contradicts D-46** (S2-8-1) | 8 |
| 14 | Challenges and taint (T10, J11) | Closed | D-41; S2-7-3 states the harness-taint origin rule that D-41 relies on | 7 |
| 15 | Untrusted triggers (J37) | Closed | D-42, D-72 | 1 |
| 16 | Proportionality (T30) | Mostly closed | R-F tiers; merge the two tables (S2-1-3) | 1 |
| 17 | Architect blind to ownership (J2) | **Open** | No proposal adopted the reserved-here line | 3 |
| 18 | Elicitation internals (J24, T06) | Closed | R-F frontier, residue, D-39. New: residue without the gap finder (J59) | 9 |
| 19 | Invalidation missed new clauses (J4) | Closed | Phantom rule. Refinement: result equality (J57) | 4 |
| 20 | Rule kind and slot on mandatory records (J10) | **Open** | Not adopted; lint proposed again (S2-7-2) | 7 |
| 21 | Origin tagging specified twice (J8, J11) | Closed | R-A `origin` | 8 |
| 22 | Event-log retention (J14) | Closed | D-44 | 10 |
| 23 | Read sets undeclared (J20) | Open by design | Experiment E6 decides | 5 |
Summary: 10 closed (ranks 4, 6, 7, 9, 14, 15, 18, 19, 21, 22), 8 mostly closed (1, 2, 3, 5, 10, 11, 13, 16), 4 open (8, 17, 20, 23), 1 contradicted in part (12).

## B. The five contradictions the coordinator flagged
| Flag | Join | Verdict | Proposed fix (walk) |
|---|---|---|---|
| Checkpoint commits versus Git hardening | J48 (with J40) | Real: committing in the agent workspace runs planted Git code, and the trigger comes from an untrusted event stream | Trusted-side work-tree snapshot, committed in a clean trusted clone, pushed by the trusted side; agent holds no push credential; trigger at the model-call gateway or a periodic bound (6) |
| Whether a builder may read the acceptance check | J35, J49 | Option (b) is impossible with an ordinary clone (test history in `.git/objects`) | Executable suite in its own protected store, outside the product repository; builder sees clause and confirmed examples; held-out variation required (6, 14) |
| Two retry counters | J51 | Worse than flagged: five or more counters, multiplying, with no rule on reset across epochs | One attempt ledger keyed by (increment, cause), never reset; "two strikes, then one rung up"; budget the only hard backstop (5) |
| One rejection payload, two classification schemes | J50 | Worse than flagged: four or five vocabularies | One return record with stage, class, cause, route, counter key (5) |
| omp version mismatch between measurements | J62 | Real, plus the final tool surface was never measured | Measure the floor per base-harness profile revision in pilot Block 0; reports cite `profile@rev`; upgrades re-measure (0) |

## C. New joins from this pass
| Join | What | Type | Fix (proposal) | Needs Jon? | Walk |
|---|---|---|---|---|---|
| J48 | Checkpoint provenance and trigger | Security, contradiction | Trusted-side snapshot; gateway or periodic trigger | Yes, it changes D-73's credential answer and D-80's mechanism | 6, 13 |
| J49 | Protected material in the agent clone's history | Security | Acceptance suite outside the product repository | Yes (D-32) | 6, 12 |
| J50 | One return record | Contradiction | Stage, class, cause, route, counter key | No (engineering) | 5 |
| J51 | Attempt ledger | Contradiction, overbuilt | Counters by cause, never reset; two strikes then up | No; numbers stay parameters | 5, 6 |
| J52 | One resume rule; revert only on same-basis failure | Contradiction | Stale work adoptable by the architect; amendment failures are fix work, not reverts | Yes (changes D-83's trigger list and D-07's mechanism) | 4, 13 |
| J53 | Defect correction versus the preservation clause | Contradiction | Per-area "defect-correction latitude" card at S5 | Yes | 1, 12 |
| J54 | Existing tests gameable as preservation checks | Security | Base tests run against the candidate at A6 | No | 12, 14 |
| J55 | Agent-owned area predicates bound Jon's clauses | Security | Whole acceptance suite at every merge; area-move lint | No | 2 |
| J56 | Feature and area as two scope hierarchies | Contradiction | Areas only; feature as a label | Yes (D-39 mechanism) | 2 |
| J57 | Invalidation storms from area growth | Excess work | Result equality at act points | No | 2 |
| J58 | Critical versus mandatory | Contradiction | One `critical` predicate; one combined confirm card | Yes (D-04, D-30, D-40) | 2, 9 |
| J59 | Challenger residue without the gap finder | Undefined | Residue computed by code | No | 9 |
| J60 | Digest from a fail-open piece | Contradiction | "Answer now" from the queue | No | 10 |
| J61 | Harness self-governance; crystallization demotion | Undefined | Editable layer as a project; dead-man lapse on slot assignments | Yes (with D-47, D-78) | 11 |
| J62 | Floor per base-harness profile | Measurement | Block 0 measures per `profile@rev` | No | 0 |
| J63 | Resume act point | Missing interface | A9 Resume or re-admit | No | 13 |
| J64 | Record catalogue spread over eight proposals | One-home risk | One consolidated catalogue (proposal appendix A) | No (with D-25) | all |
| J65 | Tier triggers over-tier | Overbuilt | Added interface T1 until released; tier per split part | Yes (D-58) | 3, 12 |
| J66 | Flaky re-run gaming | Security | Re-run pass counts only for tests flaky on main | Yes (D-85) | 14 |
| J67 | Lease wrapper location; store-outage grace | Security, robustness | Wrapper in the trusted domain; lease clock pauses during store outage | No | 13 |
