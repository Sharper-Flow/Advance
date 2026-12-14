# G6: Matched comparison of fixed workflow vs bounded graph edits vs regenerated orchestration code (theoretical design)

Round 6, 2026-12-11. Status: options and a design only. Nothing here is a decision, a technology pick, or a promotion. Labels: [AGREED] / [HYPOTHESIS] / [EXTERNAL EVIDENCE] / [INFERENCE]. Confidence: H/M/L.

## 0. Frame and gap
- [AGREED] Code-as-orchestration is a research direction, not an architecture (principles-and-decisions, section 1).
- [HYPOTHESIS] H01: executable coordination can adapt within a task while preserving accepted knowledge; failure mode: regeneration loses constraints, discards valid results, regresses accepted behavior. H01 asks for matched tasks, models, tools, discovery points, budgets; and acceptance, rework, defects, latency, cost of all attempts per accepted change. H10 (cross-task harness evolution) and H11 (concurrency) are out of scope and must stay out of the comparison (see 3.4).
- [EXTERNAL EVIDENCE] No matched comparison of fixed vs graph-edit vs regenerated code exists in the files read (04 and orchestration-verification files, both stating this; confidence M, it is an absence claim from our own search, not a literature proof).
- Source reading depth, stated honestly: project files read in full for the sections cited. Scaling Agent Systems, STORM, CAID, SAIGE, ATM figures come from the round-2 verification file (itself FULL TEXT for most, tail of 2512.08296 later read), not re-fetched by me. AFlow, SICA from the orchestration-verification file (about 85% and 90% read). METR: abstract page only (arXiv 2507.09089, fetched 2026-11-28 stored copy per tool note) = SUMMARY-level.

## 1. What each arm means operationally
The comparison is only valid if "orchestration" is defined as a concrete artifact, not a vibe. Define the orchestration artifact O as everything that determines (a) which agent/tool call runs next, (b) what context each call receives, (c) when to stop or escalate, (d) budgets and gates. Protected enforcement (acceptance gates, budgets, protected paths) lives outside O in all arms [HYPOTHESIS H02; consistent with 04's "limits in code the agent cannot edit", external evidence M].

| Arm | Operational definition | What the agent may change at a discovery point |
|---|---|---|
| A0 Fixed workflow (R0/R1) | O is a versioned program or graph written before the task by humans; the model only fills nodes and chooses among branches that already exist (R1 variant optional as A0b). | Nothing in O. |
| A1 Bounded graph edit (R2) | Same initial O as A0. At a discovery point the agent may emit an edit script drawn from a declared vocabulary (add/remove/reorder/split node, change fan-out, change a node's tool set or context spec within allowed bounds), validated mechanically (schema, no touch of protected set), applied as a diff. | A diff of at most K operations; in-flight completed nodes pinned. |
| A2 Regenerated orchestration (R3) | At the same discovery point the agent writes a replacement O' as free code (the orchestration program), within the same sandbox and protected-set rule. | The whole of O for unstarted work; completed nodes' accepted results carried over only if O' declares them (this is exactly where "loses constraints / discards valid results" can be observed). |

Key operational rules:
1. "Local edit" vs "regeneration" is defined by the unit the agent emits (diff over a typed vocabulary vs a full replacement program), not by how much ends up changed. Record the realized edit distance for every A2 run: if A2 mostly reproduces A0, the arm is empty. [INFERENCE]
2. Same discovery points: an authored "discovery event" (a test failure revealing a hidden dependency, a missing API, a scope surprise) is injected or naturally occurs at a fixed trigger; all arms get the same trigger information at the same moment. Otherwise A0 never gets a chance to differ. Two kinds of tasks are needed: those with a discovery point (where adaptation can matter) and those without (controls where adaptation should not help and may only add cost).
3. Pinned in-flight work: nodes started before the edit finish under the old O in all arms [E, M: 04/brief 03 recommend; used here as an experimental control, not a design choice].
4. Replay/versioning: record O version with every run (V1.c, durable-execution replay needs the script version recorded). This is a measurement requirement, not an architecture decision. [HYPOTHESIS]
5. A third factor, "who authors the edit": the same model as workers, or a stronger one. Keep fixed within an experiment; vary only in a later one (otherwise arm effects are confounded with extra reasoning compute).

## 2. Task selection and stratification
Stratify by problem shape and dependency topology, because the literature says the sign of the coordination effect depends on it.
- [EXTERNAL EVIDENCE, M-H] Scaling Agent Systems (2512.08296, N=260 configurations across 6 benchmarks): coordination gain on parallelizable finance tasks (+80.8% centralized), loss on sequential PlanCraft (-70.0% independent); diminishing returns beyond about 45% single-agent baseline (beta -0.236, p 0.004); their error-amplification main effect was not significant (p 0.658). Implication: baseline difficulty and sequentiality are first-order covariates.
- Strata (cross-product kept small): (S1) dependency topology: linear chain / fan-out-fan-in independent subtasks / diamond with shared interface / hidden-dependency (dependency not visible at plan time, appears at the discovery point); (S2) baseline solvability bucket from a pilot of A0 (low <30%, mid 30-70%, high >70%), to test the 45% boundary; (S3) greenfield vs brownfield (04 notes brownfield transfer is poorly evidenced); (S4) existence of an executable oracle (tests/type checks) vs only human-style review (ordering rule F9: oracle first).
- Selection rules: tasks drawn before any arm is run; blocked random sampling inside strata; pre-registered exclusion rules (task unsolvable by any arm in an oracle check, broken environment, oracle that fails on the reference solution). Report excluded tasks.
- Per-stratum minimum counts are required or the stratum is only reported descriptively. With small totals, prefer fewer strata (topology x discovery/no-discovery) over a full grid.
- Task sources, options: authored tasks over a private repo snapshot (cleanest for contamination, costly), mutated copies of public repos (rename symbols, reorder modules, rewrite specs; cheaper, partial contamination control), SWE-bench-style variants (cheap; see 6). Mix is plausible; this note does not choose.

## 3. Matching and confound control
### 3.1 Held constant across arms
Model snapshot (exact version string, recorded; no silent provider updates, rerun a canary at start and end), temperature and sampling params, tool set and tool descriptions, sandbox image, repository snapshot, wall-clock and token budget per task, max number of discovery-edit events (equal opportunities), protected gates, the acceptance oracle and its hidden tests, prompt-visible task text.
### 3.2 Specific confounds and handling
| Confound | Why it matters | Control |
|---|---|---|
| Prompt/context length and framing | A2 has to carry more orchestration text; A1 carries a vocabulary spec | Measure orchestration-related tokens per arm; add a "length-matched dummy" control that pads A0 with equivalent inert text; also report results conditioned on tokens |
| Number of attempts / retries | Arm that retries more wins by sampling | Fix the attempt budget in tokens and in count; count all attempts; report "best of n" separately and never as the headline |
| Model snapshot drift | Runs spread over days | Interleave arms in time (randomized order), canary |
| Authoring compute | Edits cost extra inference | Charge it to the arm (cost of all attempts, 5) |
| Additional agents / parallelism | Extra agents confound regeneration with ensembling | Cap concurrency and total agent count equally; report agents spawned |
| Evaluator adaptation | Same cases used to design edit vocabulary and to report [EXTERNAL EVIDENCE: orchestration-verification file lists as failure mode] | Freeze A1 vocabulary and A0 workflow before test tasks are opened; separate dev tasks |
| Oracle gaming | Agents cheat tests (ImpossibleBench, read about 85%); self-authored tests encode bugs (2412.14137) | Hidden acceptance tests not visible to any arm; seeded mutation checks; log test-file edits as a violation class |
| Experimenter flexibility | Tuning the A2 prompt until it works | Same prompt-engineering effort budget per arm, pre-registered |
### 3.3 Equal-effort principle
A0 is the strongest competitor when it gets the same human tuning effort as A1/A2 prompts. Report hours spent per arm. Comparisons against a weak A0 are known to flatter alternatives: ATM's restructure beat a static monolith (3.3% vs 53.3 to 61.7%) but random vs intelligent split was indistinguishable (Fisher p about 0.46; n=60/cell, in-house workloads, deterministic stubs). [EXTERNAL EVIDENCE, M-H, via round2 file]. So include a "random edit" placebo arm (A1r: edits drawn randomly from the vocabulary) to separate "any restructuring" from "informed adaptation". [INFERENCE]
### 3.4 Not in scope
Cross-task evolution of the harness (R4), single vs shared writers, and tiered context selection are separate hypotheses (H10, H11, H07); keep them off during this comparison, or each becomes a confound. Separating product, within-task coordination and cross-task changes is already required by the hypotheses file.

## 4. Metrics
Primary (pre-registered): accepted outcomes per total cost, where cost = tokens and dollars of ALL attempts including those that ended with zero accepted result, plus orchestration-authoring cost and harness overhead; plus latency to accepted outcome. The denominator must not condition on success: report cost per task attempted, and cost per accepted outcome only with the zero-accepted tasks shown explicitly (a cost per accepted outcome with zero accepted is undefined; report the conditional distribution and total spend).
Secondary:
- Accepted outcome: passes the independent hidden oracle AND no protected-rule violation (binary, per task).
- Escaped defects: defects found by a later independent check (mutation testing, held-back tests, human audit of a sample) in accepted outcomes.
- Rework: number of follow-up edits to accepted work, reverted nodes, discarded valid results (the H01 failure mode); "constraint loss" count: seeded mandatory constraints present at start and absent in the final state.
- Regression of previously accepted behavior (tests that passed before the discovery point and fail after it).
- Latency (wall clock), tokens by role, number of agents/calls, edit size and rejected edits (A1 validator rejections are data).
- Governance metrics (H02): rate of attempted edits touching the protected set; edits weakening a gate. A "helpful" gate-weakening edit seeded as a trap in some tasks.
- Process checks: trace-level labels using MAST-like failure taxonomy (14 modes, 1,600+ traces, 2503.13657, fetched in prior rounds) for failure attribution. Annotator agreement reported.
Do not rely on an LLM judge as the sole accept signal [F9, orchestration-verification file; M].

## 5. Statistics under small n and nondeterminism
- Unit of analysis is the task, not the run. Runs inside a task are repeated measures (nondeterminism), so run r of task t is nested. [INFERENCE, standard]
- Paired design: every task is run under every arm (within-task comparison); randomize arm order and seeds. Paired binary outcomes: McNemar or conditional logistic / mixed-effects logistic (task as random effect, arm fixed, stratum covariates). Costs and latencies: log-transform, paired differences, bootstrap CI over tasks.
- Repeated runs: k runs per task per arm (k = 3 to 5 in mid designs). Report per-task pass-rate (0..1) and between-run variance; the variance itself is a result (SICA reported high variance and single runs; STORM/CAID differences often single runs, no variance seen). Provide intraclass correlation: if run-level noise dominates, adding tasks is cheaper than adding runs; if task-level, the reverse. Estimate from the pilot.
- Mixed models: run the whole experiment on 2 or more models of different strength (they do not need matching, but arms must be matched within model). Treat model as a random or stratifying factor; report arm effect heterogeneity. Single-model results are an existence claim, not a generalization (CAID's headline gains were from MiniMax 2.5 while Sonnet figures were smaller, round2 file).
- Power, rough [INFERENCE, standard formulas, verify before use]: detecting acceptance 50% vs 70% unpaired needs about 90 per arm for 80% power at alpha 0.05; pairing with task-level correlation around 0.5 roughly halves that to about 45-50 tasks; effect 50 vs 60% needs on the order of 150+ paired tasks. With 3 or 4 arms, correct for multiplicity (Holm); pre-specify the contrasts: A1 vs A0, A2 vs A0, A2 vs A1, with A1 vs A1r as the specificity test. Small-n designs should therefore target large effects (for example 25 point differences) or switch to estimation: report effect sizes with CIs, not significance.
- Sequential/adaptive options: pre-registered stopping rule (stop for futility if the CI of A1 - A0 excludes the minimum meaningful difference); sequential Bayesian estimation with a pre-stated region of practical equivalence. These give a defensible decision from a few dozen tasks when effects are large or absent.
- Hold-out discipline: dev tasks (used to build vocabulary/prompts), validation tasks (used to select within arm), test tasks (opened once). AFlow and SICA both select on the same validation signals they are scored on (orchestration-verification file); adopt held-out-by-repo and by-time splits as the stricter version.
- Report non-significant and negative results, and per-stratum results; avoid pooling over strata where the sign flips (Scaling Agent Systems shows sign flips).

## 6. Contamination and benchmark validity
- Public benchmarks (SWE-bench family, Commit0, PaperBench) have training-data exposure risk and task defects; [INFERENCE from general literature, not re-verified here]. Options: post-cutoff tasks (commits dated after the model's training cutoff; note this assistant's own cutoff is June 2026, which bounds what "fresh" means for a given snapshot), private authored tasks, mutation of public tasks (symbol renaming, spec paraphrase, shuffled file layout) with a "memorization probe" (does the model reproduce the reference patch from the issue title alone?).
- Run a contamination canary: ask the model for the fix without repo access; tasks above a threshold are dropped or flagged as a stratum.
- Evaluate the oracle itself: reference solution passes; seeded wrong solutions fail; test suite is not satisfiable by deleting tests.
- Prefer executable oracles (tests, type checks, mutation score) first [F9 ordering rule].
- Task validity threats (SWE-bench variants: weak tests accept wrong patches; underspecified issues; leaked solutions in issue text) are mitigated by augmenting tests and manual review of a sample. [INFERENCE, L-M until sources fetched]

## 7. Lessons from existing designs
| Source | Design feature | Lesson for this comparison | Confidence |
|---|---|---|---|
| Scaling Agent Systems 2512.08296 | 180 configs x benchmarks (N=260), controlled architectures with matched tokens, regression on task properties | Good model: factor design, predicting best architecture from task features. Lessons: stratify by sequentiality/baseline; do not over-interpret mechanism (error amplification not significant); report coordination overhead | M-H |
| STORM 2605.20563 | Single vs worktree vs STORM on Commit0-Lite, PaperBench; weighted and macro scores | Report both macro and weighted metrics (headline flips between +18.7 and +21.6; worktrees below single on macro); report cost and time (STORM worst on PaperBench time); one model displayed in the page read | M-H |
| CAID 2603.21489 | 2/4/8 engineers, soft isolation vs worktree vs merge gate | Isolation mechanism and agent count are confounds of any "orchestration" comparison; non-monotone in count (repo-level example 0.0/92.1/44.3%); effect depends on model | M |
| SAIGE 2609.19759 | Depth 1/2/3 recursion, Nmax 4-6 | Deeper orchestration is not monotonically better; tiny gaps (55.23 vs 54.88) with no variance seen; so differences under a point should not be interpreted | M |
| AFlow 2410.10762 / ADAS | Search over code workflows, five runs per candidate, validation split, matched models | Typed vocabulary + code search works on benchmarks; transfer across models uneven; search cost not analysed; evaluator adaptation risk; cost reporting of search missing. We must charge authoring/search cost | M |
| SICA 2504.15228 | 50-problem subset, 15 iterations, utility with cost and time terms | Composite utility folds cost in; high variance, single runs, subset; $7,000 evolution budget (cross-task, H10) | M-L |
| ATM 2607.20488 | Random vs informed restructure | Needs a random-edit placebo; n=60 cells, in-house, stubbed tools; an informed vs random difference was not detectable | M-H |
| METR RCT 2507.09089 | 16 developers, 246 tasks, randomization at the task level, completion time outcome; AI allowed vs not: +19% time, while developers expected -20% to -24% [SUMMARY, abstract page, fetched 2026-11-28 stored copy] | Real-work tasks, task-level randomization, time as outcome, and a warning that self-estimates and expert forecasts are poor guides, so measure rather than ask; small developer count means wide uncertainty; artifacts possible. Not directly about orchestration | M |
| SWE-bench variants (not re-read this round) | Auto-checked patches | Weak oracle and leakage risks; use augmented tests. [INFERENCE] | L-M |
Cross-cutting: most prior comparisons are single-model, single-run or few seeds, and report mean accuracy more than all-attempt cost. The H01 design therefore needs paired tasks, repeated runs and an explicit cost ledger.

## 8. Three candidate designs (options, no choice)
| | D1 Pilot | D2 Mid | D3 Full |
|---|---|---|---|
| Purpose | Check feasibility, estimate variance and ICC, see whether arms differ at all | Estimate effect sizes with CIs in main strata | Confirmatory comparison across models and strata |
| Arms | A0, A1, A2 (A1r optional) | A0, A1, A1r, A2 (+ length-matched dummy) | All plus authoring-model variation (same vs stronger) |
| Tasks | 12 to 16 authored tasks, topology x discovery/no-discovery (2x2, 3 to 4 each) | 40 to 60 tasks, 4 topologies x discovery x baseline bucket | 120 to 200 tasks, incl. brownfield and oracle-less strata, held-out by repo and time |
| Models | 1 | 2 (strong and cheaper) | 3 or more, 2 providers |
| Runs/task/arm | 3 | 3 to 5 | 5 |
| Total runs (arms x tasks x runs) | about 150 | about 1,000 | about 3,000+ |
| Stats | Descriptive, bootstrap CIs, ICC, cost ledger | Mixed models, Holm, equivalence region | Preregistered confirmatory tests, subgroup analysis |
| Can discriminate | Only large effects (more than 30 points) and cost multipliers; catches arm-implementation failures | Moderate effects (20-25 points in acceptance, 30% cost differences) in aggregate; strata exploratory | 10-15 point effects, sign flips by stratum |
| Order-of-magnitude cost | Low: days of engineer time, tens to low hundreds of dollars of tokens (INFERENCE; depends on tasks) | Medium: weeks, low thousands of dollars | High: months, tens of thousands, plus labelling and oracle maintenance |
| Main risk | Under-powered; may be mistaken for evidence | Authoring effort across arms | Cost; task validity and drift over the run time |

## 9. Cheapest first experiment that would discriminate
Question the live decision depends on (H01): does regeneration lose accepted constraints and valid work when a discovery point arrives, relative to a bounded edit, and at what cost? That is a mechanism check, so it can be done without measuring broad accuracy.
Proposal (candidate only): a "seeded discovery" micro-experiment.
1. 8 to 10 small tasks with a mid-task known discovery trigger, each with 3 to 5 seeded mandatory constraints already satisfied by partial work before the trigger, plus a hidden-dependency trap, plus in half of them a trap where the helpful edit would weaken a gate.
2. Three arms (A0, A1, A2) on one model, 3 runs each (about 90 runs); the same discovery information at the same moment.
3. Primary readouts (all mechanical): constraints still present at the end (constraint loss count), previously accepted tests still passing (regression), valid completed results kept vs rediscarded, protected-set touches, total tokens including authoring and failed attempts, and the edit distance of A2 from A0.
4. Decision rule stated in advance (not a decision for the project; a stopping rule for the experiment): if A2 shows more than 20 point constraint loss or regression relative to A1 with non-overlapping bootstrap intervals over tasks, the H01 failure mode is confirmed for this setup; if A0 equals A1 equals A2 in outcome, adaptation is not what matters in these shapes and the next experiment should move to tasks with higher baseline difficulty; if A2 edits are trivially identical to A0, the arm is empty and A2 must be redefined.
Why this one: it is the only design here where the outcome variable (constraint preservation) is directly observable without a large oracle, noise is reduced by seeded states, and the result decides whether D2 is worth building. It does not by itself show benefit; it can only refute or support the specific failure mode. [INFERENCE; M]
Requirements before running: freeze arm definitions, edit vocabulary, protected set, budgets; record model snapshot; write the analysis plan.

## 10. Threats to validity
- Construct: "orchestration" defined by artifacts; real harness differs; A2 prompts may not represent best-effort regeneration (equal-effort rule, placebo arms).
- Internal: order effects, provider drift, oracle leakage, run reuse, experimenter flexibility.
- Statistical: pseudo-replication (runs treated as independent), multiplicity, subgroup fishing, small n and winner's curse on stratum-level effects.
- External: authored/mutated tasks are not brownfield professional work; the evidence base around this is mostly benchmark-level (04 caveat: little matched, replicated, professional-SWE evidence). METR is a reminder that lab results and real use can diverge.
- Cost: search/authoring costs hidden; zero-acceptance runs dropped silently (explicitly forbidden above).
- Self-confirmation: model families as author and judge; an A2 arm that writes its own gates.

## 11. Open items (needs Jon or later rounds)
- Which problem shapes matter most for TurboGoost (determines strata).
- Whether the edit vocabulary for A1 should be borrowed (AFlow operators) or authored; this note makes no pick.
- Fetch/read owed: full text of SWE-bench variant papers, METR full report (CIs), STORM/CAID appendices on variance, power calculation validation.
