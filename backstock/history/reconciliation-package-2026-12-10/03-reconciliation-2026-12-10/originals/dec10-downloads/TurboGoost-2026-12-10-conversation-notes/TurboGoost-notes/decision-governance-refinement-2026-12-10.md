# TurboGoost — Decision Governance Refinement
Date: 2026-12-10
Status: Working agreement; implementation details provisional

## Placement
Primary: Intent & Governance. Cross-links: Adaptive Engineering; Verification & Learning.
This is a refinement of the three-pillar framework, not a replacement.

## Agreed model
Three interacting decision domains: (1) user judgment over consequential intent, preferences and approvals; (2) evidence-informed agent judgment within authorized boundaries; (3) established constraints and policies, with deterministic automation preferred when feasible.

Do not conflate these domains with categories of work or with immutability. Model decisions on independent dimensions:
- Authority: who can decide or approve?
- Durability: persistent, revisable, or task-specific?
- Enforcement: automated, independently checked, or judgment-based?
- Scope: harness, project, feature, task?
- Change control: who can authorize revisions, and by what process?

## Examples
- Required .NET + Angular stack: project constraint; user-governed change; verify through repository/build checks where possible.
- Library selection: agent-editable within licensing, security, compatibility, and outcome constraints; document current choice in engineering plan.
- CI before merge: established policy; enforce in CI/branch protections, not via agent memory.
- Approved banner design: current user-approved design; not necessarily permanent; agent may propose alternatives but should not unilaterally replace it.

## Related standing principles
- Intent Contract is user-governed; Engineering Plan is agent-editable within boundaries.
- Git versions changes; living documents describe current truth.
- Instrumentation over narration; automated evidence where feasible.
- Evidence-first research; agent-native semantic discoverability; independent verification.

## Unresolved research/design questions
1. Should established policy be a distinct authority category, or a constraint applied to every decision?
2. Which rules can be deterministically enforced versus requiring contextual judgment?
3. How should user-approved but revisable choices be represented and escalated?
4. What is the minimum schema that supports authority, durability, enforcement, scope, and change control without overengineering?
5. How do conflicting harness-level and project-level policies resolve, and who owns exceptions?

## Suggested next discussion
Examine the boundary between immutable intent, revisable user-approved choices, agent-discretionary decisions, and executable policy using real scenarios. Optimize for the fewest concepts that preserve safety and autonomy.

## Source status
Synthesized from the supplied conversation transcript. Not yet reconciled with all missing research notes or synchronized to shared ChatGPT Project Sources.
