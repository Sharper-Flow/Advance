# TurboGoost — Foundational Conversation Consolidation
Date: 2026-12-10
Status: Conversation-derived working agreements and hypotheses. External research reconciliation outstanding.

## 1. Foundational framework (working)
Three interacting pillars: **Intent & Governance** (objectives, authority, constraints); **Adaptive Engineering** (evidence-first research, experimentation, autonomous implementation and replanning); **Verification & Learning** (independent checks, evidence, feedback). These labels are a useful reconstruction, not independently verified as the original historical three-pillar naming.

## 2. Decision governance — agreed
Three decision domains: **human judgment**, **agent judgment**, and **established constraints/policies**. These are responsibility boundaries, not exclusive work types. Distinguish authority, durability, enforcement, scope, and change control. A current user-approved banner design can be revisable but still require user approval to change; required .NET/Angular may be project constraints; libraries may be autonomously substituted if validated; mandatory CI should be enforced automatically. Stable, objectively testable rules should migrate toward deterministic enforcement, but not all agreements are executable. Agents may question rules with evidence but cannot silently override them.

## 3. Intent contract and engineering plan — agreed direction
User-governed Intent Contract holds goals, high-level requirements, acceptance criteria, nonnegotiable constraints and authority boundaries. Agent-governed Engineering Plan holds current architecture, dependencies, implementation and validation approach. Agents can revise the latter within the former. User-approved changes are required to alter protected intent. Git baseline at plan agreement, then commits/diffs preserve evolution; living documents contain current truth, not historical prose. Git alone does not enforce approval; repository or harness protections are needed. Record concise rationale for material changes, ideally in change metadata or commits.

## 4. Autonomy, evidence and architecture — agreed direction
Agents research existing knowledge, documentation, standards and implementations before reinventing. They can experiment and choose equivalent technical alternatives within constraints after checking functionality, compatibility, license, security, maintainability and consequential tradeoffs. Escalate material changes in outcome, cost, risk or user-approved choices. Independent verification rather than agent self-attestation. Instrumentation over narration: capture Git diffs, tool results, tests and provenance automatically, avoiding context-heavy decision journals. Optimize architecture for future agent semantic discoverability, explicit dependencies, cohesion, change locality, and safe modification; do not assume line count or physical proximity alone predicts navigability. Validate such claims against research.

## 5. Agent-native information architecture — newly clarified
Information governance: every record has authority, durability, enforcement, scope, provenance, status and change-control semantics as appropriate. Information lifecycle: discoveries, proposals, decisions and evidence travel with task/change state; reconcile and promote accepted authoritative outcomes into durable storage at appropriate checkpoints. Retrieval: assemble sufficient task-relevant context without flooding agents. Mandatory constraints must be applied reliably/deterministically by scope, not entrusted solely to semantic search. Separate logically distinct stores before assuming multiple physical databases. Optimize total correctness, retrieval completeness, latency, tokens, and downstream task outcomes.

## 6. Just-in-time context — agreed north star
**Agent works on the problem; harness manages what the agent needs to know.** Context should be ephemeral by default, durable information stored externally, and task context delivered just in time. Automatically load task-specific instructions/evidence and release irrelevant context at boundaries; preserve progress and accepted decisions independently so fresh agents can resume without old transcripts. Existing model context cannot necessarily be selectively erased; fresh contexts/task boundaries may be necessary. Smallest context is not always sufficient; do not compress away exceptions, qualifiers or required dependencies. Avoid making agents manually decide which old transcript segments to keep.

## 7. Tiered context orchestration — hypothesis, not fixed architecture
Prefer deterministic routing/filtering/permissions/expiry when fully specified; consider small, fast models for relevance and semantic routing; escalate ambiguous or consequential cases to more capable reasoning or user authority. Remain model-agnostic; consider tools, subagents and programmatic methods. Probabilistic selection must not silently omit mandatory constraints. Evaluate end-to-end cost of *correct* context, not just raw token count. Whether a separate small model is useful is unvalidated.

## 8. Open questions / next research
- What is the minimum viable information schema and how do rules inherit across harness/project/feature/task scopes?
- Which facts must be injected unconditionally, and which retrieved just in time? How to guarantee mandatory-rule completeness?
- How to handle contradictory, stale, superseded or unapproved information?
- At what task/checkpoint/merge stage are proposed facts promoted to durable authority, and how is rollback handled?
- How to enforce protected Intent Contract changes without heavyweight orchestration?
- How to quantify retrieval recall, missed constraints, downstream correctness, latency and token cost?
- When do deterministic logic, small models or larger models yield the best reliable performance?
- What is the user's uncompleted second major principle? Do not invent it.

## 9. Documentation and evidence boundaries
Maintain distinct canonical **our-work/principles-and-decisions**, **our-work/architectural-hypotheses**, **our-work/open-questions**, and **external-research/evidence**. Research briefs are sources, not automatically accepted decisions. This document consolidates the accessible transcript; it does not claim that all prior project conversations or missing research notebooks have been reconciled.

## 10. Resume prompt
Continue TurboGoost foundational design at a high level. Respect agreed intent-vs-engineering governance, the three decision domains and independent authority/durability/enforcement/scope/change-control dimensions, agent-native information architecture, just-in-time ephemeral context and tiered orchestration hypothesis. Distinguish agreements from hypotheses and external evidence. Research existing work before inventing, and keep our evolving notes separate from external research. Next: examine reliable, minimal just-in-time context and information promotion boundaries without overengineering.
