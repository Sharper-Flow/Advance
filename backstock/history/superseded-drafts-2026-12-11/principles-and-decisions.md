# Principles and decisions

Source: [foundational conversation consolidation, 2026-12-10](2026-12-10-foundational-conversation-consolidated.md), sections 1 to 6. Status labels are copied from that document. This file holds agreements and agreed directions only. Hypotheses are in `architectural-hypotheses.md`, unknowns in `open-questions.md`.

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
