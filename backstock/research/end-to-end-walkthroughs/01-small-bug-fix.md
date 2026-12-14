# Walk 1. A small bug fix (the minimum path)

**Stresses:** how much of the lifecycle a tiny change pays for; where a work item comes from; acceptance when no Contract clause covers the behaviour; untrusted input in the trigger.

## Scenario and starting state
Jon's repository has an accepted Intent Contract and ownership records. An issue in the repository's tracker, opened by an outside user, reports: "Date filter on the invoices page excludes invoices dated on the end date." The cause is an exclusive upper bound in one query helper. Expected fix: one line plus a regression test. No Contract clause mentions date filters; the behaviour "an inclusive end date" is what any user would expect, and the existing UI label says "to (inclusive)".

## Step table
| # | Step | Component | Who decides | Reads | Writes | What a model sees, peak | Enforcement |
|---|---|---|---|---|---|---|---|
| 0 | Intake | C4 | **Undefined** (who turns an issue into a work item?) | Issue text (external, untrusted) | **No record type exists** for a work item | none yet | none |
| 1 | Intent | C3, C1 | Plain code: is any user-owned area touched? | Ownership records, area mapping | nothing if no gap | none | none |
| 2 | Investigate | C5 investigator | Agent (agent-owned: diagnosis) | Issue text, repository | Finding record: cause, file, line | floor 1.3k + issue 0.3k + 3 file reads ~6k + one test run ~1k: **~9k** | E2/E3 read-only role |
| 3 | Architect | C5 architect | Agent | Finding record, Plan excerpt | Plan increment (tiny) | ~1.9k + 0.4k + 1k: **~3.5k**, arguably unnecessary | none |
| 4 | Admit | C4, C3 | Plain code | Working-set declaration `src/billing/query/**`, `tests/billing/**`; active work; reserved predicates | Admission event | none | Predicates |
| 5 | Context build | C2 | Plain code | Records by scope | Brief, manifest | none | Manifest logged |
| 6 | Execute | C5 builder | Agent | Brief, files | Branch commit, test | 1.9k + 1.5k + 0.5k + file reads 4k + 2 test runs 2k + edits 1k: **~11k** | E2 workspace, E4 hooks |
| 7 | Verify | C6 | Plain code for gates; verifier model for acceptance | **What?** No clause to author acceptance from | Evidence | 1.3k + basis 0.3k + interface 1k + writes and runs one test 2k: **~5k** | Gates in CI |
| 8 | Merge | C7 | Plain code | Evidence bound to commit, stamps | Merge, event | none | E1 host rules |
| 9 | Promote | C8 | Plain code | Discovery? none | nothing | none | none |
| 10 | Report | C10 | Plain code | Events | One report line | none | none |
Peak over the work item: **~11k (builder)**, mean over model requests about 7k. Four model contexts (investigator, architect, builder, verifier); the architect pass adds little for a one-line fix.

## Findings
| Id | Type | Finding | Bears on |
|---|---|---|---|
| W1-1 | R | **No work-item record.** The catalogue has a working-set declaration, a brief, run state and (in round 8) a termination record, but nothing that *is* the unit of work: its trigger, goal, the clauses or behaviour it answers to, its plan increment, budget, dependencies on parked decisions, state and outcome. Every step above reads or writes something that has nowhere to live. | **new**; J18, T08, J6; schema-dependent |
| W1-2 | U | **Who turns a trigger into a work item** (issue, Jon's message, a verifier finding, a discovery) is not assigned. C4 is the natural owner, but whether Jon must approve new work items, or only reserved ones, is not stated. Under P1, new work inside the Contract is agent judgment; that reading is assumed here [I]. | **new**; T03 |
| W1-3 | U, security | **Untrusted trigger text enters briefs.** The issue body is external content. Round 8's origin taint covers lookups [P J11], but not work-item triggers. An issue can carry injected instructions straight into the investigator's and builder's context. | J11 (extends) |
| W1-4 | U | **Acceptance basis when the Contract is silent on agent-owned behaviour.** The verifier authors acceptance "from the Intent Contract" [A §9 P8]; here no clause exists. The basis is the issue plus the UI label: neither is a Contract clause. Is an expected behaviour a user-owned matter (product behaviour) needing a clause, or an agent-owned correctness matter? The ownership procedure would say "product behaviour, user-owned, uncovered: park" [P class-7], which is absurd for an obvious defect. | J3, J2; **new aspect** |
| W1-5 | U | **Proportionality.** Nothing says which steps a small item may skip. The architect pass and an elicitation check cost little here, but the design gives no rule, and a rule written by the orchestrator (editable layer) must not be able to skip verification, which is outside it [A skeleton D14]. | **new**; T30 (Q09) relates |
| W1-6 | C | **Peak is tool input, not the brief.** Of the ~11k builder peak, the brief and mandatory set are ~2k; file reads and test output are ~7k. Trimming briefs barely moves M2; capping per-call output and paging reads does. | J21 |
| W1-7 | U | **Do investigator requests count in the peak (M2)?** The investigator here (~9k) nearly equals the builder. Section 9a says the working agent never sees raw lookups, but M2 is "largest input of any single request in an accepted increment". If investigator requests are excluded, the measure can be gamed by moving work into investigators; if included, "spare no expense on lookups" [A §3] needs paged reads to keep the peak down. | J21, J22; D-08 |

## What worked
- Admission, context build, merge and report needed no model and no human: the deterministic spine holds for small work.
- No reserved class fired; P1's closed list correctly kept Jon out of it.
- The finding-record pattern kept raw lookups out of the builder.

## Proposed fixes (all [N], detail in the consolidated proposal)
- A **work-item record** (W1-1) carrying a `basis` field: the clause ids, accepted decision ids, existing tests or documented behaviour the item answers to. W1-4 then has an answer: a defect against documented or tested behaviour is agent-owned correctness work; a change to documented behaviour is not.
- **Trigger intake as tainted input** (W1-3): trigger text reaches models only as quoted evidence; it can never set scope, working set or basis.
- **Proportionality by a fixed table outside the editable layer** (W1-5): verification and the gate are never skippable; the architect pass and elicitation check may be skipped when the working set touches no user-owned area and the change is below a size predicate.
