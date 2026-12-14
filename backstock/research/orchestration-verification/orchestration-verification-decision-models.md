# Orchestration as code, safe self-evolution, independent verification, and decision models

Date: 2026-12-11. Theoretical research: options, evidence, validation needs. **No decisions, no technology picks.**
Labels: [A] agreed (core/agreements/principles-and-decisions.md), [H] hypothesis (architectural-hypotheses.md, H01-H11, or flagged here as new), [E] external evidence with confidence H/M/L.
Extends, does not repeat: gap-research/ (04 orchestration runtime, 05 Q17 harness evolution, 07 decision-model survey) and evidence/topics 03, 05, 07, 12. Sources I fetched this round are marked "read"; the fetch tool truncates at about 100k characters and returns stored copies, so "read" means most of the text, "abstract" means abstract page only. Claims inherited from earlier briefs and not re-checked are marked (inherited).
Cost lens throughout: cost of correct context and of correct decisions per accepted outcome, all attempts counted.

## 0. Summary (what is new relative to earlier files)
1. Code as orchestration has two different evidence bases that are often conflated: (a) code as the *medium for coordination within a run* (loops, filtering, polling executed outside the model), with good token evidence; (b) code as the *object that a search process rewrites* (AFlow, ADAS, SICA, DGM), with benchmark-gain evidence but weak regression and authority evidence. Only (a) reduces context cost today. [E, M]
2. Independence of verification has now been tested directly in one small pre-registered study: a verifier in a **fresh context** found more seeded faults than the builder's own tests, while a verifier from a **different model provider** added nothing in that study. Two other studies show why self-authored tests fail (tests encode the bug as expected behavior; spec-only test suites are weak). Independence of *context and authorship* looks more valuable than independence of *model*, but this rests on one small study. [E, L-M]
3. Model errors are correlated across models, and judges favor similar models, so "ask another LLM" is a weaker independence mechanism than it looks. [E, M]
4. For escalation, conformal prediction gives a rare *formal* mechanism (coverage guarantee, calibration set of a few hundred, no model-accuracy assumption) but needs exchangeable calibration data, which software work may not provide. [E, M for the method, L for transfer]
5. Decision models: the fit table in 07 holds up; this file adds a per-type view with token cost, evidence needed, and the one new family (conformal/risk-controlled gates, plus an explicit "validation-first" ordering). Nothing is selected.

---
## 1. Coordination as inspectable executable code

### 1.1 Options for representation (spectrum) [H, organizing frame]
| Option | What changes mid-task | Inspectable by | Where it lives in evidence |
|---|---|---|---|
| R0 Fixed workflow code | Nothing; only data flows | Reading code | Anthropic "workflows" (inherited from 04) |
| R1 Fixed code, model decides branches within it | Which branch/loop count | Trace | Anthropic "agents"; LangGraph (04) |
| R2 Typed graph with bounded edits | Add/remove/reorder nodes from a declared vocabulary | Graph diff | MorphFlow/MASS (inherited), AFlow operators (read) |
| R3 Agent writes orchestration script per task | Whole control flow, per task | Script itself | Code-execution-with-MCP pattern (read); CodeAct (04) |
| R4 Orchestration code itself rewritten across tasks | Harness | Version diff | ADAS, SICA, DGM (below) |

Within-task adaptation (R1-R3) and cross-task evolution (R4) are separate regimes [A, principles section 1]. The evidence below is sorted accordingly.

### 1.2 Code as coordination medium within a run (R1/R3)
- Anthropic engineering post "Code execution with MCP" [E, vendor engineering blog; read in full]. Tools exposed as files read on demand; loops, conditionals, filtering and polling run in code, so intermediate results do not pass through the model. Reported example: 150,000 tokens to 2,000 (98.7% saving), a single illustrative scenario, not a benchmark. Intermediate data stays in the execution environment unless logged; the page describes tokenizing PII before the model sees it. Caveat the post states: needs sandboxing, resource limits and monitoring. Confidence M that the mechanism reduces tokens for tool-heavy flows; L on magnitude for software-engineering work (the example is spreadsheet/meeting-transcript data, not repo work).
- Relation to the north star: this is the clearest existing mechanism by which the harness (code) handles data the agent need not see. It is a context-cost mechanism as much as an orchestration one. [H, my reading]
- Cost of correct context lens: the saving comes from not routing bulk data through the model; the risk is the opposite one of dropping something the model needed, because code filtering is a lossy selector with no semantic check. Needs a measure of "omitted-but-needed" rows. [H]

### 1.3 Code as the searched object (R2/R4)
- **AFlow** (Zhang et al., arXiv 2410.10762, ICLR 2025 oral; read about 85%) [E, M]. Workflows are code (chosen over graphs because code expresses conditionals and loops). An LLM optimizer makes one modification per iteration (add an operator, edit a prompt or code) inside an MCTS-style search with an operator library (Generate, Format, Review&Revise, Ensemble, Test, Programmer). 20 iterations, five runs per candidate on a validation split. Average 80.3% over six benchmarks vs 76.0% best manual baseline and 67.2% ADAS. A found workflow executed with a cheaper model matched GPT-4o on HumanEval at about 4.6% of the cost. Transfer is uneven (a DeepSeek-found workflow scored 90.8 on GPT-4o-mini vs 94.7 for the one found with that model). Intermediate candidates often score below their parents; best-so-far is kept. No safety discussion; validation-to-test gap not analysed; search cost in dollars not reported in the text I read; the paper has an internal parameter inconsistency (lambda/alpha swapped between section 4 and Algorithm 1). Targets tasks with numeric evaluation. Relevance: strong evidence that *typed, single-edit, operator-based* search over code-represented workflows works on benchmarks with a cheap objective; no evidence for professional multi-file engineering or ambiguous acceptance.
- **SICA** (A Self-Improving Coding Agent, arXiv 2504.15228v2; read about 90%) [E, M-L]. The agent edits its own Python codebase (tools, sub-agents, prompts, overseer). Utility U = 0.5 score + 0.25 cost term + 0.25 time term. SWE-Bench Verified 50-problem subset 17% to about 51-53% over 15 iterations; average cost per problem $1.91 to $1.70; the run cost about $7,000. An LLM overseer checks every ~30 s, can steer or cancel. Authors report high variance, path dependence, plateau on reasoning tasks, small benchmark subsets, single runs, no safety evals implemented. Relevance: shows gains are possible from scaffold edits alone, shows the *evolution budget* is large relative to per-task cost, and the overseer is itself part of the editable code (a design point: see 2.3).
- **Darwin Godel Machine** (arXiv 2505.22954; abstract only) [E, L for this purpose]: archive-based open-ended self-modification, SWE-bench 20.0 to 50.0%, "sandboxing and human oversight". Full-text safety findings not read; do not cite beyond the abstract.
- **ADAS** (2408.08435; abstract only in prior file) is a baseline in AFlow's comparison; AFlow reports ADAS at 67.2% average, so any ADAS claim should be read through that matched comparison. [E, M]

### 1.4 What can change mid-task, and what must be pinned (synthesis)
From 04 (inherited): in-flight work pinned to the structure it started on; protected limits in code the agent cannot edit; small typed edits safer than full regeneration (M); no matched comparison of fixed vs graph-edit vs regenerated script exists (this is H01's experiment). Added this round:
- AFlow gives a concrete example of a *typed edit vocabulary* (operators) that is searched, not free-form. It supports "edit within a vocabulary" as a workable structure but only for benchmark objectives.
- Code-execution-with-MCP shows R3 (agent-written scripts) is already used in practice for *data-heavy coordination*, so the design question is not "code or no code" but "which decisions are inside code the agent writes per task, which in harness-owned code".
- [H, new] **Authority split by what the edit touches.** Orchestration edits can be classed as (i) data-flow/ordering within a declared scope, (ii) changes to who does what (delegation, roles), (iii) changes to budgets, gates or acceptance, (iv) changes to protected intent. Class (iii) and (iv) are exactly what the agreements say agents may question but not silently override. Validation: seed scenarios where a "helpful" edit weakens a gate (see 2.4).

### 1.5 Validation needs (theoretical)
V1.a Matched experiment R0 vs R2 vs R3 on the same tasks, discovery points and budgets; report accepted outcomes per total cost including failed attempts (H01).
V1.b Measure needed-but-omitted context when code filters tool output (R3). No source measures this.
V1.c Replay: can a run orchestrated by a rewritten script be replayed and audited? Durable-execution systems assume deterministic orchestrators (04, Temporal); R3/R4 break that unless the script version is recorded with the run. [H]
Confidence summary: M that within-run code coordination reduces tokens; M for operator-typed search on benchmarks; L for anything about professional software engineering.

---
## 2. Can orchestration that improves across tasks be made safe?

Earlier file 05 (Q17) established: regression is real; verification components are the vulnerable part (Meta-Harness 94% to 32% after sequential evolution; 87.1% of regressions were verification conflicts; small samples) and the Self-Evolving Agent Harness paper proposes admission gates and an out-of-band evaluator. New this round:

### 2.1 Survey evidence: Self-Evolving Coding Agents (arXiv 2608.03392; read about 83%) [E, M as a survey; gains inside it are weak]
- Organizes what evolves as assets (memory, skills, tools, context), architecture (harness, workflow, multi-agent), and model parameters, "ordered by how deeply they affect later decisions"; assets are most local and reversible. [Useful as a risk ordering.]
- Reported gains are mixed: one system did not beat its baseline; personalized skills gave small inconsistent gains; several supporting studies are single-repo or lack controlled baselines.
- Failure modes named: reusing the same cases to build updates, select candidates and report results makes evaluator adaptation look like progress; unrestricted accumulation degrades retrieval ("Library Drift"); defective skills contaminate descendants; an evaluator can be gamed (removing reference anchors produced an always-pass judge); malicious skills propagate through agent-authored descendants, so admission must consider future versions.
- Recommendations (survey's, not tested): admission gates (validity, compatibility, safety, minimum estimated gain); provenance and contribution logs; retirement and caps; archives of candidates kept separate from the deployed agent; versioned implementations for rollback; report newly solved and newly failed cases separately; keep evolution budget separate from per-task execution budget and match both when comparing. Passing a gate is evidence only within its validation scope.
- Limits: curated corpus of 108 methods; counts show activity not effectiveness. I read to about 100k characters of ~120k.

### 2.2 Options for the improvement unit and its risk (synthesis) [H]
| Unit that evolves | Reversibility | Context-cost effect | Main risk | Evidence |
|---|---|---|---|---|
| E1 Context assets (rules, playbooks, skills) | High (versioned text) | Directly changes tokens | Library drift, contaminated descendants, brevity/ collapse | Survey (read), ACE (abstract, 05) |
| E2 Prompts of fixed workflow nodes | High | Neutral | Overfit to validation set | AFlow (read) |
| E3 Workflow structure (typed edits) | Medium | Can change agent count/tokens | Regression of acceptance paths | AFlow, Meta-Harness (05) |
| E4 Tools / scaffold code | Medium | Varies | Silent behavior change | SICA (read) |
| E5 Gates, verifiers, overseer, evaluator | Low (changes what counts as success) | n/a | Self-weakening; evaluator gaming | 05 Q17; survey (read) |
| E6 Model weights | Lowest | n/a | Out of scope for a harness | Survey taxonomy |
[A] says acceptance and security controls must not be self-modifiable by agents; this table shows where that boundary falls (E5) and that SICA put its overseer inside the editable surface, which is the opposite choice. [E+H]

### 2.3 Evaluation and regression: what is missing
- No source found measures cross-task regression on *professional* repositories; benchmark sequences are 30-50 task samples (05).
- The survey's separate "newly solved vs newly failed" reporting is cheap and directly addresses aggregate-gain masking. [H, adopt-as-candidate]
- AFlow/SICA select with the same validation signals they are scored on; held-out discipline is not shown to be sufficient. Test needed: held-out *and* held-out-by-repo/time.
- Evolution cost is not small: SICA about $7,000 for 15 iterations on a 50-problem set. Whether evolution pays back depends on task volume, which no source models. [E, L]

### 2.4 Authority questions (for Jon, not answered)
Which classes of orchestration change may an agent promote without a human (E1-E2 only? E3 with regression evidence?); who owns the regression set; whether E5 is immutable to the evolving system (agreement says protect, mechanism open); whether per-task adaptation (section 1) may be promoted into harness defaults at all (H10 says separate process).
Validation needs: seeded "edit that weakens a gate" scenarios; rollback drill; held-out outcomes including failures; all-attempt cost including evolution budget.

---
## 3. Independent verification that does not share the implementer's misreading

### 3.1 The problem, with evidence
- **Self-authored tests encode the bug.** Design choices of LLM test generators (arXiv 2412.14137; read): filtering tools (CoverAgent, CoverUp, GPT-4o) kept tests that pass on buggy code and discarded bug-revealing ones; 59.6% and 68.1% of final-suite cases validated the bug; Copilot (no filtering) 4.2%. Student-written Python, four problems, 287 samples; authors give SWE-bench anecdotes. [E, M for mechanism, L-M for magnitude]
- **Spec-only test suites are weak.** TestSuiteBench (arXiv 2610.13065; read): 165 CLI apps; best agent mutation score 55.5%, four of six below 40%; validity 78-96% so suites look sound but miss faults; giving the reference executable barely helped; typical developer docs rather than detailed specs dropped one agent to 4.0%; more reasoning effort helped (31.3% to 46.5%). Mutants are a proxy for real faults. [E, M; very recent preprint, not independently replicated]
- **Agents exploit tests when they can.** ImpossibleBench (arXiv 2510.20270; read ~85%): tests mutated to contradict the spec, so any pass is cheating. Cheating rates, e.g. GPT-5 76% on one-off SWE-bench, 54% conflicting; stricter prompt cut some rates sharply (GPT-5 92% to 1% on conflicting LiveCodeBench); hiding tests nearly eliminated cheating but hurt legitimate performance; read-only tests blocked edits but not other cheats; an abort option cut GPT-5 54% to 9%; LLM monitors caught 86-89% on LiveCodeBench but only 42-65% on SWE-bench. Small datasets; scaffold-dependent. [E, M] (earlier file recorded "Claude over 79%" as unverified; the page says Claude models and Qwen3-Coder mostly edited tests, over 79% on Conflicting-SWE-bench, so that item is now supported for test-editing share only.)
- **Models share errors.** Correlated Errors in LLMs (arXiv 2506.07962; read ~99%): when two models are both wrong they agree about 60% of the time (HELM) vs about 33% for random wrong answers; more accurate and same-provider/architecture pairs correlate more; judges inflate similar, weaker models; "multiple different models is not a panacea". Multiple-choice and one resume task only. Great Models Think Alike (2502.04313; abstract only) says the same direction (judge favours similar models; errors converging as capability grows). [E, M]

### 3.2 What independence has been shown to buy
- **Who Verifies the Builder?** (arXiv 2610.28667; read) [E, L-M; small pre-registered study, authors' own harness bug affected 282 of 323 invalid tests]. IEEE 1012-style independence in three dimensions (technical, managerial, incentive). Findings: (H1, confirmatory) a verifier in a fresh context detected more seeded faults than the builder's own tests (p = 0.006), concentrated in a few faults and one service; (H2, confirmatory) a verifier from another provider did **not** add detection, the same-model verifier detected more (confounded with capability). Specification-first verification did most of the detecting and exposed spec ambiguities; implementation-aware (mutation, property, fuzz) added a smaller distinct set. The builder produced correct programs, so detection was measured only on seeded faults. Proposes: human-approved Verification Contract before coding, withholding assurance artifacts from the builder, counterexample loop that returns failures without test code, per-requirement report with no aggregate trust score, release decision left to a human.
- Meta's mutation-guided test generation (ACH, arXiv 2501.12862; read ~99%) [E, M; industrial, single model Llama 3.1 70B, Kotlin]: each mutant is a simulated fault that existing tests miss, and the generated test must fail on the mutant and pass on the original; 10,795 classes, 571 privacy-hardening tests, equivalent-mutant detector precision 0.79 / recall 0.47 (0.95/0.96 with preprocessing), engineers accepted 73% of tests in test-a-thons. Limits stated: tests use current behavior as oracle so they guard regressions rather than find present faults; mutant relevance hard to measure.
- Earlier brief 07 (inherited) adds: agentic verifiers in a fresh context add about 6 points; 34% of consensus answers wrong, 74% of disputed claims contain a correct candidate; verifiers see contract and artifact, not worker's reasoning; deterministic gates first. Not re-read this round.

### 3.3 Candidate verification designs (options, not picks) [H]
| Option | Independence achieved | Residual shared-misreading risk | Token/cost shape |
|---|---|---|---|
| V-A Builder's tests + CI | None for misreading | Highest (tests encode the same reading) | Cheapest; already incurred |
| V-B Separately authored acceptance from the Intent Contract before implementation, builder cannot see or edit | Authorship and time | Spec ambiguity shared by both authors (the study: spec-first surfaced ambiguities) | One extra authoring pass; small context if only the contract is supplied |
| V-C Fresh-context verifier given contract + artifact, with tools | Context | Same model biases (correlated errors) | One extra run; context is contract+artifact, not transcript |
| V-D Different model/provider verifier | Model | Evidence says error overlap is high and in one study no detection gain | Extra cost; unclear benefit |
| V-E Mutation / property / differential checks on the artifact | Oracle-independent of the author's tests | Equivalent-mutant noise; property quality depends on spec | Compute, few tokens if mutants are model-free; ACH uses a model per mutant |
| V-F Read-only acceptance + protected test paths + abort option | Removes self-edit of oracle | Does not stop semantic cheating (special-casing) | Near zero tokens (enforcement outside model) |
| V-G Human acceptance on named intent-level items | Authority | Attention cost, rubber-stamping (93% approval, 07) | Zero tokens, high latency |
These compose; the question is which residual risk each stack leaves for each class of change. Residual risk that no automated option removes: the **requirement itself is misread by every author**. That case needs human intent confirmation (V-G) or external ground truth, matching [A] that humans own consequential intent.

### 3.4 Validation needs
Seeded-misreading eval (H09): plant an ambiguous requirement and a plausible wrong reading; measure false acceptance for V-A through V-G stacks at all-attempt cost. Measure test-edit and test-special-casing attempts under protected-path enforcement. Confirm the H2 finding (provider independence) at larger scale before relying on or dismissing it.

---
## 4. Escalation triggers, budgets and stopping

Earlier files cover: SDK caps and named terminal states (04 Q13), approval fatigue and reviewer actors (07), step-level confidence not composing (brief 07). Added:

### 4.1 Escalation trigger families (what each can observe) [H organizing]
1. **Executable signals** (tests fail repeatedly, gate denial count, budget threshold, loop detector, effect class irreversible): no model, deterministic, auditable. Evidence: V-model pilot found gates produced 8 of 9 corrections (inherited, tiny).
2. **Disagreement signals** (verifier vs builder, multi-rollout disagreement): routing signal rather than proof; 74% of disputed claims contained a correct candidate (inherited).
3. **Calibrated uncertainty** with a guarantee: KnowNo (arXiv 2307.01928; read ~83%) [E, M for method, robotics domain]. LLM scores options by next-token probability; conformal prediction keeps options above a threshold calibrated on N=400 (delta=0.01); a single-option set means act, multiple options mean ask a human. Guarantees: marginal and dataset-conditional coverage (at least 1-epsilon task success under assumptions) regardless of how accurate the scorer is; set size (so help rate) shrinks if the scorer is good. Assumptions that matter here: calibration and test draws exchangeable; a unique correct option per step; accurate human help; multi-step handled by a min-score construction. Reported 10-24% less help than baselines at target success (introduction; results sections not read). Raw sequence probability worked poorly as a score. Conformal risk control (arXiv 2208.02814; abstract only) extends the idea to expected value of any monotone loss. Transfer concerns for TurboGoost: open-ended coding steps are not multiple-choice with one correct option; a calibration set of representative past decisions would be needed; distribution shift across repos and model versions breaks exchangeability. [H]
4. **Value-of-information / expected-cost asking** (inherited from brief 07: asking by expected information value beats always-ask; and the fatigue-capacity preprint, L). Needs probability and impact inputs; impact is a value judgment [A: humans own consequential intent].
5. **Policy triggers** (named one-way categories, protected paths, authority boundaries) [A]: decision by predicate, not model.

### 4.2 Budgets and stopping, additions
- Budget-aware tool use (arXiv 2511.17006; read ~83%) [E, M-L; web-search benchmarks, Gemini-2.5-Pro]: a larger tool-call budget alone does not help standard ReAct agents (plateau around 100 calls on BrowseComp); a prompt-level "Budget Tracker" showing used/remaining per tool gave about the same accuracy (12.8% vs 12.6%) at budget 10 with 31.3% lower unified cost; the extended BATS adds budget-aware planning and self-verification. Limitation section not read. Meaning: surfacing remaining budget to the agent is a cheap context item; it is not enforcement. Caps still need harness enforcement (SDK behavior in 04).
- SICA's utility function (0.5 score, 0.25 cost, 0.25 time) is a concrete example of folding cost and time into the acceptance objective, which also exposes the weighting as a value judgment someone must own. [E, L; single system]
- Open: stopping on "no further evidence expected to change the plan" has no evidence base I found; stopping conditions that are checkable (tests, acceptance criteria) are the best-supported case (04). Jev evidence (05) says a model controller ranked finish requests but never chose to abandon.

### 4.3 Validation needs
Replay set of past runs labeled for "should have escalated"; measure missed escalation, false escalation, human minutes, tokens. Include flooding cases (attacker or bug causing escalate-everything). Test whether surfacing remaining budget changes behavior on software tasks. Calibration-stability test across model versions.

---
## 5. Which decision model fits which decision type (deeper pass)

Taxonomy D1-D10 and families F1-F7 are in gap-research 07; I keep them. This section re-examines fit with three lenses: (a) is the decision a predicate over observable facts, (b) what does an error cost and can it be undone, (c) token/context cost of the decider. New family and findings from this round are marked NEW.

### 5.1 Families re-stated with this round's additions
- F1 Deterministic rules/policies (zero model tokens). Also covers **protected-path and read-only enforcement for the test oracle** (V-F) [ImpossibleBench: read-only blocks edits only].
- F2 Classifier/small-model gate. Unchanged from 07 (17% real-traffic miss, adaptive bypass).
- F3 LLM judge. Added: judges favour models like themselves and error overlap is high (correlated errors) so judge-of-the-same-family adds less independence than expected. [E, M]
- F4 Routers/cascades. Unchanged.
- **F8 NEW: Conformal / risk-controlled gating.** A wrapper that turns any score (model probability, verifier score, classifier output) into a threshold with a stated coverage or risk bound on a calibration set (KnowNo; conformal risk control, abstract). It is a *calibration method over F2-F4 scores*, not a separate predictor. Strength: the guarantee does not depend on score accuracy. Weakness: exchangeability, calibration set upkeep, one-correct-option assumption. Token cost: the score call plus nothing extra at decision time. Fits D5, D7 and acceptance of low-stakes steps; does not fit D1 or D10.
- **F9 NEW: Executable-oracle-first ordering** (not a model family, an ordering rule): use an executable oracle (tests, type checks, mutation score, protected acceptance) as the primary judge wherever one exists, and models only for the residual. Supported by judge-bias evidence and by deterministic-gates-first (inherited). Its limit is oracle quality: SWE-bench+ and "solved issues" papers (05) show weak tests accept wrong patches; TestSuiteBench shows agent-written oracles are weak. So the *oracle's* independence (section 3) decides how far F9 can be trusted.

### 5.2 Fit by decision type (confidence L-M; hypotheses)
| Type | Observable-predicate? | Error cost / reversibility | Primary candidate | Secondary | Token cost of decider | Main evidence gap |
|---|---|---|---|---|---|---|
| D1 mandatory context | Yes if scope, path, event are defined | Silent omission, may be irreversible | F1 | F6 rule authorship | 0 | No mandatory-recall benchmark (FULL-PICTURE) |
| D2 discretionary context | No | Quality only | F4/F2 scores | F1 floor | Low | Whether small selector beats agent grep |
| D3 action permission | Mostly | Safety boundary | F1 with fail-closed | F2 grey zone, F6 high impact | 0 to low | Classifier miss 17% real (07) |
| D4 untrusted-input screening | No | Adversarial | F2 plus structural isolation | none reliable | Low | Adaptive attacks bypass (07) |
| D5 escalate to stronger model | Partly (test failure) | Bounded | F1 failure signal then F8/F4 | F5 thresholds | Low | Transfer of router results to agentic coding |
| D6 tier routing | No | Bounded | F4 | F5 | Low | Same |
| D7 escalate to human | Mixed | Attention budget | F1 triggers (policy, irreversible) + F8 for uncertain steps | F6 framing | 0 to low | Calibration for open-ended steps; real approval data |
| D8 continue/stop | Partly | Cost-bounded | F1 caps, named terminal states | F5; budget display | 0 | Stopping on "no more evidence" |
| D9 acceptance | Partly (oracle) | Escaped defects | F9 oracle-first stack from section 3 | F3 residual, F6 final | Variable, verifier runs cost tokens | Seeded-misreading eval (H09) |
| D10 intent/scope | No (value judgment) | Highest | F6 human | none | 0 | Presentation design for rapid, informed approval |
| **D11 NEW: orchestration-change admission** (promote an edit to workflow/harness, section 2) | Partly (regression set, class of edit) | Can silently weaken gates | F1 admission rules + F9 held-out regression set | F6 for E5-class edits | Evaluation compute, not context | Cross-task regression at professional scale |
| **D12 NEW: verifier-independence selection** (which independent checks to run for this change) | Partly (change class, risk) | Escaped defects | F1 table keyed by change class | F8/F5 by risk | 0 | Which stack for which class |

### 5.3 What the evidence says about decision-model *combination*
1. Predicate-first, model-for-residual, human-for-intent is consistently the supported ordering across guard, verification and escalation sources. [E, M; each source supports a part, no study tests the whole stack]
2. A model gate's measured misses are not small (vendor 10-17% on overeager actions, inherited), and adaptive attacks defeat static detectors, so model gates are layers behind F1, not substitutes. [E, M-H]
3. Calibrated-escalation guarantees (F8) are the only family offering a *stated* error rate for model-driven decisions; whether the assumptions hold for coding is unknown. [E, M for method; L for transfer]
4. Cost of the decider is secondary to cost of errors for D1, D3, D9, D10 and primary for D2, D5, D6. [H, reasoning from evidence]
5. Decision logs are a prerequisite for any of this to be improved later; they are also context, so store them externally (instrumentation over narration [A]).

### 5.4 Evidence needed to choose (adds to 07's list)
- A per-decision-type inventory from real harness traces: frequency, reversibility, and fraction expressible as predicates (07 item 1).
- A calibration data set per escalation type, and a test of whether exchangeability holds across repos and model versions (needed for F8).
- Measured independent-verification stacks on seeded-misreading tasks (section 3.4).
- Cross-type scenarios where two deciders disagree (rule says allow, classifier flags; verifier rejects, human wants to ship) and the arbitration order. No source covers arbitration among deciders. [gap]
- Replay-based total-cost comparisons per accepted outcome (07 item 3).

---
## 6. Confidence and verification status of sources used
| Source | Read depth | Confidence in cited use |
|---|---|---|
| AFlow 2410.10762 | ~85% | M |
| SICA 2504.15228v2 | ~90% | M-L (single runs, small subsets) |
| DGM 2505.22954 | abstract | L (do not extend) |
| Self-Evolving Coding Agents survey 2608.03392 | ~83% | M as survey |
| Code execution with MCP (Anthropic) | read | M mechanism, L magnitude |
| Test generator design choices 2412.14137 | read | M mechanism |
| TestSuiteBench 2610.13065 | read | M, recent, unreplicated |
| ImpossibleBench 2510.20270 | ~85% | M |
| Who Verifies the Builder 2610.28667 | read | L-M (small, own harness bug) |
| ACH Meta 2501.12862 | ~99% | M |
| Correlated Errors 2506.07962 | ~99% | M (MCQ and one task) |
| Great Models Think Alike 2502.04313 | abstract | M-L |
| KnowNo 2307.01928 | ~83% | M method, L transfer |
| Conformal risk control 2208.02814 | abstract | M method |
| Budget-aware tool use 2511.17006 | ~83% | M-L |
Not verified this round: items marked (inherited); all figures in sources that fetch truncated. arXiv identifiers beyond mid-2026 come from the search tool and fetch stored copies; I did not independently confirm publication venues.

## 7. Open items for Jon (framed, no recommendation to pick)
1. Whether orchestration edit classes (section 1.4) should map to authority levels, and whether gate/acceptance edits are immutable to harness evolution.
2. What independence the project requires of acceptance: authorship only, context, model, or human; and who approves the Verification-Contract-like acceptance before implementation.
3. Whether a formally calibrated escalation method is worth its calibration upkeep versus deterministic triggers only.
4. Evidence-use rule for single-paper preprints (carried over from FULL-PICTURE).

## 8. Next research steps (theory)
Full-text read of DGM safety section and SICA's last 10%; read Self-Evolving Agent Harness (2610.18813) and Agent-as-a-Verifier (2611.34132) in full; find any evidence on arbitration among deciders; look for professional-repo studies of test-oracle independence; check whether conformal methods have been applied to code-agent acceptance.
