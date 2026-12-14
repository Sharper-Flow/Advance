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
