# 01. External evidence on recovery and safe concurrency

Research, not decisions. Read depth for every item: tool extraction with requested verbatim quotes (see README). Grades: H, M, L as in the README. "Bearing" lines are our inference [I].

## A. Durable execution and idempotency

### A1. Temporal, Activity definition (docs.temporal.io/activity-definition), extraction was a **paraphrase**, not quotes. Grade H for the mechanism (operator documentation of a production system).
- Activities are retried whole. A worker can finish the work and crash before reporting it, so the history shows no completion and the Activity runs again. With retries allowed, the Activity is **observed** as completed exactly once, but it may **execute** several times and partially complete more than once.
- Idempotency keys are enforced by the called service, not by the Activity. Suggested key: workflow run id plus activity id, stable across retries.
- Smaller Activities limit what is rerun but enlarge the history.
- **Bearing:** "exactly once" in a durable-execution engine means exactly-once *recording*, over at-least-once *execution*. Any effect outside the engine is exactly-once only if the receiver deduplicates. TurboGoost should state its guarantees in the same two-part form.

### A2. Temporal blog, "Why making every Activity idempotent doesn't make your Workflow idempotent" (temporal.io/blog/idempotent-workflows-temporal). Grade M (operator blog).
- "an idempotent Activity makes its own retries safe, but it doesn't make the Workflow idempotent." "a key only protects the layer that created it." Keys made per run vanish with that run, so a retry or reset of the whole workflow starts over with new keys. Fix: use a business id as the workflow id and derive every activity key from it.
- At most one running execution per workflow id; the id is a server-enforced idempotency key for starting work.
- Downstream services may keep keys for as little as 24 hours.
- **Bearing:** in TurboGoost the run (epoch) changes on every restart, so **keys must derive from the work item and the act, not from the run**. A key such as (work item id, act, content hash) survives a restart; (run id, step) does not. The epoch is a fence, not a key. Key retention must outlast the longest time a work item can sit parked (Jon away).

### A3. Brandur Leach, "Implementing Stripe-like idempotency keys in Postgres" (brandur.org/idempotency-keys). Grade M (one practitioner, Stripe engineer, widely reused pattern).
- "An atomic phase is a set of local state mutations that occur in transactions between foreign state mutations."
- "A recovery point is a name of a check point that we get to after having successfully executed any atomic phase", "to allow a request that's being retried to jump back to the point in the lifecycle just before the last attempt failed."
- "once we make our first foreign state mutation, we're committed one way or another."
- Keys carry `locked_at`; "Only acquire a lock if the key is unlocked or its lock has expired." A **completer** process finds requests "that look like they never finished"; a **reaper** deletes old keys (about 24 to 72 hours in the article).
- **Bearing:** this is the closest pattern to a work item. A work item is a chain of atomic phases (record writes) separated by foreign mutations (branch push, merge, external call). The resume point is the last recovery point, not a transcript position. The completer maps to our reconciliation sweep; the reaper maps to retention (D-44). The lock with expiry maps to a run lease.

### A4. microservices.io, Transactional outbox. Grade M (pattern catalogue, widely used).
- Store the outgoing message in the database in the same transaction as the state change; a relay publishes it.
- "The Message relay might publish a message more than once", for example after crashing between publishing and recording that it did. Consumers must be idempotent, "perhaps by tracking the IDs of the messages that it has already processed."
- **Bearing:** every effect the harness performs outside the Record Store (push, merge, notification, question display, external call) should first be written as an **effect-intent record**, then performed, then receipted. After a crash the intent without a receipt is exactly the set to reconcile.

### A5. Garcia-Molina and Salem, "Sagas" (1987), via Temporal's paper summary (dev.to/temporalio/paper-summary-sagas). Grade H for the idea (classic paper), read through a summary only.
- Long-running processes as a chain of transactions, each with a compensating step; backward recovery (to a state equivalent to the start) or forward recovery (to a state equivalent to the end).
- Compensation "does not necessarily return the database to the state that existed when the step began."
- **Bearing:** a revert of a merged increment is a compensation, not an undo: records promoted from it, and work built on it, are not restored by the revert itself and must be invalidated separately.

### A6. Candea and Fox, "Crash-Only Software" (HotOS IX, 2003, usenix.org html version). Grade M (position paper with a prototype, widely cited).
- "a crash-only system is defined by the equations stop=crash and start=recover." "There is only one way to stop such software -- by crashing it -- and only one way to bring it up -- by initiating recovery."
- "All important non-volatile state is managed by dedicated state stores." "All interactions between components have a timeout." "All resources are leased." Infinite timeouts or leases are not acceptable. Requests state whether they are idempotent; non-idempotent operations need rollback, compensation or tolerance of inconsistency.
- Prototype completed 78% more requests under faults than a non-crash-only version (their own measure).
- **Bearing:** the harness pieces (Orchestrator, Integration, Human Channel and so on) should be crash-only: no recovery path that differs from normal start. Every piece starts by reconciling from Records. This also makes a clean stop and a crash the same path, which is what lets recovery be tested cheaply.

### A7. Martin Kleppmann, "How to do distributed locking" (2016). Grade H for the argument (widely accepted; the fencing pattern is standard).
- A lease holder can pause past expiry ("GC can pause a running thread at *any point*") and keep writing.
- "a fencing token is simply a number that increases"; it "requires the storage server to take an active role in checking tokens": a write with a lower token than one already seen is refused.
- Lease-only safety "depends on a lot of timing assumptions".
- **Bearing:** the approved epoch (piece contracts, R-C) is a fencing token. Fencing only works where the **store checks it**: Records (conditional writes) and the repository host (refs, credentials). A run that is merely told it is dead is not fenced. Liveness may use timing (leases); safety must not.

### A8. LangGraph durable-execution page. Fetch returned **no relevant content** (the page fetched covered checkpointers at a high level only). Not used as evidence. Secondary posts in search results claim nodes re-run after interrupt by design; **not read**.

### A9. OpenHands SDK, conversation persistence (docs.openhands.dev/sdk/guides/convo-persistence). Grade M (operator docs).
- Base state is overwritten on each change; events are appended one file per event. State "is always recoverable, even if the process crashes unexpectedly." Restored items include the "Complete event log including user messages, agent responses, and system events"; events "can be loaded lazily". The page does not say what enters the model context on resume.
- **Bearing:** a mainstream agent harness recovers the **conversation**. That is the opposite of our agreed design (fresh contexts, no transcripts [A §7]). It confirms that "resume = restore history" is the default elsewhere, so our resume brief is a deliberate departure and needs its own test.

### A10. Anthropic, "Effective harnesses for long-running agents" (anthropic.com/engineering). Grade M (one lab, one application).
- Each new session gets its bearings from files: "Read the git logs and progress files to get up to speed", then "Read the features list file and choose the highest-priority feature that's not yet done".
- Failure modes: a later instance would "see that progress had been made, and declare the job done"; agents "tried to do too much at once", "leaving the next session to start with a feature half-implemented and undocumented."
- Remedy: leave "the environment in a clean state at the end of a session", "the kind of code that would be appropriate for merging to a main branch"; "commit its progress to git"; git lets the model "revert bad code changes and recover working states".
- **Bearing:** strongest available evidence that a fresh context can resume from repository state plus a small structured progress record, without the transcript. Two cautions carry over: (1) agent-written progress notes are claims and invite early "done"; in TurboGoost "done" comes only from verification and the queue, and progress is derived from evidence; (2) a crash gives no chance to leave a clean state, so the harness, not the agent, must make the checkpoints.

### A11. Earlier back-stock items on the same subject (brief 10, gap-research 04), not re-read externally this round: Diagrid's double-refund example, Zylos's version-hash and chaos-test points, Thoughtworks Radar "ignoring durability" under Caution. Grades as given there (M or L, vendor-heavy).

## B. Merge queues under failure and contention

### B1. GitHub, "Managing a merge queue" (docs.github.com, Enterprise Server 3.20). Grade H (operator documentation).
- Each queued PR is tested on a temporary branch built from the latest base plus the PRs ahead of it.
- A group that fails required checks or conflicts with the base is removed; the remaining PRs' temporary branches are rebuilt without it.
- "jumping to the top of a merge queue will cause a full rebuild of all in-progress pull requests."
- Status-check timeout: how long to wait for CI "before assuming that checks have failed." Build concurrency is configurable (1 to 100).
- "Only merge non-failing pull requests" can be switched off so a failed PR may ride in a group whose last PR passed, which the page notes can help with intermittent test failures.
- **Bearing:** a priority jump has a real cost (all in-progress builds restart). An anti-starvation priority should therefore be rare and bounded. A CI timeout is treated as a failure by default, which would wrongly count infrastructure trouble against an increment; our rejection classes should separate them.

### B2. GitHub, "Merging a pull request with a merge queue" (Enterprise Cloud). Grade H.
- Removal reasons: CI failures for the group, timeout awaiting CI, user removal, unresolvable branch-protection failure. No retry limit or priority rule is described.

### B3. Trunk Merge Queue, "Handle failed pull requests" (docs.trunk.io). Grade M (vendor docs).
- A failed PR "is automatically removed so it doesn't block other PRs"; the queue "will automatically restart failed PRs when it can under certain conditions"; "other PRs behind it will also be restarted." Anti-flake protection and re-running failed checks keep a PR's place. **No numeric retry limit and no anti-starvation rule documented.**

### B4. Zuul, "Project Gating" (zuul-ci.org docs 9.2.0). Grade H (long-running OpenStack production gate).
- Speculative execution "assumes that all jobs will succeed"; "if one fails, then changes that were expecting it to succeed are re-tested without the failed change." A failing change is reported and dropped, changes behind it are kept. If B depends on A and B fails, "both B and A will be removed".
- Window: "Each time a change fails, the window is halved", shrinking fast under failure and recovering slowly.
- **Bearing:** the queue protects throughput by **ejecting** failures; it has no memory of how often an item has been ejected. Starvation protection is therefore not something existing queues give us; it has to be added by admission.

### B5. Uber, "Keeping master green at scale" (EuroSys 2019), via The Morning Paper summary only. Grade M for the numbers as reported (paper not read).
- Before SubmitQueue, the iOS mainline was green 52% of the time in one week; after, "mainlines have remained green at all times."
- With 16 concurrent potentially conflicting changes, about a 40% chance of a problem; a naive serial queue at 1,000 changes a day with 30-minute builds would give a last-change turnaround of "over 20 days".
- Conflicts are judged by shared build targets; builds are chosen by predicted value (likelihood of success and priority), but "all builds are given the same priority" in the implementation; future work notes "small changes can be backed up behind larger ones". **No starvation mechanism described.**
- **Bearing:** confirms the approved gate-first model and that a serialized queue needs speculation to keep throughput. Confirms again that production queues do not bound repeated losses; fairness is an open design point.

### B6. Google Testing Blog, "Flaky Tests at Google and How We Mitigate Them" (Micco, 2016). Grade M (operator report, one company, 2016).
- "about 1.5% of all test runs reporting a 'flaky' result"; "Almost 16% of our tests have some level of flakiness"; "about 84% of the transitions we observe from pass to fail involve a flaky test!"
- Mitigations: re-run only failing tests; a tool "automatically quarantines the test", removing it from the critical path and filing a bug.
- **Bearing:** most queue rejections from tests may not be the increment's fault. A rejection count used for starvation must exclude suspected flakes; and quarantining a test is itself a rule change (for an acceptance-suite test it touches the protected set [A §9 P8]).

## C. Starvation and fairness

### C1. Google Cloud Spanner, Concurrency control docs. Grade H (operator documentation).
- "With persistent high contention, a transaction might be repeatedly aborted and never commit from transaction starvation" (risk of optimistic concurrency).
- Under lock conflict Spanner uses wound-wait and "prioritizes older transactions over newer ones during conflicts", "ensuring that transactions eventually complete."
- **Bearing:** the standard remedy for optimistic starvation is **age priority**: the oldest contender wins the conflict. Translated: after a bounded number of losses, an increment's age gives it the right of way in its area, and newer work in that area waits (the approved R1 "serialize" option, applied by age).

### C2. Database OCC literature (search results only, not opened: VLDB 2012 Larson et al., TUM ICDE 2019, Polaris). Not used.

## D. Bad change after merge

### D1. Google Cloud blog, "Reliable releases and rollbacks, CRE life lessons". Grade M (operator blog).
- "At Google, our philosophy is that 'rollbacks are normal.' When an error is found or reasonably suspected in a new release, the releasing team rolls back first and investigates the problem second."
- Rollbacks must be "easy to perform" and "trusted to be low-risk"; rehearse a rollback "just because" if none happened in a few weeks.
- Roll-forward with a cherry-picked fix is "not generally recommend[ed]" for user-visible or significant problems.
- **Bearing:** revert first is a well-established default for a bad change; it presumes the revert itself is safe, which the queue's gates can check. It is about releases; applying it to a repository main branch is our inference.

## E. What no source gave us
- Any measured comparison of resuming an agent from a transcript versus from structured state (the Anthropic post is one lab's experience, no ablation).
- Any merge queue that bounds repeated losses of one change.
- Any study of how often agent runs crash mid-step, or of late writes from dead agent runs in practice.
- Anything on how a revert should invalidate knowledge promoted from the reverted change.
These are covered by inference in the proposal and by the experiments it proposes.
