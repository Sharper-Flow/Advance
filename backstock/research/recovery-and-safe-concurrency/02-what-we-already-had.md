# 02. What the project already settles for recovery, and what it leaves open

Research note. Labels: [A] agreed in principles-and-decisions.md, [P] proposed and awaiting Jon, [O] open, [I] inference.

## Read depth of internal files
| File | Depth |
|---|---|
| core/README.md, README.md, agreements-at-a-glance.md | Full |
| core/agreements/principles-and-decisions.md | Full |
| core/synthesis/turbogoost-architecture-plan.md | Full |
| core/proposals/parallel-agents-and-merging-2026-12-11.md | Full |
| core/proposals/research-gap-proposals-2026-12-11.md | Full |
| backstock/research/gap-closure-round8/R8-C-termination-synthesis-return-path.md | Sections 1 to 3 in full (sections 4 on, skimmed) |
| backstock/research/end-to-end-walkthroughs/05-parallel-overlap-at-merge-queue.md | Full |
| core/proposals/piece-contracts-and-stamp-consistency-2026-12-11.md | Sections 2.2 to 2.5 and the piece contracts for Records, Authority, Human Channel, Orchestrator, Integration in full; rest by search |
| core/proposals/end-to-end-walkthrough-findings-2026-12-11.md | Ranks 1, 5, 6, 11, 12, 13, 19, 21, 23 in full; rest by search |
| core/synthesis/completion-tracker.md | By search (D-06, D-07, D-10, D-11, D-13, D-35, D-37, D-44, D-59, the T and J rows, section 9, R-K) |
| core/synthesis/architecture-components-and-flows.md | Section 5 (lifecycle) and the S1 to S7 store rows in full; rest by search |
| backstock/research/briefs/topics/10-durable-state-and-memory.md | First half and the design-patterns section |
| briefs 11 and 12, gap-research/04 | By search for checkpoint, resume, replay, idempotency, crash |
| minimum-record-schema proposal | By search only |

## Already agreed that recovery must respect
- Context is ephemeral; "Preserve progress and accepted decisions independently so fresh agents can resume without old transcripts. Information persistence differs from context persistence." [A §7]
- Minimum context load, meaning the size of what a model sees at once, is the leading measure [A §11].
- Instrumentation over narration: diffs, tool results, tests and provenance captured automatically [A §3].
- Independent verification, not self-attestation [A §3].
- Park, don't guess; irreversible actions default to deny; reversible reserved decisions may proceed on a branch un-promoted [A §9 P3].
- Versioned records, supersede not edit, stale detected by stamps [A §9 P7]; lazy invalidation by stamp [A §9 P8].
- Each verified increment merges through a serialized, test-gated queue run by plain code; exploratory, unverifiable or reserved work stays parked on its branch [A §10].

## Already proposed that recovery builds on (awaiting Jon)
- **Epoch per work item**, raised by the Orchestrator on every reassignment or restart; epoch mismatch at any act point is rejected outright (M4) [P piece contracts].
- **Eight act points** (admit, issue brief, show question, record answer, start verification, merge, promote, start enforcement), each re-validating the basis atomically with the act; notifications are hints [P piece contracts].
- **Stamps never enter a model context**; the Orchestrator attaches basis and epoch to everything an agent emits [P piece contracts R8].
- **Every piece's "when absent" behaviour:** Records absent means every act point fails closed; Orchestrator absent means "nothing new runs; all durable state survives in Records and resumes from it" [P piece contracts].
- **Eight termination outcomes**, written by harness code, each with a termination record, resume handle and partial-work references [P round 8, D-11].
- **Boundary = after the current tool call, with a checkpoint commit** (for amendments) [P D-07].
- **Rejection classes** in the queue payload and a starvation bound "serialize an item after N rejections in the same area" [P walkthrough rank 11, D-10 notes]; re-verification predicate after a repair [P walk 5].
- **Per-epoch branch refs** or host rules accepting pushes only from current-epoch credentials [P walkthrough rank 6].
- **Retention:** raw traces kept to outcome accepted plus 30 days [P D-44].
- **Work-item record** with epoch, state, outcome, budget lines, checkable sub-items [P walkthrough rank 1].

## What none of it covers (this round's gaps)
1. What a "step" is and where checkpoints are taken outside amendments; what is lost at a crash.
2. How a dead run is detected and by whom; what outcome a crash gets (none of the eight fits a crash).
3. What the resume brief contains and how big it may be.
4. Exactly-once versus at-least-once per effect type; how a merge or push that happened just before a crash is found again.
5. External effects whose outcome is unknown after a crash.
6. Labels and lifecycle of partial work; when to resume, restart from findings or discard.
7. The starvation bound itself (N, what counts, what happens after), and repeated invalidation by amendments.
8. Queue outage; flaky tests at the queue.
9. A merged increment found bad: who reverts, what the revert invalidates (code built on it, records promoted from it).
10. Recovery while Jon is away.
11. Orchestration code changing between a crash and the resume (brief 10 lesson 8; gap-research 04 "version-pin in-flight runs").
