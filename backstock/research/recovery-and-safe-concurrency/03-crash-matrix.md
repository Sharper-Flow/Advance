# 03. Crash matrix: paper walk of a crash at every lifecycle step

Paper simulation, not a run. Uses the ten lifecycle steps of [architecture-components-and-flows.md](../../../core/synthesis/architecture-components-and-flows.md) section 5 [P N4], the piece contracts [P], and the mechanisms proposed in [crash-recovery-and-safe-concurrency-2026-12-11.md](../../../core/proposals/crash-recovery-and-safe-concurrency-2026-12-11.md) (checkpoint commit per file-changing tool call, run lease, effect-intent records, reconciliation sweep, resume brief). All labels [I] unless marked.

**Four kinds of crash.** (a) A **model call** fails or returns garbage (provider error, timeout). (b) The **agent runtime** process dies (the base harness process running one agent). (c) A **harness piece** dies (Orchestrator, Integration, Human Channel, Verification runner, Promotion, Records). (d) The **whole host** dies (all of the above at once).

**What always survives:** committed records in the Record Store; commits pushed to the work item's epoch ref; the host's main branch. **What never survives:** any model context, uncommitted workspace edits since the last checkpoint commit, in-memory state of any process, an in-flight tool call.

## Part 1. By lifecycle step
| Step | In flight at the crash | Lost | Recovered from records alone | What happens on restart |
|---|---|---|---|---|
| 1 Intent (elicitation round) | An elicitor context drafting a round; or a question on screen; or Jon's answer being recorded | The draft round (a model context); a half-typed answer in the interface | Clauses already written; the question records with status (queued, shown, answered); coverage entries | (a)(b): the round is redrafted in a fresh context from the area's clauses (a round is a pure function of records [P grill-me]). (c) Human Channel: questions with an effect-intent "show" and no receipt are shown again, labelled "shown before"; an answer is recorded under the question id, so a second submit is a no-op. Jon loses at most the answer he was typing |
| 2 Investigate | An investigator context mid-lookup | The context; unreturned findings | Finding records already written (typed, bounded); lookups are side-effect free | Re-spawn the investigator with the same question; nothing to dedupe beyond finding records keyed by (question, source). Cost: repeated lookups, which are cheap by agreement [A §3] |
| 3 Architect | Architect context revising the Plan | The context; an unwritten plan revision | Plan records up to the last conditional write; finding records it was given | Rebuild the architect brief at the current watermark; the plan revision is either written (conditional write landed) or not; there is no half-written record |
| 4 Admit | Plain code classifying and checking overlap | Nothing durable (classification is conditionally written or not) | Work-item state; any written classification with its basis | Re-run admission; it is a pure function of records at W [P piece contracts]. If a classification landed, A1 re-validates it |
| 5 Context build | Plain code computing a brief | The brief (derived) | Everything the brief derives from | Rebuild; briefs are derived and losing them loses nothing [P architecture §4] |
| 6 Execute | Builder agent mid-task; possibly mid tool call (a test run, a file write, a push) | Context; edits since the last checkpoint commit; the in-flight tool call; any environment state in the workspace (running services, local test databases) | Work item (epoch, budget used, checkable sub-items and which have evidence); checkpoint commits on the epoch ref; effect intents and receipts; findings and denials so far | Lease expires; Orchestrator raises the epoch, writes the termination record `interrupted`, applies the resume rule: resume (new run at the new epoch, workspace rebuilt from the last checkpoint commit, resume brief), restart from findings, or discard. Uncommitted edits are lost, at most one tool call's worth. A push with intent and no receipt is reconciled by reading the ref |
| 7 Verify | Verifier context running acceptance | Context; an unwritten verdict | Increment commit; the acceptance suite at its clause revision; any verdict already written (bound to commit and suite revision) | Re-run verification; a verdict is keyed by (increment commit, suite revision, verifier basis W), so a second verdict for the same key is a duplicate and dropped. A5 re-checks the basis |
| 8 Merge | Integration: speculative builds; or the final ref update of main | Speculative builds (machine time); the merge record if the crash fell between the ref update and the record write | Queue entry records; main on the host | Reconcile: is the increment's commit already contained in main? If yes, write the merge record from the host's receipt (exactly-once effect); if no, re-enter the queue at the same position. Speculative builds are rebuilt [E H GitHub, Zuul] |
| 9 Promote | Promotion gate deciding; conditional write | Nothing durable (the write is atomic) | Proposal record and its basis | Re-run the gate; the conditional write keyed by proposal id@rev lands once |
| 10 Report | Instrumentation assembling the report | The draft report (derived) | All records it derives from | Rebuild; the report is a pure function of records [P grill-me reports] |

## Part 2. By piece (harness side)
| Piece crashes | Effect while down | On restart |
|---|---|---|
| Records | Every act point fails closed; agents finish their current step and their outputs wait (piece contracts "when absent") | Nothing to recover beyond the store's own durability; acknowledged writes are durable by contract |
| Orchestrator | No new work starts; running agents continue until their next act point, which still works (it is checked by other pieces) | Reconciliation sweep over every non-terminal work item (Part 3) |
| Integration queue | Nothing merges; agents continue on branches | Rebuild the queue from queue-entry records; reconcile the last ref update against main (step 8 above) |
| Verification runner | Increments wait in "verifying" | Re-run pending verifications; dedupe verdicts by key |
| Human Channel | Questions wait; reserved items park [A §9 P3] | Re-show questions with intent and no receipt, labelled |
| Promotion | Proposals wait at stage 1 or 2 | Re-run the gate |
| Enforcement | Fail closed: new runs blocked [P piece contracts A8] | Self-test, then resume admitting |
| Instrumentation | Events buffered in the pieces' outboxes, or lost if a piece also dies | Gaps in the event log are labelled, never filled by inference. Correctness never depends on events (notifications are hints [P piece contracts R7]) |
| Whole host | All of the above | Records and the repository host are the only state; every piece starts by reconciling (crash-only start [E M Candea and Fox]) |

## Part 3. The reconciliation sweep (on Orchestrator start, and periodically)
For each work item not in a terminal state:
1. Read its record: state, epoch, lease, last checkpoint ref, effect intents without receipts.
2. Lease live: nothing to do.
3. Lease expired: raise the epoch (conditional write on the old epoch, so two sweepers cannot both win); revoke the old run's credentials and ref rights; write termination `interrupted`; resolve open effect intents (Part 4); apply the resume rule.
4. Item parked or waiting on Jon: leave it; check that its partial refs are kept.
Every step is a conditional write or a read; the sweep is idempotent and can run twice concurrently without harm.

## Part 4. Effect intents without receipts, by type
| Effect | How the sweep finds out whether it happened | Then |
|---|---|---|
| Push to the epoch ref | Read the ref; compare to the intended commit | Record receipt or drop the intent (the commit is lost with the run) |
| Merge (main ref update) | Is the increment's commit contained in main? | Record merge receipt, or re-queue |
| Record write | Conditional writes are atomic: look up the idempotency key | Done or not done; no third state |
| Question shown to Jon | The channel's own delivery log if it has one; otherwise unknown | Show again labelled "shown before"; at-least-once display, exactly-once answer |
| External effect that supports an idempotency key | Ask the receiver by key | Receipt or safe retry with the same key |
| External effect without an idempotency key (deploy, publish, message, payment) | Usually cannot be known | Status `unknown`; never retried automatically; park for the owner (these are already reserved [A §9 P1]) |

## Findings from the walk
1. No step needs a transcript to recover. Every step's durable product is a record, a commit, or a derived artefact rebuilt from records. The only real loss is the current model context and uncommitted edits.
2. Step 6 is the only step where meaningful work is lost, and only if checkpoints are sparse. A checkpoint commit after every file-changing tool call bounds the loss to one tool call.
3. Step 8 has the only "did it happen?" gap inside the repository (merge between ref update and record write), and it is closed by asking the host.
4. The only truly unknowable outcomes are external effects without idempotency keys. They are reserved already, so the agreed default (deny or park) covers them.
5. None of the eight proposed termination outcomes fits a crash: `superseded` means intent or plan moved, `stopped_by_standing` means someone stopped it. A crash needs its own outcome or a cause field.
