# Walk 5. Two parallel agents with overlapping changes at the merge queue

**Stresses:** the approved merge model [A §10]: isolation, admission by working set, serialized test-gated queue, event-only awareness, rejection payload, repair in a fresh context; D-10 remainders.

## Scenario and starting state
- **Agent A** (work item "tenant-aware auth") changes `requireUser(req)` to `requireUser(req, tenantId)` in `src/auth/`. Declared working set: `src/auth/**`, `tests/auth/**`.
- **Agent B** (work item "export status endpoint") adds `src/api/export/status.ts`, which calls `requireUser(req)`. Declared working set: `src/api/export/**`, `tests/api/export/**`. B *reads* `src/auth/` but read sets are not declared.
Both are admitted in parallel: their write sets do not overlap. A reaches the queue first.

## Step table
| # | Step | Component | Who decides | Reads | Writes | What a model sees, peak | Enforcement |
|---|---|---|---|---|---|---|---|
| 4 | Admit both | C4 | Plain code | Working sets | Admission events, no overlap | none | |
| 6 | Execute in parallel | C5 × 2 | Agents | own briefs | branches | each ~15k to 20k | E2 per workspace |
| 7 | Verify A | C6 | Verifier | Contract clauses, A's interface | Evidence: pass | ~5k | |
| 8a | Queue A | C7 | Plain code | main + queue | A merged | none | E1 |
| — | Was A's signature change a **Plan change**? | C3? | **Undefined** | | | | P2 needs an independent approver for plan changes |
| — | Notify B? | C4 | Plain code | B's declared **read** set | **B declared none, so no event** | | |
| 7 | Verify B | C6 | Verifier | | pass (on old base) | ~5k | |
| 8b | Queue B | C7 | Plain code | main (with A) + B | Trial merge clean; **build fails** (arity) | none | E1 CI |
| 8c | Rejection payload | C7 | Plain code | | Payload: main pointer, A's diff summary, failing build lines, reason | none | |
| 6' | B repairs fresh | C2, builder | Agent | Brief + payload | One-line fix | 1.9k + 1.5k + 0.5k + payload 0.5k + reads 3k: **~8k** | |
| 7' | Re-verify B? | C6 | **Undefined** | | | 0 or ~5k | |
| 8d | Queue B again | C7 | Plain code | | merged | none | |

## Findings
| Id | Type | Finding | Bears on |
|---|---|---|---|
| W5-1 | U | **Read sets are not declared, so event-only awareness never fires for consumers.** The approved model notifies an agent "when a merge touches its declared read or write set" [A §10]. The working-set declaration is defined as what the task edits [A §9 P10]. Consumers of an interface are invisible, so A1-style awareness reduces to the gate. That is acceptable under the approved "start with the gate" rule, but the instrumentation must then count this case (consumer broken by a producer's merge) separately, or J20's overlap measure under-reports it. | J20, J1; D-10 |
| W5-2 | U | **When is a code change a Plan change?** A changed a shared interface. If the Engineering Plan records interfaces (it should: "current architecture, dependencies" [A §5]), A's change is a Plan revision needing an independent approver [A §9 P2]. Nothing detects it. With declared effects (walk 3, W3-2) "interfaces changed" is declared and checked against the diff at the queue, which routes it to P2 approval. | J6, **new**; schema-dependent |
| W5-3 | U | **Rejection is not classified, so it always goes to the loser.** Here B is the loser, which is right. If A had broken a Plan interface without approval, the right repair is A's (or the architect's), not B's. The payload should carry a class (textual, build, test, interface-declared, interface-undeclared, stale stamp) and C7 routes by class: undeclared interface breaks go to C3 for P2 handling, not to the later agent. | J6, J7; D-10 |
| W5-4 | U | **Starvation.** In a busy area B can lose repeatedly to a stream of earlier merges. No bound exists. Proposed: after N rejections of the same item for the same area, admission serializes it (R1) ahead of new admissions in that area. | J6, J9; **new** |
| W5-5 | U | **Re-verification after repair.** Evidence is bound to the commit [H09 direction], so B's repaired commit has no verification evidence. Re-running the fresh-context verifier doubles verification cost; skipping it lets a repair change behaviour unverified. Proposed: gates always re-run; the verifier re-runs only if the repair diff touches paths in the acceptance suite's scope or changes behaviour the suite checks; otherwise the old verdict carries with a recorded link. This is a predicate over the diff, so it stays outside the editable layer. | J7; **new** |
| W5-6 | C | **The payload stays small only if it carries pointers.** "Diff since base" can be thousands of lines on a busy main. With a class (W5-3) the payload can carry only what the class needs: for a build break, the failing lines and the producer's interface diff (~0.5k). | J21; D-10 (confirms) |
| W5-7 | U | **Speculative order.** If B had queued before A finished, C7 tests B on top of A in queue order. If the combined build fails, the queue cannot tell who is wrong; order decides. Combined with W5-3, the class (interface declared or not) gives the tie-break. | J6 |

## What worked
- No agent read another agent's state; the queue caught the break with zero model tokens.
- The repair context (~8k) stayed far below the original execution peak.
- Isolation meant A's in-progress edits never disturbed B.

## Proposed fixes ([N])
- **Rejection classes and routing** in the payload (W5-3); undeclared interface changes go to Plan approval (P2), not to the consumer.
- **Starvation bound** (W5-4): serialize after N rejections in the same area.
- **Re-verification predicate** after repair (W5-5).
- **Optional read-set declaration** for interfaces consumed (W5-1), added only if the C8 experiment shows consumer breaks are frequent; meanwhile counted separately.
