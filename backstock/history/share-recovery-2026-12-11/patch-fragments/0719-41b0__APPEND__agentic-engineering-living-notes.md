
## 11. Deep-research pass 1 — 2026-12-08

All eight mandatory criteria now have initial evidence, candidate mechanisms, failure modes, alternatives, and proposed validation tests in research notebook §17. **Status: 0/8 resolved; 8/8 researched in initial pass.** No architecture is selected by this update.

**Highlighted research direction:** distinguish code-generated workflows (Claude Code), growing graphs (GAD), within-task orchestration regeneration (COS), just-in-time harness synthesis (JIT-Agent), and across-task harness improvement (TTHE/HarnessEvolve). They overlap, not a universally established succession. See research notebook §17.1 and source links. COS remains central; do not assume its research benchmarks prove software-engineering effectiveness.

**New working hypothesis:** mutable orchestration needs a stable authority boundary and durable intent/evidence independent of the orchestration program. The program should not be able to weaken its own verification or permissions. This is a hypothesis for calibration, not user-approved architecture.

**Priority risks to investigate:** recursive over-decomposition; context isolation losing intent; stale facts during replanning; circular verification; cheap-model/harness mismatches; inappropriate cross-task generalization; unbounded coordination overhead.

**Resume agenda:** examine competing representations (generated code, dynamic graph, hybrid), test what must remain invariant during adaptation, then assess the eight criteria and experiments one by one. Retain open TDD/Gherkin, SDLC and architecture-in-the-loop questions; decision models separate; Concord evaluation last.
