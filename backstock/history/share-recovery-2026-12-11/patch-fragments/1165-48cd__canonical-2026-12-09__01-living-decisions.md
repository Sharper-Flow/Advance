# TurboGoost — Living principles and decisions
Updated: 2026-12-09 | Status: canonical synthesis, not an approved implementation architecture

## Purpose
Develop an evidence-driven, adaptable paradigm for professional agentic software engineering. Engineering is ongoing discovery, design, experimentation, implementation and independent verification—not a fixed software factory.

## Foundational tenets
1. **Mutual discovery:** agents and people may challenge assumptions; consequential claims require validation.
2. **Evidence before invention:** search credible existing research, standards, tools and implementations before building a new mechanism. Reuse where suitable; evaluate evidence separately from conceptual similarity or popularity.
3. **Protected intent, evolving strategy:** distinguish user-approved outcomes and constraints from agent-adjustable technical means.
4. **Bounded autonomy:** allow agents to make validated, in-scope technical substitutions without interrupting the user; escalate changes to approved goals, acceptance, security, privacy, licensing, material cost or other consequential constraints.
5. **Current truth, Git history:** keep governing documents up to date; baseline agreed plans and preserve prior states through Git, not prose changelogs.
6. **Instrumentation over narration:** capture objective tool, code and test evidence in the harness; request agent rationale only for non-observable consequential tradeoffs.
7. **Agent-native semantic architecture:** favor discoverability, cohesion, explicit dependencies, change locality and verifiability for future agents and humans. Do not equate elegance with abstraction count.
8. **Experiment without silently promoting:** exploratory work can challenge architecture, but production changes must satisfy independent acceptance.
9. **Adaptive orchestration as research direction:** investigate code-as-orchestration and self-evolving execution without assuming more agents or deeper loops are inherently better.
10. **Evidence-based source ranking:** prioritize production evidence and controlled SWE experiments; emerging papers remain candidates, not proven reference architectures.

## Authority split — proposed foundational contract
- **Intent Contract (user-governed):** objectives, high-level requirements, acceptance criteria and non-negotiable boundaries. Agents can propose amendments; acceptance requires user approval.
- **Engineering Plan (agent-governed):** architecture, libraries, dependencies, implementation strategy, verification approach and current technical rationale. Agents can update within the Intent Contract.
- **Git:** baseline, snapshots, diffs, attribution and historical recovery. Git alone does not enforce approvals; a trusted acceptance gate must enforce the protected document boundary.

## Scope
Fourteen mandatory concerns remain research coverage, not fourteen prescribed components. No final mechanism is approved. Concord evaluation remains deferred; decision models remain a separate track.
