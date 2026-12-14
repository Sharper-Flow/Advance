# External research evidence: TurboGoost briefs

> **Status: sources, not decisions.** These briefs are external evidence gathered before the foundational design conversation (see `core/`). Nothing here is an accepted TurboGoost decision until it is promoted into `core/agreements/principles-and-decisions.md`. See `../research-synthesis.md` and `../evidence-ledger.csv` for the qualified cross-topic overview from the 2026-12-10 reconciliation package. These files are byte-identical to the corpus in that package.

Fourteen research briefs on how a multi-agent harness should behave, written 2026-12-09. Markdown in `topics/` is the canonical text. Rendered copies (original HTML fragments, or PDFs for 09, 10 and 14) are in `rendered/`. `archive/` holds the original zip and the original export index (with source artifact links).

## Topics

| # | Topic | One-line finding | Files |
|---|---|---|---|
| 01 | Recursive decomposition | Opening a child scope is an ordinary action with a bounded contract and a folded result. Split on dependency boundaries, cap depth at 1 to 3, fan reads out and funnel writes. | [md](topics/01-recursive-decomposition.md) · [html](rendered/01-recursive-decomposition.html) |
| 02 | Context isolation | Give each agent a focused window, return folded results rather than transcripts, and measure what is lost. | [md](topics/02-context-isolation.md) · [html](rendered/02-context-isolation.html) |
| 03 | Adaptive orchestration | Models propose typed edits to an explicit graph. The harness owns the grammar, invariants, trial and atomic commit with rollback. | [md](topics/03-adaptive-orchestration.md) · [html](rendered/03-adaptive-orchestration.html) |
| 04 | Dynamic delegation | Delegation is net-negative by default. Recruit only for context walls, real parallelism or tool conflict, lazily, with contracts and narrowing permissions. | [md](topics/04-dynamic-delegation.md) · [html](rendered/04-dynamic-delegation.html) |
| 05 | Evidence-driven replanning | A harness-owned loop records what decisions depended on and repairs only damaged scope. Reflection alone does not work. | [md](topics/05-evidence-driven-replanning.md) · [html](rendered/05-evidence-driven-replanning.html) |
| 06 | Harness-model interaction | Infrastructure lets small models do bounded, checkable work. Prompt caching is model-scoped, so judge cost per accepted outcome. | [md](topics/06-harness-model-interaction.md) · [html](rendered/06-harness-model-interaction.html) |
| 07 | Verification and escalation | Layered gates, separate verifiers returning evidence, AI reviewers at the permission boundary, typed terminal outcomes, reversibility tags. | [md](topics/07-verification-and-escalation.md) · [html](rendered/07-verification-and-escalation.html) |
| 08 | Intent preservation | Store intent as typed, pinned state outside context. Summaries keep facts and drop rules. | [md](topics/08-intent-preservation.md) · [html](rendered/08-intent-preservation.html) |
| 09 | Result synthesis | Pick and verify rather than blend. Count independent evidence roots, not agent statements. Pass big artifacts by reference. | [md](topics/09-result-synthesis.md) · [pdf](rendered/09-result-synthesis.pdf) |
| 10 | Durable state and memory | The run journal is the source of truth. Wrap mutating tools in idempotent, receipt-producing layers. Gate cross-run learning. | [md](topics/10-durable-state-and-memory.md) · [pdf](rendered/10-durable-state-and-memory.pdf) |
| 11 | Concurrency and coordination | Declared write ownership, a version-checked commit gate and a test-gated merge queue. | [md](topics/11-concurrency-and-coordination.md) · [html](rendered/11-concurrency-and-coordination.html) |
| 12 | Budgets and stopping | Hierarchical budgets with a reserve, a visible countdown, hard enforcement in the harness, and typed stop states. | [md](topics/12-budgets-and-stopping.md) · [html](rendered/12-budgets-and-stopping.html) |
| 13 | Observability and evaluation | One typed span tree with full inputs, outcome and process graded separately, failed traces mined into holdout-split evals. | [md](topics/13-observability-and-evaluation.md) · [html](rendered/13-observability-and-evaluation.html) |
| 14 | Security and trust boundaries | Separate trusted and untrusted channels, treat child returns as tainted references, enforce in the environment not in prompts. | [md](topics/14-security-and-trust-boundaries.md) · [pdf](rendered/14-security-and-trust-boundaries.pdf) |

## Cross-cutting findings

These themes recur across several briefs. They are my synthesis of the briefs' summaries, not a separate study.

1. **The harness owns control, the model proposes.** Topics 03, 05, 07, 12 and 14 all put invariants, limits, invalidation, stopping and permissions in infrastructure the model cannot rewrite.
2. **Contracts at every boundary.** A spawn is a contract with objective, inputs, output schema, success check and narrowest permissions (01, 04, 07, 08). Authority can only narrow at each hand-off (04, 07, 14).
3. **Structured state beats free-text summaries.** Summaries lose rules and provenance (08, 09, 02). Use typed, pinned, journaled records and pass large artifacts by reference (09, 10, 14).
4. **Reads fan out, writes funnel.** Parallel read-only work is safe. Parallel writers need declared ownership and a gated commit (01, 11).
5. **Independent evidence beats self-assessment.** Self-reflection and self-confidence are weak. Use external verifiers, tests and evidence roots (05, 07, 09, 13).
6. **Delegation and adaptation are not free.** Multi-agent setups often cost more or hurt sequential work, so earn each split (01, 04, 03, 06).
7. **Every run ends in a typed outcome.** Accepted result or named abstention, with a partial-result handoff (07, 12, 10).
8. **Treat returned content as tainted.** Child outputs, tool results and retrieved documents are data, never instructions (14, 04, 09).

## Caveats

Most evidence is 2026 arXiv preprints and vendor posts, several read through summaries only. Each brief flags evidence strength and has a Needs further review section where applicable. Docs 09, 10 and 14 were extracted from PDF, so their Markdown has simpler formatting. Source links inside the briefs need an internet connection or claude.ai access.
