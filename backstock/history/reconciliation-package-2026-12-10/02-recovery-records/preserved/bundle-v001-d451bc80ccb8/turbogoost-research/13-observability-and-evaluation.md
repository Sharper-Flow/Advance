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
