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
