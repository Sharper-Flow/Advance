# 03 Cheaper models, the riskiest slot, and the cheapest experiment that tests it

**Round R-D, 2026-12-11.** External evidence **[E]** read through a summarizing fetch tool (see file 01 for what that means), plus inference **[I]**. No model, vendor or technology is selected; model names below are what the studies used.

## 1. Is a smaller or cheaper model plausibly enough for any slot?
An earlier round found no supporting evidence for small-model routing (H07 says "unvalidated: whether a separate small model is useful at all"). This round looked again. What exists:

| Evidence | What it shows | Strength | Transfer to our slots |
|---|---|---|---|
| Fine-tuned small classifiers versus zero-shot generative models (arXiv 2406.08660; read) | Across four text-classification tasks, fine-tuned encoders (RoBERTa, DeBERTa) beat zero-shot GPT-4 and Claude Opus in every case, by a lot on specialized tasks (for example stance 0.92 to 0.94 versus 0.58 to 0.61); the gain levels off between 200 and 500 labelled examples | **M** for narrow labelled classification | Applies only to slots with a **closed label set and accumulated labels**: S02, S23, S47, perhaps S45's class label. Not before the pilot has produced labels |
| Small model first, large model on low confidence (arXiv 2610.24260; read; Walmart) | One survey-classification task: fine-tuned RoBERTa F1 96% versus GPT-3.5 79 to 83%; cascade to GPT-3.5 below 0.5 confidence reached 97.5% at about 4.4% of GPT-3.5's cost | **L-M** (one task, dated large model) | Same: a cascade is plausible for closed-label slots once labels exist |
| CodeJudgeBench (arXiv 2507.10535; read; ASUS and National Taiwan University; ACL 2026 per the index page found) | Pairwise judging of code correctness: best judges about 80 to 82%; non-thinking models below 60% (near the 50% chance line); an 8B thinking model 65.6% beat 70B judges; swapping answer order moved accuracy up to 14 points; one judge scored 42% judging its own family's outputs and 82% judging another's; "significant randomness" | **M** | Judging whether code is right is **not** a cheap-model task, and judges are unreliable even when strong. Supports oracle-first (F9) and keeping S40 and S44 on a strong model with executable checks first |
| SWE-Router (arXiv 2607.00053; read to about 83%; UCL and others; preprint) | A 7B value head reads the first few turns of a cheap model's trajectory and decides whether to restart the task on a strong model; Route-AUC 0.78, 12 to 15 points above baselines; exact cost savings not in the part read | **L-M** | Routing *whole tasks* between tiers from partial trajectories is learnable. It is not evidence for small models in decision slots, and it needs a training set of trajectories |
| Agent-as-a-Router (arXiv 2606.22902; read to about 83%; preprint) | Routing each coding task among eight frontier models with a fine-tuned 0.8B orchestrator plus a sandboxed verifier and memory: 49.98% versus 43.83% for always-strongest on 2,919 in-distribution tasks; static learned routers transfer poorly out of distribution (some below 15%) | **L** (own benchmark) | Routing helps *across* frontier models, mostly by matching task type to model; static routers break on new task types. Not evidence for cheap models in governance slots |
| SOPBench (file 01) | Small open models (7 to 8B) followed prompted procedures 11 to 16% of the time | **M** | Small models should not be handed process; another reason to keep process in code |
| Auto-mode classifier (inherited) | Two-stage model gate: 17% misses on real overeager actions | **H** for the figure | A model gate is a layer behind code, never the only gate |

**Reading [I].** No source shows a cheap or small model making a governance decision reliably in software engineering. What the evidence does support: (1) closed-label classification with a few hundred labels can be done by small fine-tuned models better than by prompted large ones; (2) task-level routing between tiers is learnable but brittle to new task types; (3) judging code correctness needs strong models and still fails often. So the defensible position now is: **a fixed model tier per role, strong by default, and a cheaper tier admitted slot by slot only after that slot passes its own test on labelled cases**. The candidates worth testing first are the add-only, closed-label, short-input slots: S15 (divergence readings), S23 (ownership flag), S47 (pairwise conflict), S02 (fact or decision). The labels they need are produced for free by the pilot's instrumentation and Jon's gold labels **[A §9 P8]**. This is crystallization applied to model choice: a slot moves to a cheaper tier, and then possibly to code, only through measured promotion (file 01, section 4).

## 2. Which slot is riskiest
Risk here is consequence of a silent error times how little stands behind it. Scored over the model slots in file 02 **[I]**:

| Slot | Consequence of a silent error | Detected later by code? | Evidence the guard works | Frequency |
|---|---|---|---|---|
| **S45 finding class, guarded by S15 divergence** | A model's reading of a Jon-owned clause becomes the Contract without Jon seeing it (walkthrough rank 4); violates "who decides depends on who owns the domain" **[A §11]** | No. Once the builder conforms, the tests pass and the queue merges | ClarifyGPT and semantic entropy show divergence detects ambiguity in code-generation prompts **[E M, inherited]**; nothing tested on requirement clauses or on verifier findings | Every clause-citing defect finding; also every elicited clause (S15 at drafting) and gap finder layer 4 |
| S20/S21 materiality by declared effects | A user-owned choice proceeds as agent-owned | Partly: the merge act point checks dependency, schema, interface and spend effects against the diff; "customer-visible behaviour" choices are invisible in diffs | None | Every plan increment |
| S07 clause tagging | A mandatory clause misses tasks, or floods them | Partly: tag-coverage lint; E2 measures delivery completeness | Rule-delivery evidence M, tagging accuracy untested | Every clause; Jon confirms, which helps |
| S23 ownership flag | A reservation not raised | No | Detection by models is unreliable **[E M, inherited]** | Only the residue; rare by construction |
| S47 pairwise conflict | A conflicting rule promoted | Owner confirmation catches false positives, not misses | CLASH F1 .84 to .92 **[E M, inherited]** | Promotions of unkeyed records only |

**Riskiest: S15 divergence as the guard on S45 (and on clause drafting).** It is the only place where a model is the last automatic line between a model's interpretation and Jon's intent, it runs in three mechanisms (elicitation ambiguity pass, gap finder layer 4, verifier-finding reclassification), nothing in code catches its misses afterward, and it has no evidence on our kind of input. **Runner-up: S20/S21 materiality**, whose diff-visible part is backstopped by code and whose residue (behaviour choices) is not.

## 3. The cheapest experiment that tests it (proposed as E10)
**Question.** When fresh, independent readings of a clause are compared, does the comparison catch the clauses (and clause-citing verifier findings) that a competent human would call ambiguous, without splitting clear clauses so often that Jon is flooded? And is a cheaper model tier as good at it?
**Why it is cheap.** No harness, no repository runs, no builder. About 400 to 600 short model calls, each under about 2.5k tokens, plus about an hour of Jon's (or a named delegate's) labelling **[A §9 P8: gold labels are owned by Jon or his delegate]**; cleared to use his repositories **[A §10]**.

**Materials.**
1. 40 clause lines in the schema's projection form (`[id must|should] statement`). Sources in order of preference: Jon's existing contracts or Charcoal/Concord artifacts from his repositories; else statements from this project's own agreements file, which are real, Jon-owned and already have a known reading. Jon labels each: clear, or ambiguous with the two readings he can see. Target about half ambiguous; if natural ambiguity is scarce, seed it by editing clear clauses (remove a qualifier, add a vague quantity), and report seeded and natural separately.
2. 12 verifier-finding cases: a clause, a short diff, and a finding labelled "defect". In half, the "defect" is really the verifier choosing one reading of an ambiguous clause; Jon labels which.
3. For each clause, **five fixed probe questions** generated once (yes or no questions about cases at the clause's edges, for example "Does this apply to exports scheduled by an admin?"), written before any reading is run and frozen, so comparison is not itself a model judgment.

**Arms.** Two model tiers (the strong tier the design assumes, and one cheaper tier). For each clause, k = 5 fresh contexts per tier; each sees only the floor, the clause line, its area name and the probes, and returns a one-sentence interpretation plus five yes/no answers. Readings are compared **by code**: a clause "splits" if any probe receives both answers across the k readings (variants to report: any split, at least 2 of 5 dissenting). Also report k = 3 by subsampling.

**Measures.** Recall on Jon-labelled ambiguous clauses and findings; false-split rate on clear ones; peak per-request context (expected about 1.5k to 2.5k) and total tokens per clause; agreement between tiers; and whether the probes themselves leak the answer (check by running the probes on Jon's own two readings, which must disagree on at least one probe for the probe set to count as discriminating).

**Decision rule, stated in advance (a rule for the experiment, not a decision for the project).**
- Strong tier recall at least 0.8 and false splits at most 0.2: the divergence guard stands as proposed in the walkthrough fix for D-13.
- Cheaper tier within 10 points of the strong tier on both: S15 may use the cheaper tier, and it becomes the first slot admitted to a cheaper tier by test.
- Strong tier recall below 0.6: divergence is not a sufficient guard. Then any defect finding that cites a Jon-owned clause should go to Jon as a possible ambiguity (more of his time), and the elicitation ambiguity pass should not be trusted as the main sufficiency evidence.
- Probe set not discriminating on Jon's own readings for more than a quarter of the ambiguous clauses: the method, not the model, is the problem; redesign probes before concluding anything.

**What it does not test.** Whether the builder then conforms to the wrong reading (assumed from walkthrough 6), the effect on later elicitation misses (that is E1 and E9), or anything about orchestration form. It is a slot test, the template for testing any model slot before it carries weight.

**Runner-up, even cheaper and model-free (proposed as E11).** Take 50 recent merged changes from one of Jon's repositories. Classify each by plain code using the declared-effects vocabulary read from the diff (dependency added, schema, interface, external call, config touching spend). Jon labels which changes he would have wanted to decide. Measure how many Jon-wanted changes are invisible to the diff facts. That number is the residue S20 leaves to a model or to Jon, and it decides whether materiality can stay code. About an hour of scripting and an hour of Jon's labelling; no model calls.

## 4. Where E10 and E11 sit relative to E7 (orchestration form)
E7 (fixed versus bounded edit versus regenerated orchestration, about 90 runs) tests H01. The slot inventory shows that most of the design's risk is not in the *form* of orchestration but in the handful of **model slots that turn meaning into fields**. E10 and E11 are cheaper than E7 by an order of magnitude and touch decisions Jon owns, so they are proposed to run first; E7 stays specified as in `../gap-designs/g6-matched-orchestration-comparison-design.md`, with one change suggested: add a crystallization arm (A3: a fixed workflow where one step that showed consistent model output on the dev tasks has been replaced by code) so the comparison covers the safe direction of self-evolution as well as the risky one.

## Sources
- Fine-tuned small LLMs still outperform zero-shot generative models in text classification, https://arxiv.org/pdf/2406.08660 (read, summary)
- Best of Both Worlds: fine-tuned small models complement LLMs, https://arxiv.org/pdf/2610.24260 (read, summary)
- CodeJudgeBench, https://arxiv.org/pdf/2507.10535 (read, summary); ACL Anthology listing https://aclanthology.org/2026.acl-long.888/ (seen in search results, not opened)
- SWE-Router, https://arxiv.org/html/2607.00053v1 (read to about 83%, summary)
- Agent-as-a-Router, https://arxiv.org/html/2606.22902v2 (read to about 83%, summary)
- SOPBench, https://arxiv.org/pdf/2503.08669 (read, summary)
- Inherited: ClarifyGPT, semantic entropy, CLASH, auto-mode classifier (see `../elicitation-gap-analysis/`, `../gap-closure-round8/`, `../gap-research/07-decision-model-options-survey.md`)
