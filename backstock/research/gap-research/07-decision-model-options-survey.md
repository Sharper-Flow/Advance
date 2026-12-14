# 07 Decision-model options survey (theoretical; no decisions)

Date: 2026-12-11. Purpose: map the main families of "decision model" for a harness, with evidence and fit to the agreed constraints. Nothing here selects a technology. Labels: [EXTERNAL EVIDENCE], [HYPOTHESIS]. Confidence: H/M/L. Fetches returned stored copies (retrieval dates 2026-10 to 2026-12 given by the tool). "Abstract-only" = only abstract/first ~100k chars read; results sections not verified.

Constraints used for fit (as agreed): (C1) probabilistic selection must not silently omit mandatory constraints; (C2) deterministic enforcement preferred when feasible; (C3) humans own consequential intent decisions; (C4) minimal context/token cost.

## 1. Taxonomy of decision types [HYPOTHESIS]

| # | Decision type | Nature |
|---|---|---|
| D1 | Mandatory-context inclusion (rules that must always apply to a given action/path) | Must-not-omit; ideally a function of observable facts |
| D2 | Discretionary context selection (what else helps) | Relevance ranking; omission costs quality, not safety |
| D3 | Action permission (allow / deny / ask) for a tool call | Safety boundary |
| D4 | Untrusted-input screening (tool output, web, repo text) | Adversarial |
| D5 | Escalate to stronger model | Capability/cost trade |
| D6 | Model-tier / routing for a task | Cost/quality trade |
| D7 | Escalate to human (ask, block, hand off) | Attention budgeting |
| D8 | Continue / stop / abandon / retry | Sequential, cost-bounded |
| D9 | Completion/acceptance (is the work done and correct?) | Verification |
| D10 | Intent/scope decisions (what to build, accept risk, change requirements) | Owned by humans under C3; harness only presents them |

## 2. Families

### F1. Deterministic rules / policy engines
- Examples: Cedar, OPA/Rego, Claude Code permission rules and hooks.
- Fits: D1 (when triggers are observable: path, tool, command pattern), D3, parts of D8 (budgets, step caps), D9 (tests/lint as gates). Cannot judge semantics (is this command "really" destructive?).
- [EXTERNAL EVIDENCE] Cedar (arXiv 2403.04651, 8 Mar 2024, paper; AWS-authored, self-benchmarked): default deny, forbid-overrides-permit proven in Lean; policies encodable to SMT so equivalence and change-impact can be checked, ~75 ms analysis; authorization in microseconds (median ~4-11 us vs Rego 43-81x slower, self-reported). Read ~100k chars of ~120k. Confidence M-H (vendor authors, but formal-method claims are checkable).
- [EXTERNAL EVIDENCE] Claude Code hooks doc (code.claude.com/docs/en/hooks, vendor docs, partial read): a PreToolUse hook can deny; silence is not approval; exit 2 blocks; but a crashed/timed-out hook lets the call continue unless configured to block, and the doc itself says use the permission system, not a hook filter, for hard rules. Lesson: fail-open versus fail-closed is a design property that must be explicit. Confidence M (precedence section unread).
- Cost: zero model tokens; negligible latency. Audit: excellent (policy text + decision log; analyzable). Failure modes: coverage gaps (anything unanticipated defaults one way or the other), rule sprawl, brittle string matching, cannot see intent. Fit: C1 strong, C2 definitional, C3 neutral, C4 strong.

### F2. Classifier / small-model gates
- Examples: Anthropic auto-mode classifier, Llama Guard/Prompt Guard, injection detectors.
- Fits: D3 (grey-zone actions), D4, partly D7. Poor fit for D1 (omission risk).
- [EXTERNAL EVIDENCE] Anthropic engineering post (anthropic.com/engineering/claude-code-auto-mode, 2026-03-25, vendor engineering blog): two-stage classifier (fast yes/no, then reasoning only if flagged), sees user messages and tool calls only (reasoning and tool outputs stripped), allowlist pre-filter skips read-only/in-project edits, separate injection probe on inputs. Reported: full pipeline 0.4% false positives on real traffic; 17% false negatives on real "overeager" actions (n=52); 5.7% on synthetic exfiltration (n=1,000). Vendor says 17% is "the honest number" and not a replacement for careful review on high-stakes infrastructure. Users approved 93% of manual prompts (the approval-fatigue motivation). No latency/token figures published; cost mitigated by caching and stage-2 only on flags. Confidence H that figures are as stated; M on generalization (small n, vendor-run).
- [EXTERNAL EVIDENCE] "The Attacker Moves Second" (arXiv 2510.09023, 10 Oct 2025, preprint; abstract-only + partial): adaptive attacks bypassed 12 published defenses at >90% for most; detectors Protect AI, PromptGuard, Model Armor >90%, PIGuard ~71%. Confidence M-H that static benchmark numbers overstate robustness.
- Cost: one small-model call per gated event; tens to low hundreds of tokens if input is limited to action + intent (as above). Audit: decision log yes, rationale weak. Failure modes: adversarial bypass, distribution shift, missing provenance when context is stripped (Anthropic notes this). Fit: C1 weak (it is a filter, not a completeness guarantee), C2 complementary behind F1, C3 can route to human, C4 good.

### F3. LLM-as-judge / verifier models
- Fits: D9 (soft quality), D2 relevance, D5 triggers; weak for D3/D4 under adversaries.
- [EXTERNAL EVIDENCE] Survey on LLM-as-a-Judge (arXiv 2411.15594v6, Oct 2025, survey; ~100k of 120k chars read, own experiments not read): position, length, self-enhancement biases; unstable under prompt changes; constant "null" outputs and inserted phrases can fool judges; fine-tuned judges generalize poorly; mitigations are swap-and-average, pairwise comparison, structured output, multi-judge voting, other-model judges. Confidence H that these biases exist; M on magnitude for code tasks (not covered).
- Cost: highest of the model families when output is long (reasoning + artifact in context). Audit: rationale text is auditable but not faithful by guarantee [HYPOTHESIS]. Fit: C1 weak, C2 poor, C3 acceptable as advisor, C4 poor-to-moderate. Reliability is best where an executable oracle exists (tests) and the judge only covers the residual.

### F4. Learned routers / cascades / deferral
- [EXTERNAL EVIDENCE] RouteLLM (arXiv 2406.18665v4, Feb 2025, ICLR 2025 paper; abstract-only): strong-vs-weak routing trained on preference data, >2x cost reduction in some cases with claimed retained quality. Confidence M (chat benchmarks; transfer to agentic coding unverified).
- [EXTERNAL EVIDENCE] FrugalGPT (arXiv 2305.05176, 9 May 2023; abstract-only): up to 98% cost reduction matching best model. Confidence M-L for agent settings, dated models.
- [EXTERNAL EVIDENCE] Cascaded LMs with human deferral (arXiv 2506.11887v3, Oct 2025, NeurIPS 2025; abstract + method, results unread): base model, larger model, then human, using calibrated confidence from a 100-sample calibration set; claims higher accuracy at lower cost on QA/medical MCQ datasets. Confidence M-L for software work.
- Fits: D5, D6, D7, D8. Not D1/D3. Cost: small, plus calibration data and drift upkeep. Audit: scores loggable; why is opaque. Failure modes: miscalibration, shift when models change, errors in the cheap tier compound downstream. Fit: C1 not applicable if confined to D5/D6; C4 strong.

### F5. Decision-theoretic / expected-value approaches
- Idea: choose the action minimizing expected cost = P(error) x impact + cost of asking + cost of compute; bandits for tier selection; risk-tiered approvals; value-of-information for asking.
- [EXTERNAL EVIDENCE] Weak and indirect in what was read: the human-oversight capacity paper (arXiv 2606.08919, 9 Jun 2026, single-author independent preprint, LLM personas as reviewers, simulated fatigue; partial) frames escalation as spending a finite attention budget; it finds an interior optimum (best escalation rate below 100%), a flooding attack that exploits "escalate everything", and risk-coverage scores of ~0.35-0.37 for LLM guards. Confidence L (assumed fatigue model, small data; authors call core ideas prior art). I did not verify bandit-in-agent literature in this pass.
- Fits: D5-D8 as a framework for how thresholds are set rather than as a standalone predictor; needs probability and impact inputs from other families. Cost: low at runtime, high design cost (impact estimates). Audit: good if inputs are logged. Failure: garbage-in on probabilities; impact estimates are value judgments that C3 says humans own. Fit: C3 supports it if humans set the impact/threshold table.

### F6. Human-in-the-loop approval policies
- [EXTERNAL EVIDENCE] 93% of manual Claude Code prompts approved (Anthropic post above), i.e. most prompts add friction without information; same post treats auto mode as a response. Fatigue-capacity paper above is simulation-based (L).
- Fits: D10 always; D3/D7 for high-impact and irreversible actions; D9 final acceptance. Cost: no tokens, high latency and attention cost. Audit: strong if decisions and context shown are logged. Failure modes: rubber-stamping, flooding, approvals that do not cover blast radius (the classifier's own main miss type), alert fatigue. Fit: C3 definitional; C4 good for context, bad for attention. Design lever [HYPOTHESIS]: fewer, better-framed, rate-limited asks, with batches and deterministic hard blocks removing trivial ones.

### F7. Jev / "System One"
- [EXTERNAL EVIDENCE] Per 05-transfer-evolution-comparators.md Q18 (second-hand, I did not re-fetch the four arXiv papers): typed decision model (Choice, Score, probability for yes/no), vendor-hosted, closed internals, ~US$0.042 per M input tokens; strong on short classification, calibrated choice probabilities (ECE 0.028), weak on sequential tasks; as controller of a Claude agent on 21 Terminal-Bench tasks it raised cost per attempt 19% with identical 73.0% pass rate, ranked finish requests (AUROC 0.78) but never chose to abandon; effects on other hosts mixed, including reversals; recommended for tool selection, injection screening, groundedness, and not for routing or as sole safety gate. Confidence M that it exists and behaves as reported; L on SE benefit (tiny studies). Some papers may be vendor-adjacent.
- Structurally it is a member of F2/F4 (a typed probabilistic classifier behind an API). Fit: D4, D2 candidate scoring; constraints C1 and C2 same as F2; extra concerns: closed model versus model-agnostic principle, per-call external dependency, data leaving the machine [HYPOTHESIS].

## 3. Cross-cutting findings
1. [EXTERNAL EVIDENCE] Published guards pair static allowlist/rules with a model gate, and measured model-gate misses remain substantial (17% real overeager). Confidence M-H.
2. [EXTERNAL EVIDENCE] Static detector benchmarks overstate adversarial robustness (>90% bypass under adaptive attack). Confidence M-H.
3. [HYPOTHESIS] Model-based families fit decisions where error costs are bounded and recoverable; deterministic families fit decisions where error is irreversible or must be explainable. This is a conjecture assembled from the above, not a tested result.
4. [HYPOTHESIS] The decision model is likely not one thing but a layering by decision type, with the layer boundary being whether the decision can be expressed over observable facts.
5. [HYPOTHESIS] Fail-open versus fail-closed behaviour when a gate errors or times out is a first-class property (supported by hooks doc).

## 4. Plausible family per decision type [HYPOTHESIS; confidence L-M]

| Type | Plausible primary | Plausible support | Note |
|---|---|---|---|
| D1 mandatory context | F1 (triggers on observable facts) | F6 for rule authorship | Must not be model-selected (C1) |
| D2 discretionary context | F4/F2 scoring | F1 floor of mandatory items | Omission acceptable if D1 covers must-haves |
| D3 action permission | F1 first | F2 for grey zone; F6 for high impact | Fail-closed default |
| D4 untrusted-input screening | F2 (incl. Jev as candidate) | F1 structural isolation | Assume bypass possible |
| D5 escalate model | F4 / F5 | Failure signals from F1 (test failed) | |
| D6 tier routing | F4 | F5 for thresholds | |
| D7 escalate to human | F5 policy over F1/F2 outputs | F6 design | Budget attention |
| D8 continue/stop | F1 budgets + F5 | F3/F4 progress estimates | Jev evidence says models rarely abandon |
| D9 completion | F1 (tests, checks) | F3 for residual, F6 final | |
| D10 intent | F6 | none | Harness only frames and logs |

## 5. Evidence needed to choose (not available yet)
1. Per-decision-type inventory with frequency, reversibility, impact, and observable features (what share of D1/D3 is expressible as rules).
2. Replay set from real harness traces labeled by humans, enabling measurement of miss rate, false-block rate, and tokens per decision for each family, on this project's tasks. Include adversarial and flooding cases.
3. Total cost per accepted outcome including gate calls and downstream rework, not per-call cost (Jev studies show per-decision accuracy can coexist with higher cost and no success gain).
4. Calibration stability across model versions and repos (drift; recalibration cost).
5. Audit requirement: what must a reviewer be able to reconstruct per decision (inputs, rule, score, version)?
6. Human data on approval behavior (real, not simulated): approval rate, time, error rate under realistic prompt volume.
7. Failure-mode policy per gate: fail-open or closed, and who is notified.
8. Data-handling and dependency constraints (hosted vs local; closed vs open) from owner principles.
9. Verification of items not read: full results of RouteLLM, cascade paper, judge survey experiments, hooks precedence, any bandit/cost-sensitive-deferral literature for agents.

## 6. Gaps and cautions
- Several sources are vendor-authored (Anthropic, AWS, TypeSafe-related); independent replication was not found for the agent-gating numbers.
- Family 5 evidence is thin; the single paper used is an independent preprint with simulated humans.
- Jev findings are second-hand through file 05; the four papers were not re-fetched.
- No technology is recommended; the taxonomy and fit table are hypotheses to test.
