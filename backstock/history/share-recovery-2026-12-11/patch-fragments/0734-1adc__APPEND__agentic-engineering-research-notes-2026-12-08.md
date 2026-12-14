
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
