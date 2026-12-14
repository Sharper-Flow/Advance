# Open questions and next research

**Authoritative basis:** [foundational conversation](../foundation/foundational-conversation-2026-12-10.md), section 8. Nothing here is decided.

# Part A: Foundational open questions
1. What is the minimum viable information schema, and how do rules inherit across harness, project, feature and task scopes? (package: Q01)
2. Which facts must be injected unconditionally, and which retrieved just in time? How do we guarantee mandatory-rule completeness? (Q02)
3. How do we handle contradictory, stale, superseded or unapproved information? (Q04)
4. At what task, checkpoint or merge stage are proposed facts promoted to durable authority, and how is rollback handled? (Q03)
5. How do we enforce protected Intent Contract changes without heavyweight orchestration? (Q07)
6. How do we quantify retrieval recall, missed constraints, downstream correctness, latency and token cost? (related to Q06)
7. When do deterministic logic, small models or larger models give the best reliable performance? (Q06)
8. ~~What is the user's uncompleted second major principle?~~ **Closed 2026-12-11** by Jon's card selection (principles §13): #1 free agent experimentation, #2 semantic organization. (Q19)

**Immediate next step:** examine reliable, minimal just-in-time context and information-promotion boundaries without overengineering.

# Part B: Questions from the governance refinement
Source: [source-notes/decision-governance-refinement-2026-12-10.md](../../backstock/sources/decision-governance-refinement-2026-12-10.md).
- G1. Should established policy be a distinct authority category, or a constraint applied to every decision? (package: Q08)
- G2. Which rules can be deterministically enforced, and which need contextual judgment?
- G3. How should user-approved but revisable choices be represented and escalated?
- G4. What is the minimum schema for authority, durability, enforcement, scope and change control without overengineering? (same as Part A item 1)
- G5. How do conflicting harness-level and project-level policies resolve, and who owns exceptions?

Suggested discussion from that note: test the boundary between immutable intent, revisable user-approved choices, agent-discretionary decisions and executable policy using real scenarios, with the fewest concepts that preserve safety and autonomy.

# Part C: Additional questions from the reconciliation package
From the package's earlier-conversation notes. Q01 to Q04, Q06, Q07, Q08 and Q19 duplicate items above and are kept here only for the package IDs.

| ID | Question | Next useful evidence or decision |
|---|---|---|
| Q01 | **Proposal exists, awaiting Jon:** [minimum-record-schema-and-contract-testability-2026-12-11.md](../proposals/minimum-record-schema-and-contract-testability-2026-12-11.md). What minimum information schema separates authority, durability, enforcement, scope, status, provenance, and change control without overengineering? | Trace the banner, library, CI, and project-constraint examples; preserve qualifications. |
| Q02 | Which constraints must be supplied automatically, and which information can be retrieved on demand? | Define scope applicability, inheritance, exceptions, and completeness checks; compare against semantic retrieval alone. |
| Q03 | When do discoveries become authoritative durable knowledge? | Examine checkpoint, task, merge, and intermediate promotion; identify validation, authorization, invalidation, and rollback conditions. |
| Q04 | How are conflicting, stale, superseded, rejected, or unapproved records handled? | Trace dependencies and ownership across harness, project, feature, and task; define who can approve exceptions. |
| Q05 | How can temporary context expire reliably while durable information remains available? | Compare fresh contexts and bounded tasks; do not assume selective erasure of active model context. |
| Q06 | **Proposed answer awaiting Jon:** [model-slots-and-layered-decision-model-2026-12-11.md](../proposals/model-slots-and-layered-decision-model-2026-12-11.md). When are deterministic logic, a small model, stronger reasoning, or human judgment most effective? | Measure complete correct context and downstream success, including error/rework cost and latency. |
| Q07 | **Security half: proposal in [threat-model-and-enforcement-perimeter-2026-12-11.md](../proposals/threat-model-and-enforcement-perimeter-2026-12-11.md).** How is protected intent enforced while technical changes stay autonomous? | Validate equivalent library replacement and attempted outcome/acceptance changes; test when both documents are edited together. |
| Q08 | Should established policy be its own authority category or a constraint on all decisions? | Apply the independent decision dimensions without forcing each record into one exclusive circle. |
| Q09 | **Proposed answer awaiting Jon:** [grill-me-flow-sufficiency-and-reports-2026-12-11.md](../proposals/grill-me-flow-sufficiency-and-reports-2026-12-11.md) part B (four risk tiers, D-58). What constitutes sufficient architectural agreement before consequential production work? | Calibrate risk, reversibility, dependency, problem shape, and cost of being wrong; preserve the accepted exploration/production distinction. |
| Q10 | How should implementation and validation depend on each other? | Compare test ownership, TDD, Gherkin, properties, independent acceptance, and validation of the requirement itself. |
| Q11 | Which coordination representation and revision scope are justified? | Fixed control flow versus graph edits versus code regeneration versus hybrid; local changes versus full regeneration. |
| Q12 | Which fourteen concerns share mechanisms, and where do responsibilities conflict? | Build cross-criterion scenarios, dependency relationships, and failure cases; avoid fourteen predetermined components. |
| Q13 | How should budgets, stopping, failed verification, and escalating disagreements work? | Named outcomes, bounded recursion/concurrency, retained valid work, and false-completion scenarios. |
| Q14 | **Recovery half: proposal in [crash-recovery-and-safe-concurrency-2026-12-11.md](../proposals/crash-recovery-and-safe-concurrency-2026-12-11.md).** **Security half: proposal in [threat-model-and-enforcement-perimeter-2026-12-11.md](../proposals/threat-model-and-enforcement-perimeter-2026-12-11.md).** What evidence establishes trustworthy recovery and safe concurrency? | Version-bound evidence, ownership, semantic integration, replay, resumability, and capability boundaries. |
| Q15 | Which research claims transfer to professional software engineering? | Full texts, methods, independent replication, production maturity, contradictory evidence, and matched baselines. |
| Q16 | **Candidate measures and validation now proposed** ([semantic-organization-measures-and-pilot-2026-12-11.md](../proposals/semantic-organization-measures-and-pilot-2026-12-11.md); Jon's recalled metric is still unidentified). Which semantic/structural measures predict agent comprehension and maintenance? | Fresh-agent localization and safe changes; identify the user's recalled proximity metric rather than guessing it. Jon's words: "a measurement of how near different definitions of things are". **Clarified 2026-12-11:** Jon said "how near" referred to "graph databasing as a potential" approach, i.e. nearness between definitions in a graph. Treat graph-based storage/retrieval as a candidate hypothesis, not a decision; the agreements say to separate logical stores before assuming physical databases. ("Graph-hop distance" was originally an assistant guess.) Neutral catalogue: round3-D file. |
| Q17 | Does cross-task harness evolution help without forgetting older capabilities? | Regression-gated comparisons distinct from within-task adaptation; protect acceptance and security controls. |
| Q18 | **Proposed answer awaiting Jon:** [model-slots-and-layered-decision-model-2026-12-11.md](../proposals/model-slots-and-layered-decision-model-2026-12-11.md). Which decision model(s) will the harness need, and where? Jev is one candidate only; Jon has no preferred model and knows only that one is needed. | Treat as an open research question. Survey of families and decision types: [backstock/research/gap-research/07-decision-model-options-survey.md](../../backstock/research/gap-research/07-decision-model-options-survey.md). Evidence needed per decision type before choosing. |
| Q19 | **Closed 2026-12-11 (principles §13).** What was the user's unfinished second major principle? | (Earlier note: leave unresolved.) The subsequent knowledge/context discussion must not be assumed to be that missing statement. Clarification 2026-12-11: Jon said semantic architecture means organizing both the plugin/harness structure and the agents' output semantically for fast agentic retrieval (quoted in principles section 3). He did not say whether this is number one, number two, or part of one; the numbering stays open. Transcript passages: [source-notes/principles-inventory-from-transcript-2026-12-11.md](../../backstock/sources/principles-inventory-from-transcript-2026-12-11.md). |
| Q20 | When is Concord comparison appropriate? (Concord = github.com/Sharper-Flow/concord, confirmed by Jon; TurboGoost is intended to replace it.) | After the operating model and evaluation criteria are sufficiently clear; compare before proposing redesign. |
| Q21 | (Jon expected everything to be in the zip. The 18 entries are files ChatGPT referenced by sandbox link that were not in the zip; see the gap inventory.) Which linked original artifacts and shared Project Sources remain unavailable? | Consult the [gap inventory](../../backstock/history/reconciliation-package-2026-12-10/03-reconciliation-2026-12-10/GAPS.csv), retrieve missing originals, compare their bytes/content, and then reconcile any unique material. |

| Q22 | Which base harness should TurboGoost attach to: opencode or omp.sh (or neither)? (A field comparison exists: `backstock/research/base-harness-field-comparison/`.) | Working assumption: omp.sh, not a commitment until implementation must be figured out (Jon, 2026-12-11); avoid omp-specific coupling where possible. Compare extension points for hooks, context injection, permissions and subagents against the agreed context and governance needs. Not researched yet. |

# Brownfield and cold start
No earlier item covered starting on an existing repository. **Proposal awaiting Jon:** [brownfield-and-cold-start-2026-12-11.md](../proposals/brownfield-and-cold-start-2026-12-11.md) (D-62 to D-70 in the tracker).

# Outstanding reconciliation
- The 14 external briefs were reconciled against our agreements in `backstock/research/gap-research/06-briefs-vs-agreements-reconciliation.md`; full-text verification of load-bearing claims (R-G) is not running and is deferred until a claim becomes decision-critical.
- The package lists 18 unrecovered or unverified original files and unverified shared ChatGPT Project Sources (`backstock/history/reconciliation-package-2026-12-10/03-reconciliation-2026-12-10/GAPS.csv`).


# Resolved by approval, 2026-12-11
The following are answered by the approved proposals recorded in principles-and-decisions.md section 9 (mechanisms stay provisional): reserved decisions, agent approvals, unavailable approver, waive and stop, exploratory-code promotion, policy as owner class (G1/Q08), rule strength and versioned records (Q01/G4 partially), promotion stages and approvers (Q03), stale and superseded handling (Q04, partially), protected set (Q07, partially), folder/role/task responsibility. Still open: Q19, which agent output counts for semantic organization, base harness (Q22), decision-model choice (Q18), minimum field list details, graph retrieval (H12), orchestration comparison (Q11), and all validation experiments.


# Resolved by approval, second batch (2026-12-11, principles section 10)
Approved: the sixteen-piece design as working skeleton; the parallel-agents and merging proposal; the Concord keep/not-adopted ranking; running validation experiments on Jon's repositories. Still open: Q19; which agent output is semantically organized (everything or only long-term kept); base harness final choice (Q22, omp.sh assumed); unfinished-but-valid increments on main and increment size; folder manifest ownership and strict vs inferred declarations; end-of-work report format; decision model (Q18); all experiment results.


# Answered 2026-12-11 (message cmsg_01NLY134FkEfRrBkaroxA9bgRQ6sPim9GSkfV11ctyKGbU)
Which agent output is semantically organized: Jon prefers organization by meaning *and also* by long-term versus back-stock research (principles section 10). New open question Q23: how the long-term versus back-stock line is drawn mechanically, and how it relates to promotion stages (task-local, validated candidate, owner-accepted durable) and the derived durability field.


# Proposals drafted 2026-12-11 (round 8, awaiting Jon)
Proposed answers, not agreements, in [../proposals/research-gap-proposals-2026-12-11.md](../proposals/research-gap-proposals-2026-12-11.md): downstream invalidation by clause stamps with early cutoff (B2/J4); in-flight work during Intent amendments (J5); conflict detection for free-text rules via slot keys plus pairwise verification (B3/J10); poisoning defence by structure and origin taint (B4/J11); budgets, stopping and eight named outcomes with owner split (B5/J9); result synthesis owner (B6/J8); verifier-to-architect finding record (B7/J7); isolation as a host responsibility with a self-test (J13); retention and load classes for the tier line (Q23); awareness only on measured overlap (B8). Q23 is now proposed rather than open.

# Part Z: added 2026-12-12 (proposals; each is also a decision in decisions-for-jon.md)
- Where information lives and how structure carries meaning: [structure-as-information](../proposals/structure-as-information-2026-12-11.md), [naming-placement-and-code-map](../proposals/naming-placement-and-code-map-2026-12-11.md). Candidate answer to the physical-store question (D3) and to Q16 (hop distance in the map). Decisions D-101 to D-105.
- Code map: build, wrap or adopt: [code-map-build-wrap-or-adopt](../proposals/code-map-build-wrap-or-adopt-2026-12-12.md). Decisions D-106 to D-109.
- Dynamic orchestration (Jon: "code as orchestration, and it needs to be dynamic af"): [dynamic-code-orchestration](../proposals/dynamic-code-orchestration-2026-12-12.md). Orchestration is under revision. Decisions D-110 to D-113.
- Concord as a base: Jon's statement is recorded (principles §1); whether the kept Concord elements need a rigidity review is covered by D-111 and D-112.
- Found by the forgotten-items audit (`../../backstock/history/superseded-drafts-2026-12-11/forgotten-items-audit-2026-12-12.md`, folded in and archived 2026-12-14), now decisions D-114 to D-127: the meaning of the first principle (his sentence stopped at "but"); his machine's OS; local merges skipping host CI checks; data leaving the machine; how he pays for models; who the tool is for; a pilot trigger; whether a Concord comparison is still wanted; where he sees cards; the definition of "complete"; checkpoint commits, gate reproducibility, R-G and cross-repository work (engineering). Q21 (files expected in the zip): the share recovery found some never existed in the sandbox; Q21's row was not updated and nothing shows Jon was told. Not answered by this file.
- Added 2026-12-13: needs inventory (`../synthesis/needs-inventory.md`; D-128 asks whether it is the checklist), omp capability inventory and Pi package audit (D-115 OS, D-129 prompt writer, D-130 TurboGoost configuration location, D-133 editing alongside agents, D-134 TurboGoost’s own install and tests). Closed by Jon’s words: D-117 (outside providers fine, telemetry off where possible), D-131 (eval first, then a Pi package), D-132 (advisory lean rule).

- Added 2026-12-14: Jon's seven answers (cmsg_01NLY134FkEfRrBkaroxA9bg5Si3hRpBD5ZKRgRtzsVt4z) close D-114, D-115, D-118, D-119, D-133; D-18 stands. Gap-filling note §10 (challenge of assumptions) and §11 (how far "dynamic" goes, D-110) added.
