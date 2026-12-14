# Walk 5 (second pass). Two agents overlap at the merge queue

**Scenario (as in the first pass):** agent A ("tenant-aware auth") changes `requireUser(req)` to `requireUser(req, tenantId)` in `src/auth/`. Agent B ("export status endpoint") adds a caller of `requireUser(req)` in `src/api/export/`. Write sets do not overlap; both are admitted. A reaches the queue first. **This pass** adds A's declared effects, R-K's rejection classes and causes, the right of way and the threat model's clean runner.

## Step table
| # | Step | Piece | Who decides | Reads | Writes | Model sees (peak) | Enforcement |
|---|---|---|---|---|---|---|---|
| 1 | A plans | Architect | Agent | Area Auth | Increment with declared effect **internal interface changed** (tier T1) | about 4k | |
| 2 | A admitted | Authority | Code; T1 needs independent approval (P2) | Plan decision, approval | Approval record | Approver about 4k | |
| 3 | A merges (A6) | Integration | Code | Basis, evidence; actual diff versus declared effects | Merge record; event "interface `requireUser` changed" | none | Clean credential-free runner (TM-3); declared-versus-actual check |
| 4 | B at the queue | Integration | Code | Build on main plus B fails | Return: class `build`, cause external (fails only on the new main) | none | Runner |
| 5 | B repairs | Builder, fresh | Agent | Resume brief plus the return payload (about 0.5k) | New commit on B's next epoch ref | about 8k | Counter: external losses 1 of 2 |
| 6 | B re-verifies | Verification | Code decides whether the verifier re-runs | Repair diff versus suite scope | Gates re-run; verifier only if the repair touches the suite's scope (rank 11) | 0 or about 5k | |
| 7 | B merges | Integration | Code | | Merge | none | |

## Findings
| Id | Type | Finding | Bears on |
|---|---|---|---|
| S2-5-1 | X | **One rejection, three vocabularies.** B's bounce can be described by the walkthrough's rejection class (`build`), R-K's cause (external), and R-C's mismatch class (M3, if the bounce is a stale basis). A verifier bounce uses a fourth (defect, plan flaw, Contract ambiguity, plus TM-8's "check appears wrong"); a perimeter bounce uses a fifth (denial, outcome `denied`). The tracker already notes that the walkthrough's classes and R-K's causes "should be one payload type". Each vocabulary also feeds a counter (S2-5-2) and a route, so disagreement between them is a routing bug. | J50 (new); J6, J7; D-10, D-13, D-82 |
| S2-5-2 | X, O | **Counters multiply.** This walk alone touches K (verifier returns, 2), N (external queue losses, 2), the noise re-run (1), and, if a crash or amendment intervenes, R (resumes, 2) and the "two invalidations then wait" rule. R-K bounds queue attempts as N + 1 + noise + K, but resumes and invalidation restarts multiply that bound, and nothing says whether a new epoch resets a counter. If a resume resets them, a crash loop escapes every bound except the budget. | J51 (new); D-13, D-82, D-11, J45 |
| S2-5-3 | U | **Checking declared against actual effects needs per-language tooling.** "Interface changed" from a diff needs a parser per language (signatures, exported symbols, HTTP routes, schema files). The design assumes the check exists at A6 (rank 3) but no proposal says what happens for a language without one. | J32 |
| S2-5-4 | — | **The overlap itself is still invisible before the queue.** B read `src/auth/` without declaring it; the queue caught the break with zero model tokens, as in the first pass. | J20, rank 23; E6 |

## Proposed fixes [N]
- **S2-5-1: one return record.** Harness-written, operational, bounded (about 0.5k), delivered as one brief item. Fields: `stage` (verify, queue, act point, perimeter, resume), `class` (one closed list, each value owned by exactly one stage: textual, build, test, flaky-suspected, infrastructure, declared-interface, undeclared-interface, stale-basis, protected-path, defect, plan-flaw, contract-ambiguity, check-looks-wrong, denied), `cause` (self, other work, producer, noise, intent change), `route` (derived by one table from stage, class and cause), `counter_key` (see next), `basis_diff` for M3 and pointers to evidence. M0 to M5 stay as the act-point result; a stale-basis return carries the M class. Cost: none in context; one vocabulary in code.
- **S2-5-2: one attempt ledger on the work item.** Counters keyed by (increment, cause), never reset by an epoch change, a resume or a repair; one rule for every key: **two strikes, then one rung up** (builder to architect to Jon only for reserved or budget). The budget remains the only hard backstop. The individual numbers K, N, R stay parameters in one table outside the editable layer, set by experiments X1 and X2.
- **S2-5-3:** where no parser exists for a file type, the declared-effects check falls back to a model flag (S21, draft-or-flag: it may raise, never lower) and the increment's tier cannot be below T1. The list of languages with a parser is part of the base profile, so the gap is visible.

## First-pass findings in this walk
| First pass | Now |
|---|---|
| Rank 11 rejection classes, starvation, re-verification | Closed by R-K (classes with cause, right of way, flaky re-run) plus rank 11's re-verification rule; S2-5-1 and S2-5-2 remain |
| Rank 3 interface changes as Plan changes | Closed for declared changes (tier T1, P2); undeclared changes bounce to the producer |
| Rank 23 read sets | Open; experiment E6 decides |
| Queue caught the break with no model | Confirmed |
