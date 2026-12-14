# Walk 4. An Intent amendment arrives while work is in flight

**Stresses:** J4 and J5 with the round-8 fills (clause stamps from manifests, boundary parking, suspect marking) [P round 8; D-06, D-07]; Jon's own edits versus the agents' "propose amendment" action [A §9 P8].

## Scenario and starting state
Export is half built. Clause K3 says "exports are CSV". Three items are live:
- **A**: builder mid-way through the CSV writer (manifest cited K3, K5).
- **B**: builder on the export settings page (manifest cited K7 only).
- **C**: increment merged yesterday: export of invoices, including the customer email column (manifest cited K3).
Jon writes: "Exports should be CSV or JSON. And never include email addresses unless the admin ticks a box." That changes K3 and adds a new clause K12 (personal-data opt-in).

## Step table
| # | Step | Component | Who decides | Reads | Writes | What a model sees, peak | Enforcement |
|---|---|---|---|---|---|---|---|
| 1 | Jon's change enters | C3, C1 | **Jon** | His message | Amendment: K3 v2 supersedes K3 v1; K12 v1 new | Elicitor may turn the message into clause text and confirm: ~3k | S1 protected; **how does a direct Jon edit enter?** |
| 2 | Classify the amendment | C3 | Harness proposes non-semantic or not; Jon confirms [P D-06] | Clause diff | Semantic: yes | none | none |
| 3 | Impact by clause stamp | C4, C10 | Plain code | Manifests of A, B, C | A and C cited K3: affected. B: not | none | none |
| 3' | Impact of the **new** clause K12 | — | **Nothing fires** | — | — | — | — |
| 4 | Park A at its next boundary | C4 | Plain code | Run state | Checkpoint commit; termination `superseded` | none | **what is a boundary?** |
| 5 | Resume A fresh | C2, builder | Agent | Original brief + clause diff + branch | Continued work | 1.9k + 1.5k + diff 0.2k + branch read ~5k: **~9k** at start | |
| 6 | C marked suspect | C8, C10 | Plain code | Promotion record | Suspect flag; re-verification task | none | **what does suspect block?** |
| 7 | Regenerate acceptance for K3 v2 and K12 | C6 author | Agent within clauses | New clauses, interface | Suite v2 | ~4k | protected |
| 8 | Re-verify C | C6 | Plain code + verifier | Suite v2 | Fails on K12 (email column present) | ~5k | |
| 9 | C's fix | new work item? | **Undefined** | | | | |

## Findings
| Id | Type | Finding | Bears on |
|---|---|---|---|
| W4-1 | X | **Clause stamps from manifests miss new clauses.** Round 8 invalidates work by the clauses its manifest cited. K12 is new, so no manifest cited it, and C (which exports emails) is never flagged by K12. C is caught only because K3 also changed. Had Jon only added K12, nothing would fire until some later gate. The same gap applies to a clause whose *scope* widens. | J4, J5; D-06 (correction) |
| W4-2 | R | **Fix: manifest-diff invalidation.** On any Contract or rule change, C2 recomputes the mandatory set for every live and recently accepted item under the new versions and compares it with that item's logged manifest. A difference (added, changed, removed, re-scoped) marks it affected. Zero model tokens; uses the manifest C2 already logs [A skeleton D4]. It replaces "cited clauses" as the impact source and covers W4-1. | **new**; J4 |
| W4-3 | U | **What is a boundary?** D-07 recommends parking at the next boundary. For a running builder, candidate boundaries are: end of the current tool call, a commit, a context-length cap, or the increment's end. Only the first two bound the wasted work. Proposed: the harness acts after the current tool call, commits the branch as a checkpoint and ends the context with outcome `superseded`. | J5; D-07 |
| W4-4 | U | **What "suspect" blocks.** C sits on main, marked needs-verification. The design does not say whether suspect blocks releases, deployments, or further merges in the same area. Main cannot be rolled back silently (C may be depended on). Proposed: suspect blocks irreversible or external actions (P1 class 5) on the affected area until re-verified; merges continue. | J5; D-07 |
| W4-5 | U | **Who creates the fix item for C.** Re-verification fails; a defect against the new clause exists on main. The verifier return path [P D-13] routes findings on *in-progress* increments; a finding against merged work has no route. Proposed: C4 creates a work item with basis K12 and a link to C, priority above new work in the same area. | J7; **new aspect** |
| W4-6 | U | **Jon's direct edits.** The "propose amendment" action is for agents [A §9 P8]. Jon editing the Contract file directly, or typing a change in chat, must enter the same path (supersede, classify, impact), or invalidation never fires. A raw edit to the protected file should be detected (E1) and treated as an amendment event, not a silent change. | J5; **new** |
| W4-7 | U | **Pending versus approved for Jon-authored amendments.** For Jon's own change there is no pending phase, but if an elicitor turns his message into clause text, the wording is the elicitor's until Jon confirms. Treat elicitor-written wording as pending until confirmed; work keeps the old version until then. | J5 |
| W4-8 | C | **The resume brief.** The round-8 fill resumes A "from the clause diff"; a diff is small (~0.2k) but A must also re-read its own partial branch (~5k). That is cheaper than redoing, and well under the original peak. No excess found, provided the resume brief carries the *diff* and not both clause versions in full. | J5 (confirms) |
| W4-9 | U | **The acceptance suite for K3 v2 is regenerated, but by whom and when.** P8's author writes acceptance from the Contract; an amendment should trigger regeneration for the affected clauses only. The trigger is the same manifest-diff (W4-2), applied to the suite's own manifest of clauses. | J3, J5 |

## What worked
- B continued untouched: clause-level granularity [P D-06] earned its keep.
- Re-verification at the queue was the backstop round 8 promised; it caught C.
- No agent had to read the amendment discussion; only the diff reached A.

## Proposed fixes ([N])
- **Manifest-diff invalidation** (W4-2) as the impact source, with clause stamps kept as the record of what was used.
- **Boundary = after the current tool call, with a checkpoint commit** (W4-3).
- **Suspect blocks irreversible actions in the area, not merges** (W4-4); a re-verification work item is created automatically, and a failure creates a fix item (W4-5).
- **All Contract changes, Jon's included, enter through one amendment path** (W4-6); a raw protected-file edit is detected and routed there.
