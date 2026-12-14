# Agentic Software Engineering — Living Notes

**Updated:** December 8, 2026
**Objective:** Understand the emerging paradigm beyond agentic software factories, establish its operating model, and eventually evaluate Concord against it.
**Scope:** Concord is a comparison reference only; evaluation or redesign is deferred until the end.
**Status:** Dependency 1 accepted; Dependency 2's exploratory/production distinction accepted. Exact production architecture threshold remains open.

## 1. Highlighted priorities

- **P1 — Avoid premature certainty.** Requirements, specifications, and plans represent current understanding, not necessarily truth. Engineering is a means of discovery. A complete-looking specification can conceal incomplete understanding.
- **P2 — Govern decisions, not execution sequences.** Standardize how decisions are made and evidence is handled without imposing a universal activity sequence. Permit dynamic workflows, parallel work, and loopbacks.
- **P3 — Preserve the SDLC and rigorous intake.** Lifecycle responsibilities remain mission-critical, especially intent, problem framing, context, and boundaries. Distinguish lifecycle responsibilities from adaptive execution.
- **P4 — Establish seven operating invariants.** See section 3. Candidates are provisional and should be tested for completeness and overlap.
- **P5 — Mutual discovery and reciprocal assumption testing.** Neither participant knows what they don't know. Humans contribute tacit knowledge, intent, intuition, preferences, and creativity; agents contribute investigation, synthesis, alternative interpretations, and challenge. Both expose and challenge assumptions. This occurs initially and continuously, proportionate to the problem (accepted).
- **P6 — Active context acquisition and assumption-driven verification.** Agents actively seek accessible evidence rather than treating initial user input or model knowledge as complete. Verify decision-relevant assumptions, seek disconfirming evidence, and independently verify foundational assumptions even when highly confident (accepted). Investigation depth scales with uncertainty and consequence. Consequence overrides confidence.

## 2. Five framework dimensions

| Dimension | Purpose |
|---|---|
| SDLC | Lifecycle responsibilities and direction |
| Operating principles | Consistent rules governing all work |
| Human-agent collaboration | Complementary reasoning, contribution, and decision-making |
| Knowledge and learning | Accumulating and preserving understanding |
| Feedback and adaptation | Using evidence to redirect work |

All five are agreed subjects for investigation, not finalized designs. The principles govern all dimensions; the dimensions interact and feed back into one another, not a fixed sequence. Cross-cutting concern: coordination complexity, conflicting discoveries, duplicated work, and integration of parallel efforts.

## 3. Seven operating invariants (highlighted, provisional)

1. **Explicit uncertainty:** Distinguish facts, assumptions, hypotheses, and unknowns.
2. **Evidence-based learning:** Preserve observations, experiments, findings, decisions, and why conclusions change.
3. **Decision authority:** Establish what agents can decide versus what requires human judgment.
4. **Risk-based guardrails:** Constrain consequential or irreversible actions without unnecessarily restricting exploration.
5. **Shared evolving context:** Maintain coherent, current understanding of intent, problem, constraints, and decisions.
6. **Continuous validation:** Challenge assumptions and test whether solutions address the actual problem, not merely the specification.
7. **Adaptive direction:** Permit iteration, branching, abandonment, combination, and replanning.

Potential missing principle: determine which question is worth answering next. Test overlap between principles 1 and 5, 2 and 6, and whether 7 is a consequence of others. No consolidation decided.

## 4. Dependency-mapping exercise

Distinguish **hard prerequisites** (needed for safety or meaningful action), **soft prerequisites** (enough understanding to act, not completeness), and **feedback dependencies** (new evidence can reopen earlier understanding). Dependencies are local to actions and commitments, not permanent stage ordering.

Calibration method agreed: for each dependency, propose a minimum prerequisite and rationale; ask Jon one calibration question; accept, adjust, or investigate before advancing. Challenge inherited process habits and avoid recreating a factory under another name.

### D1 — Intake / problem framing → exploration (accepted)

Minimum initial framing: intent, initial context and problem shape, knowns/unknowns, constraints and authority. The initial model remains revisable. Different problem shapes need different approaches:

| Shape | Typical primary uncertainty |
|---|---|
| Rebuild from demo / proof of concept | How to reproduce the intended behavior and experience reliably |
| Greenfield product | What should exist and why; core features and functionality |
| Database performance / optimization | Root cause and effective remedy |

Problem shapes can overlap or evolve; avoid rigid categorization. Initial user input is not exhaustive. Agent actively elicits tacit knowledge and investigates existing systems, documentation, and other accessible sources. Both participants challenge assumptions; mutual discovery is explicit initially and ongoing, proportionate to the problem.

**Verification rule (accepted):** Ask whether a consequential assumption could be wrong and what depends on it. If yes, seek relevant and disconfirming evidence. Check foundational assumptions independently even when confident. Reuse established evidence unless stale or contradicted; avoid unnecessary checking of inconsequential statements. Verify source authority and applicability; retrieval is not proof. Applies to all lifecycle concerns.

### D2 — Architecture / design → implementation (accepted distinction; details open)

Preserve explicit collaborative architectural reasoning, documentation/specification, challenge, and review. Consider hosting/platform requirements (e.g. Azure), languages, technical constraints, architecture alternatives and trade-offs. Do not require a frozen architecture before all coding.

| Level | Purpose | Commitment |
|---|---|---|
| Architectural exploration | Investigate constraints, alternatives, technologies | Low |
| Architectural decision | Establish coherent technical direction and challenge it together | Moderate |
| Production-intended implementation | Build against sufficiently validated architecture | Higher |

**Accepted:** Distinguish exploratory code from production-intended code. Exploratory implementation can inform architecture without prior architectural agreement; consequential production implementation requires sufficient explicit architectural agreement, scaled to consequence. Architecture remains revisable. Candidate decision records capture rationale, assumptions, alternatives, and reconsideration conditions.

**Open calibration:** What exactly constitutes sufficient architectural agreement before production-intended implementation? How should the threshold vary with risk, reversibility, and problem shape?

## 5. Open agenda / circle back

1. Continue dependency mapping: finalize D2's threshold; examine implementation, validation, integration, release, operation, and feedback dependencies. These are proposed topics, not agreed stages.
2. Map the SDLC across all five dimensions; identify stable responsibilities versus adaptive activities and genuine prerequisites versus inherited process habits.
3. Refine the seven invariants; identify missing or redundant elements and how to select the next worthwhile question.
4. Develop the human-agent collaboration, learning/knowledge, and feedback/adaptation models; resolve cross-cutting coordination issues.
5. Investigate methodologies, tools, and practical examples of the emerging paradigm; avoid assuming additional process is inherently beneficial.
6. Revisit Rob West's article and linked sources; map actual author-stated anti-patterns and alternatives separately from our interpretations. Earlier discussion characterized premature false certainty as central, but primary-source details have not been independently verified in this notes compilation.
7. **Last:** Compare the established paradigm against Concord's architecture, evidence gates, work contracts, and agent roles; then decide whether changes are warranted. No redesign decision yet.

## 6. Reference points

- Rob West, *The Agentic Software Factory Is the Wrong Metaphor*. Article URL previously identified in conversation: https://robwest.info/articles/the-agentic-software-factory-is-the-wrong-metaphor/ (not reverified for this compilation).
- Concord: https://github.com/Sharper-Flow/concord — README retrieved earlier in the conversation describes a local coordination engine for AI coding agents, evidence-gated state machine, work contracts, typed workflow plans, review/verification evidence, specialized helpers, and adaptable plans. Source: https://github.com/Sharper-Flow/concord/blob/main/README.md. No source-code audit or architecture redesign completed.

## Resume here

Dependency 2: calibrate the minimum architectural agreement required before production-intended implementation. The distinction between exploratory and production-intended code is already accepted; do not ask Jon to reconfirm it. Continue one dependency at a time, with one calibration question each. Keep Concord deferred until the end.

These notes consolidate the conversation, not a verified literature review. No external storage or cross-chat memory was used to save this file.
