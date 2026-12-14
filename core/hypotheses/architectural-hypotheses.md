# Architectural hypotheses

**Authoritative basis:** [foundational conversation](../foundation/foundational-conversation-2026-12-10.md), section 7. Everything here is a **hypothesis, not agreed architecture**.

# Part A: From the foundational document
## Tiered context orchestration
- Prefer deterministic routing, filtering, permissions and expiry when they can be fully specified.
- Consider small, fast models for relevance and semantic routing.
- Escalate ambiguous or consequential cases to more capable reasoning or to user authority.
- Stay model-agnostic; consider tools, subagents and programmatic methods.
- Probabilistic selection must not silently omit mandatory constraints (this constraint is agreed, see principles).
- Evaluate end-to-end cost of *correct* context, not just raw token count.
- **Unvalidated:** whether a separate small model is useful at all.

Related external evidence to check against (sources, not decisions): `backstock/research/briefs/topics/02-context-isolation.md`, `06-harness-model-interaction.md`, `08-intent-preservation.md`, `10-durable-state-and-memory.md`.


# Part B: Additional hypotheses from the reconciliation package
Direction (not architecture) confirmed in principles section 1: code as orchestration and self-evolving orchestration. Taken from earlier research notes and conversations via the package, not from the foundational document. All are proposals. H07 restates Part A, and H04, H05, H06 and H08 restate foundational principles as testable mechanisms. The package's own source notes say H04 to H08 draw on the December 10 notes and H01 to H03 and H09 to H11 on the earlier research notebook.

| ID | Hypothesis | Alternatives and failure modes | Evidence needed |
|---|---|---|---|
| H01 | Executable coordination can adapt within a task while preserving accepted knowledge. | Fixed workflow, typed dynamic graph, local graph edits, generated scripts, or a hybrid. Regeneration can lose constraints, discard valid results, or regress accepted behavior. | Matched tasks, models, tools, discovery points, and budgets; acceptance, rework, defects, latency, and cost of all attempts per accepted change. |
| H02 | Separate mutable orchestration from trusted enforcement and persistent intent/evidence. | Earlier notes describe product/orchestration/runtime planes; a later recap emphasizes intent-and-evidence/orchestration/runtime. These are related views, not an agreed service diagram. | Trace authority and state through concrete scenarios; show that changing orchestration cannot authorize its own protected edits or weaken independent acceptance. |
| H03 | Nested, composable loops and dynamic recruitment can improve some problem shapes. | Single agent, fixed roles, bounded hierarchy, or flat coordination. Extra agents can add overhead and correlated mistakes. | Compare simple baselines and failures as well as average success; test escalation before child work completes. |
| H04 | Protected intent plus a current engineering plan and version history can provide lean accountability. | Separate files, structured records, or linked documents; a dedicated decision tool is an earlier option, not a required subsystem. Diffs can omit why; repository access can bypass intended approval. | Demonstrate authorized amendment, technical substitution, concise rationale, rollback, and rejection of unauthorized intent edits. |
| H05 | Governance metadata and task-carried evidence can support controlled promotion into durable knowledge. | Git-backed documents, structured records, semantic indexes, or combinations; logical separation does not require several databases. Premature promotion can turn an unverified discovery into authority. | Determine minimum fields and promotion conditions; test conflicts, stale versions, rejection, and rollback. |
| H06 | Harness-owned, just-in-time context can improve continuity and reduce overhead. | Fresh execution contexts, scoped retrieval, tool-mediated access, bounded subagents. An active context may not support selective deletion; compression can remove exceptions. | Measure mandatory-rule recall, dependency completeness, stale information, fresh-agent resumption, downstream correctness, latency, and tokens. |
| H07 | Tiered context selection can combine deterministic rules with small models and selective escalation. | Deterministic-only, primary-agent selection, dedicated small model, or stronger model. A cheap selector may increase downstream errors. | Compare total cost of sufficient correct context, including retrieval, inference, omissions, rework, and escalation. Protect mandatory constraints independently. |
| H08 | Semantic discoverability and explicit relationships can improve future agent maintenance. | Alternative module boundaries, structural navigation, semantic search, ordinary text search. Physical locality and fewer files are incomplete proxies. | Fresh-agent localization, dependency understanding, safe edits, navigation effort, token use, and accepted outcomes across model/task types. |
| H09 | Independent acceptance and version-bound evidence can constrain self-confirmation. | Tests, properties, executable examples, independent agents, external state checks, and human judgment. A second agent is not automatically independent. | Seed mistaken requirements, shared assumptions, stale evidence, and hidden dependencies; assess false acceptance and escaped defects. |
| H10 | Reusable harness evolution requires a separate promotion process. | No cross-task evolution, local patches, offline optimization, full rewrite. Optimization can regress previous capabilities or target the evaluator. | Cross-task regression evidence, protected controls, rollback, held-out outcomes, and all-attempt cost. |
| H11 | Concurrency mechanisms should depend on interference and ownership. | Isolated worktrees, shared workspaces, serialized commits, semantic integration checks. A conversation research update reports peer-aware shared writers; it does not overturn isolation universally. | Compare conflicts, semantic breakage, ownership clarity, stale writes, integration cost, and recovery. |
| H12 | Graph-based representation of definitions, dependencies, rules and records, with graph distance as a nearness measure, may improve agent retrieval of related context. Origin: Jon's clarification of Q16 (2026-12-11) that "how near" referred to graph databasing as a potential approach. | Plain files with index and metadata, embeddings, grep-first, parser-built maps. Failure modes: maintenance burden, stale edges, cost exceeding benefit; inferred edges must not enter the mandatory-rule path. No physical database is selected; logical stores come first. | Matched comparison against simpler structures on fresh-agent localization, accepted outcomes and total token cost; see backstock/research/gap-designs/G3. |

## Added 2026-12-12 (proposed hypotheses, not agreed)
| Id | Hypothesis | Alternatives | Evidence that would test it |
|---|---|---|---|
| H13 | Static organization measures predict how cheaply an agent locates the right place (from the semantic-organization proposal, R-E; not run: "No pilot yet", D-18). | Plain structure without measures; embeddings. | Static measures against fresh-agent localization on the same code. |
| H14 | The naming, grouping and hierarchy conventions N1 to N12 lower tokens-to-locate at equal locate success against the same code with its original layout (from `proposals/naming-placement-and-code-map-2026-12-11.md`; Jon: naming, grouping and hierarchy are "EVERYTHING"). Under H12, a deterministic code map with hop distance is the first arm. | Original layout; map without conventions. | Model-free checks NC1 to NC4 and OS3, OS6; agents in R-E Block 1. Not run. |
| H15 | The route (decomposition, order, delegation, retry) chosen per task as dynamic code beats one fixed workflow, while the fence stays fixed code (from `proposals/dynamic-code-orchestration-2026-12-12.md`; external evidence is indirect and not professional software work [E L-M]). | Single agent loop (O1); fixed pipeline. | See that proposal, sections 3 and 6. Orchestration is under revision. |
| H16 | Routing agent shell commands through an in-process interpreter with portable utilities and a rooted filesystem gives the harness visibility and cross-platform behavior that hooks alone lack (from Jon's turtle idea, candidate only; no evidence gathered). | Hooks only; OS-level permissions; no change. | Which commands agents actually run; how many are built-ins; escape paths through real binaries. Not run: "No pilot yet". |

## Experiment order (provisional, from the package)

The earlier combined notebook proposes comparing a fixed workflow, local typed-graph mutation, and regenerated scripts under matched evidence. Preserve this as a candidate experiment rather than an instruction to stop foundational discussion.

First consult retained evidence and fill consequential source-audit gaps. Then select the smallest experiment that resolves a live decision. Include unsuccessful attempts and zero-acceptance runs in cost reporting. Separate product changes, within-task coordination changes, and cross-task harness changes.

