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
