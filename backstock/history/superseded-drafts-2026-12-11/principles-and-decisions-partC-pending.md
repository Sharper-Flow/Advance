# Principles and decisions

**Authoritative basis:** [foundational conversation consolidation, 2026-12-10](2026-12-10-foundational-conversation-consolidated.md), sections 1 to 6, with status labels copied from it. Part A is that document's agreements. Part B adds the governance refinement. Part C lists earlier-conversation items that the foundational document does not contain and that Jon has not re-confirmed. Hypotheses are in `architectural-hypotheses.md`, unknowns in `open-questions.md`.

# Part A: Agreed in the foundational document

## Foundational framework (working, not verified)
Three interacting pillars:
- **Intent & Governance**: objectives, authority, constraints.
- **Adaptive Engineering**: evidence-first research, experimentation, autonomous implementation and replanning.
- **Verification & Learning**: independent checks, evidence, feedback.

These labels are a useful reconstruction, not independently verified as the original three-pillar naming. The user's second major principle is incomplete and is deliberately not filled in (see open questions).

## Decision governance (agreed)
- Three decision domains: **human judgment**, **agent judgment**, and **established constraints/policies**. They are responsibility boundaries, not exclusive work types.
- Distinguish authority, durability, enforcement, scope and change control.
- Examples: a user-approved banner design can be revisable but still need user approval to change; required .NET/Angular may be project constraints; libraries may be swapped autonomously if validated; mandatory CI should be enforced automatically.
- Stable, objectively testable rules should migrate toward deterministic enforcement, but not all agreements are executable.
- Agents may question rules with evidence but cannot silently override them.

## Intent contract and engineering plan (agreed direction)
- **Intent Contract** (user-governed): goals, high-level requirements, acceptance criteria, nonnegotiable constraints, authority boundaries.
- **Engineering Plan** (agent-governed): current architecture, dependencies, implementation and validation approach. Agents may revise it within the Intent Contract.
- Altering protected intent requires user approval.
- Git baseline at plan agreement, then commits and diffs preserve evolution. Living documents hold current truth, not historical prose.
- Git alone does not enforce approval; repository or harness protections are needed.
- Record concise rationale for material changes, ideally in change metadata or commits.

## Autonomy, evidence and architecture (agreed direction)
- Agents research existing knowledge, documentation, standards and implementations before reinventing.
- Agents may experiment and choose equivalent technical alternatives within constraints after checking functionality, compatibility, license, security, maintainability and consequential tradeoffs.
- Escalate material changes in outcome, cost, risk or user-approved choices.
- Independent verification, not agent self-attestation.
- Instrumentation over narration: capture Git diffs, tool results, tests and provenance automatically; avoid context-heavy decision journals.
- Optimize architecture for future agent discoverability, explicit dependencies, cohesion, change locality and safe modification. Do not assume line count or physical proximity predicts navigability; validate such claims against research.

## Agent-native information architecture (newly clarified)
- Every record has authority, durability, enforcement, scope, provenance, status and change-control semantics as appropriate.
- Lifecycle: discoveries, proposals, decisions and evidence travel with task/change state; accepted authoritative outcomes are reconciled and promoted to durable storage at appropriate checkpoints.
- Retrieval assembles sufficient task-relevant context without flooding agents.
- Mandatory constraints are applied reliably and deterministically by scope, not left to semantic search alone.
- Separate logically distinct stores before assuming multiple physical databases.
- Optimize total correctness, retrieval completeness, latency, tokens and downstream task outcomes.

## Just-in-time context (agreed north star)
**The agent works on the problem; the harness manages what the agent needs to know.**
- Context is ephemeral by default, durable information is stored externally, and task context is delivered just in time.
- Load task-specific instructions and evidence automatically; release irrelevant context at boundaries.
- Preserve progress and accepted decisions independently so fresh agents can resume without old transcripts.
- Existing model context cannot necessarily be selectively erased; fresh contexts or task boundaries may be needed.
- Smallest context is not always sufficient; do not compress away exceptions, qualifiers or required dependencies.
- Do not make agents manually decide which old transcript segments to keep.

# Part B: Decision governance refinement
Source: [decision-governance-refinement-2026-12-10.md](source-notes/decision-governance-refinement-2026-12-10.md), same date, status "working agreement; implementation details provisional". It refines the foundational document's decision-governance section and does not contradict it.

- Placement: primary under Intent & Governance, cross-linked to Adaptive Engineering and Verification & Learning. A refinement of the three pillars, not a replacement.
- The three decision domains are (1) user judgment over consequential intent, preferences and approvals, (2) evidence-informed agent judgment within authorized boundaries, (3) established constraints and policies, with deterministic automation preferred when feasible. Do not conflate them with categories of work or with immutability.
- The five independent dimensions are authority (who can decide or approve), durability (persistent, revisable or task-specific), enforcement (automated, independently checked or judgment-based), scope (harness, project, feature, task) and change control (who authorizes revisions and by what process).
- Examples, not selected technologies or implemented controls: required .NET + Angular as a user-governed project constraint; library selection as agent-editable within licensing, security, compatibility and outcome constraints; CI before merge enforced by CI and branch protection, not agent memory; an approved banner design that is current but not necessarily permanent, which agents may propose alternatives to but not replace unilaterally.
- Standing principles restated: Intent Contract is user-governed and the Engineering Plan agent-editable within boundaries; Git versions changes and living documents describe current truth; instrumentation over narration; evidence-first research; agent-native discoverability; independent verification.
- Its five unresolved questions are carried into `open-questions.md`.


# Part C: Carried from earlier conversations, pending Jon's confirmation
These come from the reconciliation package's notes of earlier conversations. The foundational document does not contain them, so they are **not** treated as agreements here. The package presents them as agreed. Please confirm, edit or drop each.

1. **Purpose.** Research, define, design and validate a professional agentic engineering model in which discovering the problem and building the solution inform each other.
2. **Research direction: code as orchestration and self-evolving orchestration.** Inspectable executable coordination may change decomposition, delegation and control flow when evidence warrants it. The package says this selects a direction, not a language or architecture. The foundational document treats orchestration architecture as hypothesis only, so this sits as a candidate direction and also appears as H01 in the hypotheses file.
3. **Discovery and engineering agreements** (earlier accepted D1 and D2): start from intent, problem shape, knowns and unknowns, constraints and authority; humans and agents both challenge assumptions; architecture is collaborative, and exploratory code may precede agreement; consider alternatives; distinguish decomposition from coordination; independently verify the intended outcome.
4. **Fourteen concerns** as required coverage, treated as design questions and not as fourteen services: recursive decomposition, context isolation, adaptive orchestration, dynamic delegation, evidence-driven replanning, harness-model interaction, verification and escalation, intent preservation, result synthesis, durable state and memory, concurrency and coordination, budgets and stopping, observability and evaluation, security and trust boundaries. The original eight were explicitly mandatory, and the expansion to fourteen followed a later request.
5. **Concord** is a comparison reference to evaluate only after the operating model and criteria are set. No repository redesign is authorized.
6. **Earlier frameworks** (five dimensions, seven provisional invariants, three architectural planes) remain visible as candidates, with no final counts or topology decided.
