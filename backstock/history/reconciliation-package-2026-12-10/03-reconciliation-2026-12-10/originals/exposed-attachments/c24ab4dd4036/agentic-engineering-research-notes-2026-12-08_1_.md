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
