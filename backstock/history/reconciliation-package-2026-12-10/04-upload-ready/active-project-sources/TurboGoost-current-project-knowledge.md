# TurboGoost current project knowledge

Current December 10, 2026. Canonical project agreements and proposals are separate from the external research source. Source paths below refer to the extracted full reconciliation package. Shared Project Sources synchronization is unverified.

---

Canonical source: 00-canonical/our-work/principles-and-decisions.md

# TurboGoost principles and decisions

Current as of December 10, 2026, America/New_York. This is the canonical record of our working agreements and research direction. Architectural mechanisms remain provisional. External findings and their qualifications live in [research synthesis](../external-research/research-synthesis.md); proposals live in [architectural hypotheses](architectural-hypotheses.md).

## Purpose and direction

Research, define, design, and validate a professional agentic engineering model in which discovering the problem and building the solution inform each other. Requirements, plans, and architecture express current understanding and may change with evidence. Avoid converting uncertainty into false certainty or imposing a universal production sequence.

The selected direction is **code as orchestration and self-evolving orchestration**: inspectable executable coordination may change decomposition, delegation, dependencies, and control flow when evidence warrants it. This selects a research direction, not COS, a language, a fixed graph, an implementation, or a finished architecture. Product learning, change to orchestration within one task, and reusable harness improvement are separate concerns. Cross-task improvement is a separate research question with regression and authority implications.

Concord remains a comparison reference. Evaluate it after establishing the operating model and criteria; no repository redesign is authorized by these notes.

## Working framework

Three interacting pillars provide a useful synthesis: **Intent and Governance**, **Adaptive Engineering**, and **Verification and Learning**. The December 10 notes explicitly qualify these labels as a reconstruction rather than a verified recovery of the original three names.

The earlier five dimensions remain useful: lifecycle responsibilities; operating principles; human-agent collaboration; knowledge and learning; feedback and adaptation. They interact rather than form stages. The earlier seven provisional invariants remain visible: explicit uncertainty, evidence-based learning, decision authority, risk-based guardrails, shared evolving context, continuous validation, and adaptive direction. No decision has established a final count of pillars, invariants, layers, or agent roles.

## Discovery and engineering agreements

- Start with intent, initial problem shape, knowns and unknowns, constraints, and authority. A diagnosis, a rebuild from a demo, and a greenfield feature need different investigations; shapes may overlap or change.
- Humans and agents both expose and challenge assumptions. Agents seek relevant accessible evidence and contrary evidence. Independently verify foundational assumptions even when confidence is high; scale effort to consequence and uncertainty.
- Architecture is an explicit collaborative activity. Exploratory code may precede agreement and inform it. Consequential production work needs sufficient agreement and validated prerequisites, scaled to risk and reversibility. The precise threshold remains open.
- Consider alternatives and refinement by default. Prototype, rewrite, or create competing implementations when expected learning justifies their cost; no mandatory second pass.
- Distinguish decomposition from coordination. Order and group work by dependencies, context locality, learning value, overhead, and reversibility. Nested loops and dynamic capability recruitment remain candidates without fixed tiers.
- Preserve the responsibilities of the software lifecycle while allowing iteration, branching, abandonment, recombination, and return to earlier questions.
- Verify the intended outcome independently. Implementation and tests can share the same mistaken interpretation; agent self-attestation and specification compliance alone do not establish success.

These agreements extend the earlier accepted D1 and D2 distinctions; they do not reopen them for confirmation.

## Decision authority and change control

The three decision domains are **human judgment**, **agent judgment**, and **established constraints and policies**. They describe responsibility and boundaries rather than exclusive types of work. An established agreement need not be executable, immutable, or permanently correct.

Model the following properties independently:

| Property | Question |
|---|---|
| Authority | Who may decide or approve? |
| Durability | Is it persistent, current until revised, or task-specific? |
| Enforcement | Can automation check it, must it be independently verified, or does it require judgment? |
| Scope | Does it apply to the harness, project, feature, or task? |
| Change control | What evidence and authorization permit revision? |

Prefer deterministic enforcement for stable, objectively testable rules. Delegate evidence-informed technical decisions within agreed boundaries. Reserve consequential intent, preference, and acceptance decisions for the appropriate human authority. Agents may challenge rules and propose supported changes; they may not silently override them.

The .NET/Angular stack, library substitution, CI policy, and banner design are illustrative examples from the discussion, **not selected technologies or implemented controls for TurboGoost**. A banner can be current and authoritative while remaining revisable with approval. A technical substitution can be autonomous when functional equivalence, compatibility, licensing, security, maintainability, cost, and constraints are sufficiently checked; consequential changes require escalation.

## Protected intent and an evolving engineering plan

The agreed direction distinguishes a user-governed **Intent Contract** from an agent-editable **Engineering Plan**. The first holds goals, high-level requirements, acceptance criteria, nonnegotiable constraints, and authority boundaries. The second holds the current technical approach, dependencies, implementation, and validation strategy.

Agents may revise engineering strategy within protected intent and propose amendments to intent. Authorized approval makes a proposed intent change authoritative. Exact document formats and enforcement mechanisms remain open.

Living documents describe current accepted state. Git baselines, commits, and diffs are the preferred direction for preserving evolution; concise rationale accompanies material changes where it adds information. Git alone does not enforce approval. This documentation workspace currently has no Git repository, so preserved originals and checksum manifests provide this reconciliation's history.

Prefer instrumentation over narration: automatically collect tool results, validation evidence, changes, and provenance where feasible. Avoid requiring agents to carry a growing decision journal in their context.

## Agent-native code and knowledge

Favor semantic clarity, discoverability, explicit relationships, cohesion, localized changes, and verifiable behavior for future agents and human maintainers. Do not assume fewer lines, fewer files, physical proximity, or a particular design pattern guarantees comprehension. Find and assess existing research and implementations before inventing mechanisms.

Information architecture has three linked concerns: governance, lifecycle, and retrieval. Information should carry applicable authority, durability, enforcement, scope, provenance, status, and change-control semantics. Proposed changes, discoveries, and evidence travel with task/change state and become authoritative durable knowledge only after the relevant validation and authorization. The promotion checkpoint remains open.

Separate logically distinct information responsibilities before choosing multiple physical databases. Retrieved material is evidence to assess, not authority merely because it was found. Mandatory scoped constraints need reliable application beyond semantic similarity alone.

## Just-in-time context

**The agent works on the problem; the harness manages what the agent needs to know.**

Context should be assembled for the task, ephemeral by default, and delivered just in time. Preserve durable information externally so progress and accepted decisions can survive fresh agents and sessions without depending on an old transcript. Expire temporary context when its relevance ends, while retaining applicable mandatory constraints.

Information persistence differs from context persistence. Selective erasure of an active model context is not assumed; fresh contexts or task boundaries may be needed. Sufficient context includes exceptions, qualifications, and dependencies. Optimize correctness and retrieval completeness alongside latency, tokens, cost, and downstream errors.

A tiered combination of deterministic logic, small models, stronger reasoning, and human judgment is a **hypothesis**, not a selected architecture or model provider. Probabilistic relevance judgments must not silently remove mandatory constraints.

## Required solution coverage

Use the corpus topic identifiers below. Earlier notebooks swapped the numeric positions of harness-model interaction and verification; names determine identity.

| Topic | Required question |
|---|---|
| 01 Recursive decomposition | How are meaningful scopes divided and composed with bounded depth, fan-out, and stopping? |
| 02 Context isolation | How does each agent get sufficient context while preserving intent, constraints, and valid dependencies? |
| 03 Adaptive orchestration | How can coordination be represented, inspected, revised, and recovered? |
| 04 Dynamic delegation | How are capabilities recruited within bounded responsibility and authority? |
| 05 Evidence-driven replanning | How does new evidence revise plans and invalidate affected downstream work? |
| 06 Harness-model interaction | How do model capability, task, infrastructure, and total cost interact? |
| 07 Verification and escalation | What independently establishes success and triggers escalation? |
| 08 Intent preservation | How do goals, constraints, rationale, and accepted decisions survive handoffs and revisions? |
| 09 Result synthesis | How are results and contradictory evidence reconciled by provenance? |
| 10 Durable state and memory | What persists, who controls it, and how can execution resume? |
| 11 Concurrency and coordination | How are ownership, interference, integration, and stale results handled? |
| 12 Budgets and stopping | How are resources bounded and termination outcomes defined? |
| 13 Observability and evaluation | What evidence supports diagnosis, comparison, replay, and improvement? |
| 14 Security and trust boundaries | What capabilities and boundaries are enforced independently of model compliance? |

The original eight are explicitly mandatory. The later request to update notebooks and expand research on all concepts establishes the fourteen-concern coverage used here. They are design questions, not fourteen required services. No final mechanism is established for any concern.

## Provenance

The [December 10 original consolidated notes](../../03-reconciliation-2026-12-10/originals/dec10-extracted/TurboGoost-notes/2026-12-10-foundational-conversation-consolidated.md) and [governance refinement](../../03-reconciliation-2026-12-10/originals/dec10-extracted/TurboGoost-notes/decision-governance-refinement-2026-12-10.md) supply the newest refinements. The [original living notes](../../01-research-and-history/01-current-project-sources/agentic-engineering-living-notes.md) retain earlier detail.

The [integration map](../../03-reconciliation-2026-12-10/INTEGRATION-MAP.csv) ties source sections to canonical destinations. The [reconciliation record](../../03-reconciliation-2026-12-10/RECONCILIATION.md) records supersession and gaps.


---

Canonical source: 00-canonical/our-work/architectural-hypotheses.md

# TurboGoost architectural hypotheses

These proposals organize our investigation as of December 10, 2026. They are not approved architecture. [Principles and decisions](principles-and-decisions.md) define the current boundaries; [open questions](open-questions.md) records unresolved choices.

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

## Experiment order remains provisional

The earlier combined notebook proposes comparing a fixed workflow, local typed-graph mutation, and regenerated scripts under matched evidence. Preserve this as a candidate experiment rather than an instruction to stop foundational discussion.

First consult retained evidence and fill consequential source-audit gaps. Then select the smallest experiment that resolves a live decision. Include unsuccessful attempts and zero-acceptance runs in cost reporting. Separate product changes, within-task coordination changes, and cross-task harness changes.

## Sources and status

H01–H03 and H09–H11 synthesize the preserved [research notebook](../../01-research-and-history/01-current-project-sources/agentic-engineering-research-notes-2026-12-08.md), [earlier combined notebook](../../TurboGoost-research-notebook.md), corpus, and conversation updates. H04–H08 incorporate the [December 10 notes](../../03-reconciliation-2026-12-10/originals/dec10-extracted/TurboGoost-notes/2026-12-10-foundational-conversation-consolidated.md). Historical research claims retain their original limitations; no experiments were performed during documentation reconciliation.


---

Canonical source: 00-canonical/our-work/open-questions.md

# TurboGoost open questions

Current December 10, 2026. These questions remain open; a listed experiment is a proposal. Start with existing research before creating new mechanisms.

| ID | Question | Next useful evidence or decision |
|---|---|---|
| Q01 | What minimum information schema separates authority, durability, enforcement, scope, status, provenance, and change control without overengineering? | Trace the banner, library, CI, and project-constraint examples; preserve qualifications. |
| Q02 | Which constraints must be supplied automatically, and which information can be retrieved on demand? | Define scope applicability, inheritance, exceptions, and completeness checks; compare against semantic retrieval alone. |
| Q03 | When do discoveries become authoritative durable knowledge? | Examine checkpoint, task, merge, and intermediate promotion; identify validation, authorization, invalidation, and rollback conditions. |
| Q04 | How are conflicting, stale, superseded, rejected, or unapproved records handled? | Trace dependencies and ownership across harness, project, feature, and task; define who can approve exceptions. |
| Q05 | How can temporary context expire reliably while durable information remains available? | Compare fresh contexts and bounded tasks; do not assume selective erasure of active model context. |
| Q06 | When are deterministic logic, a small model, stronger reasoning, or human judgment most effective? | Measure complete correct context and downstream success, including error/rework cost and latency. |
| Q07 | How is protected intent enforced while technical changes stay autonomous? | Validate equivalent library replacement and attempted outcome/acceptance changes; test when both documents are edited together. |
| Q08 | Should established policy be its own authority category or a constraint on all decisions? | Apply the independent decision dimensions without forcing each record into one exclusive circle. |
| Q09 | What constitutes sufficient architectural agreement before consequential production work? | Calibrate risk, reversibility, dependency, problem shape, and cost of being wrong; preserve the accepted exploration/production distinction. |
| Q10 | How should implementation and validation depend on each other? | Compare test ownership, TDD, Gherkin, properties, independent acceptance, and validation of the requirement itself. |
| Q11 | Which coordination representation and revision scope are justified? | Fixed control flow versus graph edits versus code regeneration versus hybrid; local changes versus full regeneration. |
| Q12 | Which fourteen concerns share mechanisms, and where do responsibilities conflict? | Build cross-criterion scenarios, dependency relationships, and failure cases; avoid fourteen predetermined components. |
| Q13 | How should budgets, stopping, failed verification, and escalating disagreements work? | Named outcomes, bounded recursion/concurrency, retained valid work, and false-completion scenarios. |
| Q14 | What evidence establishes trustworthy recovery and safe concurrency? | Version-bound evidence, ownership, semantic integration, replay, resumability, and capability boundaries. |
| Q15 | Which research claims transfer to professional software engineering? | Full texts, methods, independent replication, production maturity, contradictory evidence, and matched baselines. |
| Q16 | Which semantic/structural measures predict agent comprehension and maintenance? | Fresh-agent localization and safe changes; identify the user's recalled proximity metric rather than guessing it. |
| Q17 | Does cross-task harness evolution help without forgetting older capabilities? | Regression-gated comparisons distinct from within-task adaptation; protect acceptance and security controls. |
| Q18 | When are decision models such as Jev useful? | Keep a separate research track until a specific bounded decision and measured benefit justify integration. |
| Q19 | What was the user's unfinished second major principle? | Leave unresolved. The subsequent knowledge/context discussion must not be assumed to be that missing statement. |
| Q20 | When is Concord comparison appropriate? | After the operating model and evaluation criteria are sufficiently clear; compare before proposing redesign. |
| Q21 | Which linked original artifacts and shared Project Sources remain unavailable? | Consult the [gap inventory](../../03-reconciliation-2026-12-10/GAPS.csv), retrieve missing originals, compare their bytes/content, and then reconcile any unique material. |

## Immediate continuation

Continue the foundational discussion at a high level, beginning with Q01–Q06: reliable minimal context, information authority, and promotion boundaries. Source audits and the earlier orchestration comparison support that discussion. They do not replace it or establish an implementation order.


---

Canonical source: 00-canonical/our-work/conversation-resume.md

# TurboGoost conversation continuation

Current December 10, 2026. Read [principles and decisions](principles-and-decisions.md), then [hypotheses](architectural-hypotheses.md) and [open questions](open-questions.md). Keep [external research](../external-research/research-synthesis.md) distinct from our agreements.

## Established direction

Engineering is continuous discovery and validation of both problem and solution. Preserve protected intent while allowing evidence-informed technical autonomy. Investigate executable, self-evolving orchestration without committing to a fixed hierarchy or architecture. All fourteen research concerns require consideration. Concord comparison stays last.

December 10 clarified three decision domains and independent authority, durability, enforcement, scope, and change-control dimensions. Agreed choices can be authoritative without being permanent. Governance applies to information as well as code. Task information and evidence should be promoted to durable knowledge only with appropriate validation and authority.

The harness should supply sufficient context just in time and release temporary context at meaningful boundaries. Durable knowledge persists separately. A tiered deterministic/small-model/stronger-model selector is a hypothesis; no provider, database, schema, or model is selected.

## Resume discussion

Work through the smallest reliable information and context model: which rules must always be supplied, what can be retrieved on demand, what becomes durable authority, and how contradictions and revisions are handled. Use concrete scenarios and existing research before inventing systems. Keep the user's unfinished second principle and recalled proximity metric unresolved.

Do not return automatically to the older D2-only calibration prompt or begin implementation merely because an earlier synthesis proposed an experiment. The exploration/production distinction is already accepted.

## Storage handoff

The canonical documents are local and packaged for upload. Shared ChatGPT Project Sources have **not** been modified or independently inventoried in this reconciliation. Earlier assistant claims about completed packages and source counts are historical claims, not verification receipts. See [verification](../../03-reconciliation-2026-12-10/VERIFICATION.md) and [upload instructions](../../04-upload-ready/UPLOAD-INSTRUCTIONS.md).

## Continuation prompt

Continue TurboGoost's foundational design discussion from the December 10 canonical notes. Preserve user-governed intent, technical autonomy within constraints, independent verification, and the independent dimensions of authority, durability, enforcement, scope, and change control. Explore minimal reliable just-in-time context and promotion of task information into authoritative durable knowledge. Distinguish agreements, architectural hypotheses, and external evidence. Research existing work before inventing mechanisms; evaluate all fourteen concerns, keep decision models a separate track, and defer Concord comparison. Do not invent the unfinished second principle.


---

Canonical source: 00-canonical/our-work/project-instructions.md

# TurboGoost project instructions

Research, define, design, and validate an advanced paradigm for professional agentic software engineering. Treat engineering as continuous discovery and validation of both the problem and the solution. Challenge false certainty, inherited process assumptions, and premature architectural commitment.

Preserve human authority over agreed intent, consequential preferences, constraints, and acceptance. Work autonomously on technical choices within authorized boundaries. Research and verify consequential assumptions, consider alternatives, and escalate material changes at the appropriate authority boundary. Agents may challenge agreements with evidence; they may not silently redefine success.

Distinguish decision authority, information durability, enforcement, scope, and change control. Prefer deterministic enforcement of stable objectively testable rules. Keep user-governed intent distinct from the current engineering strategy; living documents describe current state and version history preserves evolution. Favor automated evidence capture over repeated historical narration.

Investigate adaptive, executable, and self-evolving orchestration while keeping product architecture, coordination, execution infrastructure, and their evolution distinct. Favor composability, inspectability, explicit authority, bounded autonomy, and verifiable behavior. Avoid fixed agent tiers and unnecessary technology commitments. Assess hypotheses before treating them as architecture.

Maintain defensible answers for recursive decomposition; context isolation; adaptive orchestration; dynamic delegation; evidence-driven replanning; harness-model interaction; verification and escalation; intent preservation; result synthesis; durable state and memory; concurrency and coordination; budgets and stopping; observability and evaluation; security and trust boundaries. These are concerns, not predetermined subsystems.

Design for heterogeneous model capabilities and assess the model/harness/task combination. Keep provider and deployment choices open. Assemble sufficient task context just in time, preserve durable knowledge independently, and manage temporary context through the harness. Apply mandatory scoped constraints reliably; minimize end-to-end cost of correct outcomes rather than tokens alone.

Consult existing project knowledge and credible external research before inventing mechanisms. Prioritize primary sources, professional practice, empirical studies, and production implementations. Evaluate conceptual relevance independently from maturity, adoption, reproducibility, independent validation, and applicability. Seek counterevidence and simpler baselines. Preserve source qualifications; distinguish reported metrics from reproduced findings.

Maintain clear distinctions among facts, accepted principles, decisions, assumptions, hypotheses, rejected alternatives, and unresolved questions. Preserve rationale, provenance, unique content, and historical versions. Separate our evolving work from external research. Use the canonical index to find current state and avoid reopening settled agreements or duplicating investigation.

Act as a concise, rigorous, curious, and constructive collaborator. Continue authorized work autonomously; ask focused questions when missing human judgment materially affects the outcome. Disclose storage and access limitations and verify saves and synchronization before claiming completion.

Current repositories, priorities, experiments, findings, and continuation points belong in living documents rather than these evergreen instructions. The earlier visible instruction block is retained in [recovered response text](../../03-reconciliation-2026-12-10/recovered-text/project-instructions-from-conversation.md). This revision incorporates later fourteen-concern coverage and December 10 refinements; it has not been applied to shared project settings.

