# Verification and Escalation in Agent Harnesses

Dec 9, 2026 · @Jon Redeker · TurboGoost research, concept 6: How are correctness, uncertainty, failure, and authority managed?

## Summary

In late-2026 practice, correctness, uncertainty, failure and authority are handled by a layered harness around the model, not by the model judging itself.

- **Correctness:** cheap deterministic gates catch most errors; a separate, tool-equipped verifier in a fresh context handles the rest and returns evidence, not a score.
- **Consensus is not proof:** in one study 34% of unanimous answers were wrong while 74% of disputed claims held a correct candidate, so disagreement is a routing signal.
- **Uncertainty:** self-reported confidence is weak and step-level calibration does not compose over a trajectory; use uncertainty to choose between act, ask, search and abstain.
- **Failure:** agents recover from their own errors only 16-27% of the time, errors spread through hub agents, and rollback does not undo external effects.
- **Authority:** per-action human approval fails (93% rubber-stamped); Anthropic and OpenAI now put an AI reviewer at the permission boundary, with humans called only after repeated denials.
- **Delegated power:** signed capability tokens that can only narrow at each hand-off enforce least privilege across agents at sub-millisecond cost.
- **For TurboGoost:** give every scope a contract and a paired verifier, end every run in an accepted result or a named abstention, and tag every tool by reversibility.

## Critical lessons and patterns

Seven lessons matter most for TurboGoost. Evidence strength is my own grading: **strong** = several independent sources or a peer-reviewed study; **moderate** = one solid source with numbers; **weak** = single small pilot or a vendor's own measurement.

| # | Lesson | Key evidence | Strength |
| --- | --- | --- | --- |
| 1 | Verification failures are a major failure class, and shallow verifiers give false comfort. | 23.5% of failures in 1,642 traces; many verifiers only check that code compiles ([MAST, NeurIPS 2025 spotlight](https://arxiv.org/html/2503.13657v3)). | Strong |
| 2 | Put cheap deterministic gates first; spend model-based verification only where gates pass or disagree. | 8 of 9 corrections came from gates in a small 8B pilot ([V-model](https://arxiv.org/html/2609.31937v2)); tool-equipped verification adds about 6 points ([VeriHarness](https://arxiv.org/html/2610.00972v1)). | Moderate (pilot is tiny; confounded with loop guards) |
| 3 | Agreement is not correctness: use disagreement to route effort, and spot-check unanimous answers. | 34% of consensus values wrong ([VeriHarness](https://arxiv.org/html/2610.00972v1)); five of six frameworks fully infected by one false claim, even with reviewer roles ([Xie et al.](https://arxiv.org/html/2603.04474v1)). | Moderate |
| 4 | Agents recover from their own mistakes poorly, so prevent and contain rather than rely on self-repair. | Best model 16% unaided, 27% with a plan ([SecondChance](https://arxiv.org/html/2611.31586)); 19 of 128 field reports show full recovery ([Hapuarachchi](https://readsearch.ai/paper/arxiv/2611.27090v1)); rollback can cause double payments ([Wu et al.](https://arxiv.org/abs/2608.29381v1)). | Moderate (benchmark and report-based, preprints) |
| 5 | Every action needs a reversibility class, because it bounds both recovery and how late a human can change course. | Rollback-to-first-irreversible cuts wasted steps about 14.6x ([Revisable by Design](https://arxiv.org/html/2604.23283)); interruption handling stays weak, with small models degrading as interruptions come later ([InterruptBench](https://arxiv.org/pdf/2604.00892v1)). | Moderate (simulated tools) |
| 6 | Per-action human approval does not scale or stay reliable; use a separate reviewer actor with a low-friction escalation threshold. | 93% of prompts approved ([Anthropic](https://anthropic.com/engineering/claude-code-auto-mode)); reviewer reduces human stops about 200x ([OpenAI](https://alignment.openai.com/auto-review)); humans lose abstention under AI advice ([Marcoccia et al.](https://arxiv.org/abs/2607.13562)). Vendors report 10-17% misses on overeager actions. | Moderate to strong on the problem; the vendor numbers are self-measured |
| 7 | Uncertainty is for routing (verify, ask, abstain), not for display; step-level confidence does not compose over a trajectory. | TC-ECE analysis ([Lin et al.](https://arxiv.org/html/2609.07395v1)); asking by expected information value beats always-ask ([Suri et al., Findings of ACL 2026](https://aclanthology.org/2026.findings-acl.2028.pdf)). | Moderate |

**Adopt**

- A contract plus a paired verifier for every nested scope, with rejections routed back to the scope that caused them.
- A gate ladder: deterministic checks, then a judge on passing artifacts, then an agentic verifier on disagreement or high stakes; promote repeated judge catches into new gates.
- Verifiers and reviewers that see the contract and the artifact, not the worker's reasoning or the untrusted tool output.
- Named abstention as a terminal state, with finite retry budgets and loop guards.
- Reversibility tags on all tools, an effect log for compensation, and steering applied only at checkpoints.
- Narrowing capability tokens at every delegation hop, and provenance on inter-agent claims.
- Escalation after repeated denials or on irreversible high-value actions, with evidence shown and "not sure" allowed.

**Avoid**

- Judging with the same context as the worker, or trusting majority vote alone.
- Using "retry with the error message" as the recovery strategy.
- A human click on every tool call; it becomes a rubber stamp.
- Rollback without an effect log; restored state can replay payments or mail.
- A single hub agent with unchecked influence; errors injected at a hub spread to the whole system.
- Treating a vendor's classifier or reviewer as a security guarantee; both vendors say it is not one.
- Planning steps for small models by default: the one pilot that tested it saw plan-executing runs succeed 1 in 12, but that is a single tiny sample and needs replication.

## Correctness: verification as its own layer

In 2026 the field moved from "ask a judge for a score" to "make a separate, tool-equipped verifier produce evidence", with cheap deterministic checks doing most of the work.

- **Verification failures are a top failure class.** In the MAST study of 1,642 multi-agent traces, task-verification failures (incorrect, missing or premature verification) make up about 23.5% of failures. Many verifiers only check that code compiles or that no TODOs remain. Adding a task-objective check to ChatDev lifted ProgramDev success by 15.6% ([Cemri et al., v3 Oct 2025](https://arxiv.org/html/2503.13657v3)).
- **Deterministic gates first, LLM judges second.** A V-model-style design pairs each spec level (requirements, decomposition, step) with a verifier. A deterministic controller enforces every verdict and routes rejections to the level that caused the fault. In a small 8B pilot, plain ReAct answered 0 of 10 questions; the verified version answered 8 of 10 with zero silent errors. Gates produced 8 of 9 corrections at zero marginal cost; LLM judges produced 1 ([Afoud & Wu, 2026, pilot, n=47 runs](https://arxiv.org/html/2609.31937v2)).
- **Agentic verifiers beat single-shot judges on long tasks.** VeriHarness gives the same base model a workspace, evidence tools and reusable verification skills, then adjudicates in a fresh context. It added 6.2 points (Gemini 3.5 Flash) and 6.4 points (Claude Opus 4.8) over a single rollout, with no stronger judge or reference answers ([Zhang et al., Google Cloud AI Research, Oct 1 2026](https://arxiv.org/html/2610.00972v1)).
- **Consensus hides errors; disagreement reveals answers.** In VeriHarness's 10-rollout analysis, 34% of consensus values were wrong, the majority value was right only 47% of the time, but 74% of disputed claims contained a correct candidate ([same](https://arxiv.org/html/2610.00972v1)). Majority voting alone is not verification.
- **Evidence over scores.** Agent-as-a-Verifier extracts a claim dependency graph, compiles an acceptance contract and derives checkable obligations, producing an auditable certificate. It also catches reward-hacking solutions that fool benchmark graders ([Sun et al., Nov 26 2026](https://arxiv.org/abs/2611.34132v1)).
- **If you must use a judge score, make it continuous.** Reading the probability distribution over 20 score tokens instead of one discrete score raised pairwise accuracy on Terminal-Bench from 73.1% to 77.5%; repeated evaluation and criteria decomposition added more (to 78.3%). A discrete 1-5 judge tied in 88 of 100 runs on one case ([Kwok et al., Stanford/Berkeley/NVIDIA, Jul 6 2026](https://arxiv.org/html/2607.05391v1)).

Implication for small models: the generator-verifier asymmetry is real but must be engineered. Executable checks and evidence-gathering tools let a cheap model verify work it could not reliably produce in one pass.

## Uncertainty: calibrate per step, act on meta-actions

An agent's self-reported confidence is a weak signal; useful uncertainty in 2026 comes from the trajectory, from disagreement, and from learned controllers that choose between acting, asking and stopping.

- **Reliability lags capability.** Princeton's 12-metric reliability framework (consistency, robustness, predictability, safety) tested 14 agentic models on GAIA and tau-bench. Accuracy rose steadily over about 18 months of releases while overall reliability improved only modestly ([Rabanser, Kapoor, Narayanan et al., Feb 18 2026](https://arxiv.org/html/2602.16666v1)).
- **Step calibration does not compose into trajectory calibration.** A 120-paper survey of agent uncertainty proposes TC-ECE, calibration measured at each checkpoint along a trajectory. Errors are positively correlated within an episode, so multiplying per-step confidences overstates reliability after a few steps. The agent's stated confidence did not consistently beat a plain "which step are we on" baseline ([Lin et al., Sep 7 2026](https://arxiv.org/html/2609.07395v1)).
- **The survey names five uncertainty sources** worth tracking separately: aleatoric, epistemic, tool/environment noise, accumulated error across steps, and inter-agent false consensus ([same](https://arxiv.org/html/2609.07395v1)).
- **Treat "not acting" as several decisions.** SURE-Act learns a small controller (Qwen3-1.7B + LoRA) that picks among Ask, Search, Act-Reversible and Commit-Irreversible by predicting each option's outcome. It overrides the agent at about 19% of decision points and beat calibrate-then-act rules by about 0.14-0.15 on its overall score. Caveat: critical-error rates rose and gains on unseen task families were within noise ([Liu et al., "Agents' Last Doubt", late 2026](https://arxiv.org/pdf/2610.24194)).
- **Disagreement is the cheapest strong signal.** Variance across rollouts or verifiers flags where to spend verification effort, but agreement is not proof of correctness ([VeriHarness, Oct 2026](https://arxiv.org/html/2610.00972v1)).

Practical reading: use uncertainty to route work (verify harder, ask, or abstain), not as a number to show users. Make abstention a first-class, named outcome so the system has somewhere to go besides guessing.

## Failure: detection is easy, recovery is not

Agents notice many of their errors but rarely recover cleanly, and errors spread through multi-agent graphs faster than reviewer roles stop them.

- **Recovery rates are low.** SecondChance resumes agents from real error checkpoints in tau2-bench, BFCL and AppWorld. The best model completed 16% of recoveries unaided and 27% with a recovery plan. Telling the agent an error happened, or where, barely helped; a plan helped by 3-14 points. In AppWorld, 40 of 84 "successful" continuations left the original error in place ([Dokme, Avsian, Heck, Georgia Tech, 2026](https://arxiv.org/html/2611.31586)).
- **Correcting is not recovering.** Corrections were later undone in 13 of 84 plan-assisted BFCL cases, and disclosure to the user varied from 74% for one model to under 6% for all others ([same](https://arxiv.org/html/2611.31586)).
- **In the field, recovery is exercised but rarely complete.** A survey of public reports on 50 harnesses and runtimes found 19 full recoveries, 54 partial and 45 failed out of 128 reports. Checkpoint/resume accounted for 27 full recoveries, rollback for 15. No harness offered compensation for external side effects ([Hapuarachchi, Nov 20 2026, not peer reviewed](https://readsearch.ai/paper/arxiv/2611.27090v1)).
- **Rollback can be unsafe.** "Correct rollback does not imply secure recovery": restored state can miss external effects, stale dependencies or nondeterministic replays. The authors showed double payments and unauthorized mail forwarding on Cline, Hermes and LangGraph ([Wu et al., Aug 29 2026](https://arxiv.org/abs/2608.29381v1)).
- **Errors cascade through hubs.** Modeling multi-agent collaboration as an infection process, five of six frameworks reached 100% final infection, even with reviewer or QA roles. An error injected at a LangGraph hub caused 100% failure versus 9.7% at a leaf. A message-layer provenance (genealogy) plugin raised defense success from 0.32 to over 0.89 ([Xie et al., Mar 4 2026](https://arxiv.org/html/2603.04474v1)).
- **Loops and runaway runs are a top failure.** MAST attributes 15.7% of failures to step repetition and 12.4% to not recognizing termination ([Cemri et al.](https://arxiv.org/html/2503.13657v3)); the V-model pilot found ReAct agents ran until an external budget stopped them ([Afoud & Wu](https://arxiv.org/html/2609.31937v2)).

Practical reading: classify every tool call as reversible or irreversible before it runs, log external effects so they can be compensated, and give recovery an explicit plan step rather than a bare error message.

## Authority and escalation: reviewers replace rubber stamps

The 2026 consensus is that per-action human approval does not scale and is not even safe; production systems now put a separate AI reviewer at the permission boundary, enforce authority with scoped tokens, and escalate to humans only on repeated denials or high-stakes actions.

- **Humans are poor approvers at volume.** Claude Code users approved 93% of manual permission prompts ([Anthropic Engineering, Mar 25 2026](https://anthropic.com/engineering/claude-code-auto-mode)). In a preregistered study of 3,132 people given deliberately wrong AI advice, willingness to say "I don't know" collapsed, accuracy fell to about a third and confidence nearly doubled; accuracy incentives only partly helped ([Marcoccia, Quattrociocchi, Capraro, Jul 15 2026](https://arxiv.org/abs/2607.13562)).
- **Claude Code auto mode (Anthropic).** Three tiers: read-only allowlist, in-project edits without review, and everything else (shell, web, integrations, subagent spawns) to a two-stage transcript classifier. The classifier sees only user messages and tool calls, not the agent's prose or tool outputs, so the agent cannot argue its case and injected content cannot steer it. Denials return a reason so the agent can find a safer path; 3 consecutive or 20 total denials escalate to the human. Measured: 0.4% false positives on real traffic, 17% false negatives on real overeager actions, which the authors call "the honest number" ([Anthropic, Mar 25 2026](https://anthropic.com/engineering/claude-code-auto-mode)).
- **Codex auto-review (OpenAI).** A separate reviewer agent judges only actions that leave the sandbox. Sessions stop for humans about 200x less often; 99.1% of escalated actions are approved; recall is 90.3% on overeagerness and 99.3% on prompt injection. The rationale: the main agent is optimized to finish and may treat the boundary as an obstacle, so approval must be a different actor ([OpenAI Alignment, Apr 30 2026](https://alignment.openai.com/auto-review)). Neither vendor claims it stops a deliberately scheming model.
- **Authority as unforgeable, narrowing tokens.** AgentCap issues short-lived, budget-bounded signed capability tokens per approved call and checks that sensitive arguments (for example a payment recipient) trace to trusted context. Attack success on AgentDojo with GPT-5.4 fell from 33.2% to 0%, at a cost of 3-12 points of clean utility from fail-closed denials ([Suresh & Gao, Virginia Tech, Oct 31 2026](https://arxiv.org/html/2611.00729)). capmas uses Macaroons so each delegation hop can only add restrictions, with a 99.5% cut in unnecessary privileges and delegation about 30x faster than OAuth token exchange ([Veski, Guerraoui, Froelicher, Sep 6 2026](https://arxiv.org/html/2609.06500)).
- **Re-check authority at every hand-off.** Auto mode runs its classifier both when a task is delegated to a subagent and when results return, because a subagent can be compromised mid-run ([Anthropic](https://anthropic.com/engineering/claude-code-auto-mode)).
- **Framework primitives exist.** LangChain's HITL middleware pauses gated tool calls with approve / edit / reject / respond decisions, an argument-level `when` predicate, and a persistent checkpointer so the run can resume hours later. The docs warn not to use "respond" to deny side-effecting actions because the model reads it as success ([LangChain docs, accessed Dec 2026](https://docs.langchain.com/oss/python/langchain/human-in-the-loop)).

## Human steering and interruption mid-run (added facet)

Steering is a separate control channel from approval gates: approval answers "may the agent do this?", while steering answers "the person changed their mind or spotted drift". Products converged in 2026 on three message types, but the research shows agents still handle changed intent poorly and rollback limits how much a late change can cost.

- **Three delivery modes.** A *queue* (follow-up) message waits until the current step ends; a *steer* message interrupts tool execution and redirects; an *interrupt* stops the step immediately, and *restart* is cheaper than repeated steering when context is contaminated. Claude Code queues typed messages for the next turn boundary and interrupts on Ctrl+C; Cursor queues a follow-up for the next tool call; VS Code's agent host offers steer, queue, replace and cancel, though replace and cancel fail once a message is being processed ([AgentPatterns.ai, reviewed Oct 9 2026](https://agentpatterns.ai/patterns/agent-design/steering-running-agents/)). Secondary source; no author shown, so check vendor docs before relying on specifics.
- **Preempt without killing.** Codex 0.159.0 (Sep 29 2026) added an opt-in `instant_interrupt` flag: new input can halt response generation, and long-running exec calls yield early but keep running so their results can be collected later. Steering cannot undo an external effect that has already happened, and no benchmarks were published ([remio.ai release summary](https://www.remio.ai/post/openai-codex-0-159-0-makes-mid-run-steering-the-main-event)).
- **Agents handle changed intent poorly.** InterruptBench, built on WebArena-Lite, tests three interruption types (addition, revision, retraction) across six LLM backbones. The abstract reports that effective, efficient handling of mid-task interruptions remains hard even for strong models; in the full text, success with three interruptions reached only 41.8% for Opus 4.5, 41.2% for Sonnet 4.5 and 38.8% for Haiku 4.5 (against about 5% with none), and agents often kept stale assumptions about the old intent. Larger models did better with later interruptions; smaller models did worse ([Zou et al., Apr 1 2026](https://arxiv.org/abs/2604.00892)).
- **Flexibility is bounded by reversibility.** The streaming-execution theory classes every action as idempotent, reversible, compensable or irreversible. Its Revision Absorber rolls back only to just before the first conflicting compensable or irreversible action, then replans the tail: quality 3.07 vs 3.17 for a full restart, with about 14.6x fewer wasted steps (0.78 vs 11.41 per run). Simulated tools only, and it needs a capable replanning model ([Zhai, Li, Wang, Fudan, 2026, undated page](https://arxiv.org/html/2604.23283)).
- **Observing is a precondition for steering.** AgentGUI (ETH Zurich) gives a live activity feed, timeline and files view and lets a user message interrupt the current turn. In an 8-person study, participants answered trajectory questions about 38% faster with 93% vs 80% accuracy. It also adds an LLM "manager" that audits a stalled worker against checkable criteria and resumes it with corrective feedback: completion rose from 44% to 78% for a 4B worker and 54% to 70% for a 2B worker, using at most 1% of tokens. No live human steering was evaluated ([Zhao et al., Aug 4 2026](https://arxiv.org/html/2607.26300v2)).

Implications for TurboGoost: give the orchestrator one steering slot plus a queue with defined semantics (a new steer replaces the pending one), deliver steering only at checkpoints that record which actions were reversible, treat each steering message as an intent update for the intent-preservation thread, and offer an automated "manager" audit as a cheap substitute for human steering when no human is watching. Security overlap (injected or spoofed steering messages, who may steer) is covered by the separate security and trust-boundaries thread.

## Repositories and peer-reviewed work (added pass)

The main body leans on arXiv preprints and lab blogs, so this pass checks what is peer reviewed and which open-source projects actually carry these mechanisms. Only three sources here are confirmed peer reviewed; most 2026 verification work above is still preprint, and I found no venue listing for it.

**Peer-reviewed**

| Venue | Paper | Relevance |
| --- | --- | --- |
| NeurIPS 2025, spotlight poster | [Why Do Multi-Agent LLM Systems Fail?](https://neurips.cc/virtual/2025/loc/san-diego/poster/121528) (Cemri et al., Berkeley) | Failure taxonomy; verification failures about 23.5%. Track not confirmed: the arXiv record (v1 Mar 17 2025, v3 Oct 26 2025) lists no venue or journal reference. Text: [arXiv v3](https://arxiv.org/html/2503.13657v3) |
| Findings of ACL 2026, pp. 40811-40838 | [Structured Uncertainty guided Clarification for LLM Agents](https://aclanthology.org/2026.findings-acl.2028.pdf) (Suri et al.) | When to ask: expected-value-of-information picks questions and a stopping point. SAGE-Agent reached 59.73% coverage vs 42.88% for ReAct + ask, with 1.39 questions on average vs 2.56 for a domain-aware baseline. Simulated benchmark, few models. |
| ACL 2026 long papers, pp. 5726-5759 | [Demystifying Uncertainty in LLMs: Active Calibration](https://aclanthology.org/2026.acl-long.259.pdf) (Li et al., Beijing Institute of Technology) | Argues calibration error cannot vanish without interaction; choosing clarification questions by calibration error cut it from above 0.5 to about 0.2 in roughly 10 turns on ARBench. Supports escalating to a human or user as a calibration tool. |

**High-star open-source repositories** (star counts from the GitHub search API on 2026-12-09; what each does is taken from its description or README, not from reading the code)

| Stars | Repository | Mechanism it carries |
| --- | --- | --- |
| 95,179 | [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | Coding agent; README stresses Docker sandboxing, one container per conversation, and warns the no-sandbox mode gives full filesystem access. README does not mention confirmation mode or verification. |
| 61,978 | [microsoft/autogen](https://github.com/microsoft/autogen) | Multi-agent programming framework; last push 2026-11-12, so check maintenance status before adopting. |
| 46,016 | [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | Durable execution and the interrupt/checkpoint layer behind the approve / edit / reject middleware described above. |
| 31,872 | [langchain-ai/deepagents](https://github.com/langchain-ai/deepagents) | "Batteries-included agent harness" from the same team; docs read: each subagent can set its own interrupt\_on, overriding the parent; filesystem-permission rules can interrupt writes on matching paths; a patch middleware repairs message history after a cancelled run. |
| 31,113 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | README lists guardrails (input and output checks), human in the loop, sessions and tracing as core concepts. |
| 28,161 | [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) | Testing and red teaming of prompts and agents; a ready harness for regression-testing verifiers and permission policies. |
| 20,948 | [SWE-agent/SWE-agent](https://github.com/SWE-agent/SWE-agent) | Issue-fixing agent; with [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent) (10,427 stars) a minimal baseline for verifier experiments with small models. |
| 10,540 | [FailproofAI/failproofai](https://github.com/FailproofAI/failproofai) | README read: records runs and blocks tool calls before they execute across 12 harnesses (Claude Code, Codex, Cursor Agent, Goose and others) with 40 built-in policies. Policies are TypeScript hooks returning allow, deny(message) or instruct(message); no escalation path was described. MIT with Commons Clause, so not fully open source. |
| 7,849 | [harbor-framework/harbor](https://github.com/harbor-framework/harbor) | README read: the official harness for Terminal-Bench 2.0, which is also the benchmark used by the verifier papers above. Runs agents such as Claude Code, OpenHands and Codex CLI in Docker or cloud sandboxes. Apache-2.0. How per-task scoring works was not on the README. |
| 3,477 | [UKGovernmentBEIS/inspect\_ai](https://github.com/UKGovernmentBEIS/inspect_ai) | Evaluation framework for LLMs and agents, useful for measuring verifier and escalation behavior. |

Gaps: I could not read these repositories' code or issues from this environment, and star counts are a popularity signal, not evidence of quality. The reference implementations for the verification papers above ([VeriHarness](https://arxiv.org/html/2610.00972v1), [Agent-as-a-Verifier](https://arxiv.org/abs/2611.34132v1), [AgentCap](https://arxiv.org/html/2611.00729), [capmas](https://arxiv.org/html/2609.06500)) were not found as repositories, so none of those results are independently reproduced here. Second pass: READMEs or docs were read for [OpenHands](https://github.com/OpenHands/OpenHands), [openai-agents-python](https://github.com/openai/openai-agents-python), [deepagents](https://github.com/langchain-ai/deepagents), [failproofai](https://github.com/FailproofAI/failproofai) and [harbor](https://github.com/harbor-framework/harbor); code was still not read. No public code release was found for [VeriHarness](https://arxiv.org/html/2610.00972v1), and the arXiv pages I could open for it and [LLM-as-a-Verifier](https://arxiv.org/html/2607.05391v1) showed no repository link. Venue status for the 2026 arXiv papers is unconfirmed, so treat them as preprints. VeriHarness's limitations and cost figures, and LLM-as-a-Verifier's Appendix A (see the Needs further review section), were beyond the page text I could read.

## Competing approaches and tradeoffs

No single mechanism suffices; the strongest systems stack a cheap deterministic layer under a selective model-based layer, with humans at the top for rare, high-stakes calls.

| Approach | What it catches | Cost | Main weakness | Evidence |
| --- | --- | --- | --- | --- |
| Deterministic gates (tests, schemas, type checks, contracts) | Format, spec and execution errors | Near zero | Only checks what you can encode; superficial checks give false confidence | [V-model pilot](https://arxiv.org/html/2609.31937v2), [MAST](https://arxiv.org/html/2503.13657v3) |
| Single LLM judge (score) | Semantic quality | Low | Coarse, ties, prompt bias, gameable | [LLM-as-a-Verifier](https://arxiv.org/html/2607.05391v1) |
| Continuous / repeated / decomposed judge | Ranking among candidates | Medium | Needs logprobs or many calls | [LLM-as-a-Verifier](https://arxiv.org/html/2607.05391v1) |
| Self-consistency / majority vote | Random errors | Scales with samples | Consensus hides shared errors (34% wrong) | [VeriHarness](https://arxiv.org/html/2610.00972v1) |
| Agentic verifier with tools and skills | Long-horizon, multi-file errors | High (many rollouts) | Expensive; same-model blind spots | [VeriHarness](https://arxiv.org/html/2610.00972v1) |
| Evidence certificates (claims to obligations) | Unsupported claims, reward hacking | High | Protocol complexity | [Agent-as-a-Verifier](https://arxiv.org/abs/2611.34132v1) |
| Learned act/ask/abstain controller | Premature commits, missing info | Small model per step | Raised critical errors; weak transfer | [SURE-Act](https://arxiv.org/pdf/2610.24194) |
| Per-action human approval | Anything the human understands | High human time | 93% rubber-stamp rate; automation bias | [Anthropic](https://anthropic.com/engineering/claude-code-auto-mode), [Marcoccia et al.](https://arxiv.org/abs/2607.13562) |
| AI reviewer at permission boundary | Overeager and injected actions | One reviewer call per risky action | 10-17% miss on overeager actions; not anti-scheming | [Anthropic](https://anthropic.com/engineering/claude-code-auto-mode), [OpenAI](https://alignment.openai.com/auto-review) |
| Capability tokens / policy engine | Out-of-scope or injected actions | Under 1 ms per check | Clean-task utility loss from fail-closed denials | [AgentCap](https://arxiv.org/html/2611.00729), [capmas](https://arxiv.org/html/2609.06500) |
| Checkpoint and rollback | Recoverable internal-state errors | Storage | Does not undo external effects; can enable replay attacks | [Wu et al.](https://arxiv.org/abs/2608.29381v1), [Hapuarachchi](https://readsearch.ai/paper/arxiv/2611.27090v1) |

## Design patterns for TurboGoost

These ten patterns turn the findings into harness rules; each is grounded in a source above and suits small, cheap models because the harness, not the model, carries the guarantees.

1. **Contract per scope.** Every delegated task carries an acceptance contract (expected artifact, checks, budget). The verifier checks against the contract, not against the worker's own claims. Source: [Agent-as-a-Verifier](https://arxiv.org/abs/2611.34132v1), [V-model](https://arxiv.org/html/2609.31937v2).
2. **Gate ladder.** Run deterministic gates first; call an LLM judge only on artifacts that pass; run an agentic verifier only where gates and judges disagree or stakes are high. Promote recurring judge catches into new deterministic gates. Source: [V-model](https://arxiv.org/html/2609.31937v2).
3. **Verifier separation.** The verifier gets a fresh context and sees the task contract, the artifact and evidence, but not the worker's reasoning or self-assessment. Source: [VeriHarness](https://arxiv.org/html/2610.00972v1), [Anthropic auto mode](https://anthropic.com/engineering/claude-code-auto-mode).
4. **Disagreement routing.** Spend extra verification where rollouts or verifiers disagree, and also spot-check unanimous answers, since consensus can be wrong. Source: [VeriHarness](https://arxiv.org/html/2610.00972v1).
5. **Fault routed to its level.** A rejection goes back to the scope that introduced the fault (requirements, decomposition or step), with a finite retry budget, instead of always retrying the last step. Source: [V-model](https://arxiv.org/html/2609.31937v2).
6. **Bounded termination.** Every run ends in an accepted result or a named abstention that says which level failed and why. Loop guards (duplicate-action detection, step caps) are explicit components. Source: [V-model](https://arxiv.org/html/2609.31937v2), [MAST](https://arxiv.org/html/2503.13657v3).
7. **Reversibility classes.** Tag each tool as read-only, reversible or irreversible. Reversible actions run freely in a sandbox; irreversible ones need a reviewer pass and an effect log for compensation. Source: [SURE-Act](https://arxiv.org/pdf/2610.24194), [Wu et al.](https://arxiv.org/abs/2608.29381v1), [OpenAI auto-review](https://alignment.openai.com/auto-review).
8. **Deny-and-continue with an escalation threshold.** A reviewer denial returns a reason to the agent. Escalate to a human only after N consecutive or M total denials (Anthropic uses 3 and 20), or on irreversible high-value actions. Source: [Anthropic](https://anthropic.com/engineering/claude-code-auto-mode).
9. **Narrowing capability tokens.** The orchestrator mints a scoped token for each sub-agent; delegation can only narrow scope, budget and lifetime. Sensitive arguments must trace to trusted context. Source: [AgentCap](https://arxiv.org/html/2611.00729), [capmas](https://arxiv.org/html/2609.06500).
10. **Provenance on every claim.** Messages between agents carry where each fact came from, so a bad claim can be traced and quarantined before it spreads from a hub. Source: [Xie et al.](https://arxiv.org/html/2603.04474v1).

When a human is asked, show the evidence and the specific risk, ask a narrow question, and make "I'm not sure" a valid answer, because AI framing suppresses human abstention ([Marcoccia et al.](https://arxiv.org/abs/2607.13562)).

## Overlaps with the other seven concepts

Verification touches every other concept; these are the hand-off points to coordinate with the other research threads. Security and trust boundaries (injection between agents, permission scoping, sandboxing) is covered by a separate thread; the capability-token and reviewer material above is the shared edge.

- **Recursive decomposition (1):** each nested scope needs its own contract and paired verifier, and faults route back to the scope that caused them.
- **Context isolation (2):** verifiers need fresh, minimal context; the classifier designs deliberately strip agent prose and tool outputs.
- **Adaptive orchestration (3):** changing the plan at runtime should itself pass a gate; rollback safety limits which changes are reversible.
- **Dynamic delegation (4):** capability tokens are how authority follows delegation.
- **Evidence-driven replanning (5):** verifier rejections and failure indexes are the main evidence that triggers replanning.
- **Harness-model interaction (7):** deterministic gates and tool-equipped verifiers are the clearest way to make cheap models reliable.
- **Intent preservation (8):** acceptance contracts and conservative readings of user intent (anything the agent chose itself is unauthorized until confirmed) carry intent into verification.

## Open questions

- [ ] How much of a verifier's gain survives when the verifier is the same small model as the worker? [VeriHarness](https://arxiv.org/html/2610.00972v1) used frontier models; the [V-model pilot](https://arxiv.org/html/2609.31937v2) used an 8B model but only 47 runs.
- [ ] Can trajectory-level calibration ([TC-ECE](https://arxiv.org/html/2609.07395v1)) be made cheap enough to drive routing at runtime, rather than only in evaluation?
- [ ] What is the right escalation threshold? [Anthropic's 3/20 denial rule](https://anthropic.com/engineering/claude-code-auto-mode) is a product choice with no published sensitivity analysis.
- [ ] How do we compensate external side effects? No surveyed harness offers it, and rollback can enable double payments.
- [ ] Reviewer classifiers still miss 10-17% of overeager actions. Which actions must stay with humans regardless?
- [ ] How do we present escalations so humans actually abstain or reject when they should, given automation bias?
- [ ] Does planning help or hurt small models under verification? The V-model pilot saw plan-executing runs succeed 1 in 12 versus 12 in 15 without a plan, but with a tiny sample.
- [ ] Can learned act/ask/abstain controllers transfer to new task families without raising critical errors?

## Needs further review

Everything below is cited above but not fully verified. Pages were mostly read through a fetch tool that summarizes, so numbers are as the tool reported them, and several pages were cut off. Before TurboGoost relies on any of these, run the check in the last column.

| Item | What is unverified | Check needed |
| --- | --- | --- |
| [MAST, Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) | NeurIPS 2025 spotlight is listed on the [NeurIPS page](https://neurips.cc/virtual/2025/loc/san-diego/poster/121528) but the track is not stated and arXiv shows no venue; last 20k characters of the HTML not read. | Look up the NeurIPS 2025 proceedings or OpenReview entry; read the full text. |
| [VeriHarness](https://arxiv.org/html/2610.00972v1) | Last 20k characters read only as a table fragment: limitations, cost overhead and the Opus 4.8 table not verified; the cited "26,000 rollouts released" has no repository link I could find. | Read the PDF end to end; find the data and code release. |
| [LLM-as-a-Verifier](https://arxiv.org/html/2607.05391v1) | Appendix A (limitations) and code link not read. | Read the PDF appendix. |
| [Agent-as-a-Verifier](https://arxiv.org/abs/2611.34132v1) | Only the abstract page was read; no accuracy figures, and the Terminal-Bench 2.1 and reward-hacking claims are unchecked. | Read the full paper and its results tables. |
| [Verification as an Architectural Layer](https://arxiv.org/html/2609.31937v2) | Page has no date; independent authors, workshop pilot (47 runs, one 8B model), gain may partly come from loop guards. | Confirm venue and date; treat as a hypothesis until replicated. |
| [Uncertainty Quantification for LLM Agents (Lin et al.)](https://arxiv.org/html/2609.07395v1) | Per-model TC-ECE values and Section 9.3 tables not read (page cut off). | Read the PDF results section. |
| [Towards a Science of AI Agent Reliability](https://arxiv.org/html/2602.16666v1) | Specific consistency, calibration and safety numbers not read; page shows both a Feb 18 2026 submission date and "preprint as of August 24, 2026". | Read the PDF; confirm which version is cited. |
| [Agents' Last Doubt (SURE-Act)](https://arxiv.org/pdf/2610.24194) | No publication date on the page; gains on unseen families were within noise. | Confirm date and venue; read the evaluation tables. |
| [SecondChance](https://arxiv.org/html/2611.31586) | No date on the page; model names such as "GPT-6.1-sol" are as printed and not cross-checked. | Read the PDF; verify model names and per-environment tables. |
| [Exercised, Rarely Recovered](https://readsearch.ai/paper/arxiv/2611.27090v1) | Read through a third-party mirror, not arXiv; not peer reviewed. | Fetch the arXiv listing and confirm the counts (19 / 54 / 45 of 128). |
| [Safe to Resume?](https://arxiv.org/abs/2608.29381v1) | Abstract page only; attacks on Cline, Hermes and LangGraph not reproduced; Cline and Hermes repositories not linked or checked. | Read the paper; identify the exact Hermes and Cline projects. |
| [From Spark to Fire](https://arxiv.org/html/2603.04474v1) | Page cut off; cost-of-safety results unread; five of six frameworks "100% infected" is as reported. | Read the PDF results and appendix. |
| [Revisable by Design](https://arxiv.org/html/2604.23283) | No date on the page; simulated tools only. | Confirm date and venue; check StreamBench numbers. |
| [AgentCap](https://arxiv.org/html/2611.00729) and [capmas](https://arxiv.org/html/2609.06500) | AgentCap: single runs, no variance. capmas: page cut off at 100k characters. Neither has a code link that I found. | Read the PDFs; look for released code. |
| [AI advice suppresses "I don't know"](https://arxiv.org/abs/2607.13562) | Percentages (44% to 3% abstention, 27% to 9% accuracy) come from a [news summary](https://agent-wars.com/news/2026-07-21-human-in-the-loop-abstention-collapse), not the paper. | Read the paper and confirm the figures. |
| [InterruptBench](https://arxiv.org/pdf/2604.00892v1) | Revision and retraction results were only visible as curves; table figures as reported by the fetch tool. | Check Table 2 and Table E.3 in the PDF. |
| [AgentGUI](https://arxiv.org/html/2607.26300v2) | Small user study (n=8); steering experiment used small Qwen workers only. | Treat as indicative. |
| [Anthropic auto mode](https://anthropic.com/engineering/claude-code-auto-mode) and [OpenAI auto-review](https://alignment.openai.com/auto-review) | Error rates are vendor-measured; read via summarizing tool. | Re-read the original posts for the exact numbers and test sets. |
| [AgentPatterns.ai steering page](https://agentpatterns.ai/patterns/agent-design/steering-running-agents/) and [Codex 0.159.0 summary](https://www.remio.ai/post/openai-codex-0-159-0-makes-mid-run-steering-the-main-event) | Secondary sources with no author; product behavior claims. | Verify against official Claude Code, Cursor, VS Code and Codex docs and release notes. |
| [LangChain HITL docs](https://docs.langchain.com/oss/python/langchain/human-in-the-loop) and [deepagents HITL docs](https://docs.langchain.com/oss/python/deepagents/human-in-the-loop) | Version requirements (for example langchain 1.3.3+) are as printed and may have moved. | Check against the current release. |
| [Findings of ACL 2026 clarification paper](https://aclanthology.org/2026.findings-acl.2028.pdf) and [ACL 2026 calibration paper](https://aclanthology.org/2026.acl-long.259.pdf) | Venue is from the Anthology PDFs; the second page was cut off before its last 14k characters. | Read the full second PDF. |
| Repositories: [OpenHands](https://github.com/OpenHands/OpenHands), [autogen](https://github.com/microsoft/autogen), [langgraph](https://github.com/langchain-ai/langgraph), [deepagents](https://github.com/langchain-ai/deepagents), [openai-agents-python](https://github.com/openai/openai-agents-python), [promptfoo](https://github.com/promptfoo/promptfoo), [SWE-agent](https://github.com/SWE-agent/SWE-agent), [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent), [failproofai](https://github.com/FailproofAI/failproofai), [harbor](https://github.com/harbor-framework/harbor), [inspect\_ai](https://github.com/UKGovernmentBEIS/inspect_ai) | Star counts are from 2026-12-09 and will drift; code and issues not read; promptfoo, SWE-agent, mini-swe-agent and inspect\_ai were described from search-result descriptions only; OpenHands README did not mention confirmation mode, which may exist in its docs. | Re-pull stars when citing; attach the repos and read the approval, guardrail and sandbox code. |

## Sources

All pages below were opened for this write-up; newest first. One older anchor (MAST, 2025) is included because 2026 work builds on its taxonomy.

| Date | Source | Type | Why it matters |
| --- | --- | --- | --- |
| 2026-11-26 | [Agent-as-a-Verifier: From Scores to Evidence](https://arxiv.org/abs/2611.34132v1) (Sun et al.) | arXiv | Claim-obligation-certificate protocol; auditable verdicts; catches reward hacking. Abstract gives no exact margins. |
| 2026-11-20 | [Exercised, Rarely Recovered: recovery in 50 harnesses](https://readsearch.ai/paper/arxiv/2611.27090v1) (Hapuarachchi) | arXiv, not peer reviewed | Field evidence: 19 of 128 reports show full recovery; no harness compensates external effects. |
| late 2026 | [SecondChance: Benchmarking Reliable Error Recovery](https://arxiv.org/html/2611.31586) (Dokme, Avsian, Heck) | arXiv | Best model recovers 16% unaided, 27% with a plan; correction is not recovery. |
| 2026-10-31 | [AgentCap: Capability-Based Runtime Authorization](https://arxiv.org/html/2611.00729) (Suresh, Gao) | arXiv, workshop | Signed, narrowing capability tokens; attack success to 0% on GPT-5.4; single runs only. |
| late 2026 | [Agents' Last Doubt (SURE-Act)](https://arxiv.org/pdf/2610.24194) (Liu et al.) | arXiv | Learned Ask/Search/Act/Commit controller; honest about rising critical errors. |
| 2026-10-01 | [VeriHarness: Scaling Agentic Verification](https://arxiv.org/html/2610.00972v1) (Zhang et al., Google) | arXiv | Tool-equipped same-model verifier, +6 points; consensus-hides-errors data; 26k rollouts released. |
| 2026 | [Verification as an Architectural Layer for LLM Agents](https://arxiv.org/html/2609.31937v2) (Afoud, Wu) | arXiv, workshop pilot | V-model gates, controller, named abstention; small 8B pilot (47 runs), confounded with loop guards. |
| 2026-09-07 | [Uncertainty Quantification for LLM Agents](https://arxiv.org/html/2609.07395v1) (Lin et al.) | arXiv survey | 120-paper taxonomy; TC-ECE; step calibration does not compose. |
| 2026-09-06 | [capmas: Capability-Based Delegation](https://arxiv.org/html/2609.06500) (Veski et al., EPFL/Swisscom) | arXiv | Macaroon attenuation for multi-agent delegation; 99.5% fewer unneeded privileges. |
| 2026-08-29 | [Safe to Resume? Rollback in Agent Execution](https://arxiv.org/abs/2608.29381v1) (Wu et al.) | arXiv, security | Five rollback failure modes; attacks on Cline, Hermes, LangGraph. |
| 2026-07-15 | [AI advice suppresses "I don't know"](https://arxiv.org/abs/2607.13562) (Marcoccia et al.) | arXiv, preregistered | 3,132 participants; human approvers lose abstention under AI advice. Reported via [Agent Wars](https://agent-wars.com/news/2026-07-21-human-in-the-loop-abstention-collapse). |
| 2026-07-06 | [LLM-as-a-Verifier](https://arxiv.org/html/2607.05391v1) (Kwok et al., Stanford/Berkeley/NVIDIA) | arXiv | Continuous logprob-based judging, repetition and criteria decomposition. |
| 2026-04-30 | [Auto-review in Codex](https://alignment.openai.com/auto-review) (OpenAI Alignment) | Lab blog | Separate reviewer at sandbox boundary; 200x fewer human stops; recall figures. |
| 2026-03-25 | [How we built Claude Code auto mode](https://anthropic.com/engineering/claude-code-auto-mode) (Anthropic) | Lab engineering blog | Tiered permissions, two-stage classifier, 3/20 denial escalation, honest error rates. |
| 2026-03-04 | [From Spark to Fire: Error Cascades](https://arxiv.org/html/2603.04474v1) (Xie et al.) | arXiv | Infection model of error spread; hub vs leaf; provenance plugin. |
| 2026-02-18 | [Towards a Science of AI Agent Reliability](https://arxiv.org/html/2602.16666v1) (Rabanser, Kapoor, Narayanan et al.) | arXiv | 12 reliability metrics; reliability lags accuracy across 14 models. |
| accessed 2026-12 | [LangChain human-in-the-loop middleware](https://docs.langchain.com/oss/python/langchain/human-in-the-loop) | Framework docs | Approve/edit/reject/respond, argument predicates, durable checkpointing. |
| 2025-10-26 (v3) | [Why Do Multi-Agent LLM Systems Fail? (MAST)](https://arxiv.org/html/2503.13657v3) (Cemri et al., Berkeley) | arXiv, NeurIPS 2025 | Baseline taxonomy; verification failures about 23.5% of failures. |

Caveats: several 2026 sources are workshop papers or preprints with small samples, noted per row. Figures are as reported by the authors and were read from the pages linked, in some cases from truncated page text.

**Sources added for the steering section** (all opened; newest first):

- 2026-10-09 (reviewed): [Steering Running Agents, AgentPatterns.ai](https://agentpatterns.ai/patterns/agent-design/steering-running-agents/), secondary pattern catalog, no author shown.
- 2026-09-29: [Codex 0.159.0 mid-run steering](https://www.remio.ai/post/openai-codex-0-159-0-makes-mid-run-steering-the-main-event), secondary release summary.
- 2026-08-04: [AgentGUI: Observing and Steering Long-Running AI Agents](https://arxiv.org/html/2607.26300v2) (Zhao et al., ETH Zurich), small user study.
- 2026 (undated page): [Revisable by Design: Streaming LLM Agent Execution](https://arxiv.org/html/2604.23283) (Zhai, Li, Wang), reversibility taxonomy and rollback-to-first-conflict.
- 2026-04-01: [When Users Change Their Mind: InterruptBench](https://arxiv.org/abs/2604.00892) (Zou et al.), full text read (second pass).
