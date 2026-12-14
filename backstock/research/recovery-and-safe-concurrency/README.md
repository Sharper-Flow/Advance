# Recovery and safe concurrency (round R-K, open question Q14)

**Date:** 2026-12-11. **Status:** research, not an agreement. Nothing here is decided; the proposal built on it is [core/proposals/crash-recovery-and-safe-concurrency-2026-12-11.md](../../../core/proposals/crash-recovery-and-safe-concurrency-2026-12-11.md).

**Question (Q14):** what evidence establishes trustworthy recovery and safe concurrency? Concretely: what happens when an agent, the harness or a piece crashes at each lifecycle step; how work resumes without replaying history into a model; what partial work is and how it is kept; exactly-once versus at-least-once effects; late reports from dead runs; repeated losses at the merge queue (starvation); the queue failing; a merged increment found bad later; and Jon away throughout.

## Files
| File | What |
|---|---|
| [01-external-evidence.md](01-external-evidence.md) | Durable execution, idempotency, fencing, crash-only design, merge-queue behaviour under failure, flaky tests, starvation in optimistic concurrency, rollback-first, long-running agent handoffs. Each item with read depth and evidence grade |
| [02-what-we-already-had.md](02-what-we-already-had.md) | What the project's own back-stock and proposals already settle for recovery, and what they leave open; read depth of each internal file |
| [03-crash-matrix.md](03-crash-matrix.md) | Paper walk: who crashes (model call, agent runtime, a harness piece, whole host) at each of the ten lifecycle steps, what is lost, what is recovered from records, what the harness does |

## Read-depth statement (applies to every external item)
Every external page was fetched through a tool that returns a small-model extraction of the page, with verbatim quotes requested. That is **targeted extraction, not a full read**. Where the tool paraphrased instead of quoting, the evidence file says so. No paper was read in full; the Uber SubmitQueue paper was read only through a third-party summary (The Morning Paper). No system was run.

## Evidence grades used
H: several independent primary sources or a long-standing production mechanism documented by its operator. M: one primary operator source, or several secondary ones agreeing. L: a single secondary source, vendor marketing, or reasoning only. I: our inference.
