# TurboGoost — Foundational discussion addendum
Date: 2026-12-09
Status: Conversation synthesis; not a finalized implementation design.

## Agreed direction
- Software engineering is iterative discovery and validation, not a fixed factory pipeline.
- Agents may experiment, research, and adapt technical strategy within agreed constraints.
- Distinguish authority to discover and propose from authority to change user-approved intent.
- Use two separate version-controlled current-state documents:
  1. **Intent Contract** (user-governed): goals, high-level requirements, acceptance criteria, non-negotiable constraints. Changes require explicit user approval.
  2. **Engineering Plan** (agent-governed): current architecture, technical choices, dependencies, implementation and verification strategy. Agents may revise it within the Intent Contract.
- Capture an agreed baseline in Git. Maintain current truth in documents; use Git commits/diffs for history rather than a running prose history.
- Git history alone is not approval enforcement. A trusted gate must prevent unauthorized Intent Contract changes.
- Technical substitutions may proceed autonomously when requirements, security, licensing, compatibility, cost and risk boundaries remain satisfied. Record consequential rationale succinctly.
- Prefer instrumentation over narration: harness captures observable changes and test evidence; avoid bloating agent context with repeated decision histories.
- Optimize code and harness for **agent-native semantic navigability**: cohesion, discoverable symbols, explicit dependencies, change locality, and verifiable behavior, without sacrificing human maintainability.
- **Evidence-first engineering:** search existing research, implementations and standards before reinventing; reuse or adapt when warranted; assess source credibility separately from conceptual relevance.

## Research connections (not yet validated design rules)
- Context isolation and durable external state support scoped agent work.
- Harness-model interaction suggests evaluation should include model × harness × task.
- Intent traceability and independent verification support authority boundaries.
- Potential metrics: cohesion, coupling, graph-hop distance, navigation success, change locality, cost per accepted change. No single metric selected.

## Open questions
- What exact events require an Engineering Plan checkpoint or rationale?
- How will protected Intent Contract edits be enforced in worktrees and merges?
- How should approved intent amendments propagate to active branches and agents?
- What research best validates semantic navigability and proximity metrics?
- How should experimentation be bounded and promoted into production-intended changes?

## Knowledge management
This is a dated addendum for reconciliation into canonical living decisions, research notebook, evidence ledger, architectural hypotheses, and open questions. It does not replace those documents. No Project Sources registration is implied.
