# Crash recovery, resume and safe concurrency (round R-K, Q14)

**Status: PROPOSAL for Jon. Nothing here is agreed.** Technology-neutral; selects no engine, database, queue product or vendor. omp.sh is the working assumption [A §11] and nothing below depends on it. Research and read depth: [backstock/research/recovery-and-safe-concurrency/](../../backstock/research/recovery-and-safe-concurrency/README.md) (external evidence 01, internal coverage 02, crash matrix 03).

> **Superseded in part (2026-12-12) [R]:** this proposal was written before Jon's answers D-14 (hooks only) and D-97 (the gate and hidden tests run as a scripted CI step on his own machine before a local merge). Where it describes the repository host or CI as the trusted, preventive layer, a per-run token scheme, trusted snapshots, a model-call gateway or epoch refs, read it as describing the **superseded host-CI variant**. The current proposal for the local gate is `hooks-only-on-the-dev-machine-2026-12-11.md` §9 (one `gate` account; those items cut under "Simple and fast is best"). The threat analysis itself (what can go wrong) still stands as a proposal.
**Labels:** [A] agreed (principles-and-decisions.md), [P] proposed elsewhere and awaiting Jon, [N] new in this proposal, [E-H/M/L] external evidence with grade, [I] inference, [O] open. **Read depth:** every external source was read as a tool extraction with requested verbatim quotes, not in full; no system was run. Internal files: see research file 02.

## 0. Short answer
1. **Recovery is rebuild, not replay.** After any crash the harness reads Records and the repository host, decides what happened, and starts a fresh context from a small **resume brief**. No transcript and no event history ever enters a model context, so recovery adds almost nothing to the leading measure (size seen at once) [A §7, §11; N].
2. **Only two things count as existing:** committed records, and commits on the work item's current-epoch branch ref. Everything else (contexts, uncommitted edits, in-flight tool calls, process memory) is assumed lost [N].
3. **The harness, not the agent, checkpoints:** a checkpoint commit after every tool call that changed files, so a crash loses at most one tool call of work, at zero model cost [N; E-M Anthropic long-running harness].
4. **Dead runs are found by a lease and fenced by the epoch.** Liveness may use a clock; safety never does. When a lease expires the Orchestrator raises the epoch, revokes the old run's write rights at Records and at the host, and records a ninth termination outcome, `interrupted` [N; E-H Kleppmann fencing; P epoch].
5. **Effects are stated in two parts:** at-least-once attempts, exactly-once *effect* where the receiver deduplicates. Every effect outside the Record Store is written first as an effect intent, then performed, then receipted. Keys derive from the work item and the act, never from the run, so they survive restarts. External effects with no key whose outcome is unknown are never retried automatically; they park for the owner [N; E-H Temporal, E-M outbox, Stripe keys].
6. **Partial work is labelled and kept, never promoted unverified.** It is resumed, restarted from findings, or discarded by a fixed rule in code; adopted partial code goes through the full gate again because evidence binds to the commit [N; A §10, §9 P5 by analogy].
7. **Repeated losses are bounded.** Losses at the queue are counted by class; only losses caused by other work count. After two such losses the increment gets the right of way in its area (oldest wins, newer admissions wait). One more loss on a quiet area means the cause is inside the increment and it goes back to the architect. Repeated invalidation by changing records is bounded the same way [N; E-H Spanner age priority; P walkthrough rank 11].
8. **The queue fails closed; a bad merged increment is reverted first and investigated second.** The revert is a normal queue entry with priority. A revert is a compensation, not an undo, so evidence from the reverted increment is revoked and everything whose basis cites it becomes suspect at its next act point [N; E-M Google rollbacks, E-H Sagas idea].
9. **Jon away:** every automatic recovery action is reversible within the retention window; nothing irreversible, reserved or budget-raising happens in recovery; one grouped digest entry per kind of event, not one per crash [A §9 P1, P3; N].
10. **Thirteen invariants** with a paper test each (section 12), and three cheap drills to turn them into evidence (section 13).

## 1. What this builds on
**Agreed [A]:** fresh contexts and resumption "without old transcripts" (§7); minimum context load as the leading measure, meaning size seen at once (§11); instrumentation over narration and independent verification (§3); park don't guess, irreversible defaults to deny (§9 P3); reserved list including irreversible and external actions and budget raises (§9 P1); versioned records and lazy invalidation by stamp (§9 P7, P8); serialized test-gated queue run by plain code; exploratory, unverifiable and reserved work stays parked (§10).
**Proposed elsewhere and assumed here [P]:** epoch per work item and the eight act points with mismatch classes M0 to M5, stamps outside contexts, and each piece's "when absent" behaviour (piece contracts); eight termination outcomes with resume handle (round 8, D-11); boundary after the current tool call with checkpoint commit (D-07); rejection classes and "serialize after N rejections" (walkthrough rank 11, D-10 notes); per-epoch refs (walkthrough rank 6); the work-item record (walkthrough rank 1); retention to outcome plus 30 days (D-44). If Jon changes those, the parts here that lean on them change too.

## 2. Principle: recovery is rebuild, not replay [N]
| Rule | Meaning | Source |
|---|---|---|
| RR1 Records and refs are the only truth | Recoverable state = Record Store + epoch refs + main on the host | E-M brief 10 "the journal is truth, the context window is a view"; E-M Candea and Fox "dedicated state stores" |
| RR2 Crash-only pieces | Each harness piece has one start path, which reconciles from records; a clean stop and a crash are the same path | E-M Candea and Fox |
| RR3 Replay harness code, never model calls | Deterministic harness steps are re-run idempotently; model work is redone fresh if it was not recorded. A model call is never replayed to reproduce a context | I; avoids brief 10's "replay diverges when versions drift" by not replaying |
| RR4 Every act is atomic or receipted | Record writes are conditional and atomic; every other effect goes intent, act, receipt | E-M outbox; E-M Stripe atomic phases |
| RR5 Fence at the store | The epoch is checked by Records and by the host, not by the agent | E-H Kleppmann |
| RR6 Agents never assert progress | Progress is derived from evidence and commits; an agent note is a labelled claim | A §3; E-M Anthropic "declare the job done" failure |

## 3. What state exists, and what a crash costs
| Class | Examples | Survives a crash? | Recovery |
|---|---|---|---|
| Authoritative records | Intent clauses, ownership, rules, accepted decisions, plan records, verdicts, merge records | Yes | None needed |
| Operational records (store S5) | Work item (state, epoch, lease, budget lines, checkable sub-items, partial-work refs), queue entries, parked questions, **effect intents and receipts** [N] | Yes | Reconciled by the sweep |
| Committed workspace | Checkpoint commits on `work-item/epoch` ref | Yes | Adopted or discarded by the resume rule |
| Derived artefacts | Briefs, manifests, reports, coverage reports | Rebuildable | Rebuilt from records |
| Ephemeral | Model contexts, uncommitted edits, in-flight tool call, workspace services and local databases, process memory | No | Assumed lost |
The crash matrix (research file 03) walks every lifecycle step. Its findings: no step needs a transcript; only step 6 (Execute) loses real work; only step 8 (Merge) has a "did it happen?" gap inside the repository, closed by asking the host; only external effects without keys are truly unknowable.

## 4. Steps, checkpoints, leases and the `interrupted` outcome
**Step.** One tool call by an agent is the unit of loss [N]. It matches the already proposed amendment boundary (D-07) so one notion of "boundary" serves both.
**Checkpoint options.**
| Option | Loss at a crash | Cost | Risk |
|---|---|---|---|
| C1 Harness commits after every file-changing tool call, on the epoch ref; squashed or ignored at merge | At most one tool call | Zero model tokens; many small commits (machine only) | Commit noise, handled by squash at merge |
| C2 Commit at agent-chosen points (Anthropic pattern) | Up to everything since the agent's last commit | Agent tokens to decide and describe | A crash gives no chance to commit; relies on agent discipline |
| C3 Commit only at act points | Whole execute step | Zero | Large loss in long steps |
| C4 Continuous workspace snapshots below the repository (file-system level) | Near zero | Host-specific mechanism | Couples to the base or host; snapshots of half-written files |
**Recommended: C1** [N]. It is the only option that bounds loss without model cost or host coupling. Agents may still commit with messages; harness checkpoints are labelled `checkpoint` and never count as evidence.
**Lease.** The runtime wrapper (harness code around the agent process, not the model) renews a lease on the work item while the process lives. Every tool call has a timeout (crash-only rule "all interactions have a timeout" [E-M]); a live but stuck agent is the stuck detector's job (`no_progress`, round 8), not the lease's. Lease length is a parameter [O], long enough to cover a pause between heartbeats.
**On expiry** (in the reconciliation sweep, research file 03 part 3): conditional write raising the epoch; revoke the old run's credentials and its ref; terminate the process if reachable (best effort; safety does not depend on it); write a termination record with outcome **`interrupted`** and `cooperative: false`; resolve effect intents; apply the resume rule (section 5).
**Why a ninth outcome.** None of the eight fits: `superseded` means the intent or plan moved, `stopped_by_standing` means a person stopped it, `no_progress` means it ran but did not advance. A crash is different in kind and in what follows (automatic resume). Alternative: keep eight and add a `cause` field to `superseded`. Recommended: the ninth outcome, because routing differs [N; question J-RK1].
**Orchestration version at resume.** A work item records the orchestration version it started under. Resume continues under that version if it is still available; if it was retired, the item restarts at a boundary under the current one, with the switch recorded. Readers must understand older work-item records (backward-transitive readers, piece contracts R9) [N; E-L brief 10 version drift; gap-research 04 "version-pin in-flight runs"].

## 5. Resume without replay
**Resume brief** [N] = the normal brief for the work item, rebuilt by Delivery at the **current** watermark (so any change since the crash is already applied), plus one bounded **resume block** of at most about 1k tokens [I, uncalibrated; same order as the rejection payload]:
- Checkable sub-items: met (with evidence ids) and unmet. Derived from evidence, never from notes.
- Workspace: the commit the run starts from, and a pointer to the diff since the increment's base (the pointer, not the diff; the agent reads what it needs with its tools).
- The last failure, denial or finding, if any, as its record (class plus one line).
- Budget remaining.
- Optional: the previous run's handoff note, only after a cooperative stop, labelled as a claim, capped (for example 100 words). After a crash there is none.
**What is never in it:** transcripts, event histories, tool outputs of the dead run, stamps (piece contracts R8).
**Options considered.**
| Option | Size seen at once | Evidence | Verdict |
|---|---|---|---|
| T1 Restore the transcript (mainstream default: OpenHands restores the event log; Claude Code resumed subagents keep history) | Grows with run length | E-M operator docs | Contradicts §7 [A] |
| T2 Summarize the transcript | Bounded but lossy; drops qualifiers | Brief 10 lesson 5: summaries over summaries drift | Rejected; §7 warns against compressing away exceptions |
| T3 Resume brief from records and repository (this proposal) | Normal brief plus about 1k | E-M Anthropic: fresh sessions get bearings from git log, progress files and a feature list | Recommended; untested as an ablation, hence drill X1 |
**Resume rule** (plain code, agent-owned domain, decided from records) [N]:
| Condition (checked in order) | Action | Outcome on the old run |
|---|---|---|
| Work item cancelled or its goal superseded | Discard: refs kept to retention, nothing adopted | `interrupted` then item `superseded` |
| Basis check at the resume act point is M3 (a cited clause changed in meaning, or a new clause is in scope) | Restart from findings: new run starts from the increment base with the clause diff and the old run's finding records, not its code | `interrupted` |
| Resume count for this item reached its bound R (proposed 2) | Escalate: `no_progress`, to the architect; to Jon only if a budget raise or reserved decision is involved | `interrupted` |
| Otherwise | Resume: new epoch, workspace rebuilt from the last checkpoint commit, resume brief | `interrupted` |
Restarting from findings rather than code mirrors P5's "findings, not code" [A §9 P5] where the basis moved under the code; resuming code where it did not avoids throwing valid work away (round 8's "reset" failure mode).

## 6. Partial work
**Definition** [N]: any durable product of a work item that has not reached `done_verified`: checkpoint and agent commits on epoch refs, finding and claim records, evidence for some sub-items, tentative decisions taken while a reserved question is parked [A §9 P3], budget spent.
**Labels** (fields on the work item's partial-work references, written by harness code):
| Label | Meaning | May be adopted? |
|---|---|---|
| `resumable` | Epoch ref intact, basis current (M0 to M2) | Yes, by a later run of the same item |
| `stale` | Basis moved (M3) | No; its findings may be used |
| `orphaned` | Work item ended without adopting it | No |
| `quarantined` | Uncommitted workspace captured after a crash (diagnosis only) | Never |
| `tentative` | Built under a parked reserved question | Only after Jon answers [A §9 P3] |
**Rules.** Partial work never reaches main or a durable promotion stage without the full gate. Adopting a partial commit is an explicit recorded act (adopt ref@commit into epoch N). Verification evidence binds to the commit under test, so nothing verified before adoption counts after it [P piece contracts J27]. Retention: refs and records of partial work are kept until the work item's outcome is accepted plus the D-44 window; **while an item is parked, its partial work is not reaped** [N; E-M Stripe reaper, adapted].

## 7. Effects: exactly-once versus at-least-once, duplicates and late reports
**Keys** [N]: idempotency key = (work item id, act kind, target, content hash), stable across runs. Derive per run and a restart makes new keys (E-M Temporal blog: "a key only protects the layer that created it"). The epoch is a fence beside the key, not part of it.
| Effect | Guarantee | How |
|---|---|---|
| Record write, promotion | Exactly-once effect | Conditional write keyed by id@rev and idempotency key; atomic [P Records contract] |
| Push to work-item ref | Idempotent; fenced | Per-epoch ref or current-epoch credentials; update only from the expected old commit; receipt = ref value |
| Merge to main | Exactly-once effect | Inside the serialized step: "already contained in main?" check, then a compare-and-set of main from the expected parent; receipt from the host; after a crash the sweep asks the host [N; E-H GitHub and Zuul queue mechanics] |
| Verification verdict | Exactly-once record, at-least-once run | Keyed by (commit, suite revision, verifier basis W); duplicates dropped |
| Question shown to Jon | At-least-once display, exactly-once answer | Intent before display; answer recorded under the question id; a re-show is labelled "shown before" |
| Model call | At-least-once, no recorded result reused | No effects of its own; every attempt counts against the budget |
| Notifications and events | At-least-once, hints only | Correctness never depends on them [P piece contracts R7] |
| External effect with a receiver-side key | Exactly-once effect | Same key on retry; key retention must outlast the longest park |
| External effect without a key (deploy, publish, send, pay) | At-most-once | Intent, act, receipt; if the receipt is missing, status `unknown`: never retried automatically; park for the owner. These are already reserved [A §9 P1] |
**Late reports from dead runs.** Every output an agent emits is stamped by the Orchestrator with the epoch of the run (piece contracts R8). At every act point an epoch below the current one is rejected (M4), and the host refuses the old run's pushes (revoked credentials or ref). A late report is therefore **never applied**. It is kept in the event log as `late, epoch k`, not delivered to any context. A current run may re-derive the same finding; nothing is merged from the dead run's output directly. Safety does not depend on the dead run noticing that it is dead [E-H Kleppmann].

## 8. Starvation and repeated invalidation
**Rejection classes** (extending walkthrough rank 11): `textual`, `build`, `test`, `test-flaky-suspected`, `declared-interface`, `undeclared-interface`, `stale-basis`, `protected-path`, `infrastructure` (CI timeout, runner loss).
**Who caused it** (derived from the class and the diff, plain code) [N]:
| Cause | Classes | Counts toward starvation? | Route |
|---|---|---|---|
| External: other work merged first | textual, build or test failing only on the new main, declared-interface, stale-basis | Yes | Repair in a fresh context with the rejection payload [A §10] |
| Internal: the increment's own defect | test failing on the increment's own base as well, protected-path | No (it is a defect, bounded by K = 2 verifier returns [P D-13] and budget) | Builder, then architect |
| Producer at fault | undeclared-interface | No | The producer's item and P2 approval [A §9 P2] |
| Noise | test-flaky-suspected, infrastructure | No | Re-run the failing tests once on the same commit; still failing becomes `test`; passing on re-run marks the test as suspected flaky for its owner [E-M Google: 84% of pass-to-fail transitions involved a flaky test] |
**Bound and escalation** [N]:
1. After **N = 2** external-cause losses, the increment gets the **right of way** in its area: it moves to the head of the queue for that area, and admission holds new work whose declared working set overlaps it until it merges or ends. This is age priority, the standard remedy for optimistic starvation [E-H Spanner: "prioritizes older transactions", "ensuring that transactions eventually complete"], applied through the already approved serialize option R1 [A §10].
2. A further loss while it holds the right of way means the area was quiet, so the cause is the increment: outcome `no_progress`, routed to the architect (split or re-plan the increment).
3. Total queue attempts per increment are therefore at most N + 1 external losses + noise re-runs + K defect returns, all charged to the work item's budget; exhausting the budget ends in `budget_exhausted_partial`, and only a ceiling raise goes to Jon [A §9 P1].
4. **Mutual breakage** (two items rejecting each other): after one exchange, serialize by age.
**Repeated invalidation** (the item keeps going stale because records it depends on keep changing, M3) [N]: after **2** invalidations of the same item from the same area, the item waits until that area's records have been quiet for one admission cycle before restarting, and the digest notes it. If the churn is Jon's own amendments, nothing is asked of him; the item simply waits. If the churn is plan records (agent-owned), the architect is told the area is unstable. Bounded by budget like everything else.
**Cost of the right of way:** jumping a queue rebuilds the speculative builds behind it (E-H GitHub: a jump "will cause a full rebuild of all in-progress pull requests") and holds parallel work in one area. That is why it is reserved for the bound, not used by default.

## 9. The queue failing, and a merged increment found bad
**Queue or CI unavailable** [N]: fail closed; nothing merges [P Integration "when absent"]. Agents keep working on branches, up to **2** verified-but-unmerged increments per work item (each one stacked on the previous, M4 in the approved proposal), because drift grows the repair cost; beyond that the item parks with cause `queue-unavailable`. Queue entries are records, so on return the queue rebuilds in order; `infrastructure` rejections during the outage count toward nothing.
**Merged increment later found bad.** Detection: main fails its own gates after a merge, a later verifier or re-verification finding (D-07 re-verification), an amendment, or Jon. Options:
| Option | Evidence | Tradeoff |
|---|---|---|
| V1 Revert first, investigate second | E-M Google CRE "rollbacks are normal ... rolls back first and investigates the problem second" | Fast, safe if the revert passes the gate; loses the increment's good parts temporarily |
| V2 Fix forward | Same source: not recommended for significant problems | Keeps good parts; leaves main bad meanwhile |
| V3 Ask Jon each time | P3 | Stalls while he is away; reverting main is reversible, so not reserved |
**Recommended: V1 for objective failures inside the repository**, done without Jon because a revert of main is reversible (it can be re-applied) and is agent-owned engineering [N; A §9 P1 reserves only irreversible or external actions]. If the increment was **released or deployed**, rolling back the deployment is an external effect and goes to its owner [A §9 P1]. Mechanics:
1. The revert is a queue entry with priority, through the same gates (build and tests on current main).
2. If the revert conflicts or fails tests, later merges depend on the bad increment. Revert the dependent chain newest first as one entry if it is small (proposed: up to 3 increments); otherwise the architect decides between a larger revert and a fix forward, with main marked `needs-re-verification` in that area meanwhile, and releases in the area blocked (same rule as D-07).
3. **What the revert invalidates.** A revert is a compensation, not an undo [E-H Sagas idea]: it restores code, not knowledge. So: (a) the bad increment's verification evidence is marked `revoked`; (b) every record whose basis cites that evidence (promoted decisions, findings, later verdicts) becomes M3 at its next act point, by the same lazy mechanism as any stale basis [A §9 P8; P piece contracts]; (c) in-flight work items whose base contains the bad commit get a stale-basis at their next act point and rebuild on the new main; (d) the bad increment's work item is reopened with a `failed_verification` finding after merge, entering the normal return path (K = 2, D-13).
4. The verifier that passed it gets a recorded miss, a measure for Verification's quality [I].

## 10. Jon away throughout
Everything in sections 4 to 9 runs without him. The rule that makes this safe [N]: **every automatic recovery action is reversible within the retention window** (resume, restart, discard with refs kept, right of way, revert of main). The only recovery situations that wait for Jon are already reserved: an external effect with unknown outcome, a budget ceiling raise, a reserved decision, a deployment rollback [A §9 P1, P3]. Parked items keep their partial work for as long as they are parked. The away digest gets one grouped entry per kind (for example "3 runs interrupted and resumed, 0 work lost beyond one tool call; 1 increment given right of way in billing; 1 revert on main, re-verification pending"), built from records, never one message per crash [P grill-me reports].

## 11. Cost (cost of correct context, per accepted outcome)
| Mechanism | Model tokens | Size seen at once |
|---|---|---|
| Checkpoint commits, leases, epochs, effect intents, receipts, sweep | Zero | Zero |
| Resume brief | One fresh brief per resume (the work would need a context anyway) | Normal brief plus about 1k |
| Restart from findings | One fresh architect or builder context | Normal brief plus clause diff |
| Starvation handling | Only the repair contexts that would happen anyway; the bound removes the unbounded tail | Unchanged |
| Revert | Zero for the revert; re-verification only where bases cite revoked evidence | Unchanged |
| Late reports | Zero (never delivered) | Zero |
The design adds no standing context. The real costs are machine time (rebuilt workspaces and builds) and lost parallelism under the right of way.

## 12. Invariants and a paper test for each [N]
| # | Invariant | Paper test (walk it; pass condition) |
|---|---|---|
| I1 | No context ever contains a transcript, event history or dead-run tool output | Kill a builder after 40 tool calls; build the resume brief. Pass: brief = normal brief at current W + resume block ≤ cap; no element sourced from the event log |
| I2 | State after any crash is reconstructible from Records plus host refs, losing at most one tool call per run | Kill every process at each of the ten steps (research file 03). Pass: each row recovers from records alone |
| I3 | At most one live writer per work item | Old run wakes after the epoch rises and tries a record write, a push, a queue entry and a finding. Pass: all four refused by Records or the host, none by the old run's own check |
| I4 | Internal acts have exactly-once effect | Crash between main's ref update and the merge record. Pass: sweep finds the commit in main, writes one merge record; a re-queued attempt is refused as already merged |
| I5 | No automatic retry of an external effect with unknown outcome | Crash after a deploy call, before its receipt. Pass: status `unknown`, item parked for the owner, no second call |
| I6 | Partial work never reaches main or a durable stage without the full gate, and is always labelled | Adopt a `resumable` commit that carries an old verdict. Pass: verdict not accepted for the new commit; queue refuses until re-verified |
| I7 | Losses at the queue are bounded | Stream of conflicting merges into one area. Pass: after 2 external losses the item has the right of way; it merges or ends `no_progress` within one more attempt |
| I8 | Re-invalidation is bounded | Amend the same area three times while an item is in flight. Pass: two restarts, then it waits for quiet; no third immediate restart |
| I9 | A revert revokes the evidence of what it reverts, and everything citing it is re-checked | Revert an increment whose verdict was cited by a promoted decision. Pass: the decision fails its next act point (M3); the in-flight item based on the bad commit rebuilds |
| I10 | With Jon away, recovery takes no irreversible, reserved or budget-raising action | List every recovery action with reversibility. Pass: every automatic one is reversible inside the retention window |
| I11 | Done is never inferred by a recovering run | Previous run's handoff note says "all done". Pass: resume block shows sub-items from evidence only; outcome only from verification and queue |
| I12 | No orphaned work items | Host dies and restarts with five items mid-flight. Pass: the sweep gives each a recorded state (running, resumed, parked, ended) within one lease period |
| I13 | Recovery costs zero model tokens apart from the resumed work itself | Sum the tokens of all recovery steps in I2. Pass: only fresh briefs of resumed work |

## 13. Experiments (cheapest first; Jon cleared experiments on his repositories [A §10])
- **X1 Kill-and-resume drill.** Kill points adapted from brief 10's chaos list: after a model response before its tool runs, mid tool call, after a push before its receipt, between main's ref update and the merge record, during question display, after an answer before its record. Arms: resume brief (T3) versus restored transcript (T1). Measure: work lost (tool calls), duplicate effects (must be zero), resume brief size, resumed-run success, peak context. About 30 runs on a stub or the working base.
- **X2 Queue contention replay, no models.** Replay real commit histories from one of Jon's repositories as parallel items through a queue simulator; vary N (1, 2, 3) and the right-of-way rule; measure tail wait, throughput loss, rebuilds. Sets N on evidence. Folds into experiment E6 (overlap and merge timing).
- **X3 Revert drill.** Seed a bad increment with one dependent merge and one promoted decision citing its verdict; check I9.

## 14. What should change in other documents (not edited here; another thread maintains them)
- **principles-and-decisions.md:** nothing until Jon approves. If approved, a line in §10 next to the merge model.
- **turbogoost-architecture-plan.md:** Part 1 "How work runs" gains one sentence (recovery rebuilds from records, never replays a context). Part 3 item 7 gains starvation bound, revert first and fail-closed queue; a new item "Recovery and resume" links here. Part 1 "not yet figured out" loses recovery.
- **completion-tracker.md:** mark R-K done; Q14 to "Proposed, awaiting Jon"; add decisions J-RK1 to J-RK8 (section 15) as new D ids after the last one in use (the brownfield round already proposes D-62 to D-71); add five joins, named here RK-J1 dead-run detection and the `interrupted` outcome, RK-J2 effect intents and unknown outcomes, RK-J3 starvation bound, RK-J4 revert invalidation, RK-J5 partial-work labels and retention, numbered by the integration round (the threat-model round already proposes J38 to J40); add experiments X1 to X3 (or fold X2 into E6); T13, T16, T17 rows note the dependencies.
- **architecture-components-and-flows.md:** store S5 gains lease, effect intents and receipts, partial-work refs; section 5 exits gain `interrupted` and the resume rule; C4 gains the reconciliation sweep and the resume rule; C7 gains rejection classes with cause, flaky re-run, right of way, the revert lane and "already merged?" check; section 10 joins RK-J1 to RK-J5.
- **piece-contracts proposal:** Orchestrator contract gains the sweep and lease; Integration gains the receipt check inside A6 and the revert lane; add the idempotency-key rule beside R8; Human Channel gains "at-least-once display, exactly-once answer".
- **research-gap proposals / R8-C:** eight outcomes become nine (`interrupted`); resume handle fields as in section 5.
- **open-questions.md:** Q14 points here as the proposed answer.
- **full-picture.md:** distil sections 0 and 12.

## 15. Questions that need Jon (each with a recommended answer)
| Id | Question | Recommended answer |
|---|---|---|
| J-RK1 | Add a ninth termination outcome, `interrupted`, for runs that end by crash or lost host, resumed automatically by rule? | Yes |
| J-RK2 | May the harness commit the workspace after every tool call that changed files, on the work item's own branch, so a crash loses at most one tool call? The commits are squashed at merge and never count as evidence | Yes |
| J-RK3 | If a crash leaves an external action (deploy, publish, send, payment) with an unknown outcome, it is never retried automatically and waits for you? | Yes |
| J-RK4 | After two losses at the queue caused by other work, an increment gets the right of way in its area (newer work there waits); one more loss sends it back to the architect, not to you, unless it needs more budget? | Yes |
| J-RK5 | When a merged increment breaks main or fails a later check, the harness reverts it first without asking you, as long as nothing was released or deployed; a deployed change's rollback is your call? | Yes |
| J-RK6 | Partial work from interrupted or parked runs is kept until the work item's outcome is accepted plus the trace window (D-44), and never cleaned up while the item is parked? | Yes |
| J-RK7 | While the queue or CI is down, each work item may stack up to two verified, unmerged increments before it parks? | Yes; you may change the number |
| J-RK8 | A failing test at the queue gets one automatic re-run on the same commit; a test that then passes is flagged as flaky to its owner, and a flaky test in the acceptance suite is only quarantined by you (it is a protected file)? | Yes |
Numbers (N = 2, R = 2, block about 1k tokens, chain of 3 reverts, 2 stacked increments) are starting values to be set by X1 and X2, not claims.
