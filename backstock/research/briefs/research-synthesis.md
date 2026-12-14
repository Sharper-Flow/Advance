# TurboGoost research synthesis

This is the canonical guide to retained research as of December 10, 2026. It records what the collected materials discuss and where to inspect their evidence. The original reports, source qualifications, historical versions, HTML/PDF variants, and native research attachment are preserved separately. Reconciliation did not re-audit papers, repositories, popularity counts, or benchmark results.

Our [principles](../../../core/agreements/principles-and-decisions.md) define project direction. Research relevance, implementation maturity, and demonstrated effectiveness are different judgments. A conceptual match does not establish production suitability. Search results and abstract-level checks do not establish full-text validation or independent reproduction.

## Research coverage

The [source index](source-index.md) links every original topic brief. The [evidence ledger](evidence-ledger.csv) gives topic-level findings, comparison questions, and limits. [Source references](source-references.csv) enumerates external URL occurrences with local file and line locators; it is a provenance inventory, not a claim that each URL was checked.

| Topic | Relationship to our current investigation | Comparison or caution |
|---|---|---|
| 01 Recursive decomposition | Bounded scopes, nested loops, meaningful subproblems, dependency-aware composition. | Compare single-agent and simpler approaches; additional decomposition has coordination costs. |
| 02 Context isolation | Task-relevant information, goal preservation, handoffs, and context pollution. | Smaller context can omit essential constraints; isolation and shared facts must coexist coherently. |
| 03 Adaptive orchestration | Fixed flows, growing graphs, executable scripts, and controlled revision. | Distinguish revision within one task from training or cross-task harness optimization. |
| 04 Dynamic delegation | Capability recruitment, model/task fit, authority, and escalation. | Dynamic recruitment does not require a fixed hierarchy or maximize agent count. |
| 05 Evidence-driven replanning | Diagnosing contrary evidence, changing dependencies, retaining valid knowledge. | Independent acceptance, stale-result invalidation, regression, and rollback remain essential comparisons. |
| 06 Harness-model interaction | Context, tools, reasoning scaffolding, smaller models, and cost. | Compare the model/harness/task combination; more infrastructure may help one model and hurt another. |
| 07 Verification and escalation | Independent checks, assumption challenge, stop conditions, and human authority. | Tests can encode the same mistaken intent; a verifier can falsely approve. |
| 08 Intent preservation | Goals, constraints, provenance, versions, and acceptance through delegation. | Procedural compliance and memory retention do not establish alignment with user intent. |
| 09 Result synthesis | Reconciling contradictory results and preserving evidence lineage. | Agent agreement is not independent corroboration; summaries can hide qualifications. |
| 10 Durable state and memory | Persistent authoritative state, resumability, task state, and promotion. | Storage persistence differs from active context and from approval authority. |
| 11 Concurrency and coordination | Ownership, interference, stale writes, isolated versus shared execution. | Compare isolation and peer-aware shared writers under their actual coordination assumptions. |
| 12 Budgets and stopping | Hierarchical resources, finite loops, escalation, and failure outcomes. | Greater effort can increase both cost and error; account for all attempts. |
| 13 Observability and evaluation | Traces, diagnosis, replay, independent outcomes, and accepted-change cost. | Observability supports evaluation but does not itself prove correctness. |
| 14 Security and trust boundaries | Restricted capabilities, enforcement, untrusted inputs, and permissions. | Prompt compliance or a generated-code validator alone is not a complete runtime security argument. |

## Main comparisons retained from the earlier notebooks

The collected notes present COS as an example of executable orchestration and regeneration, GAD as a growing graph and goal-propagation alternative, and Loop Engineering as a possible version-bound evidence contract. Their reported results and limitations remain in the [original notebook](../../history/reconciliation-package-2026-12-10/01-research-and-history/01-current-project-sources/agentic-engineering-research-notes-2026-12-08.md). No result is promoted here into proof of professional software-delivery superiority.

The same collection contains counterexamples to assuming more agents, more rounds, or more complex coordination must improve outcomes. Compare fixed orchestration, local mutation, and regeneration under equivalent conditions. Distinguish product evolution, within-task orchestration changes, and reusable harness improvement.

Charcoal is retained as a curated lead and evidence collection; assess underlying studies rather than treating a repository's recommendations as independent confirmation. Decision models, including Jev, remain a separate track. Concord is a later comparison target.

## Later conversation-only research updates

The conversation reports a fourteen-criterion expansion with nineteen source entries, including peer-aware shared writers, verification transport, harness forgetting, tool-contract ambiguity, and lighter harnesses for some stronger models. It also discusses semantic retrieval, RepoNav, CodeStruct, graph-hop distance, TraceDev, ADR-Control, and LongHorizon-Harness.

The standalone expansion and claimed later notebook versions are not available as original files in this run. Their visible discussion is preserved in the [full conversation transcript](../../history/reconciliation-package-2026-12-10/03-reconciliation-2026-12-10/evidence/conversations/6b180718-01dc-83ea-88fd-75aab0401111/TRANSCRIPT.md), especially turns 430816bd-be3e-4e39-a804-cf6d89ea934e and 93b5c7cf-3638-4b03-84db-742467337aa7. Those messages report mostly abstract-level checks and incomplete independent validation. Do not reconstruct missing nineteen source identities from citation tokens or treat the old eight-topic notebook as the newer claimed notebook.

## Research validation agenda

Audit full methods and source code for consequential claims, preserve publication/version date discrepancies, and separate author-reported metrics from independent replication. Evaluate production maturity independently from conceptual novelty and popularity. Trace relevant lineage and successors without applying a permanent calendar window to future research.

Evaluate accepted outcomes, escaped defects, review burden, rework, latency, and cost of all attempts per accepted change. Record zero acceptances. Look for simpler explanations, conflicting findings, model dependence, and failure cases before choosing infrastructure.

## Preservation and provenance

The earlier [combined notebook](../../history/reconciliation-package-2026-12-10/TurboGoost-research-notebook.md) is retained unchanged as a historical synthesis with appendices. Its earlier research priority and mixed project/evidence content are superseded by the canonical separation here. The [original research corpus](../../history/reconciliation-package-2026-12-10/01-research-and-history/02-original-research-corpus/turbogoost-research/00-INDEX.md), [imported report](../../history/reconciliation-package-2026-12-10/01-research-and-history/01-current-project-sources/turbogoost-deep-research-round-imported-text.md), and [native report JSON](../../history/reconciliation-package-2026-12-10/02-recovery-records/originals/report-v001-a2ee78c63009/deep-research-attachment.json) remain available. [Gaps](../../history/reconciliation-package-2026-12-10/03-reconciliation-2026-12-10/GAPS.csv) lists originals not recovered.
