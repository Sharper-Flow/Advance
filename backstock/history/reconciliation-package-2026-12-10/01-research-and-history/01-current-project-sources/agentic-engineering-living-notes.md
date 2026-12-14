# Agentic Software Engineering — Living Notes

**Updated:** December 8, 2026
**Objective:** Understand the emerging paradigm beyond agentic software factories, establish its operating model, and eventually evaluate Concord against it.
**Scope:** Concord is a comparison reference only; evaluation or redesign is deferred until the end.
**Status:** Target direction selected: **code as orchestration and self-evolving orchestration**. All eight refined taxonomy concerns are mandatory final-solution coverage. D1 accepted; D2 exploratory/production distinction accepted; exact thresholds and implementation mechanisms remain open.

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

---

## 7. Decisions and hypotheses added after the initial resume (December 8, 2026)

### Dependency 2 updated
**Accepted:** Default reasoning responsibility to consider alternatives and refinement; actual prototypes, competing drafts and rewrites scale with expected benefit. Do not prescribe multiple implementations. Exploratory code may challenge architectural decisions. Before consequential production work, agree enough architecture and verify foundational assumptions, scaled to risk and dependency. The exact threshold remains situational; do not interpret this as a full-spec gate.

### New highlighted candidate principles
- **P7 — Deliberate solution exploration and refinement:** optimize validated outcomes, not first-pass completion. Agents may discard drafts or prototypes and compare alternatives; no mandatory second pass. Accepted direction, consolidation with seven invariants remains open.
- **P8 — Dependency-aware, context-aware orchestration:** sequence and group work by decision/task dependencies, context locality, learning value, coordination overhead, and reversibility. Architecture itself can recur incrementally inside the larger work loop. Distinguish decomposition from orchestration. Still provisional; exact checkpoints and thresholds not settled.
- **Nested, composable loops and dynamic capability recruitment:** agreed research direction, not fixed roles. Potential conceptual responsibilities include initiative direction, architectural reasoning, work coordination and bounded execution. Do not freeze the number of tiers. Feedback can move upward before lower loops finish. Preserve decision authority and accountability. Investigate whether loop contracts or other mechanisms offer sufficient structure.

### Current research direction (user requested research before concrete design exercise)
Prioritize the last 3–4 months (Aug/Sept–Dec 8, 2026) of professional software-engineering and research work, trace older markers only to understand what came next. Exclude vibe-coding marketing. Search behaviors and terminology. Include smaller/cheaper models regardless of local/cloud hosting, focus on system design rather than model selection. Use Charcoal's research as curated evidence, cross-check underlying sources. Keep decision models such as Jev as a separate track. Concord comparison remains last.

**Highlighted taxonomy (decision updated below):** recursive decomposition; context isolation; adaptive orchestration; dynamic delegation; evidence-driven replanning; verification and escalation; harness-model interaction; intent preservation. All eight now require an explicit, defensible answer in the final solution. Mechanisms remain open.

**Research companion:** `agentic-engineering-research-notes-2026-12-08.md` contains source ledger, evidence strength, limitations, literature lineage, terminology, Charcoal cross-reference, model efficiency and separate decision-model track. It records the completed first deep-run and additional primary-source checks. No independent reproduction or exhaustive review claimed.

**Current resume point (supersedes previous resume section):** Continue literature synthesis and compare alternative loop/graph/harness mechanisms before deciding architecture or resuming one-dependency-at-a-time calibration. Implementation↔validation dependency remains open, including TDD, Gherkin, test ownership, independent acceptance evidence. No changes to repositories. Keep the conversation notes and research evidence distinct.


---

## 8. HIGHLIGHTED — Selected research and solution direction (December 8, 2026)

**User decision:** Code as orchestration and self-evolving orchestration are exactly the direction to pursue. This is an explicit choice of research and solution direction, not a selection of a finished architecture or endorsement of COS as a complete implementation.

### Code as orchestration — executable workflow representation

**Definition:** Treat orchestration as executable, inspectable code rather than only static workflow configuration or implicit model-directed tool calls. A task-specific program can express agent invocation, ordering, conditional logic, loops, concurrency, information exchange, and dependency checks. The runtime executes the program; models can propose or revise it. A script is a possible representation, not a commitment to a specific language or implementation.

**Why it matters:** It offers the expressiveness of dynamic delegation while making control flow, state transitions, and changes more inspectable. It may help separate reasoning from mechanical execution and let cheaper agents operate within focused scopes.

### Self-evolving orchestration — evidence changes the workflow itself

**Definition:** The system may diagnose problems using execution traces and verified findings, then change the orchestration program, decomposition, agent assignments, or dependencies during the same unfinished task. It should retain valid knowledge rather than restart indiscriminately. A retry inside an unchanged loop is not necessarily self-evolution.

**Distinguish three loops:** product learning (changes requirements or software architecture); intra-task orchestration evolution (changes how current work is organized); cross-task harness improvement (changes the reusable system based on accumulated experience). The latter remains an independent research question, not a required implementation or permission to rewrite safety controls.

**Illustrative mechanism:** initial intent and constraints → executable orchestration → bounded execution/delegation → verification and evidence → diagnose unmet objectives or obsolete assumptions → selectively regenerate orchestration and preserve valid findings → validate the revised program → resume or escalate. This is a conceptual feedback loop, not a mandatory stage sequence.

**Design boundaries to investigate:** constrain executable orchestration to authorized capabilities and resources; preserve human decision authority, immutable or independently controlled safety/acceptance rules, versioned evidence, change diffs, rollback/recovery, and budget/termination policies. Avoid treating agent confidence or a generated verifier as sufficient proof. These are candidate mechanisms, not settled architecture.

### Anchor evidence and limitations

- [Code as Orchestration: Self-Evolving Multi-Agent Collaboration through Executable Scripts (COS)](https://arxiv.org/html/2612.03504), December 2, 2026. Generates a coordination script, executes it, maintains a reviewed fact store, assesses unmet requirements and diagnoses failures from traces, then regenerates coordination for the same task. The reported method caps execution at three rounds (up to two regenerations); it changes orchestration rather than agent roles, tools, or runtime interfaces. With the same DeepSeek-V4.1-Flash backbone as its baselines, the authors report 89.65% on BrowseComp and 53.33% on FrontierScience-Research, exceeding the strongest evaluated baseline by 2.37 and 21.67 percentage points respectively. These are research/scientific reasoning benchmarks, **not proof of effectiveness for professional software engineering**. No cross-task script reuse is demonstrated; additional rounds cost time and model calls. Preprint, not independently replicated here.
- [Goal-Aware Dynamic Multi-Agent Collaboration (GAD)](https://arxiv.org/html/2610.39193), October 29, 2026. An alternative mechanism: grow an execution graph through recursive decomposition, preserve original intent and goal-specific context, validate dependencies in a rule-based controller, and verify node results before reuse. Reported SWE-bench Pro Hard-51 and Terminal-Bench 2.1 experiments are closer to coding; not evidence for unbounded recursion or long-term product discovery. Compare graph mutation against code regeneration instead of assuming they are mutually exclusive.
- [Loop Engineering: Version-Bound, Evidence-Gated Coordination for Production Coding Agents](https://arxiv.org/abs/2611.18571). Candidate contract for controlled loops: trigger, context projection, authority boundary, verifier, stop condition, write-back. Small production case study demonstrates invalidation of stale evidence; no controlled superiority claim. Date discrepancy remains noted in section 8.1 of the research notebook.
- Counterexamples: [BOAD](https://arxiv.org/abs/2512.23631) and [TheBotCompany](https://arxiv.org/html/2603.25928) report configurations or cases where adding subagents or excessive decomposition hurts results. Compare against simpler fixed workflows and single-agent baselines. More evolution, agents, or layers is not automatically better.

## 9. HIGHLIGHTED — Eight mandatory final-solution coverage criteria

**User decision:** Each of the eight concepts in the refined research taxonomy must have a good answer in the final solution. These are required design questions, not eight required subsystems or fixed agent roles. A solution may combine mechanisms, but must explicitly address every concern. The existing five framework dimensions and seven provisional operating invariants remain in force; this list is a complementary solution-coverage checklist.

| # | Required capability / concern | Final-solution question |
|---|---|---|
| 1 | **Recursive decomposition** | How is work recursively divided into meaningful scopes, with dependency-aware stopping, bounded depth/fan-out, and composition without a fixed hierarchy? |
| 2 | **Context isolation** | How does each agent receive the right context without inheriting irrelevant history or losing intent, binding constraints, and verified dependency results? |
| 3 | **Adaptive orchestration** | How are loops, execution order, branching, parallelism, and dependencies represented, inspected, and changed safely at runtime? |
| 4 | **Dynamic delegation** | How are capabilities recruited on demand, given bounded responsibility and authority, and escalated when the task exceeds their ability? |
| 5 | **Evidence-driven replanning** | How do discoveries challenge plans, requirements, software architecture, and orchestration itself, with traceable revisions and invalidation of affected downstream work? |
| 6 | **Verification and escalation** | How are outcomes independently verified, weak assumptions challenged, unproductive loops detected, and consequential decisions escalated to the right authority? |
| 7 | **Harness-model interaction** | Which responsibilities should be implemented by deterministic infrastructure, smaller/cheaper models, stronger reasoning models, or humans; how do we validate quality-adjusted cost? |
| 8 | **Intent preservation** | How are goals, rationale, binding constraints, decisions, and verified findings preserved across delegation, context compaction, replanning, and sessions, with provenance and version control? |

**Status:** All eight accepted as coverage requirements; mechanisms, trade-offs, and validation remain open. For each answer, document the chosen mechanism, alternatives, decision/authority boundaries, failure modes, supporting evidence and limitations, and how it will be validated. Refine the taxonomy as research advances without silently dropping any agreed concern.

## 10. Updated research and resume agenda

- Prioritize COS and self-evolving orchestration; trace source citations, successor work, public implementations and alternative representations (growing graphs, generated scripts, composable loops).
- Cross-map evidence from Charcoal and recent papers to all eight coverage criteria; identify unresolved interactions and contradictions, especially between context isolation and intent preservation.
- Separate product architecture evolution from orchestration evolution and cross-task harness improvement. Investigate how deterministic boundaries coexist with adaptive code.
- Compare against simple baselines and examine smaller-model viability regardless of hosting; keep named-model selection out of scope.
- Preserve SDLC, mutual discovery, risk-scaled architecture commitments, and independent assumption verification. Continue the implementation/validation dependency discussion (TDD, Gherkin, protected tests) when appropriate.
- Keep decision models such as Jev separate until evidence supports integration. Concord comparison remains last.

**Resume here:** Investigate code as orchestration and self-evolving orchestration with the eight required questions as the evaluation lens. No final mechanism, loop count, programming language, or product redesign selected.

## 11. Deep-research pass 1 — 2026-12-08

All eight mandatory criteria now have initial evidence, candidate mechanisms, failure modes, alternatives, and proposed validation tests in research notebook §17. **Status: 0/8 resolved; 8/8 researched in initial pass.** No architecture is selected by this update.

**Highlighted research direction:** distinguish code-generated workflows (Claude Code), growing graphs (GAD), within-task orchestration regeneration (COS), just-in-time harness synthesis (JIT-Agent), and across-task harness improvement (TTHE/HarnessEvolve). They overlap, not a universally established succession. See research notebook §17.1 and source links. COS remains central; do not assume its research benchmarks prove software-engineering effectiveness.

**New working hypothesis:** mutable orchestration needs a stable authority boundary and durable intent/evidence independent of the orchestration program. The program should not be able to weaken its own verification or permissions. This is a hypothesis for calibration, not user-approved architecture.

**Priority risks to investigate:** recursive over-decomposition; context isolation losing intent; stale facts during replanning; circular verification; cheap-model/harness mismatches; inappropriate cross-task generalization; unbounded coordination overhead.

**Resume agenda:** examine competing representations (generated code, dynamic graph, hybrid), test what must remain invariant during adaptation, then assess the eight criteria and experiments one by one. Retain open TDD/Gherkin, SDLC and architecture-in-the-loop questions; decision models separate; Concord evaluation last.

### Research cross-check completion

The additional Exa run completed (60 searches; $0.50 reported cost; iteration-limited). Research notebook §18 adds COS repository, cost/accuracy and paired-regression evidence, and new leads: FRACTAL, EvoSteer, MASH, Harnesses That Improve Themselves, TaReD, HARNESS-SHIFT, COVENANT, persistent recursive worlds, and cross-task evolution. **Important caution:** more evolution can regress previously successful outcomes; verification can incorrectly approve results. Candidate three-plane separation (product architecture, mutable orchestration, trusted runtime) remains a hypothesis awaiting calibration. All eight criteria remain open. Source-code audit and independent reproduction not completed.
