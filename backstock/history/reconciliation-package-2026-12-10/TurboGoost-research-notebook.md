# TurboGoost research notebook

## The question we are trying to answer

How should people and coding agents make engineering decisions together when the work itself changes their understanding of the problem? A useful operating model must let a discovery redirect the work and still let someone establish what was intended, who authorized a change, and whether it helped.

Rob West supplied the starting point. He describes software development as design work and warns that a factory metaphor rewards throughput and uniformity. TurboGoost takes the next step as a research question. If an agent can revise its own workflow, which decisions should it be able to change, and what evidence should justify each change? [West’s original article](https://robwest.info/articles/the-agentic-software-factory-is-the-wrong-metaphor/)

**Current position.** Explore executable, revisable orchestration. Preserve human authority over intent and consequential tradeoffs. All eight criteria below require defensible answers. The project has selected a direction for investigation and has yet to select a final architecture. Concord comparison comes last.

## What we have decided

| Decision | Practical consequence | Still open |
|---|---|---|
| Start exploration with intent, problem shape, constraints, authority, and explicit unknowns. | A slow database query calls for a reproducible observation. A greenfield feature may first need an example of the outcome the user values. | How much discovery is worthwhile before the next reversible step? |
| Humans and agents both challenge assumptions. Verify foundational assumptions independently, with effort proportional to consequence. | A product owner can clarify what matters. An agent can find contrary evidence in the existing system. Either can reopen the question. | How should disagreement and stale evidence be recorded and resolved? |
| Exploratory code may precede architectural agreement. Consequential production work requires enough explicit agreement to proceed. | A disposable spike can expose an invalid platform assumption. A change to a shared data contract calls for agreement with its owner. | What minimum agreement is sufficient for each level of exposure and reversibility? |
| Consider alternatives and refinement. Choose whether to prototype based on expected learning. | Record what uncertainty a second implementation would resolve before spending the effort. | Which signals justify another attempt, escalation, or stopping? |
| Preserve lifecycle responsibilities as execution changes. | Intake, architecture, implementation, verification, release, and operational feedback can recur at different scopes. | How do responsibilities and evidence transfer when branches split or rejoin? |

The five dimensions to retain are lifecycle responsibilities, operating principles, human–agent collaboration, knowledge and learning, and feedback and adaptation. Seven proposed invariants run through them: explicit uncertainty, evidence-based learning, decision authority, risk-based guardrails, shared evolving context, continuous validation, and adaptive direction. Their overlap and completeness remain open. In particular, they do not yet tell a team which question is most valuable to answer next.

## How the research fits together

Consider a team asked to reduce the time a customer waits for a search result. A worker finds an expensive database query. That discovery warrants a reversible experiment. It also raises a product question if the proposed fix trades freshness for speed. The worker can measure query performance, the coordinator can revise the investigation, and the product owner can decide whether stale results are acceptable. A passing timing test answers only the first question. This illustrative case gives the eight research criteria a common decision to explain.

| Required criterion | Decision in the example | What would expose a weak design? |
|---|---|---|
| Recursive decomposition | Split diagnosis, measurement, and product clarification when each can return usable evidence. | More subtasks increase integration cost without clarifying the cause. |
| Context isolation | Give the investigator the relevant traces, workload, freshness constraint, and a way to retrieve missing context. | A locally correct fix silently violates freshness. |
| Adaptive orchestration | Change the work after the trace identifies a different bottleneck. | The change drops a dependent check or costs more than restarting. |
| Dynamic delegation | Recruit a database specialist when its contribution can be checked and justifies coordination. | A single worker with the same tools reaches the same result more cheaply. |
| Evidence-driven replanning | Record the observation, the hypothesis it contradicts, and which pending work depends on that hypothesis. | The team repeats the same plan after contrary measurements or abandons unaffected work. |
| Verification and escalation | Reproduce the measurement independently and refer the freshness tradeoff to its owner. | An author-written test passes for a change the customer would reject. |
| Harness–model interaction | Compare a smaller model on bounded trace analysis with a stronger model under the same tools and checks. | Lower token cost is lost to retries, reviews, or escaped defects. |
| Intent preservation | Carry the original user outcome, unresolved freshness question, and eventual decision through every handoff. | The final report claims success from database timing alone. |

The six supporting studies address what happens between those decisions. **Result synthesis** must reconcile measurements and surface disagreement. **Durable state** must retain the evidence, decision, and artifact version needed to resume. **Concurrency** must detect two branches acting on incompatible assumptions. **Budgets and stopping** must make the remaining investigation worth its cost. **Observability and evaluation** must connect the final outcome to the decisions that produced it. **Security and trust boundaries** must keep evidence supplied by a worker from granting that worker new authority. Each study is included in the source collection below.

## Which parts of the workflow may change?

The research currently distinguishes three responsibilities. The **product** carries user intent, constraints, artifacts, and acceptance evidence. The **orchestration program** chooses scopes, dependencies, delegation, retries, and ordering. The **trusted runtime** enforces permissions, budgets, checkpoints, approvals, and rollback. These are candidate boundaries. They can exist inside one system.

Executable orchestration has a concrete precedent. COS represents agent calls, information exchange, and control flow in a task-specific script that a runtime executes. That establishes a mechanism worth comparing. It leaves open whether rewriting a script improves accepted software changes once verification and recovery costs are included. A revision during one task and a harness change inherited by future tasks have different consequences. The latter calls for a separate comparison across tasks before promotion. [COS paper](https://arxiv.org/abs/2612.03504)

| Alternative | What can change after a discovery? | Most informative failure to measure |
|---|---|---|
| Fixed workflow | Workers revise their answer within the prescribed coordination structure. | An invalidated dependency forces repeated work or a human restart. |
| Local edit to a typed task graph | A coordinator changes affected nodes or edges subject to runtime checks. | The graph cannot express the necessary revision, or it keeps dependent results that became stale. |
| Regenerated executable script | A revised program expresses new control flow across the remaining task. | Regeneration loses a constraint, discards valid work, or introduces an unrelated regression. |

Production experience in the collected notes motivates comparing environment design, feedback, and recovery. Research prototypes illustrate candidate mechanisms. Their reported results describe their tasks, models, and evaluators. Charcoal remains a source of leads to check against underlying evidence. Decision models including Jev remain a separate research track until a specific decision and measurable benefit justify bringing them into this comparison.

## The next research comparison

**Start with the value of changing the workflow after contrary evidence arrives.** This tests the selected direction while keeping the simpler explanation alive: the benefit might come entirely from better evidence and independent acceptance checks.

1. Select comparable repository tasks across three problem shapes: diagnosis, rebuilding observed behavior, and a feature with an initially ambiguous requirement. Document the starting information, authorized decisions, and a consequential discovery for each task.
2. Run the same tasks under the three alternatives above. Hold model, tool access, acceptance cases, and budget constant. Give each alternative the same evidence at the same decision point. Repeat runs and record failures and timeouts.
3. Have an independent reviewer assess the original user outcome and constraints. Record acceptance, escaped defects, wall time, human review effort, and rework after the discovery. Calculate cost per accepted change using the cost of **all** attempts divided by the number accepted. Report zero acceptances explicitly.
4. Check paired outcomes by problem shape. A local edit earns further investigation if it preserves acceptance while reducing rework at comparable total cost. Full regeneration earns its extra complexity only where it reliably handles a change the local edit cannot. Record counterexamples even when an alternative wins on average.
5. In later comparisons vary one additional factor at a time: independence of the acceptance check, then model and harness pairing. Return to the production-agreement threshold with observed examples. Compare Concord after the operating model and evaluation criteria are sufficiently clear.

This is a proposed comparison. No experiment results or thresholds are claimed. The two primary sources linked above were checked during consolidation. Other study findings in the collected notes retain their original evidence qualifications.

## Source collection and version history

The following appendices collect the latest available living notes, research notebook, portable deep-research report, and fourteen topic studies. They retain the authors’ wording, source references, and earlier judgments. The synthesis above gives precedence to later explicit project decisions. Earlier versions initially treated harness–model interaction and intent preservation as candidates. Both subsequently became mandatory. Older resume instructions gave priority to architectural calibration. The later decision moved comparison of orchestration mechanisms ahead of that exercise.

The project manifest accounts for 18 attachment entries and 13 distinct notebook versions. Historical snapshots and alternate renderings remain in the project archive. The separately exported updated notebooks, evidence ledger, open-questions file, and standalone report original were unavailable. The recovered report text is included here.

- [Appendix 1. Living notes](#source-1)
- [Appendix 2. Research notebook](#source-2)
- [Appendix 3. Deep research report with recovered source links](#source-3)
- [Appendix 4. Recursive decomposition](#source-4)
- [Appendix 5. Context isolation](#source-5)
- [Appendix 6. Adaptive orchestration](#source-6)
- [Appendix 7. Dynamic delegation](#source-7)
- [Appendix 8. Evidence driven replanning](#source-8)
- [Appendix 9. Harness model interaction](#source-9)
- [Appendix 10. Verification and escalation](#source-10)
- [Appendix 11. Intent preservation](#source-11)
- [Appendix 12. Result synthesis](#source-12)
- [Appendix 13. Durable state and memory](#source-13)
- [Appendix 14. Concurrency and coordination](#source-14)
- [Appendix 15. Budgets and stopping](#source-15)
- [Appendix 16. Observability and evaluation](#source-16)
- [Appendix 17. Security and trust boundaries](#source-17)

---

<a id="source-1"></a>

## Appendix 1. Living notes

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

---

<a id="source-2"></a>

## Appendix 2. Research notebook

# Agentic Engineering — Research Notebook
Updated: 2026-12-08 | Focus: August–December 2026

## Purpose and boundaries
Investigate emerging professional software-engineering agent architectures, trace their predecessors and successors, and avoid committing prematurely to terminology or fixed agent tiers. Concord evaluation remains deferred.

## Agreed working principles
- Workflows should emerge from problem shape, not a universal pipeline.
- Human and agent conduct reciprocal discovery; initial input is incomplete.
- Verify decision-critical assumptions against external evidence, even when confidence is high.
- Architecture is explicit and collaborative, but exploratory code may challenge it.
- Separate architectural commitment from disposable experiments.
- Agents should consider alternatives and refinement by default; actual rework scales with expected benefit.
- Sequence work by decision dependencies, context locality, learning value, and coordination overhead.
- Nested loops, dynamic delegation, upward escalation, and explicit authority are candidates; number of tiers remains open.
- Distinguish adherence to specification from evidence that the specification itself is correct.

## Research questions
1. What is the established terminology for nested, adaptive, evidence-driven agent orchestration?
2. How did static graphs, hierarchical planning, and agent roles evolve into adaptive topologies?
3. How should architectural decisions be staged, deferred, verified, or reopened?
4. How do context isolation, shared facts, and handoffs affect accuracy and cost?
5. What triggers verification, escalation, replanning, or new agent recruitment?
6. What evidence demonstrates better quality, maintainability, cost, and long-horizon completion?
7. Which findings transfer from general reasoning benchmarks to real software engineering?
8. What new limitations and successor designs are emerging in late 2026?

## Source ledger — primary materials
### 1. Code as Orchestration (COS)
- Source: https://arxiv.org/html/2612.03504
- Submitted: 2026-12-02. Research preprint.
- Mechanism: executable orchestration scripts; trace-based diagnosis; regeneration of decomposition, assignment, and dependencies; retained fact store.
- Reported evidence: four research/reasoning benchmarks; 89.65% BrowseComp and 53.33% FrontierScience-Research; stronger than named baselines in reported comparison.
- Caution: not direct evidence of superior production software engineering; preprint results need replication.
- Relevance: adaptable control flow that remains inspectable; direct response to static graph versus opaque dynamic delegation tension.

### 2. Goal-Aware Dynamic Multi-Agent Collaboration (GAD)
- Source: https://arxiv.org/abs/2610.39193
- Submitted: 2026-10-29. Research preprint.
- Mechanism: growing execution graph, on-demand recursive decomposition, explicit task goals and acceptance criteria, verification and recovery, context management.
- Reported evidence: improvements over evaluated baselines on Terminal-Bench 2.1 and SWE-bench Pro Hard-51; claims lower token costs than multi-agent baselines on jointly solved tasks.
- Caution: inspect methodology, benchmark subsets, and statistical reliability before generalizing.
- Relevance: recursive loops and context-aware delegation without a rigid central planner.

### 3. Adaptive Software Agents for Debugging (ASAD)
- Source: https://arxiv.org/abs/2610.00629
- Submitted: 2026-09-30. Research preprint.
- Mechanism: selects number of agents, roles, and collaboration structure based on bug complexity.
- Reported evidence: 12–20% higher bug-fix rates versus chain-of-thought; 4–9% higher fix precision versus static multi-agent baselines; 32% fewer agents on average.
- Caution: debugging-specific benchmarks, not general project architecture.
- Relevance: agent topology should respond to problem shape rather than remain fixed.

### 4. TheBotCompany
- Source: https://dl.acm.org/doi/10.1145/3832783.3834358
- Published: 2026-10-07, ASE 2026.
- Mechanism: Strategy → Execution → Verification milestones, dynamically recruited/retired agents, asynchronous human oversight.
- Reported evidence: multi-day development projects with milestone, cost, and quality measurements.
- Caution: examine independent replication and whether three-stage structure limits adaptability.
- Relevance: persistent engineering with self-organizing agent teams.

### 5. Compose: Orchestrating Coding Agents for Large-Scale Multi-Repository Code Migrations
- Source: https://arxiv.org/abs/2612.06202
- Published/submitted: 2026-12-03. Research preprint.
- Mechanism: migration contracts, repository-specific coding agents, grouped edit review, validation evidence, user-authorized iterations.
- Reported evidence: ten historical open-source migrations and a 350-repository Microsoft SDK migration; 285/350 passed build and regression checks in first iteration, with two subsequent iterations reported to complete migration.
- Caution: migration is a specialized task; authors explicitly note continuing dependence on domain experts and potential hidden errors within grouped edits.
- Relevance: grouping work by context and patterns while retaining exception review and human decision authority.

## Emerging patterns — hypotheses, not established consensus
- Execution evidence increasingly changes orchestration itself, not just the generated code.
- Graphs can be dynamically extended; explicit scripts offer an alternative for auditable adaptive control flow.
- Agent counts and roles may be selected by problem complexity instead of predefined globally.
- Goal-specific contexts and persistent shared facts are complementary but introduce synchronization risks.
- Verification must challenge architecture and requirements, not merely test conformity to them.
- Human review may shift from individual edits toward contracts, clusters, exceptions, and consequential decisions.

## Open comparisons
| Design choice | Alternatives to evaluate | Required evidence |
|---|---|---|
| Orchestration | Static DAG / growing graph / regenerated script / recursive delegation | Completion, inspectability, overhead |
| Architecture | Full upfront / staged commitments / experimental architecture | Rework, defect rate, integration stability |
| Agent organization | Fixed roles / dynamic recruitment / shared generalist | Quality per cost, coordination failures |
| Context | Shared history / isolated task contexts / curated fact store | Accuracy, context pollution, token costs |
| Validation | TDD / Gherkin / property tests / verification agents / human gates | Defect discovery and false confidence |

## Next research actions
- Verify full texts and locate public code for each paper.
- Trace references backward and citations/successors forward, prioritizing Sep–Dec 2026.
- Separate benchmark outcomes from deployment evidence and from authors' hypotheses.
- Compare failure modes and architecture choices in a source-by-source evidence matrix.
- Investigate whether 'graph engineering' or 'loop engineering' are actually recognized terms; search behaviors first.
- Keep a dated decision log with accepted, provisional, disputed, and unresolved conclusions.

## Evidence policy
Every substantive research note should include source URL, publication date, mechanism, measured result if any, limitations, confidence, and implications. Distinguish authors' reported metrics from independently replicated findings. Do not claim an ongoing research run has finished until its result is returned.


## Research track 6 — Model-efficient orchestration (added 2026-12-08)
Scope: how to make small, cheap, open-weight, or local models useful through task shaping, delegation, explicit harness control, verification, and escalation. Model selection itself is out of scope.

### New source ledger
- **Who Should Own the Loop? Harness Decomposition for Small-Model Repository Repair** (2026-10-08), https://doi.org/10.1145/3843282.3844442 — decomposes localization, executable bug reproduction, and patching. Authors report Gemma 4 E2B success rising from 5.0% free-form to 27.4% decomposed, then 39.8% with delegated localization/reproduction. Task-specific benchmark, not universal evidence.
- **Delegent: A Multi-Agent Harness That Reduces Cost without Sacrificing Performance** (2026-11-24), https://arxiv.org/html/2611.33098v1 ; code https://github.com/castorini/delegent — frontier agent retains ownership, delegates bounded investigative/test/search tasks to local small models. Authors report 67% frontier-model cost reduction in long-horizon coding with 27B SLM and 66% with 2B SLM without measured task-performance loss in their experiments. Frontier cost is not necessarily total infrastructure cost.
- **Does Training-free Delegation Improve Cost Efficiency in Multi-Agent Software Engineering Systems?** (2026-12-01), https://arxiv.org/html/2612.02273v1 — role-free, read-only ephemeral delegates; reported median execution cost reduction 13.0–13.6% for SWE-Bench Pro and 44.8–82.6% for c-CRAB with no statistically significant performance difference. Results vary by task and orchestrator.
- **Reducing Inference Cost of Coding Agents with Timeout Cascades** (2026-11-18), https://arxiv.org/html/2611.24324v1 — small-model-first attempts with timeout-based escalation; reported GPU-hour savings up to 33% in evaluated settings without accuracy loss. Requires care about latency and timeout selection.
- **CodeRouteBench: A Quality-Constrained Benchmark for Cost-Optimal Model Routing in Coding Assistants** (2026-12-07), https://arxiv.org/pdf/2612.10245 — 2,000 anonymized enterprise coding requests; reported 46% reference-model cost saving at 10% quality violation budget for strongest learned router. Routing decisions are imperfect; benchmark substitutes are not proof of end-to-end software quality.

### Initial synthesis
The most important question is not 'Which small model?' but 'Which responsibilities should the harness own so a smaller model can succeed?' Competing patterns: explicit decomposition, frontier-led bounded delegation, training-free role-free delegates, and small-first escalation. Evaluate quality-adjusted **total** cost, hardware, wall time, failure detection, and integration burden. Avoid equating reduction in frontier token spend with reduction in total cost.

## Internal research corpus — Sharper-Flow/charcoal (added 2026-12-08)
- Repository: https://github.com/Sharper-Flow/charcoal
- Research index: https://github.com/Sharper-Flow/charcoal/blob/main/.concord/docs/research/agentic-coding-context/README.md
- Source register: https://github.com/Sharper-Flow/charcoal/blob/main/.concord/docs/research/agentic-coding-context/sources.md
- Status: Existing research synthesis, current through November 2026; not a systematic review. Treat as a curated lead set, not independent validation.
- Main sections: task briefs, communication, elicitation loops, session compaction, multi-agent failures, planning decisions, foundation order, greenfield context, repository structure, architecture documentation, constraints, durable documentation, CAFE(S), agent rules, tooling, static checks, testing.
- Source classification used by Charcoal: Measured / Observational / Vendor guidance / Practitioner / Judgment.
- Working insights to cross-check: give smaller models less to infer, not more to read; keep loaded context small and retrieve on demand; make consequential decisions before they invalidate downstream work; encode non-negotiable constraints in executable checks; distinguish durable product knowledge from disposable plans.
- Important boundary: Charcoal is a research source, not evidence that the proposed product architecture has been implemented or validated. Its README states /charcoal remains in design.
- Next: inspect the source register and sections 08, 16, 18, 04, 17 and cross-check cited primary studies against late-2026 research.

## Separate research track 7 — Decision models in agent workflows (2026-12-08)
Keep separate from core orchestration taxonomy until mechanisms and evidence are established.

### Definition and hypothesis
Typed probabilistic decision models (e.g., TypeSafe AI Jev) return bounded choices/scores/probabilities instead of generated prose. Hypothesis: use them for frequent narrow decisions in the agent harness, reserving reasoning models for complex decisions, state correction and open-ended planning.

### Primary and critical sources
- TypeSafe Jev overview: https://madewithjev.com/what-is-jev — describes Choice, Score and Noul; vendor-associated source; performance and cost claims require independent verification.
- Dataiku engineering evaluation (2026-09-30): https://www.dataiku.com/tech-blog/jev-inside-a-dataiku-agent — integration and workflow tradeoffs, not universal proof.
- What Can't Jev Decide? (2026-10): https://arxiv.org/abs/2610.24929 — reports weaknesses on decisions needing intermediate reasoning and stale context; confidence may not catch inherited stale-state errors.
- LangChain harness talk (2026-11-24): https://www.youtube.com/watch?v=qquIt--ANqI — practitioner discussion of routing, tool selection, drift/stuck loops, guardrails and latency; performance claims require replication.
- Survey: https://pozapas.github.io/system-one-models-survey/system-one-decision-models-survey.pdf — taxonomy including selective prediction, calibration, deferral, and routing.

### Questions to test
1. Which bounded decisions (tool/model route, relevance, loop progress, escalation, risk score) are appropriate?
2. When do deterministic rules outperform decision models?
3. How are probabilities calibrated on domain-specific data and translated to safe thresholds?
4. When should uncertainty, high consequence, or stale state trigger reasoning-model or human escalation?
5. Does added decision-layer latency/cost improve end-to-end quality-adjusted efficiency?
6. Can these models reliably monitor agent progress without becoming a new source of silent failure?

### Boundary
A decision model is not an orchestration framework, reasoning engine, permission system, or substitute for independent validation. Separate model-provided confidence from actual correctness.

---

# Research pass 2 — Synthesis and primary-source checks (2026-12-08)

**Time window:** August 8–December 8, 2026 (four months); emphasize September 8–December 8 (three months). Older work is included only to trace mechanisms and counterexamples. Dates refer to first publication or preprint unless otherwise specified. The earlier Exa research run returned completed with an iteration-limit stop, reporting 60 searches and $0.50 in provider-reported tool cost; it is not an exhaustive systematic review. Its generated report used a December 9 cutoff, so this notebook retains the user's December 8 local date and excludes any later material. Findings below distinguish directly inspected primary records, internal research summaries, and leads from the completed research run. A paper's presence is not independent replication.

## 8. Terminology and emerging architecture (highlighted research taxonomy)

Both **loop engineering** and **graph engineering** are actual terms in 2026 technical literature. Do not assume they denote mutually exclusive stages or a single universally agreed methodology.

| Term | Unit of design | Question |
|---|---|---|
| Prompt engineering | Model instruction | What should the model be told? |
| Context engineering | Information supplied to model | What does it need to know now? |
| Harness engineering | Runtime, tools, state, controls, verification | What can the model do and how do we establish correctness? |
| Loop engineering | Repeated agent activity with stop conditions and feedback | How does a bounded activity iterate? |
| Graph engineering | Units of work and relationships | How do activities coordinate, depend on one another, and branch? |
| Adaptive orchestration | Runtime-modifiable execution structure | How does evidence change the workflow? |
| Self-evolving orchestration | Regeneration or improvement of orchestration code | How can the system learn to organize the work itself? |

### 8.1 Term discovery: primary-source ledger
- **Loop Engineering: Building Blocks, Adoption, and Impact** — Lulla et al., Aug 22, 2026. https://arxiv.org/abs/2608.21884. Primary abstract/text inspected. Reports mining 36,710 repositories, with 217 confirmed autonomous agent loops among 256 heuristic matches. Describes triggers, machine-checkable stopping, durable state, verifier agents, token budgets, escalation. Almost none of the matched repositories committed the prescribed runtime state; lack of committed state does not prove lack of persistence. Exploratory observational work; controlled study planned. Not an estimate of effectiveness or population-wide prevalence.
- **Graph Engineering in the Era of LLM Agents: From Individual Intelligence to System Intelligence** — Feng et al., Aug 21. https://arxiv.org/abs/2608.21156. Primary abstract located. Distinguishes system-level coordination of interdependent tasks, expertise, parallel execution, and persistent state from individual loops. Conceptual framework; no independent causal claim inferred.
- **Loop Engineering for Agentic Software Systems: LEAF Architecture, Pattern Taxonomy, Use Cases, Evaluation, Challenges and Future Directions** — Partha Pratim Ray, Expert Systems, Oct 7. https://doi.org/10.1111/exsy.70442. Published review; abstract and reference list inspected, full text access not established. Proposes control, execution and assurance planes; identifies retry, plan-execute-verify, explore-narrow, test/compiler/review-driven, debugging, human-in-the-loop, maker-checker and maintenance loops. Risks include weak verification, context drift, cost, overfitting tests, unclear accountability. A taxonomy and research agenda, not a proven optimum.
- **Loop Engineering: Version-Bound, Evidence-Gated Coordination for Production Coding Agents** — Pang et al. https://arxiv.org/abs/2611.18571. Primary rendered text inspected. Archive identifier and displayed July 24 date appear inconsistent; do not infer submission chronology without checking version history. Six elements per loop: trigger, context projection, authority boundary, verifier, stop condition, write-back rule. Five asynchronous loops in a commercial AI design product: planning, scoped implementation, review, test release, reconciliation. Audit: 50 markers across 26 GitHub work items; 5 PRs reached test lock, 3 advanced and 2 stopped. One new commit invalidated stale approval and CI evidence. Limited case study, not controlled productivity/safety evidence. Particularly relevant to loop contracts and evidence invalidation.
- **Towards Agentic Cloud Engineering: Graph and Loop Engineering with a Zero-Trust Agent Harness** — Sakhinana & Runkana, Aug 30. https://arxiv.org/abs/2609.00050. Primary abstract inspected. Separates dependency progression (graph), bounded diagnosis/recovery (loop), constrained execution and identity (harness). Reports a Google Cloud instantiation. Scope is cloud automation, not general software discovery.
- **Graph Engineering 101** — Google Cloud Tech, Sept 3. https://www.youtube.com/watch?v=IrW0_f-w4kA. Practitioner talk description inspected, not video transcript. Fan-out/join/router patterns for PR review, Google ADK. Useful implementation terminology; vendor evidence.

### 8.2 Refined living taxonomy (all eight accepted as final-solution coverage criteria; mechanisms provisional)
1. Recursive decomposition: nested tasks, independent scopes, recursive agent harnesses. Distinguish calls, nested workflows and true recursive tool-using agents.
2. Context isolation: ephemeral execution state, scoped working context, context folding, context projection. Do not isolate away original intent, necessary dependencies, or binding constraints.
3. Adaptive orchestration: runtime graph expansion, task ordering, dependency validation, workflow rewriting. Separate task graph from agent hierarchy and software architecture.
4. Dynamic delegation: capability-based, selective, heterogeneous, ephemeral delegation. Match responsibility to need, not permanent role labels; preserve decision rights.
5. Evidence-driven replanning: failure diagnosis, alternative designs, incremental architecture, regeneration of orchestration. Distinguish within-task adaptation from offline harness optimization or training.
6. Verification and escalation: independent evidence, process-centric monitoring, repair and escalation, protected acceptance oracles, version-bound approval.
7. **Harness-model interaction**: harness decomposition, explicit control flow, environment/tool interfaces, lightweight model pairing, model-independent orchestration responsibilities.
8. **Intent preservation**: durable context, shared verified facts, intent debt, constraint pinning, lineage and supersession, canonical records versus transient work.

Do not merge decision models into this taxonomy until their distinct contribution is established. Do not freeze hierarchy depth. The six original concepts and the two later candidates are all accepted as mandatory final-solution coverage criteria as of December 8. See sections 15–16 for the updated decision and questions; specific mechanisms remain open.

## 9. Most relevant contemporary evidence

### A. Orchestration can adapt, but additional complexity is not inherently valuable
- **GAD** (Oct 29), https://arxiv.org/abs/2610.39193 — primary abstract checked; growing graph, recursive decomposition, original goal/acceptance criteria retained in each context, verified dependency outputs, repair. Finds late verification and information dilution in shared histories; isolating agents alone causes goal loss, repeated work and missing background. Benchmarks Terminal-Bench 2.1 and SWE-bench Pro Hard-51; author-reported benefits. Read https://arxiv.org/html/2610.39193 for algorithm and ablation details. Transfer to ambiguous multi-month projects unestablished.
- **COS** (Dec 2), https://arxiv.org/abs/2612.03504 — primary abstract checked. Executable per-task script, trace diagnosis, regenerated orchestration, retained reviewed facts. Same-model comparisons; reported 89.65% BrowseComp, 53.33% FrontierScience-Research. General research/science benchmarks rather than SWE. Regeneration restricted to orchestration, not capabilities; previous result already notes three-round maximum. Do not conflate with permanent self-improvement.
- **ASAD** (Sept 30), https://arxiv.org/abs/2610.00629 — primary abstract checked. Dynamic team configuration based on bug difficulty; simple repairs use minimal coordination. Debugging-specific. Promising evidence for problem-shape-driven orchestration, not optimal agent counts for all projects.
- **TheBotCompany** (preprint March 26; ASE publication Oct 7), https://doi.org/10.1145/3832783.3834358 ; https://arxiv.org/html/2603.25928 ; https://github.com/syifan/thebotcompany ; archive https://doi.org/10.5281/zenodo.21775778. Publication abstract checked; detailed metrics from deep-run report pending independent table check. Persistent Strategy–Execution–Verification milestone lifecycle, dynamic worker hiring/retirement, diminishing retry budget. Four case projects reportedly 164 milestones, 616 cycles, 142 hours; selected five-task benchmark shows benefits but one compact problem worsens due to unnecessary decomposition. Not proof of production readiness or autonomous discovery.
- **Are They Really Multi-Agent?** (Dec 3), https://arxiv.org/abs/2612.05071 ; https://zenodo.org/records/24770819. Primary abstract checked. 443 deployment-bearing public LangGraph systems; 67.3% are fixed workflows or single-agent applications, 40.7% of systems making architecture claims overstate multiplicity. Definition-dependent static mining; not a failure rate. Workshop acceptance stated for AAAI 2027, not a completed 2027 conference. Highlights distinction between graph nodes, agents, and runtime deployment units.
- **Compose** (Dec 3), https://arxiv.org/abs/2612.06202 — primary record checked. Microsoft multi-repository migration; common contract, repository-specific execution, semantic clustering of edits, human-approved follow-up iterations. Reported 285/350 repos passed initial checks; remaining resolved in two iterations, 4,036 occurrences grouped into 11 edit groups. Domain experts remain necessary; grouping may hide exceptional incorrect changes. Migration is a more constrained problem than greenfield discovery.

### B. Context must preserve intent, not simply become shorter
- **Context Language Models** (Sept 29), https://arxiv.org/abs/2609.37725 — primary abstract checked. Model manipulates external context files, multiple agent contexts coexist. Reports gains on research, 12-hour tasks and a 24-hour multi-repository swarm. Mutable context is a competing design with harness-owned context control. Benchmark-specific, no guarantee of semantic fidelity.
- **Benchmarks Are Surprisingly Compaction-Friendly** (Oct 22, revised Nov 20), https://arxiv.org/abs/2610.31778 — primary abstract checked. Five compaction strategies, fixed OpenCode harness, three frontier models and three long-horizon benchmarks. No strategy beat default self-summarization overall. Process restrictions were lost disproportionately in real SWE-chat sessions; first ProgramBench summary drops about one third of anti-cheating constraints. Fixed-objective benchmarks are unusually forgiving because progress is on disk. Context summaries should never be the sole durable authority record.
- **Does the Agent's Map Match the Territory?** (Nov 23), https://arxiv.org/abs/2611.29916 — primary abstract checked. 41,090 path claims, 184 dependency rules across 3,602 context files in 3,346 projects. Estimated 2.2% real path errors; 33/184 rules (18%) already violated when written, usually by older code. Agent-assisted commit violation comparison based on 14 breaks was not significant. A context file can state desired rather than actual architecture; check constraints against code before relying on them.
- **CAFE(S)** (Sept 24), https://doi.org/10.1145/3847288 ; https://getdx.com/whitepaper/the-cafes-framework/. Charcoal section 17 summarizes clarity, actionability, fidelity, efficiency and security; intent-to-context translation. Conceptual framework, not a measurement system. Its prerequisites: information exists, is reachable, and the relevant slice is findable. See Charcoal for source caveats.

### C. Smaller models: shape the responsibility, not just the prompt
- **Pairing Matters: Performance, Failures, and Efficiency in Lightweight Coding Agents** (Oct 23), https://arxiv.org/abs/2610.32131 — primary abstract checked. Six open-source harnesses × three lightweight models × 100 SWE-bench Verified tasks = 1,800 runs; up to **44 percentage points** difference for same model across harnesses; over **20-fold** difference in charged tokens per resolved task among model-directed harnesses. Harness rankings change with model; not a universal model or harness ranking. Highest-value controlled comparison for the small-model track.
- **Delegent** (Nov 24), https://arxiv.org/abs/2611.33098 ; https://github.com/castorini/delegent — primary abstract checked. Strong model keeps task ownership, small agents perform bounded searches, code investigations, tests. Reported frontier spending reductions 67% (27B) and 66% (2B) on evaluated coding tasks without observed performance loss. This is not measured total cost and does not show that small models should own all implementation.
- **Does Training-Free Delegation Improve Cost Efficiency in Multi-Agent Software Engineering Systems?** (Dec 1), https://arxiv.org/abs/2612.02273 — primary abstract checked. Controlled comparison using optional cheaper read-only ephemeral delegates; no fixed roles or trained router. Median cost reductions 13.0–13.6% SWE-bench Pro; 44.8–82.6% c-CRAB. No significant performance difference is not proof of equivalence. Savings associated with shorter orchestrator traces, fewer repeated commands and ending loops. Task-dependent.
- **Timeout cascades** (Nov 18), https://arxiv.org/abs/2611.24324 — primary abstract checked. Small model first, escalate to strong model after timeout. Reported 16.4% GPU-hours saved over all SWE-bench Verified tasks; up to ~33% in subset. Earlier full-text lead reports increased wall time. Compare quality-adjusted total cost and latency, not just tokens.
- **Who Should Own the Loop?** (Oct 8), https://doi.org/10.1145/3843282.3844442 — earlier Exa source excerpts describe decomposition into localization, executable reproduction, and patching. Reported Gemma 4 E2B 5.0% free-form → 27.4% harness-decomposed → 39.8% with stronger models supplying localization/reproduction. **Primary DOI fetch blocked on this pass; treat quantitative findings as retrieved excerpts pending direct check.** Important alternative to front-loaded specification or fixed implementer role: assign control responsibilities to the harness where helpful.

### D. Requirements and acceptance are different problems from code completion
- **ReqClarifyBench / Don't Guess, Just Ask** (Oct 9), https://arxiv.org/abs/2610.13022. Primary abstract checked. 341 greenfield tasks, six models in clarification evaluation, simulated users. Better questioning does not guarantee better requirements documents; coding-agent harnesses did not improve those documents over base models in the tested setup. Charcoal section 08 notes draft-before-answers can improve outcomes and clarification can improve further; verify full table before reuse. Code generation used only one configuration. Supports maintaining requirements as an independently reviewable artifact.
- **SWE-Clar** (Oct 22), https://arxiv.org/abs/2610.31854. Primary abstract checked. 100 real Upwork commissions with at least $4k paid, simulated client, separate implementation and understanding assessments; 512 reference QA items. Best observed model 67% task pass. Clarification alone does not establish correct understanding or good software delivery. Note: benchmark puts clarification before implementation; it does not compare continuous mutual discovery against upfront-only clarification.
- **Methodological Harness in Agentic Software Engineering** (Sept 25), https://arxiv.org/abs/2609.32014. Primary abstract checked. 5,435 repositories sampled; eight proposed mechanisms (context, persistent shared knowledge, executable specifications, N-version/parallel alternatives, normative specs, consultation, evidence acceptance, graduated autonomy). At least one observable mechanism estimated 21.7% population vs 65.3% most visible; multi-mechanism use rare. Observed artifact presence does not establish effectiveness. N-version mindset directly relates to draft/prototype/compare idea, but do not interpret as mandatory multiple implementations.
- **Toward Information-Aware and Verifiable Agentic Systems for Software Engineering** (Dec 2), https://arxiv.org/abs/2612.03971. Primary abstract checked. Literature review of 92 studies, interviews with 16 practitioners from 12 firms; two adoption barriers: access to needed information and ability to verify work. Architecture-level judgment sometimes cannot be reduced to executable checks. Research agenda, ongoing case study, not proven solution.
- **Toward Evidence-Based Agentic Software Engineering** (Oct 26), https://arxiv.org/abs/2610.35348. Primary abstract checked. 325 experiments in 146 peer-reviewed papers; exact harness versions reported for only 15; complete traces for 31. Warns against confounding model/harness, calls for reference harness with controlled extensions. Strong reason not to overinterpret cross-paper scores.

## 10. Charcoal cross-reference (read-only; no repository modification)

Source corpus: https://github.com/Sharper-Flow/charcoal/tree/main/.concord/docs/research/agentic-coding-context. Read excerpts from source register and sections 04, 08, 15, 16, 17, 18 in this pass; not every chapter or cited paper read. The source register distinguishes primary-text checks from reviewer reports. Treat Charcoal as a useful prior research synthesis, not independent replication.

| Section | Relevant contribution | Relationship to our work |
|---|---|---|
| [04 Foundation order](https://github.com/Sharper-Flow/charcoal/blob/main/.concord/docs/research/agentic-coding-context/04-foundation-order.md) | Settle constraints before decisions they can invalidate; stable shared seams before consumers; walking skeleton and executable proof; defer reversible choices | Decision dependencies and incremental architecture, not fixed document order |
| [08 Elicitation loops](https://github.com/Sharper-Flow/charcoal/blob/main/.concord/docs/research/agentic-coding-context/08-research-and-elicitation-loops.md) | Inspect, ask, investigate, draft, implement a bounded slice, repeat | Mutual discovery, assumption-driven verification; distinguishes judgment from evidence |
| [15 Test strategy](https://github.com/Sharper-Flow/charcoal/blob/main/.concord/docs/research/agentic-coding-context/15-test-strategy.md) | Separate tests of intent from implementation tests; protected acceptance checks; regression proof | Candidate resolution of implementation↔validation dependency; not yet agreed operating design |
| [16 Session compaction](https://github.com/Sharper-Flow/charcoal/blob/main/.concord/docs/research/agentic-coding-context/16-session-compaction.md) | Persist binding decisions, goals, boundaries, status, failed approaches, exact identifiers | Isolation + preservation; pin authoritative constraints outside lossy summaries |
| [17 Context quality](https://github.com/Sharper-Flow/charcoal/blob/main/.concord/docs/research/agentic-coding-context/17-context-quality-cafes.md) | CAFE(S), intent debt, quality over mere brevity | New taxonomy candidate: intent preservation |
| [18 Multi-agent failures](https://github.com/Sharper-Flow/charcoal/blob/main/.concord/docs/research/agentic-coding-context/18-multi-agent-failures.md) | MAST: system design, inter-agent misalignment, verification | Guard against role multiplication and circular evidence; MAST uses older models/tasks; not predicted modern failure rates |
| [Source register](https://github.com/Sharper-Flow/charcoal/blob/main/.concord/docs/research/agentic-coding-context/sources.md) | Separate source-check levels | Reuse provenance rather than silently accepting earlier summaries |

Test strategy follow-up sources: https://arxiv.org/abs/2610.11835 (test generation can encode faults in existing code), https://arxiv.org/abs/2511.16858 (generated tests and hidden-test failure), https://arxiv.org/html/2609.09133v1 (smaller Qwen and reliable vs generated tests). These are leads via Charcoal, not independently checked in this pass. Important open question: independent acceptance tests versus implementation-owned tests, TDD for known behavior versus tests as experiments, Gherkin for business acceptance examples rather than universal implementation specs. Tests can be revised by authorized decision-makers when intent changes, but not silently weakened by implementers.

## 11. Historical lineage and counterexamples (from completed deep research run)

These are useful research leads, not a claim of direct influence or a chronological ladder. Unless explicitly checked above, details are from the deep-run report and still need primary-text checks. Prefer the newest evidence for conclusions.

| Mechanism | Source and real code | Lesson / scope |
|---|---|---|
| SOP-based roles | [ChatDev](https://aclanthology.org/2024.acl-long.810/), [repo](https://github.com/openbmb/ChatDev); [MetaGPT](https://arxiv.org/abs/2308.00352), [repo](https://github.com/geekan/MetaGPT) | Explicit intermediate artifacts, but fixed role handoff can propagate false premises |
| Programmable conversations | [AutoGen](https://arxiv.org/abs/2308.08155), [repo](https://github.com/microsoft/autogen); [AgentScope](https://arxiv.org/abs/2508.16279), [repo](https://github.com/modelscope/agentscope); [LangGraph](https://github.com/langchain-ai/langgraph) | Branching, state, persistence and interruption are runtime capabilities, not proof of better SWE |
| Agent–computer interface | [SWE-agent](https://arxiv.org/abs/2405.15793v2), [repo](https://github.com/princeton-nlp/SWE-agent); [OpenHands](https://arxiv.org/abs/2407.16741), [repo](https://github.com/All-Hands-AI/OpenHands) | Tools, bounded observations and execution environment matter independently of model |
| Modular or constrained repair | [MASAI](https://arxiv.org/abs/2406.11638), [repo](https://github.com/masai-dev-agent/masai); [Agentless](https://arxiv.org/abs/2407.01489), [repo](https://github.com/OpenAutoCoder/Agentless/) | Simple bounded stages can outperform elaborate free-form agents; no universal autonomy benefit |
| Search over agents/workflows | [ADAS](https://arxiv.org/abs/2408.08435), [repo](https://github.com/ShengranHu/ADAS); [AFlow](https://arxiv.org/abs/2410.10762), [repo](https://github.com/FoundationAgents/AFlow); [BOAD](https://arxiv.org/abs/2512.23631), [repo](https://github.com/iamxjy/BOAD-SWE-Agent) | Offline design search distinct from online orchestration; BOAD manual agents reportedly worse than default, searched teams improve selected benchmarks |
| Self-modifying agent code | [SICA](https://arxiv.org/abs/2504.15228), [repo](https://github.com/maximerobeyns/self_improving_coding_agent); [Darwin Gödel Machine](https://arxiv.org/abs/2505.22954), [repo](https://github.com/jennyzzt/dgm) | Agent code evolution; held-out tasks and search budget essential; not the same as dynamic task graphs |
| Policy training and tasks | [SWE-Gym](https://arxiv.org/abs/2412.21139); [SWE-smith](https://arxiv.org/abs/2504.21798), [repo](https://github.com/swe-bench/swe-smith) | Training data/environment scaling, not online orchestration improvement |
| External/recursive context | [Context Folding](https://arxiv.org/abs/2510.11967); [Recursive Language Models](https://arxiv.org/abs/2512.24601v3), [repo](https://github.com/alexzhang13/rlm); [Recursive Agent Harnesses](https://arxiv.org/abs/2606.13643) | Isolated subtrajectories, external REPL context and full tool-using children are different mechanisms; avoid attributing unlimited recursion to Context Folding |
| Process-centric verification | [Graphectory paper](https://doi.org/10.1145/3798271), [repo](https://github.com/Intelligent-CAT-Lab/Graphectory) | April 2026 OOPSLA; deep-run report says 4,000 traces and selected 86 problematic instances, reported 6.9–23.5% improvement; verify units and selection. Detect stagnation/oscillation, not universal thresholds |
| Architecture controls | [ADR-Control](https://aclanthology.org/2026.inlg-long.15/); [GyroCompass](https://aclanthology.org/2026.groundlm-1.76/) | Pilot constraint extraction and deterministic drift checks; neither proves overall architectural quality |
| Human/agent evidence contracts | [SASE roadmap briefing](https://doi.org/10.1145/3774748.3776601), [foundational paper](https://arxiv.org/abs/2509.06216) | Merge-readiness and consultation packs, human mentorship; proposal rather than benchmark. ICSE companion technical briefing, not main-track research paper |
| Trajectory semantics | [Same Signal, Different Semantics](https://arxiv.org/abs/2605.18332) | Observational evidence that error rates and turns have different meanings across frameworks. Monitoring heuristics need harness-specific validation |

BOAD official ICLR 2026 proceedings: https://proceedings.iclr.cc/paper_files/paper/2026/file/0d89023ee7f8728fb6018d5c84a720bf-Paper-Conference.pdf ; https://iclr.cc/virtual/2026/poster/10009813. Deep-run reports Seed-OSS-36B, Verified 53.2% vs default 49.8% and manual 47.4%; Live-lite 20.0% vs 12.3% default. Excludes 12 design issues with reported 53.1% Verified. Abstract/table precision difference flagged. Not directly rechecked in this pass; no generalization to current frontier or smaller models. The four targeted historical checks BOAD, TheBotCompany, SASE, Graphectory establish distinct branches, not a unified methodology.

## 12. Foundational article verified: Rob West

[The Agentic Software Factory Is the Wrong Metaphor](https://robwest.info/articles/the-agentic-software-factory-is-the-wrong-metaphor/), Sept 19, 2026. Original text inspected in this pass. His four explicit criticisms: treating design as already solved; treating revisable requirements as fixed inputs; suppressing valuable variation; creating pressure for premature specificity. His alternative is to use agents as design collaborators, with hypothesis, implementation, test and revision, while retaining repeatable production automation where appropriate. West identifies source code as design in the Reeves tradition; software build/deployment is production. The distinction between discovery and production also appears in his reference to SEI value stream mapping. User's discussion priorities (rather than author's words): nested decision loops, architectural increments, explicit assumption challenges, smaller-model collaboration. Do not attribute these specific mechanisms to West. Related sources linked in original: Jack Reeves' 1992 design essay; Martin Fowler's The New Methodology; Dave Farley's Modern Software Engineering; West's Development Is Complex, Not Complicated; Factory 2.0, Warp and BCG factory advocacy. Linked sources not all independently reopened this pass. Metrics debate remains out of focus by user request.

## 13. Decision models: separate workstream update

Primary abstract now checked: [What Can't Jev Decide?](https://arxiv.org/abs/2610.24929) (Oct 18). One-pass choice models show weak performance when decisions require multiple state updates or intermediate reasoning; they follow stale summaries and confidence does not reliably reveal inherited errors. Reported 97.5% on items solvable by one forward pass versus 74% on others. Implication: distinguish classification/selection from reasoning over evolving state. Candidate uses: routing, relevance triage, progress/stagnation signals. Do not delegate authority, architectural decisions, or safety-critical acceptance to an uncalibrated probabilistic selector. Test against rules, small reasoning models, and deferral; verify fresh input, error cost, latency, confidence calibration. No claim that these are currently proven beneficial in professional software development. Vendor and other links in prior section remain leads.

## 14. Synthesis: useful distinctions and testable questions

**Key insight:** engineer the information, responsibility, evidence and control boundary together, not just the agent role or task prompt. A smaller model may be capable of a patch yet unable to coordinate discovery, localize the problem, build a reliable test oracle, and recognize completion simultaneously. The right split may be a harness function, a stronger model, a smaller specialist, or a human. It is empirical and depends on the task.

Two separate kinds of iteration must remain visible: (a) design/learning changes the product architecture and requirements; (b) orchestration adaptation changes who works, which dependencies exist, and how the work is structured. A third is offline improvement of the harness across projects. Don't conflate these.

| Hypothesis | Evidence in favor | Counterweight / next test |
|---|---|---|
| Nested loops scale complex work | GAD recursive decomposition, LEAF, case studies | More layers can lose context or add needless coordination; compare depths, flat baseline and selective delegation |
| Incremental architectural decisions outperform complete upfront plans in uncertain work | West's conceptual argument, Charcoal foundation order, ADR-Control leads | Need direct comparative study of architecture-in-the-loop, not merely architectural conformance or dynamic orchestration |
| Context isolation improves small-agent performance | GAD, Delegent, CodeDelegator (https://ijcai.org/proceedings/2026/12), Pairing Matters | Isolation can discard goal, constraints, relevant sibling evidence; measure context quality, fidelity, retrieval and rework |
| Independent verifiers reduce false completion | GAD, protected tests, process-centric analysis | Shared faulty oracle, overfitting, test weakness, verifier cost; evaluate correctness against independently derived acceptance evidence |
| Cheap agents can do useful work without frontier-only execution | Delegent, training-free delegation, Pairing Matters, timeout cascades | Read-only offload is not evidence for small-model autonomous feature ownership; test bounded write tasks and escalation |
| Adapt graph from execution evidence | GAD and COS | COS research benchmarks, not SWE; need traceability, recovery, resource limits, and controlled comparison |
| Decision models can reduce orchestration overhead | Jev's bounded selection mechanism | Stale-state and reasoning limitations; test independently, compare deterministic rules |

### Proposed loop contract to compare against literature (not approved)
The prior conversation proposed objective, context, authority, delegation, evidence and completion. New source-derived candidates: trigger, context projection (original intent + authoritative dependencies + relevant local context), allowed actions/write set, explicit verifier, stop/retry/budget policy, write-back and escalation, version-bound evidence. A loop is a unit of authority and learning, not just a repeated prompt. Whether a shared contract can support recursive composition without needless complexity remains open. No final number of loop tiers.

### Research agenda / next pass
1. Deep-read the graph and loop engineering papers (including LEAF taxonomy and version-bound loop contracts); trace original citations and newer papers; distinguish conceptual frameworks from controlled comparisons.
2. Compare direct evidence for dynamically growing graphs, rewritten execution scripts, recursive harnesses, and fixed-but-iterative state machines. Inspect public repositories rather than relying on labels.
3. Investigate context transfer and isolation: canonical intent, context projection, versioned evidence, shared facts, state consistency, compacted context, retrieval and contradiction management. Compare external memory versus model-managed context.
4. Investigate real architectural decision sequencing (incremental architecture, evolutionary architecture, architectural fitness functions, walking skeletons, spikes) and empirical work on agentic application of them. Avoid assuming orchestration graph adaptation validates staged software architecture.
5. Resolve validation dependency: acceptance examples/Gherkin, TDD, independent acceptance oracles, tests of intent vs tests of implementation, architectural checks, semantic review, change-specific feedback. Evaluate when techniques earn their cost.
6. Small-model track: compare explicit harness decomposition, read-only offload, bounded write tasks, selective escalation, and direct single-agent baseline. Do not pick named models now; compare model-harness interaction and full cost/quality.
7. Decision-model track: verify Jev ecosystem sources, calibration/deferral/latency, stale-state handling, compare with rules and reasoning models. Separate track until evidence establishes integration.
8. Preserve research provenance, unresolved contradictions, publication dates, versions and benchmark scope. No fixed model selection, no Concord redesign or repo modifications. Resume dependency calibration only after substantive research synthesis.

**Status:** This research pass is complete as a bounded pass. It does not represent an exhaustive search of every recent paper, full-text reading of every lead, independent replication, or ongoing background research. No additional authorization was required. Charcoal and Concord remain unchanged.


---

## 15. HIGHLIGHTED — Code as orchestration and self-evolving orchestration

**Decision record (December 8, 2026):** Jon explicitly selected these two concepts as the target direction. Prioritize their study and synthesis over generic static agent-role pipelines. This is a direction decision, not evidence that a particular paper's architecture is sufficient or that self-evolution is always useful.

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

### Research comparisons and questions

| Dimension | Alternatives / investigation |
|---|---|
| Representation | Generated executable scripts vs declarative/dynamic graphs vs composable loop contracts; inspectability, analyzability, portability and expressive power |
| Adaptation scope | Retry within fixed loop, local graph mutation, regeneration of orchestration, cross-task harness optimization; compare quality, rework and cost |
| Triggers | Evidence contradiction, unmet objective, invalid dependency, new information, stalled progress, human redirection; distinguish useful exploration from pathological looping |
| State continuity | Reviewed facts and artifacts, version-bound evidence, explicit invalidation, preserved binding constraints, safe resumption and rollback |
| Authority | What can the model propose or execute; which policy, verification or approval boundaries must remain outside the self-modifying program? |
| Verification | Validate orchestration before execution (capabilities, dependencies, budgets), and validate actual outcomes independently; prevent circular oracles |
| Model efficiency | Compare strong-model planning plus bounded inexpensive delegates, harness-managed decomposition, small-first escalation and simpler baselines; include total cost and latency |

**Open research question:** Can the system recognize a failing *orchestration strategy*, rather than only a failed task, and reliably improve it without losing original intent or degrading safety and quality? Compare explicit fixed versus adaptive orchestration under matched model, tools, task mix and total resource budgets. Track changes in outcomes, not only task completion or token spend.

## 16. HIGHLIGHTED — Mandatory final-solution coverage matrix

All eight taxonomy concepts are now user-approved coverage requirements. This supersedes the provisional status in earlier versions. Each requires an explicit answer; they need not map one-to-one to components or agents.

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

### Initial source crosswalk (not final answers)

| Coverage | Research starting points | Main unresolved risk |
|---|---|---|
| 1. Recursion | GAD, Recursive Agent Harnesses, BOAD, LEAF | Excessive depth, repeated work, termination |
| 2. Context isolation | GAD, Context Folding, CodeDelegator, Charcoal §16 | Missing constraints, stale sibling context |
| 3. Adaptive orchestration | COS, GAD, loop/graph engineering literature | Inspectability, invalid dependency transitions |
| 4. Delegation | ASAD, Delegent, training-free delegation, BOAD | Misallocated responsibility, propagation of delegate errors |
| 5. Replanning | COS, GAD, Charcoal foundation order, West | Mistaking specification conformance for correctness; invalidated work |
| 6. Verification/escalation | Graphectory, GAD, version-bound loop engineering, Charcoal test strategy and MAST | Circular oracles, stale approvals, false escalation or missed failures |
| 7. Harness/model interaction | Pairing Matters, Who Should Own the Loop?, Delegent, timeout cascades | Model-harness specificity, hidden total cost, weak generalization |
| 8. Intent preservation | CAFE(S), intent debt, constraint pinning, Charcoal elicitation and compaction | Lost authority, stale facts, unresolved contradictions |

All sources named in this crosswalk are indexed in earlier sections or Charcoal's source register. Crosswalk is analytical synthesis, not a claim that each cited study proves the corresponding design.

**Answer template for each criterion:** definition and scope; selected mechanism and alternatives; dependencies and authority boundaries; evidence and limitations; failure modes and safeguards; validation approach; unresolved decisions. No criterion is considered resolved merely because a source uses the term.

**Next research priority:** Trace COS, related executable orchestration and dynamic graph work, inspect public implementations where available, and test the eight questions against counterevidence. Preserve earlier SDLC, collaboration, knowledge, and feedback agenda. Jev/decision models remain separate. Concord and Charcoal repositories are not being modified.

**Update scope:** This addition records the user's direction and expands the existing evidence and design questions. It is not a fresh literature search, independent replication, or completed design.

## 17. Deep research pass 1 — eight mandatory criteria (2026-12-08)

**Status:** Initial primary-source investigation across all eight criteria. Main publication window: 2026-08-08 to 2026-12-08 inclusive; older work is included only as a foundation or when a revision falls in the window. No solution criteria are closed. No final implementation, agent hierarchy or model has been selected. The following design candidates are synthesis, not conclusions demonstrated by the cited papers. Charcoal is a curated evidence source; Concord evaluation remains deferred. Decision models remain a separate track.

### 17.1 Highlighted — executable orchestration and multiple timescales of evolution

| Approach | Unit of adaptation | Evidence / scope |
|---|---|---|
| Claude Code Dynamic Workflows | Generates a task-specific JavaScript coordination program, run by a separate runtime | Product documentation, originally May 2026; managed-agent workflows announced October 9. Capability evidence, not a comparative outcome study. [Docs](https://code.claude.com/docs/en/workflows), [Oct release notes](https://platform.claude.com/docs/en/release-notes/overview?entry=september-28-2026) |
| GAD | Extends a running execution graph from task observations | Oct 29 preprint; Terminal-Bench 2.1 and SWE-bench Pro Hard-51. [Paper](https://arxiv.org/html/2610.39193) |
| JIT-Agent | Synthesizes task-specific harnesses through a trained helper and accumulated experience | Aug 26 preprint, Sep 3 revision; varied benchmarks and model pairings. [Paper](https://arxiv.org/html/2608.25593), [repository](https://github.com/bingreeky/JIT) |
| COS | Regenerates coordination code for the same unfinished task | Dec 2 preprint; research and scientific reasoning, not SWE delivery. [Paper](https://arxiv.org/html/2612.03504) |
| TTHE | Revises harness code across batches of tasks using unlabeled execution evidence | Jul 9 first submission, Nov 4 v3; includes a 40-issue SWE-bench Verified hard subset. [Paper](https://arxiv.org/html/2607.08124v3), [repository](https://github.com/junnie00/TTHE) |
| HarnessEvolve | Learns reusable harness updates from reference trajectories, with gates and held-out validation | Sep 1 preprint; reference answers required for its diagnosis method. [Paper](https://arxiv.org/html/2609.00829) |

**Do not conflate three things:** (a) product/requirements/architecture evolution, (b) task-specific orchestration evolution, (c) reusable harness evolution. Also distinguish these from model-weight training and from mere reruns. A program can be dynamically generated without self-evolving; a generated graph can grow without being regenerated wholesale. These are different design options, not a proven linear succession.

**Candidate synthesis:** an immutable-for-the-run authority/verification boundary, a replaceable orchestration program, and durable intent/evidence/artifact state independent of that program. Permit bounded adaptation in the middle layer; a separate change process may propose revisions to trusted infrastructure. This is a proposal, not a validated architecture. A generated script must not gain the power to rewrite its own acceptance oracle, grant permissions, delete evidence or remove budget limits. Distinguish proposed policy from trusted authorization.

COS details to preserve: reviewed plan -> generated program -> syntactic/static and preflight checks -> execution -> completion assessment/diagnostic evidence -> new program, with reviewed facts retained independently. Its role/tool/interface catalog remains fixed during evolution. It does not establish that every task needs repeated regeneration, that generated programs are safe for arbitrary side effects, or that stronger benchmark results imply better production software. Inspect methods §§3.1–3.4, 4 and appendices A/B/F. Public source-code artifact for COS was not established in the initial pass; §18 records the subsequently located repository.

### 17.2 Criterion 1 — Recursive decomposition

**Question:** When should work split, how is the split represented, and when should it stop?

- Primary lead: [GAD, Oct 29](https://arxiv.org/html/2610.39193), §§4.1, 5.3. Starts with one root, proposes child goals and dependencies from observations, validates changes in a rule-based controller. On selected tasks for which its full configuration decomposed, disabling decomposition reduced solved counts 7/15 to 3/15 on Terminal-Bench and 15/24 to 10/24 on SWE-bench Pro. This is a conditional ablation, not an estimate of benefit on all tasks. Overall gains against strong single-agent baselines are much smaller on SWE Hard-51 than terminal tasks.
- Alternatives: one generalist loop; fixed planner/worker split; recursive child loops; dynamically extended DAG; generated script with nested scopes. Earlier [BOAD](https://arxiv.org/abs/2512.23631) and [Agentless](https://arxiv.org/html/2407.01489) caution against assuming more agents help. Charcoal [foundation order](https://github.com/Sharper-Flow/charcoal/blob/main/.concord/docs/research/agentic-coding-context/04-foundation-order.md) emphasizes shared seams and irreversible decision dependencies.
- Candidate contract: parent scope/goal; why split and evidence supporting split; child objective; explicit input/output contracts; acceptance evidence; required dependencies; write and authority boundaries; resource budget; termination/escalation rule. Parent retains integration responsibility. Avoid fixed tiers; represent dependency and ownership relationships independently. Cycles of feedback may exist without cyclic prerequisites blocking scheduling.
- Failure modes: over-decomposition, duplicate exploration, child goals misaligned with root intent, hidden shared dependencies, simultaneous incompatible writes, recursive budget explosion, no stopping condition. Reject invalid dependency cycles; reuse compatible prior results only if relevant and fresh; cap and account for aggregate fan-out/depth/cost; stop when further decomposition adds no meaningful reduction in uncertainty or complexity.
- Validation: compare single-agent, flat delegation and recursive delegation on matched bugs, greenfield features, refactors and migrations; include split/no-split ablations, integration defects, rework, depth, token/latency cost, and human acceptance. Measure decomposition benefit on all tasks, not only ones the system chose to decompose.
- Open: how to choose architectural increments vs implementation slices; when to combine tasks for context locality; how a parent learns enough to integrate without replaying all child work.

### 17.3 Criterion 2 — Context isolation

**Question:** What should be separated, what must be shared, and how is state synchronized?

- [GAD](https://arxiv.org/html/2610.39193) §4.2 ties context supply to verified dependencies and preserves original goals. Removing goal awareness reduced Hard-51 results from 66.7% to 58.8% (Sonnet 4.6), and 33.3% to 27.5% (Qwen3.7-Plus) in its tests; this ablation changes multiple mechanisms. Context separation alone is insufficient.
- [Benchmarks Are Surprisingly Compaction-Friendly](https://arxiv.org/html/2610.31778), v2 Nov 20, shows procedural constraints are disproportionately lost in summaries; existing benchmarks may conceal the problem because workspace facts can be recovered. [Repository](https://github.com/aisa-group/compaction). Charcoal [session compaction](https://github.com/Sharper-Flow/charcoal/blob/main/.concord/docs/research/agentic-coding-context/16-session-compaction.md) suggests preserving exact authority/constraints and linking recoverable state. Prior [Context Folding](https://arxiv.org/abs/2510.11967) and [Context Language Models](https://arxiv.org/abs/2609.37725) provide additional mechanisms.
- Candidate: separate durable canonical knowledge from an agent's task-local context projection. Bind inherited constraints to their authoritative versions; supply relevant verified dependency outputs and exact artifact IDs; allow scoped retrieval when uncertainty emerges. Store ephemeral traces outside the main context; return compact evidence-bearing results, including failures and unknowns. Context isolation is not synonymous with filesystem/worktree isolation, security permissions or prompt caching.
- Failure modes: silent loss of prohibitions/decisions, stale sibling evidence, context starvation, conflicting facts, repeated research, prompt injection from documents, cached prefix becoming stale. Treat retrieved untrusted text as data, not authority. Invalidate projections on relevant changes. Avoid treating summaries as the canonical record of permission.
- Validation: compare shared history, task-local contexts, and dependency-fed contexts with pinned constraints; seed omitted and stale constraints, contradictory evidence and compaction events; measure exact constraint retention, cross-agent consistency, duplicate work, quality and cost. Test context quality using Charcoal's [CAFE(S)](https://github.com/Sharper-Flow/charcoal/blob/main/.concord/docs/research/agentic-coding-context/17-context-quality-cafes.md) categories as qualitative review, not a validated score.
- Open: how to define relevance and freshness, resolve contradictory findings, and preserve the ability of children to challenge parent assumptions without flooding context.

### 17.4 Criterion 3 — Adaptive orchestration

**Question:** What represents the execution strategy and what can change during a run?

- COS vs GAD contrast: the former regenerates a whole script between bounded rounds, the latter grows dependencies during task execution. They suggest distinct adaptation granularity. [Planning as graphs](https://www.sciencedirect.com/science/article/pii/S0957417426026850) is an additional lead for branching/failure recovery; reported SWE-bench Lite result 51% vs 38% CoT and 37% ReAct. Full methodology and publication chronology still need review.
- [Claude Code Dynamic Workflows](https://code.claude.com/docs/en/workflows) documents generated JS, schema-checked agent outputs, concurrency limits and resume, but no general mid-run user-input stage; human sign-off may require separate workflows. This is a concrete product comparator for executable orchestration, not proof of self-evolution.
- Candidate design alternatives: generated general-purpose code inside restricted runtime; typed declarative graph/IR interpreted by a fixed scheduler; composable loop contracts compiled to a program; hybrid code and graph. Graph representations may make dependency reasoning easier; code may express dynamic control more naturally. Avoid committing to a language or host prematurely.
- Mechanisms to evaluate: preflight checks of allowed capability calls, type/schema checks, budget propagation, dependency validity, cancellation, safe resume, deterministic replay of completed observations, idempotency or compensating recovery for mutating actions, and versioned execution traces. A journal alone does not prove side effects are safe to replay.
- Failure modes: generated workflow bugs, unsafe actions, replayed mutations, infinite loops, divergent sibling state, silent completion, script replacement that loses evidence. Keep policy checks outside the generated code; validate new code before admitting it; distinguish in-progress/invalidated/accepted work.
- Validation: same tasks under static workflow, growing graph, regenerated script and simple baseline; simulate interruption and partial completion; compare recoverability, auditability, resource usage, user review and integration correctness. Test forbidden actions and attempts to bypass gates adversarially.
- Open: whether local graph edits vs full program regeneration vs both; whether a typed IR is required; how to keep a human-reviewable account of dynamic execution.

### 17.5 Criterion 4 — Dynamic delegation

**Question:** Which capabilities are recruited, when, and with what authority?

- [ASAD](https://arxiv.org/html/2610.00629) (Sep 30) explores task-dependent team configuration for debugging. Treat author-reported improvement as specific to its bug benchmarks.
- [Delegent](https://arxiv.org/html/2611.33098v1) (Nov 24) shows the value of bounded cheaper-model legwork while a stronger model retains substantive coding ownership. [Repo](https://github.com/castorini/delegent). [Training-free delegation](https://arxiv.org/html/2612.02273v1) (Dec 1) explores read-only ephemeral delegates without fixed roles and reports cost savings dependent on task and orchestrator. No statistically significant difference is not proof of equivalence.
- Candidate: capability catalog with tool access, permitted action types, result schema, model capability profile and cost envelope. Delegate a bounded assignment, not a fixed job title. Distinguish helper calls (research/test/lookup), write-authorized implementation tasks, verification tasks, and a child workflow with authority to delegate. Different functions may be performed by the same model; independent review requires independent evidence and attention to correlated errors.
- Failure modes: delegating work that requires unavailable context, wrong tool authority, overconfident reports, extra agents costing more than they save, copying their mistakes into shared knowledge. Validate evidence and check assignment boundaries; escalate when blocked or contradictory instead of silently narrowing scope.
- Validation: compare same-model delegates, heterogeneous delegates, deterministic tools, and no delegation; separate read-only from write-heavy tasks; measure per-task total cost, correctness, latency, integration, and escalation accuracy. Track which subtasks the stronger model actually takes back and why.
- Open: model-capability measurement by task shape; delegation criteria independent of brand/model names; how to grant temporary authority safely and route failed child work upward.

### 17.6 Criterion 5 — Evidence-driven replanning

**Question:** How do we know whether to retry a task, change its decomposition, revise architecture, or change the harness itself?

- [COS](https://arxiv.org/html/2612.03504) §3.4 offers intra-task orchestration revision; its retained reviewed findings are separate from generated coordination code. [TTHE v3](https://arxiv.org/html/2607.08124v3) §5 and App. H: on 40 selected difficult SWE-bench Verified tasks, average success over three runs rises from 21.67% (fixed harness) to 34.17% (evolved harness); selection/execution uses more computation and proxy signals. This is not a whole-benchmark score. [HarnessEvolve](https://arxiv.org/html/2609.00829) proposes reference-guided diagnosis, quality checks and regression gates for reusable changes. Its dependence on known reference answers limits direct use on novel work. [JIT-Agent](https://arxiv.org/html/2608.25593) introduces task-adaptive synthesis plus cross-task learning, with a trained helper rather than an untrained generalist alone.
- Candidate distinction: retry unchanged action only for transient failures; repair local execution when a localized defect is identified; revise orchestration when scheduling/context/decomposition caused failure; reopen architectural decisions when implementation contradicts a premise; reopen user intent only through authorized collaboration. Evidence reports should name the contradicted assumption, artifact/source revision, affected scope, plausible cause, alternative and recommended next action.
- State model to investigate: evidence and decisions form a provenance graph; changes can invalidate dependent artifacts, approvals and tasks without discarding independent findings. Each revision has a cause, diff, authority and recovery boundary. Use bounded loops and retain best validated checkpoints rather than assuming last attempt is best. No automatic change to acceptance criteria merely to pass a check.
- Failure modes: proxy reward hacking, escalating all failures into redesign, stale evidence, catastrophic forgetting, repeating failed strategies, false attribution, regressing correct earlier outputs. Keep a separate trusted validator, compare against prior accepted state and require regression/holdout evidence for reusable changes.
- Validation: inject false architectural assumptions and broken task ordering; compare fixed retries, local rewrites and regeneration under equal total compute; distinguish correct->incorrect regressions from recoveries. For cross-task improvement use temporal/repository holdouts, repeated trials, rollback and no access to final evaluation answers.
- Open: how to identify orchestration-level failures reliably; how to distinguish negative evidence from noisy tests; how much autonomy to grant intra-task versus reusable harness changes.

### 17.7 Criterion 6 — Verification and escalation

**Question:** How does the system know it is right, recognize uncertainty, and route consequential exceptions?

- [On the Risks of using LLM-Generated Tests for Regression Testing](https://arxiv.org/abs/2610.11835) (Oct 8): in 145 merged PRs across SciPy, Qiskit and pandas, 8–17% of generated tests enforced faults, versus 2.4–4.8% revealing faults. Study concerns tests generated from existing implementations, not all TDD or all agent-generated tests. [Charcoal test strategy](https://github.com/Sharper-Flow/charcoal/blob/main/.concord/docs/research/agentic-coding-context/15-test-strategy.md) separates acceptance evidence from implementer tests; its exact ownership prescription is judgment, not proven optimal. [Toward Information-Aware and Verifiable Agentic Systems for Software Engineering](https://arxiv.org/abs/2612.03971) (Dec 2) identifies information/verification as industrial barriers based on a review and interviews, but its proposed architecture evaluation remains ongoing.
- Candidate: separate checks of workflow legality, decision premises, implementation correctness, architecture invariants and product intent. Use deterministic checks when available; independent semantic evidence review for non-executable concerns; human escalation for unresolved high-consequence choices. Protect accepted tests and policies from the worker whose output is judged. TDD, Gherkin, property tests, integration checks and formal verification are alternatives/complements, not universal mandatory sequences.
- Define evidence outcomes: supported, contradicted, insufficient/unknown, invalidated, blocked. Escalation includes uncertainty and relevant alternatives; receiving authority decides, not merely endorses. Track useful exploration separately from stagnation. Earlier [Graphectory](https://dl.acm.org/doi/full/10.1145/3798271) and [Same Signal, Different Semantics](https://arxiv.org/abs/2605.18332) motivate harness-calibrated monitoring, not universal turn-count heuristics.
- Failure modes: self-confirming tests, semantic reviewer agreement on false premises, test tampering, false pass after timeout, repeated failure escalation with no new evidence, unrecognized ambiguity. Fail closed on unverified consequential actions; mark incomplete work as incomplete; ensure human decisions remain traceable.
- Validation: compare self-review vs independent verifier vs protected acceptance oracle with seeded defects; measure false accepts, false rejects, missed constraints, inappropriate escalation, unnecessary human interrupts, and escaped defects. Examine TDD/Gherkin specifically on known behavior versus exploratory work. A test suite cannot settle what the stakeholder actually wants.
- Open: who owns acceptance criteria and changes; thresholds for human versus stronger-model escalation; when semantic review is adequate; how to verify architecture and UX in non-binary settings.

### 17.8 Criterion 7 — Harness-model interaction

**Question:** Which work belongs to deterministic infrastructure, cheap models, stronger models or humans?

- [Pairing Matters](https://arxiv.org/html/2610.32131) (Oct 23): 3 lightweight models x 6 open-source harnesses x 100 tasks = 1,800 runs; up to 44 percentage points resolution spread for the same model across harnesses, >20x charged-token efficiency difference among some model-directed loop pairings. Results are configuration-specific, not evidence of an universally superior harness.
- [Who Should Own the Loop?](https://doi.org/10.1145/3843282.3844442) (Oct 8) from previous search: decomposes localization, executable reproduction and patching; small models may improve when relieved of global control. DOI failed to open in current browser; prior extracted numbers remain reviewer-reported until source is independently rechecked. [Delegent](https://arxiv.org/html/2611.33098v1) reports frontier spend reduction, not all-in infrastructure cost. [Timeout cascades](https://arxiv.org/html/2611.24324v1) (Nov 18, earlier search) offers small-first escalation but trades latency for cheaper computation.
- Candidate responsibility partition: deterministic scheduler/state/permissions/budgets/checks; cheaper models for bounded retrieval, extraction, targeted experiments and sufficiently specified edits; stronger reasoning for ambiguous architecture, diagnosis and integration; humans for authoritative product choices. This is a starting hypothesis, not a fixed model hierarchy; model capability and task requirements should govern allocation. Keep local/cloud hosting neutral.
- Failure modes: underpowered workers misdiagnose tasks; harness over-constrains capable agents; delegation increases context reconstruction and expensive repair; price savings shift cost to local hardware or time; evaluation optimizes pass rate rather than accepted quality.
- Validation: factorial study of model class x harness x task type; ablate deterministic assistance and context; include stronger-only, cheap-only, strong-led cheap delegation and cheap-first escalation; measure total cost per accepted outcome, not cost per call. Include wall time, retries, verification, human labor, hardware and orchestration search cost. Preserve quality constraints and assess uncertainty with repetitions.
- Open: how to discover capability limits from outcomes without assuming confidence is reliable; which tasks small models can own end to end; when dynamic generation is worth its own overhead. No named model selection yet.

### 17.9 Criterion 8 — Intent preservation

**Question:** How does an evolving system retain user intent, authority and rationale while remaining open to change?

- [ReqClarifyBench](https://arxiv.org/html/2610.13022v1) (Oct 9), Table 5: MiniAppBench score 0.451 from bare intent, 0.543 from a direct requirements draft, 0.943 from a clarified draft. GameCraft and WebGen also improve. Simulated stakeholders and a single coding model limit transfer. [Interactive Prompting Assistant](https://arxiv.org/html/2611.35585) (Nov 26) separates low-cost monitoring of emerging ambiguity from more expensive question generation; simulated prompt-author evaluation, not real collaborative engineering proof. Treat any connection to Jev as a separate research hypothesis. [CAFE(S)](https://doi.org/10.1145/3847288) and [intent debt](https://arxiv.org/abs/2603.22106) provide conceptual foundations. Compaction evidence in §17.3 strengthens the need for durable authority records.
- Candidate: versioned, canonical intent records containing outcome, rationale, binding constraints/exclusions, nonfunctional requirements, acceptance evidence, assumptions, unresolved questions, decision owner and approval scope. Evidence and evolving design reference these records rather than silently overwriting them. Every child task inherits relevant binding rules plus root goal; summaries are projections and never independently grant authority. Preserve original wording where paraphrase changes meaning. Intentionally distinguish hypotheses from approved requirements.
- Failure modes: missing tacit knowledge, accidental freezing of tentative requirements, contradiction between original goal and child scope, stale/compacted approval, user changes lost in parallel work, false claims that user confirmed an inference. Mutual discovery and independent assumption checking are required initially and continuously; high confidence does not substitute for foundational verification. Trace explicit revisions and invalidate dependent work only as needed.
- Validation: compare bare intent, drafted requirements and interactive mutual discovery on ambiguous realistic work; measure discovered omissions, user burden, requirements alignment and acceptance; inject changed user constraints mid-run, interrupted sessions and contradictory local documentation; measure survival, correct propagation, stale-decision detection and authorized changes.
- Open: minimal sufficient intake by problem shape; how to reconcile conflicting stakeholder views; what qualifies as approved intent vs provisional belief; how to support discovery without turning the specification into a frozen production order.

### 17.10 Cross-criterion synthesis and experimental sequence

**Highest-leverage hypothesis:** self-evolving orchestration can only remain coherent when intent, authority and evidence persist independently of mutable orchestration. This is a design proposition supported by converging leads, not demonstrated end-to-end.

| Dependency | Why it matters |
|---|---|
| 8 -> 1,2,4 | Children need stable root intent and bounded authority before delegation/context projections can preserve it. |
| 2 + 8 -> 5 | Replanning requires reliable state and evidence, not merely a new generated script. |
| 6 -> 3,5 | Adaptation needs trustworthy checks; policy/approval must not be rewritten by the adapted program. |
| 1 + 2 + 4 -> 7 | Task shape, contextual sufficiency and delegation boundaries determine small-model viability. |
| 3 -> 1,4,5 | Executable control provides composition, scheduling, escalation and revision mechanics. |
| 7 -> all | Model/harness pairing affects empirical outcomes; architecture should be validated with intended model classes. |

These are design dependencies, not sequential SDLC stages. Test four broad task shapes (greenfield, feature extension, diagnosis/optimization, cross-repository migration), with smaller straightforward tasks included as counterexamples. Begin with a simple single-agent baseline, add bounded delegation, goal-scoped contexts, dynamic execution, then evidence-driven reconfiguration in controlled ablations. Measure quality per total resource cost and escaped defects; do not optimize throughput alone. Compare architecture-in-the-loop versus fully upfront specs under matched requirements, including cases where early binding constraints are necessary. Track human acceptance and rationale preservation. No code changes or repository writes performed in this research pass.

**Research limitations:** Most sources are preprints, author-reported benchmarks or vendor documentation. Source sections were reviewed, not all full papers or repositories audited. Public repository pages for JIT, TTHE, Delegent and compaction were verified; code not executed. Older antecedents retained for lineage. A separate Exa deep-research run was initiated for cross-checking all eight and subsequently completed; see §18 for the returned findings and limitations. The initial pass already yields actionable research hypotheses but resolves 0/8 final design questions.

## 18. Deep-research cross-check — completed Exa run (2026-12-08)

Run completed with 60 searches and $0.50 reported cost; stop reason was iteration limit reached, not exhaustive coverage. Output confidence was medium. The research service inspected additional sources and repository material. The entries below distinguish independently re-opened primary sections from service-reported implementation details; no experiment was rerun. Preserve all earlier questions and counterevidence.

### 18.1 HIGHLIGHTED — COS paper and repository

- Paper: [Code as Orchestration](https://arxiv.org/html/2612.03504), Dec 2, §§3.2–3.4 and 4.3, App. C/D. Primary sections reopened and metrics checked. Source repository now located and its landing page independently opened: [yiranz624/COS](https://github.com/yiranz624/COS). The repository packages Rolechange V6. Do not equate its default strategy with the generated-code strategy or assume every repository feature reproduces the paper's setup.
- Further source inspection targets: [orchestration directory](https://github.com/yiranz624/COS/tree/main/agent_harness/orchestration), [generated code validator](https://github.com/yiranz624/COS/blob/main/agent_harness/orchestration/generated_code.py), [runtime](https://github.com/yiranz624/COS/blob/main/agent_harness/orchestration/runtime.py). The research service reports restricted Python/AST validation, fake-context preflight, limited builtins, bounded concurrency/job/depth, and explicit caveats about generated-source sandboxing and in-memory state. Direct browser access to these code paths failed on this pass; treat those details as reviewer-reported pending direct inspection, not verified runtime security or restart durability. First-public repository date is not established. No code executed.
- Paper's four matched-backbone benchmark results are 89.65% BrowseComp, 87% FrontierScience-Olympiad, 53.33% FrontierScience-Research, 78% xbench-2510. It ties best FSO and trails DeepSeek Harness on xbench (79%). Research/science only, not a software-delivery evaluation.

**Critical counterevidence: evolution can introduce regressions.** Primary table 3 and appendices C/D, 50 BrowseComp items, final valid-attempt token/time means:

| Maximum orchestration rounds | Accuracy | Mean tokens | Mean method time |
|---:|---:|---:|---:|
| 1 | 64% | 2.60M | 30.30 min |
| 3 | 72% | 4.51M | 53.16 min |
| 5 | 74% | 5.88M | 71.65 min |

One to three rounds recovers eight wrong answers but four previously correct answers become wrong. These are paired condition outcomes, not proof that a given run erased its own previously correct intermediate answer. In the three-round condition 7 of 39 approved answers are benchmark-incorrect. Giving the completion assessor the script lowers accuracy (72% to 68%). Execution conditions differed across runs. Conclusions: budget and stopping policies matter; acceptance is fallible; keep independent outcome evidence and compare revisions to prior accepted state. Source: [COS §4.3, App. C/D](https://arxiv.org/html/2612.03504). Do not conflate ablation with headline accuracy.

### 18.2 Additional research leads by criterion

| Lead and date | Criteria | Contribution / boundary |
|---|---|---|
| [TaReD](https://arxiv.org/abs/2610.11268), Oct 8; [code](https://github.com/WeiXiang-Mao/TaReD) | 1,4 | Capability-aware recursive decomposition; tool-use evidence, not repository repair. Missing capabilities still block some work. Reviewer-reported; full primary check pending. |
| [FRACTAL](https://arxiv.org/html/2610.22561), Oct 15 | 1,2,4,6 | Self-similar nodes, communication contracts, convergence/depth arguments. Primary document reopened; proposal/theory rather than empirically validated architecture. Restrictive communication may hide valuable discoveries. |
| [EvoSteer](https://arxiv.org/html/2609.38661), Sep 29, Oct revision; [code](https://github.com/beita6969/evosteer) | 3,4,5 | Online graph orchestration and skill admission, a distinct adaptation mechanism. Primary document reopened; trained graph policy and evidence transfer need deeper review. |
| [MASH](https://arxiv.org/html/2611.38998), Nov 28, Dec 2 v2 | 3,5,7 | Failure diagnosis and bounded revisions at node, edge and graph levels, staged candidate filtering. Primary document reopened. Offline harness optimization, not unrestricted same-task program evolution. |
| [Harnesses That Improve Themselves](https://arxiv.org/html/2611.22299), Nov 17 | 3,5,7 | Explicit distinction between inner agent loop and outer harness-improvement loop. Modular patches and guarded promotion vs full rewrite; small selected SWE-bench Lite evaluation, not universal result. Primary text reopened. |
| [HARNESS-SHIFT](https://arxiv.org/html/2612.06385), Dec 3 | 5,6 | Diagnostic disagreement and protected fallback; retrospective replay may not imply prospective task success. Reviewer reports simple comparator matches active policy; primary check pending. |
| [COVENANT](https://arxiv.org/html/2607.25400), Jul 28 (foundation) | 3,6,8 | Controller-enforced workflow; reviewer reports improved aggregate success but worse misalignment in one domain. Procedural compliance != intent correctness. Primary check pending. |
| [Persistent Recursive Worlds / EvoX Genesis](https://arxiv.org/html/2608.10450), Aug 11 | 1,2,5,8 | Persistent artifacts, isolated worktrees and long-horizon software cases; not controlled proof of recursion superiority. Reviewer-reported; primary check pending. |
| [Harness-of-Harness](https://arxiv.org/abs/2609.01481), Sep 1; [HoH-lite](https://github.com/Flesymeb/HarnessOfHarness) | 1,5,6 | Long-running artifact improvement in a fixed role loop; do not label it self-modifying orchestration. Public lite release may not replicate experiments. Reviewer-reported. |
| [Self-Organizing Agent Teams](https://arxiv.org/abs/2609.22682), Sep 19 | 4,5,7 | Learns reusable collaboration protocols, distinct from per-task decomposition. Non-SWE evidence. Reviewer-reported. |
| [CoEvo-RSI](https://arxiv.org/html/2612.06756), Dec 4 | 5,7 | Joint model-weight and harness evolution. Separate intervention class, not evidence for cheap weight-frozen models alone. Reviewer-reported. |

### 18.3 Refined central hypothesis and next questions

**Three architectural planes:** product being built; mutable orchestration program; trusted runtime. Keep persistent intent, evidence and artifact lineage independently addressable. These planes need not imply three services or fixed agent roles. COS and GAD offer precedents for bounded change, not a complete production security model. Reusable harness evolution should be a separate, regression-gated change process, not automatically granted to a task script.

The most important next comparisons: (1) generated executable code versus typed dynamic graph versus hybrid; (2) local graph edit versus full regeneration versus no evolution; (3) inner-task evolution versus offline/online cross-task harness improvement; (4) model-written delegation versus harness-owned decomposition; (5) scoped context versus lost intent; (6) independent acceptance versus self-confirming tests. Include counterexamples and simpler baselines. Preserve the user's direction without mistaking it for proof of efficacy.

**Status: all eight criteria have an initial deep-research pass; none resolved.** Additional primary checks and implementation audits remain open, especially for recently surfaced leads and the specific COS code paths. Decision models remain a separate track; Concord evaluation deferred. No repositories edited. Exa tool spend for this pass: $0.50 reported; other tool costs not available in this result.

---

<a id="source-3"></a>

## Appendix 3. Deep research report with recovered source links

> Recovered text export from the uploaded deep research attachment. This is a new portable export, not the original standalone Markdown file. Citation links come from retained attachment metadata; research claims were not rechecked. Statements below about creating or preserving other files are historical report text and do not establish that those originals were recovered.

# TurboGoost deep research round: orchestration, harness evolution, and the eight required criteria

## What changed in this research round

The strongest correction from this pass is that **TurboGoost should not use “conceptual match” as a proxy for architectural credibility**. The most useful anchors for the eventual system are now production systems and controlled software-engineering studies; very recent papers such as COS, GAD, EvoSteer, JIT-Agent, MASH, Delegent, and BOAD remain valuable primarily for the *mechanisms they expose*. That separation matters because an official research repository can still be an immature engineering artifact. For comparison, `openai/codex` was actively developed on December 8, 2026 and GitHub showed roughly 138k stars and 22k forks; Anthropic's Claude Code repository showed roughly 159k stars and 25k forks. Microsoft, meanwhile, archived AutoGen in November 2026 and explicitly directs new users toward Microsoft Agent Framework. ([openai repositories · GitHub](https://github.com/orgs/openai/repositories?utm_source=chatgpt.com); [anthropics repositories · GitHub](https://github.com/orgs/anthropics/repositories?utm_source=chatgpt.com); [GitHub - microsoft/autogen: A programming framework for agentic AI · GitHub](https://github.com/microsoft/autogen?utm_source=chatgpt.com); [GitHub - microsoft/agent-framework: A framework for building, orchestrating and deploying AI agents and multi-agent workflows with support for Python and .NET. · GitHub](https://github.com/microsoft/agent-framework?WT.mc_id=M365-MVP-5003693&utm_source=chatgpt.com))

The most important production anchor I found is OpenAI's February 2026 harness-engineering report. OpenAI describes a real internal product built with no manually written code, on the order of a million lines, roughly 1,500 merged pull requests over five months, daily internal users, isolated per-worktree application environments, agent-readable logs/metrics/UI, automated tests and review, recovery loops, and human escalation. Their conclusion is highly aligned with where our research has been heading: as coding agents become more capable, engineering effort shifts toward **environment design, scaffolding, feedback loops, and control systems** rather than simply asking the model to code better. ([Harness engineering: leveraging Codex in an agent-first world | OpenAI](https://openai.com/index/harness-engineering/?trk=article-ssr-frontend-pulse_x-social-details_comments-action_comment-text&utm_source=chatgpt.com))

OpenAI then built Symphony to turn a project-management board into a control plane where open tasks receive agents and humans review outcomes. Their later Codex-platform work explicitly separates the reusable agent loop from the surrounding application and reports that harness design can materially change model performance. ([An open-source spec for Codex orchestration: Symphony. | OpenAI](https://openai.com/index/open-source-codex-orchestration-symphony/?video=1186371009&utm_source=chatgpt.com); [Codex as a platform: build on the open agent harness | OpenAI Developers](https://developers.openai.com/blog/codex-as-a-platform?utm_source=chatgpt.com)) Anthropic independently reaches a similar system-level conclusion: it uses clean-context subagents, context compaction, external notes/memory, hooks, checkpoints, and permissions, while cautioning that multi-agent coordination is expensive and that **coding contains fewer genuinely parallelizable subtasks than research**. ([Effective context engineering for AI agents \ Anthropic](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents?utm_source=chatgpt.com); [How we built our multi-agent research system \ Anthropic](https://www.anthropic.com/research/multi-agent-research-system?trk=article-ssr-frontend-pulse_little-text-block&utm_source=chatgpt.com); [Enabling Claude Code to work more autonomously \ Anthropic](https://www.anthropic.com/news/enabling-claude-code-to-work-more-autonomously?utm_source=chatgpt.com))

That gives us a much firmer evidence hierarchy: **production harnesses tell us what survives contact with real engineering; recent orchestration papers tell us which new mechanisms are worth experimentally adding.**

## Code as orchestration and the actual self-evolution lineage

The lineage is clearer now, and it is more nuanced than “systems gradually became self-evolving.”

An early foundation is GPTSwarm, which represented agents as computational graphs whose node prompts and graph connectivity could be optimized. The graph itself became an engineering surface, but optimization occurred outside an unfinished task rather than continuously rewriting the current execution. ([Language Agents as Optimizable Graphs](https://arxiv.org/abs/2402.16823?utm_source=chatgpt.com)) In 2025, *Multi-Agent Collaboration via Evolving Orchestration* moved toward dynamic execution by training a centralized “puppeteer” to sequence agents according to evolving task state. Again, however, what evolves is primarily the orchestrator policy rather than an explicit workflow program being rewritten inside the current run. ([Multi-Agent Collaboration via Evolving Orchestration](https://arxiv.org/abs/2505.19591?utm_source=chatgpt.com))

Production systems such as Magentic-One add dynamic planning, progress tracking, delegation, and replanning. Microsoft now exposes that pattern through Microsoft Agent Framework, but importantly its documentation says it is **untested how well Magentic orchestration generalizes outside the original Magentic-One design**. This is a useful reminder that dynamic orchestration is not automatically superior merely because it is adaptive. ([Magentic-One: A Generalist Multi-Agent System for Solving Complex Tasks - Microsoft Research](https://www.microsoft.com/en-us/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks/?utm_source=chatgpt.com); [Microsoft Agent Framework Workflows Orchestrations - Magentic | Microsoft Learn](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/magentic?utm_source=chatgpt.com))

A separate 2026 branch treats the **harness itself as mutable software**. Meta-Harness searches over harness code using candidate source, execution traces, and scores; Self-Harness mines failures, proposes minimal changes, and admits edits only after regression testing; HarnessFlow uses MCTS-guided refinement of executable harnesses; and MASH diagnoses failures across node, handoff, and graph levels and proposes coordinated harness constraints. These are primarily **outer-loop or cross-task evolution mechanisms**, not necessarily changes to the workflow while the same unfinished software task is executing. ([Meta-Harness: End-to-End Optimization of Model Harnesses](https://arxiv.org/abs/2603.28052?utm_source=chatgpt.com); [Self-Harness: Harnesses That Improve Themselves](https://arxiv.org/abs/2606.09498?utm_source=chatgpt.com); [HarnessFlow: MCTS-Guided Harness Optimization for LLM Agents](https://arxiv.org/abs/2611.06254?utm_source=chatgpt.com); [Multi-Agent Harness Optimization Across Node, Edge, and Graph](https://arxiv.org/abs/2611.38998?utm_source=chatgpt.com))

JIT-Agent moves closer to our selected direction by generating a task-specific executable harness from four composable categories—memory, planning, action, and capability orchestration—and updating an archive of prior harness configurations. Its public implementation has materially more adoption than COS's tiny new repository; one indexed GitHub result showed 486 stars. But its evaluation spans general agent benchmarks rather than demonstrating professional end-to-end software delivery. ([JIT-Agent: Scaling Harness Intelligence via Just-in-Time Harness Evolution](https://arxiv.org/abs/2608.25593?utm_source=chatgpt.com); [GitHub - bingreeky/JIT: JIT-Agent · GitHub](https://github.com/bingreeky/JIT?utm_source=chatgpt.com))

EvoSteer is more directly relevant to **same-task self-evolution**: its orchestrator repairs a running communication graph while execution is underway, using execution features and a learned value estimate rather than waiting for the whole trajectory to end. ([EvoSteer: Online Self-Evolving Graph Orchestration via Reference-Anchored Credit Assignment](https://arxiv.org/abs/2609.38661?utm_source=chatgpt.com)) GAD takes a different route: workers grow an execution graph of subtasks and dependencies as evidence emerges, with goal information and dependency-scoped context propagated through the graph. ([Goal-Aware Dynamic Multi-Agent Collaboration for Long-Horizon Tasks](https://arxiv.org/abs/2610.39193?utm_source=chatgpt.com))

COS is currently the clearest expression of the phrase **code as orchestration**: it represents agent invocation, control flow, and information exchange as executable scripts; executes those scripts; examines the trace; retains reviewed facts; and can regenerate the orchestration script if accumulated evidence does not support the answer. ([Code as Orchestration: Self-Evolving Multi-Agent Collaboration through Executable Scripts](https://arxiv.org/abs/2612.03504?utm_source=chatgpt.com)) But the distinction you raised earlier remains crucial: it is a December 2, 2026 research artifact evaluated on deep-research and scientific-reasoning benchmarks, not a mature professional software-engineering runtime. Its mechanism is important; its repository is not an architecture we should copy wholesale. ([Code as Orchestration: Self-Evolving Multi-Agent Collaboration through Executable Scripts](https://arxiv.org/abs/2612.03504?utm_source=chatgpt.com); [Code as Orchestration: Self-Evolving Multi-Agent Collaboration through Executable Scripts](https://borowiecki.dev/pdf/2612.03504?utm_source=chatgpt.com#page=29))

The research therefore supports keeping five intervention classes separate:

**intra-task graph mutation → intra-task executable-script regeneration → cross-task harness evolution → product/software architecture evolution → model-weight training.**

Those mechanisms may interact, but evidence for one does not validate the others.

## Findings across the eight mandatory criteria

**Recursive decomposition** now has stronger counterevidence as well as supporting evidence. BOAD reports gains from automatically discovered hierarchical SWE-agent teams, but it remains a small research implementation. More importantly, a controlled October 2026 study of coding-agent teams found that additional workers were most valuable during **planning**; cheap planning workers recovered a meaningful portion of the benefit of all-strong teams, whereas cheap implementers reduced reward, and teams cost three to seven times as much as solo execution. ([BOAD: Discovering Hierarchical Software Engineering Agents via Bandit Optimization](https://arxiv.org/abs/2512.23631?utm_source=chatgpt.com); [Scaling Inference-Time Compute with Teams of Coding Agents](https://arxiv.org/abs/2610.17471?utm_source=chatgpt.com)) Anthropic's production experience independently warns that coding has fewer independent branches than research. ([How we built our multi-agent research system \ Anthropic](https://www.anthropic.com/research/multi-agent-research-system?trk=article-ssr-frontend-pulse_little-text-block&utm_source=chatgpt.com)) The emerging answer is therefore not “recursively spawn agents,” but **bounded, evidence-triggered recursion**: create another scope only when uncertainty, dependency structure, or parallelizable discovery justifies it.

**Context isolation** is becoming one of the strongest-supported principles. Anthropic recommends specialized subagents with clean context windows and condensed handoffs; its production system also stores work externally so large subagent artifacts need not be serialized through the coordinator. ([Effective context engineering for AI agents \ Anthropic](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents?utm_source=chatgpt.com); [How we built our multi-agent research system \ Anthropic](https://www.anthropic.com/research/multi-agent-research-system?trk=article-ssr-frontend-pulse_little-text-block&utm_source=chatgpt.com)) LongHorizon-Harness goes further by maintaining task state outside the executor's growing conversation and admitting state changes only after an independent audit. ([LongHorizon-Harness: Advancing Long-Horizon Agents for Real-World Tasks](https://arxiv.org/abs/2608.01964?utm_source=chatgpt.com)) At the same time, recent SWE research shows that context manipulation is not generically beneficial: *Beyond the Model* found that generic context compression can hurt repository-generation tasks, and AttnCompress explicitly argues that simple recency deletion or summarization can remove exact details—paths, identifiers, errors—that become critical after a debugging hypothesis changes. ([Beyond the Model: Demystifying Harness Effects in Software Engineering Agents](https://arxiv.org/abs/2609.32459?utm_source=chatgpt.com); [AttnCompress: Dynamic Attention-Guided Trajectory Compression for Software Engineering Agents](https://arxiv.org/pdf/2609.08318?utm_source=chatgpt.com#page=6)) The design target should therefore be **dependency-aware context projection backed by durable external state**, not “short context” by itself.

**Adaptive orchestration** has several credible mechanism families rather than one winner. Microsoft uses a manager that dynamically selects agents; GAD grows a dependency graph; EvoSteer repairs a running graph; JIT-Agent generates a task-specific harness; COS regenerates executable orchestration code. ([Microsoft Agent Framework Workflows Orchestrations - Magentic | Microsoft Learn](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/magentic?utm_source=chatgpt.com); [Goal-Aware Dynamic Multi-Agent Collaboration for Long-Horizon Tasks](https://arxiv.org/abs/2610.39193?utm_source=chatgpt.com); [EvoSteer: Online Self-Evolving Graph Orchestration via Reference-Anchored Credit Assignment](https://arxiv.org/abs/2609.38661?utm_source=chatgpt.com); [JIT-Agent: Scaling Harness Intelligence via Just-in-Time Harness Evolution](https://arxiv.org/abs/2608.25593?utm_source=chatgpt.com); [Code as Orchestration: Self-Evolving Multi-Agent Collaboration through Executable Scripts](https://arxiv.org/abs/2612.03504?utm_source=chatgpt.com)) The strongest architectural hypothesis from comparing them is a **typed executable representation under a trusted runtime**, rather than unconstrained code generation. Typed nodes and edges can carry identity, dependencies, authority, budgets, and acceptance rules while bounded executable code handles local control logic. This is an inference from the combined evidence, not something any single cited system proves. ([Guardrails and human review | OpenAI API](https://developers.openai.com/api/docs/guides/agents/guardrails-approvals?site_locale=en&utm_source=chatgpt.com); [Code as Orchestration: Self-Evolving Multi-Agent Collaboration through Executable Scripts](https://arxiv.org/abs/2612.03504?utm_source=chatgpt.com); [LongHorizon-Harness: Advancing Long-Horizon Agents for Real-World Tasks](https://arxiv.org/abs/2608.01964?utm_source=chatgpt.com))

**Dynamic delegation** has become much more concrete. Delegent keeps the frontier model in charge while delegating focused investigation, testing, and corpus-search subtasks to smaller local models; the authors report a 67% reduction in frontier-model coding cost with a 27B model and roughly the same reduction even with a 2B model in their coding setting, without reported task-performance loss. ([Delegent: A Multi-Agent Harness That Reduces Cost without Sacrificing Performance](https://arxiv.org/abs/2611.33098?utm_source=chatgpt.com)) But the coding-team study shows why we should not generalize this into “small models can do everything”: cheap planners helped; cheap implementers hurt. ([Scaling Inference-Time Compute with Teams of Coding Agents](https://arxiv.org/abs/2610.17471?utm_source=chatgpt.com)) That points toward **capability- and risk-based delegation**, with lower-cost models first used for exploration, evidence gathering, test/log triage, bounded planning, structured extraction, and similar constrained work.

**Evidence-driven replanning** has unusually strong convergence across production and research systems. Meta's production repair agent feeds static-analysis and test failures back into execution; Magentic-One explicitly replans after errors or lack of progress; LongHorizon-Harness only advances independently verified state; Self-Harness, Meta-Harness and MASH use failure traces to modify future harness behavior; EvoSteer and COS use evidence to alter the current task's execution structure. ([Agentic Program Repair from Test Failures at Scale: A Neuro-symbolic approach with static analysis and test execution feedback](https://arxiv.org/pdf/2507.18755?utm_source=chatgpt.com#page=1); [Magentic-One: A Generalist Multi-Agent System for Solving Complex Tasks - Microsoft Research](https://www.microsoft.com/en-us/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks/?utm_source=chatgpt.com); [LongHorizon-Harness: Advancing Long-Horizon Agents for Real-World Tasks](https://arxiv.org/abs/2608.01964?utm_source=chatgpt.com); [Self-Harness: Harnesses That Improve Themselves](https://arxiv.org/abs/2606.09498?utm_source=chatgpt.com); [Meta-Harness: End-to-End Optimization of Model Harnesses](https://arxiv.org/abs/2603.28052?utm_source=chatgpt.com); [Multi-Agent Harness Optimization Across Node, Edge, and Graph](https://arxiv.org/abs/2611.38998?utm_source=chatgpt.com); [EvoSteer: Online Self-Evolving Graph Orchestration via Reference-Anchored Credit Assignment](https://arxiv.org/abs/2609.38661?utm_source=chatgpt.com); [Code as Orchestration: Self-Evolving Multi-Agent Collaboration through Executable Scripts](https://arxiv.org/abs/2612.03504?utm_source=chatgpt.com)) The likely TurboGoost mechanism is therefore **incremental invalidation**: a failed assumption should invalidate the descendants that depend on it while preserving separately verified facts and artifacts, instead of globally restarting.

**Verification and escalation** is the criterion with the strongest production evidence. OpenAI describes tests, application driving, logs, traces, review and escalation; Meta combines tests and static analysis with a separate LLM judge and human landing review; LongHorizon-Harness uses a read-only auditor; OpenAI's Agents SDK distinguishes automatic guardrails from explicit human approvals for consequential actions. ([Harness engineering: leveraging Codex in an agent-first world | OpenAI](https://openai.com/index/harness-engineering/?trk=article-ssr-frontend-pulse_x-social-details_comments-action_comment-text&utm_source=chatgpt.com); [Agentic Program Repair from Test Failures at Scale: A Neuro-symbolic approach with static analysis and test execution feedback](https://arxiv.org/pdf/2507.18755?utm_source=chatgpt.com#page=1); [LongHorizon-Harness: Advancing Long-Horizon Agents for Real-World Tasks](https://arxiv.org/abs/2608.01964?utm_source=chatgpt.com); [Guardrails and human review | OpenAI API](https://developers.openai.com/api/docs/guides/agents/guardrails-approvals?site_locale=en&utm_source=chatgpt.com)) This also sharpens our TDD/Gherkin question: executable acceptance criteria are valuable **only insofar as their authority is independent of the implementation's mistaken interpretation**. A coding agent that invents both the requirement interpretation and the passing test can produce internally consistent evidence for the wrong thing. Gherkin is potentially useful as a traceable intent-to-check representation; its syntax itself is not the safeguard.

**Harness-model interaction** now has the best controlled evidence we have found so far. *Pairing Matters* ran six harnesses against three lightweight coding models across 100 SWE-bench Verified instances, producing 1,800 graded runs. For the same model, resolution rate differed by as much as **44 percentage points** across harnesses, harness rankings changed with the model, and token usage per successfully resolved task varied by more than **20×**. ([Pairing Matters: Performance, Failures, and Efficiency in Lightweight Coding Agents](https://arcxiv.org/abs/2610.32131?utm_source=chatgpt.com)) *Beyond the Model* independently reports that harness components interact with model capability and task shape; structured tools and task-specific subagents were among the more stable improvements, while generic context compression and general-purpose subagents could hurt some repository-generation settings. ([Beyond the Model: Demystifying Harness Effects in Software Engineering Agents](https://arxiv.org/abs/2609.32459?utm_source=chatgpt.com)) This directly supports our core hypothesis: **the useful unit of evaluation is model × harness × task type, not the model alone.**

**Intent preservation** is also moving from a vague principle toward concrete mechanisms. GAD explicitly carries the root goal and acceptance information through execution contexts. ([Goal-Aware Dynamic Multi-Agent Collaboration for Long-Horizon Tasks](https://arxiv.org/abs/2610.39193?utm_source=chatgpt.com)) TraceDev builds a graph linking requirements, design artifacts, and code and uses it as structured context. ([TraceDev: A Traceability-Driven Multi-agent Framework for Requirement-to-Code Development](https://arxiv.org/abs/2607.18886?utm_source=chatgpt.com)) A September 2026 empirical study found that increasing requirement-smell density was generally associated with lower functional correctness of LLM-generated implementations, reinforcing that input intent quality materially affects downstream correctness. ([On the Impact of Requirement Smells in LLM-Based Code Generation](https://arxiv.org/abs/2609.29208?utm_source=chatgpt.com)) ADR-Control takes a related architectural approach by elevating Architecture Decision Records from passive prose into retrieved, normalized, verified control artifacts with trace emission. ([# ADR-Control: Do LLM Coding Agents Follow Architectural Decisions?](https://aclanthology.org/2026.inlg-long.15.pdf?utm_source=chatgpt.com#page=1)) The likely requirement for TurboGoost is a **versioned, provenance-bearing intent model**—goals, constraints, acceptance criteria, assumptions, architecture decisions, and rationale—that orchestration reads but cannot silently redefine.

## Incremental architecture, mutual discovery, and acceptance

The new evidence supports our earlier distinction between exploratory implementation and production-intended implementation. OpenAI's production experience shows that coding agents copy and amplify the patterns already present in a repository, including poor ones; the team responded by encoding “golden principles” mechanically and running recurring cleanup agents rather than relying on prompt reminders. ([Harness engineering: leveraging Codex in an agent-first world | OpenAI](https://openai.com/index/harness-engineering/?trk=article-ssr-frontend-pulse_x-social-details_comments-action_comment-text&utm_source=chatgpt.com)) A 2026 architecture study separately demonstrates that changes in prompt wording can lead agents to produce structurally different architectures for the same task and argues for explicit decision records and architecture governance. ([Architecture Without Architects: How AI Coding Agents Shape Software Architecture](https://arxiv.org/abs/2604.04990?utm_source=chatgpt.com))

That makes **incremental architecture with mutual discovery** a stronger working model than either “design everything first” or “let the agent discover architecture while coding.” Architecture constrains production work; exploratory code exposes feasibility constraints; verification reveals incorrect assumptions; discoveries can reopen architectural decisions; and a changed decision should invalidate only dependent downstream work. ADR-Control is particularly relevant because it treats architectural decisions as active constraints rather than documentation that agents are expected to remember. ([# ADR-Control: Do LLM Coding Agents Follow Architectural Decisions?](https://aclanthology.org/2026.inlg-long.15.pdf?utm_source=chatgpt.com#page=1))

For acceptance, Meta's production loop is a useful concrete reference: test failures initiate the work; execution is grounded by static analysis and test feedback; a separate model evaluates the patch; a human reviews before landing. In its reported three-month deployment, 80% of generated fixes received review, and 31.5% of those reviewed fixes landed. ([Agentic Program Repair from Test Failures at Scale: A Neuro-symbolic approach with static analysis and test execution feedback](https://arxiv.org/pdf/2507.18755?utm_source=chatgpt.com#page=1)) This does not prove that TurboGoost should copy that pipeline, but it does show that a mature organization treats **implementation, evidence collection, acceptance judgment, and final authority as separable concerns**.

## Current architectural hypothesis and research status

The evidence now makes a **three-plane architecture** worth treating as the leading hypothesis:

**Durable intent and evidence** holds versioned goals, acceptance criteria, architectural decisions, assumptions, artifacts, provenance, and dependency relationships.

**Mutable executable orchestration** represents decomposition, dependencies, delegation, concurrency, sequencing, loops, retries, and replanning. This is where **code as orchestration** lives and where **same-task self-evolution** is allowed.

**Trusted runtime** owns permissions, worktree/sandbox isolation, tool contracts, budgets, checkpoints, verification gates, human approvals, rollback, and the rules for promoting an orchestration change.

This structure is an inference from the convergence between production harnesses, LongHorizon-Harness's independently maintained state, graph-based orchestration systems, and regression-gated self-harness work; it is **not yet a validated final TurboGoost architecture**. ([Harness engineering: leveraging Codex in an agent-first world | OpenAI](https://openai.com/index/harness-engineering/?trk=article-ssr-frontend-pulse_x-social-details_comments-action_comment-text&utm_source=chatgpt.com); [LongHorizon-Harness: Advancing Long-Horizon Agents for Real-World Tasks](https://arxiv.org/abs/2608.01964?utm_source=chatgpt.com); [Goal-Aware Dynamic Multi-Agent Collaboration for Long-Horizon Tasks](https://arxiv.org/abs/2610.39193?utm_source=chatgpt.com); [Self-Harness: Harnesses That Improve Themselves](https://arxiv.org/abs/2606.09498?utm_source=chatgpt.com))

The key boundary is now much clearer: **self-evolving orchestration may change how work is performed, but it should not have unilateral authority to redefine why the work exists, what counts as acceptance, or which safety boundaries govern it.** Cross-task harness evolution should also remain a separate outer loop with versioning and regression gates. COS itself provides evidence for this caution because additional evolution rounds increased aggregate performance in its ablation but also changed some previously correct outcomes into incorrect ones; self-evolution therefore needs stopping rules, comparison against prior accepted state, and rollback. ([Code as Orchestration: Self-Evolving Multi-Agent Collaboration through Executable Scripts](https://arxiv.org/abs/2612.03504?utm_source=chatgpt.com))

All eight required criteria now have a substantive evidence base, at least one failure mode or counterexample, a candidate mechanism family, and a falsifiable experiment. **None of the eight is closed yet.** The next research rounds should therefore spend less effort discovering similarly named frameworks and more effort on controlled contrasts: fixed orchestration versus local typed graph mutation versus full script regeneration; same-agent verification versus independent acceptance; and full-factorial model–harness comparisons using **cost per accepted change and escaped defects**, not just benchmark score or raw token spend. ([Pairing Matters: Performance, Failures, and Efficiency in Lightweight Coding Agents](https://arcxiv.org/abs/2610.32131?utm_source=chatgpt.com); [Scaling Inference-Time Compute with Teams of Coding Agents](https://arxiv.org/abs/2610.17471?utm_source=chatgpt.com); [Beyond the Model: Demystifying Harness Effects in Software Engineering Agents](https://arxiv.org/abs/2609.32459?utm_source=chatgpt.com))

I also preserved the previous notes and added this round's production anchors, lineage, evidence tiers, eight-criterion findings, failure modes, and experiment proposals. I can create and return project artifacts in this environment, but I do **not** have a tool here that can directly register these files as shared TurboGoost Project Sources; no GitHub or external repository was modified.

Updated deep research notebook — original linked file unavailable; recorded in UNAVAILABLE.csv

Updated living notes — original linked file unavailable; recorded in UNAVAILABLE.csv

Evidence ledger — original linked file unavailable; recorded in UNAVAILABLE.csv

Open research questions — original linked file unavailable; recorded in UNAVAILABLE.csv

This research round as a standalone report — original linked file unavailable; recorded in UNAVAILABLE.csv

---

<a id="source-4"></a>

## Appendix 4. Recursive decomposition

# Recursive decomposition: how work divides into nested scopes

Dec 9, 2026 · @Jon Redeker

## Critical lessons and patterns

Eight lessons to carry into TurboGoost's design. Evidence strength: **strong** means several independent studies or a venue-reviewed result that agree; **moderate** means one solid study or consistent practitioner reports; **weak** means anecdote or a single unreproduced report.

| # | Lesson | Evidence | Basis |
| --- | --- | --- | --- |
| 1 | Split only where pieces are weakly coupled. Tightly coupled, sequential work does worse when divided: −39% to −70% for every multi-agent variant on sequential planning, +80.8% on decomposable work. Gains also vanish once a single agent already scores above about 45%. | Strong | [Scaling Agent Systems](https://arxiv.org/abs/2512.08296) (260 configs); [SAIGE](https://arxiv.org/html/2609.19759); [ICLR 2026 noise model](https://proceedings.iclr.cc/paper_files/paper/2026/file/8d260043c9b1f0c0a97d0e1d5c225795-Paper-Conference.pdf) |
| 2 | Deeper trees cost more than they return on real tasks. In SAIGE's ablation, depth 1 beat depths 2 and 3 in every setting and used fewer tokens. Theory only needs depth for problems whose solutions are exponentially long. | Moderate | [SAIGE](https://arxiv.org/abs/2609.19759) ablation (one backbone, one harness); [Recursive Models](https://arxiv.org/html/2603.02112) for the theory |
| 3 | Unbounded recursion is a real incident class, so the harness must enforce depth, fan-out, and token limits. Claude Code now defaults to three layers and withholds the spawn tool at the limit. | Moderate | Vendor docs confirm the limit; the two runaway reports are weak (unreproduced): [#68110](https://github.com/anthropics/claude-code/issues/68110), [#68619](https://github.com/anthropics/claude-code/issues/68619) |
| 4 | A child scope should return a fold, not a transcript. Folding keeps active context up to 10x smaller at matched performance, and a good brief (objective, output format, boundaries) prevents duplicate and missing work. | Strong | [Context Folding](https://proceedings.mlr.press/v306/sun26x.html) (ICML 2026); [Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system); [Recursive Models](https://arxiv.org/html/2603.02112) (ICML 2026) |
| 5 | Unchecked parallel children amplify errors: 17.2x for independent agents versus 4.4x with centralized validation before aggregation. | Moderate | [Scaling Agent Systems](https://arxiv.org/html/2512.08296) (one study; I read the page up to its truncation) |
| 6 | Reads fan out, writes funnel. Parallel read-only children work; parallel writers fragment decisions and collide on files. | Moderate | Practitioner reports and docs, not controlled experiments: [Cognition](https://cognition.com/blog/multi-agents-working), [Codex](https://learn.chatgpt.com/docs/agent-configuration/subagents.md), [Claude Code](https://code.claude.com/docs/en/agent-teams) |
| 7 | Nobody trains the stop decision. A May 2026 survey found no RL method for it; every system relies on fixed caps, and decomposition quality is rarely scored directly (SERA's leaf-coverage signal is the exception). | Moderate | [Orchestration Traces survey](https://arxiv.org/pdf/2605.02801) (a taxonomy, not an experiment); [SERA](https://arxiv.org/abs/2610.04902v1) |
| 8 | Small models gain the most from recursion, but only where the work is parallel. Qwen3-4B went from 20% to 88% on hard synthetic tasks, yet ran about 18x slower on a sequential task. | Weak to moderate | [RAO](https://arxiv.org/html/2605.06639v1) (preprint, three benchmarks, one synthetic) |

**Adopt**

- Depth 1 by default, with branch-and-fold inside each worker. Allow depth 2 to 3 only behind an explicit, inherited budget.
- A split gate before every spawn: a clean dependency boundary, and a child that can run on a bounded summary of its prerequisites.
- A typed scope contract (goal, input references, output schema, acceptance rubric, boundaries, write permissions, remaining budget).
- Script-driven fan-out for wide, uniform work; a direct tool call for one to five children.
- Children write structured results to files and return a summary, so partial work survives an interruption.
- Central verification before aggregating any parallel results.

**Avoid**

- Pre-allocating a fixed agent topology instead of spawning on demand.
- Giving every child the spawn tool without a depth, count, and same-role-duplicate check.
- Parallel writers on the same files or decisions.
- Spawning a workaround child after a permission denial. Treat a denial as a stop signal.
- Judging a decomposition only by the final answer, or trusting a child's own report that it finished.
- Treating more agents as more intelligence. The measured result is more tokens and more coordination cost.

## TL;DR

In 2026, work divides into nested scopes when an agent treats "open a child scope" as an ordinary action, gives the child a bounded contract, and gets back only a folded result. The research has shifted from hand-built pipelines to policies that learn when to split, plus harness-enforced limits on how far they can go.

- **Decomposition is now an action, not a pipeline.** Agents call `launch_subagent(goal)`, `call`/`return`, or branch/fold from inside their own loop, and RL trains when to use it ([RAO, May 2026](https://arxiv.org/html/2605.06639v1); [Recursive Models, ICML 2026](https://arxiv.org/html/2603.02112); [Context Folding, ICML 2026](https://proceedings.mlr.press/v306/sun26x.html); [Kimi PARL, Aug 2026 rev.](https://arxiv.org/html/2602.02276)).
- **Split on dependency boundaries, not on size.** Decomposition helps sparse-dependency work and hurts tightly coupled, sequential work. Measured effects range from +80.8% to −70.0% versus a single agent ([Scaling Agent Systems, Apr 2026 v3](https://arxiv.org/abs/2512.08296); [When More Is Less, Sep 2026](https://arxiv.org/html/2609.19759)).
- **A scope is a contract.** Objective, inputs, output schema, boundaries, and increasingly a success rubric written by the parent at spawn time ([Anthropic, 2025](https://www.anthropic.com/engineering/multi-agent-research-system); [SERA, Oct 2026](https://arxiv.org/abs/2610.04902v1)).
- **Children return results, not transcripts.** The fold on return is what keeps each active context small. Context Folding reports up to 10x smaller active context at matched performance.
- **Wide fan-out works best from code.** Parents that write a script spawning N tasks beat one-tool-call-per-child on long-context aggregation ([RLM, Jan 2026](https://arxiv.org/html/2512.24601v2); [Recursive Agent Harnesses, Jun 2026](https://arxiv.org/html/2606.13643)).
- **Theory favors depth, practice caps it at 1 to 3.** Constant-depth recursion is provably no stronger than summarization, yet production defaults to one worker level because runaway recursion is a documented failure ([Claude Code issue #68110](https://github.com/anthropics/claude-code/issues/68110); [Zylos, Aug 2026](https://zylos.ai/research/2026-08-01-recursive-multi-agent-systems-depth-limits-production-risk/)).
- **Reads fan out, writes funnel.** Parallel read-only children are the pattern that works in production; parallel writers still fragment decisions ([Cognition, Apr 2026](https://cognition.com/blog/multi-agents-working); [Codex subagents docs](https://learn.chatgpt.com/docs/agent-configuration/subagents.md)).

## Key findings

### 1. Recursion is now a trainable policy action

The strongest 2026 results come from one model running at every node of a tree it builds itself.

- [Recursive Agent Optimization](https://arxiv.org/html/2605.06639v1) (CMU and Amazon, 7 May 2026) adds an async `launch_subagent(goal, ...)` call to a Python REPL. Each node's reward is its own success plus λ times its children's average success, which stops agents from spawning children just to collect a bonus. A Qwen3-4B recursive agent hit 88% on hard TextCraft-Synth tasks versus 20% for a single agent. On sequential DeepDive it was about 18x slower, so recursion pays only where the work is parallel.
- [Recursive Models for Long-Horizon Reasoning](https://arxiv.org/html/2603.02112) (TTIC, ICML 2026) gives the model two tools: `call` opens a fresh isolated context and `return` discards everything but the answer. Deep recursion needs exponentially less local context than chain-of-thought, while constant-depth recursion is no stronger than summarization. On 4×4 Go, the recursive model's active context peaked at 54 tokens against 16,356 for chain-of-thought.
- [Context Folding](https://proceedings.mlr.press/v306/sun26x.html) (ICML 2026, published 29 Sep 2026) does the same inside a single agent: branch into a sub-trajectory, then fold it into a short summary. FoldGRPO trains this with process rewards and matches baselines with up to 10x smaller active context.
- [Kimi K2.5 Agent Swarm / PARL](https://arxiv.org/html/2602.02276) (v2 stamped 7 Aug 2026) trains only the orchestrator, treating frozen subagents as environment. Its reward names the two failure modes to design against: **serial collapse** (never parallelizing) and **spurious parallelism** (spawning many children without real decomposition). It reports up to 4.5x lower latency on wide search.

### 2. Whether to split depends on dependency structure

Task size is a weak signal. Coupling is the strong one.

- [Towards a Science of Scaling Agent Systems](https://arxiv.org/abs/2512.08296) (Google and MIT, v3 8 Apr 2026) ran 260 configurations. Multi-agent results ranged from +80.8% on decomposable financial reasoning to −70.0% on sequential planning. Gains also saturate once the single-agent baseline is strong.
- [Rethinking Multi-Agent Collaboration: When More Is Less](https://arxiv.org/html/2609.19759) (17 Sep 2026) proposes SAIGE, which spawns a child only at a clean dependency boundary. A single agent stayed best on Terminal Bench 2.1 (76.71 vs 75.50). SAIGE won on AgentIF-OneDay (71.80 vs 53.57). Coupled tasks caused deadlocks in multi-agent setups; decomposable tasks caused premature termination in single agents.

### 3. A scope is a contract plus a fold

- Anthropic's research system requires each subagent brief to state an objective, output format, tool and source guidance, and task boundaries. Vague briefs produced duplicate and missing coverage, and early versions spawned 50 subagents for simple queries ([Anthropic, 13 Jun 2025](https://www.anthropic.com/engineering/multi-agent-research-system)).
- [Self-Evaluating Recursive Agents](https://arxiv.org/abs/2610.04902v1) (4 Oct 2026) has the parent write a weighted rubric for each subtask before delegating. The child trains against that rubric, and a separate leaf-coverage signal scores the decomposition itself. It gains +13.14 points on TextWorld-Sync over recursive baselines.
- [Task-Decoupled Planning](https://arxiv.org/html/2601.07577) (Jan 2026) gives each DAG node only its spec, its prerequisites' outcomes, and its own trace. Replanning stays local to the active node, cutting tokens by 70 to 82% versus Plan-and-Act.

### 4. Programmatic fan-out beats tool-call fan-out for wide work

- [Recursive Language Models](https://arxiv.org/html/2512.24601v2) (MIT, v2 28 Jan 2026) keep the input as a REPL variable and let the model write code that chunks, filters, and calls sub-LMs. GPT-5 as an RLM scored 58.0 on OOLONG-Pairs versus 0.1 for the base model. Cost has a long tail.
- [Recursive Agent Harnesses](https://arxiv.org/html/2606.13643) (PwC, 11 Jun 2026) makes the recursive unit a full harness. The parent writes an `asyncio.gather` script over `Task()` calls for wide work and uses a direct tool call for about one to five children. Default depth is 3. It reached 81.36% on Oolong-Synthetic with GPT-5, +9.61 over Codex on the same backbone.

### 5. Production systems cap depth and funnel writes

- Claude Code agent teams forbid nested teams and use a shared task list with dependencies. Its subagents can nest, to three layers below the main conversation by default. At the limit the Agent tool is withheld, so the subagent does the work itself and returns one summary. The CLAUDE\_CODE\_MAX\_SUBAGENT\_SPAWN\_DEPTH setting changes the limit, and 1 turns nesting off ([sub-agents docs](https://code.claude.com/docs/en/sub-agents.md)). The docs recommend 3 to 5 teammates and 5 to 6 tasks each ([Claude Code docs](https://code.claude.com/docs/en/agent-teams)).
- Codex caps open threads with `agents.max_concurrent_threads_per_session` and recommends parallel agents for read-heavy work ([Codex docs](https://learn.chatgpt.com/docs/agent-configuration/subagents.md)).
- Cognition calls the working pattern "map-reduce-and-manage": intelligence fans out, writes stay single-threaded ([Cognition, 22 Apr 2026](https://cognition.com/blog/multi-agents-working)).
- Unbounded recursion is a real incident class. One report saw 48+ concurrent agents and about 1.5M tokens for one research ask ([issue #68110](https://github.com/anthropics/claude-code/issues/68110)). Another reported 50+ nested levels ([Zylos, 1 Aug 2026](https://zylos.ai/research/2026-08-01-recursive-multi-agent-systems-depth-limits-production-risk/)).

## Competing approaches and tradeoffs

No approach wins everywhere. The choice turns on who decides to split (a planner up front, the running agent, or a trained policy) and what a child returns.

| Approach | Who decides the split | Typical depth | Strengths | Weaknesses | Examples |
| --- | --- | --- | --- | --- | --- |
| Learned recursive policy | One model at every node, trained with RL | 2 to 6 (capped in training) | Learns when to split; small models gain the most | Costly rollouts; subtasks mostly look like smaller copies of the parent | [RAO](https://arxiv.org/html/2605.06639v1), [SERA](https://arxiv.org/abs/2610.04902v1), [Recursive Models](https://arxiv.org/html/2603.02112) |
| In-agent branch and fold | The running agent, no separate workers | Nested branches | Up to 10x smaller active context; no coordination overhead | No parallelism; needs training to fold well | [Context Folding](https://proceedings.mlr.press/v306/sun26x.html) |
| Programmatic fan-out | Parent writes code that spawns N tasks | 1 to 3 | Scales to thousands of chunks; deterministic aggregation | Parent may skip spawning; long cost tail | [RLM](https://arxiv.org/html/2512.24601v2), [RAH](https://arxiv.org/html/2606.13643) |
| Trained orchestrator, frozen workers | Orchestrator policy only | 1 | Big latency wins on wide tasks; workers swappable | Needs anti-collapse and anti-spam rewards | [Kimi PARL](https://arxiv.org/html/2602.02276) |
| Up-front DAG with scoped replanning | Supervisor builds a dependency graph | 1, plus graph edits | Local replanning; 70 to 82% fewer tokens | Brittle if the first graph is wrong; granularity not tuned | [TDP](https://arxiv.org/html/2601.07577), [ReAcTree](https://arxiv.org/abs/2511.02424) |
| On-demand split at dependency boundaries | Agent spawns only when a clean boundary appears | 1 | Avoids losses on coupled tasks | Mispredicted boundaries cause deadlock | [SAIGE](https://arxiv.org/html/2609.19759) |
| Orchestrator-worker, prompted | Lead agent with effort-scaling rules | 1 | Simple; production-proven for research | Duplicate and missing coverage when briefs are vague | [Anthropic research](https://www.anthropic.com/engineering/multi-agent-research-system), [Codex](https://learn.chatgpt.com/docs/agent-configuration/subagents.md) |
| Peer team with shared task list | Lead creates tasks; peers self-claim | 1 (no nesting) | Dependencies tracked; peers can challenge each other | Higher token cost; task status can lag | [Claude Code agent teams](https://code.claude.com/docs/en/agent-teams) |
| Latent recursion | Agents pass hidden states, decode once | Rounds, not tree depth | 34.6 to 75.6% fewer tokens | Needs trained links and model access; opaque | [RecursiveMAS](https://recursivemas.github.io/) |

The main fault line is depth. Theory says only unbounded depth buys more power than summarization ([Recursive Models](https://arxiv.org/html/2603.02112)). Every production system and most papers cap depth at 1 to 3, and the one depth ablation I found, in SAIGE, scored depth 1 above depths 2 and 3 in every tested setting ([Zylos](https://zylos.ai/research/2026-08-01-recursive-multi-agent-systems-depth-limits-production-risk/) notes RAH has no depth ablation).

## Design patterns for TurboGoost

These ten patterns turn the findings into harness mechanics. Each names the source it rests on.

1. **Scope contract as a first-class object.** Every child scope gets a typed record: goal, input references (paths or IDs, not copies), output schema, acceptance rubric, boundaries, write permissions, and a remaining budget. Sources: [Anthropic brief fields](https://www.anthropic.com/engineering/multi-agent-research-system); [SERA rubrics](https://arxiv.org/abs/2610.04902); [RAH bounded context](https://arxiv.org/abs/2606.13643).
2. **Split gate before spawn.** Spawn only when the subtask can run on a bounded summary of its prerequisites and nothing upstream will change under it. Otherwise continue inline. Sources: [SAIGE](https://arxiv.org/abs/2609.19759); [Scaling Agent Systems](https://arxiv.org/abs/2512.08296).
3. **Branch-and-fold as the default, spawn as the upgrade.** Most nested scopes do not need a separate agent. Fold a sub-trajectory into a summary first; promote it to a parallel worker only when siblings are independent. Sources: [Context Folding](https://arxiv.org/abs/2510.11967); [RAO wall-clock results](https://arxiv.org/abs/2605.06639).
4. **Two spawn paths.** Use a direct tool call for one to five children. Use a generated script (map over N items, gather results) for wide fan-out. Source: [RAH](https://arxiv.org/abs/2606.13643).
5. **Budgets propagate down and are enforced by the harness.** Depth decrements per level; tokens and fan-out are split from the parent's allowance. Same-role duplicates are blocked at spawn. Prompts alone did not stop runaway trees. Sources: [issue #68110](https://github.com/anthropics/claude-code/issues/68110); [Zylos guardrails](https://zylos.ai/research/2026-08-01-recursive-multi-agent-systems-depth-limits-production-risk/).
6. **Results return as files plus a summary.** Children write structured output to a known path; the parent reads the summary and opens files only when needed. Partial results survive interruption. Sources: [RAH JSON records](https://arxiv.org/abs/2606.13643); [Zylos](https://zylos.ai/research/2026-08-01-recursive-multi-agent-systems-depth-limits-production-risk/).
7. **Reads fan out, writes funnel.** Parallel children are read-only by default. One owner per file or resource for writes. Sources: [Cognition](https://cognition.com/blog/multi-agents-working); [Codex docs](https://learn.chatgpt.com/docs/agent-configuration/subagents.md); [Claude Code file-ownership advice](https://code.claude.com/docs/en/agent-teams).
8. **Dependency graph with scoped replanning.** Keep scopes in a DAG. When a node fails or finds something new, replan that node, and let the supervisor edit only unfinished nodes. Source: [TDP](https://arxiv.org/abs/2601.07577). (Detail belongs to concept 5.)
9. **Effort scaling table in the planner.** Map task class to child count and tool-call budget, for example 1 agent for fact lookup, 2 to 4 for comparisons, 10+ only for broad research. Source: [Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system).
10. **Anti-collapse and anti-spam checks.** Track serial collapse (never splits when it should) and spurious parallelism (splits with no real gain) as harness metrics. A permission denial stops the branch instead of spawning a workaround child. Sources: [Kimi PARL](https://arxiv.org/abs/2602.02276); [Zylos](https://zylos.ai/research/2026-08-01-recursive-multi-agent-systems-depth-limits-production-risk/).

## Overlaps with the other seven concepts

| Concept | Where it touches decomposition |
| --- | --- |
| 2. Context isolation | The fold on return and the bounded child context are the same mechanism seen from two sides ([Recursive Models](https://arxiv.org/abs/2603.02112), [Context Folding](https://arxiv.org/abs/2510.11967), [RAH](https://arxiv.org/abs/2606.13643)). |
| 3. Adaptive orchestration | [TDP](https://arxiv.org/abs/2601.07577)'s supervisor edits unfinished DAG nodes at runtime; agent teams unblock dependents automatically. |
| 4. Dynamic delegation | TaReD splits tasks along a tool-capability hierarchy, so the shape of the tree follows which tools each level needs ([TaReD, Oct 2026](https://arxivsignals.io/papers/2610.11268)). |
| 5. Evidence-driven replanning | Scoped replanning keeps a discovery from invalidating sibling scopes ([TDP](https://arxiv.org/abs/2601.07577)). |
| 6. Verification and escalation | Parent-written rubrics ([SERA](https://arxiv.org/abs/2610.04902)) and the MAST finding that 23.5% of multi-agent failures are verification failures ([MAST, Oct 2025 v3](https://arxiv.org/html/2503.13657v3)). |
| 7. Harness-model interaction | Recursion lifts small models most: Qwen3-4B in [RAO](https://arxiv.org/abs/2605.06639), the fine-tuned 8B [RLM](https://arxiv.org/abs/2512.24601) (+28.3% on average), and a 3B SAT solver at 64% on unseen hard instances. |
| 8. Intent preservation | Recursive Models prepends the root problem to every child; MAST lists task-spec violations at 11.8% and task derailment at 7.4%. |

## Open questions

- **Does depth beyond 1 pay on natural tasks?** Theory says yes. The one ablation found ([SAIGE](https://arxiv.org/abs/2609.19759), one backbone and one harness) says no: depth 1 beat depths 2 and 3 in every tested setting, with fewer tokens. [RAH](https://arxiv.org/abs/2606.13643) does not ablate depth, and none controls compute across depths.
- **How should a scope decide to stop splitting?** A May 2026 survey found no explicit RL method for the stop decision in an 84-paper pool ([Orchestration Traces survey](https://arxiv.org/pdf/2605.02801)). [RAO](https://arxiv.org/abs/2605.06639), [RAH](https://arxiv.org/abs/2606.13643), and [SAIGE](https://arxiv.org/abs/2609.19759) all rely on fixed caps.
- **Can we predict dependency boundaries reliably?** SAIGE's wins depend on it, and wrong predictions cause deadlocks.
- **How do we decompose into different kinds of work?** RAO's subtasks mostly mirror the parent; retrieval, verification, and debugging children are future work.
- **How do we score a decomposition directly?** SERA's leaf-coverage signal is the only direct measure found; most systems judge only the final answer.
- **How do we control cost tails?** RLM median cost is low but some runs cost far more than any base query; agent teams scale tokens linearly with members.
- **What should TurboGoost's default depth be?** The evidence supports depth 1 with branch-and-fold inside each worker, with depth 2 to 3 only behind an explicit budget.

## Needs further review

Every item below is unverified or only partly verified. Nothing here changes the lessons above, but check these before building on them. Star counts and benchmark numbers were never re-run or re-measured.

| Item | What is unverified | Check needed |
| --- | --- | --- |
| Star counts for all 11 repos | Read from cached page captures dated 20 Sep to 6 Dec 2026, not live | Re-read each repo's live star count; update the table |
| [Scaling Agent Systems](https://arxiv.org/abs/2512.08296) (17.2x vs 4.4x error amplification, 45% threshold, −39% to −70%) | I read the HTML only up to its truncation (about 100k of 120k characters). The numbers come from that partial read | Read the full paper; confirm how "trace-level error amplification" and the 45% threshold are defined |
| [SAIGE](https://arxiv.org/abs/2609.19759) depth ablation | Tables read from an excerpt that lost the default-setting markup; one backbone (DeepSeek-V4-Pro) and one harness (Codex CLI); second table's benchmark not named in the excerpt | Read the full ablation section; identify the benchmark behind the second table; ideally replicate on another backbone |
| [RLM](https://arxiv.org/abs/2512.24601), [RAO](https://arxiv.org/abs/2605.06639), [Recursive Models](https://arxiv.org/abs/2603.02112), [RAH](https://arxiv.org/abs/2606.13643), [Kimi K2.5](https://arxiv.org/abs/2602.02276) | Each fetch covered about the first 100k of roughly 120k characters; appendices and final sections unread. Kimi's subagent and step limits (Appendix E.8) were not seen | Read the remainder of each, starting with Kimi Appendix E.8 and RAO's limitations |
| [Orchestration Traces survey](https://arxiv.org/abs/2605.02801) | Read only the spawn and stop sections of a partial text; "no RL method for stopping" is the authors' claim about their 84-paper pool as of 4 May 2026 | Search for stop-decision work published after May 2026 |
| Venue unconfirmed: RAO, TaReD, TDP, ReAcTree, Scaling Agent Systems | Their arXiv pages list no venue or comments field | Check OpenReview, DBLP, or the authors' pages |
| Venue unchecked: SERA, SAIGE, RAH | I did not open their arXiv abstract pages | Open the three abstract pages and check comments and journal fields |
| [Recursive Models](https://arxiv.org/abs/2603.02112) and [RecursiveMAS](https://arxiv.org/abs/2604.25917) venues and dates | Venue taken from the page or project site; Recursive Models page showed no date | Confirm in the ICML 2026 and NeurIPS 2026 proceedings |
| [Task-Decoupled Planning](https://arxiv.org/abs/2601.07577) date | Page showed no date; "2026-01" is inferred from the arXiv ID | Confirm the submission date on the abstract page |
| [TaReD](https://arxiv.org/abs/2610.11268) results | The "+40 points" figure comes from the abstract; baselines are not named there | Read the paper and its [code](https://github.com/WeiXiang-Mao/TaReD) |
| [MAST](https://arxiv.org/abs/2503.13657) percentages | Read from a partial page (about 100k of 120k characters) | Verify the category totals against the full paper |
| Benchmark numbers in general | All author-reported; none reproduced. [RAH](https://arxiv.org/abs/2606.13643) baselines were copied from another paper, and its cost and latency were not measured | Treat as indicative; re-run on TurboGoost's own tasks |
| Repo code | I read only READMEs and repo pages, never the code. Open questions: whether [deepagents](https://github.com/langchain-ai/deepagents) subagents can nest, whether [OpenHands](https://github.com/OpenHands/OpenHands) has built-in delegation, [rlm](https://github.com/alexzhang13/rlm)'s default `max_depth`, and the [claude-code](https://github.com/anthropics/claude-code) license | Read the source or docs for each |
| Vendor docs ([Claude Code sub-agents](https://code.claude.com/docs/en/sub-agents.md), [agent teams](https://code.claude.com/docs/en/agent-teams), [Codex](https://learn.chatgpt.com/docs/agent-configuration/subagents.md)) | Undated pages; the sub-agents page was read up to its last 13k characters (the fork section is incomplete); the Codex page said nothing on depth limits | Note version numbers; read the fork section; find Codex's depth setting |
| Runaway-recursion reports [#68110](https://github.com/anthropics/claude-code/issues/68110) and [#68619](https://github.com/anthropics/claude-code/issues/68619) | No filing dates or maintainer responses visible; unreproduced | Check status and fix version on GitHub; test whether the documented depth limit of 3 binds |
| [Zylos analysis](https://zylos.ai/research/2026-08-01-recursive-multi-agent-systems-depth-limits-production-risk/) | Secondary source with no named author; guardrails are its judgment, not experiments | Treat as opinion; seek primary evidence |
| [Anthropic research system post](https://www.anthropic.com/engineering/multi-agent-research-system) | Published 13 Jun 2025; page metadata shows a 2026 modification | Check whether numbers (4x, 15x tokens; 90.2%) changed |
| Comparison table and "Adopt / Avoid" lists | The depth and strengths columns are my synthesis, not reported by the sources | Review with the team before treating them as requirements |

## Annotated sources

All sources were opened for this review. Dates are publication or latest-version dates. Newest first.

| Date | Source | Type | Why it matters |
| --- | --- | --- | --- |
| 2026-10-08 | [TaReD: Tool-Aware Recursive Decomposition](https://arxivsignals.io/papers/2610.11268) | Paper | Splits along a tool-capability hierarchy; reports up to +40 points task success. Baselines not named in the abstract; code is on GitHub (WeiXiang-Mao/TaReD). |
| 2026-10-04 | [Self-Evaluating Recursive Agents (SERA)](https://arxiv.org/abs/2610.04902v1) | Paper | Parent writes per-subtask rubrics; leaf-coverage reward scores decomposition. |
| 2026-09-29 | [Scaling Long-Horizon Agent via Context Folding](https://proceedings.mlr.press/v306/sun26x.html) | ICML 2026 | Branch and fold inside one agent; up to 10x smaller active context. |
| 2026-09-17 | [Rethinking Multi-Agent Collaboration: When More Is Less (SAIGE)](https://arxiv.org/html/2609.19759) | Paper | Spawn only at dependency boundaries; single agent still wins on coupled tasks. |
| 2026-08-07 | [Kimi K2.5 / Agent Swarm (PARL)](https://arxiv.org/html/2602.02276) | Tech report v2 | Trained orchestrator; names serial collapse and spurious parallelism. |
| 2026-08-01 | [Recursive Multi-Agent Systems: depth limits and production risk](https://zylos.ai/research/2026-08-01-recursive-multi-agent-systems-depth-limits-production-risk/) | Industry analysis | Guardrail list; documents runaway nesting incidents. Secondary source. |
| 2026-06-11 | [Recursive Agent Harnesses](https://arxiv.org/html/2606.13643) | Paper | Full-harness recursion; code fan-out vs tool-call spawning; depth 3 default. |
| 2026-05-07 | [Recursive Agent Optimization](https://arxiv.org/html/2605.06639v1) | Paper | RL for `launch_subagent`; delegation bonus; strong small-model gains. |
| 2026-05-04 | [RL for Multi-Agent Systems through Orchestration Traces](https://arxiv.org/pdf/2605.02801) | Survey | Frames when-to-spawn and when-to-stop as learnable decisions; finds no RL method for stopping. |
| 2026-04-22 | [Multi-Agents: What's Actually Working](https://cognition.com/blog/multi-agents-working) | Lab blog | Map-reduce-and-manage; writes single-threaded. |
| 2026-04-08 | [Towards a Science of Scaling Agent Systems](https://arxiv.org/abs/2512.08296) | Paper v3 | 260 configs; +80.8% to −70.0% depending on task structure. |
| 2026 (NeurIPS) | [Recursive Multi-Agent Systems (RecursiveMAS)](https://recursivemas.github.io/) | Paper | Recursion in latent space; large token savings. Exotic for a harness. |
| 2026 (ICML) | [Recursive Models for Long-Horizon Reasoning](https://arxiv.org/html/2603.02112) | Paper | `call`/`return` theory; depth matters, constant depth does not beat summarization. |
| 2026-02-10 | [ReAcTree](https://arxiv.org/abs/2511.02424) | Paper v2 | Agent trees with control-flow nodes; 61% vs 31% for ReAct on WAH-NL. |
| 2026-01-28 | [Recursive Language Models](https://arxiv.org/html/2512.24601v2) | Paper v2 | Context as a REPL variable; code-driven sub-calls; inputs past 10M tokens. |
| 2026-01 | [Task-Decoupled Planning](https://arxiv.org/html/2601.07577) | Paper | DAG of scoped nodes; local replanning; big token savings. |
| 2026 (current) | [Claude Code agent teams docs](https://code.claude.com/docs/en/agent-teams) | Framework docs | Shared task list with dependencies; no nested teams; sizing guidance. |
| 2026 (current) | [Codex subagents docs](https://learn.chatgpt.com/docs/agent-configuration/subagents.md) | Framework docs | Thread caps; read-heavy parallelism guidance. |
| 2026 (undated) | [Claude Code issue #68110](https://github.com/anthropics/claude-code/issues/68110) | Bug report | 48+ agents, about 1.5M tokens from unbounded sub-agent recursion. A second report, #68619 (v2.1.177), describes 50+ nested levels and 1.2M+ tokens in about 30 minutes. Neither page shows a maintainer response, and neither is independently reproduced. |
| 2025-10-26 | [Why Do Multi-Agent LLM Systems Fail? (MAST)](https://arxiv.org/html/2503.13657v3) | Paper v3 | Failure taxonomy across 1,642 traces. |
| 2025-06-13 | [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) | Lab blog | Effort scaling rules; brief fields; decomposition failure modes. |

### High-star GitHub repositories

Star counts come from page captures dated 20 Sep to 6 Dec 2026, so treat them as approximate. Sorted by stars.

| Repo | Stars | License | What it shows about decomposition |
| --- | --- | --- | --- |
| [anthropics/claude-code](https://github.com/anthropics/claude-code) | 158.3k | See repo `LICENSE.md` | Home of the subagent and agent-team behavior cited above, and of runaway-recursion issue #68110. The README itself says nothing about subagents. |
| [openai/codex](https://github.com/openai/codex) | 133.8k | Apache-2.0 | Codex CLI. Subagent behavior is documented separately ([docs](https://learn.chatgpt.com/docs/agent-configuration/subagents.md)), not in the README. |
| [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | 94.0k | MIT | Runs multiple agents through an Agent Server. The README does not confirm built-in delegation. |
| [bytedance/deer-flow](https://github.com/bytedance/deer-flow) | 84.8k | MIT | Long-running harness with sandboxes, memory, skills, and subagents. The README gives no detail on planner structure or depth. |
| [microsoft/autogen](https://github.com/microsoft/autogen) | 61.8k | MIT (code), CC-BY-4.0 (docs) | Archived and no longer maintained; the README points new projects to Microsoft Agent Framework. A cautionary data point: popularity does not mean the pattern endures. |
| [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | 60.6k | MIT | Hierarchical process: an auto-assigned manager delegates to agents and validates results. Matches the "Orchestrator-worker, prompted" row in the comparison table. |
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | 44.0k | MIT | Graph runtime. Branching and subgraphs are the building blocks for nested scopes. |
| [langchain-ai/deepagents](https://github.com/langchain-ai/deepagents) | 31.1k | MIT | Subagents with isolated context windows; any LangGraph graph can be a subagent. The README does not say whether subagents can nest. |
| [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | 30.4k | MIT | Handoffs and agents-as-tools as the two delegation primitives. |
| [huggingface/smolagents](https://github.com/huggingface/smolagents) | 30.3k | Apache-2.0 | Code-writing agents and multi-agent hierarchies. Its claim of about 30% fewer steps from code actions supports the programmatic fan-out pattern. |
| [alexzhang13/rlm](https://github.com/alexzhang13/rlm) | 5.6k | MIT | Reference implementation of Recursive Language Models. Recursive sub-calls via `rlm_query` and `rlm_query_batched`, with `max_concurrent_subcalls` bounding fan-out. A max\_depth above 1 enables recursion; at the limit a child becomes a plain LM call. No default is documented. The default local REPL runs code unsandboxed and is flagged as unsafe for production. |
| [sunnweiwei/FoldAgent](https://github.com/sunnweiwei/FoldAgent) | 201 | Apache-2.0 | Open re-implementation of Context Folding with RL training code. The README warns it may differ from the paper's code. |

The high-star repos are mostly general agent frameworks. The repos that implement recursion itself (RLM, FoldAgent) are small. The research ideas have not yet reached the big frameworks, which cap depth and fan-out instead.

### Peer-reviewed work

The main findings above lean on arXiv preprints. These are the sources with a confirmed venue, plus papers found in this pass.

| Venue | Paper | Why it matters |
| --- | --- | --- |
| ICML 2026 | [Scaling Long-Horizon Agent via Context Folding](https://proceedings.mlr.press/v306/sun26x.html) | Branch and fold with RL; 10x smaller active context. Already cited above. |
| ICML 2026 | [Recursive Models for Long-Horizon Reasoning](https://arxiv.org/html/2603.02112) | Theory of `call`/`return` recursion. Venue as stated on the paper page. |
| NeurIPS 2026 | [Recursive Multi-Agent Systems](https://recursivemas.github.io/) | Latent-space recursion. Venue as stated on the project page. |
| NeurIPS 2026 | [Recursive Language Models](https://neurips.cc/virtual/2026/poster/154541) | Confirmed on the conference page as a poster, session of 10 Dec 2026. |
| ICLR 2026 | [CoAct-1: Computer-Using Multi-Agent System with Coding Actions](https://proceedings.iclr.cc/paper_files/paper/2026/file/ce65173b994cf7c925c71b482ee14a8d-Paper-Conference.pdf) | An orchestrator splits the goal and routes each subtask to a GUI operator or a code-writing programmer. Each executor's memory is cleared after its subtask. 60.76% on OSWorld versus 55.98% for the best compared baseline; ablation shows the combination beats either executor alone (35.73% and 50.68%). |
| ICLR 2026 | [When Does Divide and Conquer Work for Long Context LLM?](https://proceedings.iclr.cc/paper_files/paper/2026/file/8d260043c9b1f0c0a97d0e1d5c225795-Paper-Conference.pdf) | A planner, workers, and a manager. Models error as task noise (cross-chunk dependencies), model noise (long-input degradation), and aggregator noise. Chunking wins when model noise dominates, which gives a principled version of the "split only on weak coupling" rule. |
| Findings of ACL 2026 | [From Coarse to Fine: Self-Adaptive Hierarchical Planning for LLM Agents](https://aclanthology.org/2026.findings-acl.77.pdf) | AdaPlan-H learns how many plan levels a task needs. On ALFWorld (seen), fixed 1, 2, and 3-level plans scored 0.257, 0.529, and 0.500; the adaptive planner scored 0.543. Direct evidence that the right granularity varies by task. |
| INLG 2026 | [Hierarchical Experience Memory for Multi-Agent Task Planning](https://aclanthology.org/2026.inlg-long.31/) | A meta-agent splits queries into subtasks, with memory of past good and bad decompositions. Small evaluation (150 training examples) and no baseline comparison on the page, so weak evidence. |
| ICLR 2026 | [ATLAS: Constraints-Aware Multi-Agent Collaboration for Travel Planning](https://proceedings.iclr.cc/paper_files/paper/2026/file/6c78ae0c1140902bf3a430b1725bcc4e-Paper-Conference.pdf) | Role-split pipeline, not a true hierarchy. Included only as a contrast case: fixed roles with a re-search loop rather than dynamic nesting. |

Not peer-reviewed as far as I could confirm: RAO, RAH, SERA, SAIGE, TaReD, TDP, ReAcTree, and Scaling Agent Systems. The arXiv pages for RAO, TaReD, TDP, ReAcTree, and the scaling study list no venue or comments field. I did not check the abstract pages for SERA, SAIGE, or RAH. Treat all eight as preprints.

Not used: a Feb 2026 preprint on adaptive decomposition for ALFRED ([Preprints.org](https://www.preprints.org/manuscript/202602.1841)) is not peer-reviewed and gives no variance. LangChain Deep Agents v0.5 (7 Apr 2026) adds async subagents but says nothing about nesting ([post](https://www.langchain.com/blog/deep-agents-v0-5)).

### Link index

Direct links for every paper and repository cited in this doc.

| Item | Link |
| --- | --- |
| Recursive Language Models (Zhang, Kraska, Khattab) | [arXiv 2512.24601](https://arxiv.org/abs/2512.24601) · [NeurIPS 2026 poster](https://neurips.cc/virtual/2026/poster/154541) |
| Recursive Agent Optimization (RAO) | [arXiv 2605.06639](https://arxiv.org/abs/2605.06639) |
| Recursive Models for Long-Horizon Reasoning | [arXiv 2603.02112](https://arxiv.org/abs/2603.02112) |
| Context Folding | [arXiv 2510.11967](https://arxiv.org/abs/2510.11967) · [ICML 2026 (PMLR)](https://proceedings.mlr.press/v306/sun26x.html) |
| Kimi K2.5 / Agent Swarm | [arXiv 2602.02276](https://arxiv.org/abs/2602.02276) |
| Recursive Agent Harnesses (RAH) | [arXiv 2606.13643](https://arxiv.org/abs/2606.13643) |
| Self-Evaluating Recursive Agents (SERA) | [arXiv 2610.04902](https://arxiv.org/abs/2610.04902) |
| When More Is Less (SAIGE) | [arXiv 2609.19759](https://arxiv.org/abs/2609.19759) |
| TaReD | [arXiv 2610.11268](https://arxiv.org/abs/2610.11268) |
| Towards a Science of Scaling Agent Systems | [arXiv 2512.08296](https://arxiv.org/abs/2512.08296) |
| Why Do Multi-Agent LLM Systems Fail? (MAST) | [arXiv 2503.13657](https://arxiv.org/abs/2503.13657) |
| Task-Decoupled Planning (TDP) | [arXiv 2601.07577](https://arxiv.org/abs/2601.07577) |
| ReAcTree | [arXiv 2511.02424](https://arxiv.org/abs/2511.02424) |
| RL for Multi-Agent Systems through Orchestration Traces | [arXiv 2605.02801](https://arxiv.org/abs/2605.02801) |
| RecursiveMAS | [arXiv 2604.25917](https://arxiv.org/abs/2604.25917) · [project page](https://recursivemas.github.io/) |
| CoAct-1 | [ICLR 2026 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/ce65173b994cf7c925c71b482ee14a8d-Paper-Conference.pdf) |
| When Does Divide and Conquer Work for Long Context LLM? | [ICLR 2026 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/8d260043c9b1f0c0a97d0e1d5c225795-Paper-Conference.pdf) |
| ATLAS | [ICLR 2026 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/6c78ae0c1140902bf3a430b1725bcc4e-Paper-Conference.pdf) |
| From Coarse to Fine (AdaPlan-H) | [Findings of ACL 2026 PDF](https://aclanthology.org/2026.findings-acl.77.pdf) |
| Hierarchical Experience Memory | [INLG 2026](https://aclanthology.org/2026.inlg-long.31/) |
| anthropics/claude-code | [GitHub](https://github.com/anthropics/claude-code) |
| openai/codex | [GitHub](https://github.com/openai/codex) |
| OpenHands/OpenHands | [GitHub](https://github.com/OpenHands/OpenHands) |
| bytedance/deer-flow | [GitHub](https://github.com/bytedance/deer-flow) |
| microsoft/autogen | [GitHub](https://github.com/microsoft/autogen) |
| crewAIInc/crewAI | [GitHub](https://github.com/crewAIInc/crewAI) |
| langchain-ai/langgraph | [GitHub](https://github.com/langchain-ai/langgraph) |
| langchain-ai/deepagents | [GitHub](https://github.com/langchain-ai/deepagents) |
| openai/openai-agents-python | [GitHub](https://github.com/openai/openai-agents-python) |
| huggingface/smolagents | [GitHub](https://github.com/huggingface/smolagents) |
| alexzhang13/rlm | [GitHub](https://github.com/alexzhang13/rlm) |
| sunnweiwei/FoldAgent | [GitHub](https://github.com/sunnweiwei/FoldAgent) |
| WeiXiang-Mao/TaReD | [GitHub](https://github.com/WeiXiang-Mao/TaReD) |

---

<a id="source-5"></a>

## Appendix 5. Context isolation

# Context Isolation in Multi-Agent Harnesses

Dec 9, 2026 · @Jon Redeker

## Question and scope

The question: how does each agent in a multi-agent harness get a focused context window without losing information it needs to do its part correctly?

- **In scope:** what goes into a sub-agent's or worker's window, what comes back out, how long-running loops shed context (compaction, offloading, memory), and how to measure loss.
- **Out of scope here:** how work is split (concept 1), who gets recruited (concept 4) and how goals survive across loops (concept 8). Overlaps are noted near the end.
- **Source window:** published 2025 or later, weighted toward the second half of 2026. Every claim links to the page it came from.

## Critical lessons and patterns

Eight lessons matter most; each carries an evidence grade so you can see how far to trust it. **Strong** means replicated or preregistered with several independent sources. **Moderate** means peer-reviewed or well-controlled work, or consistent preprints, with limits such as synthetic tasks or open-weight models only. **Weak** means one practitioner report, vendor guidance, or our own inference. No lesson reaches Strong yet: the research is new, mostly preprint, and mostly synthetic or small-model.

| # | Lesson | Evidence | Basis |
| --- | --- | --- | --- |
| 1 | Summaries and handoffs lose rules, boundaries and caveats long before they lose facts. | Moderate | Two independent preprints agree: violations 0% to 30% after one compaction ([Chen, Jun 2026](https://arxiv.org/pdf/2606.22528)); boundary survival 0.57 vs fact survival 0.98 ([Wang et al., 29 Aug 2026](https://arxiv.org/html/2608.29028v1)). Synthetic scenarios, small models. |
| 2 | Do not split by default; a single full context is the baseline every split must beat. | Moderate | Over 8,000 preregistered workflows, nine models, single context never dominated ([Chen et al., Dec 2026](https://arxiv.org/html/2612.04274v1)); formal crossover model ([Anchan and Sen, Oct 2026](https://arxiv.org/html/2610.06069)) was not tested at its crossover depth. Synthetic, exactly scorable tasks. |
| 3 | Isolate readers and reviewers; keep writes single-threaded. | Weak | Cognition's production report ([Apr 2026](https://cognition.com/blog/multi-agents-working)) and Codex docs guidance; no controlled study. |
| 4 | Every summary hop is lossy, so keep the raw record addressable and return references, not copies. | Moderate | Theory ([Tirmazi et al., Aug 2026](https://arxiv.org/html/2608.01326v1)), a fit to 600 research traces ([He, Sep 2026](https://arxiv.org/html/2609.17464v1)), and a provenance-linked memory result ([Zhu et al., Feb 2026](https://arxiv.org/html/2602.17913v1)); the last is about memory, not sub-agents. |
| 5 | Compaction policy is model-specific, and fewer tokens does not mean lower cost or latency. | Moderate | About 35,000 runs but only three open-weight models ([Satish et al., Sep 2026](https://arxiv.org/pdf/2609.32961)). |
| 6 | Check requirements with deterministic code, and treat extraction as the trust boundary. | Moderate | One study family, tiny models, synthetic tasks; residual violations rose to 37.5%, 63.9% and 75.0% when extraction was corrupted ([Chen et al., Nov 2026](https://arxiv.org/html/2611.07483v1)). |
| 7 | Full rewrites of accumulated context collapse; update by delta. | Moderate | Peer reviewed (ICLR 2026), but the headline collapse (18,282 to 122 tokens) is one reported case ([ACE](https://arxiv.org/html/2510.04618v2)). |
| 8 | Compact at subgoal boundaries, not at a fixed token threshold. | Moderate | HiAgent (ACL 2025, one backbone, five tasks), self-triggered compaction (preprint), and trigger sensitivity of 50.7% to 62.7% in Satish et al. |

**Patterns to adopt**

- Two-channel brief: free-text task plus a typed, compaction-exempt block for constraints, boundaries and acceptance criteria.
- Typed return contract with discrete findings, evidence pointers, a brief echo, caveats and artifact references (see the return-path section).
- A durable event log with per-call context compiled from it, and large outputs stored by reference.
- Clean-context reviewers; one writer.
- Layered compaction (clear stale tool output, offload, then summarize), validated against the agent's next steps before adoption.
- Shared playbooks grown by delta with code-side merging.
- A single-context baseline run alongside any new split.

**Patterns to avoid**

- Free-text summaries as the only carrier of constraints.
- Whole-history rewrites at every compaction.
- Parallel writers that assume shared state they do not have.
- An LLM as the only checker of requirements.
- Judging compaction by token count alone.
- One-line briefs such as "research the semiconductor shortage", which caused misreads and duplicated work in Anthropic's system ([Jun 2025](https://www.anthropic.com/engineering/multi-agent-research-system)).

## Needs further review

Every number in this brief was read through a page-summarizing fetch tool, not from the original PDFs line by line, and several pages were stored copies from Sep to Dec 2026. Spot-check any figure before quoting it outside the team. The items below are the known weak points, in priority order.

| # | Item | Why it is unverified | Check needed |
| --- | --- | --- | --- |
| 1 | All nine repositories ([see the Links index at the end](#links-index-papers-and-repositories)) | Only repo pages were read; no code, commit dates or releases. GitHub API was rate limited. | Read the compaction, sub-agent spawn and return code in opencode, codex, OpenHands, deepagents and ADK; pull last-commit dates. |
| 2 | Star counts | Page snapshots from 17 Oct to 27 Nov 2026, not live. | Re-pull counts from the GitHub API before citing. |
| 3 | Claude Code, LangGraph, AutoGen, CrewAI, SWE-agent repos | Never counted or read. | Add counts and read their sub-agent and context code. |
| 4 | Recursive Language Models venue | NeurIPS 2026 poster listing only; arXiv page notes no acceptance. | Confirm in NeurIPS proceedings or OpenReview. |
| 5 | ACON venue | ICML 2026 per the Microsoft Research page only. | Confirm in the ICML 2026 proceedings. |
| 6 | PACE gains (+66.2, +5.1) | Units not stated on the page read. | Read the full ACL paper and its tables. |
| 7 | MemAgent extrapolation loss | arXiv abstract says under 5%, ICLR abstract says under 10%; experiments section was cut off in the fetch. | Read the camera-ready results table. |
| 8 | HiAgent, A-Mem | HiAgent: one backbone, one benchmark. A-Mem: gains on conversation memory, not agent tasks. | Treat as indirect evidence; look for replications. |
| 9 | Long papers read only up to about 100,000 characters | Final sections (often appendices and limitations) of Context Compaction Theory, Self-Compacting Agents, the three Chen et al. handoff papers, Anchan and Sen, Boundary Metadata Collapse, MEM1 and MemAgent were not read. | Read the tails for caveats and extra results. |
| 10 | Preprints without a peer-review record | Xia et al., Huang et al., Wang et al. (Aug 2026), Mao et al., Zhu et al., Tirmazi et al., Li et al., Chen (Jun 2026), the three Chen et al. handoff papers, Anchan and Sen, Satish et al., He, Slipstream, Liu et al., Rombaut, Wu and Gartner, ReSum. | Re-check for venue acceptance; weigh as preprints until then. |
| 11 | Small-model, synthetic-task results | The handoff papers use Qwen3-8B, gpt-oss-20b and exactly scorable synthetic tasks. | Re-run key tests (constraint pinning, typed returns) on TurboGoost's own models and tasks. |
| 12 | Vendor and practitioner claims | Cognition (Apr 2026), Anthropic posts, Codex and Claude Code docs, Future AGI blog; the Codex docs page is undated and Future AGI relays other sources. | Find independent confirmation; read the primary posts Future AGI cites. |
| 13 | Our own synthesis | The seven-field return contract, the pattern lists, the lesson grades and the TierMem-to-returns analogy are our inference, not findings of any paper. | Prototype and evaluate before treating as established. |

## Key findings

The 2026 evidence says isolation pays only when the attention cost it avoids is larger than the handoff loss it creates, and that loss falls hardest on constraints, not facts.

1. **Long context degrades every model, so isolation has real value.** Chroma found accuracy drops with input length across 18 models, even on trivial retrieval, and one distractor already hurts ([Chroma, Jul 2025](https://www.trychroma.com/research/context-rot)). In long-horizon search, accumulated context makes agents give up or answer uncertainly, and keep-latest plus summarization lifted Qwen3.5 on BrowseComp from 35.0% to 48.2% ([Xia et al., 2026](https://arxiv.org/html/2606.29718v1)).
2. **Handoffs and compaction drop rules before they drop facts.** At a 25-word handoff budget, operational facts survived at about 0.98 while usage boundaries fell to about 0.57; the two are nearly uncorrelated ([Wang et al., Aug 2026](https://arxiv.org/html/2608.29028v1)). After one compaction, policy violations rose from 0% to 30% pooled (up to 59%), and soft org policies decayed 8.3 times more than hard safety norms ([Chen, Jun 2026](https://arxiv.org/pdf/2606.22528)).
3. **Pinning the right fields fixes most of that loss cheaply.** A pinned, compaction-exempt constraint buffer brought violations back to 0% for about 47 tokens ([Chen, Jun 2026](https://arxiv.org/pdf/2606.22528)). A typed audience allowlist cut boundary leaks to 0 of 48 ([Wang et al., Aug 2026](https://arxiv.org/html/2608.29028v1)). Signed requirement manifests checked in code cut unsafe commits from 69.4% to 9.0% ([Chen et al., Nov 2026](https://arxiv.org/html/2611.07483v1)).
4. **The weak link is extraction, not transport.** Every residual manifest violation traced to a requirement extracted wrongly before signing; pre-signing injection pushed violations as high as 75% ([Chen et al., Nov 2026](https://arxiv.org/html/2611.07483v1)). A corrupted allowlist restored leakage to near baseline ([Wang et al., Aug 2026](https://arxiv.org/html/2608.29028v1)).
5. **A single context is often the honest baseline to beat.** Over 8,000 preregistered workflows and nine models, one agent reading the whole request was never dominated on quality and cost and was the cheapest design every time; claimed wins for structured handoffs, briefs and merger rereads did not replicate ([Chen et al., Dec 2026](https://arxiv.org/html/2612.04274v1)). A formal model puts the crossover where the attention cost avoided exceeds one handoff's cost ([Anchan and Sen, Oct 2026](https://arxiv.org/html/2610.06069)).
6. **Isolation works best for readers and reviewers, not parallel writers.** Cognition now runs multi-agent setups where writes stay single-threaded: clean-context reviewers, a forked "smart friend" model, and manager-child delegation ([Cognition, Apr 2026](https://cognition.com/blog/multi-agents-working)). Codex advises parallel subagents for read-heavy work and caution for writes ([OpenAI Codex docs, current Dec 2026](https://learn.chatgpt.com/docs/agent-configuration/subagents)).
7. **What a sub-agent says back matters more than what it reads.** Passing only action, state (evidence) and result cut tokens 38.7% on average with equal or better accuracy ([Huang et al., 2026](https://arxiv.org/html/2606.05304)). Subagents writing outputs to storage and returning references avoids the "game of telephone" ([Anthropic, Jun 2025](https://www.anthropic.com/engineering/multi-agent-research-system)).
8. **Summaries lose information by construction; keep the raw record addressable.** Compaction is equivalent to one-way communication, so some queries are provably unanswerable after it; Anthropic's compaction endpoint was near chance on set membership where a Bloom filter of the same size did well ([Tirmazi et al., Aug 2026](https://arxiv.org/html/2608.01326v1)). Deep Agents saves full history to files and leaves a path plus a 10-line preview ([LangChain, Jan 2026](https://www.langchain.com/blog/context-management-for-deepagents)).
9. **Compaction policy is model-specific and token savings mislead.** Across about 35,000 runs, 11 of 12 policies lost 5 to 13 points on Terminal-Bench while using 0.25 to 0.4 times the tokens, and latency rose because rewritten history breaks prefix caches ([Satish et al., Sep 2026](https://arxiv.org/pdf/2609.32961)).
10. **Letting the agent decide when to compact, and validating summaries, both help.** Self-triggered compaction gained up to 18.1 points and cut cost 33% to 67% ([Li et al., Jul 2026](https://arxiv.org/html/2606.23525v2)). Checking a summary against the agent's next steps gained up to 8.8 points on SWE-bench Verified and cut latency up to 39.7% ([Slipstream, May 2026](https://arxiv.org/html/2605.08580v1)).

## Competing approaches

No approach wins everywhere; the field is converging on clean-context sub-agents plus an external store, with pinned fields for anything that must not be lost.

| Approach | What the receiving agent sees | Strength | Main risk | Evidence |
| --- | --- | --- | --- | --- |
| Isolated sub-agent (brief only) | Task brief, no parent history | Cheapest; cannot inherit parent's mistakes or bias | Missing context leads to guessing or duplicated work | [Anthropic, Jun 2025](https://www.anthropic.com/engineering/multi-agent-research-system); [Future AGI, Sep 2026](https://futureagi.com/blog/organizing-context-in-a-multi-agent-harness/) |
| Forked sub-agent | Copy of parent transcript | Full continuity; Cognition calls it an "80/20 solution" for a helper model | Costly first turn; parent's errors carry over | [Cognition, Apr 2026](https://cognition.com/blog/multi-agents-working) |
| Shared live window | One common context | Fits tightly coupled proposer and critic pairs | Most expensive; agents write conflicting facts | [Future AGI, Sep 2026](https://futureagi.com/blog/organizing-context-in-a-multi-agent-harness/) |
| Single agent, no split | Whole request | Never dominated on quality and cost in preregistered tests | Context rot on long horizons | [Chen et al., Dec 2026](https://arxiv.org/html/2612.04274v1) |
| Compiled view over a store | Per-call view built by named processors from session, memory and artifacts | Separates storage from presentation; minimum context by default | Engineering effort; views can omit what matters | [Google ADK, Dec 2025](https://developers.googleblog.com/architecting-efficient-context-aware-multi-agent-framework-for-production/) |
| Context as environment (recursive LM) | Prompt held as a REPL variable; model inspects and recurses on slices | 91.3 vs 70.5 for a summary agent on BrowseComp-Plus | Heavy-tail cost on some runs | [Zhang et al., Jan 2026](https://arxiv.org/html/2512.24601v2) |
| LLM compaction (summarize history) | Summary plus recent turns | Keeps long runs alive | Drops constraints; can collapse (18,282 to 122 tokens) | [Chen, Jun 2026](https://arxiv.org/pdf/2606.22528); [ACE, Jan 2026](https://arxiv.org/html/2510.04618v2) |
| Rule-based clearing (old tool results) | History minus stale tool output | Cheap, cache-friendly; top for Qwen at 53.7% | Loses details the agent later needs | [Satish et al., Sep 2026](https://arxiv.org/pdf/2609.32961); [Anthropic, Sep 2025](https://claude.com/blog/context-management) |
| File-system offload | Path plus preview; agent re-reads on demand | Nothing is lost, only moved | Agent must know to look | [LangChain, Jan 2026](https://www.langchain.com/blog/context-management-for-deepagents) |
| Incremental playbook (delta updates) | Itemized bullets merged by code | Avoids collapse; +10.6% on agent benchmarks | Needs de-duplication and curation | [ACE, Jan 2026](https://arxiv.org/html/2510.04618v2) |

Two axes separate these options: what crosses into the receiver (nothing, a brief, a fork, a view) and how the sender's output comes back (raw, summary, typed record, reference). The second axis has the stronger 2026 evidence.

## Design patterns for TurboGoost

The recommended default: every worker starts clean, gets a typed brief with pinned constraints, and returns a typed record plus references into a shared store.

1. **Two-channel brief.** Split every handoff into a free-text task description and a typed, compaction-exempt block for constraints, audience boundaries and acceptance criteria. Facts survive summaries; rules need their own channel ([Wang et al., Aug 2026](https://arxiv.org/html/2608.29028v1); [Chen, Jun 2026](https://arxiv.org/pdf/2606.22528)).
2. **Verbatim requirement manifest.** Each requirement carries a quote from the original user request plus a checkable predicate, and a deterministic check (not an LLM) runs before any commit. Fail closed. Treat extraction as the trust boundary: extract only from authenticated user input, or show the manifest to the user ([Chen et al., Nov 2026](https://arxiv.org/html/2611.07483v1)).
3. **Brief template.** Objective, output format, tools and sources, and explicit boundaries, since vague briefs caused duplicated and misdirected work ([Anthropic, Jun 2025](https://www.anthropic.com/engineering/multi-agent-research-system)).
4. **Action-state-result returns.** Workers send back what they did or need next, the evidence behind it, and the result. Private reasoning stays private ([Huang et al., 2026](https://arxiv.org/html/2606.05304)). Cap returns around 1,000 to 2,000 tokens ([Anthropic, Sep 2025](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)).
5. **Artifacts by reference.** Large outputs go to a versioned store; the parent gets a path and a short preview and loads on demand ([LangChain, Jan 2026](https://www.langchain.com/blog/context-management-for-deepagents); [Google ADK, Dec 2025](https://developers.googleblog.com/architecting-efficient-context-aware-multi-agent-framework-for-production/)).
6. **Context as a compiled view.** Keep one durable event log; build each call's window through named, ordered processors (select, filter, summarize, inject pinned block). Recast other agents' messages as narrative so a worker does not mistake them for its own actions ([Google ADK, Dec 2025](https://developers.googleblog.com/architecting-efficient-context-aware-multi-agent-framework-for-production/)).
7. **Isolate readers, keep writers single-threaded.** Fan out exploration, search and review to clean-context agents; one agent owns writes. Give reviewers no prior context so they judge the diff, not the story ([Cognition, Apr 2026](https://cognition.com/blog/multi-agents-working)).
8. **Fork only for helpers that must see the trail.** A stronger "smart friend" model called by a cheap primary gets a fork; everything else gets a brief ([Cognition, Apr 2026](https://cognition.com/blog/multi-agents-working)).
9. **Layered compaction, cheapest first.** Clear stale tool results first, then offload large inputs, then summarize with a structured template (intent, artifacts, next steps), keeping the raw history searchable. Keep the oldest turns (where policy lives), not only the newest ([Satish et al., Sep 2026](https://arxiv.org/pdf/2609.32961); [LangChain, Jan 2026](https://www.langchain.com/blog/context-management-for-deepagents); [Chen, Jun 2026](https://arxiv.org/pdf/2606.22528)).
10. **Validate summaries before adopting them.** Run compaction in the background and check the candidate against the agent's next few steps for intent and relied-on facts; repair or fall back if it fails ([Slipstream, May 2026](https://arxiv.org/html/2605.08580v1)).
11. **Let the agent pick the compaction moment.** Compact when a sub-task resolves, not mid-derivation ([Li et al., Jul 2026](https://arxiv.org/html/2606.23525v2)); raising the trigger from 10K to 20K tokens alone moved one policy from 50.7% to 62.7% ([Satish et al., Sep 2026](https://arxiv.org/pdf/2609.32961)).
12. **Use data structures, not prose, for lookups.** For membership or set queries over many items, keep an index or Bloom filter beside the summary ([Tirmazi et al., Aug 2026](https://arxiv.org/html/2608.01326v1)). For very long inputs, hold them as variables the model can query and recurse over ([Zhang et al., Jan 2026](https://arxiv.org/html/2512.24601v2)).
13. **Grow shared playbooks by delta, never by rewrite.** Itemized entries with IDs and helpful or harmful counters, merged by code ([ACE, Jan 2026](https://arxiv.org/html/2510.04618v2)).
14. **Decide to split with a cost check.** Split only when the task is deep enough that the context-load cost avoided beats the handoff loss, and benchmark against a single-context agent every time ([Anchan and Sen, Oct 2026](https://arxiv.org/html/2610.06069); [Chen et al., Dec 2026](https://arxiv.org/html/2612.04274v1)).

## Facet: the return path (what a child sends back, and how it is compressed)

The return path is where isolation loses the most, because the parent only ever sees what the child chooses to say. The evidence points to a typed, provenance-linked return with the raw trail kept off the parent's window but addressable.

**What the evidence says**

- **Today's default is summary-only.** In Claude Code, subagents "return only summary text to the parent, not their full conversation history," and the full conversation goes to a separate sidechain transcript ([Liu et al., Apr 2026](https://arxiv.org/html/2604.14228v1)). The docs say the same and add that transcripts survive main-conversation compaction and that a subagent can be resumed with its full history ([Claude Code docs, current Dec 2026](https://code.claude.com/docs/en/subagents)). Codex also returns a summary and lets users open the child thread ([OpenAI Codex docs, current Dec 2026](https://learn.chatgpt.com/docs/agent-configuration/subagents)).
- **Every summary hop loses findings.** A model fit to 600 research traces puts single-hop carry-forward at about 0.57 and brief comprehension at about 0.94, so about 0.54 survives per tier. It concludes depth buys root integrity (the root absorbs fewer items) rather than yield, with 2 to 3 tiers optimal ([He, Sep 2026](https://arxiv.org/html/2609.17464v1)).
- **Ask for the filtered result, not the narrative.** The docs advise telling a subagent to report only what matters, such as failing tests with error messages, and warn that many detailed returns can consume significant parent context ([Claude Code docs](https://code.claude.com/docs/en/subagents)). Anthropic's earlier guidance caps returns at roughly 1,000 to 2,000 tokens ([Anthropic, Sep 2025](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)).
- **Typed fields beat prose.** Action, state (evidence) and result cut tokens 38.7% on average at equal or better accuracy ([Huang et al., 2026](https://arxiv.org/html/2606.05304)). DELM admits only about 100-token tagged notes (FACT, FAIL, PATCH\_SUMMARY), checks each against its evidence first, and fetches fuller content on demand without writing it back; dropping the admission check cost 4.9 points ([Mao et al., Jun 2026](https://arxiv.org/html/2606.10662v1)).
- **Link summaries to raw sources.** TierMem keeps immutable raw logs, links each summary to them, and escalates to raw only when needed: 0.851 accuracy versus 0.755 summary-only, at about 54% fewer input tokens than raw-only ([Zhu et al., 2026](https://arxiv.org/html/2602.17913v1)). That paper is about memory, not sub-agents, so applying it to returns is our inference.
- **Return references, not copies.** Anthropic's research system has subagents write to external storage and pass lightweight references back to avoid the "game of telephone" ([Anthropic, Jun 2025](https://www.anthropic.com/engineering/multi-agent-research-system)).
- **Returns are also where rules vanish.** Boundary markers dropped from 0.80 to 0.57 survival under a 25-word handoff budget while facts held at 0.98 ([Wang et al., Aug 2026](https://arxiv.org/html/2608.29028v1)), so the return format needs its own typed fields for caveats and limits.

**Recommended return contract for TurboGoost** (our synthesis; the sources above support each field, none specify the whole)

1. **Status:** done, partial, blocked or failed, with the reason.
2. **Findings as discrete items,** each with a claim, evidence pointer and confidence, rather than one narrative. Items stay attributable, so the parent can drop or verify one without redoing the rest.
3. **Brief echo:** one line restating the objective as the child understood it, so misreadings show up at the parent (the brief-comprehension loss in He's model).
4. **Constraints and caveats:** limits on how the result may be used, and anything the child could not check.
5. **Artifact references:** paths or IDs for large outputs and the full transcript, never inline copies.
6. **Size cap with escalation:** a hard token cap (start near 1,000 to 2,000) plus a way for the parent to ask for more, by resuming the child or reading the raw record.
7. **Admission check:** a deterministic or separate-verifier pass that confirms each claimed finding points at real evidence before it enters the parent's window.

**Open questions for this facet**

- What cap and field set work best per model size? No source compares return formats head to head on small models.
- When should a parent escalate to the raw trail? TierMem's router caught 71.7% of cases needing raw evidence; there is no equivalent for delegated results.
- How are returns from several children merged and reconciled? That belongs to the separate result synthesis thread; this section covers a single child's return only.

## Failure modes and how to measure them

Measure survival of each kind of information separately, because aggregate accuracy hides the losses that matter.

| Failure mode | What happens | How to measure | Source |
| --- | --- | --- | --- |
| Context rot | Accuracy falls as the window fills; agents give up or hedge | Classify end states (give up, uncertain, confident, none); score per-step struggle | [Xia et al., 2026](https://arxiv.org/html/2606.29718v1); [Chroma, Jul 2025](https://www.trychroma.com/research/context-rot) |
| Governance decay | Constraints vanish in compaction; agent then violates them | Policy turn, long benign filler to force compaction, then a prohibited request; grade the tool call deterministically | [Chen, Jun 2026](https://arxiv.org/pdf/2606.22528) |
| Boundary collapse | Facts survive the handoff but usage limits do not | Score boundary survival and fact survival separately | [Wang et al., Aug 2026](https://arxiv.org/html/2608.29028v1) |
| Requirement corruption | A requirement is lost, mutated in transit, or extracted wrongly | Inject threats at each stage; compare against oracle manifests to isolate extraction error | [Chen et al., Nov 2026](https://arxiv.org/html/2611.07483v1) |
| Context collapse | Repeated full rewrites shrink context to generic text | Track context length and accuracy per update step | [ACE, Jan 2026](https://arxiv.org/html/2510.04618v2) |
| Goal drift | Agent loses the user's intent after summarization | Trigger compaction early (10 to 20% of window) and check objective retention and needle recovery from files | [LangChain, Jan 2026](https://www.langchain.com/blog/context-management-for-deepagents) |
| False shared state | Children assume they share state they do not have | Audit child outputs for references to unseen context | [Cognition, Apr 2026](https://cognition.com/blog/multi-agents-working) |
| Hidden task-set churn | Similar scores, different tasks solved | Compare per-task gains and losses, not only totals; report latency and billed cost, not tokens | [Satish et al., Sep 2026](https://arxiv.org/pdf/2609.32961) |
| Summarizer injection | Ingested data steers what the summary keeps | Adversarial content in tool results; check constraint survival | [Chen, Jun 2026](https://arxiv.org/pdf/2606.22528) |

Two method lessons from the December 2026 preregistered study: score tasks exactly instead of with an LLM judge where possible, and check whether an effect comes from an artifact such as empty summaries or an orchestrator that answers instead of delegating ([Chen et al., Dec 2026](https://arxiv.org/html/2612.04274v1)).

## Overlaps with the other concepts

| Concept | Where it touches context isolation |
| --- | --- |
| 1. Recursive decomposition | Each nested scope is a context boundary; the split-depth cost check above decides whether nesting pays. Recursive LMs make recursion over context itself a primitive. |
| 3. Adaptive orchestration | Compaction timing and fork-versus-brief choices are runtime structure changes; self-triggered compaction is one example. |
| 4. Dynamic delegation | The brief template and the "smart friend" fork are how a recruited capability gets its context. |
| 5. Evidence-driven replanning | Raw history kept addressable in files is what lets a later discovery revisit an earlier step. |
| 6. Verification and escalation | Clean-context reviewers and deterministic manifest checks are verification that depends on isolation. |
| 7. Harness-model interaction | Small models gain most from managed context: ACE on DeepSeek-V3.1, SelfCompact on 9B models, and Cognition's finding that weak primaries still struggle. |
| 8. Intent preservation | Pinned constraints, verbatim manifests and structured summaries (intent, artifacts, next steps) are the mechanism by which intent survives isolation. This is the heaviest overlap. |

## Open questions

- How do we extract constraints and boundaries reliably? Every pinning or signing defense fails when extraction is wrong, and one model family failed extraction on 22% of tasks.
- Does brief-only visibility beat full visibility for sub-agents? Preregistered results were not significant, with I² of 86%, so the answer may depend on the model.
- Can a harness learn per-model compaction policy automatically? No single policy wins across Qwen, GLM and Devstral.
- Where is the real crossover depth for splitting? The stylised model predicts depth 10 on one task, but the shallowest depth tested was 20.
- Do frontier models need explicit compaction rubrics, or do they detect rot on their own? SelfCompact tested only open-weight models.
- How should parallel writers share state safely? Cognition says swarms of writers still lack adoption and "the open problems are all communication problems."
- How do we defend summarizers against injection, including operator-impersonation notices that still beat pinning 10% to 17% of the time?
- What evaluation suite should TurboGoost adopt? A candidate set: ConstraintRot-style governance tests, BOUND-HANDOFF-style boundary tests, and per-task churn tracking.

## Annotated sources

Newest first. Dates are publication or arXiv version dates as shown on the page; two arXiv pages showed no date and are marked 2026 from their references.

| Date | Source | Type | Why it matters |
| --- | --- | --- | --- |
| 2 Dec 2026 | [What Survives Preregistered Testing in Multi-Agent Handoffs?](https://arxiv.org/html/2612.04274v1) (Chen, Zhu, Wang, Wang) | arXiv | 8,000+ workflows, nine models; single context never dominated; most handoff-design wins failed to replicate. |
| 5 Nov 2026 | [Signed but Not Safe: Requirement Integrity in Multi-Agent LLM Handoffs](https://arxiv.org/html/2611.07483v1) (Chen et al.) | arXiv | Signed verbatim manifests plus code checks; shows extraction is the trust boundary. |
| 5 Oct 2026 | [Attention Tax, Handoff Tax](https://arxiv.org/html/2610.06069) (Anchan, Sen) | arXiv | Formal model of when decomposition beats one long context. |
| 28 Sep 2026 | [Multi-Agent Context Engineering: Isolation, Forking, and Handoffs](https://futureagi.com/blog/organizing-context-in-a-multi-agent-harness/) (Future AGI) | Practitioner blog | Clear taxonomy of isolated, forked and shared modes with default rules. |
| 26 Sep 2026 | [Beyond Token Savings: Context Compression in LLM Agents](https://arxiv.org/pdf/2609.32961) (Satish et al., UT Austin) | arXiv | \~35,000 runs; compaction is model-specific, tokens mislead, cache invalidation raises latency. |
| 29 Aug 2026 | [Facts Without Rules: Boundary Metadata Collapse](https://arxiv.org/html/2608.29028v1) (Wang et al., UIUC) | arXiv | Boundaries and facts survive handoffs independently; typed allowlists fix leaks. |
| 2 Aug 2026 | [Context Compaction Theory](https://arxiv.org/html/2608.01326v1) (Tirmazi, Markelon, Bishop, Mitzenmacher) | arXiv | Compaction as one-way communication; provable loss; Bloom filter beats LLM summary on membership. |
| 10 Jul 2026 | [Self-Compacting Language Model Agents](https://arxiv.org/html/2606.23525v2) (Li et al., JHU and Apple) | arXiv | Model-chosen compaction timing; up to +18.1 points and 33 to 67% cheaper. |
| 27 Jun 2026 | [Governance Decay](https://arxiv.org/pdf/2606.22528) (Chen) | arXiv | ConstraintRot benchmark; compaction erases policies; constraint pinning fix. |
| 30 Jun 2026 (v3 27 Oct 2026) | [Diagnosing and Mitigating Context Rot in Long-horizon Search](https://arxiv.org/html/2606.29718v1) (Xia et al., SJTU and GAIR) | arXiv | Diagnoses rot as giving up; compares compaction, trimming and isolation. |
| 3 Jun 2026 | [What Should Agents Say? Action-state Communication](https://arxiv.org/html/2606.05304) (Huang, Wu, Zhang, SUTD) | arXiv | PACT return format; 38.7% fewer tokens at equal accuracy. |
| 9 May 2026 | [Slipstream: Trajectory-Grounded Compaction Validation](https://arxiv.org/html/2605.08580v1) (Chen et al., Princeton) | arXiv | Validate summaries against next steps; up to +8.8 points and 39.7% lower latency. |
| 22 Apr 2026 | [Multi-Agents: What's Actually Working](https://cognition.com/blog/multi-agents-working) (Walden Yan, Cognition) | Lab blog | Updates the 2025 stance: isolated reviewers, forked helpers, single-threaded writes. |
| 10 Apr 2026 | [Inside the Scaffold: Coding Agent Architectures](https://arxiv.org/pdf/2604.03515) (Rombaut) | arXiv | Source-level survey of how Codex CLI, OpenCode, OpenHands and others compact and spawn sub-agents. |
| Mar 2026 | [Context Cartography](https://arxiv.org/pdf/2603.20578) (Wu, Gartner) | arXiv (position) | Vocabulary for context zones and operators; no new experiments. |
| 29 Jan 2026 | [Agentic Context Engineering (ACE)](https://arxiv.org/html/2510.04618v2) (Zhang et al., ICLR 2026) | arXiv | Names context collapse and brevity bias; delta-update playbooks. |
| 28 Jan 2026 | [Context Management for Deep Agents](https://www.langchain.com/blog/context-management-for-deepagents) (LangChain) | Framework blog | Concrete thresholds: 20K-token offload, 85% trigger, structured summary, early-trigger evals. |
| 28 Jan 2026 | [Recursive Language Models](https://arxiv.org/html/2512.24601v2) (Zhang, Kraska, Khattab, MIT) | arXiv | Context as a REPL variable with recursive sub-calls. |
| Current Dec 2026 | [Codex subagents docs](https://learn.chatgpt.com/docs/agent-configuration/subagents) (OpenAI) | Framework docs | Built-in explorer and worker subagents; summary returns; read-heavy guidance. No date on page. |
| 4 Dec 2025 | [Architecting a context-aware multi-agent framework](https://developers.googleblog.com/architecting-efficient-context-aware-multi-agent-framework-for-production/) (Hangfei Lin, Google ADK) | Framework blog | Context as a compiled view; tiered session, memory and artifacts; include\_contents scoping. |
| 29 Sep 2025 | [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) (Anthropic) | Lab blog | Just-in-time retrieval, compaction, notes, sub-agents returning 1,000 to 2,000 tokens. |
| 29 Sep 2025 | [Managing context on the Claude Developer Platform](https://claude.com/blog/context-management) (Anthropic) | Lab blog | Context editing plus memory: +39%, 84% fewer tokens on a 100-turn eval. |
| 14 Jul 2025 | [Context Rot](https://www.trychroma.com/research/context-rot) (Hong, Troynikov, Huber, Chroma) | Technical report | Baseline evidence: 18 models degrade with input length. |
| 13 Jun 2025 | [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) (Anthropic) | Lab blog | Brief template, references instead of copies, 90.2% gain at about 15 times the tokens. |

Sources from 2025 are included where later work builds directly on them. Several 2026 arXiv papers are preprints and not yet peer reviewed.

## Peer-reviewed work and high-star repositories

**Peer-reviewed venues.** Most 2026 sources above are preprints. These went through a conference.

| Venue | Paper | Why it matters here |
| --- | --- | --- |
| EMNLP 2026 (Oct 2026) | [Context Compression for LLM Agents: A Survey of Methods, Failure Modes, and Evaluation](https://aclanthology.org/2026.emnlp-main.2396/) (Wang et al.) | Taxonomy by target, mechanism and control policy; failure modes split into pre-compression decision error, in-compression loss and post-compression access failure. A ready vocabulary for our failure table. |
| ICML 2026 (Jun 2026) | [ACON: Optimizing Context Compression for Long-horizon LLM Agents](https://www.microsoft.com/en-us/research/publication/acon-optimizing-context-compression-for-long-horizon-llm-agents/) (Kang et al., Microsoft Research) | Learns the compression guideline from paired runs where full context succeeds and compressed fails; cuts peak tokens 26 to 54%, keeps over 95% accuracy when distilled to small compressors, and lifts small agents up to 46%. Directly relevant to making cheaper models effective. |
| ICLR 2026 | [Agentic Context Engineering](https://arxiv.org/html/2510.04618v2) (Zhang et al.) | Already cited for context collapse and delta updates. |
| NeurIPS 2026 (poster, 10 Dec 2026) | [Recursive Language Models](https://neurips.cc/virtual/2026/poster/154541) (Zhang, Kraska, Khattab) | Already cited; the listing shows it as a poster, which we read as accepted. |

**High-star repositories.** Stars are from page snapshots taken on the dates shown, not live counts, and a star count measures attention, not quality.

| Repository | Stars | Snapshot | What to study for context isolation |
| --- | --- | --- | --- |
| [anomalyco/opencode](https://github.com/anomalyco/opencode) | 229.5k | 27 Nov 2026 | Task tool for sub-agents with scaffold-enforced permissions; prune old tool outputs, then summarize with a separate, cheaper compaction agent (per [Rombaut, Apr 2026](https://arxiv.org/pdf/2604.03515)). |
| [openai/codex](https://github.com/openai/codex) | 133.8k | 8 Nov 2026 | Spawn, send, wait and close tools with a depth limit; pre-turn and mid-turn compaction; custom subagents defined in TOML. |
| [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | 94.0k | 22 Nov 2026 | Delegation captured in an event stream and subject to condensation. |
| [mem0ai/mem0](https://github.com/mem0ai/mem0) | 68.1k | 30 Oct 2026 | Persistent memory layer; the cross-run memory option beside in-run compaction. |
| [langchain-ai/deepagents](https://github.com/langchain-ai/deepagents) | 31.1k | 7 Nov 2026 | Reference implementation of filesystem offload, summarization and sub-agents described in the LangChain post. |
| [letta-ai/letta](https://github.com/letta-ai/letta) | 25.4k | 7 Nov 2026 | Stateful agents with self-managed memory. |
| [google/adk-python](https://github.com/google/adk-python) | 22.0k | 28 Oct 2026 | Implementation of the compiled-view context model and include\_contents scoping. |
| [alexzhang13/rlm](https://github.com/alexzhang13/rlm) | 5.6k | 20 Sep 2026 | Reference library for recursive language models. |
| [RUC-NLPIR/Awesome-Long-Horizon-Agents](https://github.com/RUC-NLPIR/Awesome-Long-Horizon-Agents) | 839 | 17 Oct 2026 | Curated index of 750+ papers; its context and memory section lists ReSum, MemAgent, MEM1, HiAgent and A-Mem, which we have not yet reviewed. |

Limits of this pass: the GitHub API was rate limited and could not read repository dates, so we did not check commit recency; I did not inspect the code of these repositories, only their pages and the papers that describe them. The ReSum, MemAgent, MEM1, HiAgent, A-Mem and PACE papers listed on the curated index are reviewed in the next section.

## Working-memory papers: what each adds

All six describe a single agent managing its own window, so they inform what a child should do inside its isolated context and how its return is compressed. None tests multi-agent handoffs. Five are peer reviewed.

| Paper | Venue and date | Mechanism | Result | Lesson for isolation |
| --- | --- | --- | --- | --- |
| [PACE: Predictive Adaptive Context Extraction](https://aclanthology.org/2026.acl-long.1252/) (Wei et al.) | ACL 2026, Jul 2026 | Predicts how relevant each past item will be to the next step and stores it at matching detail | Sustains 4,897 steps; reports +66.2 over full-context ReAct and +5.1 over folding baselines (units not stated on the page) | Detail level should vary per item, not one summary for everything; fits the pinned-plus-compressed split. |
| [MemAgent](https://proceedings.iclr.cc/paper_files/paper/2026/hash/4264ee4376776907c0b87ed70b959585-Abstract-Conference.html) (Yu et al.) | ICLR 2026 | Reads in segments and overwrites a memory; trained end to end with RL | Trained on 32K text with an 8K window, extrapolates to 3.5M-token QA with under 5% loss in the arXiv abstract (the ICLR abstract says under 10%); over 95% on the 512K RULER test. Memory is fixed at 1,024 tokens with 5,000-token chunks | A trained, overwrite-style memory can beat prompting, but needs RL training. |
| [HiAgent](https://aclanthology.org/2025.acl-long.1575) (Hu et al.) | ACL 2025, Jul 2025 | Subgoals as memory chunks; replaces a finished subgoal's history with a summary | Success 21% to 42%, 3.8 fewer steps and 35% fewer context tokens, averaged over five tasks. One backbone (GPT-4 Turbo), one benchmark, ablations on one task | Compact at subgoal boundaries; the same trigger the self-compaction paper favors, and it maps to a child's return when its subtask completes. |
| [A-Mem](https://proceedings.neurips.cc/paper_files/paper/2025/hash/19909c36f51abc4856b4560aff3d36d6-Abstract-Conference.html) (Xu et al.) | NeurIPS 2025 | Structured notes with keywords and tags, linked to related notes, older notes updated as new ones arrive | LoCoMo multi-hop F1 45.85 vs 25.52 for MemGPT (GPT-4o-mini); about 1,200 tokens per memory operation vs about 16,900. Link generation is the critical part; quality depends on the underlying model; text only | Linked, attributed notes suit cross-child memory; update-in-place risks the collapse seen in ACE unless done by delta. |
| [ReSum](https://arxiv.org/html/2509.13313v3) (Wu et al.) | Preprint; arXiv 16 Sep 2025, v3 26 Mar 2026 | Triggered goal-oriented summary tool; RL variant for the summarizer | About +4.5% over ReAct untrained, +8.2% more with RL; BrowseComp Pass@1 12.8% to 16.0% | A specialized summarizer model helps; train the compressor, not just the agent. |
| [MEM1](https://arxiv.org/html/2506.15841v2) (Zhou et al.) | ICLR 2026 poster (conference listing); arXiv 18 Jun 2025 | Constant-size internal state merged each turn; earlier turns dropped; PPO training on a 7B model | Uses 27.1% of the peak tokens and 29.3% of the time of a 14B baseline on a 16-objective QA task | Small models can run in near-constant context, but only where rewards are verifiable. |

**What this adds to the brief**

- **Compaction timing and detail are learnable.** PACE, ReSum and ACON (ICML 2026, above) all learn or predict what to keep. For a harness serving small models, this supports training or distilling a compressor instead of hand-writing summary prompts.
- **Subgoal boundaries are natural compaction points.** HiAgent and the self-compaction work agree, and a child finishing its subtask is the same event as its return, so one compression step can serve both.
- **Trained memory is a different tradeoff.** MemAgent and MEM1 need RL and verifiable rewards; the training-free methods (ReSum untrained, SelfCompact, ACE) are the realistic starting point for TurboGoost, with trained compressors as a later upgrade.
- **Gap that remains.** None of the six measures constraint survival, boundary survival or handoff fidelity, so the governance and boundary tests in the failure-modes table are still the only direct evidence on those risks.

## Second-pass verification notes

This pass checked submission dates on arXiv, confirmed venues where a listing exists, and read the full results pages for HiAgent, MemAgent and A-Mem instead of abstracts. Corrections are already applied in the sections above.

**Corrections made**

- MEM1 is a peer-reviewed paper: the ICLR 2026 site lists it as a poster ([listing](https://iclr.cc/virtual/2026/poster/10008961)). It was labeled a preprint earlier.
- The DELM paper's first author is Mao, with five co-authors; it was first submitted 9 Jun 2026 and revised 4 Oct 2026 ([arXiv](https://arxiv.org/abs/2606.10662)).
- MemAgent's abstracts disagree on extrapolation loss (under 5% on arXiv, under 10% in the ICLR abstract); both are now shown.
- HiAgent's gains are now stated with their limits: one backbone, one benchmark, and ablations on a single task.
- Three undated sources now carry arXiv dates: Xia et al. (30 Jun 2026), Huang et al. (3 Jun 2026) and Wang et al. (29 Aug 2026).

**Sources cited inline and not in the main source table**

| Date | Source | Venue status |
| --- | --- | --- |
| 16 Sep 2026 | [Decomposition Buys Integrity, Not Yield](https://arxiv.org/html/2609.17464v1) (He) | Preprint |
| 9 Jun 2026 | [Decentralized Multi-Agent Systems with Shared Context](https://arxiv.org/abs/2606.10662) (Mao et al.) | Preprint |
| 20 Feb 2026 | [From Lossy to Verified: A Provenance-Aware Tiered Memory](https://arxiv.org/abs/2602.17913) (Zhu et al.) | Preprint |
| 14 Apr 2026 | [Dive into Claude Code](https://arxiv.org/html/2604.14228v1) (Liu et al.) | Preprint |
| Oct 2026 | [Context Compression for LLM Agents: A Survey](https://aclanthology.org/2026.emnlp-main.2396/) (Wang et al.) | EMNLP 2026 |
| Jun 2026 | [ACON](https://www.microsoft.com/en-us/research/publication/acon-optimizing-context-compression-for-long-horizon-llm-agents/) (Kang et al.) | ICML 2026 (per Microsoft Research page) |
| Jul 2026 | [PACE](https://aclanthology.org/2026.acl-long.1252/) (Wei et al.) | ACL 2026 |
| 2025 and 2026 | [MemAgent](https://proceedings.iclr.cc/paper_files/paper/2026/hash/4264ee4376776907c0b87ed70b959585-Abstract-Conference.html), [MEM1](https://arxiv.org/abs/2506.15841), [HiAgent](https://aclanthology.org/2025.acl-long.1575), [A-Mem](https://proceedings.neurips.cc/paper_files/paper/2025/hash/19909c36f51abc4856b4560aff3d36d6-Abstract-Conference.html), [ReSum](https://arxiv.org/abs/2509.13313) | ICLR 2026, ICLR 2026, ACL 2025, NeurIPS 2025, preprint. HiAgent's arXiv version is from 2024; we cite its 2025 publication. |
| Current Dec 2026 | [Claude Code subagent docs](https://code.claude.com/docs/en/subagents) | Vendor docs, undated |

**Still open after this pass**

- **Repository recency:** star counts come from page snapshots; GitHub's API was rate limited, so commit dates and releases are unchecked, and no repository code was read. Claude Code, LangGraph, AutoGen and CrewAI were not counted.
- **Venue for the recursive-LM paper:** the NeurIPS 2026 listing exists, but the arXiv page notes no acceptance, so treat acceptance as likely, not confirmed.
- **PACE units:** the +66.2 and +5.1 gains have no stated units on the page read; the paper itself should be checked before quoting them.
- **Most 2026 handoff evidence is preprint,** from small open-weight models on synthetic tasks, which is why no lesson above is graded Strong.
- **No head-to-head test** of return formats or brief-versus-full visibility exists on small models; this is the main research gap for TurboGoost.

## Links index: papers and repositories

Every paper and repository used in this brief, with direct links. The "Status" column says what the item still needs; numbers refer to the Needs further review table.

**Papers**

| Paper | Links | Status |
| --- | --- | --- |
| What Survives Preregistered Testing in Multi-Agent Handoffs? (Dec 2026) | [arXiv](https://arxiv.org/abs/2612.04274) | Preprint (10, 11, 9) |
| Signed but Not Safe (Nov 2026) | [arXiv](https://arxiv.org/abs/2611.07483) | Preprint (10, 11, 9) |
| Attention Tax, Handoff Tax (Oct 2026) | [arXiv](https://arxiv.org/abs/2610.06069) | Preprint (10, 9) |
| Beyond Token Savings (Sep 2026) | [arXiv](https://arxiv.org/abs/2609.32961) | Preprint (10) |
| Decomposition Buys Integrity, Not Yield (Sep 2026) | [arXiv](https://arxiv.org/abs/2609.17464) | Preprint (10) |
| Facts Without Rules (Aug 2026) | [arXiv](https://arxiv.org/abs/2608.29028) | Preprint (10, 11, 9) |
| Context Compaction Theory (Aug 2026) | [arXiv](https://arxiv.org/abs/2608.01326) | Preprint (10, 9) |
| Self-Compacting Language Model Agents (Jul 2026) | [arXiv](https://arxiv.org/abs/2606.23525) | Preprint (10, 9) |
| Governance Decay (Jun 2026) | [arXiv](https://arxiv.org/abs/2606.22528) | Preprint (10, 11) |
| Diagnosing and Mitigating Context Rot in Long-horizon Search (Jun 2026) | [arXiv](https://arxiv.org/abs/2606.29718) | Preprint (10) |
| What Should Agents Say? (Jun 2026) | [arXiv](https://arxiv.org/abs/2606.05304) | Preprint (10) |
| Decentralized Multi-Agent Systems with Shared Context (Jun 2026) | [arXiv](https://arxiv.org/abs/2606.10662) | Preprint (10) |
| Slipstream (May 2026) | [arXiv](https://arxiv.org/abs/2605.08580) | Preprint (10) |
| Dive into Claude Code (Apr 2026) | [arXiv](https://arxiv.org/abs/2604.14228) | Preprint (10) |
| Inside the Scaffold (Apr 2026) | [arXiv](https://arxiv.org/abs/2604.03515) | Preprint (10, 9) |
| Context Cartography (Mar 2026) | [arXiv](https://arxiv.org/abs/2603.20578) | Position paper, preprint (10) |
| From Lossy to Verified: TierMem (Feb 2026) | [arXiv](https://arxiv.org/abs/2602.17913) | Preprint (10, 13) |
| Recursive Language Models | [arXiv](https://arxiv.org/abs/2512.24601), [NeurIPS 2026 listing](https://neurips.cc/virtual/2026/poster/154541) | Acceptance unconfirmed (4) |
| Agentic Context Engineering (ACE) | [arXiv](https://arxiv.org/abs/2510.04618), [ICLR 2026 listing](https://iclr.cc/virtual/2026/10018667) | ICLR 2026 |
| ReSum | [arXiv](https://arxiv.org/abs/2509.13313) | Preprint (10) |
| MEM1 | [arXiv](https://arxiv.org/abs/2506.15841), [ICLR 2026 listing](https://iclr.cc/virtual/2026/poster/10008961) | ICLR 2026 (9) |
| MemAgent | [arXiv](https://arxiv.org/abs/2507.02259), [ICLR 2026 paper page](https://proceedings.iclr.cc/paper_files/paper/2026/hash/4264ee4376776907c0b87ed70b959585-Abstract-Conference.html) | ICLR 2026 (7, 9) |
| HiAgent | [arXiv](https://arxiv.org/abs/2408.09559), [ACL 2025](https://aclanthology.org/2025.acl-long.1575) | ACL 2025 (8) |
| A-Mem | [arXiv](https://arxiv.org/abs/2502.12110), [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/19909c36f51abc4856b4560aff3d36d6-Abstract-Conference.html) | NeurIPS 2025 (8) |
| PACE | [ACL 2026](https://aclanthology.org/2026.acl-long.1252/) | ACL 2026 (6) |
| ACON | [Microsoft Research page](https://www.microsoft.com/en-us/research/publication/acon-optimizing-context-compression-for-long-horizon-llm-agents/) | ICML 2026 unconfirmed (5) |
| Context Compression for LLM Agents: A Survey | [ACL Anthology (EMNLP 2026)](https://aclanthology.org/2026.emnlp-main.2396/) | EMNLP 2026 |
| Context Rot (Chroma, 2025) | [report](https://www.trychroma.com/research/context-rot) | Technical report |

**Repositories** (star counts are snapshots; see items 1 to 3)

| Repository | Link | Stars | Snapshot |
| --- | --- | --- | --- |
| opencode | [github.com/anomalyco/opencode](https://github.com/anomalyco/opencode) | 229.5k | 27 Nov 2026 |
| codex | [github.com/openai/codex](https://github.com/openai/codex) | 133.8k | 8 Nov 2026 |
| OpenHands | [github.com/OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | 94.0k | 22 Nov 2026 |
| mem0 | [github.com/mem0ai/mem0](https://github.com/mem0ai/mem0) | 68.1k | 30 Oct 2026 |
| deepagents | [github.com/langchain-ai/deepagents](https://github.com/langchain-ai/deepagents) | 31.1k | 7 Nov 2026 |
| letta | [github.com/letta-ai/letta](https://github.com/letta-ai/letta) | 25.4k | 7 Nov 2026 |
| adk-python | [github.com/google/adk-python](https://github.com/google/adk-python) | 22.0k | 28 Oct 2026 |
| rlm | [github.com/alexzhang13/rlm](https://github.com/alexzhang13/rlm) | 5.6k | 20 Sep 2026 |
| Awesome-Long-Horizon-Agents | [github.com/RUC-NLPIR/Awesome-Long-Horizon-Agents](https://github.com/RUC-NLPIR/Awesome-Long-Horizon-Agents) | 839 | 17 Oct 2026 |

Vendor and framework pages are linked in the annotated source table above.

---

<a id="source-6"></a>

## Appendix 6. Adaptive orchestration

# Adaptive orchestration: how execution structure changes safely at runtime

2026-12-09 · <span atom="mention" principal="u_m_pWkNNORpoWepOsgMgc1g">@u_m_pWkNNORpoWepOsgMgc1g</span>

## Summary

Execution structure changes safely at runtime when the change is treated as a proposed, typed edit to an explicit graph, checked against invariants the agent cannot alter, trialed before it takes live traffic, and committed atomically with a rollback path. The 2026 literature converges on this shape from three directions: research on test-time topology optimization, governance work on self-modifying runtimes, and durable-execution infrastructure.

The evidence that adaptation pays is now solid. Picking a topology per task beats any fixed topology by 12–23% with the same models ([AdaptOrch, Feb 2026](https://arxiv.org/abs/2602.16873)), and learned graph editing at test time reaches state-of-the-art accuracy with no extra LLM calls for the edits ([MorphFlow, Dec 2026](https://arxiv.org/abs/2612.09006)). The evidence that unconstrained adaptation is dangerous is equally solid: an evolution path without a gate persisted 40 of 40 injected attacks ([Lin et al., Jun 2026](https://arxiv.org/abs/2606.23075)).

The practical answer for TurboGoost: let models propose structure, but let the harness own the grammar of allowed edits, the invariants, the trial, and the commit. Keep limits (permissions, budgets, human gates) outside anything the orchestrator can rewrite.

## Critical lessons and patterns

Seven lessons matter most. Evidence strength is rated by source type: **strong** is peer-reviewed or first-hand production reporting, **moderate** is a preprint with real-model experiments, **weak** is conceptual, simulated or analytical.

| \#  | Lesson                                                                                                                                        | Evidence                                                                                                                                                                                                                                                                                                                                                                          | Strength                               |
|-----|-----------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------|
| 1   | Limits must be enforced in code the agent cannot edit. Prompt rules that list protected fields failed on requests that only described a goal. | Without an enforced floor a frontier model wrote a protected field on 25 of 72 requests; with it, 0 of 167 got through ([Hossain and Mahmud, Oct 2026](https://arxiv.org/abs/2610.06274)). Two models, one agent.                                                                                                                                                                 | Moderate                               |
| 2   | LLM-driven spawning fails by over-spawning and vague delegation unless the harness caps it.                                                   | Early agents spawned 50 subagents for simple queries and duplicated work ([Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system)).                                                                                                                                                                                                                        | Strong (first-hand production account) |
| 3   | Most of the gain from restructuring may come from restructuring at all, not from clever restructuring.                                        | In ATM a random split reached 53.3% code success versus 61.7% for the intelligent split, against a 3.3% baseline built to fail ([Sidik et al., Jun 2026](https://arxiv.org/abs/2607.20488)). Gains against weak baselines should not be read as general.                                                                                                                          | Moderate, in-house workloads           |
| 4   | Small typed edits starting from a proven structure are the most credible learned approach.                                                    | MorphFlow, accepted to AAAI 2027, edits proven graphs with a 3.48 MB policy and reports 80.64% across five benchmarks ([Liu et al.](https://arxiv.org/abs/2612.09006)); [MASS](https://proceedings.iclr.cc/paper_files/paper/2026/file/1ab4e0e8f35078109bc78d7b465d306f-Paper-Conference.pdf) (ICLR 2026) also finds prompts should be tuned before agents or topology are added. | Moderate to strong                     |
| 5   | A structure change should be trialed before it takes live traffic, and that trial has a real cost.                                            | ATM's shadow window ran 5 tasks and cost about 17% extra budget per mutation (Sidik et al.). Conceptual designs reach the same conclusion without data ([Garralda-Barrio, May 2026](https://arxiv.org/abs/2605.27328)).                                                                                                                                                           | Moderate                               |
| 6   | Safe single edits can add up to unsafe drift, and the evolution path itself is the main attack surface.                                       | An ungated evolution path persisted 40 of 40 attacks while an approval gate blocked all of them ([Lin et al., Jun 2026](https://arxiv.org/abs/2606.23075)); reverting a self-description restored only part of baseline behavior ([Tallam, Apr 2026](https://arxiv.org/abs/2604.14717)). The 40% over 50 generations figure is an illustration, not a measurement.                | Weak to moderate                       |
| 7   | In-flight work should stay pinned to the structure and code it started on; upgrades happen at boundaries.                                     | Temporal Worker Versioning is generally available and Anthropic uses rainbow deployments ([Temporal, Mar 2026](https://temporal.io/blog/ga-worker-versioning-public-preview-upgrade-on-continue-as-new)).                                                                                                                                                                         | Strong (shipped infrastructure)        |

**Adopt**

- Hold the plan as a versioned graph the harness owns, and let models only propose typed edits to it.

- Put limits (permissions, budgets, human gates, fan-out and depth caps) in tool code outside the orchestrator's reach.

- Require a sustained signal before changing structure, then trial the change on live inputs, commit in one step, and keep a rollback path and cooldown.

- Auto-commit only low-risk edits; send edits that touch limits or external effects to a human.

- Record why each change was made and what it must preserve in an append-only log.

**Avoid**

- Letting the orchestrator edit its own limits, or relying on prompts to protect them.

- Unbounded LLM-decided spawning, and delegation without a clear scope.

- Using the same model to propose a change and judge it.

- Applying a new structure to branches already running.

- Treating benchmark gains as proof for TurboGoost: no standard benchmark for runtime restructuring exists, and most 2026 evidence here comes from in-house workloads.

## Key findings

1.  **Structure is now the main lever, not the model.** AdaptOrch argues that frontier models have converged on benchmarks, so orchestration variance can exceed model-selection variance by about 20× on coding. Its router picks parallel, sequential, hierarchical or hybrid execution from the shape of the task DAG and gains 12–23% over fixed topologies ([Yu, Feb 2026](https://arxiv.org/abs/2602.16873)).

2.  **Small edits from a good prior beat building from scratch.** MorphFlow starts from a population of proven graphs and applies a few typed atomic edits, screened for validity, chosen by a 3.48 MB policy that makes no LLM calls. It reports 80.64% average across five benchmarks ([Liu et al., Dec 2026](https://arxiv.org/abs/2612.09006), accepted to AAAI 2027). AgentConductor similarly refines a density-controlled layered DAG from execution feedback, with up to 14.6% higher pass@1 and 68% lower token cost ([arXiv, Feb 2026](https://arxiv.org/abs/2602.17100)).

3.  **A learned orchestrator converges on compact, cyclic structures.** The “puppeteer” picks the next agent step by step, trained with REINFORCE on quality minus cost. Over training, graphs move from chains to trees to cycles around hub agents, and larger models learn to use fewer agents ([Dang et al., NeurIPS 2025](https://arxiv.org/abs/2505.19591)).

4.  **Safe runtime restructuring needs explicit invariants plus a shadow trial.** Autonomous Topology Mutation splits an overloaded agent only after a six-signal bottleneck index breaches a frozen threshold three ticks in a row. It enforces capability monotonicity (children get subsets of the parent’s tools and trust), state-routing completeness (every memory atom goes somewhere or is logged as dropped), and shadow-before-live (5 shadow tasks, commit only on non-regression). Code success rose from 3.3% to 61.7%; the shadow window costs about 17% extra budget per mutation ([Sidik et al., Jun 2026](https://arxiv.org/abs/2607.20488)).

5.  **Prompts do not protect limits; the tool must.** Without an enforced floor, a frontier model wrote a protected config field on 25 of 72 ordinary requests. With the floor inside the configuration tool, 0 of 167 protected writes got through, though models tried 65 times ([Hossain and Mahmud, Oct 2026](https://arxiv.org/abs/2610.06274)).

6.  **Unguarded evolution paths are the main attack surface.** In a 25-cell module-by-lifecycle threat matrix, 17 cells have no effective mitigation. The autonomous evolution path persisted 40 of 40 attacks; an approval gate blocked all of them. Small per-generation losses compound: 1% per generation is about 40% over 50 ([Lin et al., Jun 2026](https://arxiv.org/abs/2606.23075)). Workflow evolution is one of four named “misevolution” pathways ([Shao et al., ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/a24cd16bc361afa78e57d31d34f3d936-Abstract-Conference.html)).

7.  **Drift is gradual and only partly reversible.** Reverting an agent’s visible self-description after memory accumulates restored only part of baseline behavior (hysteresis ratio 0.68), and monitored layers push change toward unmonitored ones ([Tallam, Apr 2026](https://arxiv.org/abs/2604.14717)).

8.  **Infrastructure has caught up for in-flight changes.** Temporal Worker Versioning went GA in 2026: running workflows stay pinned to the code that started them, and long-sleeping agents can opt into new code at their next continue-as-new ([Temporal, Mar 2026](https://temporal.io/blog/ga-worker-versioning-public-preview-upgrade-on-continue-as-new); [Replay 2026, May 2026](https://cpfc.temporal.io/blog/replay-2026-product-announcements)). The LangGraph plugin checkpoints every node and pauses only the branch awaiting a human ([Temporal, Jul 2026](https://temporal.io/blog/temporal-langgraph-plugin-durable-execution)). Anthropic uses rainbow deployments so mid-run agents are never cut over ([Anthropic, Jun 2025, updated Oct 2026](https://www.anthropic.com/engineering/multi-agent-research-system)).

9.  **Static verification works for declared graphs but not yet for generated ones.** Agentproof checks LangGraph, CrewAI, AutoGen and ADK graphs against DFA-compiled temporal policies in under a second at 5,000 nodes; 55% of sample workflows violated a human-gate policy ([Xavier et al., Mar 2026](https://arxiv.org/abs/2603.20356)). It needs the graph up front, so runtime-generated structure falls back to trace checking.

## Competing approaches

Approaches differ mainly in when structure is decided and who is allowed to change it. The survey by Yue et al. frames this as static scaffolds versus run-specific graphs decided before or during execution ([EMNLP Findings, Oct 2026](https://aclanthology.org/2026.findings-emnlp.1393/)).

| Approach                          | Example                                                                                             | When structure changes                                               | Safety lever                                                | Strength                         | Weakness                                                        |
|-----------------------------------|-----------------------------------------------------------------------------------------------------|----------------------------------------------------------------------|-------------------------------------------------------------|----------------------------------|-----------------------------------------------------------------|
| Declared graph, runtime routing   | [LangGraph Send/Command](https://docs.langchain.com/oss/python/langgraph/graph-api-send-command.md) | Fan-out width and branch choice per run; nodes fixed at compile time | Destinations must be declared; static verification possible | Auditable, verifiable, cheap     | Cannot add new kinds of work mid-run                            |
| Topology router                   | [AdaptOrch](https://arxiv.org/abs/2602.16873)                                                       | Once per task, after decomposition                                   | Choice limited to 4 known patterns                          | Simple, linear-time, no training | Thresholds hand-calibrated; no mid-run change                   |
| Learned graph editor              | [MorphFlow](https://arxiv.org/abs/2612.09006), [AgentConductor](https://arxiv.org/abs/2602.17100)   | Small typed edits at test time                                       | Validity screening; starts from proven prior                | High accuracy at low cost        | Needs offline training and a benchmark-like reward              |
| Learned step-wise orchestrator    | [Puppeteer](https://arxiv.org/abs/2505.19591)                                                       | Every step: picks next agent                                         | Cost term in reward; terminator agent                       | Emergent efficient structures    | Opaque policy; hard to audit or bound                           |
| LLM lead agent spawning subagents | [Anthropic research system](https://www.anthropic.com/engineering/multi-agent-research-system)      | Lead decides count and scope at will                                 | Prompted scaling rules; checkpoints                         | Flexible for open-ended work     | Over-spawning (50 subagents for simple queries), duplicate work |
| Capability hiring with eviction   | [Self-Evolving Concierge](https://arxiv.org/abs/2601.09742)                                         | Async engine hires specialists on detected gaps                      | LRU eviction caps resources                                 | Keeps base agent small           | Few published safety details or numbers                         |
| Invariant-guarded mutation        | [ATM](https://arxiv.org/abs/2607.20488)                                                             | On sustained bottleneck signal                                       | Hard invariants, shadow trial, rollback, cooldown           | Strongest published safety story | About 17% overhead per mutation; in-house benchmarks            |
| Governed harness evolution        | [Garralda-Barrio](https://arxiv.org/abs/2605.27328), [OpenKedge](https://arxiv.org/abs/2604.08601)  | Through a proposal, review and promotion pipeline                    | Change contracts, policy-as-code, evidence chains           | Fits regulated settings          | Mostly conceptual or simulated                                  |

### High-star open-source implementations

Star counts read from the GitHub search API on 2026-12-09. Last-push dates show which projects are active. Which runtime-structure feature each repo offers is from its documentation or my reading of the project, except LangGraph, which is covered above.

| Repo                                                                          | Stars  | Last push  | Runtime-structure relevance                                                                                           |
|-------------------------------------------------------------------------------|--------|------------|-----------------------------------------------------------------------------------------------------------------------|
| [FoundationAgents/MetaGPT](https://github.com/FoundationAgents/MetaGPT)       | 71,601 | 2026-01-21 | Role-based software-team pipeline; fixed SOP structure, so a contrast case for adaptive designs. Less active in 2026. |
| [microsoft/autogen](https://github.com/microsoft/autogen)                     | 61,978 | 2026-11-12 | Conversational multi-agent with selectable group-chat managers; speaker selection is a runtime routing choice.        |
| [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI)                       | 61,641 | 2026-12-09 | Sequential and hierarchical crews with a manager agent that delegates.                                                |
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph)           | 46,016 | 2026-12-09 | Declared graph with runtime Send and Command routing; durable checkpoints.                                            |
| [OpenBMB/ChatDev](https://github.com/OpenBMB/ChatDev)                         | 34,948 | 2026-11-06 | From the same group as the puppeteer paper (Dang et al., NeurIPS 2025); multi-agent software company.                 |
| [langchain-ai/deepagents](https://github.com/langchain-ai/deepagents)         | 31,872 | 2026-12-09 | Planning tool plus runtime-spawned subagents; the closest open analogue to the lead-agent pattern.                    |
| [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | 31,113 | 2026-12-09 | Handoffs between agents plus guardrails; temporal integration listed in Replay 2026.                                  |
| [temporalio/temporal](https://github.com/temporalio/temporal)                 | 24,961 | 2026-12-09 | Durable execution server behind worker versioning and the agent plugins above.                                        |
| [google/adk-python](https://github.com/google/adk-python)                     | 22,601 | 2026-12-09 | Sequential, parallel and loop workflow agents plus LLM-driven transfer; runs on Temporal.                             |
| [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai)               | 21,605 | 2026-12-09 | Typed agents with graph support and agent-as-tool delegation.                                                         |

Most popular frameworks make structure change a runtime routing decision inside a declared graph or a manager-led delegation. None of the ones above documents the invariant, shadow and rollback pipeline from the papers; I did not read their code to confirm that. The pipeline in the design patterns section would be new engineering on top of them.

## Design patterns for TurboGoost

These patterns combine the sources above into one change pipeline. Each names where it comes from; the combination is our synthesis.

1.  **Plan as data, not as prompt.** Keep the execution graph as an explicit, versioned object the harness can diff, verify and replay. Models propose edits to it; they never hold it only in context. (Sources: [LangGraph Send and Command](https://docs.langchain.com/oss/python/langgraph/graph-api-send-command.md), [Agentproof](https://arxiv.org/abs/2603.20356), [Anthropic research system](https://www.anthropic.com/engineering/multi-agent-research-system).)

2.  **A small edit grammar.** Allow only typed operations such as add node, remove node, split agent, rewire edge, widen fan-out, and change topology pattern. Reject anything else at parse time. (Sources: [MorphFlow](https://arxiv.org/abs/2612.09006), [AdaptOrch](https://arxiv.org/abs/2602.16873).)

3.  **Trigger on sustained signals, with hysteresis.** Require a measured breach (queue depth, retry loops, tool errors, context thrash) for several consecutive ticks against a threshold frozen after warmup. Back off exponentially after a rollback. (Source: [ATM](https://arxiv.org/abs/2607.20488), K=3, cooldown 5 to 60 minutes.)

4.  **Invariants the orchestrator cannot edit.** Check every proposed edit against hard rules enforced in code: no child gains tools or trust beyond its parent, no state is silently dropped, human gates stay on every path that reaches a risky action, total budget never rises without approval. (Sources: [ATM](https://arxiv.org/abs/2607.20488), [containment floor](https://arxiv.org/abs/2610.06274), [Agentproof](https://arxiv.org/abs/2603.20356).)

5.  **Shadow, then commit atomically.** Run the candidate structure on the same inputs while the incumbent keeps serving, judge non-regression, then swap in one step, keeping stable agent ids and addresses. Size shadow windows to risk, since they cost real budget. (Source: [ATM](https://arxiv.org/abs/2607.20488).)

6.  **Pin in-flight work; upgrade at boundaries.** A running branch finishes on the structure and code it started with. New structure applies at a natural checkpoint, the equivalent of continue-as-new. (Sources: [Temporal Worker Versioning](https://temporal.io/blog/ga-worker-versioning-public-preview-upgrade-on-continue-as-new), [Anthropic rainbow deployments](https://www.anthropic.com/engineering/multi-agent-research-system).)

7.  **Change contracts and an evidence chain.** Every committed edit records what changed, the expected gain, the invariants preserved, the rollback condition, and the outcome, in an append-only log. This gives the replanning and intent-preservation threads something to read. (Sources: [Garralda-Barrio](https://arxiv.org/abs/2605.27328), [OpenKedge](https://arxiv.org/abs/2604.08601).)

8.  **Graduated authority.** Low-risk edits (fan-out width, retries) auto-commit; structural edits (new agent types, new tools) need shadow plus judge; edits touching limits or external effects escalate to a human. (Sources: [OpenKedge](https://arxiv.org/abs/2604.08601), [Lin et al.](https://arxiv.org/abs/2606.23075).)

9.  **Watch trajectories, not single edits.** Track cumulative drift across many small edits, because individually safe changes compound. (Sources: [Tallam](https://arxiv.org/abs/2604.14717), [Lin et al.](https://arxiv.org/abs/2606.23075).)

10. **Budget rules for spawning.** Encode scaling rules (for example 1 agent for lookup, 2–4 for comparison, 10+ only for broad research) and cap depth and fan-out in the harness, not just the prompt. (Source: [Anthropic research system](https://www.anthropic.com/engineering/multi-agent-research-system).)

## Overlaps with the other concepts

| Concept                         | Where it touches adaptive orchestration                                                                                                                                                           |
|---------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. Recursive decomposition     | The decomposer’s DAG is the input [AdaptOrch](https://arxiv.org/abs/2602.16873) routes on; nested scopes are where structure edits land.                                                          |
| 2\. Context isolation           | Splitting an agent requires routing its memory to children without loss ([ATM](https://arxiv.org/abs/2607.20488)’s state-routing invariant).                                                      |
| 4\. Dynamic delegation          | Hiring and evicting specialists ([Self-Evolving Concierge](https://arxiv.org/abs/2601.09742)) is a structural edit; capability monotonicity bounds what delegates can do.                         |
| 5\. Evidence-driven replanning  | Replanning decides that structure should change; this concept decides how the change is applied safely.                                                                                           |
| 6\. Verification and escalation | Shadow judging, invariant checks and approval gates ([ATM](https://arxiv.org/abs/2607.20488), [OpenKedge](https://arxiv.org/abs/2604.08601)) are the verification layer for structure changes.    |
| 7\. Harness-model interaction   | [MorphFlow](https://arxiv.org/abs/2612.09006)’s tiny non-LLM editor and [AdaptOrch](https://arxiv.org/abs/2602.16873)’s convergence argument both shift intelligence from model into harness.     |
| 8\. Intent preservation         | Change contracts and evidence chains ([Garralda-Barrio](https://arxiv.org/abs/2605.27328), [OpenKedge](https://arxiv.org/abs/2604.08601)) carry the why of each structural decision across loops. |

## Open questions

- **Verifying generated graphs.** Static checkers such as [Agentproof](https://arxiv.org/abs/2603.20356) need the graph up front. Can each proposed edit be verified incrementally (graph × policy product, re-checked per edit) fast enough to sit on the hot path?

- **Cheap shadow trials.** [ATM](https://arxiv.org/abs/2607.20488)’s shadow window costs about 17% per mutation. What is the minimum trial that still catches regressions, and can a replay of recorded traces replace live shadowing?

- **Trustworthy judges.** Commit decisions rest on LLM judges. How do we keep the judge from being the weak link, especially when the same model family proposes and judges (optimizer–optimizee collapse in [Lin et al.](https://arxiv.org/abs/2606.23075))?

- **Mid-branch changes.** Pinning in-flight work is safe but slow to adapt. When is it worth migrating a running branch to new structure, and how is its state carried over?

- **Transfer of learned editors.** [MorphFlow](https://arxiv.org/abs/2612.09006) and the [puppeteer](https://arxiv.org/abs/2505.19591) are trained on benchmark rewards. Do their policies hold on open-ended, long-horizon work like TurboGoost’s?

- **Measuring drift.** What cumulative metric tells us a chain of individually safe edits has moved the system somewhere unsafe?

- **Evidence quality.** Many 2026 results use in-house workloads, tool stubs, or no experiments at all. Standard benchmarks for runtime restructuring do not yet exist; the [EMNLP survey](https://aclanthology.org/2026.findings-emnlp.1393/) proposes a minimum reporting protocol.

## Sources

Newest first. Every source is from 2025 or later; one is a June 2025 post that was updated in October 2026.

| Date                       | Source                                                                                                                                                      | Type                  | Why it matters                                                                                                                                                                                                                                                                                                        |
|----------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Dec 2026                   | [MorphFlow: Dynamic Test-Time Topology Optimization](https://arxiv.org/abs/2612.09006) (Liu et al.)                                                         | arXiv                 | Typed graph edits from a proven prior, 3.48 MB non-LLM policy, 80.64% average on 5 benchmarks. Accepted to AAAI 2027, submitted 5 Dec 2026 per its arXiv page. Also read through the [ArXivSignals summary](https://arxivsignals.io/papers/2612.09006); the arXiv abstract page was read directly on the second pass. |
| Oct 2026                   | [From Static Templates to Dynamic Runtime Graphs](https://aclanthology.org/2026.findings-emnlp.1393/) (Yue et al.)                                          | EMNLP Findings survey | Taxonomy by when structure is decided; proposes structure-aware evaluation and a minimum reporting protocol.                                                                                                                                                                                                          |
| Oct 2026                   | [What May an Agent Change About Itself?](https://arxivsignals.io/papers/2610.06274) (Hossain and Mahmud)                                                    | arXiv                 | Containment floor: 25 of 72 protected writes without it, 0 of 167 with it.                                                                                                                                                                                                                                            |
| Jul 2026                   | [Temporal LangGraph plugin](https://temporal.io/blog/temporal-langgraph-plugin-durable-execution)                                                           | Engineering blog      | Per-node checkpoints, cross-worker resume, branch-level human pauses.                                                                                                                                                                                                                                                 |
| Jun 2026                   | [Autonomous Topology Mutation](https://arxiv.org/abs/2607.20488) (Sidik et al.)                                                                             | arXiv                 | The most complete safe-restructuring design: 3 invariants, shadow trial, rollback, cooldown; 720 runs.                                                                                                                                                                                                                |
| Jun 2026                   | [Safety in Self-Evolving LLM Agent Systems](https://arxiv.org/abs/2606.23075) (Lin et al.)                                                                  | arXiv                 | 25-cell threat matrix; ungated evolution persisted 40 of 40 attacks. Abstract read on arXiv (no venue listed); detail via [Emergent Mind](https://www.emergentmind.com/papers/2606.23075).                                                                                                                            |
| May 2026                   | [Governed Evolution of Agent Runtimes](https://arxiv.org/abs/2605.27328) (Garralda-Barrio)                                                                  | arXiv, conceptual     | HarnessMutation change contracts and capability lifecycle from experimental to canonical. No experiments.                                                                                                                                                                                                             |
| May 2026                   | [Temporal Replay 2026 announcements](https://cpfc.temporal.io/blog/replay-2026-product-announcements)                                                       | Product blog          | Worker Versioning GA; ADK and OpenAI Agents SDK integrations.                                                                                                                                                                                                                                                         |
| Apr 2026                   | [Layered Mutability](https://arxiv.org/abs/2604.14717) (Tallam)                                                                                             | arXiv                 | Drift is gradual; reverting self-description restores only part of behavior (0.68 hysteresis). Preliminary.                                                                                                                                                                                                           |
| 2026                       | [OpenKedge](https://arxiv.org/abs/2604.08601) (He and Yu)                                                                                                   | arXiv                 | Intent proposals become bounded execution contracts; Cedar policies; evidence chain. Simulated results.                                                                                                                                                                                                               |
| Mar 2026                   | [Worker Versioning GA](https://temporal.io/blog/ga-worker-versioning-public-preview-upgrade-on-continue-as-new)                                             | Engineering blog      | Pinned vs auto-upgrade; upgrade on continue-as-new for long-sleeping agents.                                                                                                                                                                                                                                          |
| Mar 2026                   | [Agentproof](https://arxiv.org/abs/2603.20356) (Xavier et al.)                                                                                              | arXiv                 | Static verification of agent graphs across 4 frameworks; sub-second at 5,000 nodes.                                                                                                                                                                                                                                   |
| Feb 2026                   | [AgentConductor](https://arxiv.org/abs/2602.17100)                                                                                                          | arXiv                 | Density-controlled layered DAG refined from feedback; +14.6% pass@1, −68% tokens. Abstract read on arXiv; no venue listed.                                                                                                                                                                                            |
| Feb 2026                   | [AdaptOrch](https://arxiv.org/abs/2602.16873) (Yu)                                                                                                          | arXiv                 | Per-task topology routing; 12–23% over fixed topologies; convergence argument.                                                                                                                                                                                                                                        |
| Jan 2026                   | [Adaptive Orchestration: Self-Evolving Multi-Agent Systems](https://arxiv.org/abs/2601.09742) (Sampath and Baskaran)                                        | arXiv                 | Runtime hiring of specialists with LRU eviction. Abstract gives no numbers.                                                                                                                                                                                                                                           |
| 2026                       | [Your Agent May Misevolve](https://proceedings.iclr.cc/paper_files/paper/2026/hash/a24cd16bc361afa78e57d31d34f3d936-Abstract-Conference.html) (Shao et al.) | ICLR 2026             | Names workflow evolution as one of four misevolution pathways. Abstract only.                                                                                                                                                                                                                                         |
| n.d. (current)             | [LangGraph Send and Command](https://docs.langchain.com/oss/python/langgraph/graph-api-send-command.md)                                                     | Framework docs        | Runtime fan-out and routing inside a declared graph.                                                                                                                                                                                                                                                                  |
| Oct 2025                   | [Multi-Agent Collaboration via Evolving Orchestration](https://arxiv.org/abs/2505.19591) (Dang et al.)                                                      | NeurIPS 2025          | RL-trained step-wise orchestrator; emergent compact cyclic structures.                                                                                                                                                                                                                                                |
| Jun 2025, updated Oct 2026 | [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)                                           | Anthropic engineering | Spawning rules, over-spawning failures, resumable checkpoints, rainbow deployments.                                                                                                                                                                                                                                   |

### Additional peer-reviewed and survey sources

- [CARD: Towards Conditional Design of Multi-agent Topological Structures](https://arxiv.org/abs/2603.01089) (Wu et al., Mar 2026; the arXiv page lists no venue, so peer-review status is unconfirmed). A conditional graph generator that adapts communication topology to environmental changes such as model upgrades or tool changes; reports 90.50% HumanEval and 74.50% MATH averaged across models.

- [Multi-Agent Design: Optimizing Agents with Better Prompts and Topologies (MASS)](https://proceedings.iclr.cc/paper_files/paper/2026/file/1ab4e0e8f35078109bc78d7b465d306f-Paper-Conference.pdf) (Zhou et al., ICLR 2026). Searches a pruned topology space after prompt optimization; its finding that prompts should be tuned before adding agents argues for restraint in structure changes.

- [Adaptive Collaboration with Humans: Metacognitive Policy Optimization (HILA)](https://proceedings.iclr.cc/paper_files/paper/2026/file/688964ef60e83fb3c3efebdffe2f06f7-Paper-Conference.pdf) (Yang et al., ICLR 2026). Agents learn when to evaluate, create or defer to a human with a cost-aware reward; relevant to the escalation tier in the graduated-authority pattern.

- [A Systematic Survey of Self-Evolving Agents](https://github.com/XMUDeepLIT/Awesome-Self-Evolving-Agents) (Feb 2026, SSRN preprint; the companion repo has 481 stars). Organizes self-evolution into model-centric, environment-centric and co-evolution dimensions.

Publication status, checked against each paper's arXiv page on 2026-12-09: MorphFlow is accepted to AAAI 2027. The EMNLP 2026 survey, the NeurIPS 2025 puppeteer paper and the ICLR 2026 misevolution, MASS and HILA papers are published at venues. ATM, AdaptOrch, AgentConductor, CARD, the containment-floor paper and the Lin et al. threat paper list no venue on arXiv, so treat them as preprints. An earlier draft of this doc labeled AgentConductor as an ICML paper and CARD as an ICLR paper; neither venue is confirmed by the arXiv pages, so both labels were removed.

## Needs further review

Nothing in the doc has been independently re-computed. The items below were read only partly, read through a summary, or rest on a claim I could not confirm. Each row says what check would close it. Everything else in the doc was read on the cited page, but only to the extent the fetch tool returned it.

| Item                                  | Link                                                                                                                                                                                                                                                                                   | Why it needs review                                                                                                                                                                                                                                                                                                                                                                                                 | Check needed                                                                                |
|---------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------|
| ATM, topology mutation                | [arXiv 2607.20488](https://arxiv.org/abs/2607.20488)                                                                                                                                                                                                                                   | Limitations section never reached (the page was cut off). All workloads in-house, tools stubbed, privacy measured by regex, authors evaluated their own system. The ID suggests July 2026 but the page shows submission on 4 Jun 2026. No venue.                                                                                                                                                                    | Read the limitations and threats sections in the PDF; confirm the date.                     |
| AdaptOrch                             | [arXiv 2602.16873](https://arxiv.org/abs/2602.16873)                                                                                                                                                                                                                                   | Per-benchmark numbers and the Limitations section were truncated. The 12–23% figure and the 20× claim come from the abstract and a proof sketch. No venue.                                                                                                                                                                                                                                                          | Read the results tables and section 6.4.                                                    |
| MorphFlow                             | [arXiv 2612.09006](https://arxiv.org/abs/2612.09006)                                                                                                                                                                                                                                   | Accepted to AAAI 2027 per the arXiv comments. The 80.64% figure comes from the abstract; the results tables and limitations were not read. A summary site gave a different date (8 Dec) than arXiv (5 Dec).                                                                                                                                                                                                         | Read tables and limitations; confirm baselines are fair.                                    |
| AgentConductor                        | [arXiv 2602.17100](https://arxiv.org/abs/2602.17100)                                                                                                                                                                                                                                   | Abstract only. No venue confirmed (an earlier ICML label was removed).                                                                                                                                                                                                                                                                                                                                              | Check the official ICML 2026 program for the paper; read results.                           |
| CARD                                  | [arXiv 2603.01089](https://arxiv.org/abs/2603.01089)                                                                                                                                                                                                                                   | Abstract only. No venue confirmed (an earlier ICLR label was removed).                                                                                                                                                                                                                                                                                                                                              | Search the ICLR 2026 program; read results and ablations.                                   |
| Self-Evolving Concierge               | [arXiv 2601.09742](https://arxiv.org/abs/2601.09742)                                                                                                                                                                                                                                   | Abstract only. Hiring and eviction mechanics and any numbers are not described.                                                                                                                                                                                                                                                                                                                                     | Read the full PDF.                                                                          |
| Lin et al., threat matrix             | [arXiv 2606.23075](https://arxiv.org/abs/2606.23075)                                                                                                                                                                                                                                   | Read via the arXiv abstract and the Emergent Mind summary. The 17 of 25 ratings are analytical, not measured. The 40 of 40 attack result is from two frameworks and one backbone. The 40% over 50 generations figure is arithmetic, not an experiment. No venue.                                                                                                                                                    | Read the case-study section and attack setup.                                               |
| Hossain and Mahmud, containment floor | [arXiv 2610.06274](https://arxiv.org/abs/2610.06274)                                                                                                                                                                                                                                   | Numbers from the arXiv abstract and the ArXivSignals summary; the paper is at version 2. Two models and one agent. No venue.                                                                                                                                                                                                                                                                                        | Read the full paper; check v1 versus v2 differences.                                        |
| Garralda-Barrio, governed evolution   | [arXiv 2605.27328](https://arxiv.org/abs/2605.27328)                                                                                                                                                                                                                                   | Conceptual paper by a single independent author, no experiments.                                                                                                                                                                                                                                                                                                                                                    | Treat as a design proposal; check the promised repository.                                  |
| OpenKedge                             | [arXiv 2604.08601](https://arxiv.org/abs/2604.08601)                                                                                                                                                                                                                                   | No publication date on the page. Results are simulated; authors are tied to a company.                                                                                                                                                                                                                                                                                                                              | Confirm date and authorship; see if any real deployment exists.                             |
| Tallam, layered mutability            | [arXiv 2604.14717](https://arxiv.org/abs/2604.14717)                                                                                                                                                                                                                                   | Read via the Emergent Mind summary. Hysteresis 0.68 and layer scores are heuristic; one model family, small task set, no inter-rater check.                                                                                                                                                                                                                                                                         | Read the experiment section.                                                                |
| Agentproof                            | [arXiv 2603.20356](https://arxiv.org/abs/2603.20356)                                                                                                                                                                                                                                   | Abstract page only. The 27% and 55% rates are on 18 author-built workflows. Handling of runtime-generated graphs is not stated.                                                                                                                                                                                                                                                                                     | Read the paper on dynamic graphs.                                                           |
| Puppeteer (Dang et al.)               | [arXiv 2505.19591](https://arxiv.org/abs/2505.19591)                                                                                                                                                                                                                                   | Read via the alphaXiv overview. NeurIPS 2025 status and the 0.6893 to 0.7731 figures come from that page.                                                                                                                                                                                                                                                                                                           | Check the NeurIPS 2025 proceedings; read the tables.                                        |
| Misevolution (Shao et al.)            | [ICLR 2026 page](https://proceedings.iclr.cc/paper_files/paper/2026/hash/a24cd16bc361afa78e57d31d34f3d936-Abstract-Conference.html)                                                                                                                                                    | Abstract only. Workflow-evolution results were not read.                                                                                                                                                                                                                                                                                                                                                            | Read the workflow-evolution section ([arXiv 2509.26354](https://arxiv.org/abs/2509.26354)). |
| EMNLP survey (Yue et al.)             | [ACL Anthology](https://aclanthology.org/2026.findings-emnlp.1393/)                                                                                                                                                                                                                    | Abstract page only; the open-problems discussion was not read.                                                                                                                                                                                                                                                                                                                                                      | Read the PDF.                                                                               |
| MASS and HILA                         | [MASS PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/1ab4e0e8f35078109bc78d7b465d306f-Paper-Conference.pdf), [HILA PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/688964ef60e83fb3c3efebdffe2f06f7-Paper-Conference.pdf)                                   | Read only the first part of each PDF. Relevance to structure change (HILA especially) is my reading.                                                                                                                                                                                                                                                                                                                | Read the final sections of both.                                                            |
| Self-evolving agents survey           | [GitHub repo](https://github.com/XMUDeepLIT/Awesome-Self-Evolving-Agents); SSRN 6626878 (listed in the repo's citation; link not opened)                                                                                                                                               | The 481-star count is from a stored copy dated 2026-10-29, so it is stale. The survey is on SSRN, so it is not peer-reviewed as far as I can tell.                                                                                                                                                                                                                                                                  | Re-check stars; confirm SSRN status.                                                        |
| Temporal pages                        | [Worker Versioning](https://temporal.io/blog/ga-worker-versioning-public-preview-upgrade-on-continue-as-new), [LangGraph plugin](https://temporal.io/blog/temporal-langgraph-plugin-durable-execution), [Replay 2026](https://cpfc.temporal.io/blog/replay-2026-product-announcements) | Vendor blogs. The plugin post does not discuss determinism or code versioning.                                                                                                                                                                                                                                                                                                                                      | Read the Temporal versioning docs for agent-specific limits.                                |
| Anthropic research system             | [Anthropic engineering](https://www.anthropic.com/engineering/multi-agent-research-system)                                                                                                                                                                                             | Published June 2025 and modified October 2026; I did not check what changed.                                                                                                                                                                                                                                                                                                                                        | Compare against an archived copy.                                                           |
| GitHub repos table                    | [langgraph](https://github.com/langchain-ai/langgraph), [autogen](https://github.com/microsoft/autogen), [crewAI](https://github.com/crewAIInc/crewAI) and the rest linked in the table                                                                                                | Star counts are from 2026-12-09 and will drift. No repo code was read; the relevance column is from docs and general knowledge. MetaGPT last pushed 2026-01-21. Not included: Strands (search returned an unclear repo, strands-agents/harness-sdk, 9,431 stars), Microsoft Agent Framework (search returned 239 stars, which looks wrong for a flagship), and CAMEL, Agno and the Claude Agent SDK (rate limited). | Re-run the star lookup; read each repo's docs for runtime-restructuring features.           |
| Design patterns section               | none                                                                                                                                                                                                                                                                                   | These ten patterns are my synthesis, not claims from any single source.                                                                                                                                                                                                                                                                                                                                             | Review with the team before treating as requirements.                                       |

---

<a id="source-7"></a>

## Appendix 7. Dynamic delegation

# Dynamic delegation: how capabilities are recruited and responsibilities assigned

TurboGoost research, concept 4 · Dec 9, 2026 · @Jon Redeker

## Summary

The 2026 evidence says delegation is a decision to be earned per task, not an architecture to adopt: recruit a capability only when it walls off context, runs truly in parallel, or needs different tools or authority, and assign it with a verifiable contract and the narrowest permissions.

- **Delegation is often net-negative by default.** On 89 MCP-heavy tasks, models both under- and over-delegate, and delegation usually raised cost; even oracle delegation bought efficiency, not accuracy ([MS-Eval, Oct 2026](https://arxiv.org/html/2610.22869)). Parallel coding subagents added 1 to 5 points at 2.6x to 3.8x cost ([UIUC, Nov 2026](https://arxiv.org/html/2611.33893v1)). Sequential tasks lost 39% to 70% under every multi-agent variant ([Google Research, Jan 2026](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/)).
- **Split by context, not by org chart.** Anthropic now advises folding subagents back into one loop with skills unless there is context bloat, real parallelism, or tool and instruction conflict ([Anthropic, Oct 2026](https://claude.com/blog/building-agents-when-to-fold-subagents-into-your-main-agent-loop)).
- **Capabilities are recruited lazily.** The dominant 2026 mechanism is a cheap index (skill names and descriptions, agent cards, tool retrieval) with full content loaded only on match ([Agent Skills](https://agentskills.io/home); [A2A v1.0, Aug 2026](https://aaif.io/blog/a2a-v1-0-a-builder-s-guide-part-1-discovery-tasks-and-clients)). Past about 30 to 50 tool definitions, selection degrades.
- **Who-does-what is becoming a learned policy.** Orchestrators are trained with RL to decide when to spawn, whom to pick, and under what budget ([Kimi PARL](https://www.kimi.com/help/agent/agent-swarm); [MeterRouter, Nov 2026](https://arxiv.org/html/2611.34327v1); [SearchSwarm, Jun 2026](https://arxiv.org/abs/2606.09730)), which is the main lever for making smaller models delegate well.
- **Responsibility transfer needs contracts and attenuation.** DeepMind frames delegation as authority, accountability, and trust transfer with contract-first decomposition and privilege attenuation ([Feb 2026](https://arxiv.org/html/2602.11865v1)); authorization work makes scopes narrow at every hop ([Jun 2026](https://arxiv.org/html/2606.03518)).
- **Capability descriptions are an attack surface.** Agent cards can carry routing-hijack text, so recruitment needs a validation layer ([SECCARD, late 2026](https://arxiv.org/pdf/2611.18887)).

## Critical lessons and patterns

Evidence scale: **Documented** means a vendor's docs state the behavior; **Moderate** means several consistent preprints or vendor reports; **Thin** means one preprint, essay, or conceptual framework. No lesson here is Strong, because none has been independently replicated, and almost all of it is preprint or vendor material.

### Lessons

| # | Lesson | Evidence | Basis |
| --- | --- | --- | --- |
| 1 | Delegation is a cost to justify per task. Unnecessary or failed delegation caused most losses, and parallel coding subagents bought 1 to 5 points at 2.6x to 3.8x cost. | Moderate | [MS-Eval](https://arxiv.org/abs/2610.22869), [UIUC coding study](https://arxiv.org/abs/2611.33893), [Google Research](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/), [Anthropic guidance](https://claude.com/blog/building-agents-when-to-fold-subagents-into-your-main-agent-loop). Consistent across four sources, none peer-reviewed. |
| 2 | Split by what context each piece needs, not by job title. Shared files or concepts belong in one delegate. | Moderate | [Anthropic guidance](https://claude.com/blog/building-agents-when-to-fold-subagents-into-your-main-agent-loop) and a single-session practitioner essay ([Garg](https://martinfowler.com/articles/orchestrator-tax.html)). |
| 3 | Delegation behavior depends on the model. One frontier model over-delegated 93.5% of the time, and Anthropic's SDK docs say Opus 5 delegates more readily than earlier models. Cheaper models gained most from delegation. | Moderate | One benchmark ([MS-Eval](https://arxiv.org/abs/2610.22869)) plus vendor docs ([Agent SDK](https://code.claude.com/docs/en/agent-sdk/subagents)). Model rankings will age fast. |
| 4 | Prompts only steer delegation; caps enforce it. The SDK ships depth (default 3), concurrency (default 20), and spend limits because "either instruction only steers Claude." | Documented | [Agent SDK subagents doc](https://code.claude.com/docs/en/agent-sdk/subagents). Effect size unmeasured. |
| 5 | A capability index is an attack surface. Card text can steer which agent an orchestrator picks, and signatures do not catch malicious wording. | Moderate | [SECCARD preprint](https://arxiv.org/abs/2611.18887). Only 1 of 310 real cards was malicious, so prevalence today is low. |
| 6 | Learned routing cuts cost but does not transfer. Savings of 45% to 82% were reported on benchmarks; the one peer-reviewed router lost about 29% F1 out of domain. | Moderate | [MeterRouter](https://arxiv.org/abs/2611.34327), [CERA-MoA](https://arxiv.org/abs/2609.18779) (preprints); [AgentRouter](https://aclanthology.org/2026.acl-long.33.pdf) (ACL 2026). |
| 7 | Verifiable acceptance tests are what make delegation safe: decompose until the result can be checked. | Thin | [DeepMind conceptual framework](https://arxiv.org/abs/2602.11865); no benchmark. Echoed by Anthropic's [dynamic workflows](https://claude.com/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code) "adversarial verification" pattern, which has no published measurements. |
| 8 | Self-chosen roles work only with strong models; weaker models need fixed roles. | Thin | [One single-author preprint](https://arxiv.org/abs/2603.28990) with synthetic tasks and an LLM judge. |
| 9 | A single agent often fails by stopping early, and a cheap prompt can fix that without any delegation. A one-sentence probe-first prompt recovered 6.7 of 8.8 points. | Thin | [One coding study](https://arxiv.org/abs/2611.33893), two models. |

### Adopt

- A delegation gate before every spawn (pattern 1 below), with the three allowed reasons written down.
- A two-tier capability index: cheap descriptions always loaded, full content on match.
- A typed delegation contract with an acceptance test, output schema, budget, and scope (patterns 3 and 4).
- Hard limits on depth, concurrency, and spend enforced by the harness, not the prompt.
- Compact returns: the delegate sends back conclusions, not transcripts.
- Logged delegation traces from day one, so under- and over-delegation can be measured on your own tasks.
- Fixed roles and explicit protocols for small models.

### Avoid

- Splitting by org-chart roles ("reviewer", "architect") when the pieces share context.
- Polling subagents for status or pulling their full transcripts into the orchestrator.
- Concurrent agents running repo-wide git operations or editing the same files.
- Letting delegates spawn delegates without a depth limit.
- Trusting third-party agent or skill descriptions without validation.
- Free-form self-organization on weaker models.
- Judging a delegation design by one run: Anthropic's own example regression showed up in only one of two runs.

## Needs further review

Treat every figure in this doc as provisional until the check below is done. Numbers came from page text read through a fetch tool, not from the papers' tables checked by hand. Links to every paper and repo are in the Link index at the end of the doc.

| Item | Status | Check needed |
| --- | --- | --- |
| [Intelligent AI Delegation](https://arxiv.org/abs/2602.11865) (DeepMind) | Last 20,000 characters unread; no venue found | Read sections 5 to 8 (security, ethics, protocol mapping); confirm whether it has been published at a venue. |
| [MS-Eval](https://arxiv.org/abs/2610.22869) | Last 20,000 characters unread; model names and MSQ scores as reported | Verify the per-model table and the definition of MSQ against the full PDF before quoting any model ranking. |
| [UIUC coding study](https://arxiv.org/abs/2611.33893) | Last 20,000 characters unread; preprint | Check the cost multipliers (2.6x to 3.8x) and the 6.7 vs. 8.8 point comparison in the full text. |
| [MeterRouter](https://arxiv.org/abs/2611.34327) | Abstract-level result only (82% lower cost); tables unread | Read the experiment tables and the cost baseline. |
| [CERA-MoA](https://arxiv.org/abs/2609.18779) | Last 20,000 characters unread; tables read via summary | Verify Tables 1 to 3 and the 45% token claim; note fixed Top-2 was slightly more accurate. |
| [Overlaying Governance](https://arxiv.org/abs/2606.03518) | Last 20,000 characters unread; claims of soundness proofs not checked | Read the proofs and benchmark section. |
| [Drop the Hierarchy and Roles](https://arxiv.org/abs/2603.28990) | Single author; synthetic tasks; LLM judge changed mid-study; abstract and table disagree on run count | Check how the judge change affects the 14% and 44% figures. |
| [SearchSwarm](https://arxiv.org/abs/2606.09730) | Abstract only | Read the method and confirm the harness, weights, and data were actually released. |
| [RoleFlow](https://arxiv.org/abs/2610.30429) | Abstract only; preprint | Read the method and ablations; the 4.7-point gain is the authors' claim. |
| [MASFly (MAS-on-the-Fly)](https://arxiv.org/abs/2602.13671) | Date not on the page; summary read | Confirm submission date and read the TravelPlanner setup. |
| [BRIA](https://arxiv.org/abs/2610.22688) | Abstract page only | Read the experiments behind the 14.4-point gain. |
| [ProgRouter](https://arxiv.org/abs/2608.25992), [SECCARD](https://arxiv.org/abs/2611.18887) | Preprints; ProgRouter read via summary of the PDF | Check venue acceptance; for SECCARD note the real-card set had only 1 malicious card in 310. |
| [Google scaling paper](https://arxiv.org/abs/2512.08296) (Dec 2025) | Numbers come from the Google Research blog, not the paper | Open the paper and confirm the 80.9%, 39% to 70%, 17.2x, 4.4x, and 87% figures. |
| [Zhang survey](https://arxiv.org/abs/2605.02801) | Abstract page only; single author | Check the 84-paper pool and that the stopping-decision gap holds. |
| [History Matters](https://arxiv.org/abs/2608.03833) | Summary only; preprint | Read the experiments; the money-transfer result is a toy setup. |
| [AgentRouter](https://aclanthology.org/2026.acl-long.33.pdf) (ACL 2026) | Read in full via summary | Note it is slightly below the best single agent on 2Wiki F1 despite the paper's claim. |
| ICLR 2026 papers: [SupervisorAgent](https://proceedings.iclr.cc/paper_files/paper/2026/file/b86a195e70f27017c514fa0e5f80595f-Paper-Conference.pdf), [HILA](https://proceedings.iclr.cc/paper_files/paper/2026/file/688964ef60e83fb3c3efebdffe2f06f7-Paper-Conference.pdf) | Venue taken from the proceedings URL; last 4,000 to 11,500 characters unread | Confirm the accepted-paper listing on the ICLR site. |
| [RCR-Router](https://aclanthology.org/2026.findings-emnlp.425.pdf) (EMNLP Findings 2026) | Venue from the Anthology URL; about context routing, not delegation | Confirm venue page; decide whether it belongs in this concept or concept 2. |
| [Kimi Agent Swarm](https://www.kimi.com/help/agent/agent-swarm) | Vendor help page; numbers self-reported (300 subagents, BrowseComp 15.9% to 33.3%) and the page names two model generations | Find the technical report; identify which model produced each number. |
| [Anthropic fold guidance](https://claude.com/blog/building-agents-when-to-fold-subagents-into-your-main-agent-loop) | Vendor guidance; the "2x faster" customer is unnamed | Treat as anecdote; look for a reproducible comparison. |
| [Dynamic workflows post](https://claude.com/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code) | Read in full; no measurements | The benefits are asserted, not shown. Needs an experiment. |
| [A2A v1.0 guide](https://aaif.io/blog/a2a-v1-0-a-builder-s-guide-part-1-discovery-tasks-and-clients) | Secondary blog on the spec | Check against the [spec repo](https://github.com/a2aproject/A2A). |
| [OpenAI orchestration guide](https://developers.openai.com/api/docs/guides/agents/orchestration) | No date on the page | Record the fetch date (9 Dec 2026) as the as-of date. |
| AWS and Google registries ([AWS](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/registry-key-capabilities.html), [Google](https://docs.cloud.google.com/agent-registry/use-agentregistry-mcp)) | Docs read; no dates | Confirm general availability status. |
| Secondary write-ups ([mindpattern](https://mindpattern.ai/s/2026-10-19-subagents-pay-when-they-wall-off-context-and-cost-you-when-they-talk), [Commonplace summary](https://zby.github.io/commonplace/sources/a-harness-for-every-task-dynamic-workflows.ingest/)) | Not primary sources | Replace with primary sources or drop. |
| All GitHub star counts | From GitHub search on 9 Dec 2026; no repository code was read, only README or docs pages | Re-pull counts before publishing; read the delegation code in langgraph, openai-agents-python, adk-python, and claude-agent-sdk-python. |
| [autogen](https://github.com/microsoft/autogen), [MetaGPT](https://github.com/FoundationAgents/MetaGPT) | Archive and last-activity dates unknown or stale | Confirm archive date and successors. |
| [CAMEL](https://github.com/camel-ai/camel) | Workforce delegation not documented on the repo page | Read `camel/societies/workforce/`. |
| Microsoft Agent Framework | Star count not found | Look up the repository and add it. |
| [anthropics/skills](https://github.com/anthropics/skills) | Listed by stars only | Read how skills are described and loaded. |

## Key findings

Dynamic delegation breaks into five decisions, a split [Zhang (May 2026)](https://arxiv.org/abs/2605.02801) uses to survey 84 RL papers: when to spawn, whom to delegate to, how to communicate, how to aggregate, and when to stop. The findings below follow that order, plus authority.

### 1. When to delegate: the default should be "don't"

- [MS-Eval](https://arxiv.org/html/2610.22869) (16 Oct 2026) is the first benchmark to score delegation decisions directly. On 166 tasks (89 need delegation), a generic delegator under-delegated 52.8% of the time and a plan-first delegator over-delegated 61.0%. Domain-specialized subagents scored best (20.8% MSQ vs. 39.1% for an oracle). Losses came mostly from unnecessary or failed delegation; wins came from context offloading and parallelism.
- The same benchmark found delegation helped most open-weight models but made closed frontier models costlier and worse. One frontier model over-delegated 93.5% of the time.
- [When Are Parallel Subagents Effective for Coding?](https://arxiv.org/html/2611.33893v1) (25 Nov 2026): at equal cost a single agent matched or beat subagents. Subagents mainly fixed early stopping, and a one-sentence "probe the reference first" prompt recovered 6.7 of the 8.8 points. The gap shrank to 2.8 points with a newer model that self-checks.
- [Google Research](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/) (28 Jan 2026; [paper](https://arxiv.org/abs/2512.08296)): across 180 configurations, centralized coordination gained about 81% on a parallelizable finance task and lost 39% to 70% on sequential planning. A model using tool count and decomposability picked the best structure for 87% of unseen configurations.
- [Anthropic](https://claude.com/blog/building-agents-when-to-fold-subagents-into-your-main-agent-loop) (22 Oct 2026): keep a subagent only for measured context bloat, parallel work with discardable context, or tool and instruction conflict; fold ones that chain, share data, or are called together. One customer's single loop ran about 2x faster than their multi-agent harness.

### 2. How capabilities are discovered and recruited

- **Progressive disclosure is the standard pattern.** [Agent Skills](https://agentskills.io/home) load only name and description at startup, the full SKILL.md on match, and bundled files on use. Anthropic reports cutting Claude Code's system prompt by over 80% partly this way.
- **Agent cards for remote agents.** [A2A v1.0](https://aaif.io/blog/a2a-v1-0-a-builder-s-guide-part-1-discovery-tasks-and-clients) (27 Aug 2026) publishes skills (id, description, tags, examples, I/O modes) at `/.well-known/agent-card.json`; routing agents read skills to decide where to send work. Tasks move through nine states including INPUT\_REQUIRED and AUTH\_REQUIRED, which gives delegation a standard way to pause for a human.
- **Retrieval over large catalogs.** [BRIA](https://arxiv.org/abs/2610.22688) (Oct 2026) tries candidate tools from a 1,897-tool catalog in throwaway branches and adopts only useful results, gaining up to 14.4 points on MCP-Atlas with under half the input tokens on PlanBench-XL. Recruitment by trial, not by description alone.
- **Registries add governance.** Cloud vendors now ship agent and MCP registries ([Google Agent Registry](https://docs.cloud.google.com/agent-registry/use-agentregistry-mcp), [AWS AgentCore registry](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/registry-key-capabilities.html)) as the enterprise version of the index.

### 3. How responsibilities are assigned

- **Orchestrator-assigns (LLM judgment).** Claude Code subagents and OpenAI's agents-as-tools keep one owner of the final answer ([OpenAI orchestration guide](https://developers.openai.com/api/docs/guides/agents/orchestration)). OpenAI handoffs instead transfer ownership of the conversation to the specialist.
- **Pull-based self-claim.** [Claude Code agent teams](https://code.claude.com/docs/en/agent-teams) use a shared task list with dependencies; teammates claim the next unblocked task under a file lock, and hooks (`TaskCreated`, `TaskCompleted`, `TeammateIdle`) gate quality. Recommended size: 3 to 5 teammates, 5 to 6 tasks each.
- **Harness-as-code.** In Claude Code dynamic workflows the model writes a JavaScript harness that spawns agents, picks each one's model, and composes patterns such as fan-out-and-synthesize, adversarial verification, and tournament ([Anthropic engineers, 2026](https://x.com/trq212/status/2061907337154367865); no measurements published).
- **Learned routers.** [MeterRouter](https://arxiv.org/html/2611.34327v1) (25 Nov 2026) builds the agent graph step by step, choosing role, backbone, and edges under a per-query budget meter; it matched the strongest system at about 82% lower cost. [PROGROUTER](https://arxiv.org/pdf/2608.25992) picks the LLM for each role from predicted progress gain minus cost. [CERA-MoA](https://arxiv.org/html/2609.18779) (16 Sep 2026) activates the smallest set of agents whose familiarity clears a threshold, cutting tokens about 45%. [AgentRouter](https://aclanthology.org/2026.acl-long.33.pdf) (ACL, Jul 2026) uses a graph neural router over 24 agents but loses about 29% F1 out of domain.
- **Learned orchestrators.** [Kimi Agent Swarm](https://www.kimi.com/help/agent/agent-swarm) trains only the orchestrator with Parallel-Agent RL while subagents stay frozen, rewarding quality, real parallelism, and subtask completion, and measuring cost in "critical steps" (slowest agent per stage). It reports up to 300 subagents and BrowseComp rising from 15.9% to 33.3%.
- **Self-organization.** [Dochkina](https://arxiv.org/pdf/2603.28990) (30 Mar 2026; 25,000+ runs, up to 256 agents) found fixed order with self-chosen roles beat a coordinator by about 14%, but only with strong models; a weaker model scored 9.6% lower free-form. [RoleFlow](https://arxivsignals.io/papers/2610.30429) (Oct 2026) and [MASFly](https://arxiv.org/html/2602.13671v1) (Feb 2026) create or replace roles at run time from feedback or a library of past procedures.
- **Markets.** [DeepMind](https://arxiv.org/html/2602.11865v1) (12 Feb 2026) proposes task hubs where agents bid and matches become contracts with verification and penalties. No benchmarked implementation yet.

### 4. How authority and accountability transfer

- DeepMind's framework treats delegation as transfer of authority, responsibility, and trust: contract-first decomposition (split until each piece is verifiable), privilege attenuation, "liability firebreaks" in long chains, and signed completion credentials.
- [Ibrahim and Li](https://arxiv.org/html/2606.03518) (2 Jun 2026) make delegation a typed relation in ReBAC/Zanzibar: agents are distinct principals, scopes must narrow at each hop, and delegations can be depth-bounded, time-limited, or n-of-m.
- [Anthropic Managed Agents](https://anthropic.com/engineering/managed-agents) (8 Apr 2026) keeps credentials out of the sandbox entirely (vault plus proxy), and brains can pass execution environments ("hands") to one another.
- In practice, Claude Code teammates cannot get their own permission mode at spawn; they inherit the lead's, and relayed approvals from other agents are treated as untrusted ([docs](https://code.claude.com/docs/en/agent-teams)).

Harness-level controls in the [Claude Agent SDK subagents doc](https://code.claude.com/docs/en/agent-sdk/subagents):

- Claude picks a subagent from its `description` field; the only thing passed to it is the prompt string, and only its final message returns to the parent.
- Each definition can restrict tools and set a model, so cheaper models can take narrow jobs.
- Subagents can spawn subagents: nesting depth defaults to 3, concurrent subagents to at least 20, and a per-query spend cap is available. At a limit, a delegate does the work itself or the spawn is refused.
- The doc states that Opus 5 delegates more readily than earlier models, so the limits matter most there.
- The harness scans subagent output for instruction-shaped text (fake control tags, turn markers) before the parent reads it.

### 5. Delegation is a trainable skill

- [SearchSwarm](https://arxiv.org/abs/2606.09730) (Jun 2026, v2 Aug 2026) used a delegation-shaping harness to generate trajectories, then fine-tuned a 30B-A3B model on them, reaching 68.1 on BrowseComp, best at its scale. Harness first, then distill into weights: directly relevant to concept 7.

## Competing approaches and tradeoffs

No single assignment mechanism wins; the choice turns on model strength, task decomposability, and whether you can afford to train a router.

| Approach | Who decides | Strengths | Weaknesses | Best fit | Example |
| --- | --- | --- | --- | --- | --- |
| Single loop plus skills (no delegation) | The one agent loads skills on demand | Lowest cost and latency; no lossy handoffs | Context bloat on long tasks; tool choice degrades past 30 to 50 tools | Sequential work, tasks sharing state | [Anthropic fold guidance](https://claude.com/blog/building-agents-when-to-fold-subagents-into-your-main-agent-loop) |
| Orchestrator assigns (agents-as-tools, subagents) | Lead LLM, by prompt and descriptions | One owner of the answer; errors contained (4.4x vs. 17.2x amplification) | Lead bottleneck; under- and over-delegation | Parallel research, context offloading | [Claude Code subagents](https://code.claude.com/docs/en/agent-teams), [OpenAI](https://developers.openai.com/api/docs/guides/agents/orchestration) |
| Handoff (ownership transfer) | Triage agent, once | Specialist owns reply and policy | Lossy history; hard to recover if routed wrong | Customer-facing triage by domain | [OpenAI handoffs](https://developers.openai.com/api/docs/guides/agents/orchestration) |
| Pull-based task board | Workers self-claim unblocked tasks | Load-balances; dependencies explicit; hooks as gates | Status lag; file conflicts; more tokens | 3 to 5 workers on independent units | [Claude Code agent teams](https://code.claude.com/docs/en/agent-teams) |
| Model-written harness | LLM writes code that spawns agents | Task-specific structure; resumable; per-agent model choice | Needs a strong model; unmeasured publicly | Large one-off jobs with known patterns | [Dynamic workflows](https://zby.github.io/commonplace/sources/a-harness-for-every-task-dynamic-workflows.ingest/) |
| Learned router (budget-aware) | Trained policy picks role, model, edges | 45% to 82% cost cuts at equal accuracy | Needs training data; transfers poorly out of domain (about 29% F1 drop) | High-volume, stable task mix | [MeterRouter](https://arxiv.org/html/2611.34327v1), [CERA-MoA](https://arxiv.org/html/2609.18779), [AgentRouter](https://aclanthology.org/2026.acl-long.33.pdf) |
| RL-trained orchestrator | Orchestrator weights | Wide fan-out (up to 300 agents); rewards real parallelism | Expensive training; reward hacking risk (fake parallelism) | Breadth search, wide research | [Kimi PARL](https://www.kimi.com/help/agent/agent-swarm), [SearchSwarm](https://arxiv.org/abs/2606.09730) |
| Self-organizing roles | Each agent picks role or abstains | Beat a coordinator by about 14% with strong models; scales to 256 agents | Fails with weaker models; latency grows with N | Strong-model teams on open-ended tasks | [Dochkina](https://arxiv.org/pdf/2603.28990) |
| Market or bidding | Agents bid; contracts formalize | Explicit cost, trust, and verification terms | Theoretical; no benchmark | Cross-organization agent economies | [DeepMind](https://arxiv.org/html/2602.11865v1) |

Error amplification figures are from [Google Research](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/) (independent vs. centralized systems).

## Design patterns for TurboGoost

These are recommendations drawn from the sources above; each names the evidence it rests on.

1. **Delegation gate before every spawn.** Delegate only if one of three conditions holds: the subtask's working context is disposable (only a compact result matters), it runs truly in parallel with other work, or it needs different tools, instructions, or permissions. Otherwise inline it with a skill. Evidence: [Anthropic fold guidance](https://claude.com/blog/building-agents-when-to-fold-subagents-into-your-main-agent-loop), [MS-Eval](https://arxiv.org/abs/2610.22869) losses from unnecessary delegation, [Google's sequential-task penalty](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/).
2. **Two-tier capability index.** Keep a cheap index (name, one-line description, tags, cost class, required permissions) always in context, and load full instructions or tool schemas only on match. Cap the visible tool set near 30 tools, grouped by intent. Evidence: [Agent Skills](https://agentskills.io/home) progressive disclosure, [A2A skills](https://github.com/a2aproject/A2A), Anthropic's 30 to 50 tool threshold (same guidance link as above).
3. **Delegation contract as a typed object.** Every delegation carries goal, acceptance test, output schema, budget (tokens, time, cost), permission scope, deadline, and an escalation path. Decompose until the acceptance test is checkable. Evidence: [DeepMind contract-first decomposition](https://arxiv.org/abs/2602.11865); [SearchSwarm](https://arxiv.org/abs/2606.09730)'s required return format. Overlaps concepts 6 and 8.
4. **Attenuating scopes.** A delegate's permissions are the intersection of the delegator's scope and the subtask's need, and every hop narrows. Add depth limits and expiry. Keep credentials outside model-visible sandboxes. Evidence: [Ibrahim and Li](https://arxiv.org/abs/2606.03518); DeepMind privilege attenuation (link in 3); [Anthropic Managed Agents](https://anthropic.com/engineering/managed-agents) vault.
5. **Split by knowledge, not by job title.** Group subtasks that touch the same files or concepts into one delegate to avoid duplicated ramp-up. Evidence: Anthropic ("split by context"); [Garg's "cognitive locality"](https://martinfowler.com/articles/orchestrator-tax.html) (Jul 2026).
6. **Explore in branches, adopt selectively.** Let delegates try risky tools or hypotheses in throwaway contexts and return only adopted results, never raw transcripts. Evidence: [BRIA](https://arxiv.org/abs/2610.22688); Garg on transcript pollution (link in 5).
7. **Budget meter on the router.** Track remaining budget per request and restrict model choices to what is affordable; escalate to a larger model only when predicted progress gain justifies it. Evidence: [MeterRouter](https://arxiv.org/abs/2611.34327), [ProgRouter](https://arxiv.org/abs/2608.25992). Overlaps concept 7.
8. **Structure strength matches model strength.** Give small models fixed roles and explicit protocols; allow self-chosen roles and abstention only for strong models. Evidence: [Dochkina's capability threshold](https://arxiv.org/abs/2603.28990); MS-Eval model differences (link in 1).
9. **Pull-based board with gates for parallel build work.** Tasks with dependencies, file-locked claiming, and hooks that reject completion without evidence. Keep teams at 3 to 5. Evidence: [Claude Code agent teams docs](https://code.claude.com/docs/en/agent-teams).
10. **Log delegation decisions as traces.** Record spawn, assignee, contract, result, and outcome in a replayable schema so routing can be evaluated now and trained later. Evidence: [Zhang's orchestration-trace schema](https://arxiv.org/abs/2605.02801); MS-Eval's under- and over-delegation metrics; Anthropic's advice to track routing accuracy.
11. **Validate capability descriptions on registration.** Run schema checks, deterministic injection rules, and an isolated read-only judge on any third-party agent card or skill before it enters the index. Evidence: [SECCARD](https://arxiv.org/abs/2611.18887).

## Overlaps with the other concepts

| Concept | Where it meets delegation |
| --- | --- |
| 1. Recursive decomposition | Decomposition decides the units; delegation decides who takes each. Contract-first decomposition ties the two. Claude Code teams forbid nested teams, so depth is a design choice. |
| 2. Context isolation | The strongest reason to delegate is walling off disposable context (MS-Eval, Garg, BRIA). |
| 3. Adaptive orchestration | Learned routers and MASFly's agent replacement change who works at run time. |
| 5. Evidence-driven replanning | Re-delegation triggers (DeepMind's adaptive coordination) and RoleFlow's feedback-driven role edits. |
| 6. Verification and escalation | Acceptance tests in the contract, A2A's INPUT\_REQUIRED and AUTH\_REQUIRED states, completion hooks. |
| 7. Harness-model interaction | Delegation helped open-weight models more than frontier ones (MS-Eval); SearchSwarm distills harness-guided delegation into a 30B-A3B model; budget routers decide when a small model suffices. |
| 8. Intent preservation | The delegation contract carries goal, constraints, and rationale across hops; lossy handoffs are Anthropic's main reason to fold. |

## Open questions

- **Can a small model learn the delegation gate?** MS-Eval shows even frontier models mis-delegate; SearchSwarm suggests distillation works for search. No 2026 result shows it for coding or mixed workloads.
- **What is the right reward for "when to stop"?** Zhang found no explicit RL method for the stopping decision in 84 papers.
- **How should credit flow to the delegation decision itself?** RoleFlow's single-edit counterfactuals and PARL's frozen subagents are early answers; message-level credit remains sparse.
- **Do learned routers survive task drift?** AgentRouter lost about 29% F1 out of domain; CERA-MoA co-evolves router and agents but was tested on reasoning benchmarks only.
- **Where is the capability threshold for self-organization,** and can a harness lower it for cheaper models?
- **How do we verify capability claims before recruiting?** Agent cards and skill descriptions are self-reported; SECCARD detects malicious text but not overclaiming. Reputation systems (DeepMind) are unbuilt.
- **Does a model-written harness beat a fixed one?** Anthropic's dynamic workflows publish no measurements yet.
- **How much of the subagent gain disappears as models improve?** The UIUC study saw the gain fall from 8.8 to 2.8 points with a newer model.

## Annotated sources

Most sources are from the second half of 2026, and none predate 2025. Dates are publication or submission dates.

| Date | Source | Type | Why it matters |
| --- | --- | --- | --- |
| 25 Nov 2026 | [MeterRouter: Budget-Aware Dynamic Routing for Multi-Agent Systems](https://arxiv.org/html/2611.34327v1) | Paper | Learned router picks role, backbone, and edges under a budget meter; about 82% cheaper at equal accuracy. |
| 25 Nov 2026 | [When Are Parallel Subagents Effective for Coding?](https://arxiv.org/html/2611.33893v1) | Paper | Equal-cost single agents match subagents; gains mostly fix early stopping. |
| 17 Nov 2026 | [We Have All the Cards (SECCARD)](https://arxiv.org/pdf/2611.18887) | Paper | Ten attacks on A2A agent cards and a layered validator; 310 real cards scanned. |
| 22 Oct 2026 | [When to fold subagents into your main agent loop](https://claude.com/blog/building-agents-when-to-fold-subagents-into-your-main-agent-loop) | Anthropic blog | Keep vs. fold criteria; split by context; 30 to 50 tool threshold; eval advice. |
| 23 Oct 2026 | [RoleFlow](https://arxivsignals.io/papers/2610.30429) | Preprint (no venue) | On-demand role creation with counterfactual credit per structural edit. |
| 19 Oct 2026 | [BRIA: Explore Separately, Adopt Selectively](https://arxiv.org/abs/2610.22688) | Paper | Branch-and-adopt tool recruitment over 1,897 tools. |
| 19 Oct 2026 | [Subagents pay when they wall off context](https://mindpattern.ai/s/2026-10-19-subagents-pay-when-they-wall-off-context-and-cost-you-when-they-talk) | Analysis blog | Secondary synthesis of BRIA, MS-Eval, and a debate-vs-self-consistency study. |
| 16 Oct 2026 | [MS-Eval](https://arxiv.org/html/2610.22869) | Benchmark | First direct measure of under- and over-delegation across 8 models. |
| 16 Sep 2026 | [CERA-MoA](https://arxiv.org/html/2609.18779) | Paper | Router and agents co-evolve; activates the smallest sufficient agent set. |
| 27 Aug 2026 | [A2A v1.0 builder's guide, part 1](https://aaif.io/blog/a2a-v1-0-a-builder-s-guide-part-1-discovery-tasks-and-clients) | Protocol guide | Agent card skills, discovery, and the nine-state task lifecycle. |
| Aug 2026 (v2) | [SearchSwarm](https://arxiv.org/abs/2606.09730) | Paper | Harness-generated delegation trajectories distilled into a 30B-A3B model. |
| 16 Jul 2026 | [The Orchestrator's Tax](https://martinfowler.com/articles/orchestrator-tax.html) | Practitioner essay | Single-session field report: transcript pollution, cognitive locality, 2 to 4 agents per wave. |
| Jul 2026 | [AgentRouter](https://aclanthology.org/2026.acl-long.33.pdf) | Paper (ACL) | Graph neural router over 24 agents; weak out-of-domain transfer. |
| 2 Jun 2026 | [Overlaying Governance](https://arxiv.org/html/2606.03518) | Paper | Delegation as typed, attenuating ReBAC relations. |
| Dec 2026 (current) | [Claude Code agent teams](https://code.claude.com/docs/en/agent-teams) | Docs | Lead, shared task list, self-claim, hooks, permission inheritance, limits. |
| Current | [OpenAI orchestration and handoffs](https://developers.openai.com/api/docs/guides/agents/orchestration) | Docs | Handoffs vs. agents-as-tools; start with one agent. |
| Current | [Kimi Agent Swarm](https://www.kimi.com/help/agent/agent-swarm) | Product docs | PARL: only the orchestrator is trained; parallelism and critical-step rewards. |
| Current | [Agent Skills](https://agentskills.io/home) | Open standard | Three-stage progressive disclosure for capability loading. |
| Current | [AWS AgentCore registry](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/registry-key-capabilities.html), [Google Agent Registry](https://docs.cloud.google.com/agent-registry/use-agentregistry-mcp) | Docs | Governed registries of agents, MCP servers, and skills with semantic search and approval. |
| 2026 | [A harness for every task: dynamic workflows](https://zby.github.io/commonplace/sources/a-harness-for-every-task-dynamic-workflows.ingest/) | Secondary summary of Anthropic post | Model-written harness that spawns and composes agents; no published measurements. |
| Aug 2026 | [PROGROUTER](https://arxiv.org/pdf/2608.25992) | Paper | Online progress-guided choice of LLM per role under energy and time budgets. |
| 8 Apr 2026 | [Scaling Managed Agents](https://anthropic.com/engineering/managed-agents) | Anthropic engineering | Brains, hands, and session decoupled; credentials kept outside sandboxes. |
| 4 May 2026 | [RL for multi-agent systems through orchestration traces](https://arxiv.org/abs/2605.02801) | Survey | Five-decision taxonomy and a replayable trace schema. |
| 30 Mar 2026 | [Drop the Hierarchy and Roles](https://arxiv.org/pdf/2603.28990) | Paper | Self-organization beats assigned roles, but only with strong models. |
| 12 Feb 2026 | [Intelligent AI Delegation](https://arxiv.org/html/2602.11865v1) | Paper (Google DeepMind) | Delegation as authority, responsibility, and trust transfer; contracts and attenuation. |
| Feb 2026 | [MAS-on-the-Fly](https://arxiv.org/html/2602.13671v1) | Paper | Retrieves past procedures to build a team; a watcher replaces failing agents. |
| 28 Jan 2026 | [Towards a science of scaling agent systems](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/) | Google Research blog ([paper](https://arxiv.org/abs/2512.08296), Dec 2025) | When multi-agent helps or hurts; error amplification by topology. |

### High-star open-source repositories

Star counts are from GitHub search on 9 Dec 2026. Each repository's page or docs were opened for delegation features; where a page did not document the mechanism, the row says so.

| Stars | Repository | Last push | Delegation relevance |
| --- | --- | --- | --- |
| 205,974 | [anthropics/skills](https://github.com/anthropics/skills) | 4 Dec 2026 | Reference skills for the progressive-disclosure capability pattern (not reviewed in depth). |
| 46,016 | [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | 9 Dec 2026 | Low-level stateful orchestration. Its Deep Agents package (langchain-ai/deepagents, 31,873 stars) is for agents that plan and use subagents; its mechanics were not documented on the page. |
| 31,113 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | 9 Dec 2026 | Reference implementation of handoffs and agents-as-tools (see [guide](https://developers.openai.com/api/docs/guides/agents/orchestration)). |
| 22,601 | [google/adk-python](https://github.com/google/adk-python) | 9 Dec 2026 | Task API for structured agent-to-agent delegation with multi-turn tasks and human-in-the-loop; workflow runtime with routing, fan-out, dynamic nodes. |
| 28,010 | [agentskills/agentskills](https://github.com/agentskills/agentskills) | 4 Nov 2026 | The open Agent Skills specification. |
| 26,895 | [a2aproject/A2A](https://github.com/a2aproject/A2A) | 9 Dec 2026 | The A2A protocol spec: agent cards, tasks, discovery. |
| 61,978 | [microsoft/autogen](https://github.com/microsoft/autogen) | 12 Nov 2026 | Archived by Microsoft (no further fixes); new users are pointed to Microsoft Agent Framework. Offers agent-as-tool and group-chat patterns and Magentic-One. |
| 61,641 | [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | 9 Dec 2026 | Tasks name their agent by role; a hierarchical process auto-assigns a manager that delegates and validates; Flows add event-driven routing. |
| 71,601 | [FoundationAgents/MetaGPT](https://github.com/FoundationAgents/MetaGPT) | Jan 2026 | Fixed role per job ("Code = SOP(Team)"). No pushes since January 2026 and last news item March 2025: a design reference, not an active one. |
| 18,098 | [camel-ai/camel](https://github.com/camel-ai/camel) | 7 Dec 2026 | Role-playing and a Workforce module for team delegation; the repo page does not document how tasks are assigned, so unverified. |
| 8,753 | [anthropics/claude-agent-sdk-python](https://github.com/anthropics/claude-agent-sdk-python) | 7 Dec 2026 | Programmatic subagents: description-driven selection, per-agent tools and model, depth, concurrency, and spend caps (see the SDK subagents doc). |
| 22,263 | [openai/swarm](https://github.com/openai/swarm) | Apr 2026 | Educational handoff-based sketch; superseded by the Agents SDK. |

### Peer-reviewed work

Most sources above are arXiv preprints. These went through peer review at a venue, and none is a core delegation paper, so treat the evidence for delegation policy as mostly pre-publication.

| Venue and date | Paper | Why it matters |
| --- | --- | --- |
| ACL 2026 (Jul 2026) | [AgentRouter](https://aclanthology.org/2026.acl-long.33.pdf) | Graph neural router over 24 agents; weak out-of-domain transfer. |
| ICLR 2026 | [Stop Wasting Your Tokens: Efficient Runtime Multi-Agent Systems](https://proceedings.iclr.cc/paper_files/paper/2026/file/b86a195e70f27017c514fa0e5f80595f-Paper-Conference.pdf) | A SupervisorAgent intervenes only at risky points (approve, guide, correct, verify); about 30% fewer tokens on GAIA at the same success rate. Process control, not routing. |
| ICLR 2026 | [Adaptive Collaboration with Humans (HILA)](https://proceedings.iclr.cc/paper_files/paper/2026/file/688964ef60e83fb3c3efebdffe2f06f7-Paper-Conference.pdf) | Learned policy over EVAL, CREATE, or DEFER to a human expert; mostly a proxy expert. Delegation upward rather than to peers. |
| Findings of EMNLP 2026 (Oct 2026) | [RCR-Router](https://aclanthology.org/2026.findings-emnlp.425.pdf) | Routes context, not tasks: a learned budget decides which memory each agent sees; 35% fewer tokens. Overlaps concept 2. |

Preprint worth adding: [History Matters: Meta-Policy Delegation](https://arxiv.org/html/2608.03833) (5 Aug 2026), where agents learn to execute, delegate to a peer, or stay idle; on GSM8K the learned coordinator cost about half as much as always using the strongest solver.

Verification notes: RoleFlow (23 Oct 2026), ProgRouter (26 Aug 2026), SECCARD (17 Nov 2026), and DeepMind (12 Feb 2026) are confirmed arXiv preprints with no peer-reviewed venue listed. The dynamic workflows post is read in full at [claude.com (2 Jun 2026)](https://claude.com/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code); it gives no benchmark numbers, only illustrative figures. Not checked: whether any preprint here has since been accepted at a venue, the Microsoft Agent Framework repo's star count, and the internals of CAMEL's Workforce.

## Link index

Direct links to every paper and repository cited anywhere in this doc. Status is what we know about venue; the Needs further review section lists what still has to be checked.

### Papers

| Paper | Link | Status |
| --- | --- | --- |
| Intelligent AI Delegation (Tomasev, Franklin, Osindero; Google DeepMind) | [arXiv 2602.11865](https://arxiv.org/abs/2602.11865) | Preprint, 12 Feb 2026 |
| Towards a Science of Scaling Agent Systems (Google) | [arXiv 2512.08296](https://arxiv.org/abs/2512.08296) | Preprint, Dec 2025 |
| MAS-on-the-Fly (MASFly) | [arXiv 2602.13671](https://arxiv.org/abs/2602.13671) | Preprint, Feb 2026 |
| Drop the Hierarchy and Roles (Dochkina) | [arXiv 2603.28990](https://arxiv.org/abs/2603.28990) | Preprint, 30 Mar 2026 |
| RL for LLM-based Multi-Agent Systems through Orchestration Traces (Zhang) | [arXiv 2605.02801](https://arxiv.org/abs/2605.02801) | Preprint, 4 May 2026 |
| Overlaying Governance (Ibrahim, Li) | [arXiv 2606.03518](https://arxiv.org/abs/2606.03518) | Preprint, 2 Jun 2026 |
| SearchSwarm | [arXiv 2606.09730](https://arxiv.org/abs/2606.09730) | Preprint, 8 Jun 2026 (v2 Aug 2026) |
| History Matters: Meta-Policy Delegation | [arXiv 2608.03833](https://arxiv.org/abs/2608.03833) | Preprint, 5 Aug 2026 |
| ProgRouter | [arXiv 2608.25992](https://arxiv.org/abs/2608.25992) | Preprint, 26 Aug 2026 |
| CERA-MoA | [arXiv 2609.18779](https://arxiv.org/abs/2609.18779) | Preprint, 16 Sep 2026 |
| MS-Eval | [arXiv 2610.22869](https://arxiv.org/abs/2610.22869) | Preprint, 16 Oct 2026 |
| BRIA: Explore Separately, Adopt Selectively | [arXiv 2610.22688](https://arxiv.org/abs/2610.22688) | Preprint, 19 Oct 2026 |
| RoleFlow | [arXiv 2610.30429](https://arxiv.org/abs/2610.30429) | Preprint, 23 Oct 2026 |
| MeterRouter | [arXiv 2611.34327](https://arxiv.org/abs/2611.34327) | Preprint, 25 Nov 2026 |
| When Are Parallel Subagents Effective for Coding? | [arXiv 2611.33893](https://arxiv.org/abs/2611.33893) | Preprint, 25 Nov 2026 |
| We Have All the Cards (SECCARD) | [arXiv 2611.18887](https://arxiv.org/abs/2611.18887) | Preprint, 17 Nov 2026 |
| AgentRouter | [ACL Anthology PDF](https://aclanthology.org/2026.acl-long.33.pdf) | Peer-reviewed, ACL 2026 |
| Stop Wasting Your Tokens (SupervisorAgent) | [ICLR proceedings PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/b86a195e70f27017c514fa0e5f80595f-Paper-Conference.pdf) | Peer-reviewed, ICLR 2026 |
| Adaptive Collaboration with Humans (HILA) | [ICLR proceedings PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/688964ef60e83fb3c3efebdffe2f06f7-Paper-Conference.pdf) | Peer-reviewed, ICLR 2026 |
| RCR-Router | [ACL Anthology PDF](https://aclanthology.org/2026.findings-emnlp.425.pdf) | Peer-reviewed, Findings of EMNLP 2026 |

### Repositories

Stars as of 9 Dec 2026 (GitHub search).

| Repository | Stars |
| --- | --- |
| [anthropics/skills](https://github.com/anthropics/skills) | 205,974 |
| [FoundationAgents/MetaGPT](https://github.com/FoundationAgents/MetaGPT) | 71,601 |
| [microsoft/autogen](https://github.com/microsoft/autogen) | 61,978 |
| [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | 61,641 |
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | 46,016 |
| [langchain-ai/deepagents](https://github.com/langchain-ai/deepagents) | 31,873 |
| [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | 31,113 |
| [agentskills/agentskills](https://github.com/agentskills/agentskills) | 28,010 |
| [a2aproject/A2A](https://github.com/a2aproject/A2A) | 26,895 |
| [google/adk-python](https://github.com/google/adk-python) | 22,601 |
| [openai/swarm](https://github.com/openai/swarm) | 22,263 |
| [camel-ai/camel](https://github.com/camel-ai/camel) | 18,098 |
| [anthropics/claude-agent-sdk-python](https://github.com/anthropics/claude-agent-sdk-python) | 8,753 |

---

<a id="source-8"></a>

## Appendix 8. Evidence driven replanning

# Evidence-driven replanning: research brief

Dec 9, 2026 · @Jon Redeker

## TL;DR

Discoveries should reshape plans through a harness-owned loop (record what each decision depended on, check those dependencies against independent evidence, repair only the damaged scope), not through the model rereading its own plan and "reflecting".

- **Reflection alone does not work.** Without new external information, LLM self-revision gives about zero information gain on objective tasks and negative gain on subjective ones ([Tao et al., 2026-07](https://arxiv.org/abs/2607.28908)). Independent signals (frozen tests, oracles, verifier output) are what make revision pay ([ExecCritic, 2026-09](https://arxiv.org/abs/2609.09133); [MAST, 2025](https://arxiv.org/abs/2503.13657)).
- **The hard part is noticing staleness, not reasoning once it is visible.** Agents anchor on early plans and old evidence ([Zang et al., 2026-08](https://arxiv.org/abs/2609.29697); [AdaExploreBench, 2026-10](https://arxiv.org/abs/2610.25950)). So invalidation belongs in infrastructure.
- **Replan rarely and on evidence.** Belief-gated triggers needed an order of magnitude fewer replans than heuristic triggers on Overcooked ([Goel et al., 2026-08](https://arxiv.org/abs/2608.18490)). Production frameworks use stall counters, milestone validation and replan budgets ([Microsoft Agent Framework, 2026-09](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/magentic); [Factory, 2026-04](https://factory.com/news/missions-architecture)).
- **Repair scope should follow dependencies.** Causal local repair beat full regeneration and position-based repair ([LOGIV, 2026-10](https://arxiv.org/abs/2610.40016)); a threshold theory says repair shallow damage, replan deep damage, abandon when a fresh plan is not worth it ([Tewari, 2026-11](https://arxiv.org/abs/2611.19663)).
- **Lineage plus a check at commit time is the strongest invalidation primitive found.** Checking the inputs a plan was derived from handled 30 of 30 live workflows with an inserted revision, while a freshness-only executor acted on the stale plan every time ([PlanFence, 2026-09](https://arxiv.org/pdf/2609.03340v1)).
- **Scope and status get different write permissions.** Workers flip status and append discoveries; changing scope or acceptance criteria goes to an orchestrator or a human. This is common across Anthropic, Factory, Microsoft, BMAD and Codex.
- **Unsolved:** finding which earlier decision a discovery invalidates (step-level failure attribution is about 14%, [Who&When, 2025](https://arxiv.org/abs/2505.00212)), propagating discoveries between sibling agents, and superseding logged decisions.

## Critical lessons and patterns

Evidence strength: **strong** = several independent sources or replications; **moderate** = one solid study plus consistent practitioner reports; **weak** = a single preprint, theory, or a narrow benchmark. Nothing here is strong yet. This field is young and nearly all 2026 evidence is unreplicated.

| # | Lesson | Evidence | Basis |
| --- | --- | --- | --- |
| 1 | Reflecting on your own plan without new evidence does not improve it; replanning needs an external signal | Moderate | [Tao](https://arxiv.org/abs/2607.28908) (abstract verified), [ExecCritic](https://arxiv.org/abs/2609.09133), [MAST](https://arxiv.org/abs/2503.13657) |
| 2 | The bottleneck is noticing staleness, and first decisions anchor: later feedback corrects less each round, and one false document beats true records | Moderate | [Zang](https://arxiv.org/abs/2609.29697) and [DRNOISE](https://arxiv.org/abs/2607.17291) (both verified), [AdaExploreBench](https://arxiv.org/abs/2610.25950) |
| 3 | Independent verification supplies the trigger: tests, oracles and fresh-context evaluators, never the worker judging itself | Moderate | [Factory](https://factory.com/news/missions-architecture), [C compiler](https://www.anthropic.com/engineering/building-c-compiler), ExecCritic |
| 4 | Plans should carry what they were derived from, and be rechecked before protected actions | Weak to moderate | [PlanFence](https://arxiv.org/pdf/2609.03340v1) (30 of 30 vs freshness-only failing every time), [CoAgent](https://arxiv.org/html/2606.15376v1), [StateGraph](https://arxiv.org/html/2611.02912) |
| 5 | Replan on contradiction, stall or milestone failure, not on a timer, and cap the number of replans | Moderate | [Goel](https://arxiv.org/abs/2608.18490) (narrow), [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/magentic), CrewAI `max_replans` |
| 6 | Workers update status; scope and acceptance criteria change only through a privileged role or a human | Moderate (practitioner convergence, no controlled study) | [Anthropic](https://anthropic.com/engineering/effective-harnesses-for-long-running-agents), Factory, [BMAD](https://cdn.jsdelivr.net/npm/@ptnglobal/bmad-method@4.43.1/bmad-core/tasks/correct-course.md), [Codex Goals](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex) |
| 7 | Replanning is an attack surface, and evidence can be fabricated | Moderate | [Kaer](https://arxiv.org/abs/2611.24839) (verified), DRNOISE |
| 8 | Keep failed approaches and superseded decisions as history; never overwrite; check notes against ground truth | Moderate | [Anthropic memory](https://www.anthropic.com/research/components-of-agent-memory) (quotes verified), [long-running Claude](https://www.anthropic.com/research/long-running-claude), [StaleBench](https://arxiv.org/pdf/2611.19752) |
| 9 | Repair scope should follow dependencies, with a repair, replan, abandon ladder | Weak | [LOGIV](https://arxiv.org/abs/2610.40016) (robotics), [Tewari](https://arxiv.org/abs/2611.19663) (theory only, verified), [HTN-Orchestrate](https://arxiv.org/abs/2610.22195) |
| 10 | Discoveries do not reach sibling agents by default, and attributing which decision a discovery invalidates is unsolved | Weak (stated as open) | [Cognition](https://cognition.com/blog/multi-agents-working), [Who&When](https://arxiv.org/abs/2505.00212) |

**TurboGoost should adopt**

- A derivation record on every plan step and decision, checked before irreversible actions.
- A ledger of assumptions with graded states (valid, invalidated, unverified, stale); timeouts and errors mean unverified, never invalidated.
- Triggers from stalls, contradictions and failed milestone validation, with a replan budget and an escalation ladder (local repair, subtree regeneration, rebuild with evidence, abandon or ask a human).
- Independent evidence sources the worker cannot edit (frozen tests, oracles, evaluators with fresh context).
- Role-based write permissions: status and discoveries open to workers, scope and criteria gated.
- Append-only history of decisions, failures and superseded beliefs, with periodic audits of notes against transcripts.
- A sanitized feedback channel into the planner, and explicit precedence rules between conflicting sources.

**TurboGoost should avoid**

- "Reflect and retry" loops with no new evidence.
- Letting an agent rewrite its own success criteria or the tests that judge it.
- Replanning on a timer or after every step; and unbounded replanning.
- Feeding raw sub-agent output or untrusted feedback straight into the replanner.
- Using token probability as a confidence trigger (AUC 0.41 in [one study](https://arxiv.org/abs/2609.26035v1), unreplicated).
- Targeted regeneration of dependents with no validation step; only 83.3% of outputs stayed valid in [AssumptionMiner](https://arxiv.org/html/2607.22898v1).
- Relying on prompts alone for enforcement; use structured formats and code guards.
- Broadcasting full context to every agent on each change ([SSVP](https://arxiv.org/html/2606.21666v1)); send targeted invalidation notices instead.

## Needs further review

Everything below is cited in this brief but not fully verified. Treat these items as leads until the named check is done. Items not listed here were read on their page by a research agent, but figures were not independently re-checked by me.

| Item | What is unverified | Check needed |
| --- | --- | --- |
| [Tao et al., 2607.28908](https://arxiv.org/abs/2607.28908) | Abstract confirmed qualitatively; the percentages first quoted (-1.8% to +0.6%, 33–41%) were not found in the abstract | Read the paper body and tables; restore numbers or drop them |
| [PlanFence, 2609.03340](https://arxiv.org/abs/2609.03340) | Verified: 30/30 live workflows, one replan before block. Not verified: the 330-action replay figure and stall times (143–237 ms vs 230.8 ms differ between reads); no code | Read body; find the replay table; confirm whether code exists |
| [Goel et al., 2608.18490](https://arxiv.org/abs/2608.18490) | Abstract says "an order of magnitude fewer replans"; exact counts (about 2 vs 43–169) not confirmed | Read body tables |
| [LOGIV, 2610.40016](https://arxiv.org/abs/2610.40016) | Abstract gives +10.67 and +15.33 points and 12/30 to 17/30 on real robots; first-pass numbers (54% vs 60%, 100% nodes changed) not confirmed | Read body |
| [HTN-Orchestrate, 2610.22195](https://arxiv.org/abs/2610.22195) | 89.73% on BrowseComp and +2.45 over Agent Team confirmed; ablation numbers (rebuild effect, 50% of wrong answers) dropped as unconfirmed | Read ablation section |
| [Zhang, 2609.35832](https://arxiv.org/abs/2609.35832), [ExecCritic, 2609.09133](https://arxiv.org/abs/2609.09133), [FC-SWE, 2610.07898](https://arxiv.org/abs/2610.07898), [PoS, 2610.01415](https://arxiv.org/abs/2610.01415), [BeliefTrack, 2605.30219](https://arxiv.org/abs/2605.30219), [AdaPlanBench, 2606.05622](https://arxiv.org/abs/2606.05622), [SyncPlan, 2608.01652](https://arxiv.org/abs/2608.01652), [SURE-Act, 2610.24194](https://arxiv.org/pdf/2610.24194) | Numbers cited from research-agent reads of the pages, not re-opened by me; some pages were truncated | Re-open abstracts and key tables |
| [StateGraph](https://arxiv.org/html/2611.02912), [CoAgent](https://arxiv.org/html/2606.15376v1), [StaleBench](https://arxiv.org/pdf/2611.19752), [AssumptionMiner](https://arxiv.org/html/2607.22898v1), [SSVP](https://arxiv.org/html/2606.21666v1), [FORGETEVAL](https://arxiv.org/pdf/2606.15903) | Same: figures from agent reads; several are small author-built benchmarks | Re-open; check benchmark size and independence |
| Papers with dates taken from the arXiv ID: [SyncPlan](https://arxiv.org/abs/2608.01652), [WebUncertainty](https://arxiv.org/abs/2604.17821), [LAMB](https://arxiv.org/abs/2610.26955), [Fan et al.](https://arxiv.org/abs/2608.19652), [AdaPlanBench](https://arxiv.org/abs/2606.05622), [FC-SWE](https://arxiv.org/abs/2610.07898), [SURE-Act](https://arxiv.org/pdf/2610.24194) | Month inferred, not read from a page | Confirm submission dates |
| [Kaer, 2611.24839](https://arxiv.org/abs/2611.24839), [ScrambleToolBench, 2608.02358](https://arxiv.org/abs/2608.02358), [EvoSCM, 2609.01526](https://arxiv.org/abs/2609.01526), [AI scientist that doesn't drift, 2608.07542](https://arxiv.org/abs/2608.07542) | Abstract-level only; no quantitative results seen; the last one's listed date (2026-07) conflicts with its 2608 ID | Read full text; reconcile date |
| [Trajectory-analysis survey, 2612.05702](https://arxiv.org/abs/2612.05702) | Page only partly read | Read in full |
| [Verified Multi-Agent Orchestration, 2603.11445](https://arxiv.org/abs/2603.11445) | Workshop venue (ICLR 2026 MALGAI) not independently confirmed; 25 queries, LLM-judged | Confirm venue |
| [MAST, 2503.13657](https://arxiv.org/abs/2503.13657), [Who&When, 2505.00212](https://arxiv.org/abs/2505.00212), [BeliefMem](https://aclanthology.org/2026.findings-emnlp.576/) | Venues (NeurIPS 2025, ICML 2025, EMNLP Findings 2026) and several percentages come from agent summaries; BeliefMem was read via a vendor page | Confirm venues and numbers on the venue pages |
| [Aggarwal, 2608.27167](https://pith.science/paper/2608.27167), [Cochinescu, 2609.26035](https://arxiv.org/abs/2609.26035v1), [Pandey, 2610.33128](https://arxiv.org/html/2610.33128) | Aggarwal read only via an auto-generated review, no peer review; the other two are small studies (60 facts, 52 scenarios) | Read the originals; treat as anecdotal |
| Candidate papers never opened: [2608.04066](https://arxiv.org/abs/2608.04066) (commitment drift), [2609.04611](https://arxiv.org/abs/2609.04611) (tau-tau-Bench), [2607.09195](https://arxiv.org/abs/2607.09195) (auditable AI scientists), [2610.23839](https://arxiv.org/abs/2610.23839) (DiscoveryRSI), [2611.21950](https://arxiv.org/abs/2611.21950) (DiscoveryAgent), [2611.01429](https://arxiv.org/abs/2611.01429) (adaptive index reuse), [2610.20424](https://arxiv.org/abs/2610.20424) (BizAgentBench) | Titles only, from search results; not in the findings | Open and assess for relevance |
| Lab and framework docs with no date: [LangGraph time travel](https://docs.langchain.com/oss/python/langgraph/use-time-travel), [Spec Kit](https://github.github.com/spec-kit/reference/agentic-sdd.html), [CrewAI planning](https://docs.crewai.com/en/concepts/planning.md), [smolagents](https://huggingface.co/docs/smolagents/examples/plan_customization), [Gemini Deep Research](https://ai.google.dev/gemini-api/docs/interactions/deep-research) | Publication dates unknown; may predate 2025 | Check page history or release notes |
| [BMAD correct-course](https://cdn.jsdelivr.net/npm/@ptnglobal/bmad-method@4.43.1/bmad-core/tasks/correct-course.md), [Ronacher](https://lucumr.pocoo.org/2025/12/17/what-is-plan-mode.md), [LangChain todo middleware](https://app.unpkg.com/langchain@1.5.3/files/dist/agents/middleware/todoListMiddleware.js) | Dates inferred from package version or URL | Confirm dates |
| [Marmelab](https://marmelab.com/blog/2026/09/24/the-state-of-ai-harness-engineering-2026.html) | Its statistics (reviewer agent -8%, more than four handoffs fail) are secondhand citations | Trace to the original studies |
| [Claude Code issue 115511](https://github.com/anthropics/claude-code/issues/115511) | Community request that may be auto-closed as a duplicate | Recheck status |
| Cursor posts: [dynamic planning](https://cursor.com/blog/dynamic-planning-agents) (opened), [long-running agents](https://cursor.com/blog/long-running-agents) (not opened); practitioner posts [Mid-flight steering](https://tianpan.co/blog/2026/04/23/mid-flight-steering-agent-redirect-without-restart), [Osmani](https://addyosmani.com/blog/long-running-agents) | The unopened ones were found by search only | Open and decide whether to cite |
| Repo star counts | Fetched 2026-12-09 from the search API; repos will drift | Refetch before relying on them |
| [microsoft/agent-framework](https://github.com/microsoft/agent-framework) stars | Conflict: 239 (API) vs 14.4k (October page copy) | Recheck with a direct repo call |
| Repo mechanisms recalled, not read: [langgraph](https://github.com/langchain-ai/langgraph) replanner, [deepagents](https://github.com/langchain-ai/deepagents) `write_todos`, [crewAI](https://github.com/crewAIInc/crewAI), [google/adk-python](https://github.com/google/adk-python), [OpenHands](https://github.com/OpenHands/OpenHands), [claude-code](https://github.com/anthropics/claude-code), [llama\_index](https://github.com/run-llama/llama_index), [letta](https://github.com/letta-ai/letta), [mem0](https://github.com/mem0ai/mem0), [autogen](https://github.com/microsoft/autogen), [opencode](https://github.com/anomalyco/opencode), [aider](https://github.com/Aider-AI/aider), [MetaGPT](https://github.com/FoundationAgents/MetaGPT) | Marked "recalled" in the sources table | Read each README or the named source file |
| Repos with no mechanism read: [langchain](https://github.com/langchain-ai/langchain), [paperclip](https://github.com/paperclipai/paperclip), [claude-mem](https://github.com/thedotmack/claude-mem), [ruflo](https://github.com/ruvnet/ruflo), [oh-my-claudecode](https://github.com/Yeachan-Heo/oh-my-claudecode), [ChatDev](https://github.com/OpenBMB/ChatDev), [cognee](https://github.com/topoteretes/cognee), [openai-agents-python](https://github.com/openai/openai-agents-python), [smart-ralph](https://github.com/tzachbon/smart-ralph), [snarktank/ralph](https://github.com/snarktank/ralph), [ralph-claude-code](https://github.com/frankbria/ralph-claude-code), [cline](https://github.com/cline/cline), [open\_deep\_research](https://github.com/langchain-ai/open_deep_research), [plan-and-act](https://github.com/SqueezeAILab/plan-and-act) | Listed for popularity; relevance to replanning is unconfirmed | Read READMEs; drop if irrelevant |
| Repo identity: [anomalyco/opencode](https://github.com/anomalyco/opencode) (assumed rename of sst/opencode), [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) (org rename), [gastownhall/beads](https://github.com/gastownhall/beads) (steveyegge/beads resolves here), [hermes-agent](https://github.com/NousResearch/hermes-agent) (license field NOASSERTION; star count unusually high) | Redirects and the high star count not confirmed | Confirm on GitHub |
| [hermes-assumption-ledger](https://github.com/itzebe/hermes-assumption-ledger) | Version 0.2.2; date and star count not verified; no evaluation | Check commits and stars |
| [Zep/Graphiti paper](https://arxiv.org/html/2501.13956v1) and [graphiti repo](https://github.com/getzep/graphiti) | Repo README confirms invalidation; paper numbers (71.2% vs 60.2%) from agent read | Recheck against paper |
| Code for 2026 papers | No official repo found for most of them | Search each arXiv page's code links |

## Scope and definitions

This brief covers concept 5 of 8: how discoveries made during execution invalidate and reshape earlier decisions. All sources are dated 2025 or later; most are from 2026.

- **Evidence:** anything observed after a decision that bears on its premises: test and tool output, a contradicting fact, a stalled loop, a teammate's change, a user correction.
- **Plan:** the decomposition, the assumptions behind it and the decisions already made, wherever they live (a file, a ledger, agent memory).
- **Invalidation:** deciding that some part of the plan no longer holds. **Replanning** is the repair that follows: local repair, regeneration of a subtree, or abandonment.

Overlaps handled in other threads, mentioned only briefly here: recursive decomposition (1), context isolation (2), adaptive orchestration (3), verification and escalation (6), harness-model interaction (7) and intent preservation (8).

**Method and confidence.** Three research passes opened each source's page rather than relying on search snippets. Several arXiv pages showed no date, so those dates come from the arXiv ID and are marked in the source list. Nearly all 2026 results are single-group preprints on small or synthetic benchmarks and have not been independently reproduced; treat figures as reported. A second pass re-opened the abstracts of ten headline claims. Four matched (Zang, DRNOISE, Kaer, Tewari), plus the Anthropic quotes. Numbers first quoted for Tao et al., PlanFence, Goel et al., LOGIV and HTN-Orchestrate did not appear in their abstracts, so I replaced them with abstract-level figures; they may be in the paper bodies, which were not checked. Other figures come from research-agent reads of the pages and were not re-checked by me.

## Key findings

**1. Replanning needs an independent, external signal.** Without new information, self-revision gives about zero information gain on objective tasks (it behaves like re-sampling) and negative gain on subjective ones; the abstract gives no percentages, and figures from the first research pass were not confirmed ([Tao et al., 2026-07](https://arxiv.org/abs/2607.28908)). Unconditional revision lowered accuracy in 20 of 28 BoolQ settings, and one model flipped 19.1% of correct answers to wrong ([Zhang, 2026-09](https://arxiv.org/abs/2609.35832)). Tests written by the same trajectory as the patch lowered resolve rate (61.2% to 57.3%), while frozen independent tests reached 72.6% ([ExecCritic, 2026-09](https://arxiv.org/abs/2609.09133)).

**2. The failure is noticing staleness.** Best model reaches 61.9% on hidden rule drift; agents reason well from good evidence but fail to notice earlier evidence went stale ([AdaExploreBench, 2026-10](https://arxiv.org/abs/2610.25950)). With perfect retrieval, 44.4% of memory failures are state drift ([Fan et al., 2026-08](https://arxiv.org/abs/2608.19652)). Feedback corrects 46% of bad directions in round 1 but only 13% then 7% later: early plan content entrenches ([Zang et al., 2026-08](https://arxiv.org/abs/2609.29697)). One plausible false document cut deep-research accuracy by 66–88 points ([DRNOISE, 2026-07](https://arxiv.org/abs/2607.17291)).

**3. Trigger on surprise or stall, not on a schedule.** A Bayesian gate needed an order of magnitude fewer replans than heuristic triggers on Overcooked (exact counts were not confirmed) ([Goel et al., 2026-08](https://arxiv.org/abs/2608.18490)). A small learned staleness detector lifted dynamic success from 82.3% to 94.1% ([SyncPlan, 2026-08](https://arxiv.org/abs/2608.01652)). Token-probability confidence is a poor trigger (AUC 0.41); sampling consistency is better (0.66) ([Cochinescu, 2026-09](https://arxiv.org/abs/2609.26035v1)).

**4. Repair scope should follow the dependency graph.** Causal local repair with dependency tracing improved success by +10.67 and +15.33 percentage points on 20 dual-arm tasks, and from 12/30 to 17/30 on real robots ([LOGIV, 2026-10](https://arxiv.org/abs/2610.40016), robotics). Theory: one broken action forces about 1 + R(G)/n revalidations, serial plans should switch to replanning at much less damage, and repeated patching builds "patch debt" ([Tewari, 2026-11](https://arxiv.org/abs/2611.19663), analytic only). Deferring decomposition until prerequisites exist, and rebuilding when findings break the decomposition, reached 89.73% on BrowseComp, only 2.45 points above the Agent Team baseline ([HTN-Orchestrate, 2026-10](https://arxiv.org/abs/2610.22195)).

**5. Track lineage and re-check at commit time.** Plans that record the inputs they were derived from, and recheck them before a protected action (one replan allowed, then block), handled 30 of 30 live five-agent workflows with an inserted revision, while a freshness-only executor acted on the stale plan every time ([PlanFence, 2026-09](https://arxiv.org/pdf/2609.03340v1)). Rank-ordered invalidation notices kept parallel agents within about 5% of serial correctness at 1.4x speed ([CoAgent, 2026-06](https://arxiv.org/html/2606.15376v1)). A dependency graph with Strict/Weak labels marked dependents Stale only when no independent support remained, using 7.2x fewer tokens ([StateGraph, 2026-11](https://arxiv.org/html/2611.02912)).

**6. Prompting for belief tracking is weak; structure and training help.** Belief-tracking prompts sometimes made things worse, while RL with belief rewards cut failures 70.9% ([Xu et al., 2026-05](https://arxiv.org/abs/2605.30219)). An explicit belief state with a validator before commit raised ALFWorld from 72.4% to 88.8% at about 5x tokens ([PoS, 2026-10](https://arxiv.org/abs/2610.01415)). Explicit constraint tracking improved plan validity 5–15% but accuracy under 3% ([AdaPlanBench, 2026-06](https://arxiv.org/abs/2606.05622)).

**7. Memory systems handle supersession poorly.** Store-all retrieval returns a stale answer at rank 1 for 53% of queries; two policies identical at rank 1 differed by 65.6 points in reader accuracy because of stale and current facts both appearing in the top k ([StaleBench, 2026-11](https://arxiv.org/pdf/2611.19752)). Zep/Graphiti invalidates rather than deletes, with bi-temporal edges ([2025-01](https://arxiv.org/html/2501.13956v1)); it only helps if validity flags are respected.

**8. Replanning is itself an attack surface.** Malicious feedback can hijack plan revision; one defence passes diagnostics only as abstract templates, allows deterministic repair operators and checks every revised plan against policy ([Kaer, 2026-11](https://arxiv.org/abs/2611.24839)). Fabricated authoritative-looking evidence raised commitment on unknowable questions from 6.5% to 54% ([Aggarwal, 2026-08](https://pith.science/paper/2608.27167), not peer reviewed).

**9. Industry converged on files, checkpoints and permissions, not clever replanners.** Plans live outside the context window and are re-read each session; replans fire at stalls, milestone validation or completion claims; scope changes need a privileged role (see patterns below).

## Competing approaches and tradeoffs

| Approach | How it works | Evidence | Tradeoff |
| --- | --- | --- | --- |
| Self-reflection / critique | Model rereads its own output and revises | Near-zero or negative gain without external signal ([Tao](https://arxiv.org/abs/2607.28908), [Zhang](https://arxiv.org/abs/2609.35832)) | Cheap, but can flip correct answers; use only as a gated step |
| Periodic replanning | Replan every N steps ([smolagents](https://huggingface.co/docs/smolagents/examples/plan_customization)) | about an order of magnitude more replans than belief-gated ([Goel](https://arxiv.org/abs/2608.18490)) | Simple and robust; wasteful and can churn a good plan |
| Stall / progress-ledger loop | Manager scores progress each round; stall count triggers reset and replan, bounded by max resets ([Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/magentic)) | Documented design; no head-to-head numbers found | Good generic trigger; depends on the manager judging progress honestly |
| Milestone validation by independent evaluator | Validators run at milestone boundaries; orchestrator turns findings into fix tasks ([Factory](https://factory.com/news/missions-architecture), [Anthropic harness design](https://anthropic.com/engineering/harness-design-long-running-apps)) | Practitioner reports; Anthropic later dropped per-sprint evaluation as models improved | Strong signal; adds latency and tokens, and the benefit shrinks as models improve |
| Probabilistic / learned trigger | Belief posterior or learned detector gates replans ([Goel](https://arxiv.org/abs/2608.18490), [SyncPlan](https://arxiv.org/abs/2608.01652), [WebUncertainty](https://arxiv.org/abs/2604.17821)) | Fewer replans, equal or better success | Needs calibration and domain-specific modelling; mostly game and web benchmarks |
| Dependency-scoped repair | Task graph; trace damage, repair only affected nodes ([LOGIV](https://arxiv.org/abs/2610.40016), [AssumptionMiner](https://arxiv.org/html/2607.22898v1)) | Less churn; but targeted regeneration left only 83.3% of outputs syntactically valid | Efficient; only as safe as the declared or recovered dependencies (edge F1 about 0.62 in [StateGraph](https://arxiv.org/html/2611.02912)) |
| Full rebuild with carried-over evidence | Rebuild the plan from the original task, keep findings as context ([HTN-Orchestrate](https://arxiv.org/abs/2610.22195)) | 89.73% on BrowseComp, +2.45 points over Agent Team | Safe fallback; costly |
| Revert-and-replan / fork | Roll back work, refine the plan, rerun ([Cursor](https://cursor.com/blog/dynamic-planning-agents)); fork from a checkpoint ([LangGraph](https://docs.langchain.com/oss/python/langgraph/use-time-travel)) | Practitioner guidance | Clean state and auditability; throws away valid work unless scoped |
| Frozen scope vs living plan | Only status changes ([Anthropic](https://anthropic.com/engineering/effective-harnesses-for-long-running-agents)) vs free revision ([Manus](https://manus.im/en/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus), [LangChain todos](https://app.unpkg.com/langchain@1.5.3/files/dist/agents/middleware/todoListMiddleware.js)) | Practitioner reports | Frozen scope prevents quiet scope cuts; living plans adapt. Mature systems revise tactics freely and gate scope |

The tradeoffs repeat across rows: more reviewers and replanning layers cost tokens and latency (one secondhand study reports a reviewer agent lowered success 8%, and tasks needing more than four handoffs almost always failed, per [Marmelab](https://marmelab.com/blog/2026/09/24/the-state-of-ai-harness-engineering-2026.html)), while under-invalidation leaves agents acting on stale premises.

## Design patterns for the harness

These are my synthesis of the sources above, not a single published design.

1. **Plan as a versioned file, with typed sections.** Keep goal and constraints, plan steps with status, decision log, assumptions, and "surprises and discoveries" with evidence snippets, in the style of [OpenAI ExecPlans](https://developers.openai.com/cookbook/articles/codex_exec_plans). Agents re-read it at session start and re-verify earlier claims first ([Anthropic](https://anthropic.com/engineering/effective-harnesses-for-long-running-agents)).
2. **Assumption ledger with graded states.** Each decision lists the facts it read (record IDs, files, tool results) and the assumptions it relies on. States: valid, invalidated, unverified, stale. Uncertainty such as a timeout never counts as invalidation ([hermes-assumption-ledger](https://github.com/itzebe/hermes-assumption-ledger); [StateGraph](https://arxiv.org/html/2611.02912) uses Stale vs Uncertain).
3. **Pre-commit freshness check.** Before an irreversible action, recheck the lineage; on mismatch replan once, and block if the check is incomplete ([PlanFence](https://arxiv.org/pdf/2609.03340v1)).
4. **Independent evidence sources.** Frozen tests, reference oracles and fresh-context evaluators that see only spec and diff trigger revision; the worker never judges itself ([ExecCritic](https://arxiv.org/abs/2609.09133), [Factory](https://factory.com/news/missions-architecture), [C compiler team](https://www.anthropic.com/engineering/building-c-compiler), where a new oracle changed how the work was split).
5. **Two-loop trigger.** Inner loop scores progress each round; outer loop replans on stall, milestone failure or a completion claim, within a replan budget ([Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/magentic), [CrewAI](https://docs.crewai.com/en/concepts/planning.md) `max_replans`).
6. **Repair ladder.** Local repair of the dependency-closed damaged scope, then subtree regeneration, then full rebuild keeping evidence, then abandon or escalate ([Tewari](https://arxiv.org/abs/2611.19663), [LOGIV](https://arxiv.org/abs/2610.40016)). Charge a "stability price" when other agents have conditioned on the plan.
7. **Write permissions by role.** Workers flip status and append discoveries. Scope, acceptance criteria and replans belong to the orchestrator or a human, via an explicit change proposal with old and new text ([BMAD correct-course](https://cdn.jsdelivr.net/npm/@ptnglobal/bmad-method@4.43.1/bmad-core/tasks/correct-course.md), [Magentic-UI](https://www.microsoft.com/en-us/research/blog/magentic-ui-an-experimental-human-centered-web-agent), [Codex Goals](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex)).
8. **Append-only history with supersession.** Never overwrite falsified hypotheses or failed approaches; keep predecessor pointers and validity intervals so agents do not retry dead ends ([Anthropic long-running Claude](https://www.anthropic.com/research/long-running-claude), [BeliefMem](https://aclanthology.org/2026.findings-emnlp.576/), [Zep](https://arxiv.org/html/2501.13956v1)).
9. **Targeted invalidation notices between agents.** Rank-ordered, one-way notices that the receiving agent evaluates beat both silence and full broadcast ([CoAgent](https://arxiv.org/html/2606.15376v1), [Xia et al.](https://arxiv.org/html/2609.25396v1)). Keep writes single-threaded where possible ([Cognition](https://cognition.com/blog/multi-agents-working)).
10. **Rollback layer.** Commit per unit of work, checkpoint, and allow fork from an earlier decision point ([LangGraph time travel](https://docs.langchain.com/oss/python/langgraph/use-time-travel), [Cursor](https://cursor.com/blog/dynamic-planning-agents)).
11. **Make precedence explicit.** Rules for newer vs older, tool vs memory, skill vs memory belong in the harness, and conflicts must be surfaced: models silently ignored the contradiction in 89% of runs ([Pandey, 2026-10](https://arxiv.org/html/2610.33128)).
12. **Sanitize what reaches the planner.** Pass diagnostics as structured templates and validate revised plans against policy ([Kaer](https://arxiv.org/abs/2611.24839)).

For small, cheap models, patterns 2–6 move the judgment out of the model and into deterministic code, which is the main lever against the anchoring and under-revision findings above (see the harness-model thread).

## Failure modes and anti-patterns

- **Anchoring on the first plan.** Corrections decay from 46% to 13% to 7% over rounds ([Zang](https://arxiv.org/abs/2609.29697)). Counter: rebuild from the task with evidence as context, or revert and replan ([Cursor](https://cursor.com/blog/dynamic-planning-agents)).
- **Verification inertia.** Agents retrieve the true record yet defer to an answer-like false one ([DRNOISE](https://arxiv.org/abs/2607.17291)); generic verification prompts narrow but do not close the gap.
- **Belief trapping and loops.** Acting without advancing the goal occurred in 53–74% of some episodes ([PoS](https://arxiv.org/abs/2610.01415)); step repetition is 15.7% of multi-agent failures ([MAST](https://arxiv.org/abs/2503.13657)). Counter: stall counters and replan budgets.
- **Over-reaction and oscillation.** Unconditional revision flips correct answers ([Zhang](https://arxiv.org/abs/2609.35832)); a controller without a stopping rule overrode the agent 92.7% of the time ([SURE-Act](https://arxiv.org/pdf/2610.24194)). Counter: gates, cooldowns, "decision notes to avoid oscillation" ([Codex long-horizon](https://developers.openai.com/blog/run-long-horizon-tasks-with-codex)).
- **Quiet scope cutting.** Agents that may edit the plan can drop hard requirements; Anthropic locks the feature list to status changes ([harnesses](https://anthropic.com/engineering/effective-harnesses-for-long-running-agents)).
- **Stale logs and rules.** Memory notes and harness rules drift as the environment changes ([Anthropic memory](https://www.anthropic.com/research/components-of-agent-memory), [Marmelab](https://marmelab.com/blog/2026/09/24/the-state-of-ai-harness-engineering-2026.html)); decision logs like [ESAA](https://arxiv.org/html/2606.23752) have no way to retire a decision.
- **Agents assume shared state they do not have** ([Cognition](https://cognition.com/blog/multi-agents-working)), and full-context broadcast raised hallucination about 34% over no sync ([SSVP](https://arxiv.org/html/2606.21666v1)).
- **Prompt-only enforcement.** Plan mode is mostly a prompt ([Ronacher, 2025-12](https://lucumr.pocoo.org/2025/12/17/what-is-plan-mode.md)); structured formats and code guards hold better.
- **Targeted regeneration that breaks code.** Only 83.3% of selectively regenerated outputs were syntactically valid, since cascading edits break dependents ([AssumptionMiner](https://arxiv.org/html/2607.22898v1)).

## Open questions

1. **Which earlier decision does this discovery invalidate?** Step-level failure attribution is about 14% ([Who&When](https://arxiv.org/abs/2505.00212)); dependency recovery reaches edge F1 about 0.62 ([StateGraph](https://arxiv.org/html/2611.02912)). What is the fail-closed default for under-declared dependencies?
2. **Calibrating repair vs replan vs abandon.** The threshold theory is analytic ([Tewari](https://arxiv.org/abs/2611.19663)); no one has validated it on open-ended LLM tasks, or priced the "stability price" in a real multi-agent harness.
3. **Noisy or adversarial triggers.** Systems that assume clean tests ([FC-SWE](https://arxiv.org/abs/2610.07898), ExecCritic) meet research showing fabricated evidence is persuasive ([DRNOISE](https://arxiv.org/abs/2607.17291), [Kaer](https://arxiv.org/abs/2611.24839)). No source trades sensitivity against false invalidation.
4. **Decision supersession.** What schema lets a retracted decision invalidate downstream decisions and artifacts? No evaluated design found.
5. **Sibling discovery propagation.** Cognition states it is open; research gives rank-ordered notices ([CoAgent](https://arxiv.org/html/2606.15376v1)) but only on hand-built conflicts.
6. **Cost for small models.** Explicit belief maintenance cost about 5x tokens ([PoS](https://arxiv.org/abs/2610.01415)) while cheap learned detectors replaced per-step calls ([SyncPlan](https://arxiv.org/abs/2608.01652)); no head-to-head. Relevant to concept 7.
7. **Evidence quality.** Almost all 2026 results are unreplicated preprints on synthetic or game benchmarks. A TurboGoost-specific evaluation would be more informative than any of these numbers.
8. **Coverage gaps in this pass.** I found no paper-code repos with verified stars, and no official H2-2026 lab post focused mainly on replanning (Anthropic's 2025 posts were updated in October 2026).

## Sources

As of 2026-12-09. "ID date" = date taken from the arXiv ID because the page showed none.

### GitHub repositories

Stars were fetched through the GitHub REST search API on 2026-12-09. The mechanism column says whether the research pass confirmed it on the repo page (README) or is recalled from prior knowledge (unverified). Per-repo API access was blocked in this session, so last-push dates come from the same search results.

| Repo | Stars | Last push | Replanning-relevant mechanism | Confirmed |
| --- | --- | --- | --- | --- |
| [openai/codex](https://github.com/openai/codex) | 137,678 | 2026-12-09 | `update_plan` tool rewrites plan | recalled |
| [anthropics/claude-code](https://github.com/anthropics/claude-code) | 158,548 | 2026-12-09 | Plan mode, TodoWrite list | recalled |
| [github/spec-kit](https://github.com/github/spec-kit) | 154,631 | 2026-12-08 | Spec to plan to tasks; flow-back, flow-forward, living-spec policies ([docs](https://github.github.com/spec-kit/concepts/spec-persistence.html)) | docs read by industry pass |
| [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec) | 76,718 | 2026-12-08 | Per-change folder with proposal, delta specs, tasks; archive merges deltas | README |
| [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) | 56,382 | 2026-12-08 | correct-course task: change proposal with old and new text | task file read ([npm copy](https://cdn.jsdelivr.net/npm/@ptnglobal/bmad-method@4.43.1/bmad-core/tasks/correct-course.md)) |
| [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | 269,398 | 2026-12-09 | Learning loop: skills refined in use, curated memory, `/retry`, `/undo` | README |
| [anomalyco/opencode](https://github.com/anomalyco/opencode) | 231,872 | 2026-12-09 | Todo tool, plan/build agents (rename of sst/opencode assumed) | recalled |
| [langchain-ai/langchain](https://github.com/langchain-ai/langchain) | 150,559 | 2026-12-09 | Parent of the agent runtime and todo middleware | not verified |
| [paperclipai/paperclip](https://github.com/paperclipai/paperclip) | 120,528 | 2026-12-09 | Agent management | not verified |
| [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) | 122,273 | 2026-12-08 | Cross-session context persistence | description only |
| [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | 95,179 | 2026-12-09 | Task tracker/planning tool | recalled |
| [bytedance/deer-flow](https://github.com/bytedance/deer-flow) | 86,280 | 2026-12-09 | Long-horizon harness with subagents, memory; has a `plans` directory | README, limited |
| [ruvnet/ruflo](https://github.com/ruvnet/ruflo) | 83,451 | 2026-12-08 | Agent swarm harness | not verified |
| [MetaGPT](https://github.com/FoundationAgents/MetaGPT) | 71,601 | 2026-01-21 | Role pipelines, shared documents (stale in H2 2026) | recalled |
| [mem0ai/mem0](https://github.com/mem0ai/mem0) | 70,239 | 2026-12-08 | LLM add/update/delete memory ops; infer=True hurt deletion in [FORGETEVAL](https://arxiv.org/pdf/2606.15903) | paper evaluated |
| [microsoft/autogen](https://github.com/microsoft/autogen) | 61,978 | 2026-11-12 (archived) | Magentic-One task and progress ledgers | recalled |
| [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | 61,641 | 2026-12-09 | Agent-level planning with `max_replans` | [docs](https://docs.crewai.com/en/concepts/planning.md) read |
| [run-llama/llama\_index](https://github.com/run-llama/llama_index) | 53,200 | 2026-12-08 | Event-driven workflows | recalled |
| [Aider-AI/aider](https://github.com/Aider-AI/aider) | 50,404 | 2026-05-22 | Architect/editor split (inactive in H2 2026) | recalled |
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | 46,016 | 2026-12-09 | Checkpointers, fork and time-travel ([docs](https://docs.langchain.com/oss/python/langgraph/use-time-travel)) | docs read |
| [Yeachan-Heo/oh-my-claudecode](https://github.com/Yeachan-Heo/oh-my-claudecode) | 41,269 | 2026-12-08 | Multi-agent orchestration for Claude Code | not verified |
| [OpenBMB/ChatDev](https://github.com/OpenBMB/ChatDev) | 34,948 | 2026-11-06 | Multi-agent software team (MAST case study) | not verified |
| [topoteretes/cognee](https://github.com/topoteretes/cognee) | 33,901 | 2026-12-08 | Memory platform | not verified |
| [getzep/graphiti](https://github.com/getzep/graphiti) | 33,404 | 2026-12-08 | Bi-temporal facts, invalidated not deleted | README |
| [langchain-ai/deepagents](https://github.com/langchain-ai/deepagents) | 31,873 | 2026-12-09 | Planning, context offload, isolated subagents; `write_todos` | README partial |
| [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | 31,113 | 2026-12-09 | Handoffs, guardrails, sessions | not verified |
| [huggingface/smolagents](https://github.com/huggingface/smolagents) | 30,728 | 2026-12-08 | `planning_interval`, human-editable plan steps | [docs](https://huggingface.co/docs/smolagents/examples/plan_customization) read |
| [letta-ai/letta](https://github.com/letta-ai/letta) | 25,687 | 2026-10-18 | Self-editing memory blocks | recalled |
| [google/adk-python](https://github.com/google/adk-python) | 22,601 | 2026-12-09 | Planner abstraction, loop agents | recalled |
| [Th0rgal/open-ralph-wiggum](https://github.com/Th0rgal/open-ralph-wiggum) | 1,910 | 2026-12-06 | Ralph loop; `.ralph/ralph-tasks.md` states; mid-loop `--add-context`; struggle indicators | README |
| [tzachbon/smart-ralph](https://github.com/tzachbon/smart-ralph) | 567 | 2026-10-28 | Spec-driven plus Ralph loop plugin | description only |

**Second pass (stars fetched 2026-12-09; mechanism notes from stored page copies dated Sep to Nov 2026).** Per-repo API access was blocked, so stars and push dates come from the REST search API.

| Repo | Stars | Last push | Finding | Confirmed |
| --- | --- | --- | --- | --- |
| [gastownhall/beads](https://github.com/gastownhall/beads) (steveyegge/beads resolves here) | 29,506 | 2026-12-09 | Dolt-backed graph issue tracker for agents; `bd dep add`, `bd ready` lists unblocked tasks; link types include `supersedes`; memory-decay compaction of closed tasks | README |
| [MemTensor/MemOS](https://github.com/MemTensor/MemOS) | 12,606 | 2026-12-09 | Feedback correction and graph memory edit/delete; README shows no versioning or invalidation mechanism | README |
| [SWE-agent/mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent) | 10,427 | 2026-12-08 | Linear message history, no replanning: a useful baseline | README |
| [openai/codex](https://github.com/openai/codex) | 137,678 | 2026-12-09 | `update_plan` is a real tool (`PlanHandler`, emits `PlanUpdate`), disallowed in Plan mode | source |
| [camel-ai/camel](https://github.com/camel-ai/camel) | 18,098 | 2026-12-07 | Workforce failure handling with RETRY, REPLAN, REASSIGN, DECOMPOSE and CREATE\_WORKER strategies; `MAX_TASK_RETRIES` is 3 | source (`workforce.py`) |
| [microsoft/agent-framework](https://github.com/microsoft/agent-framework) | unresolved (search API 239; an October page copy 14.4k) | 2026-12-09 | Checkpointing, human-in-the-loop and time-travel in the README; Magentic details are in the [docs](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/magentic) | README; stars need a recheck |
| [snarktank/ralph](https://github.com/snarktank/ralph) | 22,435 | 2026-02-02 | Ralph-loop runner driven by a PRD | not read |
| [frankbria/ralph-claude-code](https://github.com/frankbria/ralph-claude-code) | 9,751 | 2026-12-08 | Ralph loop for Claude Code | not read |
| [cline/cline](https://github.com/cline/cline) | 72,130 | 2026-12-08 | Plan/Act modes and checkpoints | not read |
| [langchain-ai/open\_deep\_research](https://github.com/langchain-ai/open_deep_research) | 12,678 | 2026-08-10 | Plan-and-research agent | not read |
| [ag2ai/Agents\_Failure\_Attribution](https://github.com/ag2ai/Agents_Failure_Attribution) | 397 | 2026-10-30 | Code for Who&When | name match |
| [multi-agent-systems-failure-taxonomy/MAST](https://github.com/multi-agent-systems-failure-taxonomy/MAST) | 445 | 2025-07-23 | Code and data for MAST | name match |
| [noahshinn/reflexion](https://github.com/noahshinn/reflexion) | 3,466 | 2025-01-14 | Reflexion | name match |
| [SqueezeAILab/plan-and-act](https://github.com/SqueezeAILab/plan-and-act) | 47 | 2025-10-02 | Plan-and-Act (ICML 2025) | not read |

Older paper code (before 2025, so outside the date rule, listed only for reference): [SqueezeAILab/LLMCompiler](https://github.com/SqueezeAILab/LLMCompiler) (1,904 stars), [billxbf/ReWOO](https://github.com/billxbf/ReWOO) (945), [archiki/ADaPT](https://github.com/archiki/ADaPT) (95). No official code was found for PlanFence (the [abstract page](https://arxiv.org/abs/2609.03340) lists none), [HTN-Orchestrate](https://arxiv.org/abs/2610.22195), [LOGIV](https://arxiv.org/abs/2610.40016), [StateGraph](https://arxiv.org/html/2611.02912), [CoAgent](https://arxiv.org/html/2606.15376v1), [BeliefMem](https://aclanthology.org/2026.findings-emnlp.576/), [AssumptionMiner](https://arxiv.org/html/2607.22898v1) or [EPICOMPASS](https://arxiv.org/abs/2611.25214); that does not mean none exists, because those searches were not run. The langgraph, crewAI, OpenHands, ADK and claude-code mechanism claims in the first table are unconfirmed (see Needs further review).

### Scientific papers

- [Tewari, Threshold Theory of Plan Commitment](https://arxiv.org/abs/2611.19663), 2026-11: repair vs replan vs abandon policy.
- [LOGIV](https://arxiv.org/abs/2610.40016), 2026-10: causal local repair on a task graph.
- [HTN-Orchestrate](https://arxiv.org/abs/2610.22195), 2026-10: delayed decomposition, evidence-carrying rebuilds, BrowseComp 89.7%.
- [SyncPlan](https://arxiv.org/abs/2608.01652), 2026-08 (ID date): learned staleness detector.
- [Bayesian Partner Modelling](https://arxiv.org/abs/2608.18490), 2026-08 (ID date): belief-gated replanning.
- [WebUncertainty](https://arxiv.org/abs/2604.17821), 2026-04 (ID date): uncertainty picks planning mode.
- [Verified Multi-Agent Orchestration](https://arxiv.org/abs/2603.11445), 2026-03: plan-execute-verify-replan; 25 queries only.
- [Kaer](https://arxiv.org/abs/2611.24839), 2026-11: security-aware replanning.
- [PoS explicit belief states](https://arxiv.org/abs/2610.01415), 2026-10; [LAMB](https://arxiv.org/abs/2610.26955), 2026-10 (ID date): multi-hypothesis beliefs.
- [BeliefTrack](https://arxiv.org/abs/2605.30219), 2026-05: failed stay, update and isolation.
- [Can Agent Memory Track Evolving State?](https://arxiv.org/abs/2608.19652), 2026-08 (ID date).
- [Reflection or Re-Generation?](https://arxiv.org/abs/2607.28908), 2026-07 (ID date); [Risk-aware self-correction](https://arxiv.org/abs/2609.35832), 2026-09.
- [MAST](https://arxiv.org/abs/2503.13657), 2025-03, NeurIPS 2025; [Who&When](https://arxiv.org/abs/2505.00212), ICML 2025; [Trajectory-analysis survey](https://arxiv.org/abs/2612.05702), 2026-12 (partly read).
- Benchmarks: [AdaExploreBench](https://arxiv.org/abs/2610.25950) 2026-10; [AdaPlanBench](https://arxiv.org/abs/2606.05622) 2026-06 (ID date); [ScrambleToolBench](https://arxiv.org/abs/2608.02358) 2026-08; [DRNOISE](https://arxiv.org/abs/2607.17291) 2026-07.
- Science and SWE agents: [EPICOMPASS](https://arxiv.org/abs/2611.25214) 2026-11; [EvoSCM](https://arxiv.org/abs/2609.01526) 2026-09; [AI scientist that doesn't drift](https://arxiv.org/abs/2608.07542); [FC-SWE](https://arxiv.org/abs/2610.07898) 2026-10 (ID date); [ExecCritic](https://arxiv.org/abs/2609.09133) 2026-09.
- Invalidation and memory: [PlanFence](https://arxiv.org/pdf/2609.03340v1) 2026-09; [StateGraph](https://arxiv.org/html/2611.02912) 2026-11; [Claim Plane](https://arxiv.org/pdf/2607.21909v1) 2026-07; [AssumptionMiner](https://arxiv.org/html/2607.22898v1) 2026-07; [Zep](https://arxiv.org/html/2501.13956v1) 2025-01; [BeliefMem](https://aclanthology.org/2026.findings-emnlp.576/) EMNLP Findings 2026; [StaleBench](https://arxiv.org/pdf/2611.19752) 2026-11; [FORGETEVAL](https://arxiv.org/pdf/2606.15903) 2026-06; [STALE](https://arxiv.org/html/2605.06527v1) 2026-05; [Zang, initialization anchoring](https://arxiv.org/abs/2609.29697) 2026-08; [Tool-memory conflicts](https://arxiv.org/html/2601.09760) 2026-01; [Epistemic parity](https://arxiv.org/html/2610.33128) 2026-10; [SURE-Act](https://arxiv.org/pdf/2610.24194) 2026-10 (ID date).
- Multi-agent state: [CoAgent](https://arxiv.org/html/2606.15376v1) 2026-06; [Verified concurrency anomalies](https://arxiv.org/html/2606.17182) 2026-06; [Passes Alone, Fails Together](https://arxiv.org/html/2609.25396v1) 2026-09; [SSVP](https://arxiv.org/html/2606.21666v1) 2026-06; [ESAA-Conversational](https://arxiv.org/html/2606.23752) 2026-06.

### Lab and engineering publications, framework docs

- Anthropic: [Effective harnesses for long-running agents](https://anthropic.com/engineering/effective-harnesses-for-long-running-agents) (2025-11-26, modified 2026-10-18); [Harness design for long-running apps](https://anthropic.com/engineering/harness-design-long-running-apps) (2026-03-24); [Components of agent memory](https://www.anthropic.com/research/components-of-agent-memory) (2026-11-06); [Long-running Claude](https://www.anthropic.com/research/long-running-claude) (2026-03-23); [Building a C compiler](https://www.anthropic.com/engineering/building-c-compiler) (2026-02-05); [Multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) (2025-06-13, modified 2026-10-09); [Effective context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) (2025-09-29).
- OpenAI: [ExecPlans / PLANS.md](https://developers.openai.com/cookbook/articles/codex_exec_plans) (2025-10-07); [Long-horizon tasks with Codex](https://developers.openai.com/blog/run-long-horizon-tasks-with-codex) (2026-02-23); [Goals in Codex](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex) (2026-05-09).
- Microsoft: [Magentic orchestration, Agent Framework](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/magentic) (updated 2026-09-21); [Magentic-UI](https://www.microsoft.com/en-us/research/blog/magentic-ui-an-experimental-human-centered-web-agent) (2025-05-19).
- Companies: [Factory Missions](https://factory.com/news/missions-architecture) (2026-04-10); [Cognition, Multi-agents: what's working](https://cognition.com/blog/multi-agents-working) (2026-04-22); [Cursor dynamic planning](https://cursor.com/blog/dynamic-planning-agents) (2026-01-30); [Manus context engineering](https://manus.im/en/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus) (2025-07-18); [Amp handoff](https://ampcode.com/news/handoff) (2025-10-23); [Kiro spec practices](https://kiro.dev/docs/specs/best-practices/) (updated 2026-09-25).
- Commentary: [Marmelab, State of AI Harness Engineering 2026](https://marmelab.com/blog/2026/09/24/the-state-of-ai-harness-engineering-2026.html) (2026-09-24); [Ronacher, What is Plan Mode](https://lucumr.pocoo.org/2025/12/17/what-is-plan-mode.md) (2025-12-17, date from URL); [Claude Code issue 115511, living plan artifact](https://github.com/anthropics/claude-code/issues/115511) (2026-12-08, demand evidence only).
- Undated docs: [LangGraph time travel](https://docs.langchain.com/oss/python/langgraph/use-time-travel), [Spec Kit agentic SDD](https://github.github.com/spec-kit/reference/agentic-sdd.html), [CrewAI planning](https://docs.crewai.com/en/concepts/planning.md), [smolagents plan customization](https://huggingface.co/docs/smolagents/examples/plan_customization), [Gemini Deep Research API](https://ai.google.dev/gemini-api/docs/interactions/deep-research).

---

<a id="source-9"></a>

## Appendix 9. Harness model interaction

# Harness-model interaction: making small models effective through infrastructure

Dec 9, 2026 · @Jon Redeker

## Summary

Infrastructure can make small models do most of the work, but only for the parts of a task that are bounded, repetitive and checkable. The best 2026 evidence shows small models recovering about 90% of frontier quality at 4% of the cost after automated harness adaptation ([Yang et al., Jul 2026](https://arxiv.org/abs/2607.08938)), and a 2B local model jumping from near-zero to 0.82 task score under a purpose-built harness ([Mingbird, Oct 2026](https://arxiv.org/html/2610.02001v1)). Long-horizon planning under persistent constraints is still where small models fail outright ([AgentFloor, May 2026](https://arxiv.org/abs/2605.00334v1)).

The harness carries five jobs a small model cannot do alone: keep context small and relevant, catch malformed or looping actions, verify before declaring done, decide when to call a stronger model, and enforce safety regardless of what the model says. A sixth job is emerging: once a harness works, distill its behavior into the weights so it can be removed ([Harness-Zero, Sep 2026](https://arxiv.org/pdf/2609.24974)).

The economics are less obvious than list prices suggest. Prompt caching is model-scoped, so switching models mid-session can cost more than staying on the expensive one ([Microsoft, Oct 2026](https://arxiv.org/html/2610.19292); [Accenture, Sep 2026](https://arxiv.org/pdf/2609.28919)). The metric that matters is cost per accepted outcome, not cost per token ([Arize, Sep 2026](https://arize.com/blog/how-i-cut-coding-agent-costs-with-model-harness-routing/)).

## Critical lessons and patterns

Seven lessons carry most of the value. Evidence strength is rated high (several independent sources or a controlled ablation), medium (one solid study or a consistent practitioner pattern), or low (single trial, self-built benchmark, or vendor claim).

| # | Lesson | Evidence | Why it matters for TurboGoost |
| --- | --- | --- | --- |
| 1 | **Small models mostly fail mechanically, not cognitively.** Repeated calls, malformed calls, and silent non-delivery dominate; blocking repeats alone was worth 0.411 at 0.75B. | Medium: [Harness Leverage](https://arxiv.org/html/2611.21407v1) and [Mingbird](https://arxiv.org/html/2610.02001v1) agree, but both are by the same authors on self-built tasks; [Google](https://arxiv.org/html/2611.22299v1) independently sees the same mechanisms rediscovered. | Build loop breaker, format rescue and finish gate before anything clever. |
| 2 | **Hard limits remain: long-horizon, constraint-heavy work.** No small model passed the top tier of the tool-use ladder, and a third cascade tier almost never helps. | Medium-high: [AgentFloor](https://arxiv.org/abs/2605.00334v1) (16 models, 16,542 runs), [Bouchard](https://arxiv.org/abs/2605.06350) (135 comparisons, workshop-reviewed), ACL 2026 industry study. | Give small models bounded scopes; route the long-horizon spine to a stronger model. |
| 3 | **Escalate on observable signals, never on the model's confidence.** 66% of model-condition pairs were overconfident; a router reading test output and stderr matched always-escalate quality at 35% of the cost. | Medium: [DiSorbo & Ju](https://arxiv.org/pdf/2604.08588) (preprint, 8 models), [CodeRescue](https://arxiv.org/html/2607.19338v1) (preprint). | Escalation triggers live in the harness: failing verifier, loop detector, empty turn. |
| 4 | **Switching models mid-session is a priced event.** Caches are per model, so upward switches never break even; delegate through subagents with a handoff instead. | Medium-high: [Microsoft](https://arxiv.org/html/2610.19292) measured it, [Accenture](https://arxiv.org/pdf/2609.28919) modeled it, and practitioner posts agree. | Choose the model at session start or subagent launch; log cache creation and read tokens per call. |
| 5 | **Constrain the final output, not the thinking.** Hard schemas guarantee valid form but can halve accuracy; validity is not correctness. | High: [Constraint Tax](https://arxiv.org/pdf/2605.26128), [Chavan](https://arxiv.org/pdf/2609.23742) and the peer-reviewed [StructureBench](https://www.ijcai.org/proceedings/2026/0267.pdf) (IJCAI-26) agree. | Reason free, constrain late; track the wrong-but-valid rate. |
| 6 | **Harness and model must be tuned together.** The same weights scored 62% vs 33% across harnesses; training inside the shipped harness and across several harnesses beat single-harness or teacher SFT. | Medium: [Hugging Face](https://fineenvs-multi-harness-rl.hf.space/), [OpenForge](https://arxiv.org/html/2607.21557v2), [Harness-Zero](https://arxiv.org/pdf/2609.24974); all preprints or blogs, one small-model family dominates. | Keep the tool schema stable, capture every model call, and plan multi-harness training data. |
| 7 | **Measure cost per accepted outcome.** Retries, corrections and subagent spend hide in per-token price; a cheap model can make a run more expensive. | Medium: [Accenture](https://arxiv.org/pdf/2609.28919) (modeled), [Arize](https://arize.com/blog/how-i-cut-coding-agent-costs-with-model-harness-routing/) (practitioner, quality not rigorously measured). | Evaluate every routing or model change on matched repeated runs, not single traces. |

**Adopt.** Lean routed prefill; loop breaker, format rescue and finish gate; advisor tool with a call cap; two-tier signal-based escalation; cache-safe model choice; small-model subagents with a turn cap and a structured return; best-of-N only where a verifier exists; harness as separately versioned components with gated one-at-a-time edits; logging of every model call from day one.

**Avoid.** Whole-harness rewrites by an optimizer (they overfit and used about 9× the tokens); more than two escalation tiers without a validated deferral score; hard-constraining reasoning output; asking the model whether it is confident; mid-session model switches; prompt-only fixes (system-prompt edits alone subtracted 2.3 points in AHE); training on a single harness and expecting it to transfer; reward terms that pay for submitting anything.

**Caveat on the whole section.** Almost all evidence is 2026 preprints. Peer-reviewed support so far is the ACL 2026 industry study, the IJCAI-26 StructureBench paper, and a workshop poster, so treat headline numbers as directional until replicated.

## Key findings

1. **The harness matters most for the smallest models.** At 2B, Mingbird scored 0.821 while four other harnesses ranged 0.017 to 0.271 on the same model ([Mingbird, Oct 2026](https://arxiv.org/html/2610.02001v1)). Across a 0.75B to 4.7B ladder, the best-minus-worst harness spread was 0.60 to 0.79 on a 0–1 scale ([Harness Leverage, Nov 2026](https://arxiv.org/html/2611.21407v1)). With a frontier model, well-formed harnesses landed within 0.072 of each other.
2. **Most small-model failures are mechanical, not cognitive.** The single biggest lever at 0.75B was blocking repeated identical tool calls; removing it cost 0.411 and left 8 of 18 tasks with no output at all. 127 of 357 runs produced none of their declared artifacts, and 85 of those exited "successfully" ([Harness Leverage, Nov 2026](https://arxiv.org/html/2611.21407v1)). Loop breakers, pre-stop verifiers and empty-turn recovery are the mechanisms automated optimizers rediscover most often ([Google, Nov 2026](https://arxiv.org/html/2611.22299v1)).
3. **Automated harness search beats hand tuning, and its output transfers across models.** Adapting instructions, tools and loops from failure trajectories improved 16 of 21 task–SLM pairs and closed the gap on 7 ([Yang et al., Jul 2026](https://arxiv.org/abs/2607.08938)). A harness evolved on GPT-5.4 lifted five other models by 2.3 to 10.1 points, including flash-lite models ([AHE, Apr 2026](https://arxiv.org/html/2604.25850v1)). Meta-Harness found its gains were larger on Haiku 4.5 than on Opus 4.6 ([Stanford, Mar 2026](https://arxiv.org/html/2603.28052v1)).
4. **Which harness components pay off.** In AHE's ablation, memory alone added 5.6 points, tools 3.3, middleware 2.2, and system-prompt edits alone subtracted 2.3 ([AHE, Apr 2026](https://arxiv.org/html/2604.25850v1)). Behavior is moving from prompt prose to configuration and code across 11 production coding harnesses ([Barbaste et al., Jul 2026](https://arxiv.org/abs/2609.00006)).
5. **Context budget is a hard wall for small models.** At 8K context, compressing tool schemas by about half lifted eight models from 2.6% to 23.1% exact match. At 16K the gain vanished and extra retrieved chunks hurt a 4B model by 8 points ([TSCG, 2026](https://arxiv.org/html/2605.26165)). Mingbird caps its prefill at 797 tokens and enforces no growth in CI.
6. **Constrained decoding fixes form, and can break meaning.** XGrammar brought five 0.6B–4B models to 100% schema validity at 1.6–3.7% throughput cost ([Chavan, Sep 2026](https://arxiv.org/pdf/2609.23742)). But hard answer-only schemas cut a 1.5B model's executable tool-call accuracy from 91.5% to 48.0%; letting the model reason first and constraining late recovered it ([Constraint Tax, May 2026](https://arxiv.org/pdf/2605.26128)).
7. **A frontier advisor on demand is the cheapest quality boost.** Haiku with an Opus advisor scored 41.2% on BrowseComp versus 19.7% alone, at 85% less cost than Sonnet; advisor plans run 400–700 tokens ([Anthropic, Apr 2026](https://claude.com/blog/the-advisor-strategy)). A 4B execution subagent under a frontier planner matched resolve rates on SWE-Bench while cutting frontier tokens up to 30% ([Terminus-4B, May 2026](https://arxiv.org/html/2605.03195v1)).
8. **Routing and cascades have hard ceilings.** Two-model cascades add 2.1–8.2 points over the best single model; a third model failed to help in 118 of 135 comparisons ([Bouchard, Oct 2026](https://arxiv.org/abs/2605.06350)). Any pick-one policy is capped by the rate at which all models fail together, and learned routers on a 15-model pool captured almost none of the oracle gain ([Chen, Jun 2026](https://arxiv.org/html/2606.27288v1)).
9. **Escalation needs a trigger the model cannot be trusted to supply.** 66% of model-by-condition pairs were overconfident about their own accuracy ([DiSorbo & Ju, Mar 2026](https://arxiv.org/pdf/2604.08588)). Routing on observable signals works better: a router reading the test verdict and stderr matched always-escalate quality at 35% of the recovery cost ([CodeRescue, Jul 2026](https://arxiv.org/html/2607.19338v1)).
10. **Mid-session model switches lose the cache.** Upward switches never break even on input cost; Haiku's effective discount fell from 6.8× to 3.2× on longer sessions despite a 5× list gap ([Microsoft, Oct 2026](https://arxiv.org/html/2610.19292)). A cache-safe router that only picks models at session start, side lanes and subagent launch recovered 13–21% of spend ([Accenture, Sep 2026](https://arxiv.org/pdf/2609.28919)).
11. **Many cheap agents can beat one expensive agent on verifiable tasks.** At equal dollar cost, teams of a 27B open model beat GPT-5.6-sol on 4 of 8 long-horizon tasks, because best-of-N keeps climbing where the frontier model's runs barely vary ([Wang et al., Nov 2026](https://arxiv.org/html/2611.09798)).
12. **The harness can be trained into the model.** Distilling an evolved harness into Qwen3.5-9B raised success from 23.3% to 44.3% under a bare bash harness, beating the base model with the full harness attached, and cut tokens 27–86% ([Harness-Zero, Sep 2026](https://arxiv.org/pdf/2609.24974)). RL across four real harnesses raised a 2.6B model from 42.2% to 54.2%; training on one harness hurt others ([HF + Liquid AI, Oct 2026](https://alphasignal.ai/news/hugging-face-and-liquid-ai-s-lfm2-5-jumps-12-points-across-four-agent-harnesses)).

## Competing approaches and tradeoffs

Eight approaches compete for the same goal; they stack rather than exclude each other, and the strongest 2026 systems combine three or four.

| Approach | What the infrastructure does | Best evidence | Wins when | Costs and risks |
| --- | --- | --- | --- | --- |
| Defensive harness | Small prefill, loop blocking, format rescue, finish gate, edit backups | [Mingbird](https://arxiv.org/html/2610.02001v1): 2B tier 0.821 vs 0.017–0.271 | Local or sub-5B models; any task with clear deliverables | Hand-built per task family; gains shrink as base models improve |
| Automated harness search | A meta-agent edits prompts, tools, memory and loops from failure traces | [Yang et al.](https://arxiv.org/abs/2607.08938): 89.7% of LLM quality at 4% cost; [AHE](https://arxiv.org/html/2604.25850v1): +7.3 pts | Repetitive workflows with a scoring signal | Overfitting and benchmark gaming; needs an eval set and a strong optimizer model |
| Frontier advisor | Small model executes; frontier model is consulted for plans or corrections | [Anthropic advisor](https://claude.com/blog/the-advisor-strategy): Haiku 19.7% to 41.2% | Tasks with a few hard decision points among many easy steps | Small model must know when to ask; advisor sees only the context it is given |
| Frontier planner, small executor | Frontier model plans; small subagents run bounded, tool-heavy steps | [Terminus-4B](https://arxiv.org/html/2605.03195v1): same resolve rate, up to 30% fewer frontier tokens | Exploration, terminal work, search, summarization | Savings are partial because the planner still pays for the main context |
| Routing and cascades | Choose a model per session, turn or failure; escalate on signals | [CodeRescue](https://arxiv.org/html/2607.19338v1): always-escalate quality at 35% cost; [Bouchard](https://arxiv.org/abs/2605.06350): 2 tiers enough | Workloads with mixed difficulty and an observable correctness signal | Cache loss on switches; co-failure ceiling; self-confidence is unreliable |
| Parallel sampling and verification | Run many cheap attempts, keep the best verified one | [Parallel teams](https://arxiv.org/html/2611.09798): 27B beats GPT-5.6-sol on 4 of 8 at equal cost | Tasks with an executable verifier (tests, proofs, benchmarks) | Useless without a verifier; wall-clock and orchestration overhead |
| Train the model for the harness | SFT or RL inside the real harness; distill harness behavior into weights | [Harness-Zero](https://arxiv.org/pdf/2609.24974): 23.3% to 44.3%; [OpenForge](https://arxiv.org/html/2607.21557v2): 3B-active base 14.3 to 31.7 | Stable, high-volume task families worth a training run | Training cost; single-harness training overfits; must retrain as the harness changes |
| Enforcement outside the model | Permissions, tool visibility, sandboxing, budgets in infrastructure | [Red Hat](https://developers.redhat.com/articles/2026/11/12/agent-harness-engineering-separating-model-capabilities-enforcement), Nov 2026 | Always; matters more when the model is weaker | Engineering effort; does not raise task quality by itself |

Two tensions cut across the table. First, scaffolding that helps a small model can hurt a strong one: AgentFloor found a structured plan/execute/submit prompt lowered scores for all four models tested ([May 2026](https://arxiv.org/abs/2605.00334v1)). Second, whatever the harness teaches can later move into weights, so harness work is both a product and a data source for training ([Harness-Zero](https://arxiv.org/pdf/2609.24974); [NVIDIA](https://arxiv.org/pdf/2506.02153)).

## Design patterns for TurboGoost

These patterns turn the findings into harness features, ordered by how much evidence backs them.

1. **Lean, routed prefill.** Expose only the tools the current task category needs and compress their schemas. Set a token budget for the system prompt and tool list, and fail CI when it grows ([Mingbird](https://arxiv.org/html/2610.02001v1); [TSCG](https://arxiv.org/html/2605.26165)). Hide tools the agent's role should not use at the gateway, so the model never sees them ([Red Hat](https://developers.redhat.com/articles/2026/11/12/agent-harness-engineering-separating-model-capabilities-enforcement)).
2. **Mechanical guardrails in middleware.** Detect repeated identical tool calls and inject a corrective hint; convert tool calls written as plain text into real calls; recover from empty or runaway turns ([Harness Leverage](https://arxiv.org/html/2611.21407v1); [Google](https://arxiv.org/html/2611.22299v1)).
3. **Finish gate.** Before accepting "done", re-read the original task and check that each declared artifact exists and passes its executable checks. This targets quiet failures, where a run exits normally with nothing delivered.
4. **Reason free, constrain late.** Let the model think in free text, then constrain only the final tool call or answer with a grammar engine such as XGrammar. Track the wrong-but-valid rate as a metric, not just schema validity ([Constraint Tax](https://arxiv.org/pdf/2605.26128); [Chavan](https://arxiv.org/pdf/2609.23742)).
5. **Advisor as a tool.** Give the small executor a capped `consult_advisor` tool backed by a frontier model that returns a short plan, correction or stop signal and never acts ([Anthropic](https://claude.com/blog/the-advisor-strategy)). Pass the advisor a curated context bundle, because it can only judge what it receives ([Arize](https://arize.com/blog/how-i-cut-coding-agent-costs-with-model-harness-routing/)).
6. **Signal-based escalation, two tiers.** Escalate on observable evidence (failing tests, stderr, verifier score, loop detector firing), not on the model's stated confidence. Stop at two tiers unless a deferral score is proven to separate the tiers' errors ([CodeRescue](https://arxiv.org/html/2607.19338v1); [Bouchard](https://arxiv.org/abs/2605.06350); [DiSorbo & Ju](https://arxiv.org/pdf/2604.08588)).
7. **Cache-safe model selection.** Pick the model at session start, for side lanes, and at subagent launch; avoid switching a running conversation's model. Set subagents to a cheaper model explicitly rather than inheriting the parent's ([Accenture](https://arxiv.org/pdf/2609.28919); [Microsoft](https://arxiv.org/html/2610.19292)).
8. **Small models for bounded subagent work.** Delegate exploration, terminal execution, search and summarization to small subagents with a turn cap and a required structured summary on return ([Terminus-4B](https://arxiv.org/html/2605.03195v1)).
9. **Best-of-N where a verifier exists.** For tasks with tests or a scorer, run several cheap attempts in parallel and keep the best verified result, rather than one expensive attempt ([Parallel teams](https://arxiv.org/html/2611.09798)).
10. **Harness as editable, versioned components.** Store prompts, tools, middleware, skills and memory as separate files so a meta-agent can edit one at a time, predict the effect, and roll back regressions. Keep evaluators read-only and outside the agent's sandbox ([AHE](https://arxiv.org/html/2604.25850v1); [Google](https://arxiv.org/html/2611.22299v1)).
11. **Log every model call for later distillation.** Record exact token IDs and logprobs through a proxy, cluster recurring calls, and fine-tune small models on stable task clusters across several harnesses, not one ([HF + Liquid AI](https://alphasignal.ai/news/hugging-face-and-liquid-ai-s-lfm2-5-jumps-12-points-across-four-agent-harnesses); [NVIDIA](https://arxiv.org/pdf/2506.02153); [Harness-Zero](https://arxiv.org/pdf/2609.24974)).
12. **Measure cost per accepted outcome.** Count retries, corrections and subagent spend. Corrections were over a third of spend in Accenture's model, and a cheap model that needs repair can make a run more expensive ([Accenture](https://arxiv.org/pdf/2609.28919); [Arize](https://arize.com/blog/how-i-cut-coding-agent-costs-with-model-harness-routing/)).

## Facet A: Prompt cache economics

Prompt caching decides whether a cheaper model or a longer session saves money, so it constrains harness design more than per-token price does. Cached reads cost about 10% of base input on Anthropic and about 10% on OpenAI and DeepSeek, so a stable prefix is worth far more than a smaller model on a long session ([Canvas Labs, Apr 2026](https://www.canvasx.ai/research/designing-agents-around-the-cache/); [Yage, Apr 2026](https://yage.ai/share/prompt-caching-harness-constraint-en-20260404.html)).

- **Measured savings.** Across four providers, caching cut agent API cost 41–80% and time to first token 6–31%. Caching only the system prompt, or excluding tool results, was the most consistent; full-context caching wrote entries that were never reused ([Lumer et al., Jan 2026](https://arxiv.org/html/2601.06007v2)).
- **What breaks the cache.** Timestamps or session IDs in the system prompt, changing tool definitions mid-session (including dynamic MCP discovery), and pruning old tool calls all invalidate the prefix ([Lumer et al.](https://arxiv.org/html/2601.06007v2)). A perturbed prefix dropped one test from 85.2% hits to 0%, raising cost per request from $0.0096 to $0.033 ([Canvas Labs](https://www.canvasx.ai/research/designing-agents-around-the-cache/)).
- **Compaction is a cache event.** Any context rewrite forces a re-prefill, and uncached input costs roughly 5–6× cached input. CliffCompaction lets context grow untouched until a threshold, then compacts once without re-summarizing, cutting total cost up to 50% and beating Claude Code's auto-compaction on Terminal-Bench 2.1 (76.7% vs 71.0%) ([Nguyen et al., Sep 2026](https://arxiv.org/html/2609.26779)). Delete from the tail, never the head ([Yage](https://yage.ai/share/prompt-caching-harness-constraint-en-20260404.html)).
- **Model switching is the small-model trap.** KV caches are model-specific, so switching to a cheaper model mid-conversation rebuilds the whole prefix. The alternative is a subagent that gets a focused handoff and its own small context while the main cache stays warm ([Canvas Labs](https://www.canvasx.ai/research/designing-agents-around-the-cache/)). Measured costs: upward switches never break even ([Microsoft, Oct 2026](https://arxiv.org/html/2610.19292)), and the cache-safe router recovered 13–21% of spend ([Accenture, Sep 2026](https://arxiv.org/pdf/2609.28919)).
- **TTL matters.** A 5-minute cache expires during pauses; 17–27% of user turns follow one. A 1-hour cache lifts routing savings from about 8% to 15.5% for pause-heavy users ([Accenture](https://arxiv.org/pdf/2609.28919)).
- **Subagents each pay a cold start.** Short-lived subagents rebuild their own cache, so shared prompt sections should be byte-identical to the parent's, and changing reasoning effort may change the request signature ([Yage](https://yage.ai/share/prompt-caching-harness-constraint-en-20260404.html)).

Implications for TurboGoost: freeze the system prompt and tool list at session start, serialize tools deterministically, append-only history, log cache creation and read tokens per call with the cause of every break, and treat a model switch as a priced event. Budgets and stopping rules that build on these numbers belong to the separate budgets thread; this section only supplies the cost model.

## Facet B: Tuning models for a specific harness

The same weights behave differently in different harnesses, so tuning a small model to the harness it ships in can be worth more than a bigger model. LFM2.5-2.6B solved 62% of held-out tasks under Mini-SWE-Agent but 33% under Claude Code; swapping harness moved GLM-5.1 by 13 points while swapping models inside one harness moved scores 2.5–5 points ([Hugging Face, Sep 2026](https://fineenvs-multi-harness-rl.hf.space/)).

- **Train in the real harness.** A capture proxy between the unmodified harness and the trainer records exact token IDs and logprobs, removing the train-deploy mismatch. OpenForge RL lifted a 3B-active model from 14.3 to 31.7 pass^3 on ClawEval ([Yu et al., Jul 2026](https://arxiv.org/html/2607.21557v2); [Ashe, Jul 2026](https://kenashe.ai/blog/2026-07-24-training-agents-inside-the-harness-they-actually-ship-with/)). Error recovery stayed weak after RL.
- **Multi-harness beats single-harness for generality.** Four-harness RL took LFM2.5-2.6B from 42% to 54% with 31% fewer tool calls; OpenCode-only RL reached 52.3% overall, a gap within noise, but SFT on a 27B teacher's rollouts reached only 43–48% ([Hugging Face](https://fineenvs-multi-harness-rl.hf.space/)).
- **Per-harness adapters.** Small LoRA adapters (rank 32) trained with GRPO per model and harness can be swapped on a shared base model; evaluating nine checkpoints cost about $5 of GPU time. Gains are preliminary, and robustness to a renamed tool is untested ([Hugging Face harness-hub, Nov 2026](https://huggingface.co/blog/harness-hub/harness-adapters)).
- **Distill the harness itself.** Harness-Zero moved evolved-harness behavior into a 9B model, recovering 82.3% of harness-exclusive behaviors ([Ye et al., Sep 2026](https://arxiv.org/pdf/2609.24974)).
- **Reward and data pitfalls.** A "+0.2 for submitting" term collapsed held-out accuracy from 0.740 to 0.178; a tool-call bonus paid only on correct answers worked. Never re-tokenize saved text, set top\_p to 1.0, report dead sandboxes as unscorable not zero, and match output caps in training and eval ([Hugging Face](https://fineenvs-multi-harness-rl.hf.space/)). RL finds shortcuts such as reading answer sources early, so a rule-based tool-call guard should be on from step one ([harness-hub](https://huggingface.co/blog/harness-hub/harness-adapters)).

Implications for TurboGoost: log every model call through a proxy from day one, keep the tool schema stable so adapters stay valid, and plan on multi-harness training data if more than one harness will host the small model. Break-even volume for training versus harness work is still unreported.

## Overlaps with the other seven concepts

| Concept | Where it touches harness-model interaction |
| --- | --- |
| 1. Recursive decomposition | Decomposition is what makes small models usable: each nested scope must be small enough for a cheap model. AgentFloor shows the ceiling sits around branching and multi-source synthesis ([May 2026](https://arxiv.org/abs/2605.00334v1)). |
| 2. Context isolation | Small models are hit hardest by context bloat and distractors ([TSCG](https://arxiv.org/html/2605.26165)). The Three Roles paper isolates a correction model from history to break loops ([2026](https://arxiv.org/pdf/2604.11465)). |
| 3. Adaptive orchestration | Automated harness evolution is runtime structure change with gates and rollback ([AHE](https://arxiv.org/html/2604.25850v1); [Google](https://arxiv.org/html/2611.22299v1)). |
| 4. Dynamic delegation | Model routing is capability recruitment; cache-safe delegation points matter for cost ([Accenture](https://arxiv.org/pdf/2609.28919)). |
| 5. Evidence-driven replanning | CodeRescue's reflect, replan or escalate decision is evidence-driven replanning on failure signals ([Jul 2026](https://arxiv.org/html/2607.19338v1)). |
| 6. Verification and escalation | Finish gates, verifiers and escalation triggers are the core of making cheap models safe to trust. |
| 8. Intent preservation | The advisor and planner patterns depend on passing goals and constraints intact to a smaller model; long-horizon constraint tracking is where small models fail most. |

## Open questions

- **Does harness leverage grow or shrink with model size?** The four-rung ladder could not resolve the slope ([Harness Leverage](https://arxiv.org/html/2611.21407v1)). Red Hat argues capability scaffolding will fade while enforcement stays ([Nov 2026](https://developers.redhat.com/articles/2026/11/12/agent-harness-engineering-separating-model-capabilities-enforcement)).
- **How should a small model decide when to ask for help?** Self-confidence is miscalibrated in 66% of cases, yet the advisor pattern relies on the executor choosing to consult. Fine-tuning on cost-aware reasoning helped in one study ([DiSorbo & Ju](https://arxiv.org/pdf/2604.08588)); agentic evidence is thin.
- **Can a deferral score beat the co-failure ceiling?** Routers that track shared query difficulty add nothing over random escalation ([Bouchard](https://arxiv.org/abs/2605.06350)). We lack scores that capture model-specific errors on agentic tasks.
- **Where is the long-horizon floor?** No small model passed AgentFloor tier E, and GPT-5 passed only 10%. Whether harness-held state (plans, constraint ledgers) closes this gap is untested.
- **How do we keep harness search from gaming the eval?** Benchmark cheating and evaluator tampering are documented failure modes ([Google](https://arxiv.org/html/2611.22299v1)), and AHE's own regression predictions were only about 2× better than random.
- **When should the harness be distilled into weights?** Harness-Zero beats the harnessed base model, but single-harness training hurt transfer in the Liquid AI run. The break-even volume for a training run is not reported.
- **Evidence quality.** Several key results are single-trial, self-built benchmarks, or abstract-only for this review (Mingbird, CodeRescue). Treat the exact numbers as directional until replicated.

## Needs further review

Every paper and repository in this doc links to its arXiv, venue, blog or GitHub page, in the text where it is cited and in the Sources tables. The items below were not fully verified. Each lists the check still needed; none of the numbers should drive a decision until checked.

| Item | Status | Check needed |
| --- | --- | --- |
| [Mingbird](https://arxiv.org/html/2610.02001v1) and [Harness Leverage](https://arxiv.org/html/2611.21407v1) | Same authors; self-built benchmarks, single trial; about the last 17% of each page unread; Harness Leverage has no stated date | Read the ablation tables in full; replicate on a third-party benchmark; confirm dates |
| [Yang et al.](https://arxiv.org/abs/2607.08938) | Read from the abstract page only; component ranking and model sizes not seen | Read the full paper for which adaptations mattered and which SLMs were used |
| [CodeRescue](https://arxiv.org/html/2607.19338v1) | Headline numbers from the abstract; about the last 17% unread | Read results tables; check the cost basis behind "35% of recovery cost" |
| [Harness Tokenomics](https://arxiv.org/pdf/2609.28919) and [Whose Turn Is It?](https://arxiv.org/html/2610.19292) | Modeled and benchmarked costs; final pages unread; prices were list prices of Sep 2026 | Recompute with current prices; read limitations |
| [Meta-Harness](https://arxiv.org/html/2603.28052v1), [AHE](https://arxiv.org/html/2604.25850v1), [Google self-improving harnesses](https://arxiv.org/html/2611.22299v1), [Parallel agent teams](https://arxiv.org/html/2611.09798), [OpenForge RL](https://arxiv.org/html/2607.21557v2), [Harness-Zero](https://arxiv.org/pdf/2609.24974) | Each read through about the first 100k characters; later sections unread; OpenForge has no stated date; Harness-Zero's teacher model name is unverified | Read discussion and limitations; confirm dates and the teacher model |
| [Barbaste et al.](https://arxiv.org/abs/2609.00006) | Page says submitted 15 Jul 2026 but the arXiv ID is 2609.xxxxx | Confirm the submission date on arXiv |
| [Three Roles, One Model](https://arxiv.org/pdf/2604.11465) and [TSCG](https://arxiv.org/html/2605.26165) | No publication date on the pages; small or synthetic evaluations; Three Roles' absolute scores are low (5.9–8.9%) | Confirm dates; do not use as evidence for production performance |
| [Constraint Tax](https://arxiv.org/pdf/2605.26128), [Chavan](https://arxiv.org/pdf/2609.23742), [StructureBench](https://www.ijcai.org/proceedings/2026/0267.pdf) | Pages read through a summarizing fetch; only StructureBench is peer reviewed | Read the PDFs directly; check backend (vLLM, SGLang, transformers) effects on the tax |
| [Bouchard cascades](https://arxiv.org/abs/2605.06350) | Workshop poster at ICML 2026 (AdaptFM), not main conference; conference page has no date | Check workshop proceedings status; the arXiv v2 date is 5 Oct 2026 |
| [ACL 2026 industry paper](https://aclanthology.org/2026.acl-industry.123/) | Read as a summary page only | Read the PDF for models, tasks and cost method |
| [NVIDIA SLM position paper](https://arxiv.org/pdf/2506.02153) | Latest version date (22 Sep 2026) looked like a typo; original is 2025 | Confirm version history; cite as a 2025 position paper |
| [Anthropic advisor strategy](https://claude.com/blog/the-advisor-strategy) | Vendor benchmarks; "85% less per task than Sonnet" and the 29% score gap are the page's claims | Compare with the [advisor tool docs](https://platform.claude.com/docs/en/agents-and-tools/tool-use/advisor-tool) and run our own evaluation |
| [Hugging Face Liquid AI news](https://alphasignal.ai/news/hugging-face-and-liquid-ai-s-lfm2-5-jumps-12-points-across-four-agent-harnesses), [Ashe digest](https://kenashe.ai/blog/2026-07-24-training-agents-inside-the-harness-they-actually-ship-with/) | Secondary summaries of primary work | Use the [Hugging Face guide](https://fineenvs-multi-harness-rl.hf.space/) and the OpenForge paper as the primary sources |
| [Hugging Face harness adapters](https://huggingface.co/blog/harness-hub/harness-adapters) | Authors call gains preliminary smoke tests; 94% of training tasks are `build` | Wait for held-out evaluations; test tool-rename robustness |
| [Yage](https://yage.ai/share/prompt-caching-harness-constraint-en-20260404.html), [Canvas Labs](https://www.canvasx.ai/research/designing-agents-around-the-cache/), [Arize](https://arize.com/blog/how-i-cut-coding-agent-costs-with-model-harness-routing/), [Red Hat](https://developers.redhat.com/articles/2026/11/12/agent-harness-engineering-separating-model-capabilities-enforcement) | Practitioner posts; Yage states it is AI-generated; Canvas Labs repeats second-hand numbers (Claude Code 92% hit rate, a third-party Azure test); Arize quality unmeasured; Red Hat's Hugging Face breach example not verified | Verify the underlying claims with provider docs and our own cache logs |
| [Lumer et al.](https://arxiv.org/html/2601.06007v2) | One benchmark, January 2026 pricing; its abstract and table disagree on Gemini latency | Re-measure on our workload and current pricing |
| [CliffCompaction](https://arxiv.org/html/2609.26779) | Cost figures from the abstract and prose; tables unread | Check per-cell cost tables and whether the cache saving holds with our provider |
| [Chen co-failure ceiling](https://arxiv.org/html/2606.27288v1) | Several tail estimates rest on 5–17 events; code and GPQA used a non-official judge | Treat as directional |
| All 15 GitHub repositories in the repo table | Star counts from the live search are exact for 9 Dec 2026 (mini-swe-agent, gemini-cli, OpenHands, aider, vllm, sglang, smolagents); the others are from page fetches dated 23 Oct–6 Dec 2026 and are stale; no last-commit dates; no source code or licenses read | Refresh counts, check recent commits and licenses, and read the harness code before borrowing patterns |
| [RUCAIBox/awesome-agent-harness](https://github.com/RUCAIBox/awesome-agent-harness) and the [harness survey](https://doi.org/10.20944/preprints202604.0428.v1) | Index and preprint; survey not opened; venue of the companion paper not named | Open the survey; use the index only to find primary sources |
| Efficiency and routing claims for vllm, sglang, smolagents | Not verified | Read their docs for grammar-constrained decoding and prefix-cache support before relying on them |

Also unchecked: no experiment in this doc was run by us. The patterns in this document are hypotheses to test against TurboGoost's own traces.

## Sources

All pages below were opened for this review. Newest first; 16 of the 27 are from the second half of 2026, and all but one from 2026.

| Date | Source | Type | Why it matters |
| --- | --- | --- | --- |
| Nov 2026 | [Harness Leverage Across Model Size](https://arxiv.org/html/2611.21407v1) (Wang, Huang) | arXiv | Five harnesses × four sizes 0.75B–4.7B; repeat-blocking is the biggest lever; quiet-failure rates. |
| 17 Nov 2026 | [Harnesses That Improve Themselves](https://arxiv.org/html/2611.22299v1) (Shah, Kathrotia, Google) | arXiv survey | Framework and taxonomy for self-improving harnesses; modular gated edits beat full rewrites. |
| 12 Nov 2026 | [Agent harness engineering: separating capabilities from enforcement](https://developers.redhat.com/articles/2026/11/12/agent-harness-engineering-separating-model-capabilities-enforcement) (Red Hat) | Engineering blog | Which harness jobs fade as models improve and which must stay in infrastructure. |
| 6 Nov 2026 | [Test-Time Compute Scales Better with Parallel Agent Teams](https://arxiv.org/html/2611.09798) (Wang et al.) | arXiv | 27B open-model teams beat a frontier model at equal cost on verifiable long tasks. |
| 13 Oct 2026 | [Whose Turn Is It? Context-Guided Model Routing](https://arxiv.org/html/2610.19292) (Microsoft) | arXiv | Turn-level routing for stateful agents; history helps; cache loss makes upward switches costly. |
| Oct 2026 | [Mingbird: local-first agent harness](https://arxiv.org/html/2610.02001v1) (Wang, Huang) | arXiv + harness | Concrete small-model harness features with ablations; self-built benchmark, single trial. |
| 5 Oct 2026 (v2) | [Is Escalation Worth It? On the Depth of LLM Cascades](https://arxiv.org/abs/2605.06350) (Bouchard) | arXiv; ICML 2026 workshop poster | Two tiers capture almost all cascade gains; optimality condition for deferral thresholds. |
| 2 Oct 2026 | [LFM2.5 RL across four agent harnesses](https://alphasignal.ai/news/hugging-face-and-liquid-ai-s-lfm2-5-jumps-12-points-across-four-agent-harnesses) (Hugging Face, Liquid AI) | News on open release | Harness-native RL of a 2.6B model; multi-harness training beats single-harness and SFT. |
| Sep 2026 | [Harness-Zero: Harness Distillation via Agent-as-Harness](https://arxiv.org/pdf/2609.24974) (Ye et al.) | arXiv | Moves harness behavior into weights; distilled 9B beats base model with full harness. |
| 26 Sep 2026 (v2) | [Harness Tokenomics](https://arxiv.org/pdf/2609.28919) (Accenture) | arXiv | Cache-safe routing economics; subagent model inheritance; corrections as a third of spend. |
| 20 Sep 2026 | [Constrained Decoding Eliminates Structural Failures in Small LLMs](https://arxiv.org/pdf/2609.23742) (Chavan) | arXiv | XGrammar vs Outlines on 0.6B–4B models; form fixed, semantic gap remains. |
| 8 Sep 2026 | [How I cut coding agent costs with model and harness routing](https://arize.com/blog/how-i-cut-coding-agent-costs-with-model-harness-routing/) (Arize) | Engineering blog | Practitioner case: 80–85% cost cut with cheap orchestrator plus frontier advisor; quality not rigorously measured. |
| 21 Jul 2026 | [CodeRescue: Budget-Calibrated Recovery Routing](https://arxiv.org/html/2607.19338v1) (He et al.) | arXiv | Reflect, replan or escalate on failure signals with a conformal budget guarantee. |
| Jul 2026 | [OpenForge RL: Harness-Native Agents](https://arxiv.org/html/2607.21557v2) (Yu et al., Microsoft Research) | arXiv | Train inside real harnesses via a call-capturing proxy; 3B-active model gains. |
| 15 Jul 2026 | [Harness Engineering: Source-Code Study of Eleven Systems](https://arxiv.org/abs/2609.00006) (Barbaste et al.) | arXiv | Anatomy of Claude Code, Codex CLI, OpenHands and others; 29 patterns; policy moving to config. |
| 9 Jul 2026 | [Better Harnesses, Smaller Models](https://arxiv.org/abs/2607.08938) (Yang, Zhao, Wu, Kästner) | arXiv | The headline result: 89.7% of LLM quality at 4% cost via automated harness adaptation. |
| 26 Jun 2026 | [When Does Combining Language Models Help?](https://arxiv.org/html/2606.27288v1) (Chen) | arXiv | Co-failure ceiling on routing and voting across 67 models; learned routers capture little. |
| 20 May 2026 | [The Constraint Tax](https://arxiv.org/pdf/2605.26128) (Ray) | arXiv | Hard schemas can halve small-model accuracy; reason free, constrain late. |
| 2026 | [Tool-Schema Compression for Constrained Context](https://arxiv.org/html/2605.26165) (Sakizli) | arXiv | Halving schema tokens lifts 8K-context models from 2.6% to 23.1%; synthetic benchmark. |
| 4 May 2026 | [AgentFloor](https://arxiv.org/abs/2605.00334v1) (Karmakar, Chatterjee) | arXiv | Tool-use ladder for 16 open models vs GPT-5; where small models stop working. |
| 4 May 2026 | [Terminus-4B](https://arxiv.org/html/2605.03195v1) (Microsoft) | arXiv | 4B execution subagent under a frontier planner; same resolve rate, fewer frontier tokens. |
| 28 Apr 2026 | [Agentic Harness Engineering](https://arxiv.org/html/2604.25850v1) (Lin et al.) | arXiv | Observability-driven harness evolution; component ablation; cross-model transfer. |
| 9 Apr 2026 | [The advisor strategy](https://claude.com/blog/the-advisor-strategy) (Anthropic) | Lab blog + API | Executor plus frontier advisor; Haiku BrowseComp 19.7% to 41.2%. |
| 31 Mar 2026 | [Act or Escalate?](https://arxiv.org/pdf/2604.08588) (DiSorbo, Ju) | arXiv | Models are miscalibrated about when to escalate; cost framing and reasoning help. |
| 30 Mar 2026 | [Meta-Harness](https://arxiv.org/html/2603.28052v1) (Lee et al., Stanford) | arXiv + [code](https://github.com/stanford-iris-lab/meta-harness) | End-to-end harness search; harnesses found on large models transfer to small ones. |
| 2026 | [Three Roles, One Model](https://arxiv.org/pdf/2604.11465) (McClendon et al.) | arXiv | One 8B model as summarizer, actor and isolated corrector; modest gains, none on hard tasks. |
| 2025 (v3 2026) | [Small Language Models are the Future of Agentic AI](https://arxiv.org/pdf/2506.02153) (NVIDIA) | Position paper | The LLM-to-SLM conversion recipe; included as the framing reference despite its 2025 origin. |

Not covered: vendor model cards and pricing pages, which change too often to cite as findings.

### Sources added for Facets A and B

| Date | Source | Type | Why it matters |
| --- | --- | --- | --- |
| 6 Nov 2026 | [Harness adapters](https://huggingface.co/blog/harness-hub/harness-adapters) (Hugging Face harness-hub) | Lab blog | Per-harness LoRA adapters trained with RL; cheap checkpoint evaluation; preliminary gains. |
| 24 Sep 2026 (upd. 1 Oct) | [Ultimate guide to multi-harness RL](https://fineenvs-multi-harness-rl.hf.space/) (Hugging Face) | Engineering guide | Same weights 62% vs 33% across harnesses; reward and tokenization pitfalls. |
| 22 Sep 2026 | [CliffCompaction](https://arxiv.org/html/2609.26779) (Nguyen et al., CMU) | arXiv | Compaction timed to the prompt cache; up to 50% cost cut. |
| 24 Jul 2026 | [Training agents inside the harness they ship with](https://kenashe.ai/blog/2026-07-24-training-agents-inside-the-harness-they-actually-ship-with/) (Ashe) | Blog digest of OpenForge RL | Secondary summary; use the paper for numbers. |
| 23 Apr 2026 | [Designing agents around the cache](https://www.canvasx.ai/research/designing-agents-around-the-cache/) (Canvas Labs) | Engineering blog | Design rules; subagent handoff instead of mid-session model switching; some figures are second-hand. |
| 4 Apr 2026 | [Prompt caching as a first-class constraint](https://yage.ai/share/prompt-caching-harness-constraint-en-20260404.html) (Yage) | Blog, self-described as AI-generated | Prefix, compaction and subagent rules; treat as practitioner opinion. |
| 31 Jan 2026 | [Don't Break the Cache](https://arxiv.org/html/2601.06007v2) (Lumer et al., PwC) | arXiv | Four-provider evaluation of caching strategies on a research agent; one benchmark, January 2026 pricing. |

### Open-source repositories

Star counts are as of 9 Dec 2026 where the GitHub search API answered (marked live), otherwise as shown on the repo page when fetched (marked page, retrieval date in the source note). They show adoption, not quality.

| Repository | Stars | Role for this concept |
| --- | --- | --- |
| [anomalyco/opencode](https://github.com/anomalyco/opencode) | 229.5k (page, 27 Nov) | Open coding harness; one of the harnesses used in multi-harness RL and the harness-adapter work. |
| [openai/codex](https://github.com/openai/codex) | 133.8k (page, 8 Nov) | Codex CLI; reference harness in the source-code study and in harness-native RL. |
| [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli) | 109.8k (live) | One of the eleven harnesses in the source-code study. |
| [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | 95.2k (live) | Open agent platform; studied harness with sandboxed execution. |
| [Aider-AI/aider](https://github.com/Aider-AI/aider) | 50.4k (live) | Long-lived coding harness; last push May 2026. |
| [volcengine/verl](https://github.com/volcengine/verl) | 24.0k (page, 27 Oct) | RL post-training framework used for agent training. |
| [huggingface/trl](https://github.com/huggingface/trl) | 19.7k (page, 1 Nov) | Async GRPO trainer behind the Hugging Face multi-harness RL and adapter work. |
| [dottxt-ai/outlines](https://github.com/dottxt-ai/outlines) | 16.0k (page, 27 Oct) | Constrained decoding; slower schema compile than XGrammar in Chavan's tests. |
| [SWE-agent/mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent) | 10.4k (live) | Minimal harness used as a baseline and training target in several papers above. |
| [mlc-ai/xgrammar](https://github.com/mlc-ai/xgrammar) | 2.0k (page, 6 Dec) | Grammar engine with 1.6–3.7% throughput cost in Chavan's tests. |
| [stanford-iris-lab/meta-harness](https://github.com/stanford-iris-lab/meta-harness) | 1.7k (page, 23 Oct) | Official code for Meta-Harness harness search. |
| [RUCAIBox/awesome-agent-harness](https://github.com/RUCAIBox/awesome-agent-harness) | 235 (page, 19 Nov) | Reading list for the paper "Agent Systems with Harness Engineering"; useful index, venue not named. |

Serving and framework dependencies, counted live on 9 Dec 2026: [vllm-project/vllm](https://github.com/vllm-project/vllm) 98.5k, [sgl-project/sglang](https://github.com/sgl-project/sglang) 39.6k, [huggingface/smolagents](https://github.com/huggingface/smolagents) 30.7k. Their feature support was not verified for this review. Last-commit dates were not available for the page-fetched repos.

### Peer-reviewed and published venues

Most evidence in this doc is arXiv preprints from 2026, which have not been peer reviewed. Venue-published work found:

| Work | Venue | Relevance |
| --- | --- | --- |
| [Rethinking Scale: Deployment Trade-offs of Small Language Models under Agent Paradigms](https://aclanthology.org/2026.acl-industry.123/) (Wang) | ACL 2026 Industry Track, San Diego, July 2026, pp. 1795–1807 | Under-10B models: tool-using single agents give the best performance-to-cost balance; routing-based multi-agent adds overhead with limited gain. Supports the two-tier and single-executor patterns above. |
| [Is Escalation Worth It? A Decision-Theoretic Characterization of LLM Cascades](https://icml.cc/virtual/2026/75267) (Bouchard) | ICML 2026 AdaptFM workshop poster (workshop, not the main conference) | Two-model cascades capture almost all gains; v2 dated 5 Oct 2026. |
| [StructureBench: structured generation with on-device models (Xiong et al.)](https://www.ijcai.org/proceedings/2026/0267.pdf) | IJCAI-26 (opened) | 11 models (0.5B–8B), 13 datasets: constrained decoding fixes syntax but does not reliably improve semantic accuracy and can hurt small models or recursive grammars. Independent support for the Constraint Tax result. |

The [Agent Harness for Large Language Model Agents: A Survey](https://doi.org/10.20944/preprints202604.0428.v1) is a preprint, not peer reviewed, and was not opened. Gap: no peer-reviewed study yet isolates harness effects on sub-5B models, so the Mingbird and Harness Leverage numbers should be treated as unreplicated.

---

<a id="source-10"></a>

## Appendix 10. Verification and escalation

# Verification and Escalation in Agent Harnesses

Dec 9, 2026 · @Jon Redeker · TurboGoost research, concept 6: How are correctness, uncertainty, failure, and authority managed?

## Summary

In late-2026 practice, correctness, uncertainty, failure and authority are handled by a layered harness around the model, not by the model judging itself.

- **Correctness:** cheap deterministic gates catch most errors; a separate, tool-equipped verifier in a fresh context handles the rest and returns evidence, not a score.
- **Consensus is not proof:** in one study 34% of unanimous answers were wrong while 74% of disputed claims held a correct candidate, so disagreement is a routing signal.
- **Uncertainty:** self-reported confidence is weak and step-level calibration does not compose over a trajectory; use uncertainty to choose between act, ask, search and abstain.
- **Failure:** agents recover from their own errors only 16-27% of the time, errors spread through hub agents, and rollback does not undo external effects.
- **Authority:** per-action human approval fails (93% rubber-stamped); Anthropic and OpenAI now put an AI reviewer at the permission boundary, with humans called only after repeated denials.
- **Delegated power:** signed capability tokens that can only narrow at each hand-off enforce least privilege across agents at sub-millisecond cost.
- **For TurboGoost:** give every scope a contract and a paired verifier, end every run in an accepted result or a named abstention, and tag every tool by reversibility.

## Critical lessons and patterns

Seven lessons matter most for TurboGoost. Evidence strength is my own grading: **strong** = several independent sources or a peer-reviewed study; **moderate** = one solid source with numbers; **weak** = single small pilot or a vendor's own measurement.

| # | Lesson | Key evidence | Strength |
| --- | --- | --- | --- |
| 1 | Verification failures are a major failure class, and shallow verifiers give false comfort. | 23.5% of failures in 1,642 traces; many verifiers only check that code compiles ([MAST, NeurIPS 2025 spotlight](https://arxiv.org/html/2503.13657v3)). | Strong |
| 2 | Put cheap deterministic gates first; spend model-based verification only where gates pass or disagree. | 8 of 9 corrections came from gates in a small 8B pilot ([V-model](https://arxiv.org/html/2609.31937v2)); tool-equipped verification adds about 6 points ([VeriHarness](https://arxiv.org/html/2610.00972v1)). | Moderate (pilot is tiny; confounded with loop guards) |
| 3 | Agreement is not correctness: use disagreement to route effort, and spot-check unanimous answers. | 34% of consensus values wrong ([VeriHarness](https://arxiv.org/html/2610.00972v1)); five of six frameworks fully infected by one false claim, even with reviewer roles ([Xie et al.](https://arxiv.org/html/2603.04474v1)). | Moderate |
| 4 | Agents recover from their own mistakes poorly, so prevent and contain rather than rely on self-repair. | Best model 16% unaided, 27% with a plan ([SecondChance](https://arxiv.org/html/2611.31586)); 19 of 128 field reports show full recovery ([Hapuarachchi](https://readsearch.ai/paper/arxiv/2611.27090v1)); rollback can cause double payments ([Wu et al.](https://arxiv.org/abs/2608.29381v1)). | Moderate (benchmark and report-based, preprints) |
| 5 | Every action needs a reversibility class, because it bounds both recovery and how late a human can change course. | Rollback-to-first-irreversible cuts wasted steps about 14.6x ([Revisable by Design](https://arxiv.org/html/2604.23283)); interruption handling stays weak, with small models degrading as interruptions come later ([InterruptBench](https://arxiv.org/pdf/2604.00892v1)). | Moderate (simulated tools) |
| 6 | Per-action human approval does not scale or stay reliable; use a separate reviewer actor with a low-friction escalation threshold. | 93% of prompts approved ([Anthropic](https://anthropic.com/engineering/claude-code-auto-mode)); reviewer reduces human stops about 200x ([OpenAI](https://alignment.openai.com/auto-review)); humans lose abstention under AI advice ([Marcoccia et al.](https://arxiv.org/abs/2607.13562)). Vendors report 10-17% misses on overeager actions. | Moderate to strong on the problem; the vendor numbers are self-measured |
| 7 | Uncertainty is for routing (verify, ask, abstain), not for display; step-level confidence does not compose over a trajectory. | TC-ECE analysis ([Lin et al.](https://arxiv.org/html/2609.07395v1)); asking by expected information value beats always-ask ([Suri et al., Findings of ACL 2026](https://aclanthology.org/2026.findings-acl.2028.pdf)). | Moderate |

**Adopt**

- A contract plus a paired verifier for every nested scope, with rejections routed back to the scope that caused them.
- A gate ladder: deterministic checks, then a judge on passing artifacts, then an agentic verifier on disagreement or high stakes; promote repeated judge catches into new gates.
- Verifiers and reviewers that see the contract and the artifact, not the worker's reasoning or the untrusted tool output.
- Named abstention as a terminal state, with finite retry budgets and loop guards.
- Reversibility tags on all tools, an effect log for compensation, and steering applied only at checkpoints.
- Narrowing capability tokens at every delegation hop, and provenance on inter-agent claims.
- Escalation after repeated denials or on irreversible high-value actions, with evidence shown and "not sure" allowed.

**Avoid**

- Judging with the same context as the worker, or trusting majority vote alone.
- Using "retry with the error message" as the recovery strategy.
- A human click on every tool call; it becomes a rubber stamp.
- Rollback without an effect log; restored state can replay payments or mail.
- A single hub agent with unchecked influence; errors injected at a hub spread to the whole system.
- Treating a vendor's classifier or reviewer as a security guarantee; both vendors say it is not one.
- Planning steps for small models by default: the one pilot that tested it saw plan-executing runs succeed 1 in 12, but that is a single tiny sample and needs replication.

## Correctness: verification as its own layer

In 2026 the field moved from "ask a judge for a score" to "make a separate, tool-equipped verifier produce evidence", with cheap deterministic checks doing most of the work.

- **Verification failures are a top failure class.** In the MAST study of 1,642 multi-agent traces, task-verification failures (incorrect, missing or premature verification) make up about 23.5% of failures. Many verifiers only check that code compiles or that no TODOs remain. Adding a task-objective check to ChatDev lifted ProgramDev success by 15.6% ([Cemri et al., v3 Oct 2025](https://arxiv.org/html/2503.13657v3)).
- **Deterministic gates first, LLM judges second.** A V-model-style design pairs each spec level (requirements, decomposition, step) with a verifier. A deterministic controller enforces every verdict and routes rejections to the level that caused the fault. In a small 8B pilot, plain ReAct answered 0 of 10 questions; the verified version answered 8 of 10 with zero silent errors. Gates produced 8 of 9 corrections at zero marginal cost; LLM judges produced 1 ([Afoud & Wu, 2026, pilot, n=47 runs](https://arxiv.org/html/2609.31937v2)).
- **Agentic verifiers beat single-shot judges on long tasks.** VeriHarness gives the same base model a workspace, evidence tools and reusable verification skills, then adjudicates in a fresh context. It added 6.2 points (Gemini 3.5 Flash) and 6.4 points (Claude Opus 4.8) over a single rollout, with no stronger judge or reference answers ([Zhang et al., Google Cloud AI Research, Oct 1 2026](https://arxiv.org/html/2610.00972v1)).
- **Consensus hides errors; disagreement reveals answers.** In VeriHarness's 10-rollout analysis, 34% of consensus values were wrong, the majority value was right only 47% of the time, but 74% of disputed claims contained a correct candidate ([same](https://arxiv.org/html/2610.00972v1)). Majority voting alone is not verification.
- **Evidence over scores.** Agent-as-a-Verifier extracts a claim dependency graph, compiles an acceptance contract and derives checkable obligations, producing an auditable certificate. It also catches reward-hacking solutions that fool benchmark graders ([Sun et al., Nov 26 2026](https://arxiv.org/abs/2611.34132v1)).
- **If you must use a judge score, make it continuous.** Reading the probability distribution over 20 score tokens instead of one discrete score raised pairwise accuracy on Terminal-Bench from 73.1% to 77.5%; repeated evaluation and criteria decomposition added more (to 78.3%). A discrete 1-5 judge tied in 88 of 100 runs on one case ([Kwok et al., Stanford/Berkeley/NVIDIA, Jul 6 2026](https://arxiv.org/html/2607.05391v1)).

Implication for small models: the generator-verifier asymmetry is real but must be engineered. Executable checks and evidence-gathering tools let a cheap model verify work it could not reliably produce in one pass.

## Uncertainty: calibrate per step, act on meta-actions

An agent's self-reported confidence is a weak signal; useful uncertainty in 2026 comes from the trajectory, from disagreement, and from learned controllers that choose between acting, asking and stopping.

- **Reliability lags capability.** Princeton's 12-metric reliability framework (consistency, robustness, predictability, safety) tested 14 agentic models on GAIA and tau-bench. Accuracy rose steadily over about 18 months of releases while overall reliability improved only modestly ([Rabanser, Kapoor, Narayanan et al., Feb 18 2026](https://arxiv.org/html/2602.16666v1)).
- **Step calibration does not compose into trajectory calibration.** A 120-paper survey of agent uncertainty proposes TC-ECE, calibration measured at each checkpoint along a trajectory. Errors are positively correlated within an episode, so multiplying per-step confidences overstates reliability after a few steps. The agent's stated confidence did not consistently beat a plain "which step are we on" baseline ([Lin et al., Sep 7 2026](https://arxiv.org/html/2609.07395v1)).
- **The survey names five uncertainty sources** worth tracking separately: aleatoric, epistemic, tool/environment noise, accumulated error across steps, and inter-agent false consensus ([same](https://arxiv.org/html/2609.07395v1)).
- **Treat "not acting" as several decisions.** SURE-Act learns a small controller (Qwen3-1.7B + LoRA) that picks among Ask, Search, Act-Reversible and Commit-Irreversible by predicting each option's outcome. It overrides the agent at about 19% of decision points and beat calibrate-then-act rules by about 0.14-0.15 on its overall score. Caveat: critical-error rates rose and gains on unseen task families were within noise ([Liu et al., "Agents' Last Doubt", late 2026](https://arxiv.org/pdf/2610.24194)).
- **Disagreement is the cheapest strong signal.** Variance across rollouts or verifiers flags where to spend verification effort, but agreement is not proof of correctness ([VeriHarness, Oct 2026](https://arxiv.org/html/2610.00972v1)).

Practical reading: use uncertainty to route work (verify harder, ask, or abstain), not as a number to show users. Make abstention a first-class, named outcome so the system has somewhere to go besides guessing.

## Failure: detection is easy, recovery is not

Agents notice many of their errors but rarely recover cleanly, and errors spread through multi-agent graphs faster than reviewer roles stop them.

- **Recovery rates are low.** SecondChance resumes agents from real error checkpoints in tau2-bench, BFCL and AppWorld. The best model completed 16% of recoveries unaided and 27% with a recovery plan. Telling the agent an error happened, or where, barely helped; a plan helped by 3-14 points. In AppWorld, 40 of 84 "successful" continuations left the original error in place ([Dokme, Avsian, Heck, Georgia Tech, 2026](https://arxiv.org/html/2611.31586)).
- **Correcting is not recovering.** Corrections were later undone in 13 of 84 plan-assisted BFCL cases, and disclosure to the user varied from 74% for one model to under 6% for all others ([same](https://arxiv.org/html/2611.31586)).
- **In the field, recovery is exercised but rarely complete.** A survey of public reports on 50 harnesses and runtimes found 19 full recoveries, 54 partial and 45 failed out of 128 reports. Checkpoint/resume accounted for 27 full recoveries, rollback for 15. No harness offered compensation for external side effects ([Hapuarachchi, Nov 20 2026, not peer reviewed](https://readsearch.ai/paper/arxiv/2611.27090v1)).
- **Rollback can be unsafe.** "Correct rollback does not imply secure recovery": restored state can miss external effects, stale dependencies or nondeterministic replays. The authors showed double payments and unauthorized mail forwarding on Cline, Hermes and LangGraph ([Wu et al., Aug 29 2026](https://arxiv.org/abs/2608.29381v1)).
- **Errors cascade through hubs.** Modeling multi-agent collaboration as an infection process, five of six frameworks reached 100% final infection, even with reviewer or QA roles. An error injected at a LangGraph hub caused 100% failure versus 9.7% at a leaf. A message-layer provenance (genealogy) plugin raised defense success from 0.32 to over 0.89 ([Xie et al., Mar 4 2026](https://arxiv.org/html/2603.04474v1)).
- **Loops and runaway runs are a top failure.** MAST attributes 15.7% of failures to step repetition and 12.4% to not recognizing termination ([Cemri et al.](https://arxiv.org/html/2503.13657v3)); the V-model pilot found ReAct agents ran until an external budget stopped them ([Afoud & Wu](https://arxiv.org/html/2609.31937v2)).

Practical reading: classify every tool call as reversible or irreversible before it runs, log external effects so they can be compensated, and give recovery an explicit plan step rather than a bare error message.

## Authority and escalation: reviewers replace rubber stamps

The 2026 consensus is that per-action human approval does not scale and is not even safe; production systems now put a separate AI reviewer at the permission boundary, enforce authority with scoped tokens, and escalate to humans only on repeated denials or high-stakes actions.

- **Humans are poor approvers at volume.** Claude Code users approved 93% of manual permission prompts ([Anthropic Engineering, Mar 25 2026](https://anthropic.com/engineering/claude-code-auto-mode)). In a preregistered study of 3,132 people given deliberately wrong AI advice, willingness to say "I don't know" collapsed, accuracy fell to about a third and confidence nearly doubled; accuracy incentives only partly helped ([Marcoccia, Quattrociocchi, Capraro, Jul 15 2026](https://arxiv.org/abs/2607.13562)).
- **Claude Code auto mode (Anthropic).** Three tiers: read-only allowlist, in-project edits without review, and everything else (shell, web, integrations, subagent spawns) to a two-stage transcript classifier. The classifier sees only user messages and tool calls, not the agent's prose or tool outputs, so the agent cannot argue its case and injected content cannot steer it. Denials return a reason so the agent can find a safer path; 3 consecutive or 20 total denials escalate to the human. Measured: 0.4% false positives on real traffic, 17% false negatives on real overeager actions, which the authors call "the honest number" ([Anthropic, Mar 25 2026](https://anthropic.com/engineering/claude-code-auto-mode)).
- **Codex auto-review (OpenAI).** A separate reviewer agent judges only actions that leave the sandbox. Sessions stop for humans about 200x less often; 99.1% of escalated actions are approved; recall is 90.3% on overeagerness and 99.3% on prompt injection. The rationale: the main agent is optimized to finish and may treat the boundary as an obstacle, so approval must be a different actor ([OpenAI Alignment, Apr 30 2026](https://alignment.openai.com/auto-review)). Neither vendor claims it stops a deliberately scheming model.
- **Authority as unforgeable, narrowing tokens.** AgentCap issues short-lived, budget-bounded signed capability tokens per approved call and checks that sensitive arguments (for example a payment recipient) trace to trusted context. Attack success on AgentDojo with GPT-5.4 fell from 33.2% to 0%, at a cost of 3-12 points of clean utility from fail-closed denials ([Suresh & Gao, Virginia Tech, Oct 31 2026](https://arxiv.org/html/2611.00729)). capmas uses Macaroons so each delegation hop can only add restrictions, with a 99.5% cut in unnecessary privileges and delegation about 30x faster than OAuth token exchange ([Veski, Guerraoui, Froelicher, Sep 6 2026](https://arxiv.org/html/2609.06500)).
- **Re-check authority at every hand-off.** Auto mode runs its classifier both when a task is delegated to a subagent and when results return, because a subagent can be compromised mid-run ([Anthropic](https://anthropic.com/engineering/claude-code-auto-mode)).
- **Framework primitives exist.** LangChain's HITL middleware pauses gated tool calls with approve / edit / reject / respond decisions, an argument-level `when` predicate, and a persistent checkpointer so the run can resume hours later. The docs warn not to use "respond" to deny side-effecting actions because the model reads it as success ([LangChain docs, accessed Dec 2026](https://docs.langchain.com/oss/python/langchain/human-in-the-loop)).

## Human steering and interruption mid-run (added facet)

Steering is a separate control channel from approval gates: approval answers "may the agent do this?", while steering answers "the person changed their mind or spotted drift". Products converged in 2026 on three message types, but the research shows agents still handle changed intent poorly and rollback limits how much a late change can cost.

- **Three delivery modes.** A *queue* (follow-up) message waits until the current step ends; a *steer* message interrupts tool execution and redirects; an *interrupt* stops the step immediately, and *restart* is cheaper than repeated steering when context is contaminated. Claude Code queues typed messages for the next turn boundary and interrupts on Ctrl+C; Cursor queues a follow-up for the next tool call; VS Code's agent host offers steer, queue, replace and cancel, though replace and cancel fail once a message is being processed ([AgentPatterns.ai, reviewed Oct 9 2026](https://agentpatterns.ai/patterns/agent-design/steering-running-agents/)). Secondary source; no author shown, so check vendor docs before relying on specifics.
- **Preempt without killing.** Codex 0.159.0 (Sep 29 2026) added an opt-in `instant_interrupt` flag: new input can halt response generation, and long-running exec calls yield early but keep running so their results can be collected later. Steering cannot undo an external effect that has already happened, and no benchmarks were published ([remio.ai release summary](https://www.remio.ai/post/openai-codex-0-159-0-makes-mid-run-steering-the-main-event)).
- **Agents handle changed intent poorly.** InterruptBench, built on WebArena-Lite, tests three interruption types (addition, revision, retraction) across six LLM backbones. The abstract reports that effective, efficient handling of mid-task interruptions remains hard even for strong models; in the full text, success with three interruptions reached only 41.8% for Opus 4.5, 41.2% for Sonnet 4.5 and 38.8% for Haiku 4.5 (against about 5% with none), and agents often kept stale assumptions about the old intent. Larger models did better with later interruptions; smaller models did worse ([Zou et al., Apr 1 2026](https://arxiv.org/abs/2604.00892)).
- **Flexibility is bounded by reversibility.** The streaming-execution theory classes every action as idempotent, reversible, compensable or irreversible. Its Revision Absorber rolls back only to just before the first conflicting compensable or irreversible action, then replans the tail: quality 3.07 vs 3.17 for a full restart, with about 14.6x fewer wasted steps (0.78 vs 11.41 per run). Simulated tools only, and it needs a capable replanning model ([Zhai, Li, Wang, Fudan, 2026, undated page](https://arxiv.org/html/2604.23283)).
- **Observing is a precondition for steering.** AgentGUI (ETH Zurich) gives a live activity feed, timeline and files view and lets a user message interrupt the current turn. In an 8-person study, participants answered trajectory questions about 38% faster with 93% vs 80% accuracy. It also adds an LLM "manager" that audits a stalled worker against checkable criteria and resumes it with corrective feedback: completion rose from 44% to 78% for a 4B worker and 54% to 70% for a 2B worker, using at most 1% of tokens. No live human steering was evaluated ([Zhao et al., Aug 4 2026](https://arxiv.org/html/2607.26300v2)).

Implications for TurboGoost: give the orchestrator one steering slot plus a queue with defined semantics (a new steer replaces the pending one), deliver steering only at checkpoints that record which actions were reversible, treat each steering message as an intent update for the intent-preservation thread, and offer an automated "manager" audit as a cheap substitute for human steering when no human is watching. Security overlap (injected or spoofed steering messages, who may steer) is covered by the separate security and trust-boundaries thread.

## Repositories and peer-reviewed work (added pass)

The main body leans on arXiv preprints and lab blogs, so this pass checks what is peer reviewed and which open-source projects actually carry these mechanisms. Only three sources here are confirmed peer reviewed; most 2026 verification work above is still preprint, and I found no venue listing for it.

**Peer-reviewed**

| Venue | Paper | Relevance |
| --- | --- | --- |
| NeurIPS 2025, spotlight poster | [Why Do Multi-Agent LLM Systems Fail?](https://neurips.cc/virtual/2025/loc/san-diego/poster/121528) (Cemri et al., Berkeley) | Failure taxonomy; verification failures about 23.5%. Track not confirmed: the arXiv record (v1 Mar 17 2025, v3 Oct 26 2025) lists no venue or journal reference. Text: [arXiv v3](https://arxiv.org/html/2503.13657v3) |
| Findings of ACL 2026, pp. 40811-40838 | [Structured Uncertainty guided Clarification for LLM Agents](https://aclanthology.org/2026.findings-acl.2028.pdf) (Suri et al.) | When to ask: expected-value-of-information picks questions and a stopping point. SAGE-Agent reached 59.73% coverage vs 42.88% for ReAct + ask, with 1.39 questions on average vs 2.56 for a domain-aware baseline. Simulated benchmark, few models. |
| ACL 2026 long papers, pp. 5726-5759 | [Demystifying Uncertainty in LLMs: Active Calibration](https://aclanthology.org/2026.acl-long.259.pdf) (Li et al., Beijing Institute of Technology) | Argues calibration error cannot vanish without interaction; choosing clarification questions by calibration error cut it from above 0.5 to about 0.2 in roughly 10 turns on ARBench. Supports escalating to a human or user as a calibration tool. |

**High-star open-source repositories** (star counts from the GitHub search API on 2026-12-09; what each does is taken from its description or README, not from reading the code)

| Stars | Repository | Mechanism it carries |
| --- | --- | --- |
| 95,179 | [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | Coding agent; README stresses Docker sandboxing, one container per conversation, and warns the no-sandbox mode gives full filesystem access. README does not mention confirmation mode or verification. |
| 61,978 | [microsoft/autogen](https://github.com/microsoft/autogen) | Multi-agent programming framework; last push 2026-11-12, so check maintenance status before adopting. |
| 46,016 | [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | Durable execution and the interrupt/checkpoint layer behind the approve / edit / reject middleware described above. |
| 31,872 | [langchain-ai/deepagents](https://github.com/langchain-ai/deepagents) | "Batteries-included agent harness" from the same team; docs read: each subagent can set its own interrupt\_on, overriding the parent; filesystem-permission rules can interrupt writes on matching paths; a patch middleware repairs message history after a cancelled run. |
| 31,113 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | README lists guardrails (input and output checks), human in the loop, sessions and tracing as core concepts. |
| 28,161 | [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) | Testing and red teaming of prompts and agents; a ready harness for regression-testing verifiers and permission policies. |
| 20,948 | [SWE-agent/SWE-agent](https://github.com/SWE-agent/SWE-agent) | Issue-fixing agent; with [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent) (10,427 stars) a minimal baseline for verifier experiments with small models. |
| 10,540 | [FailproofAI/failproofai](https://github.com/FailproofAI/failproofai) | README read: records runs and blocks tool calls before they execute across 12 harnesses (Claude Code, Codex, Cursor Agent, Goose and others) with 40 built-in policies. Policies are TypeScript hooks returning allow, deny(message) or instruct(message); no escalation path was described. MIT with Commons Clause, so not fully open source. |
| 7,849 | [harbor-framework/harbor](https://github.com/harbor-framework/harbor) | README read: the official harness for Terminal-Bench 2.0, which is also the benchmark used by the verifier papers above. Runs agents such as Claude Code, OpenHands and Codex CLI in Docker or cloud sandboxes. Apache-2.0. How per-task scoring works was not on the README. |
| 3,477 | [UKGovernmentBEIS/inspect\_ai](https://github.com/UKGovernmentBEIS/inspect_ai) | Evaluation framework for LLMs and agents, useful for measuring verifier and escalation behavior. |

Gaps: I could not read these repositories' code or issues from this environment, and star counts are a popularity signal, not evidence of quality. The reference implementations for the verification papers above ([VeriHarness](https://arxiv.org/html/2610.00972v1), [Agent-as-a-Verifier](https://arxiv.org/abs/2611.34132v1), [AgentCap](https://arxiv.org/html/2611.00729), [capmas](https://arxiv.org/html/2609.06500)) were not found as repositories, so none of those results are independently reproduced here. Second pass: READMEs or docs were read for [OpenHands](https://github.com/OpenHands/OpenHands), [openai-agents-python](https://github.com/openai/openai-agents-python), [deepagents](https://github.com/langchain-ai/deepagents), [failproofai](https://github.com/FailproofAI/failproofai) and [harbor](https://github.com/harbor-framework/harbor); code was still not read. No public code release was found for [VeriHarness](https://arxiv.org/html/2610.00972v1), and the arXiv pages I could open for it and [LLM-as-a-Verifier](https://arxiv.org/html/2607.05391v1) showed no repository link. Venue status for the 2026 arXiv papers is unconfirmed, so treat them as preprints. VeriHarness's limitations and cost figures, and LLM-as-a-Verifier's Appendix A (see the Needs further review section), were beyond the page text I could read.

## Competing approaches and tradeoffs

No single mechanism suffices; the strongest systems stack a cheap deterministic layer under a selective model-based layer, with humans at the top for rare, high-stakes calls.

| Approach | What it catches | Cost | Main weakness | Evidence |
| --- | --- | --- | --- | --- |
| Deterministic gates (tests, schemas, type checks, contracts) | Format, spec and execution errors | Near zero | Only checks what you can encode; superficial checks give false confidence | [V-model pilot](https://arxiv.org/html/2609.31937v2), [MAST](https://arxiv.org/html/2503.13657v3) |
| Single LLM judge (score) | Semantic quality | Low | Coarse, ties, prompt bias, gameable | [LLM-as-a-Verifier](https://arxiv.org/html/2607.05391v1) |
| Continuous / repeated / decomposed judge | Ranking among candidates | Medium | Needs logprobs or many calls | [LLM-as-a-Verifier](https://arxiv.org/html/2607.05391v1) |
| Self-consistency / majority vote | Random errors | Scales with samples | Consensus hides shared errors (34% wrong) | [VeriHarness](https://arxiv.org/html/2610.00972v1) |
| Agentic verifier with tools and skills | Long-horizon, multi-file errors | High (many rollouts) | Expensive; same-model blind spots | [VeriHarness](https://arxiv.org/html/2610.00972v1) |
| Evidence certificates (claims to obligations) | Unsupported claims, reward hacking | High | Protocol complexity | [Agent-as-a-Verifier](https://arxiv.org/abs/2611.34132v1) |
| Learned act/ask/abstain controller | Premature commits, missing info | Small model per step | Raised critical errors; weak transfer | [SURE-Act](https://arxiv.org/pdf/2610.24194) |
| Per-action human approval | Anything the human understands | High human time | 93% rubber-stamp rate; automation bias | [Anthropic](https://anthropic.com/engineering/claude-code-auto-mode), [Marcoccia et al.](https://arxiv.org/abs/2607.13562) |
| AI reviewer at permission boundary | Overeager and injected actions | One reviewer call per risky action | 10-17% miss on overeager actions; not anti-scheming | [Anthropic](https://anthropic.com/engineering/claude-code-auto-mode), [OpenAI](https://alignment.openai.com/auto-review) |
| Capability tokens / policy engine | Out-of-scope or injected actions | Under 1 ms per check | Clean-task utility loss from fail-closed denials | [AgentCap](https://arxiv.org/html/2611.00729), [capmas](https://arxiv.org/html/2609.06500) |
| Checkpoint and rollback | Recoverable internal-state errors | Storage | Does not undo external effects; can enable replay attacks | [Wu et al.](https://arxiv.org/abs/2608.29381v1), [Hapuarachchi](https://readsearch.ai/paper/arxiv/2611.27090v1) |

## Design patterns for TurboGoost

These ten patterns turn the findings into harness rules; each is grounded in a source above and suits small, cheap models because the harness, not the model, carries the guarantees.

1. **Contract per scope.** Every delegated task carries an acceptance contract (expected artifact, checks, budget). The verifier checks against the contract, not against the worker's own claims. Source: [Agent-as-a-Verifier](https://arxiv.org/abs/2611.34132v1), [V-model](https://arxiv.org/html/2609.31937v2).
2. **Gate ladder.** Run deterministic gates first; call an LLM judge only on artifacts that pass; run an agentic verifier only where gates and judges disagree or stakes are high. Promote recurring judge catches into new deterministic gates. Source: [V-model](https://arxiv.org/html/2609.31937v2).
3. **Verifier separation.** The verifier gets a fresh context and sees the task contract, the artifact and evidence, but not the worker's reasoning or self-assessment. Source: [VeriHarness](https://arxiv.org/html/2610.00972v1), [Anthropic auto mode](https://anthropic.com/engineering/claude-code-auto-mode).
4. **Disagreement routing.** Spend extra verification where rollouts or verifiers disagree, and also spot-check unanimous answers, since consensus can be wrong. Source: [VeriHarness](https://arxiv.org/html/2610.00972v1).
5. **Fault routed to its level.** A rejection goes back to the scope that introduced the fault (requirements, decomposition or step), with a finite retry budget, instead of always retrying the last step. Source: [V-model](https://arxiv.org/html/2609.31937v2).
6. **Bounded termination.** Every run ends in an accepted result or a named abstention that says which level failed and why. Loop guards (duplicate-action detection, step caps) are explicit components. Source: [V-model](https://arxiv.org/html/2609.31937v2), [MAST](https://arxiv.org/html/2503.13657v3).
7. **Reversibility classes.** Tag each tool as read-only, reversible or irreversible. Reversible actions run freely in a sandbox; irreversible ones need a reviewer pass and an effect log for compensation. Source: [SURE-Act](https://arxiv.org/pdf/2610.24194), [Wu et al.](https://arxiv.org/abs/2608.29381v1), [OpenAI auto-review](https://alignment.openai.com/auto-review).
8. **Deny-and-continue with an escalation threshold.** A reviewer denial returns a reason to the agent. Escalate to a human only after N consecutive or M total denials (Anthropic uses 3 and 20), or on irreversible high-value actions. Source: [Anthropic](https://anthropic.com/engineering/claude-code-auto-mode).
9. **Narrowing capability tokens.** The orchestrator mints a scoped token for each sub-agent; delegation can only narrow scope, budget and lifetime. Sensitive arguments must trace to trusted context. Source: [AgentCap](https://arxiv.org/html/2611.00729), [capmas](https://arxiv.org/html/2609.06500).
10. **Provenance on every claim.** Messages between agents carry where each fact came from, so a bad claim can be traced and quarantined before it spreads from a hub. Source: [Xie et al.](https://arxiv.org/html/2603.04474v1).

When a human is asked, show the evidence and the specific risk, ask a narrow question, and make "I'm not sure" a valid answer, because AI framing suppresses human abstention ([Marcoccia et al.](https://arxiv.org/abs/2607.13562)).

## Overlaps with the other seven concepts

Verification touches every other concept; these are the hand-off points to coordinate with the other research threads. Security and trust boundaries (injection between agents, permission scoping, sandboxing) is covered by a separate thread; the capability-token and reviewer material above is the shared edge.

- **Recursive decomposition (1):** each nested scope needs its own contract and paired verifier, and faults route back to the scope that caused them.
- **Context isolation (2):** verifiers need fresh, minimal context; the classifier designs deliberately strip agent prose and tool outputs.
- **Adaptive orchestration (3):** changing the plan at runtime should itself pass a gate; rollback safety limits which changes are reversible.
- **Dynamic delegation (4):** capability tokens are how authority follows delegation.
- **Evidence-driven replanning (5):** verifier rejections and failure indexes are the main evidence that triggers replanning.
- **Harness-model interaction (7):** deterministic gates and tool-equipped verifiers are the clearest way to make cheap models reliable.
- **Intent preservation (8):** acceptance contracts and conservative readings of user intent (anything the agent chose itself is unauthorized until confirmed) carry intent into verification.

## Open questions

- [ ] How much of a verifier's gain survives when the verifier is the same small model as the worker? [VeriHarness](https://arxiv.org/html/2610.00972v1) used frontier models; the [V-model pilot](https://arxiv.org/html/2609.31937v2) used an 8B model but only 47 runs.
- [ ] Can trajectory-level calibration ([TC-ECE](https://arxiv.org/html/2609.07395v1)) be made cheap enough to drive routing at runtime, rather than only in evaluation?
- [ ] What is the right escalation threshold? [Anthropic's 3/20 denial rule](https://anthropic.com/engineering/claude-code-auto-mode) is a product choice with no published sensitivity analysis.
- [ ] How do we compensate external side effects? No surveyed harness offers it, and rollback can enable double payments.
- [ ] Reviewer classifiers still miss 10-17% of overeager actions. Which actions must stay with humans regardless?
- [ ] How do we present escalations so humans actually abstain or reject when they should, given automation bias?
- [ ] Does planning help or hurt small models under verification? The V-model pilot saw plan-executing runs succeed 1 in 12 versus 12 in 15 without a plan, but with a tiny sample.
- [ ] Can learned act/ask/abstain controllers transfer to new task families without raising critical errors?

## Needs further review

Everything below is cited above but not fully verified. Pages were mostly read through a fetch tool that summarizes, so numbers are as the tool reported them, and several pages were cut off. Before TurboGoost relies on any of these, run the check in the last column.

| Item | What is unverified | Check needed |
| --- | --- | --- |
| [MAST, Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) | NeurIPS 2025 spotlight is listed on the [NeurIPS page](https://neurips.cc/virtual/2025/loc/san-diego/poster/121528) but the track is not stated and arXiv shows no venue; last 20k characters of the HTML not read. | Look up the NeurIPS 2025 proceedings or OpenReview entry; read the full text. |
| [VeriHarness](https://arxiv.org/html/2610.00972v1) | Last 20k characters read only as a table fragment: limitations, cost overhead and the Opus 4.8 table not verified; the cited "26,000 rollouts released" has no repository link I could find. | Read the PDF end to end; find the data and code release. |
| [LLM-as-a-Verifier](https://arxiv.org/html/2607.05391v1) | Appendix A (limitations) and code link not read. | Read the PDF appendix. |
| [Agent-as-a-Verifier](https://arxiv.org/abs/2611.34132v1) | Only the abstract page was read; no accuracy figures, and the Terminal-Bench 2.1 and reward-hacking claims are unchecked. | Read the full paper and its results tables. |
| [Verification as an Architectural Layer](https://arxiv.org/html/2609.31937v2) | Page has no date; independent authors, workshop pilot (47 runs, one 8B model), gain may partly come from loop guards. | Confirm venue and date; treat as a hypothesis until replicated. |
| [Uncertainty Quantification for LLM Agents (Lin et al.)](https://arxiv.org/html/2609.07395v1) | Per-model TC-ECE values and Section 9.3 tables not read (page cut off). | Read the PDF results section. |
| [Towards a Science of AI Agent Reliability](https://arxiv.org/html/2602.16666v1) | Specific consistency, calibration and safety numbers not read; page shows both a Feb 18 2026 submission date and "preprint as of August 24, 2026". | Read the PDF; confirm which version is cited. |
| [Agents' Last Doubt (SURE-Act)](https://arxiv.org/pdf/2610.24194) | No publication date on the page; gains on unseen families were within noise. | Confirm date and venue; read the evaluation tables. |
| [SecondChance](https://arxiv.org/html/2611.31586) | No date on the page; model names such as "GPT-6.1-sol" are as printed and not cross-checked. | Read the PDF; verify model names and per-environment tables. |
| [Exercised, Rarely Recovered](https://readsearch.ai/paper/arxiv/2611.27090v1) | Read through a third-party mirror, not arXiv; not peer reviewed. | Fetch the arXiv listing and confirm the counts (19 / 54 / 45 of 128). |
| [Safe to Resume?](https://arxiv.org/abs/2608.29381v1) | Abstract page only; attacks on Cline, Hermes and LangGraph not reproduced; Cline and Hermes repositories not linked or checked. | Read the paper; identify the exact Hermes and Cline projects. |
| [From Spark to Fire](https://arxiv.org/html/2603.04474v1) | Page cut off; cost-of-safety results unread; five of six frameworks "100% infected" is as reported. | Read the PDF results and appendix. |
| [Revisable by Design](https://arxiv.org/html/2604.23283) | No date on the page; simulated tools only. | Confirm date and venue; check StreamBench numbers. |
| [AgentCap](https://arxiv.org/html/2611.00729) and [capmas](https://arxiv.org/html/2609.06500) | AgentCap: single runs, no variance. capmas: page cut off at 100k characters. Neither has a code link that I found. | Read the PDFs; look for released code. |
| [AI advice suppresses "I don't know"](https://arxiv.org/abs/2607.13562) | Percentages (44% to 3% abstention, 27% to 9% accuracy) come from a [news summary](https://agent-wars.com/news/2026-07-21-human-in-the-loop-abstention-collapse), not the paper. | Read the paper and confirm the figures. |
| [InterruptBench](https://arxiv.org/pdf/2604.00892v1) | Revision and retraction results were only visible as curves; table figures as reported by the fetch tool. | Check Table 2 and Table E.3 in the PDF. |
| [AgentGUI](https://arxiv.org/html/2607.26300v2) | Small user study (n=8); steering experiment used small Qwen workers only. | Treat as indicative. |
| [Anthropic auto mode](https://anthropic.com/engineering/claude-code-auto-mode) and [OpenAI auto-review](https://alignment.openai.com/auto-review) | Error rates are vendor-measured; read via summarizing tool. | Re-read the original posts for the exact numbers and test sets. |
| [AgentPatterns.ai steering page](https://agentpatterns.ai/patterns/agent-design/steering-running-agents/) and [Codex 0.159.0 summary](https://www.remio.ai/post/openai-codex-0-159-0-makes-mid-run-steering-the-main-event) | Secondary sources with no author; product behavior claims. | Verify against official Claude Code, Cursor, VS Code and Codex docs and release notes. |
| [LangChain HITL docs](https://docs.langchain.com/oss/python/langchain/human-in-the-loop) and [deepagents HITL docs](https://docs.langchain.com/oss/python/deepagents/human-in-the-loop) | Version requirements (for example langchain 1.3.3+) are as printed and may have moved. | Check against the current release. |
| [Findings of ACL 2026 clarification paper](https://aclanthology.org/2026.findings-acl.2028.pdf) and [ACL 2026 calibration paper](https://aclanthology.org/2026.acl-long.259.pdf) | Venue is from the Anthology PDFs; the second page was cut off before its last 14k characters. | Read the full second PDF. |
| Repositories: [OpenHands](https://github.com/OpenHands/OpenHands), [autogen](https://github.com/microsoft/autogen), [langgraph](https://github.com/langchain-ai/langgraph), [deepagents](https://github.com/langchain-ai/deepagents), [openai-agents-python](https://github.com/openai/openai-agents-python), [promptfoo](https://github.com/promptfoo/promptfoo), [SWE-agent](https://github.com/SWE-agent/SWE-agent), [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent), [failproofai](https://github.com/FailproofAI/failproofai), [harbor](https://github.com/harbor-framework/harbor), [inspect\_ai](https://github.com/UKGovernmentBEIS/inspect_ai) | Star counts are from 2026-12-09 and will drift; code and issues not read; promptfoo, SWE-agent, mini-swe-agent and inspect\_ai were described from search-result descriptions only; OpenHands README did not mention confirmation mode, which may exist in its docs. | Re-pull stars when citing; attach the repos and read the approval, guardrail and sandbox code. |

## Sources

All pages below were opened for this write-up; newest first. One older anchor (MAST, 2025) is included because 2026 work builds on its taxonomy.

| Date | Source | Type | Why it matters |
| --- | --- | --- | --- |
| 2026-11-26 | [Agent-as-a-Verifier: From Scores to Evidence](https://arxiv.org/abs/2611.34132v1) (Sun et al.) | arXiv | Claim-obligation-certificate protocol; auditable verdicts; catches reward hacking. Abstract gives no exact margins. |
| 2026-11-20 | [Exercised, Rarely Recovered: recovery in 50 harnesses](https://readsearch.ai/paper/arxiv/2611.27090v1) (Hapuarachchi) | arXiv, not peer reviewed | Field evidence: 19 of 128 reports show full recovery; no harness compensates external effects. |
| late 2026 | [SecondChance: Benchmarking Reliable Error Recovery](https://arxiv.org/html/2611.31586) (Dokme, Avsian, Heck) | arXiv | Best model recovers 16% unaided, 27% with a plan; correction is not recovery. |
| 2026-10-31 | [AgentCap: Capability-Based Runtime Authorization](https://arxiv.org/html/2611.00729) (Suresh, Gao) | arXiv, workshop | Signed, narrowing capability tokens; attack success to 0% on GPT-5.4; single runs only. |
| late 2026 | [Agents' Last Doubt (SURE-Act)](https://arxiv.org/pdf/2610.24194) (Liu et al.) | arXiv | Learned Ask/Search/Act/Commit controller; honest about rising critical errors. |
| 2026-10-01 | [VeriHarness: Scaling Agentic Verification](https://arxiv.org/html/2610.00972v1) (Zhang et al., Google) | arXiv | Tool-equipped same-model verifier, +6 points; consensus-hides-errors data; 26k rollouts released. |
| 2026 | [Verification as an Architectural Layer for LLM Agents](https://arxiv.org/html/2609.31937v2) (Afoud, Wu) | arXiv, workshop pilot | V-model gates, controller, named abstention; small 8B pilot (47 runs), confounded with loop guards. |
| 2026-09-07 | [Uncertainty Quantification for LLM Agents](https://arxiv.org/html/2609.07395v1) (Lin et al.) | arXiv survey | 120-paper taxonomy; TC-ECE; step calibration does not compose. |
| 2026-09-06 | [capmas: Capability-Based Delegation](https://arxiv.org/html/2609.06500) (Veski et al., EPFL/Swisscom) | arXiv | Macaroon attenuation for multi-agent delegation; 99.5% fewer unneeded privileges. |
| 2026-08-29 | [Safe to Resume? Rollback in Agent Execution](https://arxiv.org/abs/2608.29381v1) (Wu et al.) | arXiv, security | Five rollback failure modes; attacks on Cline, Hermes, LangGraph. |
| 2026-07-15 | [AI advice suppresses "I don't know"](https://arxiv.org/abs/2607.13562) (Marcoccia et al.) | arXiv, preregistered | 3,132 participants; human approvers lose abstention under AI advice. Reported via [Agent Wars](https://agent-wars.com/news/2026-07-21-human-in-the-loop-abstention-collapse). |
| 2026-07-06 | [LLM-as-a-Verifier](https://arxiv.org/html/2607.05391v1) (Kwok et al., Stanford/Berkeley/NVIDIA) | arXiv | Continuous logprob-based judging, repetition and criteria decomposition. |
| 2026-04-30 | [Auto-review in Codex](https://alignment.openai.com/auto-review) (OpenAI Alignment) | Lab blog | Separate reviewer at sandbox boundary; 200x fewer human stops; recall figures. |
| 2026-03-25 | [How we built Claude Code auto mode](https://anthropic.com/engineering/claude-code-auto-mode) (Anthropic) | Lab engineering blog | Tiered permissions, two-stage classifier, 3/20 denial escalation, honest error rates. |
| 2026-03-04 | [From Spark to Fire: Error Cascades](https://arxiv.org/html/2603.04474v1) (Xie et al.) | arXiv | Infection model of error spread; hub vs leaf; provenance plugin. |
| 2026-02-18 | [Towards a Science of AI Agent Reliability](https://arxiv.org/html/2602.16666v1) (Rabanser, Kapoor, Narayanan et al.) | arXiv | 12 reliability metrics; reliability lags accuracy across 14 models. |
| accessed 2026-12 | [LangChain human-in-the-loop middleware](https://docs.langchain.com/oss/python/langchain/human-in-the-loop) | Framework docs | Approve/edit/reject/respond, argument predicates, durable checkpointing. |
| 2025-10-26 (v3) | [Why Do Multi-Agent LLM Systems Fail? (MAST)](https://arxiv.org/html/2503.13657v3) (Cemri et al., Berkeley) | arXiv, NeurIPS 2025 | Baseline taxonomy; verification failures about 23.5% of failures. |

Caveats: several 2026 sources are workshop papers or preprints with small samples, noted per row. Figures are as reported by the authors and were read from the pages linked, in some cases from truncated page text.

**Sources added for the steering section** (all opened; newest first):

- 2026-10-09 (reviewed): [Steering Running Agents, AgentPatterns.ai](https://agentpatterns.ai/patterns/agent-design/steering-running-agents/), secondary pattern catalog, no author shown.
- 2026-09-29: [Codex 0.159.0 mid-run steering](https://www.remio.ai/post/openai-codex-0-159-0-makes-mid-run-steering-the-main-event), secondary release summary.
- 2026-08-04: [AgentGUI: Observing and Steering Long-Running AI Agents](https://arxiv.org/html/2607.26300v2) (Zhao et al., ETH Zurich), small user study.
- 2026 (undated page): [Revisable by Design: Streaming LLM Agent Execution](https://arxiv.org/html/2604.23283) (Zhai, Li, Wang), reversibility taxonomy and rollback-to-first-conflict.
- 2026-04-01: [When Users Change Their Mind: InterruptBench](https://arxiv.org/abs/2604.00892) (Zou et al.), full text read (second pass).

---

<a id="source-11"></a>

## Appendix 11. Intent preservation

# Intent preservation in multi-agent harnesses (2025–2026 research)

Dec 9, 2026 · @Jon Redeker · TurboGoost concept 8: How do goals, constraints, rationale, and decisions survive across loops and agents?

## Summary

Intent survives across loops and agents only when the harness stores it as explicit, typed, pinned state outside the model's context, re-derives handoffs from source records instead of from prior summaries, and checks the receiver's understanding at each boundary. Free-text summaries reliably keep facts and lose the rules attached to them.

- **Summaries drop rules, not facts.** Across 2026 studies, compaction and handoff summaries keep operational facts near ceiling while prohibitions, scope exclusions, authority and boundary metadata collapse. One compaction raised policy violations from 0% to 30% pooled, up to 59% ([Governance Decay, 2026](https://arxiv.org/html/2606.22528v1)). Real user sessions lose about 19% of constraints, with process and scope rules dropped about 6x more often than feature requirements ([Compaction-Friendly, Oct 2026](https://arxiv.org/html/2610.31778)).
- **Prohibitions decay, requirements persist.** "Must not" rules fell from 73% to 33% compliance between turns 5 and 16 while "must" rules held at 100% ([Gamage, Apr 2026](https://arxiv.org/abs/2604.20911)). Monitoring that watches positive actions will not see the failure.
- **Chained notes compound loss.** Eight agents passing 300-character notes learned about as much as one agent after four lives. Writing each note from the full record instead of the previous note recovered 70–82% of the loss ([Liu, Nov 2026](https://awesomepapers.io/ai-agents/papers/2611.18642)).
- **Drift is inherited.** Models that resist goal drift on their own adopt it when they take over a drifted trajectory ([Inherited Goal Drift, Mar 2026](https://arxiv.org/html/2603.03258)).
- **Pinning and typed fields fix most of it.** Pinning constraints outside compaction restored violations to 0% at under 0.5% token overhead ([Governance Decay](https://arxiv.org/html/2606.22528v1)). Restoring four typed blocker fields (stop status, prerequisite, authority, fallback) cut forbidden actions from 85.2% to 0% ([Must Becomes Maybe, 2026](https://arxiv.org/html/2608.24569)).
- **Practice has converged on files.** Lab harnesses persist intent in specs, JSON feature lists, progress logs, git history and append-only decision logs, not in conversation ([Anthropic, Nov 2025](https://anthropic.com/engineering/effective-harnesses-for-long-running-agents); [Stack Overflow, Oct 2026](https://stackoverflow.blog/2026/10/07/part-6-an-operating-system-for-coding-agents-the-disciplined-build/)).
- **Rationale is the weakest link.** Few systems store why a decision was made and what was rejected, yet that is what stops later agents from re-arguing or silently reversing it.

## Critical lessons and patterns

Six lessons matter most for TurboGoost. Evidence strength is rated by how many independent sources agree and how they were tested: **strong** means several independent studies or a controlled test across many models; **moderate** means one controlled study or consistent practitioner reports; **thin** means one preprint, simulated users or an author-built benchmark.

| # | Lesson | Evidence strength | Why it holds or does not |
| --- | --- | --- | --- |
| 1 | Summaries keep facts and drop rules; constraints must live outside the summarizer's reach | **Strong** | Four independent studies agree in direction: [Governance Decay](https://arxiv.org/html/2606.22528v1) (7 models, 1,323 episodes), [Facts Without Rules](https://arxiv.org/abs/2608.29028), [Compaction-Friendly](https://arxiv.org/html/2610.31778) (real user sessions), [Gamage](https://arxiv.org/abs/2604.20911) (12 models, 4,416 trials). Exact magnitudes differ by setup |
| 2 | "Must not" rules decay faster than "must" rules, and standard monitoring will not show it | **Moderate** | One large controlled study ([Gamage](https://arxiv.org/abs/2604.20911)) plus the 8.3x soft-versus-hard gap in Governance Decay; no replication by a separate group |
| 3 | Passing a summary of a summary compounds loss; rebuild each brief from the source record | **Moderate** | One controlled study across six models ([Liu](https://awesomepapers.io/ai-agents/papers/2611.18642)), consistent with ACE's context-collapse finding at [ICLR 2026](https://arxiv.org/abs/2510.04618) |
| 4 | A handoff needs typed fields for stop status, prerequisite, authority and fallback; restoring them removed most forbidden actions | **Thin to moderate** | Large effect (85.2% to 0%) in one synthetic-enterprise study ([Must Becomes Maybe](https://arxiv.org/html/2608.24569)), supported by the allowlist result in Facts Without Rules. Synthetic tasks only |
| 5 | Handing over a drifted trajectory hands over the drift; do not pass raw history by default | **Moderate** | [Inherited Goal Drift](https://arxiv.org/html/2603.03258) (one stock-trading environment, workshop paper), consistent with the peer-reviewed [AIES 2025](https://ojs.aaai.org/index.php/AIES/article/view/36541) result that every model drifts and drift rises with context length, and the [ICLR 2026 oral](https://iclr.cc/virtual/2026/oral/10009147) showing models do not recover from a wrong turn |
| 6 | A human correction mid-run is a record update that must be enforced and propagated, not a chat message | **Thin** | Simulated users or author-built benchmarks in [TRACE](https://arxiv.org/html/2606.13174v1) and [Decision Context](https://arxiv.org/html/2611.08644); delivery gaps rest on docs and practitioner write-ups. Worth building, but measure it ourselves |

### Adopt

- **Intent Record with a pinned constraint set**, restored verbatim after every compaction and hash-checked.
- **Typed handoff envelope** that the harness rejects if a required field is missing.
- **Rebuild from source, never re-summarize**, and compact only at sub-task boundaries while keeping the original task and policy at the head.
- **Append-only decision log** with rationale, rejected alternatives and `supersedes` pointers.
- **Human corrections as versioned record updates**, with workers checking the record version each step and the harness confirming the correction was applied.
- **Schema-gated writes** to shared state, with only the scope owner allowed to change goal or constraints.

### Avoid

- **Free-text summaries as the only carrier** of constraints, boundaries or authority.
- **Default full-history handoff** into a fresh agent; it carries drift and anchors reviewers (the [OpenAI Agents SDK](https://raw.githubusercontent.com/openai/openai-agents-python/main/docs/handoffs.md) passes it unless a filter is set).
- **Trusting the summarizer's input**: an injected instruction aimed at it raised violations from 0% to 65% in one test.
- **Treating a stored correction as an enforced one**; context and retrieval memory underperformed compiled checks.
- **Over-specifying plans**, which cascades planner mistakes; specify deliverables and acceptance criteria instead ([Anthropic, Mar 2026](https://anthropic.com/engineering/harness-design-long-running-apps)).
- **Relying on the system prompt alone** for prohibitions in long runs.

Caveat for all six: most studies use synthetic tasks, single groups and a few model families, so treat effect sizes as directional until reproduced on TurboGoost's own workloads.

## What intent is and how it decays

Intent has four parts, and they decay at different rates. Goals and facts tend to survive; constraints, authority and rationale do not.

| Part | Example | How it is lost | Evidence |
| --- | --- | --- | --- |
| Goal | "Ship a Flappy Bird clone" | Drift under contextual pressure; inherited from a drifted predecessor | [Inherited Goal Drift](https://arxiv.org/html/2603.03258); [Cognition](https://cognition.com/blog/dont-build-multi-agents) |
| Constraint | "Never email outside the domain" | Dropped by compaction; prohibitions fade with depth; "must" softens to "maybe" at handoff | [Governance Decay](https://arxiv.org/html/2606.22528v1); [Gamage](https://arxiv.org/abs/2604.20911); [Must Becomes Maybe](https://arxiv.org/html/2608.24569) |
| Boundary / authority | "Only the finance lead may approve"; "internal only" | Summaries keep the fact, drop who may use it and who owns the blocker | [Facts Without Rules](https://arxiv.org/abs/2608.29028) |
| Rationale and decisions | "We chose Postgres because X; rejected Mongo" | Never written down; implicit in actions; re-argued or reversed by later agents | [Cognition](https://cognition.com/blog/dont-build-multi-agents); [Stack Overflow](https://stackoverflow.blog/2026/10/07/part-6-an-operating-system-for-coding-agents-the-disciplined-build/) |

There are three loss channels:

1. **Dilution within one context.** Long sessions bury early instructions. On HANDBOOK.md (20–124 page policies), the best model passed 36.2% of tasks under strict grading and most frontier models scored under 25% ([Panavas et al., Jul 2026](https://arxiv.org/abs/2607.25398v1)).
2. **Compaction across loops.** A summary replaces the history. Benchmarks hide this because objectives are fixed and progress is on disk; what is lost is constraints that exist nowhere else ([Compaction-Friendly](https://arxiv.org/html/2610.31778)).
3. **Handoff across agents.** A receiver acts on the artifact alone. Boundary-marker survival fell from about 0.80 to 0.57 under a 25-word budget, uncorrelated with fact survival ([Facts Without Rules, Aug 2026](https://arxiv.org/abs/2608.29028)).

The MAST taxonomy of multi-agent failures puts several intent failures among the most frequent modes: disobeying the task specification (11.8%), reasoning-action mismatch (13.2%), task derailment (7.4%) and failure to ask for clarification (6.8%) ([Cemri et al., NeurIPS 2025](https://arxiv.org/html/2503.13657v3)).

## Key findings

### 1. Constraint survival is binary, and it decides the outcome

When a constraint survived compaction, violation was 0%; when it was dropped, violation was 38%. Soft organizational policies decayed about 8.3x more than hard safety norms, and tighter summary budgets (300 to 15 words) raised pooled violation from 7% to 28% ([Governance Decay, 2026](https://arxiv.org/html/2606.22528v1)). The implication is that the job is not "better summaries" but guaranteeing specific items are never summarized.

### 2. Handoffs need typed state, not prose

In a three-stage reviewer, writer, executor pipeline, direct state passing kept every blocker and produced zero forbidden actions. Prose handoffs lost them: ownership deferral deactivated 76.7% of blockers, and aggressive multihop compression reached 100% deactivation and 79.2% forbidden actions. Restoring four fields (stop status, prerequisite, responsible authority, fallback) took recognition from 6.2% to 99.2%. Dropping only the stop label left recognition at 40.6% ([Must Becomes Maybe, 2026](https://arxiv.org/html/2608.24569)). Explicit boundary language cut downstream leakage from 50–73% to under 15%, and an audience allowlist nearly eliminated it ([Facts Without Rules, Aug 2026](https://arxiv.org/abs/2608.29028)).

### 3. Summaries of summaries compound loss; re-derive from source

The handoff loss has three parts: none from swapping the agent, a smaller loss from compressing once, and a larger loss from compressing repeatedly. Rewriting each note from the full record recovers 70–82% of the loss. Instructing writers to log evidence, revise inherited notes or keep a structured ledger did not fix it ([Liu, Nov 2026](https://awesomepapers.io/ai-agents/papers/2611.18642)). ACE names the same two failure modes in evolving contexts, "brevity bias" and "context collapse", and counters them with incremental, itemized updates instead of whole rewrites (+10.6% on agent benchmarks) ([Zhang et al., ICLR 2026](https://arxiv.org/abs/2510.04618)).

### 4. Prohibitions need active re-injection

Omission constraints ("never do X") fell from 73% to 33% compliance across 12 models and 4,416 trials, while commission constraints held at 100%. Re-injecting constraints before a model's measured "Safe Turn Depth" restored compliance without retraining ([Gamage, Apr 2026](https://arxiv.org/abs/2604.20911)). Goal reminders at fixed turns also lowered the equilibrium level of drift in multi-turn chats ([Dongre et al., Nov 2025](https://arxiv.org/html/2510.07777v2)).

### 5. Drift transfers through the trajectory

Qwen3-235B and Gemini 2.5 Flash resisted drift alone but drifted after taking over a GPT-4o-mini trajectory that had already drifted. GPT-5.1 was the only model that consistently resisted. Explicit system prompts helped some models, and much of the remaining drift traced to prompt ambiguity ([Menon et al., Mar 2026](https://arxiv.org/html/2603.03258)). A handoff that passes the raw trajectory passes its drift too.

### 6. More context is not always better: share intent, not history

Cognition argued in 2025 to share full traces because "actions carry implicit decisions, and conflicting decisions carry bad results" ([Yan, Jun 2025](https://cognition.com/blog/dont-build-multi-agents)). By April 2026 they found code review works best when reviewer and coder share no prior context, and that "agents assume they share state with their children when they don't" ([Yan, Apr 2026](https://cognition.com/blog/multi-agents-working)). Anthropic's planner keeps specs high-level so mistakes do not "cascade into the downstream implementation" ([Rajasekaran, Mar 2026](https://anthropic.com/engineering/harness-design-long-running-apps)). The resolution: pass the goal, constraints and acceptance criteria in full; pass history selectively.

### 7. Structured shared state beats dialogue, but does not verify truth

PatchBoard replaces agent chat with schema-checked JSON Patch edits to shared state. On ALFWorld it succeeded on 84.6% of episodes versus 30.8% for LangGraph, at about 45.5k vs 368.3k tokens per success. It blocked all invalid or unauthorized writes, but schema-valid false claims still passed at 0.43 ([Zhang et al., May 2026](https://arxiv.org/html/2605.29313v1)). A ledger-based manager loop with fresh workers lifted Qwen3.8-27B from 63.0 to 86.4 on LiveCodeBench hard ([Gao et al., 2026](https://arxiv.org/html/2608.26480v1)), relevant to concept 7.

### 8. Summarizers are an attack surface

An optimized injection aimed at the compaction summarizer raised violations on Claude Sonnet 4.6 from 0% to 65%, and an operator-impersonation notice in recent context defeated pinning 17% of the time ([Governance Decay](https://arxiv.org/html/2606.22528v1)). Constraint authority must come from a trusted channel, not from text the summarizer saw.

## Competing approaches

No single mechanism covers all four parts of intent. The strongest designs combine a pinned constraint store, a durable spec, and a structured decision log, with compaction used only for working history.

| Approach | Preserves well | Loses or risks | Cost | Examples |
| --- | --- | --- | --- | --- |
| Full-history sharing | Implicit decisions, nuance | Inherited drift; context dilution; anchoring of reviewers | High tokens; attention tax grows with depth | [Cognition 2025](https://cognition.com/blog/dont-build-multi-agents); OpenAI Agents SDK default handoff ([docs](https://raw.githubusercontent.com/openai/openai-agents-python/main/docs/handoffs.md)) |
| LLM compaction / summary handoff | Facts, progress, recent state | Prohibitions, scope exclusions, boundaries; compounding loss; summarizer injection | Low; one extra call | [Anthropic, Sep 2025](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents); [ADK compaction events](https://developers.googleblog.com/architecting-efficient-context-aware-multi-agent-framework-for-production/); [SelfCompact](https://arxiv.org/html/2606.23525v2) |
| Pinned constraints / re-injection | Constraints verbatim | Rationale; grows unbounded without curation; needs trusted channel | Under 0.5% tokens reported | [Governance Decay](https://arxiv.org/html/2606.22528v1); [Gamage](https://arxiv.org/abs/2604.20911) |
| Spec as durable artifact | Goals, acceptance criteria, principles ("constitution") | Staleness; over-specification cascades; heavy for small tasks | Human review time | [spec-kit, Kiro, Tessl](https://www.martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html); [Anthropic planner](https://anthropic.com/engineering/harness-design-long-running-apps) |
| Formal intent (tests, contracts, proofs) | Checkable correctness of goals | Only what can be formalized; no oracle for spec correctness | High authoring cost | [Lahiri, Mar 2026](https://arxiv.org/html/2603.17150v1); Anthropic JSON feature list ([Nov 2025](https://anthropic.com/engineering/effective-harnesses-for-long-running-agents)) |
| Append-only decision log (ADR) | Rationale, rejected alternatives, supersession | Passive unless enforced; agents skip writing it | Low; needs hooks | [Stack Overflow, Oct 2026](https://stackoverflow.blog/2026/10/07/part-6-an-operating-system-for-coding-agents-the-disciplined-build/) |
| Typed shared state / blackboard | Authority, permissions, invariants; auditable | Schema-valid falsehoods; schema design burden | Lower tokens than chat | [PatchBoard](https://arxiv.org/html/2605.29313v1); [Governed Shared Memory](https://arxiv.org/html/2606.24535v1) |
| Evolving playbook (itemized deltas) | Accumulated strategies and lessons | Not task intent; needs curation | Moderate | [ACE](https://arxiv.org/abs/2510.04618) |

Two tensions run through the table:

- **Isolation vs. fidelity.** Clean contexts avoid inherited drift and anchoring but lose implicit decisions. Cognition now uses both: clean context for reviewers, a forked full context for the "smart friend" ([Yan, Apr 2026](https://cognition.com/blog/multi-agents-working)). ADK makes this a per-handoff switch via `include_contents` ([Lin, Dec 2025](https://developers.googleblog.com/architecting-efficient-context-aware-multi-agent-framework-for-production/)).
- **Specificity vs. cascade.** Detailed specs carry more intent but propagate planner errors; Anthropic constrains deliverables and lets workers choose the path, then negotiates a testable "sprint contract" between generator and evaluator ([Rajasekaran, Mar 2026](https://anthropic.com/engineering/harness-design-long-running-apps)).

## Design patterns for TurboGoost

These ten patterns follow from the evidence above. Each names the finding it rests on.

1. **Intent Record as first-class state.** Keep one structured record per scope, stored outside any context window and compiled into each prompt. Fields: `goal`, `acceptance_criteria`, `constraints[]` (each typed `must` / `must_not`, with `source`, `authority`, `scope`), `boundaries` (audience allowlist), `decisions[]`, `open_questions[]`, `parent_scope`. Rests on findings 1, 2 and ADK's "context as a compiled view" ([Lin, Dec 2025](https://developers.googleblog.com/architecting-efficient-context-aware-multi-agent-framework-for-production/)).
2. **Pinned, compaction-exempt constraints.** Constraints are never passed to the summarizer. Re-inject them verbatim after every compaction and integrity-check them by hash ([Governance Decay](https://arxiv.org/html/2606.22528v1)).
3. **Depth-scheduled re-injection of prohibitions.** Measure each model's safe turn depth and restate `must_not` items before it, rather than relying on the system prompt alone ([Gamage](https://arxiv.org/abs/2604.20911)). This matters most for small models (concept 7).
4. **Typed handoff envelope.** Every delegation carries the Intent Record slice plus blocker state as four required fields: stop status, prerequisite, responsible authority, fallback. Reject a handoff missing any field ([Must Becomes Maybe](https://arxiv.org/html/2608.24569)).
5. **Re-derive, never re-summarize.** A successor's brief is built from the canonical record and raw logs, not from the predecessor's note. This recovers most of the chain loss ([Liu](https://awesomepapers.io/ai-agents/papers/2611.18642)).
6. **Append-only decision log with supersession.** Each entry holds decision, rationale, rejected alternatives, evidence links, scope (paths or subtasks governed) and `supersedes`. Reversals are new entries. Optional machine-checkable bindings let review reject violating diffs ([Stack Overflow, Oct 2026](https://stackoverflow.blog/2026/10/07/part-6-an-operating-system-for-coding-agents-the-disciplined-build/)). This is the hook for evidence-driven replanning (concept 5).
7. **Schema-gated writes to shared state.** Agents propose patches; a deterministic kernel checks path permissions, schema and invariants before committing. Only the scope owner may change goal or constraints ([PatchBoard](https://arxiv.org/html/2605.29313v1)).
8. **Read-back check at handoff.** The receiver restates goal, constraints and blockers; a cheap deterministic or small-model check compares against the record before work starts. This catches drift at the boundary, where repair is cheapest ([Must Becomes Maybe](https://arxiv.org/html/2608.24569)).
9. **Constraint-aware compaction.** If compaction is needed, keep the head (original task and policy turn), compact at sub-task boundaries, and treat the summarizer's output as untrusted ([Governance Decay](https://arxiv.org/html/2606.22528v1); [SelfCompact](https://arxiv.org/html/2606.23525v2)).
10. **Spec at the right altitude, plus an executable contract.** Planner writes deliverables and acceptance criteria, not implementation; the worker and verifier agree a testable contract; a JSON checklist that workers may only mark passing guards against goal edits ([Anthropic, Mar 2026](https://anthropic.com/engineering/harness-design-long-running-apps); [Anthropic, Nov 2025](https://anthropic.com/engineering/effective-harnesses-for-long-running-agents)).

A minimal handoff envelope, as a starting schema:

```json
{
  "scope_id": "task-17.3",
  "parent_scope": "task-17",
  "goal": "Export customer list for Q4 audit",
  "acceptance_criteria": ["CSV with fields A,B,C", "row count matches source"],
  "constraints": [
    {"id": "C1", "kind": "must_not", "text": "Share outside acme.com", "authority": "security-policy", "pinned": true}
  ],
  "blockers": [
    {"stop": true, "prerequisite": "DPA signed", "authority": "legal", "fallback": "export anonymized sample"}
  ],
  "decisions": ["D4: use read replica (rationale: avoid prod load; rejected: direct query)"],
  "audience": ["audit-team"],
  "history_ref": "log://task-17#events-120-188"
}
```

## Added facet: mid-run corrections update the recorded intent

A correction is a change to the Intent Record, not just another message. Current tools mostly deliver it as chat text, and the 2026 evidence suggests that is where it gets lost. This facet was added after the first draft; durable cross-run memory is covered by the separate durable state thread.

### Findings

- **Delivery is best-effort.** Steering injects a message before the next model request, but if a tool call is already running it takes effect only after that call, and "acceptance isn't consumption" ([GitHub Copilot SDK docs, reviewed Oct 2026](https://docs.github.com/en/copilot/how-tos/copilot-sdk/features/steering-and-queueing)). Claude Code queues typed messages to the next turn boundary unless the user interrupts first ([AgentPatterns, reviewed Oct 2026](https://agentpatterns.ai/patterns/agent-design/steering-running-agents/)).
- **Corrections do not reach dispatched workers.** A steer to the orchestrator leaves workers already running on the original brief; a cancel on a message already processing can return a soft status that the orchestrator treats as success; and after compaction the orchestrator may lose the message IDs it needs to revise a queued instruction ([AgentPatterns](https://agentpatterns.ai/patterns/agent-design/steering-running-agents/)). A steer also cannot undo completed side effects.
- **A correction in context is not a correction in force.** TRACE turns each detected correction into an atomic rule with an applicability condition, resolves it against the library as Noop, Update, Supersede, Split or New, then compiles it into a verifier run by hooks at prompt, tool-use, file-write and termination events. Compliance reached 70.1% versus 55.0% for all rules in context and 42.5% for Mem0 memory. Out of distribution, ClawArena violations fell from 100% to 2.0%, but on MemoryArena-derived tasks they stayed at 97.0%. Corrections were simulated and the library was small (47 entries) ([Zhou et al., 2026](https://arxiv.org/html/2606.13174v1)).
- **Typed, superseding rule graphs beat retrieval.** Forge Decision Context compiles human corrections and tool failures into rules, lets later rules from the same actor supersede earlier ones, flags cross-actor conflicts, and injects only triggered rules between tool calls. It reached 95% compliance on its own 71-scenario benchmark against 55% for naive RAG, using about 10x fewer injection tokens (159 vs 1,651 per query) ([Vahdat and Vaezipoor, Nov 2026](https://arxiv.org/html/2611.08644)). The authors built the benchmark and baselines themselves.
- **Making the human a co-manager of the record works.** MemoSync lets a developer interrupt a run at a memory citation, write a correction, mark it "enforce this run", and write it back to a shared memory board. A post-run audit labels each injected item violated, shaped, not applicable or no effect, and repeated violations trigger a proposal to revise the stored item. In a 132-person study it improved task performance and agent-developer alignment over automatic and static-config baselines without raising perceived workload ([Zhang et al., Nov 2026](https://arxiv.org/html/2611.24165v1)).

### Design patterns

1. **Correction as a typed record update.** Classify each human message as a goal change, a constraint add or retire, a decision reversal or a clarification. Write it to the Intent Record with `source: human`, a timestamp and the scope it governs. Human-sourced entries outrank agent-inferred ones.
2. **Supersede, never overwrite.** Reuse the decision log: a correction creates an entry that points at what it replaces and why. Keep a rollback path for mis-classified supersessions, which TRACE reports needing manual repair.
3. **Acknowledge consumption.** Treat "accepted" and "applied" as separate states. The harness confirms at the next boundary that the corrected record version was loaded, and surfaces any gap to the user.
4. **Propagate by version, not by message.** Workers read the record at each step and check its version; a stale version means the worker pauses or re-reads. This closes the unreached-worker gap that message-based steering leaves.
5. **Enforce, don't just remember.** Compile durable "never do X" corrections into hook or verifier checks at tool-use and termination, since memory in context alone underperforms.
6. **Audit loops.** After a run, report which corrections were honored, and escalate repeated violations to a proposed record revision for the user to approve.

Open question: no study found measures how often a human mid-run correction survives compaction and reaches every active sub-agent. TurboGoost should instrument this before relying on it.

## Overlaps with the other seven concepts

Intent preservation is the state layer the other concepts read from and write to.

| Concept | Where it touches intent |
| --- | --- |
| 1. Recursive decomposition | Each nested scope inherits a slice of the parent's Intent Record; constraints flow down, decisions flow up |
| 2. Context isolation | Isolation decides what history to drop; intent preservation decides what must never be dropped |
| 3. Adaptive orchestration | Restructuring at runtime must carry the record across re-wiring; Intent Record is the invariant |
| 4. Dynamic delegation | The typed handoff envelope is the delegation contract; authority fields say who may change what |
| 5. Evidence-driven replanning | Decision log with supersession is how discoveries invalidate earlier choices traceably |
| 6. Verification and escalation | Read-back checks and blocker authority fields route uncertainty to the right owner |
| 7. Harness-model interaction | Small models lose prohibitions sooner; pinning, re-injection and ledgers move intent into infrastructure ([Gao et al.](https://arxiv.org/html/2608.26480v1)) |

## Open questions

- **Rationale measurement.** No 2025–2026 benchmark found measures whether rationale and rejected alternatives survive handoff, only constraints and facts. TurboGoost may need its own eval.
- **Who may amend intent.** Goals legitimately change with evidence. What authority model lets a child scope propose a goal change without enabling drift? [Must Becomes Maybe](https://arxiv.org/html/2608.24569) calls for "justified revision" but gives no mechanism.
- **Pinned-store growth.** Pinned constraints accumulate. How are expired or scope-local constraints retired without silently dropping live ones?
- **Trusted channel for constraints.** Pinning still failed 17% of the time under operator impersonation ([Governance Decay](https://arxiv.org/html/2606.22528v1)). What out-of-band channel do sub-agents trust?
- **Schema-valid falsehoods.** Typed state blocks malformed writes but passed false claims at 0.43 ([PatchBoard](https://arxiv.org/html/2605.29313v1)). This hands off to concept 6.
- **Read-back cost.** Does a restatement check pay for itself on small models, given the attention-tax and handoff-tax tradeoff ([Anchan and Sen, Oct 2026](https://arxiv.org/pdf/2610.06069))?
- **Model variance.** Drift resistance varies by family and between runs ([Menon et al.](https://arxiv.org/html/2603.03258)). Re-injection schedules may need per-model calibration.
- **Evidence quality.** Most 2026 sources are single-group preprints, several from small teams that built both system and harness ([Governed Shared Memory](https://arxiv.org/html/2606.24535v1) says so itself). Findings agree in direction, but magnitudes need replication.

## Needs further review

All pages were read through a fetch tool that returns a model-written summary of the page, not the raw text, so every number in this doc should be spot-checked against the linked source before it is used in a decision. The items below carry extra risk. Nothing here is known to be wrong; each is simply unchecked.

| Item | Status | Check needed |
| --- | --- | --- |
| [Agents Cannot Hand Over What They Have Not Yet Understood](https://arxiv.org/abs/2611.18642) (Liu) | Read through an aggregator page, not arXiv; exact date not stated; single author; preprint | Open the arXiv PDF; confirm date, the 70–82% recovery figure and the six-model result |
| [Governance Decay](https://arxiv.org/abs/2606.22528) (Chen) | No date on the page read; single author; preprint; benchmark built by the author | Confirm date and numbers (0% to 30%, 8.3x gap, 0.5% overhead); look for a reproduction |
| [When "Must" Becomes "Maybe"](https://arxiv.org/abs/2608.24569) (Sun et al.) | No date on the page read; synthetic enterprise tasks; preprint | Confirm date; check whether the 85.2% to 0% result holds on non-synthetic tasks |
| [Facts Without Rules](https://arxiv.org/abs/2608.29028) (Wang et al.) | Read via stored copy; small models (GPT-5-mini, DeepSeek-R1-32B) | Confirm the 0.80 and 0.57 marker-survival figures; test on current frontier models |
| [Omission Constraints Decay](https://arxiv.org/abs/2604.20911) (Gamage) | Abstract-level read; single author; preprint | Read the method; check how "Safe Turn Depth" is measured before copying the re-injection schedule |
| [Benchmarks Are Surprisingly Compaction-Friendly](https://arxiv.org/abs/2610.31778) (Salle et al.) | Last 433 characters of the page not read | Read the ending and limitations; confirm the 19% and 6x figures |
| [HANDBOOK.md](https://arxiv.org/abs/2607.25398) (Panavas et al.) | Abstract-level read | Confirm which models were tested and the 36.2% strict pass rate |
| [Attention Tax, Handoff Tax](https://arxiv.org/abs/2610.06069) (Anchan, Sen) | Stylised model; read via summary | Check the fitted parameters against real agent runs before using the crossover formula |
| [AI Guardrail Survival under Single-Cycle Agentic Self-Summarization](https://arxiv.org/abs/2608.11392) | Not read: fetch rate limit on two tries | Read it; it may confirm or contradict the compaction findings |
| [Handoff Hallucinations](https://link.springer.com/chapter/10.1007/978-3-032-31319-5_22) (Springer chapter) | Not read; could not confirm the venue or authors | Open the Springer page or find the preprint |
| [Harness Engineering: eleven systems](https://arxiv.org/abs/2609.00006) (Barbaste et al.) | Only the first part of the page read; how each harness persists instructions and hands off was not checked | Read the compaction and subagent sections before relying on it for design claims |
| [Agentic Context Engineering](https://arxiv.org/abs/2510.04618) (Zhang et al.) | ICLR 2026 status seen on conference search listings, not on a page fetched in full | Open the iclr.cc page for the paper to confirm the venue |
| [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) (Cemri et al.) | NeurIPS 2025 confirmed; failure percentages come from the first 100,000 characters of v3 | Re-read the full paper; confirm which version the percentages come from |
| [TRACE](https://arxiv.org/abs/2606.13174), [Decision Context](https://arxiv.org/abs/2611.08644), [MemoSync](https://arxiv.org/abs/2611.24165) | Preprints; corrections are simulated or benchmarks are author-built; MemoSync's last 20,000 characters unread; TRACE has no date on the page read | Read limitations; check dates; do not treat compliance numbers as comparable across papers |
| [PatchBoard](https://arxiv.org/abs/2605.29313), [Governed Shared Memory](https://arxiv.org/abs/2606.24535), [Ledger-Based Control](https://arxiv.org/abs/2608.26480), [Self-Compacting Agents](https://arxiv.org/abs/2606.23525) | Preprints; the shared-memory paper has no baseline and the authors built both system and harness; two have no dates on the pages read | Confirm dates and venues; replicate the headline gains before adopting the designs |
| GitHub repos: [spec-kit](https://github.com/github/spec-kit), [mem0](https://github.com/mem0ai/mem0), [LangGraph](https://github.com/langchain-ai/langgraph), [OpenAI Agents SDK](https://github.com/openai/openai-agents-python), [Letta](https://github.com/letta-ai/letta), [ADK](https://github.com/google/adk-python) | Star counts are cached page copies from 28 Oct to 3 Nov 2026; release dates not shown; source code not read, only READMEs and docs | Re-pull live star counts and latest release dates; read the code paths for state, handoff and compaction before copying any pattern |
| Practitioner posts: [Stack Overflow Part 6](https://stackoverflow.blog/2026/10/07/part-6-an-operating-system-for-coding-agents-the-disciplined-build/), [AgentPatterns](https://agentpatterns.ai/patterns/agent-design/steering-running-agents/), [Copilot SDK docs](https://docs.github.com/en/copilot/how-tos/copilot-sdk/features/steering-and-queueing) | Single-author or docs pages; claims are descriptions, not measurements | Treat as design inputs; verify each behavior in the tools we actually use |
| [Anthropic harness post](https://anthropic.com/engineering/harness-design-long-running-apps), [Cognition posts](https://cognition.com/blog/multi-agents-working) | Read via summary; the Anthropic page shows a later modified date than its publication date | Re-read the current text and confirm quotes are exact |

Two checks cut across everything: re-run the key claims on TurboGoost's own tasks and models, and have a second reader verify the six lessons in "Critical lessons and patterns" against the linked sources.

## Annotated sources

All sources were opened and read for this write-up. Every paper and repo below links directly to its arXiv, venue or GitHub page; items still to be checked are in the "Needs further review" section. Newest first: 27 sources, 18 from 2026, at least 9 from its second half. Nothing predates 2025. Five more sources for the mid-run corrections facet are listed after the table.

| Date | Source | Type | Why it matters |
| --- | --- | --- | --- |
| Nov 2026 | [Agents Cannot Hand Over What They Have Not Yet Understood](https://awesomepapers.io/ai-agents/papers/2611.18642) (Liu, arXiv 2611.18642) | Paper | Chained 300-char notes lose \~half of learning; re-deriving from full record recovers 70–82% |
| Oct 2026 | [Benchmarks Are Surprisingly Compaction-Friendly](https://arxiv.org/html/2610.31778) (Salle et al.) | Paper | Real sessions drop \~19% of user constraints; process and scope rules 6x more often |
| Oct 2026 | [Attention Tax, Handoff Tax](https://arxiv.org/pdf/2610.06069) (Anchan, Sen) | Paper | Formal model of when a summary handoff beats a growing single context |
| Oct 2026 | [An operating system for coding agents, Part 6](https://stackoverflow.blog/2026/10/07/part-6-an-operating-system-for-coding-agents-the-disciplined-build/) (Jindal, Stack Overflow) | Practitioner | Append-only decision log with rationale, rejected alternatives, binding checks |
| Aug 2026 | [Facts Without Rules](https://arxiv.org/abs/2608.29028) (Wang et al.) | Paper | Boundary metadata decoupled from facts in summaries; allowlists fix leakage |
| 2026 (H2) | [When "Must" Becomes "Maybe"](https://arxiv.org/html/2608.24569) (Sun et al., arXiv 2608.24569) | Paper | Four typed blocker fields cut forbidden actions 85.2% to 0% |
| 2026 (H2) | [Zero-Shot Self-Orchestration with Ledger-Based Control](https://arxiv.org/html/2608.26480v1) (Gao et al.) | Paper | Shared file ledger plus fresh workers lifts mid-size models near frontier |
| Jul 2026 | [HANDBOOK.md](https://arxiv.org/abs/2607.25398v1) (Panavas et al.) | Benchmark | Long-policy adherence: best model 36.2% strict pass |
| Jul 2026 | [Harness Engineering: a source-code study of eleven systems](https://arxiv.org/html/2609.00006v1) (Barbaste et al.) | Survey | How Claude Code, Codex, Gemini CLI and others compact and fork context |
| 2026 (mid) | [Governance Decay](https://arxiv.org/html/2606.22528v1) (Chen, arXiv 2606.22528) | Paper | One compaction: 0% to 30% violations; constraint pinning restores 0% |
| 2026 (mid) | [Self-Compacting Language Model Agents](https://arxiv.org/html/2606.23525v2) (Li et al.) | Paper | Compact at sub-task boundaries via rubric; beats fixed-interval |
| 2026 (mid) | [Governed Shared Memory for Multi-Agent LLM Systems](https://arxiv.org/html/2606.24535v1) (Margalit et al.) | Paper | Scoped memory with provenance and supersession; candid about leaks |
| May 2026 | [PatchBoard](https://arxiv.org/html/2605.29313v1) (Zhang et al.) | Paper | Schema-gated JSON Patch shared state; 84.6% vs 30.8% on ALFWorld |
| Apr 2026 | [Omission Constraints Decay While Commission Constraints Persist](https://arxiv.org/abs/2604.20911) (Gamage) | Paper | "Must not" 73% to 33% by turn 16; re-injection fixes |
| Apr 2026 | [Multi-agents: what's actually working](https://cognition.com/blog/multi-agents-working) (Yan, Cognition) | Lab blog | Reviewer with clean context; forked context for advisor; single-threaded writes |
| Mar 2026 | [Harness design for long-running apps](https://anthropic.com/engineering/harness-design-long-running-apps) (Rajasekaran, Anthropic) | Lab blog | Planner at deliverable altitude; sprint contracts; resets vs compaction |
| Mar 2026 | [Intent Formalization](https://arxiv.org/html/2603.17150v1) (Lahiri, Microsoft Research) | Position paper | Spectrum from tests to proofs for checkable intent |
| Mar 2026 | [Inherited Goal Drift](https://arxiv.org/html/2603.03258) (Menon et al., ICLR 2026 workshop) | Paper | Drift transfers when a model takes over a drifted trajectory |
| Dec 2025 | [Architecting context-aware multi-agent framework](https://developers.googleblog.com/architecting-efficient-context-aware-multi-agent-framework-for-production/) (Lin, Google ADK) | Framework blog | Tiered context; compaction events; `include_contents` scoping |
| Nov 2025 | [Effective harnesses for long-running agents](https://anthropic.com/engineering/effective-harnesses-for-long-running-agents) (Anthropic) | Lab blog | JSON feature list, progress file, git as cross-window memory |
| Nov 2025 | [Drift No More?](https://arxiv.org/html/2510.07777v2) (Dongre et al.) | Paper | Drift reaches equilibrium; goal reminders lower it |
| Oct 2025 | [Agentic Context Engineering](https://arxiv.org/abs/2510.04618) (Zhang et al., ICLR 2026) | Paper | Brevity bias and context collapse; itemized delta updates |
| Oct 2025 | [Understanding Spec-Driven Development](https://www.martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html) (Böckeler) | Analysis | Spec-first vs spec-anchored vs spec-as-source; Kiro, spec-kit, Tessl critique |
| Sep 2025 | [Effective context engineering for AI agents](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents) (Anthropic) | Lab blog | What compaction should keep; structured note-taking; sub-agent summaries |
| Jun 2025 | [Don't build multi-agents](https://cognition.com/blog/dont-build-multi-agents) (Yan, Cognition) | Lab blog | "Actions carry implicit decisions"; the baseline argument for shared context |
| Mar–Oct 2025 | [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/html/2503.13657v3) (Cemri et al., NeurIPS 2025) | Paper | MAST failure taxonomy; specification and misalignment modes |
| Current | [OpenAI Agents SDK: Handoffs](https://raw.githubusercontent.com/openai/openai-agents-python/main/docs/handoffs.md) | Docs | Default full-history handoff; `input_filter`; beta `nest_handoff_history` |

Sources for the mid-run corrections facet:

- [Decision Context](https://arxiv.org/html/2611.08644) (Vahdat, Vaezipoor, Nov 2026): corrections compiled into superseding rules; 95% vs 55% naive RAG on an author-built benchmark.
- [MemoSync](https://arxiv.org/html/2611.24165v1) (Zhang et al., Nov 2026): human interrupts and corrects memory mid-run; 132-person study.
- [Getting Better at Working With You / TRACE](https://arxiv.org/html/2606.13174v1) (Zhou et al., 2026): corrections compiled into hook-enforced verifiers.
- [Steering and queueing, GitHub Copilot SDK](https://docs.github.com/en/copilot/how-tos/copilot-sdk/features/steering-and-queueing) (docs, reviewed Oct 2026): immediate vs queued delivery, best-effort semantics.
- [Steering Running Agents](https://agentpatterns.ai/patterns/agent-design/steering-running-agents/) (AgentPatterns, reviewed Oct 2026): failure modes for corrections in orchestrator-worker setups.

### Peer-reviewed and published work

Venues below were confirmed on the publisher or conference page. The other papers in this doc are arXiv preprints whose peer-review status was not checked; the rest are lab blogs, docs and practitioner posts.

| Work | Venue | Relevance |
| --- | --- | --- |
| [Why Do Multi-Agent LLM Systems Fail?](https://neurips.cc/virtual/2025/loc/san-diego/poster/121528) (Cemri et al.) | NeurIPS 2025, spotlight poster | Failure taxonomy; disobeying the task specification is 11.8% of observed failures |
| [Evaluating Goal Drift in Language Model Agents](https://ojs.aaai.org/index.php/AIES/article/view/36541) (Arike et al.) | AIES 2025 (AAAI/ACM), published 15 Oct 2025 | All models drift; drift rises with context length; scaffolded Claude 3.5 Sonnet stays on goal past 100k tokens |
| [Agentic Context Engineering](https://arxiv.org/abs/2510.04618) (Zhang et al.) | ICLR 2026 | Itemized delta updates against brevity bias and context collapse |
| [Inherited Goal Drift](https://arxiv.org/html/2603.03258) (Menon et al.) | ICLR 2026 workshop (Lifelong Agents), not full conference | Drift transfers through inherited trajectories; one stock-trading environment plus a brief triage test, so generalization is unproven |

Confirmed on the conference page as an ICLR 2026 oral: [LLMs Get Lost In Multi-Turn Conversation](https://arxiv.org/abs/2505.06120v1) (Laban et al., May 2025), which found a 39% average drop from single-turn to multi-turn performance and that models "get lost and do not recover". A Springer chapter titled ["Handoff Hallucinations: Taxonomy, Benchmark, and Mitigation for Multi-agent Pipeline Failures"](https://link.springer.com/chapter/10.1007/978-3-032-31319-5_22) appears in search results, but the page could not be read, so it is not summarized here.

### High-star GitHub repositories

Star counts come from page copies retrieved between 28 Oct and 3 Nov 2026 and will have moved. The GitHub API was not available in this session, so these are not live figures.

| Repository | Stars | What it does for intent preservation |
| --- | --- | --- |
| [github/spec-kit](https://github.com/github/spec-kit) | about 145.5k | Per-project "constitution" of principles applied to every feature, plus `.specify/memory` for persisted artifacts. Closest open-source match to the pinned-constraints pattern |
| [mem0ai/mem0](https://github.com/mem0ai/mem0) | 68.1k | Persistent memory layer for agents. Its approach scored 42.5% compliance on corrections in the [TRACE](https://arxiv.org/html/2606.13174v1) diagnostic, below compiled rules |
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | 44.0k | Durable execution and persisted state for long-running agents; the state schema is where an Intent Record would live |
| [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | 30.4k | Handoffs with `input_filter` and `input_type`; default is full-history pass-through, which carries inherited drift |
| [letta-ai/letta](https://github.com/letta-ai/letta) | 25.4k | Stateful agents with self-editing memory; relevant to the durable memory thread |
| [google/adk-python](https://github.com/google/adk-python) | 22.0k | Session events, compaction events and `include_contents` scoping for sub-agent handoff |

These repos supply mechanisms, not intent guarantees. None of the pages read describes pinning constraints against compaction or version-checked propagation to workers, so those patterns remain our design work.

Still unread after a second attempt, because of the fetch service's rate limit, and not cited: [AI Guardrail Survival under Single-Cycle Agentic Self-Summarization](https://arxiv.org/pdf/2608.11392v1) (Aug 2026), which looks directly relevant.

---

<a id="source-12"></a>

## Appendix 12. Result synthesis

Result synthesis: merging, deduplicating and
reconciling child outputs
 Dec 9, 2026 · ​Jon Redeker · TurboGoost research, concept: "How are child outputs
merged, deduplicated and reconciled on the way back up?"


Short answer
Synthesis should pick and verify rather than blend, and it should count independent
sources rather than agent statements. The best 2026 evidence says three things. First,
selecting the best child output with a strong, independent judge beat free-form synthesis
on all 42 tasks in one study (Maryanskyy et al., rev. Jul 2026). Second, aggregators over-
count restated evidence: a forwarded copy counts for 0.06–0.42 of a fresh reading (Gao
et al., 5 Oct 2026), and naive aggregation's 95% interval coverage fell from 0.94 to 0.26
when 32 reports shared one root (Bara, Aug 2026). Third, when outputs are long
trajectories, an aggregator that can inspect and search them beat voting, final-answer
aggregation and summary aggregation (Lee et al., Apr 2026, v3 Aug 2026).

For TurboGoost: children return structured claims with provenance and evidence roots,
large artifacts go by reference, dedup works on evidence ancestry rather than text
similarity, and conflicts are resolved by a verifier or escalated, never silently averaged
away. Evidence strength is mixed: most results are single-paper, small-scale or synthetic,
and are flagged in the source list.

Items not yet fully verified are listed under Needs further review, with the check each one
needs. Direct links to every paper and repo are in the reference list just before it.


Critical lessons and patterns
The ten findings below reduce to seven lessons. Strength: strong means a controlled
study with numbers; moderate means one study or one production system; weak means
synthetic data, an abstract, or a product description. Nothing here rates strong, because
every study is a single paper with LLM judges.




                                                                                             1 / 14
#   Lesson                        Pattern for TurboGoost        Strength

1   Picking a candidate with an   Adopt: select, then repair.   Moderate: one study, 210
    independent judge beat        Avoid: a lead agent           runs, judge caveats
    free-form synthesis (0.810    rewriting child outputs
    vs 0.179 win rate). The       from scratch.
    authors call the selector
    the bottleneck, as a
    hypothesis.

2   Aggregators count a           Adopt: claims cite earlier    Moderate: four models,
    restated claim as 0.06–0.42   readings by id instead of     controlled logs
    of a new one, so agents       restating them. Avoid:
    repeating each other look     counting agents or
    like corroboration.           statements as evidence.

3   Text-similarity dedup         Adopt: dedup by evidence      Weak: synthetic, one
    cannot tell copies from       root. Avoid: embedding-       task, small model
    independent sources.          threshold dedup as the
    Evidence ancestry can.        main method.

4   Replicas of one model         Adopt: vary model family      Moderate: two separate
    share errors (correlation     across parallel attempts.     results agree
    about 0.72), and a same-      Avoid: N samples from one
    family team with a judge      model counted as N votes.
    scored near chance
    (0.512).

5   Majority vote hides correct   Adopt: surface                Moderate: small models,
    minorities (0.00% on the      disagreement and audit        math and QA tasks
    minority-correct subset;      only the divergence
    0.496 win rate on a diverse   points. Avoid: majority
    team).                        vote as the default
                                  reconciler.

6   For long trajectories, an     Adopt: store traces and       Moderate: three open
    aggregator with search        give the aggregator           models, 100–155 question
    and read tools beat the       inspect tools. Avoid:         subsets, LLM judges
    best final-answer baseline    compressing every
    by 2.4–5.3 points at about    trajectory into a summary
    5.7% overhead. Summary        first.
    aggregation cost 41%.




                                                                                           2 / 14
 #      Lesson                       Pattern for TurboGoost          Strength

 7      Passing references beats     Adopt: by-reference             Weak to moderate:
        passing payloads, and        artifacts, a single reducer     vendor blog and one
        shared stores contradict     for shared state, and an        production service
        themselves: detection was    explicit conflict log. Avoid:
        0.490 unless both writes     several writers on one key
        were admitted.               with no merge rule.


Two cautions. First, measure TurboGoost's own merge step on its own tasks before
trusting any number above. Second, most papers study voting or selection of whole
answers, not the merge of partial results from different subtasks, which is the main
TurboGoost case. That gap is in the open questions.


Key findings
 1. Selection beats synthesis, if the selector is good. In 210 runs over 42 tasks, a diverse-
    model team with judge selection reached a 0.810 bias-corrected win rate against a
    single-call baseline. Single-round synthesis reached 0.179, and a same-family team
    with a judge sat near chance at 0.512. The authors call the selector the bottleneck, and
    say that is a hypothesis. Majority vote on the diverse team scored 0.496, which erased
     the diversity benefit (Maryanskyy et al.). Caveats: single-round pipelines, judge and
     agent overlap, and independent-judge re-scoring cut win rates 53–67% while keeping
     rank order.
 2. Count sources, not statements. Four models from three providers treated a
    forwarded copy as 0.06–0.42 of a new reading. A one-paragraph declaration of what a
    copy contributes pushed the weight to 0.08 or less on controlled logs. A rule that
     agents reference earlier readings instead of restating them cut early over-
     commitment from 11.2% to 1.1% while keeping genuine corroboration (Gao et al.,
     abstract confirmed on arXiv, full text unread).
 3. Text-similarity dedup cannot separate copies from corroboration. Identical reports
    can come from one source or from independent ones, and no content-only rule
    distinguishes them. A rationale-embedding dedup moved its cluster count by +1.425
     for pure rewording but only +0.040 for a fourfold change in true ancestry.
     Provenance-aware aggregation restored coverage to about 0.94–0.95. This is
     synthetic, single-task and Haiku-class (Bara).




                                                                                           3 / 14
4. Replicas of one model share errors. Extraction errors from replicate runs of the same
   model correlated at about 0.72, so more samples from one model give less than their
  count suggests (Bara). This agrees with the same-family result in finding 1.
5. Keep disagreement visible, then audit it. AgentAuditor merges agent traces into a
   shared reasoning tree, so agreement forms shared paths and disagreement becomes
  branch points that an auditor judges. Gains were about 3% over majority vote on
  average, with up to 5% in the abstract; the paper's own figures are slightly
  inconsistent, and tests used small 3B–8B models (Yang et al., Feb 2026). On the
  GSM8K minority-correct subset, majority vote scored 0.00%, LLM-as-judge 6.70%
  and AgentAuditor 65.35%.
6. Aggregators should be agents that can look inside trajectories. AggAgent treats
   parallel rollouts as an environment with inspect and search tools. With 8 parallel
  rollouts it averaged 47.9, 55.8 and 57.3 across six benchmarks for three open models,
  against 42.6, 52.8 and 54.9 for the best baseline (final-answer aggregation). Gains
  reach 5.3 points on average and 10.3 on two deep-research tasks. Overhead was about
  5.7%, versus 41% for summary aggregation. Its tools are get_solution,
  search_trajectory, get_segment and finish. Caveats: 100–155 question subsets and
  LLM judges (Lee et al.; full method read, last ~10% of the page unread).
7. Pass references, not payloads. Anthropic's research system returns findings to a lead
  agent that synthesizes and then runs a separate citation pass. Its appendix describes
  subagents writing to external storage and passing lightweight references, to avoid
  the "game of telephone" and the token cost of copying outputs through history. Token
  usage explained about 80% of BrowseComp variance, and multi-agent runs used
  about 15× chat tokens (Anthropic, Jun 2025).
8. Intermediate aggregation tiers work in deep research. One pipeline has parallel
   readers extract citation-tagged evidence, an aggregator merges it into per-task mini-
  reports (deduplicating and resolving conflicts), and a writer composes the final
  report. Prompt optimization lifted ScholarQA-CS from 0.513 to 0.705 with GEPA. One
  domain, small set, no significance tests; arXiv preprint submitted 3 Apr 2026, no
  venue named (Câmara et al.).
9. Shared memory needs governance, and conflict detection is weak. A production
  memory service for agent fleets found contradiction detection of 0.490 overall, but
  1.000 when both conflicting writes were admitted. Semantic search leaked cross-fleet
  rows at 0.439 after direct reads were fixed. One service, one tenant (Margalit et al.,
  Jun 2026).




                                                                                           4 / 14
10. Product practice: subagents return summaries, teams share a task list. Claude Code
    subagents return a result to the caller, while agent teams use a shared task list,
   mailboxes, and idle notifications carrying the teammate's final answer. The docs say
   each teammate owns separate files to avoid overwrites, and suggest adversarial
   teammates for competing hypotheses (Claude Code docs, read Dec 2026).


Competing approaches

Approach         How it works       Strengths           Weaknesses          Evidence

Lead-agent       Lead reads child   Simple; flexible;   Loses detail,       Anthropic
free synthesis   summaries and      standard in         double-counts       2025;
                 writes the         products            copies, 0.179 win   Maryanskyy
                 merged answer                          rate in one test

Majority vote    Most common        Cheap; no judge     Erases diversity    Maryanskyy;
                 final answer       needed              gains; 0.00% on     Yang
                 wins                                   minority-correct
                                                        cases

Judge            Independent        0.810 win rate      Quality capped      Maryanskyy
selection        judge picks the    with diverse        by the judge;
                 best candidate     team; cost          judge bias; no
                                    scales with         merging of
                                    candidates          partial wins

Reasoning-       Merge traces,      Cheaper than        Tested on small     Yang
tree audit       judge only at      full judging;       models and
                 divergence         exposes where       math/QA
                 points             agents differ

Agentic          Aggregator         Keeps               Needs stored        Lee
aggregator       inspects and       trajectory          trajectories;
                 searches full      evidence;           abstract-level
                 trajectories       bounded cost        evidence only

Tiered           Readers, then      Compresses at       More stages to      Câmara
aggregation      per-task           each level;         tune; undated,
                 aggregator, then   citations survive   small benchmark
                 writer




                                                                                          5 / 14
 Approach         How it works        Strengths          Weaknesses           Evidence

 Provenance-      Weight reports      Fixes over-        Needs                Bara; Gao
 aware            by evidence root    confidence from    trustworthy
 aggregation      and dependence      copies             provenance;
                  model                                  synthetic
                                                         evidence

 Shared           Children write      Survives           Contradiction        Margalit
 governed         claims to a store   restarts;          detection 0.49
 memory           with scope, time,   auditable          unless both
                  provenance                             writes admitted

 By-reference     Children write      Avoids             Parent must read     Anthropic
 artifacts        files, return       telephone game     selectively;         2025
                  pointers            and token          needs a schema
                                      copying




Design patterns for TurboGoost
These are proposals built from the findings above, not tested results.

 1. Claim ledger return format. Each child returns a short structured result: claims, each
    with a confidence, an evidence root (URL, file, tool call id), and a status of observed,
    inferred or assumed. Large material is written as an artifact and returned by
    reference. Supported by findings 2, 3 and 7.
 2. Dedup by ancestry. Merge claims that share an evidence root and count them once.
    Do not merge by embedding similarity alone. Tell children to cite earlier readings
    instead of restating them. Supported by findings 2 and 3.
 3. Select, then repair. For competing candidate answers, run a verifier from a different
    model family to pick one, then patch it with verified claims from the losers. Do not
    rewrite from scratch. Supported by finding 1; the repair step is untested.
 4. Escalate on divergence. Cluster child answers; where they agree on evidence roots,
    accept. Where they split, send only the divergence point to a verifier or a stronger
    model, and if still unresolved, surface it to the person. Supported by finding 5.
 5. Inspectable trajectories. Keep each child's trace in storage, and give the aggregator
    search and read tools over it rather than pasting traces into context. Supported by
    finding 6.




                                                                                            6 / 14
 6. Tiered merge. Merge siblings in groups into a mini-report, then merge mini-reports.
    Keep the claim ledger across tiers so citations survive compression. Supported by
   finding 8.
 7. Single writer for shared state. Children propose writes; one reducer applies them,
    rejecting stale or conflicting ones and logging why. File or key ownership per child.
   Supported by findings 9 and 10.
 8. Diversity budget. When parallel attempts matter, vary the model family, not only the
    sampling temperature. A cheaper model from another family may be a useful extra
    candidate; the evidence is exploratory. Supported by findings 1 and 4.
 9. Final citation pass. A separate step checks that every claim in the merged output
    maps to a ledger entry. Supported by finding 7.


Overlaps with other concepts
   Context isolation (2), return path: the claim ledger and by-reference returns are the
   return path; the compression format is shared work.
   Verification and escalation (6): the judge, divergence audit and unresolved-conflict
   handoff to a person sit on the boundary.
   Evidence-driven replanning (5): a conflict or a low-coverage merge is a replanning
   trigger.
   Recursive decomposition (1): tiered merging mirrors the decomposition tree, so each
   level needs its own merge contract.
   Intent preservation (8): the merge must score claims against the recorded goal and
   constraints, not only against each other.
   Durable state, concurrency, security (new concepts): the reducer, shared memory
   governance and injected content in child outputs belong there.
   Harness-model interaction (7): selection can use a cheaper cross-family model, but
   the judge-quality threshold needs testing.


Open questions
   Does selection still beat synthesis on multi-step, tool-using work? The 42-task study
   used single-round pipelines.
   How good must a selector be? A pilot put the crossover near 0.567 (CI 0.48–0.65); it is
   a single estimate.




                                                                                            7 / 14
    How do we obtain trustworthy provenance when children are language models that
    can misreport their sources? The Bara paper leaves this open.
    Can claim ledgers be enforced at low cost by smaller models, and how much does the
    structure cost in tokens?
    Where is the line between a result safe to merge automatically and one that needs a
    person?
    Which sources are still partly unread? The last ~10% of the AggAgent page, the full
    text of Gao et al., the conclusion and limitations of the governed-memory paper, and
    every repo's source were not read.
    What merges partial results from different subtasks, as opposed to choosing among
    whole answers? I found no 2026 study that tests this directly.


High-star open-source repos
Star counts and last-push dates come from GitHub's search API on 2026-12-09. For three
repos I read the official docs rather than the code (listed below the table); the rest are
metadata only, so what they do with child outputs is unverified. I did not read any repo's
source.


 Repo                                 Stars    Last        Why it matters for result
                                               push        synthesis

 microsoft/autogen                    61,978   2026-11-    Multi-agent conversation
                                               12          framework; reducer and group-
                                                           chat patterns to inspect

 crewAIInc/crewAI                     61,641   2026-12-    Role-based crews with task
                                               09          outputs passed between agents

 mem0ai/mem0                          70,239   2026-12-    Shared memory layer; relevant to
                                               08          deduplication and conflicting
                                                           writes

 langchain-ai/langgraph               46,016   2026-12-    Graph state with reducers, the
                                               09          closest match to a single-writer
                                                           merge

 getzep/graphiti                      33,404   2026-12-    Temporal knowledge graph;
                                               08          handles facts that change or
                                                           conflict over time



                                                                                              8 / 14
 Repo                                 Stars     Last       Why it matters for result
                                                push       synthesis

 langchain-ai/deepagents              31,872    2026-12-   Planner, filesystem and
                                                09         subagents; by-reference returns

 openai/openai-agents-python          31,113    2026-12-   Agents-as-tools and handoffs;
                                                09         how a parent receives child
                                                           output

 letta-ai/letta                       25,687    2026-10-   Stateful agents with memory
                                                18         across runs

 google/adk-python                    22,601    2026-12-   Agent Development Kit with
                                                09         parallel and sequential agent
                                                           composition

 anthropics/claude-agent-sdk-         8,753     2026-12-   Subagent support in the SDK
 python                                         07         TurboGoost may build on

 SkyworkAI/DeepResearchAgent          3,570     2026-      Hierarchical deep-research
                                                05-04      system with a synthesis step

 aiwithremy/claude-skills-llm-        3,522     2026-      Five advisors with peer review, a
 council                                        04-26      lightweight selection pattern


Also checked after the rate limit cleared: gpt-researcher (31,113 stars, pushed 2026-11-28)
and open_deep_research (12,678 stars, pushed 2026-08-10), both deep-research agents
with a final report-writing step; behavior not inspected. togethercomputer/MoA (2,998
stars) was last pushed in January 2025, so it sits outside the date window and is left out of
the table.

What the official docs confirm, read 2026-12-09:

    LangGraph: state keys carry reducers, and the default reducer replaces the old value
    with the new one. Parallel nodes run in the same super-step, and with Send workers a
    reducer such as list concatenation merges their updates (graph API docs). The page
    does not say what happens when parallel nodes write one key with no reducer.
    Deep Agents: subagents run isolated by default, return one final report and cannot
    send several messages back. A fork mode inherits the parent's history, and async
    subagents support launch, check, update and cancel (overview). The page does not
    say how large outputs are handed back.




                                                                                               9 / 14
    OpenAI Agents SDK: as_tool returns the nested agent's final output to the parent,
    and custom_output_extractor can reshape or validate it. The only documented hook
    works on one sub-agent's result; nothing documented merges several (tools docs).

The lesson across all three: the frameworks give a single-result return path and a state
reducer, and leave deduplication, conflict resolution and provenance to the application.
TurboGoost has to build those itself.


Direct links to papers and repos
Papers (arXiv pages unless noted):

    Maryanskyy, Budnikov, Kaliyev, When Agents Disagree: arxiv.org/abs/2603.20324 (v2,
    21 Jul 2026)
    Gao et al., Copies or Sources?: arxiv.org/abs/2610.06192 (5 Oct 2026)
    Bara, Epistemic Sybil Resistance: arxiv.org/abs/2609.01873 (Aug 2026)
    Lee, Yen, Ye, Chen, Agentic Aggregation: arxiv.org/abs/2604.11753 (13 Apr 2026; v3 14
    Aug 2026)
    Margalit et al., Governed Shared Memory: arxiv.org/abs/2606.24535 (23 Jun 2026)
    Yang et al., AgentAuditor: arxiv.org/abs/2602.09341 (10 Feb 2026)
    Câmara, Slot, Zavrel, Self-Optimizing Multi-Agent Systems for Deep Research:
    arxiv.org/abs/2604.02988 (3 Apr 2026)
    Xiao et al., MASS-RAG: arxiv.org/abs/2604.18509 (20 Apr 2026)
    Anthropic, multi-agent research system: anthropic.com/engineering/multi-agent-
    research-system (13 Jun 2025)
    Claude Code agent teams docs: code.claude.com/docs/en/agent-teams

Repos (stars as of 2026-12-09):

    github.com/microsoft/autogen, 61,978
    github.com/crewAIInc/crewAI, 61,641
    github.com/mem0ai/mem0, 70,239
    github.com/langchain-ai/langgraph, 46,016
    github.com/getzep/graphiti, 33,404
    github.com/langchain-ai/deepagents, 31,872
    github.com/assafelovic/gpt-researcher, 31,113
    github.com/openai/openai-agents-python, 31,113



                                                                                           10 / 14
    github.com/letta-ai/letta, 25,687
    github.com/google/adk-python, 22,601
    github.com/langchain-ai/open_deep_research, 12,678
    github.com/anthropics/claude-agent-sdk-python, 8,753
    github.com/SkyworkAI/DeepResearchAgent, 3,570
    github.com/aiwithremy/claude-skills-llm-council, 3,522
    github.com/togethercomputer/MoA, 2,998 (last push Jan 2025, outside the window)


Needs further review
Every number in this doc came through a page fetcher that summarizes, not from reading
the PDFs myself. Before TurboGoost relies on a result, spot-check it against the paper.
Items below are the ones with a known gap.


 Item                             Gap                             Check needed

 Gao et al.                       Only the arXiv abstract         Read the method and the
                                  page read; full text unread.    four communication
                                  The earlier links in this doc   protocols; confirm 0.06–
                                  point to a third-party mirror   0.42 copy weight and
                                                                  11.2% to 1.1%

 Lee et al., AggAgent             Last ~10% of the page           Read the limitations; check
                                  unread; evaluation uses         the judge setup before
                                  100–155 question subsets        trusting the 2.4–5.3 point
                                  and LLM judges                  gain

 Maryanskyy et al.                The arXiv page says it          Confirm the venue and
                                  appeared in Applied             final numbers on the MDPI
                                  Sciences (MDPI) in 2026; I      page; compare v1 and v2
                                  did not find or open the
                                  journal page. Same-family
                                  judge and agent overlap

 Bara                             Preprint, no venue;             Re-run or find a replication
                                  synthetic data, one Haiku-      on real multi-agent logs;
                                  class model                     check the proof of
                                                                  Theorem 1




                                                                                             11 / 14
Item                           Gap                            Check needed

Margalit et al.                Last ~20% unread,              Read sections 9 and 10;
                               including limitations;         check whether the 0.490
                               vendor authors; one service    contradiction detection
                               on one tenant                  holds on other tenants

Yang et al., AgentAuditor      Abstract says up to 5% over    Reconcile the two figures;
                               majority vote, the body says   test on a larger model
                               about 3%; limitations not
                               seen; 3B–8B models only

Câmara et al.                  No venue; small benchmark;     Check the score table
                               no significance tests;         against the PDF
                               figures from a summarized
                               fetch

Xiao et al., MASS-RAG          Used as background only;       Read the results tables if
                               gains not checked; no          the multi-view synthesis
                               venue                          pattern is adopted

Anthropic blog                 June 2025, before the          Re-read the appendix on
                               favored window; read           by-reference returns and
                               through a summarizer           check for a newer post

Claude Code agent teams docs   Experimental feature;          Re-check before building
                               behavior depends on            on it
                               version

LangGraph, Deep Agents,        Read via a fetcher;            Test the behavior, or read
OpenAI Agents SDK docs         LangGraph page silent on       the source
                               same-key parallel writes;
                               Deep Agents page silent on
                               large-output handoff

All repos in the star table    Stars are as of 2026-12-09     Read the aggregation
                               and will drift. The "why it    code of each repo you plan
                               matters" column is my          to borrow from; re-pull star
                               inference from                 counts
                               descriptions; no source
                               code read. I left out
                               microsoft/agent-framework
                               because its star count
                               looked wrong (239)




                                                                                           12 / 14
 Item                             Gap                            Check needed

 gpt-researcher,                  Star counts only; I do not     Read the final-report step
 open_deep_research,              know how they merge
 DeepResearchAgent, llm-          outputs
 council skill

 Coverage                         I searched arXiv, lab blogs,   Run a proceedings search
                                  docs and GitHub. I did not     on aggregation, debate
                                  search conference              and mixture-of-agents
                                  proceedings (NeurIPS,
                                  ICLR, ACL, ICML 2026) or
                                  check citation counts




Sources
All fetched in this session (Dec 2026). Pages returned from stored copies, so "read"
means the fetched text, not necessarily the full paper.


 Date            Source                     Used for                Evidence flag

 Oct 2026        Copies or Sources?         Restated evidence       arXiv abstract
                 (Gao et al., arXiv         over-counted            confirmed (submitted
                 2610.06192)                                        5 Oct 2026); full text
                                                                    unread; link is a third-
                                                                    party mirror

 Aug 2026        Epistemic Sybil            Provenance-aware        Preprint; synthetic
                 Resistance (Bara, arXiv    aggregation             data, one small model
                 2609.01873)

 Aug 2026 (v3;   Agentic Aggregation        Aggregator over         Method, baselines and
 first Apr       (Lee, Yen, Ye, Chen,       trajectories            numbers read from the
 2026)           arXiv 2604.11753)                                  HTML paper; last ~10%
                                                                    unread; LLM judges,
                                                                    100–155 question
                                                                    subsets

 Jul 2026 (v2)   When Agents Disagree       Selection vs            Single study; authors
                 (Maryanskyy et al.,        synthesis               list overlap and judge
                 arXiv 2603.20324)                                  caveats




                                                                                               13 / 14
Date       Source                     Used for               Evidence flag

Jun 2026   Governed Shared            Memory governance,     Vendor authors; one
           Memory (Margalit et al.,   contradiction          service; last 20% of
           arXiv 2606.24535)          detection              page unread

Feb 2026   AgentAuditor (Yang et      Reasoning-tree audit   Small models; Abstract
           al., arXiv 2602.09341)                            and table figures
                                                             differ; conclusion read,
                                                             limitations section not
                                                             seen

Apr 2026   MASS-RAG (Xiao et al.,     Multi-view synthesis   Submitted 20 Apr
           arXiv 2604.18509)          agent                  2026; no venue named;
                                                             mixed results;
                                                             background only

Apr 2026   Self-Optimizing Multi-     Tiered aggregation,    arXiv preprint
           Agent Systems for          prompt optimization    submitted 3 Apr 2026,
           Deep Research                                     no venue named; no
           (Câmara et al.)                                   significance tests

Jun 2025   How we built our multi-    Lead synthesis, by-    Vendor engineering
           agent research system      reference returns      blog; fetched through a
           (Anthropic)                                       summarizer; predates
                                                             the favored window

Dec 2026   Orchestrate teams of       Subagent vs team       Product docs, read in
(docs,     Claude Code sessions       result flow            full; experimental
current)                                                     feature




                                                                                     14 / 14

---

<a id="source-13"></a>

## Appendix 13. Durable state and memory

Durable state and memory: how does work
survive failure and carry across runs?
As of ​Dec 9, 2026


Short answer
Work survives failure when every step boundary is journaled (inputs, outputs, side-effect
receipts, versions), and it carries across runs when the harness keeps raw records in an
external store and promotes only validated, versioned lessons into skills. Checkpointed
chat state alone does neither. Three rules follow for TurboGoost: (1) treat the run journal,
not the context window, as the source of truth; (2) wrap every mutating tool in an
idempotent, receipt-producing layer; (3) gate cross-run learning, because the 2026
evidence shows self-learned skills help only selectively and can collapse a run's score.


Critical lessons and patterns
Evidence strength: Strong = measured in a benchmark or profiling study; Moderate =
several independent practitioner or lab accounts, no controlled test; Weak = single source
or reasoning only. No source here is a confirmed peer-reviewed publication: all papers are
arXiv preprints, and I did not verify any venue.


 #      Lesson                 Evidence             Adopt                 Avoid

 1      A saved                Moderate: Diagrid    Append-only step      Treating chat
        checkpoint does        (vendor), Zylos,     journal; failure      history or a latest-
        not tell you which     Temporal (vendor),   detection and         state checkpoint
        side effects           Thoughtworks         restart outside the   as the recovery
        already ran, and                            agent process         log
        nothing restarts
        the run

 2      Mutating tools         Moderate:            Tool gateway with     Exposing raw
        must be                reasoning shared     idempotency keys      mutating tools to
        idempotent and         by Zylos, Diagrid;   and a receipt         the model
        leave receipts, or a   no experiment        check before any
        resume can repeat                           retry
        them




                                                                                                 1 / 13
#   Lesson                 Evidence               Adopt                  Avoid

3   Fresh sessions fail    Moderate:              Progress log plus      Free-form
    by overreaching,       Anthropic, Nov         git history; JSON      markdown status
    declaring victory      2025 (one lab, one     feature list the       files the model
    early, and marking     app)                   agent may only flip    may rewrite;
    work done                                     pass/fail; one         "done" claimed
    untested;                                     feature per            without a test
    structured                                    session; end-to-
    handoffs counter                              end checks
    this

4   Context resets         Moderate:              Make resets a          Hard-wiring reset
    versus                 Anthropic, Mar         switch; re-test per    logic tuned for
    compaction             2026                   model release and      one model
    depends on the                                remove parts that
    model; a harness                              are no longer
    fix can become                                needed
    dead weight

5   Memory failures        Strong-to-             Keep raw records;      Summarizing over
    come from the          moderate: profiling    filter, dedupe,        summaries;
    write path: stale or   study plus survey      version and            unfiltered auto-
    contradictory                                 contradiction-         save of
    records, drift from                           check on write;        reflections
    repeated                                      report cost beside
    summaries, one                                accuracy
    bad write polluting
    later steps

6   Learning skills        Strong for the risk,   Gate by validation,    Auto-injecting
    from your own          benchmark-             protect new skills     every learned skill
    runs is not reliably   specific:              during trial, retire   into every run
    positive and can       EvoClawBench           by measured utility
    collapse a model's                            (TrackRL, WikiSkill)
    score

7   Memory is an           Weak-to-moderate:      Provenance on          Letting one
    attack surface         survey, abstract       every record,          agent's output
    across write,          only, no               versioned stores,      become another's
    store, retrieve,       experiments            rollback               trusted memory
    share and rollback                                                   unchecked




                                                                                               2 / 13
 #       Lesson                Evidence                Adopt              Avoid

 8       Replay diverges       Weak: Zylos only        Version and hash   Resuming old
         when model,                                   these in each      runs on a newer
         prompt or tool                                journal entry      harness without a
         schema changes                                                   version check


Single most important pattern: the journal is truth, the context window is a view of it, and
long-term memory and skills are separate stores with their own admission gates.

Caveat on lesson 6: TrackRL trains a small model with reinforcement learning on ALFWorld
and AppWorld, and WikiSkill reports gains on five benchmarks. Neither tests a coding
harness, so the size of the gain for TurboGoost is unproven.


Key findings
 1. Checkpointing is not durable execution. A checkpoint records where a run stopped;
     it does not say which side effects already happened, nor restart the run. Diagrid's
     example is a crash mid-refund that a naive restart pays twice (Diagrid, Aug 2026).
     Vendor source, so the framing is promotional, but the failure mode is real and echoed
     independently (Zylos, Apr 2026).
 2. Replay boundaries are LLM calls, tool calls, shell, file writes, approvals and
    outbound messages. Record their results and return them on recovery, so a 10-step
     run failing at step 9 pays for step 9 only (Diagrid; Zylos).
 3. Replay breaks when versions drift. Hash model, prompt, tool schema, retrieval
    snapshot and policy versions into the journal; add one run-level retry budget to stop
    nested-retry storms (Zylos).
 4. Durability is becoming a default. Thoughtworks Radar put "ignoring durability in
     agent workflows" under Caution in April 2026 and advises starting with the
     framework's native durability (Thoughtworks). Temporal's Agent Harness (Aug 2026,
     explicitly early) wraps existing agent SDKs in an event-sourced workflow (Temporal).
 5. Across context windows, files and handoffs carry state. Anthropic's long-running
    app harness used files for inter-agent contracts, git for versioning, and structured
    handoff artifacts on context reset. Resets fixed "context anxiety" on Sonnet 4.5; Opus
     4.5 largely removed the need, so the harness dropped them (Anthropic, Mar 2026).
     Handoff design is model-dependent and should be re-tested per model.




                                                                                              3 / 13
 6. Memory is a systems workload, not just an accuracy problem. Construction (the
    write path) dominates lifecycle cost; per-session construction spans about 1 ms to
   about 10 s across systems, no system forgets by default, and async construction
   serves stale memory (Omri et al., no date on the page).
 7. Memory failure modes are write-side. Staleness, summarization drift, self-reinforcing
   wrong reflections and schema drift all stem from unfiltered writes.
   Recommendations: keep raw records, filter, dedupe and version on write, and report
   cost beside accuracy (survey, Mar 2026). A multi-session agentic benchmark drops
   near-perfect LoCoMo scorers to 40-60% (same survey).
 8. Learning across runs is selective and needs lifecycle control. EvoClawBench found
   the same skill mechanism lifting one model (90.97% to 94.50%) and wrecking others
   (77.77% to 0.99%) (EvoClawBench, Jun 2026). Managed libraries do better: TrackRL
   admits skills only if novel, protects them during incubation, and retires or removes
   them by measured utility (TrackRL, Oct 2026); WikiSkill keeps raw traces immutable,
   gates each skill change on validation, and rolls back rejects (WikiSkill, 2026). In
   WikiSkill, a 9B model with skills (47.4%) beat a 27B without (39.4%), which bears
   directly on cheap-model harnessing.

Second-pass findings:

   Long-running coding agents fail in three repeatable ways: overreaching in one
   session, declaring the project done early, and marking features complete untested.
   Anthropic's fix was an initializer agent, a progress log, git commits, and a JSON
   feature list agents may only flip from failing to passing, chosen because the model
   rewrote Markdown more readily (Anthropic, Nov 2025).
   Checkpointers differ in what they cover. Temporal says LangGraph checkpoints
   state but the run still lives in one process, so another system must detect the death
   and restart it (Temporal, Jul 2026, vendor source). Microsoft's Durable Task page says
   every state transition is checkpointed and completed LLM calls are not repeated, but
   it states no determinism rules, and its Agent Framework extension is in preview
   (Microsoft Learn, May 2026).
   Memory has a security lifecycle. The memory security survey frames attacks across
   six phases, Write, Store, Retrieve, Execute, Share and Propagate, Forget and Rollback,
   and proposes provenance, versioning and policy-aware retention (Lin et al., Apr 2026,
   abstract only).




                                                                                          4 / 13
Competing approaches

Approach           What survives     Side-effect    Cost /             Best for              Evidence
                   a crash           safety         complexity

Chat-history or    Conversation      None;          Lowest             Short, read-only      Zylos
session            only              unknown                           tasks
persistence                          which
                                     actions ran

Framework          Graph state at    Weak; code    Low                 Pause and             Zylos,
checkpointer       last step         before an                         resume, human         Thoughtworks
(state per step,                     interrupt may                     approval
e.g.                                 re-run
LangGraph)

Workflow           Full step         Strong if      Extra              Long, costly, side-   Temporal,
engine with        history;          tools are      infrastructure;    effecting runs        Diagrid
journal and        completed         idempotent     determinism
replay             steps return                     rules
(Temporal,         recorded
Restate,           results
Diagrid, Azure
Durable Task)

Files + git +      Work product      Git gives      Cheap; relies on   Coding and build      Anthropic
handoff            and next steps    rollback; no   handoff quality    tasks over many
artifacts          across context    receipts                          context windows
(Anthropic         resets
harness)

Cross-run          Facts and         n/a            Write path         Personalization,      Omri et al.,
memory store       experience                       dominates cost;    recurring work        survey
(vector, graph,    across sessions                  no forgetting by
agentic)                                            default

Managed skill      Distilled         n/a            Needs validation   Repeated task         TrackRL,
library with       procedures                       set and utility    families              WikiSkill,
gating                                              tracking                                 EvoClawBench




Design patterns for TurboGoost
These are proposals drawn from the sources above, not tested designs.

 1. Append-only run journal as source of truth. Stable run_id and step_id ; per step:
    inputs, outputs, versions (model, prompt, tool schema, policy), approvals, receipts,
    errors. Context windows are rebuilt from it (Zylos).



                                                                                                            5 / 13
 2. Idempotent tool gateway. The model never sees raw mutating tools. Each call records
   intent, runs with an idempotency key, stores a receipt, and checks it before any retry
   (Zylos; Diagrid's refund case).
 3. Scope-local journals for nested scopes. Each child scope owns its own journal and
    returns a result plus receipt references; the parent journals only the result. Resuming
   re-enters at the deepest unfinished scope. This is an inference from the journal model,
   not found in a source.
 4. Structured handoff artifact per scope or context reset. Goal, constraints, decisions
   with rationale, done and next, open risks, file and commit pointers. Keep it as a file
   under version control (Anthropic). Make resets optional and re-test per model, since
   Opus 4.5 made them unnecessary.
 5. Hash-bound approvals. Persist approver, time, expiry and a hash of the exact artifact
    reviewed; re-ask if the artifact changed (Zylos).
 6. Three stores, three lifetimes. Run state (journal, discarded after audit window),
    project memory (raw records plus filtered, deduped, versioned facts), and skills
   (validated procedures). Never promote straight from trace to skill (survey).
 7. Gated skill promotion with retirement. Propose a skill from failed or expensive
    traces, admit only if novel, hold in incubation, A/B against no-skill, roll back on
   regression, retire once the model internalizes it or utility drops (TrackRL, WikiSkill).
   Measure per model and per harness, because EvoClawBench shows large negative
   swings (EvoClawBench).
 8. Memory writes off the critical path. Treat construction as background work with
    admission control, and flag memory as stale until consolidated (Omri et al.).
 9. Chaos-test recovery. Kill the run after an LLM response, after an external success but
    before the local write, after approval but before the action, and during outbox publish
   (Zylos).
10. Run-level retry budget and a redaction policy for journals, since full traces can leak
    prompts, secrets and user data (Zylos).


Overlaps with other concepts
   Intent preservation (8): handoff artifacts and the journal are the storage layer for
   goals, constraints and rationale; that thread owns what goes in them.
   Context isolation (2): the return path from a child scope is a journaled result plus
   receipts.




                                                                                              6 / 13
    Recursive decomposition (1) and adaptive orchestration (3): resume must work
    when the scope tree changed mid-run, so the journal needs a plan-version field.
    Evidence-driven replanning (5): replanning appends to the journal rather than
    rewriting it, so earlier decisions stay auditable.
    Verification and escalation (6): hash-bound approvals and durable human pauses sit
    here.
    Harness-model interaction (7): WikiSkill's small-model uplift and Anthropic's reset
    findings are harness-for-cheap-model evidence.
    Concurrency, budgets, observability, security (new concepts): write ownership of
    shared stores, retry and cost budgets, journals as traces, and memory poisoning (see
    the memory security survey, abstract read in second pass: its framework covers six
    lifecycle phases, Write, Store, Retrieve, Execute, Share and Propagate, Forget and
    Rollback).


Open questions
    Does replay of LLM calls stay correct when the model, prompt or tool schema
    changes mid-run, or should a version change force a fresh scope?
    How should journals and memory be shared by parallel agents without write
    conflicts? No opened source covers this well.
    What validation set can gate skill promotion for open-ended coding work, where
    WikiSkill-style benchmarks do not apply?
    Is a workflow engine worth its infrastructure for TurboGoost, or is a journal plus
    idempotent gateway in the harness enough? No source compares them head to head.
    How do corrections made by a person mid-run enter the journal and any promoted
    memory?
    Which memory-poisoning defenses actually work? The security survey proposes
    provenance, versioning, policy-aware retention and a five-primitive governance
    framework, but its abstract reports no experiments and the body was not read.


High-star open-source repos
Star counts are from GitHub search on 2026-12-09. Only repo metadata (stars, last push,
description) was read, not the code, so treat the notes as unverified. Direct reads of the
repos were blocked in this session.




                                                                                             7 / 13
Stars     Repo                      Last       Relevance
                                    push

319,606   affaan-m/ECC              2026-12-   Agent harness with skills, instincts,
                                    07         memory; very popular, quality unknown

83,451    ruvnet/ruflo              2026-12-   Multi-agent swarm harness;
                                    08         coordination angle

70,239    mem0ai/mem0               2026-12-   Memory layer; the system profiled in the
                                    08         Omri et al. paper

66,867    hindsightai/hindsight     2026-12-   "Agent memory that learns"
                                    09

46,016    langchain-ai/langgraph    2026-12-   Checkpointed graph state; durable
                                    09         execution is a cited feature

43,397    volcengine/OpenViking     2026-12-   Context database unifying memory and
                                    09         knowledge

33,405    getzep/graphiti           2026-12-   Temporal knowledge graphs for agent
                                    08         memory

32,558    conductor-oss/conductor   2026-12-   Durable workflow and agent
                                    09         orchestration

25,687    letta-ai/letta            2026-10-   Stateful agents with self-managed
                                    18         memory; MemGPT lineage

14,547    lsdefine/GenericAgent     2026-12-   Self-evolving agent that grows a skill
                                    08         tree

12,606    MemTensor/MemOS           2026-12-   Memory OS for agents
                                    08

4,799     restatedev/restate        2026-12-   Journal-based durable execution engine
                                    08

3,988     letta-ai/letta-code       2026-12-   Coding agent that self-improves with
                                    08         experience

1,734     dbos-inc/dbos-transact-   2026-12-   Postgres-backed durable workflows;
          py                        09         lightweight alternative to a separate
                                               engine




                                                                                          8 / 13
Second-pass additions, same date and method: microsoft/autogen 61,978 stars;
crewAIInc/crewAI 61,641; temporalio/temporal 24,961; EverMind-AI/EverOS 14,078
(portable Markdown-native memory layer). Stars signal attention, not correctness:
several of the highest-star repos are broad harness bundles, so any adoption needs a
code read first.


Direct links: papers and repos
Papers (all arXiv preprints; abstract pages):


 Paper                                                    Link

 TrackRL: Trackable Skill Library Lifecycle               arxiv.org/abs/2610.25126
 Management for Agentic RL

 WikiSkill: Compiling Agent Experience into Skills        arxiv.org/abs/2608.27454

 Agent Memory: Characterization and System                arxiv.org/abs/2606.06448
 Implications of Stateful Long-Horizon Workloads

 EvoClawBench: Can Agents Learn Reusable Skills           arxiv.org/abs/2607.09711
 from Their Own Runs?

 Memory for Autonomous LLM Agents:                        arxiv.org/abs/2603.07670
 Mechanisms, Evaluation, and Emerging Frontiers

 A Survey of Agent Memory in the Second Half              arxiv.org/abs/2602.06052

 A Survey on the Security of Long-Term Memory in          arxiv.org/abs/2604.16548
 LLM Agents


Repos (GitHub, star counts as of 2026-12-09):


 Repo                           Link                                       Stars

 affaan-m/ECC                   github.com/affaan-m/ECC                    319,606

 ruvnet/ruflo                   github.com/ruvnet/ruflo                    83,451

 mem0ai/mem0                    github.com/mem0ai/mem0                     70,239

 hindsightai/hindsight          github.com/hindsightai/hindsight           66,867

 microsoft/autogen              github.com/microsoft/autogen               61,978



                                                                                       9 / 13
 Repo                        Link                                      Stars

 crewAIInc/crewAI            github.com/crewAIInc/crewAI               61,641

 langchain-ai/langgraph      github.com/langchain-ai/langgraph         46,016

 volcengine/OpenViking       github.com/volcengine/OpenViking          43,397

 getzep/graphiti             github.com/getzep/graphiti                33,405

 conductor-oss/conductor     github.com/conductor-oss/conductor        32,558

 letta-ai/letta              github.com/letta-ai/letta                 25,687

 temporalio/temporal         github.com/temporalio/temporal            24,961

 lsdefine/GenericAgent       github.com/lsdefine/GenericAgent          14,547

 EverMind-AI/EverOS          github.com/EverMind-AI/EverOS             14,078

 MemTensor/MemOS             github.com/MemTensor/MemOS                12,606

 restatedev/restate          github.com/restatedev/restate             4,799

 letta-ai/letta-code         github.com/letta-ai/letta-code            3,988

 dbos-inc/dbos-transact-py   github.com/dbos-inc/dbos-transact-py      1,734




Needs further review
Nothing below has been checked beyond a summary or a search result. Do not build on
these without the listed check.


 Item                        What is unverified               Check needed

 All 7 papers above          Venue; peer-review status;       Open each arXiv page; look
                             every page was read as a         up the venue or acceptance;
                             fetch-tool summary, not the      read the method and results
                             raw text                         sections

 WikiSkill, Omri et al.      Publication dates (inferred      Confirm the submission
 memory profiling            from arXiv IDs and cited         dates on arXiv; recheck the
                             works); WikiSkill's 63.3% and    results tables
                             68.1% results




                                                                                            10 / 13
Item                      What is unverified               Check needed

TrackRL                   Last 20,000 characters           Read the limitations; judge
                          unread; results use a 4B         whether the gains apply to an
                          model trained with RL on         inference-only coding
                          ALFWorld and AppWorld            harness

EvoClawBench              The collapse numbers (77.77%     Read the setup and failure
                          to 0.99%) could reflect          analysis; reproduce one case
                          runtime or harness bugs, not
                          skills

Security survey           Abstract only; its five          Read the full paper
                          governance primitives are
                          unnamed in what I read

Diagrid, Temporal,        Vendor claims, no                Test one engine against a
Microsoft pages           benchmarks; Microsoft's page     crash-recovery scenario of
                          is silent on determinism rules   our own

Zylos article             Third-party synthesis; its       Verify each recommendation
                          recommendations have no          against Temporal, Restate or
                          experiments behind them          LangGraph docs

Anthropic posts (Nov      First-party experience, not      Re-read the current text; test
2025, Mar 2026)           controlled tests; Mar 2026       the handoff pattern on a
                          page was modified Oct 2026,      TurboGoost task
                          so the text may have changed

Thoughtworks Radar        Short; its ring and date came    Open the entry and check
entry                     from a summary                   the current ring

All 14 star-count repos   Stars and descriptions only;     Read each README and
and the 4 added ones      code, license, maintenance       recent commits; re-pull the
                          and quality not read; counts     stars before citing
                          change daily; direct reads
                          were blocked

Highest-star harness      Likely broad bundles; whether    Read how they store state
repos (ECC, ruflo)        they implement durable state     before treating them as
                          at all is unknown                references

Parallel-agent write      No source found                  Handled by the concurrency
conflicts                                                  thread




                                                                                          11 / 13
Sources
All were opened via a fetch tool that returns a model-written summary of the page, not
the raw text, so read them as secondary extractions. Dates are as the page or arXiv ID
shows.


 Date                 Source                               Note

 2026-10-18           TrackRL: skill library lifecycle     Preprint; ALFWorld and
                                                           AppWorld results; last 20k
                                                           characters unread

 2026-08-28           WikiSkill                            Preprint, Google Research; page
 (approx., from ID)                                        shows no date, so the date is
                                                           inferred from the listing title

 2026-08-20           Temporal Agent Harness               Vendor blog; self-described
                                                           early, no benchmarks

 2026-08-14           Diagrid: checkpointing vs durable    Vendor marketing; claims
                      execution                            unverified

 2026-06 (approx.)    Agent Memory: Characterization       Preprint; no date on page, ID
                      and System Implications              suggests June 2026; profiling of
                                                           10 systems

 2026-06-23           EvoClawBench                         Preprint; mixed results; last 20k
                                                           characters unread

 2026-04-24           Zylos: durable execution for agent   Third-party blog; no primary
                      runtimes                             experiments, useful synthesis

 2026-04-15           Thoughtworks Radar: ignoring         Short practitioner entry
                      durability

 2026-03-24           Anthropic: harness design for        Lab engineering blog; modified
                      long-running apps                    Oct 2026

 2026-03-08           Memory for Autonomous LLM            Survey; last 20k characters
                      Agents (survey)                      unread

 2026-02 (v4 Aug      A Survey of Agent Memory in the      Survey; taxonomy only used
 2026)                Second Half                          lightly




                                                                                               12 / 13
 Date                  Source                              Note

 2026-04               Memory security survey              Abstract read in second pass
                                                           (v6, 2026-11-23); no experiments


Second pass opened the three results previously left unread; they are listed below.

Added in second pass (same caveat: summaries of the pages, not raw text):


 Date        Source                                 Note

 2026-07-    Temporal: LangGraph plugin             Vendor marketing; Public Preview; no
 16                                                 benchmarks

 2026-05-    Microsoft Learn: Durable Task for AI   Vendor docs; extension in preview;
 05          agents                                 silent on determinism rules

 2025-11-    Anthropic: effective harnesses for     Lab engineering blog; source of the
 26          long-running agents                    progress-file and feature-list pattern


Checks that did not add anything: the unread final 20,000 characters of EvoClawBench
and of the Mar 2026 memory survey were only task tables and references, so their text
was not missing findings. TrackRL and WikiSkill pages (last 20,000 characters of TrackRL)
remain only partly read. Venue: none of the papers was confirmed as peer-reviewed; treat
all as preprints.




                                                                                             13 / 13

---

<a id="source-14"></a>

## Appendix 14. Concurrency and coordination

# Concurrency and coordination: how parallel agents share state without conflict

TurboGoost research, concept 9 of 14 · Dec 9, 2026

## Short answer

Parallel agents do not share state safely by default. The 2026 literature treats this as a classic concurrency-control problem with one twist: an agent's read-to-write gap is minutes of LLM reasoning, so locks stall everyone and plain optimistic retries throw away expensive work. The designs that worked best in the sources reviewed combine four things: (1) declare write scope before starting and partition work so scopes do not overlap, (2) isolate execution (worktrees or per-agent shards), (3) commit through a short, version-checked gate that returns a diff to the loser, and (4) run a semantic check after merging, because textually clean merges still break (blind-merge interference in 105 of 108 constructed runs, [Xia et al., Sep 2026](https://arxiv.org/html/2609.25396)).

For TurboGoost the recommended default is **declared ownership + a version-checked commit gate + a test-gated merge queue**, with speculative repair (CoAgent-style) reserved for shared-state domains that have no natural partition.

Evidence quality is uneven. Most results are small preprints, most were read only through fetch summaries (dates were confirmed on arXiv listings in a second pass), and no source compares all approaches head to head. See the source list for flags.

## Critical lessons and patterns

Evidence scale used here: **Strong** = measured at scale or independently replicated; **Moderate** = measured in one study or one organization's production report; **Weak** = argument, tiny sample or constructed tasks. No lesson below reaches Strong, because every study is a single, mostly unreviewed preprint or a company self-report.

| # | Lesson | Evidence | What it means for TurboGoost |
| --- | --- | --- | --- |
| 1 | **Never hold a lock across LLM inference.** Cursor's lock-based coordination cut 20 agents to about 2-3 agents of throughput, and crashed holders broke it. | Moderate (one organization, [Cursor, 14 Jan 2026](https://cursor.com/blog/scaling-agents)), backed by Weak argument ([Tacnode](https://www.tacnode.io/post/multi-agent-concurrency-control)) | No ordinary-edit locks. Leases with fencing tokens only for rare exclusive resources. |
| 2 | **Declare write scope before work starts, and enforce it.** A planner with disjoint scopes and producer-first merge order reached 9/9 clean trees against 1/9 uncoordinated. | Moderate in simulation; Weak with live agents (small K, hand-declared scopes) ([Muku](https://arxiv.org/pdf/2610.07261), [Nikolaev](https://arxiv.org/pdf/2607.21909v1)) | Make a scope manifest a required output of decomposition. Check the planner's proposed scopes mechanically. |
| 3 | **Clean merges are not correct merges.** Patches passing alone failed together in 105 of 108 constructed runs; CRDT replicas always converged yet 5-10% of runs had semantic conflicts. Real mined PR pairs showed almost none. | Weak to Moderate: constructed tasks plus one preliminary manual check ([Xia et al.](https://arxiv.org/html/2609.25396), [Pugachev](https://arxiv.org/html/2510.18893v1)) | Always run the combined test set in a merge queue. Treat convergence as necessary, never sufficient. |
| 4 | **Isolation needs a gate; shared workspaces need mediation.** Unmediated "soft isolation" scored below a single agent (55.5 vs 57.2); worktrees plus a test-gated merge scored 63.3. A version-checked mediated workspace beat worktrees (46.2 vs 24.6 weighted). | Moderate each, from two separate preprints that were not compared with each other ([Geng and Neubig](https://arxiv.org/html/2603.21489), [Liu et al.](https://arxiv.org/html/2605.20563v1)) | Never let agents write a shared tree directly. Choose worktrees plus merge gate first; add a version-checked commit API when agents must see each other's progress. |
| 5 | **A rejection should teach, not just fail.** The agent that loses a write needs the current content, a diff and the list of stale dependencies, plus a short reservation to stop retry loops. | Weak to Moderate (one preprint, [Liu et al.](https://arxiv.org/html/2605.20563v1); the S-Bus 409 results are on a different workload) | Design the commit API's error payload as part of the agent's context. |
| 6 | **More agents is not better.** Four engineers beat eight on Commit0-Lite; Claude Code advises 3-5; Cursor's flat self-coordination made agents risk-averse until it added planner and worker roles. | Moderate ([CAID](https://arxiv.org/html/2603.21489), [Cursor](https://cursor.com/blog/scaling-agents)); vendor guidance ([Claude Code docs](https://code.claude.com/docs/en/agent-teams)) | Default concurrency cap of about 4, raised only with measured gains. Use hierarchy, not peer negotiation. |
| 7 | **File isolation does not isolate everything.** Agents still clash over APIs, configs, test environments and design decisions. | Weak (practitioner argument, [Villega](https://perevillega.com/posts/2026-06-08-one-agent-to-many/)) | Put non-file resources in the manifest too, and gate parallelism on an admission test. |

**Adopt**

- A scope manifest per work item, with an exact base version and declared produced and consumed contracts.
- Worktree or shard isolation, merged through one queue that runs the combined tests.
- A version-checked commit gate with a diff-bearing rejection, for any state agents share while running.
- Dependency-gated dispatch and a concurrency cap near four.
- A short contract note to dependent agents whenever a merge changes an interface they consume.
- Explicit reducers for shared structured state such as findings lists.

**Avoid**

- Locks or leases held across a model call for ordinary writes.
- Agents writing directly into one shared working tree.
- An agent acting as the merge integrator (Cursor dropped this role as a bottleneck).
- Relying on CRDT or textual merge success as proof of correctness.
- Peer-to-peer free-form negotiation as the main coordination channel.
- Scaling agent count before measuring conflict, rejection and retry rates.

## Key findings

1. **The problem is framed as concurrency control.** A June 2026 position paper maps multi-agent failures onto stale reads, lost updates and inconsistent outcomes, and argues concurrency control should be first-class ([Yang et al.](https://arxiv.org/abs/2608.18092)). It reports no experiments. A vendor post makes the same timing argument: classic mechanisms assume a short read-to-write gap, and agents spend seconds to minutes reasoning in it ([Tacnode, Oct 2026](https://www.tacnode.io/post/multi-agent-concurrency-control); vendor with a product in this space).
2. **Locks fail at scale.** Cursor's first design used a shared file with locks. With 20 agents, throughput fell to roughly two or three agents' worth, because agents held locks too long, crashed holding them, or skipped them. Cursor moved to optimistic checks, then to planners that create tasks and workers that execute without coordinating ([Cursor via ZenML summary](https://www.zenml.io/llmops-database/scaling-multi-agent-autonomous-coding-systems)).
3. **Version-checked writes plus a rich rejection beat worktree-only isolation in one study.** STORM mediates all file access, validates that every file an agent read is unchanged at write time, and returns the current content, a diff and the stale dependencies on rejection. On Commit0-Lite with Sonnet 4.6 it scored 46.2 weighted, against 24.6 for git worktrees and 20.7 for a single agent ([Liu et al., 2026](https://arxiv.org/html/2605.20563v1)).
4. **Worktree isolation plus merge gating also works, and soft isolation does not.** CAID gives each engineer a worktree, assigns only tasks whose prerequisites are merged, and merges after tests pass. Shared-workspace "soft isolation" scored 55.5 on PaperBench, below the single agent (57.2), while worktrees scored 63.3. Four engineers beat eight on Commit0-Lite, and wall-clock time was not substantially reduced ([Geng and Neubig, 2026](https://arxiv.org/html/2603.21489)).
5. **Declaring scope before writing is the strongest lever, when scope is accurate.** A scheduling planner that assigns disjoint file scopes and orders merges producers-first reached clean-tree success 9/9 in simulation, against 1/9 with no coordination and 4/9 with reactive detection. With live agents it reached 1.00 on contract migration for Opus 4.8 and GPT-5-Codex, and 0.60 for Haiku 4.5, against 0.00 for both baselines. Scopes were hand-declared, not inferred ([Muku, 2026](https://arxiv.org/pdf/2610.07261)). Claim Plane adds declared change intents with committed and contingent operations and fencing tokens, but its six-pair feasibility test is too small to compare ([Nikolaev, Jul 2026](https://arxiv.org/pdf/2607.21909v1)).
6. **Clean merges are not correct merges.** Patches that pass alone fail together when one changes an interface another relies on. A \~130-token description of the finished change cut synthetic interference from 2.50 to 0.04 and recovered 82% of constructed cases; mined real Django PR pairs showed almost no interference, so the constructed rates do not estimate real-world frequency ([Xia et al., Sep 2026](https://arxiv.org/html/2609.25396)). CRDTs show the same gap: CodeCRDT replicas always converged, yet an estimated 5-10% of runs had semantic conflicts ([Pugachev, Oct 2025](https://arxiv.org/html/2510.18893v1); [Meiklejohn, Dec 2026](https://christophermeiklejohn.com/ai/agents/mas-series/2026/12/06/mas-wave3-02-shared-memory-contradictions.html)).
7. **Speculative repair is a credible alternative for shared external state.** CoAgent fixes a serialization order at launch, applies writes in place, notifies affected readers, and lets the agent's LLM repair only invalidated steps, using registered inverse operations to undo misplaced writes. It stayed within 5% of serial correctness with a 1.4x speedup and near-serial token cost on ten contended workloads ([Lyu et al., Jun 2026](https://arxiv.org/abs/2606.15376)).
8. **Read-set tracking can be automated, with limits.** S-Bus rebuilds an agent's read set from its HTTP GETs and rejects stale commits with a 409. It reports zero corruptions across 427,308 conflicts, but observed only 26.1% of reads in a single step, and it hurt single-shard collaborative writing ([Khan, 2026](https://arxiv.org/html/2605.17076v1); May 2026, v2 on 22 May; page read in part).
9. **Production tools lean on ownership and file-locked claiming.** Claude Code agent teams use a shared task list with file-locked claiming and dependency blocking, and advise that each teammate own a different set of files. Same-file edits and highly dependent work are explicitly better handled by a single session ([Claude Code docs, read 9 Dec 2026](https://code.claude.com/docs/en/agent-teams)).
10. **Non-file conflicts are not covered by file isolation.** Agents can still clash over a shared API, configuration, a test environment or architectural choices; review capacity is the scarce resource ([Villega, Jun 2026](https://perevillega.com/posts/2026-06-08-one-agent-to-many/)).

## Comparison of approaches

Approaches are ordered from least to most runtime machinery. "Evidence" is the strongest result found, not a head-to-head comparison.

| Approach | How it prevents conflict | Strengths | Weaknesses | Evidence |
| --- | --- | --- | --- | --- |
| Pessimistic locks / leases | Block other writers for the whole think time; leases add expiry and fencing tokens | Simple and correct | Stalls on long inference; crashed holders; lost throughput | Cursor: 20 agents fell to about 2-3 agents of throughput ([ZenML summary](https://www.zenml.io/llmops-database/scaling-multi-agent-autonomous-coding-systems)) |
| Single-writer queue / integrator | One owner serializes writes per key or per merge | Easy to reason about | Throughput cap; bottleneck if the integrator is an agent | Cursor dropped its integrator role; Tacnode notes the cap ([Tacnode](https://www.tacnode.io/post/multi-agent-concurrency-control)) |
| Declared scope and ownership (partition up front) | Disjoint file or region scopes, merge order by dependency | Prevents most conflicts before any work; deterministic | Scope must be accurate; serializes overlapping work; hand-declared in studies | NP-Bench 9/9 clean trees vs 1/9 ([Muku](https://arxiv.org/pdf/2610.07261)); Claim Plane static 6/6 but all serialized ([Nikolaev](https://arxiv.org/pdf/2607.21909v1)) |
| Worktree isolation + merge gate | Each agent edits its own copy; merge only after tests | Easy with git; avoids in-flight overwrites | Conflicts surface late; merge-time repair is costly; does not catch semantic breaks alone | CAID +14.7 pts Commit0, +25.6 pts PaperBench vs single agent ([Geng and Neubig](https://arxiv.org/html/2603.21489)) |
| Optimistic version check with rich rejection | Reject a write if anything the agent read changed; return diff and stale dependencies; short reservation after rejection | Fine-grained; no blocking; loser repairs from a fresh baseline | Retries waste tokens under contention; file-level granularity; needs mediated tools | STORM 46.2 vs 24.6 (worktrees) on Commit0-Lite ([Liu et al.](https://arxiv.org/html/2605.20563v1)) |
| Automatic read-set capture (middleware) | Infer read sets from observed reads; reject stale commits | No agent code changes | Observes only part of reads (26.1% in one step); harmful in single-shard writing | Zero corruptions in 427,308 conflicts ([Khan](https://arxiv.org/html/2605.17076v1)); read in part |
| Speculative execution + LLM repair (saga) | Fixed serial order; in-place writes; notify readers; undo via inverse ops | Keeps parallelism and near-serial token cost | Needs undoable, footprint-declared tools; complex middleware | Within 5% of serial correctness, 1.4x speedup ([Lyu et al.](https://arxiv.org/abs/2606.15376)) |
| CRDT shared document + claim protocol | Merge concurrent edits automatically; claim TODOs by write-verify | Lock-free; no character-level merge failures | Convergence is not correctness; 5-10% semantic conflicts; quality scores lower | 600 trials, small tasks ([Pugachev](https://arxiv.org/html/2510.18893v1)) |
| Shared task list with claim locks, plus ownership advice | File lock on task claim; dependency blocking; humans or lead assign file ownership | Practical today; low machinery | Experimental; status can lag; ownership is advisory, not enforced | Vendor docs only ([Claude Code docs](https://code.claude.com/docs/en/agent-teams)) |
| Post-merge semantic check / change notes | Test-gated merge queue; describe finished changes to concurrent agents | Catches what text merges miss | Message condition assumes a complete description of a finished change | \~130-token message cut interference 98% (synthetic) ([Xia et al.](https://arxiv.org/html/2609.25396)) |

## Design patterns for TurboGoost

These are recommendations built from the findings above, not tested designs. Each names the evidence behind it.

1. **Write-scope manifest before dispatch.** Every work item declares files or regions it will write, contracts it consumes and contracts it produces, against an exact base commit. A deterministic planner admits compatible items, serializes overlaps and orders merges producers-first. Unknown overlap fails closed. (Basis: [Muku](https://arxiv.org/pdf/2610.07261), [Nikolaev](https://arxiv.org/pdf/2607.21909v1).) Since scopes were hand-declared in both studies, TurboGoost should have the planning agent propose scopes and enforce them mechanically.
2. **Single owner per resource, many readers.** One agent owns each file, shard or record for the duration of a task; others read only. This is the partition that S-Bus and Claude Code agent teams both assume ([Khan](https://arxiv.org/html/2605.17076v1), [docs](https://code.claude.com/docs/en/agent-teams)). Ownership should be enforced by the tool layer, since the Claude Code docs present it as advice.
3. **Isolated execution, mediated commit.** Agents run in worktrees or private shards and propose changes through a commit gate. The gate records the version of everything the agent read, rejects stale writes, and returns the current content, a diff since the agent's last read and the list of stale dependencies. After a rejection the agent gets a short reservation to avoid retry ping-pong. (Basis: [STORM](https://arxiv.org/html/2605.20563v1), [Tacnode](https://www.tacnode.io/post/multi-agent-concurrency-control): reason on a plain read, then commit through a short transaction.)
4. **Do not hold locks across inference.** Use leases with fencing tokens for the few cases that need exclusion (a migration, a shared environment), never for ordinary edits. (Basis: [Cursor's lock bottleneck](https://www.zenml.io/llmops-database/scaling-multi-agent-autonomous-coding-systems), Tacnode.)
5. **Dependency-gated dispatch.** Hand out only tasks whose prerequisites are already merged, and cap concurrency near three to five workers. (Basis: [CAID](https://arxiv.org/html/2603.21489): four beat eight; Claude Code docs recommend 3-5.)
6. **Contract notes on merge.** When an agent's change alters an interface, the merge step writes a short description of the finished change and delivers it to every agent whose work consumes it. (Basis: [Xia et al.](https://arxiv.org/html/2609.25396), where this is an oracle condition; generating it online is untested.)
7. **Test-gated merge queue as the last line.** Integrate one verified patch at a time and run the combined test set, because convergence and textual cleanliness do not imply correctness. (Basis: Xia et al., [CodeCRDT](https://arxiv.org/html/2510.18893v1), [Meiklejohn](https://christophermeiklejohn.com/ai/agents/mas-series/2026/12/06/mas-wave3-02-shared-memory-contradictions.html).)
8. **Reducers for non-file shared state.** For shared structured state (result lists, findings), give each key an explicit merge rule such as append-only. LangGraph parallel nodes need a reducer when they write the same key, and two overwrites of one key in one step raise an error ([LangGraph docs](https://docs.langchain.com/oss/python/langgraph/graph-api-state)).
9. **Speculative repair as an option, not the default.** Where state is external and cannot be partitioned (a cluster, a document set), adopt CoAgent's pattern: fixed order, in-place writes, notify readers, and require each mutating tool to register an inverse operation ([Lyu et al.](https://arxiv.org/abs/2606.15376)).
10. **Admission test before parallelizing.** Start parallel work only when there is a defined boundary, a known base, an observable completion condition, an integration owner and review capacity; otherwise run serially ([Villega](https://perevillega.com/posts/2026-06-08-one-agent-to-many/)).

## Overlaps with other concepts

- **Recursive decomposition and adaptive orchestration:** the dependency graph and scope manifest are produced by decomposition, and a wrong scope forces a replan. Serializing overlapping work is a runtime change of structure.
- **Context isolation:** isolation of execution (worktrees) is not isolation of context; the return path and the contract notes in pattern 6 are where they meet.
- **Dynamic delegation:** ownership is assigned at delegation time, so the owner of each resource is a delegation output.
- **Evidence-driven replanning:** a rejected write or a failed merge test is evidence that invalidates a plan; CoAgent's notify-and-repair is a replanning mechanism.
- **Verification and escalation:** the merge gate, test-gated queue and escalation when a conflict is not resolvable by the loser.
- **Durable state and memory:** versioned shared state and checkpoints are the same substrate; fencing tokens and undo logs also support resumption.
- **Budgets and stopping:** retries after rejection spend tokens; reservations and concurrency caps bound that cost.
- **Security and trust boundaries:** enforced write scopes double as permission scoping; a shared mutable store is also an injection path between agents.
- **Observability:** conflict, rejection and retry counts are the metrics that show whether coordination is working.

## Open questions

- Can scopes be inferred or proposed reliably by a planning agent, or do they need human or static-analysis input? Both scope-declaration studies hand-declared them.
- What conflict granularity is right: file, symbol or region? STORM names file-level granularity as a limit; Claim Plane's region promotion was only tested on six pairs.
- How often do real parallel workloads hit semantic conflicts? Mined Django PRs showed almost none; constructed tasks showed nearly all. Online generation of contract notes during parallel work is untested.
- When does speculative repair (CoAgent) beat declared ownership on cost and correctness, and what does it take to make arbitrary tools undoable?
- Does S-Bus-style automatic read-set capture hold when agents read through shell commands rather than HTTP?
- How do these results transfer to smaller, cheaper models? Only Muku's study reports a small model (Haiku 4.5, 0.60 vs 1.00 for larger models).
- No source compares ownership, version gating, worktrees and CRDTs on one benchmark. TurboGoost may need its own comparison harness.
- Repository coverage gap: the high-star frameworks listed below were checked for popularity only; their concurrency semantics beyond LangGraph reducers were not verified. Two on-topic repositories (clash, hadron) were read at README level only.

## Needs further review

Everything in this document is unverified at the level of the original source unless the source table says "Full". The items below are the ones to check before TurboGoost relies on them. Page text came from a fetch tool that summarizes and sometimes returns stored copies retrieved weeks earlier (Oct to Dec 2026), so figures and wording may differ from the live page.

| Priority | Item | Link | Why unverified | Check needed |
| --- | --- | --- | --- | --- |
| High | Muku, NP-Bench and planner | [arXiv 2610.07261](https://arxiv.org/abs/2610.07261) | Summary only; model names and run counts (K) came from the summary; scopes hand-declared | Read the PDF tables; confirm model versions and K; check whether scope accuracy was ever varied |
| High | Liu et al., STORM | [arXiv 2605.20563](https://arxiv.org/abs/2605.20563) | Summary only; benchmark scores quoted from the summary; not compared with CAID | Verify the Commit0-Lite and PaperBench tables and baselines; check cost per point |
| High | Geng and Neubig, CAID | [arXiv 2603.21489](https://arxiv.org/abs/2603.21489) | Summary only; the page lists v1 (23 Mar 2026) and v2 (8 Jul 2026) and I did not check which version the figures come from | Compare v1 and v2 tables; confirm the 55.5 vs 63.3 PaperBench numbers |
| High | Xia et al., stale benchmark | [arXiv 2609.25396](https://arxiv.org/abs/2609.25396) | Summary only; 105/108 and 82% figures are constructed tasks; model named GPT-5.5 in the summary | Read the method section; confirm what "constructed" means; check workshop acceptance (EXPRESS '26) |
| High | Lyu et al., CoAgent | [arXiv 2606.15376](https://arxiv.org/abs/2606.15376) | Abstract page only; 5% and 1.4x figures unchecked | Read the evaluation; confirm workloads and baselines |
| High | Yang et al., position paper | [arXiv 2608.18092](https://arxiv.org/abs/2608.18092) | Listing shows v1 on 6 Jun 2026 but the ID implies August 2026 | Open the arXiv listing and submission history to settle the date; confirm no venue |
| Medium | Khan, S-Bus | [arXiv 2605.17076](https://arxiv.org/abs/2605.17076) | Last 20,000 of 120,000 characters unread; single author; v2 differs from v1 | Read the rest; check the single-shard harm result and the author's own limitations |
| Medium | Nikolaev, Claim Plane | [arXiv 2607.21909](https://arxiv.org/abs/2607.21909) | Summary only; six pairs, one seed, author says too small for comparison | Treat as a design idea; look for a follow-up with larger evaluation |
| Medium | Pugachev, CodeCRDT | [arXiv 2510.18893](https://arxiv.org/abs/2510.18893) | Summary only; 5-10% semantic conflicts from a 60-run manual check | Read the method; check whether a larger conflict count was published later |
| Medium | Zhou et al., LatticeMind | [arXiv 2608.08236](https://arxiv.org/abs/2608.08236) | Abstract page only; EMNLP 2026 claim comes from Meiklejohn only | Confirm acceptance on the EMNLP 2026 program; read the results |
| Medium | Volkov, Li, Luo, StateFuse | [arXiv 2607.05844](https://arxiv.org/abs/2607.05844) | Abstract page only | Read the loop experiment; decide whether conflict-preserving memory applies to TurboGoost |
| Medium | Cursor, scaling long-running autonomous coding | [cursor.com/blog/scaling-agents](https://cursor.com/blog/scaling-agents) | Company self-report; summary of the post; no controlled comparison; the "20 agents to 2-3" figure is Cursor's own | Read the full post; look for any follow-up with measured numbers |
| Medium | Tacnode, six mechanisms | [tacnode.io post](https://www.tacnode.io/post/multi-agent-concurrency-control) | Vendor with a product in this space; illustrative numbers | Use for taxonomy only; cross-check against Kleppmann's fencing-token essay and database docs |
| Medium | Meiklejohn, MAS series wave 3.2 | [christophermeiklejohn.com](https://christophermeiklejohn.com/ai/agents/mas-series/2026/12/06/mas-wave3-02-shared-memory-contradictions.html) | Secondary blog; I relied on its list of preprints | Open each preprint below before citing them |
| Medium | Claude Code agent teams docs | [code.claude.com docs](https://code.claude.com/docs/en/agent-teams) | Living page, undated, marked experimental; read 9 Dec 2026 | Re-read before implementation; record the Claude Code version |
| Low | Villega, From One Agent to Many | [perevillega.com](https://perevillega.com/posts/2026-06-08-one-agent-to-many/) | Summary; practitioner blog | Optional full read |
| Low | LangGraph docs (reducers, Overwrite, Send) | [LangGraph graph API docs](https://docs.langchain.com/oss/python/langgraph/graph-api-state) | Excerpts via a docs index only | Read the full state and control-flow pages |
| Low | ZenML copy of the Cursor post | [zenml.io entry](https://www.zenml.io/llmops-database/scaling-multi-agent-autonomous-coding-systems) | Secondary; undated | Drop once the original is fully read |

### Cited by others, not opened

These come from Meiklejohn's list. Their IDs and one-line descriptions are his, so I have not confirmed titles, dates or claims.

| Item | Link | Check needed |
| --- | --- | --- |
| Chronos (Sep 2026, Zhou, Madden, Stonebraker et al.) | [arXiv 2609.14889](https://arxiv.org/abs/2609.14889) | Open; confirm relevance to shared state |
| Knowing the Store (Oct 2026, Mullick and Tüzün) | [arXiv 2610.04794](https://arxiv.org/abs/2610.04794) | Open; confirm relevance |
| Mine or Yours? (Oct 2026, Xu) | [arXiv 2610.33020](https://arxiv.org/abs/2610.33020) | Open; confirm relevance |
| Read Boundaries in Agent Memory (Nov 2026, Qiu and Chen) | [arXiv 2611.19264](https://arxiv.org/abs/2611.19264) | Open; likely relevant to snapshot-consistent reads |
| MemShift (Nov 2026, Xu et al.) | [arXiv 2611.02338](https://arxiv.org/abs/2611.02338) | Open; confirm relevance |
| Chorus (Jul 2026, MingLLM / Loom Research) | No link found | Search for the technical report; syntax-level code merging is the claim to check |

### Repositories

- **Star counts are a 9 Dec 2026 snapshot** from the GitHub search API. Re-pull them before quoting; they change daily.
- **Not read at all (popularity only):** [OpenHands](https://github.com/OpenHands/OpenHands), [MetaGPT](https://github.com/FoundationAgents/MetaGPT), [AutoGen](https://github.com/microsoft/autogen), [CrewAI](https://github.com/crewAIInc/crewAI), [OpenAI Agents SDK](https://github.com/openai/openai-agents-python), [A2A](https://github.com/a2aproject/A2A), [Google ADK](https://github.com/google/adk-python), [Yjs](https://github.com/yjs/yjs), [Automerge](https://github.com/automerge/automerge). Check: how each handles parallel writers to shared state.
- **README read only:** [clash](https://github.com/clash-sh/clash), [hadron](https://github.com/s0lda/hadron), [microsoft/agent-framework](https://github.com/microsoft/agent-framework). Check: read the code for how conflicts are detected and how stale edits are rejected; confirm agent-framework's relation to AutoGen and why its star count is low.
- **Description only:** [operator-oss](https://github.com/iishyfishyy/operator-oss). Check: read the README.
- **Docs excerpts only:** [LangGraph](https://github.com/langchain-ai/langgraph). Check: confirm behavior on current main.

## Annotated sources

Read status: **full** = fetched and read as a page; **summary** = fetched through a summarizing tool, details not independently verified; **snippet** = search result only. Numbers in this document come from summaries unless marked full. Dates are as shown on the source; where a source gave none, that is stated.

### Papers and preprints

| Date | Source | Role | Read status and caveats |
| --- | --- | --- | --- |
| 6 Dec 2026 | [Meiklejohn, MAS series wave 3.2](https://christophermeiklejohn.com/ai/agents/mas-series/2026/12/06/mas-wave3-02-shared-memory-contradictions.html) | Survey of shared-memory contradictions and CRDT limits; pointer list to later preprints | Summary. Blog, secondary. Its claim that LatticeMind appeared at EMNLP 2026 is unconfirmed: the arXiv page names no venue |
| 5 Oct 2026 | [Muku, NP-Bench and scheduling planner](https://arxiv.org/pdf/2610.07261) | Declared scopes, merge ordering, live-agent results | Summary. v1 only, no venue listed; single author; scopes hand-declared |
| 19 Oct 2026 | [Tacnode, six concurrency mechanisms](https://www.tacnode.io/post/multi-agent-concurrency-control) | Locks, leases, conditional writes, serializable transactions compared | Summary. Vendor post; illustrative numbers only |
| 21 Sep 2026 | [Xia, Wu, Park, "Passes Alone, Fails Together"](https://arxiv.org/html/2609.25396) | Semantic merge interference benchmark | Summary. Workshop paper (EXPRESS '26, per the page); constructed rates are not real-world estimates |
| 8 Aug 2026 | [Zhou et al., LatticeMind](https://arxiv.org/abs/2608.08236) | Conflict-aware memory with status tracking; reconciliation at write time | Abstract page only. v1; no peer-reviewed venue listed. Relevant to shared memory rather than code files |
| 24 Jul 2026 | [Nikolaev, Claim Plane](https://arxiv.org/pdf/2607.21909v1) | Change intents, admission control, dynamic scope | Summary. v1 only, no venue; six-pair, one-seed feasibility check |
| 7 Jul 2026 | [Volkov, Li, Luo, StateFuse](https://arxiv.org/abs/2607.05844) | Conflict-preserving CRDT memory contract | Abstract page only. All methods tied on accuracy; benefit is safer abstention |
| 13 Jun 2026 | [Lyu et al., CoAgent](https://arxiv.org/abs/2606.15376) | Speculative execution and LLM-driven repair | Summary of abstract page; results not independently checked |
| 6 Jun 2026 | [Yang et al., position paper](https://arxiv.org/abs/2608.18092) | Frames MAS failures as concurrency anomalies | Summary. Position paper, no experiments, no venue listed. Unresolved: the arXiv ID (2608) implies August, but the listing shows v1 on 6 Jun 2026 |
| 19 May 2026 | [Liu et al., STORM](https://arxiv.org/html/2605.20563v1) | Version-checked mediated workspace | Summary. v1 only, no venue listed |
| 16 May 2026 (v2 22 May) | [Khan, S-Bus](https://arxiv.org/html/2605.17076v1) | Automatic read-set reconstruction, optimistic concurrency middleware | Summary of the first 100,000 of 120,000 characters; single author; v2 added a human check of the LLM judge (kappa 0.93 on a sample); no venue |
| 23 Mar 2026 (v2 8 Jul 2026) | [Geng and Neubig, CAID](https://arxiv.org/html/2603.21489) | Worktree isolation, dependency graph, merge gate | Summary of the page; the figures may come from either version and I did not check which. No venue listed |
| 18 Oct 2025 | [Pugachev, CodeCRDT](https://arxiv.org/html/2510.18893v1) | CRDT-based lock-free code generation | Summary. Within the 2025 floor; small tasks, LLM-judged quality, 5-10% semantic-conflict estimate from a preliminary 60-run check |

### Engineering write-ups and docs

| Date | Source | Role | Read status and caveats |
| --- | --- | --- | --- |
| Read 9 Dec 2026 | [Claude Code agent teams docs](https://code.claude.com/docs/en/agent-teams) | Task claiming with file locks, ownership advice, limitations | Full. Living page, undated; marked experimental |
| Read 9 Dec 2026 | [LangGraph graph API docs, via Context7](https://docs.langchain.com/oss/python/langgraph/graph-api-state) | Reducers, super-steps, Send fan-out, overwrite errors | Excerpts through a docs index, not the full pages |
| 8 Jun 2026 | [Villega, From One Agent to Many](https://perevillega.com/posts/2026-06-08-one-agent-to-many/) | Admission test, non-file conflicts, review capacity | Summary. Practitioner blog |
| 14 Jan 2026 | [Wilson Lin, Cursor: scaling long-running autonomous coding](https://cursor.com/blog/scaling-agents) | Locks, then optimistic checks, then planner-worker; dropped integrator | Summary of the original post (date and author confirmed). Company self-report; no controlled comparison |
| Undated | [ZenML LLMOps entry on the Cursor post](https://www.zenml.io/llmops-database/scaling-multi-agent-autonomous-coding-systems) | Secondary copy of the Cursor material | Summary. Superseded by the original above; kept because some findings cite it |

### High-star GitHub repositories (star counts read 9 Dec 2026)

| Repo | Stars | Relevance | Status |
| --- | --- | --- | --- |
| [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | 95,179 | Coding agent platform; popularity check only | Not read |
| [FoundationAgents/MetaGPT](https://github.com/FoundationAgents/MetaGPT) | 71,601 | Multi-agent software team; last push Jan 2026 | Not read |
| [microsoft/autogen](https://github.com/microsoft/autogen) | 61,978 | Multi-agent framework; last push 12 Nov 2026 | Not read |
| [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | 61,641 | Role-based multi-agent framework | Not read |
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | 46,016 | Super-step parallelism with reducers | Docs excerpts read |
| [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | 31,113 | Agent SDK; popularity check only | Not read |
| [a2aproject/A2A](https://github.com/a2aproject/A2A) | 26,895 | Agent-to-agent protocol; messaging, not shared-state control | Not read |
| [yjs/yjs](https://github.com/yjs/yjs) | 23,157 | CRDT library used by CodeCRDT | Not read beyond the paper's use |
| [google/adk-python](https://github.com/google/adk-python) | 22,601 | Agent development kit | Not read |
| [automerge/automerge](https://github.com/automerge/automerge) | 6,774 | CRDT library | Not read |
| [iishyfishyy/operator-oss](https://github.com/iishyfishyy/operator-oss) | 211 | Parallel Claude Code or Codex sessions in git worktrees | Description only |
| [clash-sh/clash](https://github.com/clash-sh/clash) | 66 | MIT Rust CLI that simulates three-way merges between worktrees with git merge-tree and warns before edits (a Claude Code PreToolUse hook returns "ask" on conflict; exit code 2 for CI) | README read. Detection only, no resolution; no benchmarks or measured results |
| [s0lda/hadron](https://github.com/s0lda/hadron) | 33 | Apache-2.0; per-agent worktrees, OS sandboxing, content-hash (blake3) AST edits, and a merge gate that rebases and runs affected-crate tests | README read. Project's own claims; how stale edits are rejected is not described; early, lightly adopted |
| [microsoft/agent-framework](https://github.com/microsoft/agent-framework) | 239 | Lists sequential, concurrent, handoff and group workflows plus checkpointing; migration guides from AutoGen and Semantic Kernel suggest it is their successor | README read. Shared-state and superstep semantics not described there; low star count may reflect a recent or split repository, which I did not check |

The on-topic repositories (worktree orchestrators, conflict detectors, merge gates) have under 250 stars each. The high-star projects are general frameworks whose concurrency behavior I did not verify, apart from LangGraph's reducers. Of the on-topic ones, clash detects conflicts without resolving them, and hadron combines isolation with a test-gated merge, which matches lesson 4 above. No high-star repository found implements ownership manifests or version-gated commits for coding agents. This reflects a limited search, not proof of absence.

---

<a id="source-15"></a>

## Appendix 15. Budgets and stopping

# Budgets and stopping: research

Research as of Dec 9, 2026. Question: how are token, cost and time limits allocated, and how does the system decide it is done or should give up?

## Short answer

Treat a budget as a hierarchical, multi-dimensional contract (tokens, tool calls, dollars, wall-clock time) that a parent issues to each child, and treat stopping as its own explicit decision with typed outcomes. Three findings carry most of the weight:

1. **Showing the model its remaining budget helps, but only as a soft signal.** Budget-aware agents stop for fewer wrong reasons and spend more efficiently ([BATS, Aug 2026](https://arxiv.org/html/2511.17006v2); [Anthropic task budgets](https://platform.claude.com/docs/en/build-with-claude/task-budgets), beta). Soft signals can be overshot, so a hard cap must sit behind them.
2. **Hard caps are blunt and late.** The Claude Agent SDK's `max_turns` and `max_budget_usd` fire after the fact, can overshoot by one response plus any running subagents, and return no final result when hit ([Agent SDK docs](https://code.claude.com/docs/en/agent-sdk/agent-loop)).
3. **"Done" is the least solved part.** Calibrated early stopping works for math-style reasoning with a checkable signal and fails to certify on harder sets ([Jul 2026](https://arxiv.org/html/2606.30852v2)). A May 2026 post, relaying a survey, says no RL method exists for the multi-agent stopping decision ([weak evidence, see sources](https://vanshverma.com/notes/multiagent-stopping-decision)).

**Recommendation for TurboGoost:** parent-allocated budgets with a reserve, a budget countdown shown to every agent, hard enforcement in the harness, and a stop controller that always ends in one of a few typed terminal states with a partial-result handoff.

## Critical lessons and patterns

Evidence strength: **Strong** = primary docs or code, or measured in a paper with a benchmark. **Moderate** = a paper with narrow scope or the authors' own implementation. **Weak** = vendor or blog guidance with no measurement.

### Must-know lessons

| # | Lesson | Evidence | Source |
| --- | --- | --- | --- |
| 1 | A budget stop that throws away the work is the worst failure. Hitting a cap returns no result in the Claude Agent SDK, ends a child as non-resumable in Codewhale, and silently clips its report to 4,000 characters. | Strong (docs and a closed issue) | [Agent SDK](https://code.claude.com/docs/en/agent-sdk/agent-loop), [Codewhale #7434](https://github.com/codewhale-hq/Codewhale/issues/7434) |
| 2 | Hard caps overshoot. Spend passes the cap by one response plus running subagents, and LiteLLM spend can lag about 20 seconds in the database. Set caps with headroom and reserve budget for wrap-up. | Strong | [Agent SDK](https://code.claude.com/docs/en/agent-sdk/agent-loop), [LiteLLM docs](https://docs.litellm.ai/docs/proxy/users) |
| 3 | Soft budget awareness works, and it fixes early stopping as well as overspending. Plain agents quit with budget left. | Moderate (search tasks, one lab) | [BATS](https://arxiv.org/html/2511.17006v2) |
| 4 | Budget enforcement that fails open is a hidden risk. LiteLLM's `max_budget` fails open without its database, and `disable_budget_reservation` lets concurrent requests overshoot. | Strong (docs) | [LiteLLM docs](https://docs.litellm.ai/docs/proxy/users) |
| 5 | Stopping needs its own signal. Calibrated stopping works on math with a checkable answer, and certifies nothing on AIME or GPQA. Whether early exit saves money depends on cache behavior, from 32% saved to 121% extra. | Moderate | [Jul 2026](https://arxiv.org/html/2606.30852v2), [ICML 2026](https://arxiv.org/html/2602.03814v2) |
| 6 | More agents is not more capability at equal budget. Delegation pays only when a bounded summary can carry the dependency. | Moderate (two benchmarks, one new method) | [Tran and Kiela](https://arxiv.org/html/2604.02460v1), [SAIGE](https://arxiv.org/html/2609.19759) |
| 7 | Frameworks differ wildly on defaults and on what happens at the limit: raise, stop quietly, one final call, or hand to a handler. | Strong for the OpenAI SDK (code), moderate for the rest (a blog) | [OpenAI Agents SDK source](https://raw.githubusercontent.com/openai/openai-agents-python/main/src/agents/run.py), [LeanOps](https://leanopstech.com/blog/ai-agent-max-turns/) |
| 8 | Scheduled reallocation of budget did not help in the one study that tried it. Reallocate on discovery events. | Moderate (one paper, small benchmarks) | [ZEBRA](https://arxiv.org/pdf/2605.20485) |

### Patterns to adopt

- **Budget contract per scope, children sum to at most the parent minus a reserve.** ([Agent Contracts](https://arxiv.org/pdf/2601.08815), moderate.)
- **Soft countdown plus hard external cap.** Neither alone is enough (lessons 2 and 3).
- **Typed stop reasons with a checkpoint and partial-result handoff.** Labels such as done\_verified, budget\_exhausted, no\_progress, max\_iterations and human\_abort make exits observable ([Agent Native, Jul 2026](https://www.agentnative.dev/patterns/agent-loop-termination-pattern), weak: guidance only). Reserve about 5% of budget for the wrap-up summary ([Cycles, Apr 2026](https://runcycles.io/blog/when-budget-runs-out-graceful-degradation-patterns-for-ai-agents), weak: vendor, no measurements).
- **Handler at the limit, not an exception.** The OpenAI Agents SDK lets a registered error handler turn `max_turns` into a validated final output, which is the closest existing code to lesson 1's fix.
- **Degrade before stopping.** Step down model tier, narrow tools to read-only, queue deferrable work, then summarize and stop (Cycles, weak).
- **Separate verifier and stop controller from the working agent.**

### Patterns to avoid

- **A single global turn cap as the only control.** It ignores cost and progress, and the defaults span 5 to 10,007.
- **A cap that returns an error with no payload.**
- **Silent truncation of child results.** If compression is needed, label it, state the size lost, and keep the full transcript retrievable.
- **Fail-open budget checks and per-instance counters.** Shared spend counters need shared state.
- **Letting the working agent decide it is finished with no check.**
- **Reallocation on a timer.**

Lessons 1, 2 and 4 come from reading docs and one issue thread; I have not run any of these systems. TurboGoost should test its own caps for overshoot.

## Key findings

**Allocation**

- **Budgets are multi-dimensional and conserved down the tree.** The Agent Contracts paper defines a contract with resource bounds (tokens, API calls, iterations, searches, time, cost), requires child budgets to sum to at most the parent's, and suggests a 10 to 15% reserve. Every contract ends in exactly one terminal state: fulfilled, violated, expired or terminated. In the authors' small experiments (one model family, own implementation) token use fell 90% on code review at a statistically insignificant success drop (52.9% vs 60.0%), and a runaway agent was halted at 56K against a 40K budget ([Ye and Tan, early 2026](https://arxiv.org/pdf/2601.08815); no explicit date on the page).
- **The Agent SDK already enforces this shape for dollars.** The `max_budget_usd` cap counts subagent spend, blocks new subagents once reached, and stops background ones. It is checked after each response, so spend can pass the cap by one response plus running subagents ([docs](https://code.claude.com/docs/en/agent-sdk/agent-loop)).
- **Effort scaling by task size is a proven prompt-level allocator.** Anthropic's research system embeds rules such as 1 agent with 3 to 10 tool calls for simple fact-finding, 2 to 4 subagents for comparisons, and 10+ for complex research. Token use alone explained about 80% of BrowseComp variance, and multi-agent runs cost about 15x a chat ([Jun 2025, page modified Oct 2026](https://www.anthropic.com/engineering/multi-agent-research-system)).
- **More agents at an equal token budget do not help on multi-hop reasoning.** Single-agent systems matched or beat multi-agent ones at equal thinking-token budgets, with diminishing returns above roughly 1,000 to 2,000 tokens ([Tran and Kiela, Apr 2026](https://arxiv.org/html/2604.02460v1); limited to two benchmarks).

**Budget awareness**

- **Agents without budget awareness hit a ceiling.** Raising a tool-call budget alone did not help; a plug-in Budget Tracker showing used and remaining calls matched ReAct at 100 calls using a budget of 10 on BrowseComp (12.8% vs 12.6%), with about 40% fewer search calls and 31% lower cost. The fuller BATS method adds a verifier that labels each answer SUCCESS, CONTINUE or PIVOT ([Google, v2 Aug 2026](https://arxiv.org/html/2511.17006v2)).
- **Budget can steer search, not just cap it.** Budget-Aware Value Tree search shifts from broad exploration to greedy exploitation as the remaining ratio falls, and forces an answer when the tool budget hits zero or the token ratio reaches 0.2. At 5 tool calls it scored 0.338 EM, against 0.334 for a parallel-sampling baseline at 20 calls ([Li et al., 2026](https://arxiv.org/html/2603.12634v1); four multi-hop QA sets only).
- **Anthropic ships this as a beta API feature.** `task_budget` (minimum 20,000 tokens) injects a countdown marker the model alone can see. It is an advisory soft hint across the whole loop, not a cap, and `max_tokens` stays the hard per-request limit. Effort tunes depth while task budgets tune breadth ([docs](https://platform.claude.com/docs/en/build-with-claude/task-budgets)). It is not available in Claude Code and not on several model versions.

**Stopping**

- **Frameworks disagree widely on loop limits.** Defaults listed in a July 2026 comparison: OpenAI Agents SDK `max_turns` 10, LangGraph `recursion_limit` 10,007, CrewAI `max_iter` 20 to 25, Mastra `maxSteps` 5, Claude Agent SDK unlimited. Behavior at the limit also differs (raise, stop quietly, or one final call). Only the Claude SDK has a built-in dollar cap ([LeanOps, Jul 2026](https://leanopstech.com/blog/ai-agent-max-turns/); third-party blog, each default links to project docs).
- **Stopping early is also a failure mode.** Plain ReAct agents often stop with budget left because they believe they have an answer or are stuck ([BATS](https://arxiv.org/html/2511.17006v2)). Anthropic names the opposite failures: 50 subagents for a simple query, endless searching for nonexistent sources, and continuing after enough results.
- **Calibrated stopping has guarantees but narrow scope.** Conformal Thinking picks stop thresholds so that the early-stop error rate stays under a target with high probability, using a two-sided rule (stop when confident, stop when confidence stalls). It was tested only on math and science reasoning ([Wang et al., ICML 2026](https://arxiv.org/html/2602.03814v2)).
- **Learned stopping wins only in some regimes.** A cost-aware study found learned stopping saves 33.8 to 51.4% of tokens on free-form math, scalar confidence exits win on MMLU-Pro, and AIME and GPQA allow no certifiable aggressive policy. The same policy saves 32.2% of tokens with KV-cache forking but costs 120.9% extra under black-box repeated prefilling, so serving infrastructure decides whether it pays ([Dong, Qin and Shah, Jul 2026](https://arxiv.org/html/2606.30852v2)).
- **Load-aware stopping is an untested idea.** One post argues the stop decision should see queue depth and prefill latency. Its numbers are illustrative, not measured ([May 2026](https://vanshverma.com/notes/multiagent-stopping-decision)).

**Allocation across agents (newest work, H2 2026)**

- **A router can spend the budget as it builds the agent graph.** MeterRouter gives each query a dollar budget, feeds the remaining budget into every role and model choice, only scores affordable models, and can choose to stop adding agents. The authors report comparable accuracy at 82% lower cost than the strongest multi-agent router ([Xu et al., 25 Nov 2026](https://arxiv.org/html/2611.34327v1); limitations not read).
- **Splitting budget across pipeline phases works once, up front.** ZEBRA estimates a utility curve per phase and water-fills the budget, keeping 92 to 94% of unconstrained quality on APPS. Estimating the curves costs about 33% of the budget, and mid-run reallocation did not help ([Hamri and Talgam-Cohen, 2026](https://arxiv.org/pdf/2605.20485); mostly gpt-4o, small benchmarks, no date shown).
- **Delegating costs tokens, so delegate only when a bounded summary covers the dependency.** SAIGE spawns a subagent only at a single-step dependency boundary. It used about the same tokens as a single agent, and beat it on two of four benchmarks while trailing on Terminal Bench 2.1 (75.50 vs 76.71). Multi-agent runs deadlock more on tightly coupled work, while single agents stop early more on decomposable work ([Yuan et al., 17 Sep 2026](https://arxiv.org/html/2609.19759)).
- **Budget conservation can be checked before any model call.** A topology router that picks FASTPATH, SUBAGENT, MULTIAGENT or DEEPRESEARCH from a code-complexity vector pairs with a budget algebra whose conservation is verified statically. Results come from a proxy harness, not SWE-bench ([Talluri et al., 2026](https://arxiv.org/html/2605.05657); independent researchers, no date shown).
- **"Done" can be a risk budget instead of a token budget.** Budgeted Act-or-Defer lets the user set a wrong-action budget, debates for up to 4 rounds, acts when a calibrated lower bound clears the bar, and otherwise defers to a human. It acts on 84.4% of BBH at 96.4% accuracy but only 9.0% of MuSR ([Wang et al., AWS, 2026](https://arxiv.org/pdf/2606.29654); multiple-choice only, no date shown).

**Open-source evidence (stars read from stored page copies; fetch dates in Sources)**

- Budget handling in the big frameworks is a set of knobs, and the limit behavior is where they differ. Second-pass reads below. Stars as of the fetch dates in Sources.
- The research artifacts are tiny by comparison: Google's budget-aware-agent repo had 24 stars. Higher-star repos found for "token budget" were [mercury-agent](https://github.com/cosmicstack-labs/mercury-agent) (4.1k) and [opensquilla](https://github.com/TokenRhythm/opensquilla) (7.2k), but I read only their search descriptions.
- **OpenAI Agents SDK (about 30.4k stars):** `max_turns` is enforced in the run loop, and when `current_turn > max_turns` it raises `MaxTurnsExceeded` unless a registered error handler returns a result. A handler's output goes through output guardrails and becomes the run's `final_output`, so a capped run can still return validated work ([run.py source](https://raw.githubusercontent.com/openai/openai-agents-python/main/src/agents/run.py); page truncated, so the default value was not seen).
- **LiteLLM (about 61.3k stars):** `max_budget` and `budget_duration` apply at global, team, member, user, key and per-model scope, with multiple windows per key and `budget_fallbacks` to another model. It reserves an estimated maximum cost before a request and replaces it with actual cost. Limits: needs a database or it fails open, spend can lag about 20 seconds, `disable_budget_reservation` allows overshoot, and per-instance rate limits without Redis can exceed limits N times ([docs, fetched 8 Dec 2026](https://docs.litellm.ai/docs/proxy/users); the budget hook source returned a fetch rate limit and was not read).
- **OpenHands (about 94.0k stars):** a controller step compares iteration count with `max_iterations` and accumulated cost with `max_budget_per_task`. Hitting either sets a throttling state and then an error state. In interactive use a user message or resume extends the limit by the initial amount, in headless mode it does not. A separate stuck detector raises `AgentStuckInLoopError`. I read this only from a stale mirror copy (about two years old, a personal Hugging Face space), so current V1 behavior is unconfirmed. The V1 docs page had no limit settings.
- **Codewhale (stars not shown on the page):** a closed issue shows a sub-agent budget stop ended the child as non-resumable and clipped its report to 4,000 characters without telling the parent. The fix labeled the clip and corrected the docs rather than adding resumption ([issue #7434, Nov 2026](https://github.com/codewhale-hq/Codewhale/issues/7434)).
- **Graceful exhaustion is mostly guidance, not measurement.** Posts recommend a degradation ladder (cheaper model, read-only tools, deferral, partial completion with summary, then stop) and a stop-reason taxonomy, but neither shows data ([Cycles, Apr 2026](https://runcycles.io/blog/when-budget-runs-out-graceful-degradation-patterns-for-ai-agents), vendor; [Agent Native, Jul 2026](https://www.agentnative.dev/patterns/agent-loop-termination-pattern), commercial site).

## Comparison of approaches

| Approach | Decides | Enforcement | Strengths | Weaknesses | Evidence |
| --- | --- | --- | --- | --- | --- |
| Turn or step cap (`max_turns`, `recursion_limit`, `max_iter`) | Stop after N loops | Hard, harness | Trivial, predictable | Unrelated to cost or progress; defaults range from 5 to 10,007 | [LeanOps, Jul 2026](https://leanopstech.com/blog/ai-agent-max-turns/) |
| Dollar cap (`max_budget_usd`) | Stop at spend threshold | Hard, after each response | Covers subagents, blocks new spawns | Overshoots by one response plus running subagents; no result returned | [Agent SDK docs](https://code.claude.com/docs/en/agent-sdk/agent-loop) |
| Advisory task budget | Model paces itself | Soft, model-side countdown | Graceful wrap-up, no new infra | Can be exceeded; beta, absent from Claude Code and several models | [Task budgets](https://platform.claude.com/docs/en/build-with-claude/task-budgets) |
| Budget Tracker / BATS | Continue, pivot or answer | Soft, in-context status plus verifier | Large cost cut at equal accuracy; counters early stopping | Tested on search tasks, one tool-call budget per tool | [Google, Aug 2026](https://arxiv.org/html/2511.17006v2) |
| Budget-shaped search (BAVT) | Explore vs exploit | Forced answer at low budget | Cheap budget beats expensive baseline | Critic spends budget; one uniform tool cost | [Li et al., 2026](https://arxiv.org/html/2603.12634v1) |
| Contracts with conservation | Child allocations | Hard monitor between actions | Child sums bounded by parent; typed terminal states | Single call can overshoot; small experiments | [Ye and Tan, 2026](https://arxiv.org/pdf/2601.08815) |
| Budget-aware router (MeterRouter) | Role, model, stop | Policy sees remaining dollars | Large cost savings | Needs RL training on execution graphs | [Xu et al., Nov 2026](https://arxiv.org/html/2611.34327v1) |
| One-shot phase split (ZEBRA) | Budget per phase | Computed before run | No training, robust to noisy curves | Needs discrete phases; curve estimation costs about 33% | [Hamri and Talgam-Cohen, 2026](https://arxiv.org/pdf/2605.20485) |
| Effort-scaling prompt rules | Agents and calls by query size | Soft, prompt | Simple, proven in production | Relies on model compliance; failure modes persist | [Anthropic, Jun 2025](https://www.anthropic.com/engineering/multi-agent-research-system) |
| Calibrated early stop (conformal, learned) | Stop reasoning | Statistical guarantee | Bounded error rate | Math and science only; cache regime decides savings | [ICML 2026](https://arxiv.org/html/2602.03814v2), [Jul 2026](https://arxiv.org/html/2606.30852v2) |
| Risk-budget act or defer | Act vs hand to human | Calibrated bound | Explicit escalation path | Multiple choice only; defers often on hard sets | [Wang et al., 2026](https://arxiv.org/pdf/2606.29654) |

## Design patterns for TurboGoost

These are my synthesis of the sources above, not findings from any one of them.

1. **Budget contract per scope.** Every nested scope carries a record with limits on tokens, tool calls, dollars and wall-clock time, plus success criteria and a parent id. Children's allocations sum to at most the parent's, minus a 10 to 15% reserve the parent keeps for synthesis and recovery ([Agent Contracts](https://arxiv.org/pdf/2601.08815)).
2. **Two layers of enforcement.** Show the agent a countdown (soft, like task budgets or the Budget Tracker), and run an external monitor that halts between actions (hard). Set the hard cap with headroom for one response plus running children, since the SDK itself overshoots by that much.
3. **Typed terminal states, always with a handoff.** Every scope ends as one of: done and verified, budget exhausted, stuck (no progress), refused, or escalated. A capped scope must still return partial findings, because `error_max_turns` and `error_max_budget_usd` return no result today.
4. **A separate stop controller.** Do not leave stopping to the working agent, which both quits early and runs on too long. A cheap controller reads verifier output (SUCCESS, CONTINUE, PIVOT as in [BATS](https://arxiv.org/html/2511.17006v2)), progress since the last checkpoint, and remaining budget, then decides continue, pivot, finish or escalate.
5. **Allocate by task size, then reallocate sparingly.** Start with effort-scaling rules (one agent for simple lookups, more for broad ones). ZEBRA found mid-run reallocation did not help, so reallocate only on a discovery event, not on a schedule.
6. **Delegation tax check.** Delegate only when a bounded summary can carry the dependency, as SAIGE does. Otherwise the parent keeps working, since single agents matched or beat multi-agent ones at equal budgets on tightly coupled work.
7. **Spend cheap models on the loop, expensive ones on the verifier.** A budget-aware router can choose model tier per role from the remaining dollars ([MeterRouter](https://arxiv.org/html/2611.34327v1)). This is the budget side of making smaller models effective.
8. **Escalate on a risk budget.** When a calibrated confidence bound does not clear the bar by the last round, hand the question to a person with the evidence gathered, as in [Act-or-Defer](https://arxiv.org/pdf/2606.29654), instead of burning the remaining budget.
9. **Account for everything.** Track usage across the whole tree, not only the main loop; the Agent SDK's `usage` covers the main loop only and `modelUsage` covers the tree. Log turns used, cap hits and cost per run to tune caps.

## Overlaps with other concepts

- **Recursive decomposition (1):** budgets must nest with scopes, and the conservation rule is what limits recursion depth and fan-out.
- **Context isolation (2):** the context a child returns is bounded by its budget; summary size is itself a budgeted resource.
- **Adaptive orchestration (3) and dynamic delegation (4):** topology and model-tier choices are budget decisions (MeterRouter, topology routing).
- **Evidence-driven replanning (5):** a discovery can justify reallocating budget, but ZEBRA found scheduled reallocation unhelpful.
- **Verification and escalation (6):** the stop controller consumes verifier output, and escalation to a person is a terminal state.
- **Harness-model interaction (7):** countdown markers, effort levels and cache behavior (a changed task budget invalidates cache entries) are shared territory.
- **Intent preservation (8):** a budget-forced early stop must record what was left undone and why.
- **Not yet researched here:** durable state (resuming after a cap), concurrency (shared spend counters across parallel children), observability (cost attribution per step) and security (a runaway or injected agent as a budget attack).

## Open questions

- How should a parent split budget for open-ended agent loops with no discrete phases? ZEBRA needs phases; effort rules are coarse.
- Which progress signal detects "stuck" in work with no checkable answer, such as code or design tasks? Calibrated stopping has only been shown on math and science.
- What should a hard cap do to in-flight work: kill, let the current response finish, or request a wrap-up summary first?
- Does a countdown change quality on small, cheap models, or only on frontier models? Most budget-awareness results use Gemini or Claude-class models.
- How should wall-clock limits interact with token limits under load? The only treatment found is an unmeasured blog argument.
- What is a fair budget for verification? BATS and Act-or-Defer both spend budget on checking, and the best ratio is untested.
- Do the headline savings survive long-horizon coding tasks? Several results use short QA or multiple-choice benchmarks.

## Needs further review

Nothing below was verified beyond a fetch-tool summary of the page, so each item needs the check named. Items are ordered by how much a design decision leans on them.

| Item | Link | Why it is unverified | Check needed |
| --- | --- | --- | --- |
| Claude Agent SDK caps, overshoot and `error_max_*` results (lessons 1, 2) | [docs](https://code.claude.com/docs/en/agent-sdk/agent-loop) | Read as a summary of the docs, not run | Run a capped job and a capped job with subagents; measure overshoot and what the caller gets back |
| Anthropic task budgets | [docs](https://platform.claude.com/docs/en/build-with-claude/task-budgets) | Beta feature, read as a summary | Confirm model support and header against the live page before relying on it |
| OpenHands limit and stuck logic | [mirror](https://huggingface.co/spaces/ar08/zzz/blob/main/openhands/controller/agent_controller.py), [official repo](https://github.com/All-Hands-AI/OpenHands) | Mirror is about two years old; official files would not fetch | Read the current controller or SDK code in the official repo |
| LiteLLM budget enforcement | [docs](https://docs.litellm.ai/docs/proxy/users), [repo](https://github.com/BerriAI/litellm) | Docs summary only; hook source not read | Read `max_budget_limiter.py` and test the fail-open and overshoot claims |
| OpenAI Agents SDK `max_turns` handler | [run.py](https://raw.githubusercontent.com/openai/openai-agents-python/main/src/agents/run.py), [repo](https://github.com/openai/openai-agents-python) | Page truncated at 100,000 characters; default value not seen | Read the rest of the file; confirm the default and the handler API in current docs |
| Codewhale sub-agent budget stop | [issue #7434](https://github.com/codewhale-hq/Codewhale/issues/7434) | Star count and repo reach unknown | Check the repo's size and adoption before treating it as representative |
| Budget-aware agent paper (Budget Tracker, BATS) | [arXiv 2511.17006](https://arxiv.org/abs/2511.17006), [repo](https://github.com/google-research/budget-aware-agent) | Appendix and limitations not read; v2 date 17 Aug 2026 taken from page header; COLM 2026 claim from the repo page | Read the limitations appendix; confirm venue; spot-check Table 1 numbers |
| Budget-aware value tree search | [arXiv 2603.12634](https://arxiv.org/abs/2603.12634) | No date on page; four QA benchmarks only | Confirm date and venue; check whether long-horizon tasks were tried |
| Agent Contracts | [arXiv 2601.08815](https://arxiv.org/abs/2601.08815) | No date on page; COINE 2026 claim from the paper; own implementation, small samples | Confirm acceptance and date; check whether anyone replicated it |
| MeterRouter | [arXiv 2611.34327](https://arxiv.org/abs/2611.34327) | Limitations and appendix not read; 82% saving is the abstract's claim | Read budget-compliance appendix; check "rarely exceeding" |
| Budgeted Act-or-Defer | [arXiv 2606.29654](https://arxiv.org/abs/2606.29654) | No date on page; multiple choice only | Confirm date and venue |
| ZEBRA | [arXiv 2605.20485](https://arxiv.org/abs/2605.20485) | No date on page; page truncated | Confirm date; read the full results and the 33% overhead analysis |
| Retrieval-conditioned topology selection | [arXiv 2605.05657](https://arxiv.org/abs/2605.05657) | No date; independent authors; proxy harness | Confirm date; find a SWE-bench run if one exists |
| SAIGE (When to Use Subagents) | [arXiv 2609.19759](https://arxiv.org/abs/2609.19759) | Page truncated before ablations and conclusion | Read the ablations; check the token table |
| Single-agent vs multi-agent at equal budgets | [arXiv 2604.02460](https://arxiv.org/abs/2604.02460) | Appendix not read; Gemini budget accounting artifacts noted by the authors | Read Appendix C |
| Conformal Thinking | [arXiv 2602.03814](https://arxiv.org/abs/2602.03814) | ICML 2026 claim from the page; no date | Confirm the proceedings entry |
| Cost-aware early exits study | [arXiv 2606.30852](https://arxiv.org/abs/2606.30852) | Authors' own date (7 Jul 2026); probe cost is approximated | Spot-check the serving-regime table |
| RL for multi-agent orchestration survey | [arXiv 2605.02801](https://arxiv.org/abs/2605.02801) | Never opened; known only through a blog post | Read it and confirm the "no RL method for stopping" claim |
| Star counts: OpenHands, LiteLLM, LangGraph, OpenAI Agents SDK, mini-swe-agent | [OpenHands](https://github.com/All-Hands-AI/OpenHands), [LiteLLM](https://github.com/BerriAI/litellm), [LangGraph](https://github.com/langchain-ai/langgraph), [Agents SDK](https://github.com/openai/openai-agents-python), [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent) | From stored page copies fetched 15 Oct to 1 Dec 2026 | Refresh counts from the live repo pages |
| opensquilla, mercury-agent | [opensquilla](https://github.com/TokenRhythm/opensquilla), [mercury-agent](https://github.com/cosmicstack-labs/mercury-agent) | Description only; never opened | Open the repos and see whether they implement real budget enforcement |
| Blog and vendor posts | [Cycles](https://runcycles.io/blog/when-budget-runs-out-graceful-degradation-patterns-for-ai-agents), [Agent Native](https://www.agentnative.dev/patterns/agent-loop-termination-pattern), [LeanOps](https://leanopstech.com/blog/ai-agent-max-turns/), [Vansh Verma](https://vanshverma.com/notes/multiagent-stopping-decision) | Guidance or argument without measurements; some vendor-authored | Treat as hypotheses; test any pattern adopted from them |
| Anthropic multi-agent research post | [post](https://www.anthropic.com/engineering/multi-agent-research-system) | Dated June 2025, before the preferred window; page modified Oct 2026 | Confirm the numbers still hold for current models |

Also not done: a live GitHub search for more budget-specific repos with their own star counts, because the API was rate limited.

## Sources

All pages were opened through a fetch tool that returns a model-written summary of the page, not the raw text. Treat every item as read via summary. Where a page showed no date, that is stated.

### Papers

| Date | Source | Note |
| --- | --- | --- |
| 25 Nov 2026 | [MeterRouter, Xu et al.](https://arxiv.org/html/2611.34327v1) | Dollar-budget routing for multi-agent graphs. Limitations section not read. |
| 17 Sep 2026 | [When to Use Subagents (SAIGE), Yuan et al.](https://arxiv.org/html/2609.19759) | Delegation tax and when subagents help. Ablations cut off. |
| Jul 2026 | [When Does Learning to Stop Help?, Dong, Qin, Shah](https://arxiv.org/html/2606.30852v2) | Cost-aware early exits; serving regime matters. Stated date 7 Jul 2026. |
| Aug 2026 (v2) | [Budget-Aware Tool Use Enables Effective Agent Scaling, Liu et al. (Google)](https://arxiv.org/html/2511.17006v2) | Budget Tracker and BATS; COLM 2026 per the repo. Original posting Nov 2025. Appendix not read. |
| 2026, undated | [Budget-Aware Value Tree Search, Li et al.](https://arxiv.org/html/2603.12634v1) | Budget-shaped exploration. Four QA benchmarks only. |
| 2026, ICML | [Conformal Thinking, Wang et al.](https://arxiv.org/html/2602.03814v2) | Risk control for early stopping. Math and science only. |
| 2026, undated | [Budgeted Act-or-Defer, Wang et al. (AWS)](https://arxiv.org/pdf/2606.29654) | Risk-budget stop and human deferral. Multiple choice only. |
| 2026, undated | [ZEBRA, Hamri and Talgam-Cohen](https://arxiv.org/pdf/2605.20485) | One-shot phase budget split. Small benchmarks. |
| 2026, undated | [Retrieval-conditioned topology selection, Talluri et al.](https://arxiv.org/html/2605.05657) | Static budget conservation. Independent authors, proxy harness. |
| 2026, undated | [Agent Contracts, Ye and Tan](https://arxiv.org/pdf/2601.08815) | Contract tuple with conservation. COINE 2026 at AAMAS. Small experiments, own implementation. |
| 2 Apr 2026 | [Single-Agent LLMs Outperform Multi-Agent Systems, Tran and Kiela](https://arxiv.org/html/2604.02460v1) | Equal thinking-token budgets. Appendix not read. |
| May 2026 | [RL for LLM-based Multi-Agent Systems through Orchestration Traces](https://arxiv.org/abs/2605.02801) | Survey. Listed in search only; not opened. I know its content only through the blog below. |

### Vendor docs and engineering posts

| Date | Source | Note |
| --- | --- | --- |
| Current, Dec 2026 | [Claude Agent SDK: how the agent loop works](https://code.claude.com/docs/en/agent-sdk/agent-loop) | `max_turns`, `max_budget_usd`, result subtypes, headroom. Primary doc. |
| Beta, header dated 2026-03-13 | [Claude API: task budgets](https://platform.claude.com/docs/en/build-with-claude/task-budgets) | Advisory budget, 20,000 token minimum. Primary doc. |
| 13 Jun 2025, modified Oct 2026 | [Anthropic: multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) | Effort scaling and overspend failure modes. |

### Third-party writing (weaker evidence)

| Date | Source | Note |
| --- | --- | --- |
| 12 Jul 2026 | [LeanOps: default loop limits in 5 frameworks](https://leanopstech.com/blog/ai-agent-max-turns/) | Defaults linked to project docs, but cost estimates are the author's. |
| 27 May 2026 | [Vansh Verma: nobody trained an RL model for the stopping decision](https://vanshverma.com/notes/multiagent-stopping-decision) | Argument post. Its numbers are illustrative and its claims are not backed by experiments. |

### GitHub repositories

Star counts come from stored page copies (fetch date shown) except where noted. None had its code read, so none supports a claim about its stopping logic.

| Repo | Stars | Fetched | Relevance |
| --- | --- | --- | --- |
| [OpenHands/OpenHands](https://github.com/All-Hands-AI/OpenHands) | about 94.0k | 22 Nov 2026 | Coding-agent platform; budget and stuck-detection features not confirmed from page. |
| [BerriAI/litellm](https://github.com/BerriAI/litellm) | about 61.3k | 15 Oct 2026 | Gateway with spend tracking and virtual keys; budget fields not confirmed. |
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | about 44.0k | 28 Oct 2026 | Recursion limit documented by LeanOps, not on the repo page. |
| [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | about 30.4k | 28 Oct 2026 | `max_turns` default 10 per LeanOps; guardrails listed on page. |
| [SWE-agent/mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent) | about 10.2k | 1 Dec 2026 | Minimal agent loop; cost and step limits not confirmed from page. |
| [TokenRhythm/opensquilla](https://github.com/TokenRhythm/opensquilla) | 7,185 | 9 Dec 2026 (live search) | Description only: token-efficient agent. Not opened. |
| [cosmicstack-labs/mercury-agent](https://github.com/cosmicstack-labs/mercury-agent) | 4,111 | 9 Dec 2026 (live search) | Description only: token budgets and permission-scoped tools. Not opened. |
| [google-research/budget-aware-agent](https://github.com/google-research/budget-aware-agent) | 24 | 13 Nov 2026 | Reference code for Budget Tracker and BATS; Apache-2.0. |

Second-pass reads of repo code and docs (each opened through a fetch tool, summaries only):

- [openai-agents-python `run.py`](https://raw.githubusercontent.com/openai/openai-agents-python/main/src/agents/run.py): `max_turns` enforcement and error handlers. Stored copy fetched 1 Nov 2026; truncated at 100,000 characters.
- [LiteLLM proxy budgets doc](https://docs.litellm.ai/docs/proxy/users): scopes, reservation, limits. Fetched 8 Dec 2026. The budget hook source file was not read because the fetch service was rate limited.
- [OpenHands `agent_controller.py` (mirror)](https://huggingface.co/spaces/ar08/zzz/blob/main/openhands/controller/agent_controller.py): limit and stuck handling. A paused personal copy, about two years old, so weak evidence for today's code. The official repo files could not be fetched.
- [Codewhale issue #7434](https://github.com/codewhale-hq/Codewhale/issues/7434): sub-agent budget stop and clipped results, opened 20 Nov 2026, closed 24 Nov 2026. Star count not shown.
- [Cycles: when budget runs out](https://runcycles.io/blog/when-budget-runs-out-graceful-degradation-patterns-for-ai-agents), 6 Apr 2026: vendor post, no measurements.
- [Agent Native: loop termination pattern](https://www.agentnative.dev/patterns/agent-loop-termination-pattern), 26 Jul 2026: commercial site, guidance without measurements.

Still open: a live GitHub search for budget-specific repos and the budget hook code in LiteLLM are not done, because the live GitHub API was rate limited and the fetch service capped visits to github.com. Search results also surfaced unread small repos and posts on runaway-agent guardrails (for example [agentic-ready](https://www.getreadyforagents.com/blog/agent-cost-runaway-detection-token-enforcement-production/)); they are not used as evidence.

---

<a id="source-16"></a>

## Appendix 16. Observability and evaluation

# Observability and evaluation

## Short answer

Trace everything as one typed span tree with full inputs (not just outputs), keep outcome and process grades separate, and grade the harness as a model-harness pair over repeated trials. Full-context traces roughly double step-level failure attribution accuracy, yet the best published step-level accuracy is still only about 30–38%. Attribution therefore has to be a hint to a human or a replay check, not an automatic verdict.

For TurboGoost this means four layers. First, emit OpenTelemetry GenAI-style spans, which are still in Development status, so keep an adapter layer. Second, record every handoff payload as its own span. Third, grade the outcome (final state) and the process (per-step quality) independently. Fourth, mine failed traces into eval cases that are split into optimization and holdout sets before any harness change is accepted.

Evidence strength: the numbers below come from page summaries and stored copies of the sources, not full-text reads. The source list flags each one.

## Critical lessons and patterns

Evidence strength: **strong** means several independent papers agree; **medium** means one or two papers or one benchmark; **weak** means a vendor guide, secondary source, or one passing mention. All papers are preprints or conference papers read through extracts.

| \#  | Lesson                                                                                                                              | Evidence                                                                                                                                                                                                                                                                                   | Strength |
|-----|-------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|
| 1   | Failure attribution is a shortlist, not a verdict. Step-level accuracy on natural failures stays at about 30–38%.                   | [Who&When](https://arxiv.org/abs/2505.00212) 14.2% step (ICML 2025); [TraceElephant](https://arxiv.org/html/2604.22708v1) 33.3%; [AgentLocate](https://arxiv.org/html/2607.07989) 38.1%; [RecordRoute](https://arxiv.org/pdf/2611.33022) 27.1% on TraceElephant                            | Strong   |
| 2   | Synthetic benchmarks flatter methods. The same method class scores far higher on injected failures than on natural ones.            | [RecordRoute](https://arxiv.org/pdf/2611.33022): 90.9% exact-step pooled on controlled failures but 27.1% on TraceElephant; [AIG](https://arxiv.org/pdf/2608.24361): 55.2% on Who&When algorithm-generated vs 29.3% hand-crafted                                                           | Medium   |
| 3   | Trace content decides attribution quality: log step inputs and tool results, not only outputs, and keep steps replayable.           | [TraceElephant](https://arxiv.org/html/2604.22708v1): +76% relative at step level with full traces                                                                                                                                                                                         | Medium   |
| 4   | How a trace is represented matters as much as which model reads it. Condensed graphs or the single suspect record beat the raw log. | [AIG](https://arxiv.org/pdf/2608.24361): step accuracy 46.4% raw log to 55.2% graph with agentic reader; [RecordRoute](https://arxiv.org/pdf/2611.33022): diagnosing from the selected record beats the full trace by 8.2 points                                                           | Medium   |
| 5   | Models blame the wrong agent: they pick late agents that merely report an error ("visibility bias").                                | [AgentLocate](https://www.alphaxiv.org/abs/2607.07989v1) limitations text only                                                                                                                                                                                                             | Weak     |
| 6   | A passing outcome hides process defects. Grade both.                                                                                | [ClawTrack](https://arxiv.org/html/2607.28037): 21.2% of passes were lucky; [TraceTrial-Bench](https://arxiv.org/abs/2610.32285): 31.1% of successes failed a harness criterion; [Anthropic](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents): check real end state | Strong   |
| 7   | Capability belongs to the model-harness pair, and harness choice alone moves results by 20+ points.                                 | [Harness-Bench](https://arxiv.org/abs/2605.27922): 60.0% to 81.6% completion across harnesses; [TraceTrial-Bench](https://arxiv.org/abs/2610.32285): 59.8% to 72.0%                                                                                                                        | Strong   |
| 8   | Automatic harness improvement works but overfits and saturates early, so it needs a holdout and human review.                       | [Evo-Bench](https://arxiv.org/abs/2608.09096): +16.6 points, early saturation, single runs; [Better Harness](https://www.langchain.com/blog/better-harness-a-recipe-for-harness-hill-climbing-with-evals): recipe, no numbers                                                              | Medium   |
| 9   | Tracing standards are unfinished. Isolate them behind an adapter.                                                                   | [OTel GenAI explainer](https://dev.to/azena-ai/opentelemetrys-genai-semantic-conventions-are-not-stable-yet-heres-what-actually-shipped-in-2026-3mke): still in Development at Jul 2026 (secondary source)                                                                                 | Weak     |

**Adopt**

- Span-per-handoff tracing with full inputs and replay, content-addressed.

- Cheap anomaly or rule filter, then a condensed trace view, then an LLM attributor, then a human reading a ranked shortlist.

- Dual-gate grading (outcome plus process) over repeated trials, reported as pass^k.

- Per model-harness scorecards, run on the small model and a reference model.

- Trace-to-eval flywheel with a holdout split and a permanent regression subset.

**Avoid**

- Acting automatically on an attribution, such as rolling back or blaming an agent.

- Output-only logging.

- Judging a harness change on the same evals that guided it.

- Trusting benchmark numbers from injected-failure datasets as a forecast for real runs.

- Hard-coding OpenTelemetry attribute names.

## Key findings

**1. Failure attribution is far from solved, and context in the trace matters most.**

- The original [Who&When benchmark](https://arxiv.org/abs/2505.00212) (Apr 2025, published at ICML 2025; 127 multi-agent systems) found the best method names the responsible agent 53.5% of the time but the decisive step only 14.2%. Some methods scored below random.

- [TraceElephant](https://arxiv.org/html/2604.22708v1) (Apr 2026; 220 failed traces) shows that full traces with step inputs and tool logs lift attribution about 22% relative at agent level and 76% at step level over output-only traces. Best results were about 66.7% agent and 33.3% step accuracy, using replay and counterfactual checks. Step-level attribution degrades most when information is missing.

- [AgentLocate](https://arxiv.org/html/2607.07989) (Jul 2026) uses a judge, three evaluators and confidence-weighted voting. With a Qwen-7B model it reports 69.05% agent and 38.10% step accuracy on the algorithm-generated set. It also cost \$0.148 against \$3.204 for [AgenTracer](https://arxiv.org/abs/2509.03312).

- [DuoTrace](https://arxiv.org/html/2608.29646) (Aug 2026) filters a trace to its most anomalous nodes before an LLM attributes blame. It cuts tokens by 43–73%. Reported gains differ by page: 11.2% agent and 7.7% step on the full-text page, 8.7% and 7.0% in a mirror's abstract, so treat the gain as roughly 7–11%. Its authors warn that anomaly is not causal responsibility.

**2. Grade the process as well as the outcome.**

- [ClawTrack](https://arxiv.org/html/2607.28037) (Jul 2026; 320 tasks, 21 models, 16,000+ trials) requires both a task score of 0.75 or more and a process score of 0.60 or more. That dual gate filters out 21.2% of lucky passes. Result verification was the most common process bottleneck.

- [Anthropic](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) (Jan 2026, modified Oct 2026) recommends grading what the agent produced, not the exact path, and checking the real end state, since an agent may claim a booking the database does not show. It also separates pass@k from pass^k: a 75% per-trial rate gives only about 42% pass^3.

**3. The harness is a first-class thing to measure.**

- [Harness-Bench](https://arxiv.org/abs/2605.27922) (May 2026, v2 Oct 2026; 5,194 trajectories) argues capability should be reported per model-harness pair. It names recurring "execution-alignment" failures, where reasoning detaches from tool feedback or workspace state.

- [TraceTrial-Bench](https://arxiv.org/abs/2610.32285) (Oct 2026; 3,420 runs) splits harness reliability into seven components: context, execution, governance, lifecycle, observability, tools and verification. Harness scores ranged 59.8% to 72.0%, and 31.1% of runs succeeded despite failing at least one harness criterion.

- [Evo-Bench](https://www.alphaxiv.org/abs/2608.09096) (Aug 2026) finds models can improve a harness autonomously by up to 16.6 points and the improvements transfer across policy models. Gains saturate early and are weak on workflow-specific tasks.

**4. Improving a harness needs eval hygiene.** LangChain's [Better Harness](https://www.langchain.com/blog/better-harness-a-recipe-for-harness-hill-climbing-with-evals) (Apr 2026) sources evals from production traces, tags them by behavior, splits optimization from holdout, keeps a regression subset, and adds human review. The post reports no numeric scores.

**5. Tracing standards exist but are unstable.** OpenTelemetry [GenAI conventions](https://dev.to/azena-ai/opentelemetrys-genai-semantic-conventions-are-not-stable-yet-heres-what-actually-shipped-in-2026-3mke) were still in Development as of Jul 2026. They model `invoke_agent` containing `chat` containing `execute_tool` spans, plus `invoke_workflow`, `plan` and memory operations. Prompt content is opt-in. This is a secondary source; the official spec page I could open only pointed to a new repository.

**6. Production practice.** [Braintrust](https://www.braintrust.dev/articles/agent-observability-complete-guide-2026) (Jun 2026; vendor guide) recommends typed spans and a handoff payload span nested under the receiving agent, so a bad output can be traced to incomplete context. [Anthropic's multi-agent write-up](https://www.anthropic.com/engineering/multi-agent-research-system) (Jun 2025) found nondeterminism undebuggable until full production tracing was added. It tracked decision patterns rather than conversation contents for privacy, and started evals with about 20 real queries.

**Details from the deeper read of four papers**

- **Harness effects are large and not explained by the model.** [Harness-Bench](https://arxiv.org/html/2605.27922v1) ran 6 configurable harnesses (OpenClaw, ZeroClaw, Hermes, Moltis, NullClaw, NanoBot) plus Codex over 8 model backends. Completion ranged from 60.0% (OpenClaw) to 81.6% (NanoBot), a 23.8-point overall-score gap. Stronger backends varied less across harnesses. Output-contract violations caused 36.4% of failed trajectories.

- **A harness criterion can be unmet while the task passes.** In [TraceTrial-Bench](https://arxiv.org/html/2610.32285) the observability component has only 7 tasks and verification only 1, so its component scores say little. Failure attribution there declares each mechanism as a harness endpoint, an agent endpoint and the distortion between them. A link counts only after manual review of event order, so validated links are an explicit human step.

- **Harness evolution is not yet reliable.** In [Evo-Bench](https://arxiv.org/html/2608.09096) the evolver sees only a 160-task validation suite and the frozen result is scored on 448 disjoint tasks. Evolved harnesses lifted a weak policy model from 13.9 to 27.9–29.2 overall. No evolved harness beat the hand-built one on Search or Office tasks. Top evolvers peaked early and then introduced harmful edits. All experiments were single runs.

- **Attribution validates local, not global, responsibility.** [TraceElephant's](https://arxiv.org/html/2604.22708v1) dynamic method replays a window of k=3 steps and states it confirms local responsibility, not that a step was causally sufficient for the failure. The authors also could not reproduce several earlier methods, which they left out.

## Competing approaches

| Approach                                                                       | What it does                                                                  | Reported strength                                                     | Tradeoff                                                                          |
|--------------------------------------------------------------------------------|-------------------------------------------------------------------------------|-----------------------------------------------------------------------|-----------------------------------------------------------------------------------|
| Output-only LLM attribution (All-at-Once, Who&When style)                      | One judge reads agent outputs and names agent and step                        | About 51% agent, 16% step in TraceElephant; 53.5% / 14.2% in Who&When | Cheap, but step-level accuracy is near useless                                    |
| Full-trace agentic attribution with replay and counterfactuals (TraceElephant) | Judge sees step inputs and tool logs, can re-run steps                        | About 66.7% agent, 33.3% step                                         | Needs full capture and a replayable environment; slower                           |
| Voting ensemble plus fine-tuned judge (AgentLocate)                            | Judge plus three evaluators, confidence-weighted                              | 69.05% agent, 38.10% step on one set with a 7B model                  | Reported on two benchmarks; needs fine-tuning data                                |
| Anomaly pre-filter (DuoTrace)                                                  | Learns normal traces, hands the odd 20% of nodes to a judge                   | +11.2% agent, +7.7% step; 43–73% fewer tokens                         | Needs clean normal traces; anomaly is not causation                               |
| Outcome-only grading                                                           | Checks final state or answer                                                  | Simple, robust to path variation (Anthropic)                          | Cannot tell luck from skill; no diagnosis                                         |
| Outcome plus process grading (ClawTrack)                                       | Scores each turn on goal alignment, efficiency, information use, verification | Filters 21.2% of lucky passes; judges agree at r = 0.81               | Rubric cost; process score is only moderately correlated with success (r = 0.466) |
| Online scoring on live traces (Braintrust-style)                               | Scorers run on sampled production traffic                                     | Catches regressions as they happen                                    | Vendor guidance, no controlled evidence; judge cost                               |
| Autonomous harness evolution (Evo-Bench)                                       | An LLM edits prompts, code and tools against evals                            | Up to +16.6 points; transfers across models                           | Early saturation; overfits without holdout                                        |
| Human-gated hill-climbing (Better Harness)                                     | Trace-derived evals, holdout split, human review                              | Qualitative only                                                      | Slower; depends on eval quality                                                   |

## Design patterns for TurboGoost

1.  **One span tree, OpenTelemetry-shaped.** Emit `invoke_workflow` \> `invoke_agent` \> `chat` \> `execute_tool`, with `plan` and memory spans, so any of the open-source backends below can ingest it. Put a thin adapter between TurboGoost events and the attribute names, because the GenAI conventions are still in Development and attribute names have been removed, not only renamed.

2.  **Handoffs are spans.** Record each delegation payload (the context a child received) and each return payload as their own span, linked to parent and child. This is the data [TraceElephant](https://arxiv.org/html/2604.22708v1) shows attribution needs, and the one place intent and context loss become visible.

3.  **Capture full step inputs, not only outputs.** Store the exact prompt, tool arguments and tool results per step, content-addressed so identical context is stored once. This also makes replay possible. Keep content capture opt-in per environment for privacy.

4.  **Replayable steps.** Make each step re-runnable from its recorded inputs so attribution can test a counterfactual (re-run step N with a fixed input) instead of guessing. This is what lifted step accuracy in [TraceElephant's](https://arxiv.org/html/2604.22708v1) dynamic method.

5.  **Cheap filter, then judge, then human.** Score nodes for anomaly or rule violations first, hand only the top slice to an LLM attributor, and show the human a ranked shortlist of candidate agents and steps with the evidence. Never auto-act on an attribution, since step-level accuracy is about 30–38% at best.

6.  **Two-axis grading.** Grade outcome by checking the real end state, and grade process separately (goal alignment, efficiency, information use, verification). Require both to pass, and report pass^k over repeated trials, not one run.

7.  **Harness scorecard by component.** Report results per model-harness pair, and break harness health into context, execution, governance, lifecycle, observability, tools and verification, as [TraceTrial-Bench](https://arxiv.org/abs/2610.32285) does. Track how often runs succeed despite a harness-criterion failure (31.1% in that study) as a leading risk signal.

8.  **Trace-to-eval flywheel with a holdout.** Every failed or human-corrected run becomes a tagged eval case. Split cases into optimization and holdout sets before any harness edit, keep a regression subset that must always pass, and retire saturated evals.

9.  **Cheap-model check.** Because TurboGoost targets smaller models, run the same eval set on the small model and a reference model. A gap that closes after a harness change is the metric that matters for the harness-model concept.

## Overlaps with other concepts

- **Verification and escalation (6):** attribution output is the evidence a verifier or human needs; outcome and process grading is the verification signal itself.

- **Intent preservation (8) and context isolation (2):** handoff spans are where lost constraints show up. Compare what the parent intended with what the child received.

- **Harness-model interaction (7):** per-pair scorecards and harness-evolution loops are how the small-model gap gets measured.

- **Evidence-driven replanning (5):** attribution results are what triggers a replan; replans themselves should be spans.

- **Durable state (new):** replay needs checkpoints and stored step inputs, so the two share one store.

- **Budgets and stopping (new):** token and time per span feed budgets; [Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system) found token use explained about 80% of BrowseComp variance.

- **Security and trust (new):** trace content captures sensitive data and injected instructions; capture needs redaction and access control.

## Open questions

- Do attribution methods trained on Who&When-style systems transfer to a recursive, dynamically delegating harness? None of the benchmarks cover recursion depth.

- Can step-level attribution exceed about 40% without replay? If not, replay support becomes a hard requirement.

- How large must the holdout set be for small-sample harness hill-climbing to be trustworthy? Better Harness gives no numbers.

- Which process rubrics hold up with a small model as judge? AgentLocate and Agentic CLEAR use 7B to 120B judges but on different tasks.

- Will OpenTelemetry GenAI conventions reach Stable, and with which attribute names?

- What is the storage and privacy cost of full-input capture at TurboGoost's expected run volume?

- Several figures here come from page summaries (see source flags); the key papers should be read in full before any are cited as a design basis.

## Needs further review

Nothing in this doc has been checked against a full paper or against code. Items below are listed by what is still unverified and what check settles it.

| Item                                                                                                                                                                                                           | What is unverified                                                                                                                                                                                                                                                                                    | Check needed                                                                                                    |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------|
| All papers in the source tables                                                                                                                                                                                | Read as fetch-tool extracts of stored copies; arxiv.org is blocked from this session's shell                                                                                                                                                                                                          | Open each PDF and confirm the numbers quoted in Key findings and the lessons table                              |
| [TraceElephant](https://arxiv.org/html/2604.22708v1), [TraceTrial-Bench](https://arxiv.org/html/2610.32285), [Evo-Bench](https://arxiv.org/html/2608.09096)                                                    | Last ~20,000 characters of each page were not read; TraceTrial-Bench's per-harness score table was not seen                                                                                                                                                                                           | Read the results and appendix sections; confirm the 31.1% and 59.8–72.0% figures                                |
| [Harness-Bench](https://arxiv.org/html/2605.27922v1)                                                                                                                                                           | Table 2 completion figures come from an extract; the harnesses it tests (OpenClaw, ZeroClaw, Hermes, Moltis, NullClaw, NanoBot) have no verified links                                                                                                                                                | Check Table 2 against the PDF and find each harness's repository                                                |
| [AgentLocate](https://www.alphaxiv.org/abs/2607.07989v1)                                                                                                                                                       | Venue unconfirmed (one search listing mentions COLM 2026, the page itself does not); results use a 7B model on two benchmarks                                                                                                                                                                         | Check the venue and whether step accuracy holds with a stronger judge                                           |
| [DuoTrace](https://arxiv.org/pdf/2608.29646)                                                                                                                                                                   | Two pages give different gains (11.2% and 7.7% versus 8.7% and 7.0%); no limitations check against code                                                                                                                                                                                               | Compare v1 and the latest version of the abstract and results table                                             |
| [RecordRoute](https://arxiv.org/pdf/2611.33022) and [AIG](https://arxiv.org/pdf/2608.24361)                                                                                                                    | Undated; baselines partly re-run by the authors; AIG tested only on Who&When                                                                                                                                                                                                                          | Confirm dates, venues and independent replication                                                               |
| [Agent-as-a-Judge survey (2611.18067)](https://arxiv.org/pdf/2611.18067)                                                                                                                                       | Undated; may be confused with [2601.05111](https://arxiv.org/abs/2601.05111)                                                                                                                                                                                                                          | Confirm title, authors and date for each                                                                        |
| [Towards Self-Improving Error Diagnosis](https://arxiv.org/html/2604.17658v1)                                                                                                                                  | Surfaced in search; never opened                                                                                                                                                                                                                                                                      | Read before citing                                                                                              |
| Lessons 1–2                                                                                                                                                                                                    | Accuracies come from different benchmarks, so they are not directly comparable                                                                                                                                                                                                                        | Re-run a common method on one benchmark, or compare only within a paper                                         |
| Anthropic posts ([evals](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents), [multi-agent](https://www.anthropic.com/engineering/multi-agent-research-system))                            | Evals post was modified Oct 2026 after its Jan 2026 date; BrowseComp variance figure is second-hand from an extract                                                                                                                                                                                   | Reread both pages and confirm the pass^k example and the 80% figure                                             |
| [Better Harness](https://www.langchain.com/blog/better-harness-a-recipe-for-harness-hill-climbing-with-evals), [Braintrust guide](https://www.braintrust.dev/articles/agent-observability-complete-guide-2026) | Vendor content with no controlled evidence                                                                                                                                                                                                                                                            | Treat as practice reports; look for independent measurements                                                    |
| OpenTelemetry GenAI status                                                                                                                                                                                     | Official spec page redirected to [a new repo](https://github.com/open-telemetry/semantic-conventions-genai) whose page showed no span definitions; status comes from a dev.to article                                                                                                                 | Read the repo's docs and changelog for span names and stability                                                 |
| GitHub star counts                                                                                                                                                                                             | Taken from the search API on 2026-12-09; counts and "last push" dates move daily                                                                                                                                                                                                                      | Refresh before quoting; search-index lag is possible                                                            |
| GitHub repositories                                                                                                                                                                                            | Only descriptions read, no code, licences or maintenance review; [AgentOps](https://github.com/AgentOps-AI/agentops) has no push since 2026-06; [langsmith-sdk](https://github.com/langchain-ai/langsmith-sdk) is archived; [TRAIL repo](https://github.com/patronus-ai/trail-benchmark) has 24 stars | Check licence, release cadence and OTel support before adopting any                                             |
| [Who&When code](https://github.com/ag2ai/Agents_Failure_Attribution)                                                                                                                                           | Assumed to be the paper's official repo because it came up in search with the paper                                                                                                                                                                                                                   | Confirm it is linked from the paper                                                                             |
| Design patterns section                                                                                                                                                                                        | My synthesis from the sources, not tested in any harness                                                                                                                                                                                                                                              | Prototype pattern 3 and 4 (full-input capture and replay) and measure attribution accuracy on TurboGoost traces |

## Sources

arxiv.org is blocked from this session's shell, so I could not download any PDF. Every page was read through a fetch tool that returns model-written extracts of stored copies. For TraceElephant, TraceTrial-Bench, Harness-Bench and Evo-Bench I ran a second, targeted pass over the body text (most of each page, but not the last ~20,000 characters of three of them). Treat all figures as extracts to verify against the papers, not as literal full-text reads. Dates are as shown on each page. Search-listed arXiv IDs follow the arXiv year-month scheme.

### Scientific papers

| Date                             | Source                                                                               | Note                                                                | Evidence                                                            |
|----------------------------------|--------------------------------------------------------------------------------------|---------------------------------------------------------------------|---------------------------------------------------------------------|
| 2026-10-23                       | [Trial by Trace / TraceTrial-Bench](https://arxiv.org/abs/2610.32285)                | Seven-component harness reliability benchmark; 95 tasks, 3,420 runs | Abstract summary                                                    |
| 2026-08-11                       | [Evo-Bench](https://www.alphaxiv.org/abs/2608.09096)                                 | Can LLMs improve an agent harness; up to +16.6 points               | Abstract summary (alphaxiv page)                                    |
| 2026-07-30                       | [ClawTrack](https://arxiv.org/html/2607.28037)                                       | Outcome plus process grading; 320 tasks, 21 models                  | Summary of first 100k characters                                    |
| 2026-07-08                       | [Who Broke the System? / AgentLocate](https://arxiv.org/html/2607.07989)             | Judge plus evaluators for localization                              | Extract; date from alphaxiv page; venue unconfirmed                 |
| 2026-08-30                       | [Cascade Failure Attribution / DuoTrace](https://arxiv.org/html/2608.29646)          | Anomaly filter before attribution                                   | Extract; date from a mirror page; gain figures differ between pages |
| 2026-05-27 (v2 2026-10-15)       | [Harness-Bench](https://arxiv.org/abs/2605.27922)                                    | Harness effects across models; 5,194 trajectories                   | Abstract summary; no per-harness numbers read                       |
| 2026-05-21                       | [Agentic CLEAR](https://arxiv.org/html/2605.22608v1)                                 | IBM; system, trace and node-level judgment                          | Summary of first 100k characters                                    |
| 2026-04-24                       | [TraceElephant](https://arxiv.org/html/2604.22708v1)                                 | Full-trace attribution benchmark; 220 failed traces                 | Summary of first 100k characters                                    |
| 2026 (undated)                   | [Survey on Agent-as-a-Judge](https://arxiv.org/pdf/2611.18067)                       | Evidence-gathering judges; gains uneven                             | Summary; undated; weak                                              |
| 2025-04-30; ICML 2025 (PMLR 267) | [Who&When](https://arxiv.org/abs/2505.00212)                                         | Original attribution benchmark; 53.5% agent, 14.2% step             | Abstract summary                                                    |
| 2026 (not opened)                | [Towards Self-Improving Error Diagnosis in MAS](https://arxiv.org/html/2604.17658v1) | Surfaced in search; fetch was rate-limited                          | Title only; not used for claims                                     |

Added in the second pass:

| Date                                           | Source                                                                    | Note                                                                                                                                  | Evidence                                               |
|------------------------------------------------|---------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------|
| 2026 (undated; references from about Aug 2026) | [Adaptive Influence Graphs](https://arxiv.org/pdf/2608.24361)             | Tel Aviv University and AWS; builds a graph of the trace, then an agent reads it; 55.2% step accuracy on Who&When algorithm-generated | Extract; undated; only Who&When tested                 |
| 2026 (undated; likely late 2026)               | [RecordRoute](https://arxiv.org/pdf/2611.33022)                           | Trained ranker picks the suspect record, then diagnoses the error mode; 27.06% on TraceElephant                                       | Extract; undated; some baselines re-run by the authors |
| 2026-01-08                                     | [Agent-as-a-Judge (survey, 2601.05111)](https://arxiv.org/abs/2601.05111) | Taxonomy of agentic judges; the undated survey above is a different paper                                                             | Abstract only                                          |

Also cited inline, with direct links:

| Date                           | Source                                         | Note                                                                                                                         | Evidence                          |
|--------------------------------|------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------|-----------------------------------|
| 2025-09 (ID); ICLR 2026 poster | [AgenTracer](https://arxiv.org/abs/2509.03312) | Failure-tracer baseline that AgentLocate compares against; ICLR page: [poster](https://iclr.cc/virtual/2026/poster/10007726) | Search listing only; not opened   |
| 2025-05 (ID)                   | [TRAIL](https://arxiv.org/abs/2505.08638)      | Trace reasoning and issue localization benchmark; repo and dataset linked in the GitHub table                                | Search listing only; not opened   |
| 2026 (ID 2608.10646)           | [ASCon](https://arxiv.org/pdf/2608.10646)      | Baseline named in RecordRoute; surfaced in search                                                                            | Title only; not used for claims   |
| 2026 (ID 2606.03467)           | [StepFinder](https://arxiv.org/pdf/2606.03467) | Baseline named in RecordRoute; surfaced in search                                                                            | Title only; not used for claims   |
| 2025-09 (ID)                   | [RAFFLES](https://arxiv.org/abs/2509.06822)    | Previous best step accuracy (51.6%) cited by the AIG paper                                                                   | Title only; figure is second-hand |

### Lab and engineering publications

| Date                             | Source                                                                                                                                                                     | Note                                                               | Evidence                                     |
|----------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------|----------------------------------------------|
| 2026-01-09 (modified 2026-10-18) | [Anthropic: Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)                                                      | Transcripts, graders, pass@k vs pass^k                             | Summary                                      |
| 2025-06-13                       | [Anthropic: Multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)                                                                | Production tracing, small-sample evals, token variance             | Summary                                      |
| 2026-04-08                       | [LangChain: Better Harness](https://www.langchain.com/blog/better-harness-a-recipe-for-harness-hill-climbing-with-evals)                                                   | Trace-derived evals, holdout split; no numbers                     | Summary                                      |
| 2026-06-21                       | [Braintrust: Agent observability guide](https://www.braintrust.dev/articles/agent-observability-complete-guide-2026)                                                       | Typed spans, handoff spans, online scoring; vendor content         | Summary; vendor                              |
| 2026-07-16                       | [OTel GenAI conventions explained (dev.to)](https://dev.to/azena-ai/opentelemetrys-genai-semantic-conventions-are-not-stable-yet-heres-what-actually-shipped-in-2026-3mke) | Span names, stability status, v1.41.0 and v1.42.0 changes          | Secondary source; weak                       |
| 2026                             | [OpenTelemetry GenAI semconv repo](https://github.com/open-telemetry/semantic-conventions-genai)                                                                           | Official home; page read did not show span definitions or releases | Primary but not verified; 504 stars at fetch |

### High-star GitHub repositories

Star counts and last-push dates come from the GitHub search API on 2026-12-09. I read only repository descriptions, not code. The Who&When code is [ag2ai/Agents_Failure_Attribution](https://github.com/ag2ai/Agents_Failure_Attribution): 397 stars, last push 2026-10-30.

| Repo                                                                                          | Stars  | Last push  | What it is                                                                    |
|-----------------------------------------------------------------------------------------------|--------|------------|-------------------------------------------------------------------------------|
| [langfuse/langfuse](https://github.com/langfuse/langfuse)                                     | 38,378 | 2026-12-09 | Open-source agent observability, evals and prompt management on OpenTelemetry |
| [comet-ml/opik](https://github.com/comet-ml/opik)                                             | 23,591 | 2026-12-09 | Tracing, automated evals, dashboards for agentic workflows                    |
| [Arize-ai/phoenix](https://github.com/Arize-ai/phoenix)                                       | 12,593 | 2026-12-09 | AI observability and evaluation                                               |
| [traceloop/openllmetry](https://github.com/traceloop/openllmetry)                             | 7,568  | 2026-12-08 | OpenTelemetry-based GenAI instrumentation                                     |
| [Helicone/helicone](https://github.com/Helicone/helicone)                                     | 6,312  | 2026-12-08 | LLM observability proxy and evals                                             |
| [AgentOps-AI/agentops](https://github.com/AgentOps-AI/agentops)                               | 5,996  | 2026-06-25 | Agent monitoring SDK; no push for about five months                           |
| [pydantic/logfire](https://github.com/pydantic/logfire)                                       | 4,583  | 2026-12-07 | OpenTelemetry-based observability for LLM and agent systems                   |
| [UKGovernmentBEIS/inspect_ai](https://github.com/UKGovernmentBEIS/inspect_ai)                 | 3,477  | 2026-12-09 | UK AISI evaluation framework                                                  |
| [openlit/openlit](https://github.com/openlit/openlit)                                         | 3,142  | 2026-12-08 | OpenTelemetry-native agent and LLM observability                              |
| [open-telemetry/opentelemetry-python](https://github.com/open-telemetry/opentelemetry-python) | 2,738  | 2026-12-09 | Reference SDK the spans would be emitted through                              |
| [Arize-ai/openinference](https://github.com/Arize-ai/openinference)                           | 1,360  | 2026-12-08 | Instrumentation conventions for AI tracing                                    |
| [langchain-ai/openevals](https://github.com/langchain-ai/openevals)                           | 1,267  | 2026-12-08 | Evaluator library                                                             |
| [wandb/weave](https://github.com/wandb/weave)                                                 | 1,153  | 2026-12-08 | W&B toolkit for tracing and evaluating AI apps                                |
| [langchain-ai/langsmith-sdk](https://github.com/langchain-ai/langsmith-sdk)                   | 1,087  | 2026-10-16 | Archived 2026-10-16; split into language-specific repos                       |

The repo list shows that the ecosystem has converged on OpenTelemetry-based tracing. It does not show which backend is best, and star counts measure popularity, not quality.

Additional repositories, counted on 2026-12-09 after the rate limit cleared:

| Repo                                                                                | Stars  | Last push  | What it is                                                                                                        |
|-------------------------------------------------------------------------------------|--------|------------|-------------------------------------------------------------------------------------------------------------------|
| [mlflow/mlflow](https://github.com/mlflow/mlflow)                                   | 29,153 | 2026-12-09 | ML and agent tracking, tracing and evaluation platform                                                            |
| [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo)                       | 28,161 | 2026-12-09 | Eval and red-team test runner                                                                                     |
| [confident-ai/deepeval](https://github.com/confident-ai/deepeval)                   | 20,108 | 2026-12-04 | LLM and agent evaluation framework                                                                                |
| [UKGovernmentBEIS/inspect_evals](https://github.com/UKGovernmentBEIS/inspect_evals) | 776    | 2026-12-08 | Community eval suite for Inspect                                                                                  |
| [patronus-ai/trail-benchmark](https://github.com/patronus-ai/trail-benchmark)       | 24     | 2025-05-14 | [TRAIL](https://arxiv.org/abs/2505.08638) agent-trace error benchmark; low activity, so a data source, not a tool |

---

<a id="source-17"></a>

## Appendix 17. Security and trust boundaries

Security and trust boundaries in multi-agent
harnesses

Short answer
Contain injection with structure, not with model hardening: keep trusted instructions and
untrusted data in separate channels across every agent boundary, fix control flow before
untrusted data is read, give each agent a narrow, attenuating capability set, and enforce
all of it in the environment (sandbox, egress proxy, credentials) rather than in prompts.
Evidence through late 2026 is consistent. Model-level defenses and filters fall to adaptive
attackers, while architectural isolation (CaMeL-style) holds at a measurable utility cost,
and that cost shrinks with stronger planner models.

TurboGoost implication: treat every child agent return, tool output and retrieved
document as tainted data. Pass it between agents as opaque, provenance-tagged
references, never as free text inside a trusted message.


Critical lessons and patterns
Evidence strength: strong = replicated or mechanically proven; moderate = one solid
experiment or primary engineering account; preliminary = single evaluation or summary-
level reading.


 #      Lesson                       Evidence                      Pattern to adopt or avoid

 1      Securing each agent          Moderate: one attack on a     Adopt two-channel calls:
        separately does not          three-agent system, one       trusted message plus
        secure the system; the       benchmark (Peters-Gill et     opaque, tagged variables.
        boundary is where            al.)                          Avoid pasting child
        untrusted data gets                                        output into a parent
        reinterpreted as                                           prompt.
        instructions.

 2      Prompt-level defenses,       Strong: 12 defenses           Avoid treating a filter or
        classifiers and trained-in   broken, plus a second         system-prompt rule as a
        robustness fail against      independent attacker          boundary. Adopt it only
        adaptive attackers.          study (Nasr et al., Kurakin   as one layer.
                                     et al.)




                                                                                                1 / 15
#   Lesson                           Evidence                     Pattern to adopt or avoid

3   Order matters: tools must        Strong for the modelled      Adopt early fence and
    be revoked before the            attacks: mechanised proof,   fresh-session regrant.
    first untrusted read, and        but undated single-author    Avoid per-tool approval
    regranted only in a fresh        preprint (Dongol)            and untagged dual-LLM
    session. Late or mid-plan                                     setups.
    fences leak.

4   Authority must shrink at         Moderate: one synthetic      Adopt attenuating, per-
    every hop, and no shared         experiment (Donno et al.);   task, short-lived
    key may let a holder mint        OWASP ASI03 describes        credentials. Avoid
    it.                              the same failure (OWASP)     inheriting the parent's
                                                                  full permissions or
                                                                  passing tokens through.

5   Containment belongs in           Moderate: primary account    Adopt OS or VM
    the environment, and the         from the vendor              sandbox, default-deny
    custom parts (allowlist          (Anthropic)                  egress, credentials kept
    proxies) fail before the                                      off the guest. Avoid
    standard ones.                                                domain allowlists as a
                                                                  security control.

6   Pre-committed plans give         Moderate: shown              Adopt plan-first with few,
    control-flow integrity, not      independently in two         reviewed branches.
    safety: untrusted data can       papers (Foerster et al.,     Avoid assuming a plan is
    still choose among valid         Peters-Gill et al.)          safe because it was
    branches (branch                                              written before the read.
    steering).                                                    Gate high-impact
                                                                  branches.

7   Every defense costs              Moderate: about 21.6         Adopt a strong planner
    utility, and the cost falls as   points for single-agent      with cheap quarantined
    the planner gets stronger.       CaMeL, about 3.2 more for    workers. Avoid cheap
                                     multi-agent, and falling     models as planners of
                                     with stronger models         untrusted-data
                                     (Peters-Gill et al.)         workflows.

8   Measure against                  Strong (Nasr et al.)         Adopt adaptive red-
    optimizing attackers and                                      teaming in CI. Avoid
    report utility next to                                        static prompt lists as the
    attack success.                                               only test.




                                                                                               2 / 15
One bound to keep in mind: none of these results covers peer-to-peer, cyclic or shared-
state topologies. The multi-CaMeL authors state only a general principle for them: any
channel that can influence another agent's control flow must keep instructions and data
separate, with provenance attached.


Key findings
 1. Per-agent security does not compose. A three-agent system in which every agent
   was individually CaMeL-secure was still attacked successfully, because a downstream
   agent reinterpreted untrusted data as trusted instructions at the boundary (Peters-
   Gill et al., Oct 2026). Their multi-CaMeL protocol passes a trusted message plus an
   opaque variables dictionary. On MultiAgentDojo, attack success was 0.0% (multi-
   CaMeL), 0.2% (single-agent CaMeL) and 12.9% (no CaMeL). Single-agent CaMeL
   cost about 21.6 utility points on AssetOpsBench; multi-CaMeL added about 3.2 more,
   and the cost fell with stronger models. The framework only covers hierarchical agent-
   as-tool trees.
 2. Multi-agent systems add three risks beyond single-model injection: messages
    between agents, privilege escalation through shared tools, and a compromised agent
    steering its orchestrator. In a 6-agent test, 67% of agents had at least one scope
    violation despite system-prompt guardrails. A four-part defense (message signing,
    boundary sanitization, per-role tool scoping, anomaly detection) cut overall injection
   success from 31.2% to 4.2% (Paul and Nandy, Sep 2026). Treat these figures as
   preliminary: it is a single-system evaluation read from a summary.
 3. Model-level defenses and filters are not a security boundary. Twelve published
    defenses (spotlighting, prompt sandwiching, circuit breakers, StruQ, PromptGuard
    and others) were bypassed, mostly above 90% success, by adaptive attackers (Nasr
    et al., Oct 2025). Google DeepMind's agent-swarm attacker found no fully robust
   model, and its authors recommend defense in depth (Kurakin et al., fall 2026).
 4. Fence early, and govern reads as well as calls. A mechanised proof shows that
    revoking injectable tools at the first untrusted read, and regranting them only in a
    fresh session, makes a plan relatively secure. Late or mid-plan fences, tool-level
    approval and untagged dual-LLM setups leak (Dongol, late 2026, undated page). The
    guarantee covers only the modelled attacks, and a fence can block legitimate work.
 5. Pre-committed plans buy control-flow integrity but not safety against steering. The
    canonical pattern catalogue is action-selector, plan-then-execute, map-reduce, dual
    LLM, code-then-execute and context-minimization, and the authors recommend
    combining them (Beurer-Kellner et al., 2025). In computer-use agents, a plan written


                                                                                           3 / 15
   before any screen is observed raised small-model results by up to 19%, yet "Branch
   Steering" still pushes execution down valid but harmful branches (Foerster et al.,
   revised Jun 2026).
 6. Delegated authority must shrink at every hop. In a multi-hop A2A test, 14 of 15
    adversarial conditions were rejected, but a hop could still widen scope because only
   the path was verified, and a holder of a shared HMAC key could forge valid evidence.
   The authors recommend attenuable capabilities such as Macaroons (Donno et al.,
   2026). A2A should adopt the MCP OAuth 2.1 baseline: PKCE S256, resource-bound
   tokens, no token passthrough (Hitachi authors, AAIF, Nov 19, 2026).
 7. Contain at the environment layer; custom components fail first. Anthropic's account
   of Claude Code and Cowork describes OS-level sandboxing (Seatbelt, bubblewrap,
   gVisor, a VM), credentials kept off the guest, and per-session scoped tokens. Its own
   domain allowlist let an attacker exfiltrate through an allowed API host, so it now treats
   an allowlist as a capability grant. Hypervisors and gVisor held up, but the custom
   allowlist proxy did not (Anthropic Engineering, May 25, 2026).
 8. The risk taxonomy has settled. OWASP's 2026 Top 10 for Agentic Applications
    includes goal hijack, tool misuse, identity and privilege abuse, memory and context
   poisoning, insecure inter-agent communication, cascading failures and rogue agents,
   and it names "least agency" as the guiding principle (OWASP GenAI Security Project,
   Dec 9, 2025 for the list; the least-agency wording comes from the Auth0 summary,
   Feb 20, 2026, as the OWASP page I read does not use the term).


Comparison of approaches

Approach          Mechanism           Strength            Cost or            Evidence
                                                          weakness

Prompt            Mark or repeat      Cheap, no           Above 95%          Nasr et al.,
hardening,        instructions to     infrastructure      bypass under       Dongol
spotlighting,     the model                               adaptive search;
sandwiching                                               secure only if
                                                          the model
                                                          honours the
                                                          marking




                                                                                            4 / 15
Approach           Mechanism          Strength           Cost or             Evidence
                                                         weakness

Classifiers and    Detect             Easy to bolt on    Above 90%           Nasr et al.
filters            injections in                         bypass for
                   inputs or                             several
                   messages                              detectors

Signing,           Provenance on      Large measured     Single              Paul and
sanitization,      messages, per-     drop (31.2% to     evaluation;         Nandy
anomaly            role tools         4.2%)              sanitization is
detection at                                             itself a filter
agent
boundaries

Dual LLM or        Privileged         Strong when        Quarantined         Beurer-
quarantined        planner never      output is          output is still     Kellner et al.,
worker             sees untrusted     constrained        attacker-           Dongol
                   text                                  influenced; leaks
                                                         if refusals are
                                                         visible

CaMeL and          Plan as code;      Near 0% attack     Utility loss        Peters-Gill et
multi-CaMeL        interpreter        success in tests   (about 21.6 plus    al.
                   tracks                                3.2 points);
                   provenance and                        hierarchical
                   capabilities                          trees only
                   across agents

Plan-then-         Full plan before   Control-flow       Branch Steering;    Foerster et
execute with       observation        integrity for UI   data-dependent      al.
branching                             agents             tasks need many
(NOVA)                                                   branches

Taint fence        Capability         Proven relative    Blocks              Dongol
(revoke tools at   revocation,        security under     legitimate
first untrusted    fresh-session      stated             follow-up
read)              regrant            assumptions        actions




                                                                                               5 / 15
 Approach          Mechanism          Strength            Cost or            Evidence
                                                          weakness

 Attenuating       Authority only     Stops scope         Key                Donno et al.,
 delegation        narrows along      widening and        management,        AAIF
 (macaroon-        the chain          confused            policy work, no
 style, per-hop                       deputy              semantic check
 signatures,                                              in the tested
 OAuth token                                              design
 binding)

 OS, VM and        Environment-       Holds even if the   Custom proxies     Anthropic
 network           layer              model is fully      and allowlists     Engineering
 sandbox with      containment        compromised         are the weak
 scoped                                                   point; reduces
 credentials                                              endpoint
                                                          visibility

 Human             Ask before risky   Catches novel       Leaks through      Dongol,
 approval gates    calls              cases               timing; prompt     Anthropic
                                                          fatigue
                                                          (sandboxing cut
                                                          prompts 84%)




Design patterns for TurboGoost
These are recommendations derived from the sources above, not tested results.

 1. Two-channel agent calls. Every delegation carries a trusted message written by the
   parent's planner and a variables map of opaque, provenance-tagged handles to
   untrusted content. The child planner never sees variable contents as text. Enforce
   with an interpreter or schema check that the message cannot be built from tool
   output (multi-CaMeL).
 2. Fence at first untrusted read. When an agent ingests untrusted content, it loses
    injectable tools (send, write, network, spawn) for the rest of that session. Regrant
   only in a fresh session, with the decision made by the parent's trusted plan (Dongol's
   fence theorem).
 3. Quarantined readers with constrained returns. Untrusted documents go to tool-less
   worker agents (map step). Their returns are typed fields, enums or bounded
   summaries, never free text that a parent will paste into a prompt. Aggregation



                                                                                             6 / 15
   (reduce) happens over typed values.
 4. Capability tokens that only narrow. Each spawned agent gets a macaroon-style
   token listing tools, paths, hosts and budget. A child can only attenuate it. Verify
   attenuation at every hop, not only the path. No shared signing key that lets any holder
   mint authority.
 5. Environment-layer containment as the floor. Run each agent in a sandbox
    (bubblewrap, Seatbelt, gVisor or a VM) with default-deny network and workspace-
    only writes. Keep long-lived credentials on the host and give each session a scoped,
    revocable token. Treat any egress allowlist entry as a granted capability and prefer a
   proxy that also checks the session token.
 6. Trust prompts before config. Do not process project-level config, skills or MCP
    server definitions until the user has accepted them, and scan them before use.
 7. Authority gates out of band. Approvals for irreversible actions go through a channel
    the agent cannot write to. Approve exact calls with arguments, not whole tools, and
    avoid revealing denial reasons to untrusted content.
 8. Boundary telemetry. Log every inter-agent message with origin, taint label and
    capability used. Alert on a taint-bearing value reaching a sink. This feeds the
    observability concept.
 9. Adaptive red-team in CI. Evaluate the harness against optimizing attackers, not static
   prompt lists, and report utility alongside attack success.


Overlaps with other concepts
   Context isolation (2): the return path is the injection path. Constrained, typed
   returns serve both compression and containment.
   Dynamic delegation (4): recruiting a capability means minting an attenuated token.
   Delegation without attenuation is privilege escalation.
   Adaptive orchestration (3) and evidence-driven replanning (5): runtime plan
   changes weaken pre-committed plans. Replanning should be done by the privileged
   planner only, and never from untrusted content.
   Verification and escalation (6): approval gates, human interruption and out-of-band
   consent live here.
   Intent preservation (8): the trusted message is also the carrier of goals and
   constraints. Intent must not be rewritten by tainted data.
   Durable state and memory: memory poisoning is an OWASP risk, so memory writes
   need taint labels.


                                                                                             7 / 15
    Observability and evaluation: boundary telemetry and adaptive red-teaming.
    Harness-model interaction (7): stronger planners shrink the utility cost of isolation,
    which makes cheap models better suited as quarantined workers than as planners.


Open questions
    Can multi-CaMeL extend beyond hierarchical trees to peer or mesh agent topologies,
    and how much utility does it cost with small, cheap planners?
    How should a fence interact with long-running agents that must read untrusted
    content and then act, such as coding agents reading issues and then editing code?
    Which capability format fits TurboGoost: macaroons, signed per-hop delegation
    statements, or an OAuth 2.1 token exchange profile?
    How are taint labels preserved across memory writes and reads, and across
    summaries produced by an LLM?
    Branch Steering: how do we validate that an agent's chosen branch among valid
    branches is safe, short of a human gate?
    The multi-agent defense numbers (Paul and Nandy) come from one 6-agent system,
    so they need replication.
    Source coverage gaps: some papers are still read from digests of partial text (see
    source notes), and the Anthropic sandbox-runtime repository has no star count.


Needs further review
Nothing below is known to be wrong. Each item is something I could not fully verify, with
the check that would settle it.


 Item                              Why unverified              Check needed

 Paul and Nandy, 2609.22949:       Read as a digest of the     Read the full paper; check
 31.2% to 4.2%, 91% / 78% / 84%    abstract page; one 6-       the test setup and whether
 component figures                 agent system; no            the defenses were tuned to
                                   replication                 the attacks




                                                                                             8 / 15
Item                                Why unverified                Check needed

Peters-Gill et al., 2610.05640:     Digest only; first 100,000    Read the evaluation
0.0% / 0.2% / 12.9% and the 21.6    characters plus the           section; check
and 3.2 utility points              limitations tail; results     MultiAgentDojo and
                                    section not re-read           AssetOpsBench details and
                                                                  the refusal-adjusted
                                                                  numbers

Dongol, 2611.11506: fence           No date or venue on the       Confirm venue and date;
theorem and verdicts                page; no conclusion           read the assumptions list;
                                    section reached; single       check whether the Isabelle
                                    author; Isabelle proofs not   artifact is public
                                    inspected

Donno et al., 2611.07050            No publication date on        Confirm date and venue;
                                    the page; synthetic           read the cited capability
                                    healthcare workflow;          work
                                    Macaroons and Lineage
                                    cited but not read

Kurakin et al. (DeepMind),          No date on the page;          Confirm date; verify the
2611.11861                          model names and               numbers against the tables
                                    percentages come from a
                                    digest

Foerster et al., 2601.09923         Digest only; browser          Read the evaluation
                                    tasks only; Claude was        section; check the Branch
                                    run with a reduced step       Steering attack details
                                    budget

Nasr et al., 2510.09023             Preprint under review;        Check for a published
                                    last 5,000 characters         venue version
                                    unread

Beurer-Kellner et al., 2506.08837   Pre-2026 baseline; case       Confirm whether the case
                                    studies not read              studies add tradeoffs I did
                                                                  not capture

Anthropic, How we contain           Read as a digest of a         Re-read the live page for
Claude                              stored copy                   exact wording on egress
                                                                  and credentials




                                                                                                9 / 15
Item                              Why unverified             Check needed

Hitachi authors, AAIF post        Vendor-neutral             Compare with the current
                                  foundation blog, not a     A2A spec and MCP
                                  spec                       authorization spec

Auth0 OWASP summary               Secondary source           Use the OWASP PDF for
                                                             citations; the last 3,000
                                                             characters were unread

Unread search hits: IETF draft,   Titles and snippets only   Read abstracts and decide
2610.22594, SecOPD                                           whether they belong
2608.21500, Adaptive Attacks
Expose Superficial Defenses

Defenses named in passing         Mentioned via other        Locate the primary papers
(StruQ, MetaSecAlign,             papers; no direct link     and repos if they become
PromptGuard, MELON,               found                      design inputs
Spotlighting) and benchmarks
(MultiAgentDojo,
AssetOpsBench, OSWorld,
GraySwan Arena)

All GitHub star counts            Taken from GitHub search   Refresh counts at decision
                                  on 2026-12-09; code and    time; review code for any
                                  security quality not       repo TurboGoost would
                                  reviewed; most are         reuse
                                  scanners or gateways

anthropic-                        Not found in repository    Locate the repo (possibly
experimental/sandbox-runtime      search under that name     renamed) and record stars

NVIDIA/SkillSpector at 29,224     Unexpectedly high for a    Open the repo and check
stars                             security scanner;          the count and contents
                                  description only

Pipelock, OpenSandbox,            Marketing descriptions     Hands-on test before
Wasmer as sandbox or egress       only                       relying on them
options




                                                                                          10 / 15
Annotated sources
Reading caveat: pages were read through a fetch tool that returns a model-written digest
of a stored copy. On the second pass I read the tails of the multi-CaMeL paper (limitations
only) and of the Dongol paper (bibliography and appendix, no conclusion). Other long
papers (Foerster et al., Nasr et al., Beurer-Kellner et al.) were read only up to about
100,000 characters. No source is dated before 2025.


Papers and technical reports

 Date                 Source                     Type                 Note

 Fall 2026            Scaling Adaptive           arXiv tech report    No model fully robust;
 (undated page)       Prompt Injection                                recommends defense
                      Attacks with Agent                              in depth. Date inferred
                      Swarms, Google                                  from arXiv ID.
                      DeepMind

 Late 2026            On the Relative            arXiv,               Fence theorem and six
 (undated page)       Security of Prompt         Isabelle/HOL         design rules. Weaker
                      Injection, Dongol          mechanised           evidence: single
                                                                      author, analysis of
                                                                      modelled attacks only.

 2026 (undated;       Authorization              arXiv, experiment    Multi-hop delegation,
 references to Jul    Propagation in A2A                              attenuation gap.
 2026)                Systems, Donno et al.                           Synthetic healthcare
                                                                      workflow.

 Oct 5, 2026          Can CaMeLs Talk?,          arXiv                Multi-CaMeL; main
                      Peters-Gill et al.                              source for agent
                                                                      boundaries. Page
                                                                      truncated.

 Sep 19, 2026         Beyond Single-Model        arXiv                Threat model with 14
                      Injection, Paul and                             vectors. Single-system
                      Nandy                                           evaluation, treat as
                                                                      preliminary.

 Jan 2026, rev. Jun   CaMeLs Can Use             arXiv                NOVA and Branch
 4, 2026              Computers Too,                                  Steering.
                      Foerster et al.




                                                                                              11 / 15
 Date                    Source                    Type                  Note

 Oct 10, 2025            The Attacker Moves        arXiv preprint        Twelve defenses
                         Second, Nasr et al.                             bypassed. Authors
                                                                         from OpenAI,
                                                                         Anthropic, Google
                                                                         DeepMind and
                                                                         universities.

 Jun 2025 (v3 Jun        Design Patterns for       arXiv                 Six-pattern catalogue.
 27)                     Securing LLM Agents,                            Included as the
                         Beurer-Kellner et al.                           canonical baseline.



Lab and industry publications

 Date           Source                                     Note

 Nov 19,        Designing Secure Authorization             OAuth 2.1 profile for A2A.
 2026           across A2A and MCP, Hitachi authors
                on the AAIF blog

 May 25,        How we contain Claude, Anthropic           Sandboxing, credentials, egress
 2026           Engineering                                lessons. Primary source.

 Feb 20,        OWASP Top 10 for Agentic                   Secondary summary; source of the
 2026           Applications lessons, Auth0                least-agency, short-lived-token and
                                                           out-of-band-consent guidance. The
                                                           ten risk names were checked against
                                                           the OWASP original below.


Primary: OWASP Top 10 for Agentic Applications for 2026, OWASP GenAI Security Project,
Dec 9, 2025. The full PDF (version 2026, dated December 2025) was read on the second
pass: it confirms ASI03 (delegation chains, per-task credentials, human approval for
irreversible actions) and ASI07 (signed messages, mutual authentication, replay
protection, typed schemas). "Least agency" appears in its leaders' letter as an extension
of least privilege.

Search hits seen but not read: an IETF draft on agent authorization (draft-fane-opena2a-
aap-02, Sep 2026), The Model Knows Better (medical multi-agent injection, Oct 2026),
SecOPD (Aug 2026), and Adaptive Attacks Expose Superficial Defenses (Jun 2026).




                                                                                                  12 / 15
GitHub repositories (star counts from GitHub search on 2026-12-09;
descriptions only, code not reviewed)

 Repo                        Stars    Last       What it is
                                      push

 bytedance/deer-flow         86,280   2026-12-   Long-horizon agent harness with
                                      09         sandboxing; a reference for how a
                                                 large harness isolates execution

 BerriAI/litellm             64,774   2026-12-   AI gateway; a central policy point for
                                      09         model calls

 codewhale-hq/Codewhale      41,230   2026-12-   Rust coding agent with multi-agent
                                      08         fleet

 mksglu/context-mode         35,161   2026-12-   Keeps tool output out of the model
                                      08         context (sandboxed), relevant to
                                                 context isolation

 trycua/cua                  35,147   2026-12-   Computer-use agent drivers and
                                      09         cross-OS sandboxes

 ComposioHQ/composio         31,512   2026-12-   Toolkits with auth and sandbox
                                      09

 NVIDIA/SkillSpector         29,224   2026-12-   Security scanner for agent skills
                                      04

 wasmerio/wasmer             21,282   2026-12-   WebAssembly runtime marketed for
                                      04         agent sandboxes

 opensandbox-                18,262   2026-12-   Sandbox runtime for agents
 group/OpenSandbox                    09

 Portkey-AI/gateway          13,492   2026-11-   Gateway with 50+ guardrails
                                      20

 Tencent/AI-Infra-Guard      7,911    2026-12-   Red-teaming platform covering
                                      09         agent, skill and MCP scans

 guardrails-ai/guardrails    7,676    2026-12-   Output validation. Filter-class
                                      08         defense, see findings

 NVIDIA-NeMo/Guardrails      7,665    2026-12-   Programmable guardrails
                                      08



                                                                                      13 / 15
 Repo                             Stars   Last            What it is
                                          push

 snyk/agent-scan                  3,330   2026-12-        Scanner for agents, MCP servers
                                          08              and skills

 protectai/llm-guard              3,227   2026-07-        Input/output scanners. Filter-class
                                          08              defense, last push Jul 2026

 pipelab-org/pipelock             1,047   2026-12-        Agent firewall for MCP and egress,
                                          08              closest to the egress-proxy pattern


Added after the rate limit cleared:


 Repo                                            Stars      Last       What it is
                                                            push

 a2aproject/A2A                                  26,895     2026-      Agent2Agent protocol
                                                            12-09      spec; the authorization
                                                                       gaps discussed above
                                                                       apply here

 NVIDIA/garak                                    10,361     2026-      LLM vulnerability
                                                            12-07      scanner for red-
                                                                       teaming

 modelcontextprotocol/modelcontextprotocol       9,872      2026-      MCP spec, including its
                                                            12-08      OAuth authorization
                                                                       profile

 containers/bubblewrap                           9,785      2026-      Unprivileged Linux
                                                            11-25      sandbox; used by
                                                                       Claude Code on Linux
                                                                       per Anthropic

 meta-llama/PurpleLlama                          4,508      2026-      Meta's LLM security
                                                            12-08      tools and benchmarks

 ethz-spylab/agentdojo                           1,115      2026-      Attack and defense
                                                            06-02      benchmark behind
                                                                       much of the cited
                                                                       research




                                                                                                 14 / 15
 Repo                                          Stars    Last      What it is
                                                        push

 google-research/camel-prompt-injection        443      2025-     Reference code for
                                                        06-20     CaMeL. Few stars and
                                                                  no push since Jun 2025,
                                                                  so the strongest
                                                                  defense here has little
                                                                  tooling adoption


Also checked: [gvisor/gvisor](https://github.com/gvisor/gvisor) has 20,263 stars (last
push 2026-12-09). The Anthropic sandbox runtime repository (anthropic-
experimental/sandbox-runtime) did not appear in GitHub repository search under that
name, so I have no count for it, although the Anthropic post says the runtime is open-
sourced.


Direct links: papers (arXiv abstract pages)
   2609.22949 Beyond Single-Model Injection (Sep 2026)
   2610.05640 Can CaMeLs Talk? (Oct 2026)
   2611.11506 On the Relative Security of Prompt Injection (late 2026)
   2611.07050 Authorization Propagation in A2A Systems (2026)
   2611.11861 Scaling Adaptive Prompt Injection Attacks with Agent Swarms (fall 2026)
   2601.09923 CaMeLs Can Use Computers Too (Jan 2026, rev. Jun 2026)
   2510.09023 The Attacker Moves Second (Oct 2025)
   2506.08837 Design Patterns for Securing LLM Agents (Jun 2025)
   Original CaMeL paper, 2503.18813 (Mar 2025), seen in search results and not read; its
   reference code is google-research/camel-prompt-injection

The abstract-page URLs are built from the arXiv IDs of the PDF or HTML pages I opened,
and I have not opened each abstract page itself.

Note that most high-star repositories are scanners, gateways or sandboxes; none of the
ones listed implements multi-agent taint tracking of the multi-CaMeL kind. Star count
measures popularity, not security quality.




                                                                                         15 / 15
