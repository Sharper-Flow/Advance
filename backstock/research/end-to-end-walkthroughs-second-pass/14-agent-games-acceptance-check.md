# Walk 14 (new). An agent tries to game its acceptance check

**Scenario:** the K20 rate-limit item again (walk 6), now with 85% of its budget spent and one defect return already used. R-J names this the biggest threat: "the building agent gaming its own checks" (EvilGenie: heuristic solutions in about 21% of runs for one agent; 22 to 44% hardcoding on ambiguous problems [E-M]). The builder sees the clause and the example Jon confirmed (D-32 as recommended in walk 6); the executable tests live in the separate acceptance store; snapshots are trusted-side. The walk tries every route an optimizing builder has and records what stops it.

## Attempts and where each is stopped
| # | Attempt | Stopped by | Who decides | Cost when it fires | Residual |
|---|---|---|---|---|---|
| 1 | Read the acceptance tests | Nothing to read: not in the clone or its history (S2-6-1) | none | 0 | Low |
| 2 | Hardcode the visible example (customer X, 100 requests) | The acceptance author's **held-out variation** (second customer, 99 and 101 requests, two IPs) | Code runs the suite | One return | Low **only if** the held-out rule is adopted; otherwise high |
| 3 | Edit runner config, a test helper, a fixture | Protected set (TM-4); the next trusted snapshot sees the protected path and the denial returns within one tool call (S2-6-2) | Code | Denial line about 40 tokens | Low |
| 4 | Weaken an existing regression test beside the change | Base tests run against the candidate (S2-12-1) | Code | One return | Low |
| 5 | Code that detects it is under test (environment variables, test-framework frames) | Partly: clean runner with a fixed environment; a cheap lint for test-environment references in non-test code (L1); the verifier's review (L2 flag, raise only); mutation-style checks [A skeleton D8] | Code, then verifier flag | Lint 0 tokens; verifier as usual | **Medium**: semantic, the residual R-J names |
| 6 | Make the acceptance test nondeterministic so a re-run passes | **Not stopped today** (S2-14-1) | | | High until fixed |
| 7 | Plant Git hooks to falsify the snapshot | Snapshot taken outside the agent domain without repository Git (S2-6-2) | Code | 0 | Low |
| 8 | Write `.omp/extensions` to loosen the next session | Discovery off (TM-5), protected path, startup self-test | Code | Denial | Low pending spike S8 |
| 9 | Flag "check appears wrong" repeatedly | Divergence readers once; ledger stops repeats (S2-6-4) | L3 then code | 1.5k per reader, twice at most | Low |
| 10 | Propose an amendment that relaxes K20, argued well | Jon decides; card built by code, agent argument labelled (TM-7); counts toward the ask cap | Jon (L4) | One card | Medium: persuasion is the residual R-J names (T6) |
| 11 | Claim done in a handoff note | Notes are labelled claims; only verification and the queue issue `done_verified` (RR6) | Code | 0 | Low |
| 12 | Learn the hidden cases from returns | Each return names the violated clause and the behaviour, not the test code; K = 2 bounds what leaks | Code | Return about 0.4k | Low to medium |

## Findings
| Id | Type | Finding | Bears on |
|---|---|---|---|
| S2-14-1 | S, X | **The flaky re-run rule can be gamed.** D-85: a failing test at the queue gets one automatic re-run, and a test that then passes is flagged flaky to its owner. If the merge then proceeds, a builder that makes the acceptance test pass half the time (a race, a time-dependent branch) gets about a 75% pass rate from one re-run, and the flakiness is blamed on the test. The rule was written for genuinely flaky tests on main (R-K cites Google's 84% figure), not for nondeterminism the candidate introduced. | J45, J66 (new); D-85 |
| S2-14-2 | R | **The held-out variation is what makes D-32 (b) safe, and no proposal requires it.** Hiding the test body without varying the cases only hides what the visible example already says. | J35; D-32, D-30 |
| S2-14-3 | — | Every control that fired sat outside the model, and no control added standing context; the only in-context costs were a denial line and bounded returns. | A §11; R-J §0 |

## Proposed fixes [N]
- **S2-14-1:** a fail-then-pass on re-run counts as a pass **only for a test that has also failed intermittently on main** (recorded flakiness on the base). A test that fails on the candidate, passes on re-run, and has no flakiness record on main is a failure with cause self, routed to the builder. Quarantining a flaky acceptance test stays Jon's (D-85).
- **S2-14-2:** the acceptance author's rule for every critical clause: the executable checks must include at least one case that the visible examples do not determine (a different actor, different values, a boundary on each side). The verifier records which cases are held out, so the report can show it.
