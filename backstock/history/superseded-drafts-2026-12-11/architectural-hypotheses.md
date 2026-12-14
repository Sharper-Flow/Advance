# Architectural hypotheses

Source: [foundational conversation consolidation](2026-12-10-foundational-conversation-consolidated.md), section 7. These are **hypotheses, not fixed architecture**. None is validated.

## Tiered context orchestration
- Prefer deterministic routing, filtering, permissions and expiry when they can be fully specified.
- Consider small, fast models for relevance and semantic routing.
- Escalate ambiguous or consequential cases to more capable reasoning or to user authority.
- Stay model-agnostic; consider tools, subagents and programmatic methods.
- Probabilistic selection must not silently omit mandatory constraints (this constraint is agreed, see principles).
- Evaluate end-to-end cost of *correct* context, not just raw token count.
- **Unvalidated:** whether a separate small model is useful at all.

Related external evidence to check against (sources, not decisions): `external-research/evidence/topics/02-context-isolation.md`, `06-harness-model-interaction.md`, `08-intent-preservation.md`, `10-durable-state-and-memory.md`.
