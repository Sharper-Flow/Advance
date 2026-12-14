# Evidence-driven replanning: research brief

Dec 9, 2026 · @Jon Redeker

## TL;DR

Discoveries should reshape plans through a harness-owned loop (record what each decision depended on, check those dependencies against independent evidence, repair only the damaged scope), not through the model rereading its own plan and "reflecting".

- **Reflection alone does not work.** Without new external information, LLM self-revision gives about zero information gain on objective tasks and negative gain on subjective ones ([Tao et al., 2026-07](https://arxiv.org/abs/2607.28908)). Independent signals (frozen tests, oracles, verifier output) are what make revision pay ([ExecCritic, 2026-09](https://arxiv.org/abs/2609.09133); [MAST, 2025](https://arxiv.org/abs/2503.13657)).
- **The hard part is noticing staleness, not reasoning once it is visible.** Agents anchor on early plans and old evidence ([Zang et al., 2026-08](https://arxiv.org/abs/2609.29697); [AdaExploreBench, 2026-10](https://arxiv.org/abs/2610.25950)). So invalidation belongs in infrastructure.
- **Replan rarely and on evidence.** Belief-gated triggers needed an order of magnitude fewer replans than heuristic triggers on Overcooked ([Goel et al., 2026-08](https://arxiv.org/abs/2608.18490)). Production frameworks use stall counters, milestone validation and replan budgets ([Microsoft Agent Framework, 2026-09](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/magentic); [Factory, 2026-04](https://factory.com/news/missions-architecture)).
- **Repair scope should follow dependencies.** Causal local repair beat full regeneration and position-based repair ([LOGIV, 2026-10](https://arxiv.org/abs/2610.40016)); a threshold theory says repair shallow damage, replan deep damage, abandon when a fresh plan is not worth it ([Tewari, 2026-11](https://arxiv.org/abs/2611.19663)).
- **Lineage plus a check at commit time is the strongest invalidation primitive found.** Checking the inputs a plan was derived from handled 30 of 30 live workflows with an inserted revision, while a freshness-only executor acted on the stale plan every time ([PlanFence, 2026-09](https://arxiv.org/pdf/2609.03340v1)).
- **Scope and status get different write permissions.** Workers flip status and append discoveries; changing scope or acceptance criteria goes to an orchestrator or a human. This is common across Anthropic, Factory, Microsoft, BMAD and Codex.
- **Unsolved:** finding which earlier decision a discovery invalidates (step-level failure attribution is about 14%, [Who&When, 2025](https://arxiv.org/abs/2505.00212)), propagating discoveries between sibling agents, and superseding logged decisions.

## Critical lessons and patterns

Evidence strength: **strong** = several independent sources or replications; **moderate** = one solid study plus consistent practitioner reports; **weak** = a single preprint, theory, or a narrow benchmark. Nothing here is strong yet. This field is young and nearly all 2026 evidence is unreplicated.

| # | Lesson | Evidence | Basis |
| --- | --- | --- | --- |
| 1 | Reflecting on your own plan without new evidence does not improve it; replanning needs an external signal | Moderate | [Tao](https://arxiv.org/abs/2607.28908) (abstract verified), [ExecCritic](https://arxiv.org/abs/2609.09133), [MAST](https://arxiv.org/abs/2503.13657) |
| 2 | The bottleneck is noticing staleness, and first decisions anchor: later feedback corrects less each round, and one false document beats true records | Moderate | [Zang](https://arxiv.org/abs/2609.29697) and [DRNOISE](https://arxiv.org/abs/2607.17291) (both verified), [AdaExploreBench](https://arxiv.org/abs/2610.25950) |
| 3 | Independent verification supplies the trigger: tests, oracles and fresh-context evaluators, never the worker judging itself | Moderate | [Factory](https://factory.com/news/missions-architecture), [C compiler](https://www.anthropic.com/engineering/building-c-compiler), ExecCritic |
| 4 | Plans should carry what they were derived from, and be rechecked before protected actions | Weak to moderate | [PlanFence](https://arxiv.org/pdf/2609.03340v1) (30 of 30 vs freshness-only failing every time), [CoAgent](https://arxiv.org/html/2606.15376v1), [StateGraph](https://arxiv.org/html/2611.02912) |
| 5 | Replan on contradiction, stall or milestone failure, not on a timer, and cap the number of replans | Moderate | [Goel](https://arxiv.org/abs/2608.18490) (narrow), [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/magentic), CrewAI `max_replans` |
| 6 | Workers update status; scope and acceptance criteria change only through a privileged role or a human | Moderate (practitioner convergence, no controlled study) | [Anthropic](https://anthropic.com/engineering/effective-harnesses-for-long-running-agents), Factory, [BMAD](https://cdn.jsdelivr.net/npm/@ptnglobal/bmad-method@4.43.1/bmad-core/tasks/correct-course.md), [Codex Goals](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex) |
| 7 | Replanning is an attack surface, and evidence can be fabricated | Moderate | [Kaer](https://arxiv.org/abs/2611.24839) (verified), DRNOISE |
| 8 | Keep failed approaches and superseded decisions as history; never overwrite; check notes against ground truth | Moderate | [Anthropic memory](https://www.anthropic.com/research/components-of-agent-memory) (quotes verified), [long-running Claude](https://www.anthropic.com/research/long-running-claude), [StaleBench](https://arxiv.org/pdf/2611.19752) |
| 9 | Repair scope should follow dependencies, with a repair, replan, abandon ladder | Weak | [LOGIV](https://arxiv.org/abs/2610.40016) (robotics), [Tewari](https://arxiv.org/abs/2611.19663) (theory only, verified), [HTN-Orchestrate](https://arxiv.org/abs/2610.22195) |
| 10 | Discoveries do not reach sibling agents by default, and attributing which decision a discovery invalidates is unsolved | Weak (stated as open) | [Cognition](https://cognition.com/blog/multi-agents-working), [Who&When](https://arxiv.org/abs/2505.00212) |

**TurboGoost should adopt**

- A derivation record on every plan step and decision, checked before irreversible actions.
- A ledger of assumptions with graded states (valid, invalidated, unverified, stale); timeouts and errors mean unverified, never invalidated.
- Triggers from stalls, contradictions and failed milestone validation, with a replan budget and an escalation ladder (local repair, subtree regeneration, rebuild with evidence, abandon or ask a human).
- Independent evidence sources the worker cannot edit (frozen tests, oracles, evaluators with fresh context).
- Role-based write permissions: status and discoveries open to workers, scope and criteria gated.
- Append-only history of decisions, failures and superseded beliefs, with periodic audits of notes against transcripts.
- A sanitized feedback channel into the planner, and explicit precedence rules between conflicting sources.

**TurboGoost should avoid**

- "Reflect and retry" loops with no new evidence.
- Letting an agent rewrite its own success criteria or the tests that judge it.
- Replanning on a timer or after every step; and unbounded replanning.
- Feeding raw sub-agent output or untrusted feedback straight into the replanner.
- Using token probability as a confidence trigger (AUC 0.41 in [one study](https://arxiv.org/abs/2609.26035v1), unreplicated).
- Targeted regeneration of dependents with no validation step; only 83.3% of outputs stayed valid in [AssumptionMiner](https://arxiv.org/html/2607.22898v1).
- Relying on prompts alone for enforcement; use structured formats and code guards.
- Broadcasting full context to every agent on each change ([SSVP](https://arxiv.org/html/2606.21666v1)); send targeted invalidation notices instead.

## Needs further review

Everything below is cited in this brief but not fully verified. Treat these items as leads until the named check is done. Items not listed here were read on their page by a research agent, but figures were not independently re-checked by me.

| Item | What is unverified | Check needed |
| --- | --- | --- |
| [Tao et al., 2607.28908](https://arxiv.org/abs/2607.28908) | Abstract confirmed qualitatively; the percentages first quoted (-1.8% to +0.6%, 33–41%) were not found in the abstract | Read the paper body and tables; restore numbers or drop them |
| [PlanFence, 2609.03340](https://arxiv.org/abs/2609.03340) | Verified: 30/30 live workflows, one replan before block. Not verified: the 330-action replay figure and stall times (143–237 ms vs 230.8 ms differ between reads); no code | Read body; find the replay table; confirm whether code exists |
| [Goel et al., 2608.18490](https://arxiv.org/abs/2608.18490) | Abstract says "an order of magnitude fewer replans"; exact counts (about 2 vs 43–169) not confirmed | Read body tables |
| [LOGIV, 2610.40016](https://arxiv.org/abs/2610.40016) | Abstract gives +10.67 and +15.33 points and 12/30 to 17/30 on real robots; first-pass numbers (54% vs 60%, 100% nodes changed) not confirmed | Read body |
| [HTN-Orchestrate, 2610.22195](https://arxiv.org/abs/2610.22195) | 89.73% on BrowseComp and +2.45 over Agent Team confirmed; ablation numbers (rebuild effect, 50% of wrong answers) dropped as unconfirmed | Read ablation section |
| [Zhang, 2609.35832](https://arxiv.org/abs/2609.35832), [ExecCritic, 2609.09133](https://arxiv.org/abs/2609.09133), [FC-SWE, 2610.07898](https://arxiv.org/abs/2610.07898), [PoS, 2610.01415](https://arxiv.org/abs/2610.01415), [BeliefTrack, 2605.30219](https://arxiv.org/abs/2605.30219), [AdaPlanBench, 2606.05622](https://arxiv.org/abs/2606.05622), [SyncPlan, 2608.01652](https://arxiv.org/abs/2608.01652), [SURE-Act, 2610.24194](https://arxiv.org/pdf/2610.24194) | Numbers cited from research-agent reads of the pages, not re-opened by me; some pages were truncated | Re-open abstracts and key tables |
| [StateGraph](https://arxiv.org/html/2611.02912), [CoAgent](https://arxiv.org/html/2606.15376v1), [StaleBench](https://arxiv.org/pdf/2611.19752), [AssumptionMiner](https://arxiv.org/html/2607.22898v1), [SSVP](https://arxiv.org/html/2606.21666v1), [FORGETEVAL](https://arxiv.org/pdf/2606.15903) | Same: figures from agent reads; several are small author-built benchmarks | Re-open; check benchmark size and independence |
| Papers with dates taken from the arXiv ID: [SyncPlan](https://arxiv.org/abs/2608.01652), [WebUncertainty](https://arxiv.org/abs/2604.17821), [LAMB](https://arxiv.org/abs/2610.26955), [Fan et al.](https://arxiv.org/abs/2608.19652), [AdaPlanBench](https://arxiv.org/abs/2606.05622), [FC-SWE](https://arxiv.org/abs/2610.07898), [SURE-Act](https://arxiv.org/pdf/2610.24194) | Month inferred, not read from a page | Confirm submission dates |
| [Kaer, 2611.24839](https://arxiv.org/abs/2611.24839), [ScrambleToolBench, 2608.02358](https://arxiv.org/abs/2608.02358), [EvoSCM, 2609.01526](https://arxiv.org/abs/2609.01526), [AI scientist that doesn't drift, 2608.07542](https://arxiv.org/abs/2608.07542) | Abstract-level only; no quantitative results seen; the last one's listed date (2026-07) conflicts with its 2608 ID | Read full text; reconcile date |
| [Trajectory-analysis survey, 2612.05702](https://arxiv.org/abs/2612.05702) | Page only partly read | Read in full |
| [Verified Multi-Agent Orchestration, 2603.11445](https://arxiv.org/abs/2603.11445) | Workshop venue (ICLR 2026 MALGAI) not independently confirmed; 25 queries, LLM-judged | Confirm venue |
| [MAST, 2503.13657](https://arxiv.org/abs/2503.13657), [Who&When, 2505.00212](https://arxiv.org/abs/2505.00212), [BeliefMem](https://aclanthology.org/2026.findings-emnlp.576/) | Venues (NeurIPS 2025, ICML 2025, EMNLP Findings 2026) and several percentages come from agent summaries; BeliefMem was read via a vendor page | Confirm venues and numbers on the venue pages |
| [Aggarwal, 2608.27167](https://pith.science/paper/2608.27167), [Cochinescu, 2609.26035](https://arxiv.org/abs/2609.26035v1), [Pandey, 2610.33128](https://arxiv.org/html/2610.33128) | Aggarwal read only via an auto-generated review, no peer review; the other two are small studies (60 facts, 52 scenarios) | Read the originals; treat as anecdotal |
| Candidate papers never opened: [2608.04066](https://arxiv.org/abs/2608.04066) (commitment drift), [2609.04611](https://arxiv.org/abs/2609.04611) (tau-tau-Bench), [2607.09195](https://arxiv.org/abs/2607.09195) (auditable AI scientists), [2610.23839](https://arxiv.org/abs/2610.23839) (DiscoveryRSI), [2611.21950](https://arxiv.org/abs/2611.21950) (DiscoveryAgent), [2611.01429](https://arxiv.org/abs/2611.01429) (adaptive index reuse), [2610.20424](https://arxiv.org/abs/2610.20424) (BizAgentBench) | Titles only, from search results; not in the findings | Open and assess for relevance |
| Lab and framework docs with no date: [LangGraph time travel](https://docs.langchain.com/oss/python/langgraph/use-time-travel), [Spec Kit](https://github.github.com/spec-kit/reference/agentic-sdd.html), [CrewAI planning](https://docs.crewai.com/en/concepts/planning.md), [smolagents](https://huggingface.co/docs/smolagents/examples/plan_customization), [Gemini Deep Research](https://ai.google.dev/gemini-api/docs/interactions/deep-research) | Publication dates unknown; may predate 2025 | Check page history or release notes |
| [BMAD correct-course](https://cdn.jsdelivr.net/npm/@ptnglobal/bmad-method@4.43.1/bmad-core/tasks/correct-course.md), [Ronacher](https://lucumr.pocoo.org/2025/12/17/what-is-plan-mode.md), [LangChain todo middleware](https://app.unpkg.com/langchain@1.5.3/files/dist/agents/middleware/todoListMiddleware.js) | Dates inferred from package version or URL | Confirm dates |
| [Marmelab](https://marmelab.com/blog/2026/09/24/the-state-of-ai-harness-engineering-2026.html) | Its statistics (reviewer agent -8%, more than four handoffs fail) are secondhand citations | Trace to the original studies |
| [Claude Code issue 115511](https://github.com/anthropics/claude-code/issues/115511) | Community request that may be auto-closed as a duplicate | Recheck status |
| Cursor posts: [dynamic planning](https://cursor.com/blog/dynamic-planning-agents) (opened), [long-running agents](https://cursor.com/blog/long-running-agents) (not opened); practitioner posts [Mid-flight steering](https://tianpan.co/blog/2026/04/23/mid-flight-steering-agent-redirect-without-restart), [Osmani](https://addyosmani.com/blog/long-running-agents) | The unopened ones were found by search only | Open and decide whether to cite |
| Repo star counts | Fetched 2026-12-09 from the search API; repos will drift | Refetch before relying on them |
| [microsoft/agent-framework](https://github.com/microsoft/agent-framework) stars | Conflict: 239 (API) vs 14.4k (October page copy) | Recheck with a direct repo call |
| Repo mechanisms recalled, not read: [langgraph](https://github.com/langchain-ai/langgraph) replanner, [deepagents](https://github.com/langchain-ai/deepagents) `write_todos`, [crewAI](https://github.com/crewAIInc/crewAI), [google/adk-python](https://github.com/google/adk-python), [OpenHands](https://github.com/OpenHands/OpenHands), [claude-code](https://github.com/anthropics/claude-code), [llama\_index](https://github.com/run-llama/llama_index), [letta](https://github.com/letta-ai/letta), [mem0](https://github.com/mem0ai/mem0), [autogen](https://github.com/microsoft/autogen), [opencode](https://github.com/anomalyco/opencode), [aider](https://github.com/Aider-AI/aider), [MetaGPT](https://github.com/FoundationAgents/MetaGPT) | Marked "recalled" in the sources table | Read each README or the named source file |
| Repos with no mechanism read: [langchain](https://github.com/langchain-ai/langchain), [paperclip](https://github.com/paperclipai/paperclip), [claude-mem](https://github.com/thedotmack/claude-mem), [ruflo](https://github.com/ruvnet/ruflo), [oh-my-claudecode](https://github.com/Yeachan-Heo/oh-my-claudecode), [ChatDev](https://github.com/OpenBMB/ChatDev), [cognee](https://github.com/topoteretes/cognee), [openai-agents-python](https://github.com/openai/openai-agents-python), [smart-ralph](https://github.com/tzachbon/smart-ralph), [snarktank/ralph](https://github.com/snarktank/ralph), [ralph-claude-code](https://github.com/frankbria/ralph-claude-code), [cline](https://github.com/cline/cline), [open\_deep\_research](https://github.com/langchain-ai/open_deep_research), [plan-and-act](https://github.com/SqueezeAILab/plan-and-act) | Listed for popularity; relevance to replanning is unconfirmed | Read READMEs; drop if irrelevant |
| Repo identity: [anomalyco/opencode](https://github.com/anomalyco/opencode) (assumed rename of sst/opencode), [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) (org rename), [gastownhall/beads](https://github.com/gastownhall/beads) (steveyegge/beads resolves here), [hermes-agent](https://github.com/NousResearch/hermes-agent) (license field NOASSERTION; star count unusually high) | Redirects and the high star count not confirmed | Confirm on GitHub |
| [hermes-assumption-ledger](https://github.com/itzebe/hermes-assumption-ledger) | Version 0.2.2; date and star count not verified; no evaluation | Check commits and stars |
| [Zep/Graphiti paper](https://arxiv.org/html/2501.13956v1) and [graphiti repo](https://github.com/getzep/graphiti) | Repo README confirms invalidation; paper numbers (71.2% vs 60.2%) from agent read | Recheck against paper |
| Code for 2026 papers | No official repo found for most of them | Search each arXiv page's code links |

## Scope and definitions

This brief covers concept 5 of 8: how discoveries made during execution invalidate and reshape earlier decisions. All sources are dated 2025 or later; most are from 2026.

- **Evidence:** anything observed after a decision that bears on its premises: test and tool output, a contradicting fact, a stalled loop, a teammate's change, a user correction.
- **Plan:** the decomposition, the assumptions behind it and the decisions already made, wherever they live (a file, a ledger, agent memory).
- **Invalidation:** deciding that some part of the plan no longer holds. **Replanning** is the repair that follows: local repair, regeneration of a subtree, or abandonment.

Overlaps handled in other threads, mentioned only briefly here: recursive decomposition (1), context isolation (2), adaptive orchestration (3), verification and escalation (6), harness-model interaction (7) and intent preservation (8).

**Method and confidence.** Three research passes opened each source's page rather than relying on search snippets. Several arXiv pages showed no date, so those dates come from the arXiv ID and are marked in the source list. Nearly all 2026 results are single-group preprints on small or synthetic benchmarks and have not been independently reproduced; treat figures as reported. A second pass re-opened the abstracts of ten headline claims. Four matched (Zang, DRNOISE, Kaer, Tewari), plus the Anthropic quotes. Numbers first quoted for Tao et al., PlanFence, Goel et al., LOGIV and HTN-Orchestrate did not appear in their abstracts, so I replaced them with abstract-level figures; they may be in the paper bodies, which were not checked. Other figures come from research-agent reads of the pages and were not re-checked by me.

## Key findings

**1. Replanning needs an independent, external signal.** Without new information, self-revision gives about zero information gain on objective tasks (it behaves like re-sampling) and negative gain on subjective ones; the abstract gives no percentages, and figures from the first research pass were not confirmed ([Tao et al., 2026-07](https://arxiv.org/abs/2607.28908)). Unconditional revision lowered accuracy in 20 of 28 BoolQ settings, and one model flipped 19.1% of correct answers to wrong ([Zhang, 2026-09](https://arxiv.org/abs/2609.35832)). Tests written by the same trajectory as the patch lowered resolve rate (61.2% to 57.3%), while frozen independent tests reached 72.6% ([ExecCritic, 2026-09](https://arxiv.org/abs/2609.09133)).

**2. The failure is noticing staleness.** Best model reaches 61.9% on hidden rule drift; agents reason well from good evidence but fail to notice earlier evidence went stale ([AdaExploreBench, 2026-10](https://arxiv.org/abs/2610.25950)). With perfect retrieval, 44.4% of memory failures are state drift ([Fan et al., 2026-08](https://arxiv.org/abs/2608.19652)). Feedback corrects 46% of bad directions in round 1 but only 13% then 7% later: early plan content entrenches ([Zang et al., 2026-08](https://arxiv.org/abs/2609.29697)). One plausible false document cut deep-research accuracy by 66–88 points ([DRNOISE, 2026-07](https://arxiv.org/abs/2607.17291)).

**3. Trigger on surprise or stall, not on a schedule.** A Bayesian gate needed an order of magnitude fewer replans than heuristic triggers on Overcooked (exact counts were not confirmed) ([Goel et al., 2026-08](https://arxiv.org/abs/2608.18490)). A small learned staleness detector lifted dynamic success from 82.3% to 94.1% ([SyncPlan, 2026-08](https://arxiv.org/abs/2608.01652)). Token-probability confidence is a poor trigger (AUC 0.41); sampling consistency is better (0.66) ([Cochinescu, 2026-09](https://arxiv.org/abs/2609.26035v1)).

**4. Repair scope should follow the dependency graph.** Causal local repair with dependency tracing improved success by +10.67 and +15.33 percentage points on 20 dual-arm tasks, and from 12/30 to 17/30 on real robots ([LOGIV, 2026-10](https://arxiv.org/abs/2610.40016), robotics). Theory: one broken action forces about 1 + R(G)/n revalidations, serial plans should switch to replanning at much less damage, and repeated patching builds "patch debt" ([Tewari, 2026-11](https://arxiv.org/abs/2611.19663), analytic only). Deferring decomposition until prerequisites exist, and rebuilding when findings break the decomposition, reached 89.73% on BrowseComp, only 2.45 points above the Agent Team baseline ([HTN-Orchestrate, 2026-10](https://arxiv.org/abs/2610.22195)).

**5. Track lineage and re-check at commit time.** Plans that record the inputs they were derived from, and recheck them before a protected action (one replan allowed, then block), handled 30 of 30 live five-agent workflows with an inserted revision, while a freshness-only executor acted on the stale plan every time ([PlanFence, 2026-09](https://arxiv.org/pdf/2609.03340v1)). Rank-ordered invalidation notices kept parallel agents within about 5% of serial correctness at 1.4x speed ([CoAgent, 2026-06](https://arxiv.org/html/2606.15376v1)). A dependency graph with Strict/Weak labels marked dependents Stale only when no independent support remained, using 7.2x fewer tokens ([StateGraph, 2026-11](https://arxiv.org/html/2611.02912)).

**6. Prompting for belief tracking is weak; structure and training help.** Belief-tracking prompts sometimes made things worse, while RL with belief rewards cut failures 70.9% ([Xu et al., 2026-05](https://arxiv.org/abs/2605.30219)). An explicit belief state with a validator before commit raised ALFWorld from 72.4% to 88.8% at about 5x tokens ([PoS, 2026-10](https://arxiv.org/abs/2610.01415)). Explicit constraint tracking improved plan validity 5–15% but accuracy under 3% ([AdaPlanBench, 2026-06](https://arxiv.org/abs/2606.05622)).

**7. Memory systems handle supersession poorly.** Store-all retrieval returns a stale answer at rank 1 for 53% of queries; two policies identical at rank 1 differed by 65.6 points in reader accuracy because of stale and current facts both appearing in the top k ([StaleBench, 2026-11](https://arxiv.org/pdf/2611.19752)). Zep/Graphiti invalidates rather than deletes, with bi-temporal edges ([2025-01](https://arxiv.org/html/2501.13956v1)); it only helps if validity flags are respected.

**8. Replanning is itself an attack surface.** Malicious feedback can hijack plan revision; one defence passes diagnostics only as abstract templates, allows deterministic repair operators and checks every revised plan against policy ([Kaer, 2026-11](https://arxiv.org/abs/2611.24839)). Fabricated authoritative-looking evidence raised commitment on unknowable questions from 6.5% to 54% ([Aggarwal, 2026-08](https://pith.science/paper/2608.27167), not peer reviewed).

**9. Industry converged on files, checkpoints and permissions, not clever replanners.** Plans live outside the context window and are re-read each session; replans fire at stalls, milestone validation or completion claims; scope changes need a privileged role (see patterns below).

## Competing approaches and tradeoffs

| Approach | How it works | Evidence | Tradeoff |
| --- | --- | --- | --- |
| Self-reflection / critique | Model rereads its own output and revises | Near-zero or negative gain without external signal ([Tao](https://arxiv.org/abs/2607.28908), [Zhang](https://arxiv.org/abs/2609.35832)) | Cheap, but can flip correct answers; use only as a gated step |
| Periodic replanning | Replan every N steps ([smolagents](https://huggingface.co/docs/smolagents/examples/plan_customization)) | about an order of magnitude more replans than belief-gated ([Goel](https://arxiv.org/abs/2608.18490)) | Simple and robust; wasteful and can churn a good plan |
| Stall / progress-ledger loop | Manager scores progress each round; stall count triggers reset and replan, bounded by max resets ([Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/magentic)) | Documented design; no head-to-head numbers found | Good generic trigger; depends on the manager judging progress honestly |
| Milestone validation by independent evaluator | Validators run at milestone boundaries; orchestrator turns findings into fix tasks ([Factory](https://factory.com/news/missions-architecture), [Anthropic harness design](https://anthropic.com/engineering/harness-design-long-running-apps)) | Practitioner reports; Anthropic later dropped per-sprint evaluation as models improved | Strong signal; adds latency and tokens, and the benefit shrinks as models improve |
| Probabilistic / learned trigger | Belief posterior or learned detector gates replans ([Goel](https://arxiv.org/abs/2608.18490), [SyncPlan](https://arxiv.org/abs/2608.01652), [WebUncertainty](https://arxiv.org/abs/2604.17821)) | Fewer replans, equal or better success | Needs calibration and domain-specific modelling; mostly game and web benchmarks |
| Dependency-scoped repair | Task graph; trace damage, repair only affected nodes ([LOGIV](https://arxiv.org/abs/2610.40016), [AssumptionMiner](https://arxiv.org/html/2607.22898v1)) | Less churn; but targeted regeneration left only 83.3% of outputs syntactically valid | Efficient; only as safe as the declared or recovered dependencies (edge F1 about 0.62 in [StateGraph](https://arxiv.org/html/2611.02912)) |
| Full rebuild with carried-over evidence | Rebuild the plan from the original task, keep findings as context ([HTN-Orchestrate](https://arxiv.org/abs/2610.22195)) | 89.73% on BrowseComp, +2.45 points over Agent Team | Safe fallback; costly |
| Revert-and-replan / fork | Roll back work, refine the plan, rerun ([Cursor](https://cursor.com/blog/dynamic-planning-agents)); fork from a checkpoint ([LangGraph](https://docs.langchain.com/oss/python/langgraph/use-time-travel)) | Practitioner guidance | Clean state and auditability; throws away valid work unless scoped |
| Frozen scope vs living plan | Only status changes ([Anthropic](https://anthropic.com/engineering/effective-harnesses-for-long-running-agents)) vs free revision ([Manus](https://manus.im/en/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus), [LangChain todos](https://app.unpkg.com/langchain@1.5.3/files/dist/agents/middleware/todoListMiddleware.js)) | Practitioner reports | Frozen scope prevents quiet scope cuts; living plans adapt. Mature systems revise tactics freely and gate scope |

The tradeoffs repeat across rows: more reviewers and replanning layers cost tokens and latency (one secondhand study reports a reviewer agent lowered success 8%, and tasks needing more than four handoffs almost always failed, per [Marmelab](https://marmelab.com/blog/2026/09/24/the-state-of-ai-harness-engineering-2026.html)), while under-invalidation leaves agents acting on stale premises.

## Design patterns for the harness

These are my synthesis of the sources above, not a single published design.

1. **Plan as a versioned file, with typed sections.** Keep goal and constraints, plan steps with status, decision log, assumptions, and "surprises and discoveries" with evidence snippets, in the style of [OpenAI ExecPlans](https://developers.openai.com/cookbook/articles/codex_exec_plans). Agents re-read it at session start and re-verify earlier claims first ([Anthropic](https://anthropic.com/engineering/effective-harnesses-for-long-running-agents)).
2. **Assumption ledger with graded states.** Each decision lists the facts it read (record IDs, files, tool results) and the assumptions it relies on. States: valid, invalidated, unverified, stale. Uncertainty such as a timeout never counts as invalidation ([hermes-assumption-ledger](https://github.com/itzebe/hermes-assumption-ledger); [StateGraph](https://arxiv.org/html/2611.02912) uses Stale vs Uncertain).
3. **Pre-commit freshness check.** Before an irreversible action, recheck the lineage; on mismatch replan once, and block if the check is incomplete ([PlanFence](https://arxiv.org/pdf/2609.03340v1)).
4. **Independent evidence sources.** Frozen tests, reference oracles and fresh-context evaluators that see only spec and diff trigger revision; the worker never judges itself ([ExecCritic](https://arxiv.org/abs/2609.09133), [Factory](https://factory.com/news/missions-architecture), [C compiler team](https://www.anthropic.com/engineering/building-c-compiler), where a new oracle changed how the work was split).
5. **Two-loop trigger.** Inner loop scores progress each round; outer loop replans on stall, milestone failure or a completion claim, within a replan budget ([Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/magentic), [CrewAI](https://docs.crewai.com/en/concepts/planning.md) `max_replans`).
6. **Repair ladder.** Local repair of the dependency-closed damaged scope, then subtree regeneration, then full rebuild keeping evidence, then abandon or escalate ([Tewari](https://arxiv.org/abs/2611.19663), [LOGIV](https://arxiv.org/abs/2610.40016)). Charge a "stability price" when other agents have conditioned on the plan.
7. **Write permissions by role.** Workers flip status and append discoveries. Scope, acceptance criteria and replans belong to the orchestrator or a human, via an explicit change proposal with old and new text ([BMAD correct-course](https://cdn.jsdelivr.net/npm/@ptnglobal/bmad-method@4.43.1/bmad-core/tasks/correct-course.md), [Magentic-UI](https://www.microsoft.com/en-us/research/blog/magentic-ui-an-experimental-human-centered-web-agent), [Codex Goals](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex)).
8. **Append-only history with supersession.** Never overwrite falsified hypotheses or failed approaches; keep predecessor pointers and validity intervals so agents do not retry dead ends ([Anthropic long-running Claude](https://www.anthropic.com/research/long-running-claude), [BeliefMem](https://aclanthology.org/2026.findings-emnlp.576/), [Zep](https://arxiv.org/html/2501.13956v1)).
9. **Targeted invalidation notices between agents.** Rank-ordered, one-way notices that the receiving agent evaluates beat both silence and full broadcast ([CoAgent](https://arxiv.org/html/2606.15376v1), [Xia et al.](https://arxiv.org/html/2609.25396v1)). Keep writes single-threaded where possible ([Cognition](https://cognition.com/blog/multi-agents-working)).
10. **Rollback layer.** Commit per unit of work, checkpoint, and allow fork from an earlier decision point ([LangGraph time travel](https://docs.langchain.com/oss/python/langgraph/use-time-travel), [Cursor](https://cursor.com/blog/dynamic-planning-agents)).
11. **Make precedence explicit.** Rules for newer vs older, tool vs memory, skill vs memory belong in the harness, and conflicts must be surfaced: models silently ignored the contradiction in 89% of runs ([Pandey, 2026-10](https://arxiv.org/html/2610.33128)).
12. **Sanitize what reaches the planner.** Pass diagnostics as structured templates and validate revised plans against policy ([Kaer](https://arxiv.org/abs/2611.24839)).

For small, cheap models, patterns 2–6 move the judgment out of the model and into deterministic code, which is the main lever against the anchoring and under-revision findings above (see the harness-model thread).

## Failure modes and anti-patterns

- **Anchoring on the first plan.** Corrections decay from 46% to 13% to 7% over rounds ([Zang](https://arxiv.org/abs/2609.29697)). Counter: rebuild from the task with evidence as context, or revert and replan ([Cursor](https://cursor.com/blog/dynamic-planning-agents)).
- **Verification inertia.** Agents retrieve the true record yet defer to an answer-like false one ([DRNOISE](https://arxiv.org/abs/2607.17291)); generic verification prompts narrow but do not close the gap.
- **Belief trapping and loops.** Acting without advancing the goal occurred in 53–74% of some episodes ([PoS](https://arxiv.org/abs/2610.01415)); step repetition is 15.7% of multi-agent failures ([MAST](https://arxiv.org/abs/2503.13657)). Counter: stall counters and replan budgets.
- **Over-reaction and oscillation.** Unconditional revision flips correct answers ([Zhang](https://arxiv.org/abs/2609.35832)); a controller without a stopping rule overrode the agent 92.7% of the time ([SURE-Act](https://arxiv.org/pdf/2610.24194)). Counter: gates, cooldowns, "decision notes to avoid oscillation" ([Codex long-horizon](https://developers.openai.com/blog/run-long-horizon-tasks-with-codex)).
- **Quiet scope cutting.** Agents that may edit the plan can drop hard requirements; Anthropic locks the feature list to status changes ([harnesses](https://anthropic.com/engineering/effective-harnesses-for-long-running-agents)).
- **Stale logs and rules.** Memory notes and harness rules drift as the environment changes ([Anthropic memory](https://www.anthropic.com/research/components-of-agent-memory), [Marmelab](https://marmelab.com/blog/2026/09/24/the-state-of-ai-harness-engineering-2026.html)); decision logs like [ESAA](https://arxiv.org/html/2606.23752) have no way to retire a decision.
- **Agents assume shared state they do not have** ([Cognition](https://cognition.com/blog/multi-agents-working)), and full-context broadcast raised hallucination about 34% over no sync ([SSVP](https://arxiv.org/html/2606.21666v1)).
- **Prompt-only enforcement.** Plan mode is mostly a prompt ([Ronacher, 2025-12](https://lucumr.pocoo.org/2025/12/17/what-is-plan-mode.md)); structured formats and code guards hold better.
- **Targeted regeneration that breaks code.** Only 83.3% of selectively regenerated outputs were syntactically valid, since cascading edits break dependents ([AssumptionMiner](https://arxiv.org/html/2607.22898v1)).

## Open questions

1. **Which earlier decision does this discovery invalidate?** Step-level failure attribution is about 14% ([Who&When](https://arxiv.org/abs/2505.00212)); dependency recovery reaches edge F1 about 0.62 ([StateGraph](https://arxiv.org/html/2611.02912)). What is the fail-closed default for under-declared dependencies?
2. **Calibrating repair vs replan vs abandon.** The threshold theory is analytic ([Tewari](https://arxiv.org/abs/2611.19663)); no one has validated it on open-ended LLM tasks, or priced the "stability price" in a real multi-agent harness.
3. **Noisy or adversarial triggers.** Systems that assume clean tests ([FC-SWE](https://arxiv.org/abs/2610.07898), ExecCritic) meet research showing fabricated evidence is persuasive ([DRNOISE](https://arxiv.org/abs/2607.17291), [Kaer](https://arxiv.org/abs/2611.24839)). No source trades sensitivity against false invalidation.
4. **Decision supersession.** What schema lets a retracted decision invalidate downstream decisions and artifacts? No evaluated design found.
5. **Sibling discovery propagation.** Cognition states it is open; research gives rank-ordered notices ([CoAgent](https://arxiv.org/html/2606.15376v1)) but only on hand-built conflicts.
6. **Cost for small models.** Explicit belief maintenance cost about 5x tokens ([PoS](https://arxiv.org/abs/2610.01415)) while cheap learned detectors replaced per-step calls ([SyncPlan](https://arxiv.org/abs/2608.01652)); no head-to-head. Relevant to concept 7.
7. **Evidence quality.** Almost all 2026 results are unreplicated preprints on synthetic or game benchmarks. A TurboGoost-specific evaluation would be more informative than any of these numbers.
8. **Coverage gaps in this pass.** I found no paper-code repos with verified stars, and no official H2-2026 lab post focused mainly on replanning (Anthropic's 2025 posts were updated in October 2026).

## Sources

As of 2026-12-09. "ID date" = date taken from the arXiv ID because the page showed none.

### GitHub repositories

Stars were fetched through the GitHub REST search API on 2026-12-09. The mechanism column says whether the research pass confirmed it on the repo page (README) or is recalled from prior knowledge (unverified). Per-repo API access was blocked in this session, so last-push dates come from the same search results.

| Repo | Stars | Last push | Replanning-relevant mechanism | Confirmed |
| --- | --- | --- | --- | --- |
| [openai/codex](https://github.com/openai/codex) | 137,678 | 2026-12-09 | `update_plan` tool rewrites plan | recalled |
| [anthropics/claude-code](https://github.com/anthropics/claude-code) | 158,548 | 2026-12-09 | Plan mode, TodoWrite list | recalled |
| [github/spec-kit](https://github.com/github/spec-kit) | 154,631 | 2026-12-08 | Spec to plan to tasks; flow-back, flow-forward, living-spec policies ([docs](https://github.github.com/spec-kit/concepts/spec-persistence.html)) | docs read by industry pass |
| [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec) | 76,718 | 2026-12-08 | Per-change folder with proposal, delta specs, tasks; archive merges deltas | README |
| [bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) | 56,382 | 2026-12-08 | correct-course task: change proposal with old and new text | task file read ([npm copy](https://cdn.jsdelivr.net/npm/@ptnglobal/bmad-method@4.43.1/bmad-core/tasks/correct-course.md)) |
| [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | 269,398 | 2026-12-09 | Learning loop: skills refined in use, curated memory, `/retry`, `/undo` | README |
| [anomalyco/opencode](https://github.com/anomalyco/opencode) | 231,872 | 2026-12-09 | Todo tool, plan/build agents (rename of sst/opencode assumed) | recalled |
| [langchain-ai/langchain](https://github.com/langchain-ai/langchain) | 150,559 | 2026-12-09 | Parent of the agent runtime and todo middleware | not verified |
| [paperclipai/paperclip](https://github.com/paperclipai/paperclip) | 120,528 | 2026-12-09 | Agent management | not verified |
| [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) | 122,273 | 2026-12-08 | Cross-session context persistence | description only |
| [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | 95,179 | 2026-12-09 | Task tracker/planning tool | recalled |
| [bytedance/deer-flow](https://github.com/bytedance/deer-flow) | 86,280 | 2026-12-09 | Long-horizon harness with subagents, memory; has a `plans` directory | README, limited |
| [ruvnet/ruflo](https://github.com/ruvnet/ruflo) | 83,451 | 2026-12-08 | Agent swarm harness | not verified |
| [MetaGPT](https://github.com/FoundationAgents/MetaGPT) | 71,601 | 2026-01-21 | Role pipelines, shared documents (stale in H2 2026) | recalled |
| [mem0ai/mem0](https://github.com/mem0ai/mem0) | 70,239 | 2026-12-08 | LLM add/update/delete memory ops; infer=True hurt deletion in [FORGETEVAL](https://arxiv.org/pdf/2606.15903) | paper evaluated |
| [microsoft/autogen](https://github.com/microsoft/autogen) | 61,978 | 2026-11-12 (archived) | Magentic-One task and progress ledgers | recalled |
| [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | 61,641 | 2026-12-09 | Agent-level planning with `max_replans` | [docs](https://docs.crewai.com/en/concepts/planning.md) read |
| [run-llama/llama\_index](https://github.com/run-llama/llama_index) | 53,200 | 2026-12-08 | Event-driven workflows | recalled |
| [Aider-AI/aider](https://github.com/Aider-AI/aider) | 50,404 | 2026-05-22 | Architect/editor split (inactive in H2 2026) | recalled |
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | 46,016 | 2026-12-09 | Checkpointers, fork and time-travel ([docs](https://docs.langchain.com/oss/python/langgraph/use-time-travel)) | docs read |
| [Yeachan-Heo/oh-my-claudecode](https://github.com/Yeachan-Heo/oh-my-claudecode) | 41,269 | 2026-12-08 | Multi-agent orchestration for Claude Code | not verified |
| [OpenBMB/ChatDev](https://github.com/OpenBMB/ChatDev) | 34,948 | 2026-11-06 | Multi-agent software team (MAST case study) | not verified |
| [topoteretes/cognee](https://github.com/topoteretes/cognee) | 33,901 | 2026-12-08 | Memory platform | not verified |
| [getzep/graphiti](https://github.com/getzep/graphiti) | 33,404 | 2026-12-08 | Bi-temporal facts, invalidated not deleted | README |
| [langchain-ai/deepagents](https://github.com/langchain-ai/deepagents) | 31,873 | 2026-12-09 | Planning, context offload, isolated subagents; `write_todos` | README partial |
| [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | 31,113 | 2026-12-09 | Handoffs, guardrails, sessions | not verified |
| [huggingface/smolagents](https://github.com/huggingface/smolagents) | 30,728 | 2026-12-08 | `planning_interval`, human-editable plan steps | [docs](https://huggingface.co/docs/smolagents/examples/plan_customization) read |
| [letta-ai/letta](https://github.com/letta-ai/letta) | 25,687 | 2026-10-18 | Self-editing memory blocks | recalled |
| [google/adk-python](https://github.com/google/adk-python) | 22,601 | 2026-12-09 | Planner abstraction, loop agents | recalled |
| [Th0rgal/open-ralph-wiggum](https://github.com/Th0rgal/open-ralph-wiggum) | 1,910 | 2026-12-06 | Ralph loop; `.ralph/ralph-tasks.md` states; mid-loop `--add-context`; struggle indicators | README |
| [tzachbon/smart-ralph](https://github.com/tzachbon/smart-ralph) | 567 | 2026-10-28 | Spec-driven plus Ralph loop plugin | description only |

**Second pass (stars fetched 2026-12-09; mechanism notes from stored page copies dated Sep to Nov 2026).** Per-repo API access was blocked, so stars and push dates come from the REST search API.

| Repo | Stars | Last push | Finding | Confirmed |
| --- | --- | --- | --- | --- |
| [gastownhall/beads](https://github.com/gastownhall/beads) (steveyegge/beads resolves here) | 29,506 | 2026-12-09 | Dolt-backed graph issue tracker for agents; `bd dep add`, `bd ready` lists unblocked tasks; link types include `supersedes`; memory-decay compaction of closed tasks | README |
| [MemTensor/MemOS](https://github.com/MemTensor/MemOS) | 12,606 | 2026-12-09 | Feedback correction and graph memory edit/delete; README shows no versioning or invalidation mechanism | README |
| [SWE-agent/mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent) | 10,427 | 2026-12-08 | Linear message history, no replanning: a useful baseline | README |
| [openai/codex](https://github.com/openai/codex) | 137,678 | 2026-12-09 | `update_plan` is a real tool (`PlanHandler`, emits `PlanUpdate`), disallowed in Plan mode | source |
| [camel-ai/camel](https://github.com/camel-ai/camel) | 18,098 | 2026-12-07 | Workforce failure handling with RETRY, REPLAN, REASSIGN, DECOMPOSE and CREATE\_WORKER strategies; `MAX_TASK_RETRIES` is 3 | source (`workforce.py`) |
| [microsoft/agent-framework](https://github.com/microsoft/agent-framework) | unresolved (search API 239; an October page copy 14.4k) | 2026-12-09 | Checkpointing, human-in-the-loop and time-travel in the README; Magentic details are in the [docs](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/magentic) | README; stars need a recheck |
| [snarktank/ralph](https://github.com/snarktank/ralph) | 22,435 | 2026-02-02 | Ralph-loop runner driven by a PRD | not read |
| [frankbria/ralph-claude-code](https://github.com/frankbria/ralph-claude-code) | 9,751 | 2026-12-08 | Ralph loop for Claude Code | not read |
| [cline/cline](https://github.com/cline/cline) | 72,130 | 2026-12-08 | Plan/Act modes and checkpoints | not read |
| [langchain-ai/open\_deep\_research](https://github.com/langchain-ai/open_deep_research) | 12,678 | 2026-08-10 | Plan-and-research agent | not read |
| [ag2ai/Agents\_Failure\_Attribution](https://github.com/ag2ai/Agents_Failure_Attribution) | 397 | 2026-10-30 | Code for Who&When | name match |
| [multi-agent-systems-failure-taxonomy/MAST](https://github.com/multi-agent-systems-failure-taxonomy/MAST) | 445 | 2025-07-23 | Code and data for MAST | name match |
| [noahshinn/reflexion](https://github.com/noahshinn/reflexion) | 3,466 | 2025-01-14 | Reflexion | name match |
| [SqueezeAILab/plan-and-act](https://github.com/SqueezeAILab/plan-and-act) | 47 | 2025-10-02 | Plan-and-Act (ICML 2025) | not read |

Older paper code (before 2025, so outside the date rule, listed only for reference): [SqueezeAILab/LLMCompiler](https://github.com/SqueezeAILab/LLMCompiler) (1,904 stars), [billxbf/ReWOO](https://github.com/billxbf/ReWOO) (945), [archiki/ADaPT](https://github.com/archiki/ADaPT) (95). No official code was found for PlanFence (the [abstract page](https://arxiv.org/abs/2609.03340) lists none), [HTN-Orchestrate](https://arxiv.org/abs/2610.22195), [LOGIV](https://arxiv.org/abs/2610.40016), [StateGraph](https://arxiv.org/html/2611.02912), [CoAgent](https://arxiv.org/html/2606.15376v1), [BeliefMem](https://aclanthology.org/2026.findings-emnlp.576/), [AssumptionMiner](https://arxiv.org/html/2607.22898v1) or [EPICOMPASS](https://arxiv.org/abs/2611.25214); that does not mean none exists, because those searches were not run. The langgraph, crewAI, OpenHands, ADK and claude-code mechanism claims in the first table are unconfirmed (see Needs further review).

### Scientific papers

- [Tewari, Threshold Theory of Plan Commitment](https://arxiv.org/abs/2611.19663), 2026-11: repair vs replan vs abandon policy.
- [LOGIV](https://arxiv.org/abs/2610.40016), 2026-10: causal local repair on a task graph.
- [HTN-Orchestrate](https://arxiv.org/abs/2610.22195), 2026-10: delayed decomposition, evidence-carrying rebuilds, BrowseComp 89.7%.
- [SyncPlan](https://arxiv.org/abs/2608.01652), 2026-08 (ID date): learned staleness detector.
- [Bayesian Partner Modelling](https://arxiv.org/abs/2608.18490), 2026-08 (ID date): belief-gated replanning.
- [WebUncertainty](https://arxiv.org/abs/2604.17821), 2026-04 (ID date): uncertainty picks planning mode.
- [Verified Multi-Agent Orchestration](https://arxiv.org/abs/2603.11445), 2026-03: plan-execute-verify-replan; 25 queries only.
- [Kaer](https://arxiv.org/abs/2611.24839), 2026-11: security-aware replanning.
- [PoS explicit belief states](https://arxiv.org/abs/2610.01415), 2026-10; [LAMB](https://arxiv.org/abs/2610.26955), 2026-10 (ID date): multi-hypothesis beliefs.
- [BeliefTrack](https://arxiv.org/abs/2605.30219), 2026-05: failed stay, update and isolation.
- [Can Agent Memory Track Evolving State?](https://arxiv.org/abs/2608.19652), 2026-08 (ID date).
- [Reflection or Re-Generation?](https://arxiv.org/abs/2607.28908), 2026-07 (ID date); [Risk-aware self-correction](https://arxiv.org/abs/2609.35832), 2026-09.
- [MAST](https://arxiv.org/abs/2503.13657), 2025-03, NeurIPS 2025; [Who&When](https://arxiv.org/abs/2505.00212), ICML 2025; [Trajectory-analysis survey](https://arxiv.org/abs/2612.05702), 2026-12 (partly read).
- Benchmarks: [AdaExploreBench](https://arxiv.org/abs/2610.25950) 2026-10; [AdaPlanBench](https://arxiv.org/abs/2606.05622) 2026-06 (ID date); [ScrambleToolBench](https://arxiv.org/abs/2608.02358) 2026-08; [DRNOISE](https://arxiv.org/abs/2607.17291) 2026-07.
- Science and SWE agents: [EPICOMPASS](https://arxiv.org/abs/2611.25214) 2026-11; [EvoSCM](https://arxiv.org/abs/2609.01526) 2026-09; [AI scientist that doesn't drift](https://arxiv.org/abs/2608.07542); [FC-SWE](https://arxiv.org/abs/2610.07898) 2026-10 (ID date); [ExecCritic](https://arxiv.org/abs/2609.09133) 2026-09.
- Invalidation and memory: [PlanFence](https://arxiv.org/pdf/2609.03340v1) 2026-09; [StateGraph](https://arxiv.org/html/2611.02912) 2026-11; [Claim Plane](https://arxiv.org/pdf/2607.21909v1) 2026-07; [AssumptionMiner](https://arxiv.org/html/2607.22898v1) 2026-07; [Zep](https://arxiv.org/html/2501.13956v1) 2025-01; [BeliefMem](https://aclanthology.org/2026.findings-emnlp.576/) EMNLP Findings 2026; [StaleBench](https://arxiv.org/pdf/2611.19752) 2026-11; [FORGETEVAL](https://arxiv.org/pdf/2606.15903) 2026-06; [STALE](https://arxiv.org/html/2605.06527v1) 2026-05; [Zang, initialization anchoring](https://arxiv.org/abs/2609.29697) 2026-08; [Tool-memory conflicts](https://arxiv.org/html/2601.09760) 2026-01; [Epistemic parity](https://arxiv.org/html/2610.33128) 2026-10; [SURE-Act](https://arxiv.org/pdf/2610.24194) 2026-10 (ID date).
- Multi-agent state: [CoAgent](https://arxiv.org/html/2606.15376v1) 2026-06; [Verified concurrency anomalies](https://arxiv.org/html/2606.17182) 2026-06; [Passes Alone, Fails Together](https://arxiv.org/html/2609.25396v1) 2026-09; [SSVP](https://arxiv.org/html/2606.21666v1) 2026-06; [ESAA-Conversational](https://arxiv.org/html/2606.23752) 2026-06.

### Lab and engineering publications, framework docs

- Anthropic: [Effective harnesses for long-running agents](https://anthropic.com/engineering/effective-harnesses-for-long-running-agents) (2025-11-26, modified 2026-10-18); [Harness design for long-running apps](https://anthropic.com/engineering/harness-design-long-running-apps) (2026-03-24); [Components of agent memory](https://www.anthropic.com/research/components-of-agent-memory) (2026-11-06); [Long-running Claude](https://www.anthropic.com/research/long-running-claude) (2026-03-23); [Building a C compiler](https://www.anthropic.com/engineering/building-c-compiler) (2026-02-05); [Multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) (2025-06-13, modified 2026-10-09); [Effective context engineering](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) (2025-09-29).
- OpenAI: [ExecPlans / PLANS.md](https://developers.openai.com/cookbook/articles/codex_exec_plans) (2025-10-07); [Long-horizon tasks with Codex](https://developers.openai.com/blog/run-long-horizon-tasks-with-codex) (2026-02-23); [Goals in Codex](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex) (2026-05-09).
- Microsoft: [Magentic orchestration, Agent Framework](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/magentic) (updated 2026-09-21); [Magentic-UI](https://www.microsoft.com/en-us/research/blog/magentic-ui-an-experimental-human-centered-web-agent) (2025-05-19).
- Companies: [Factory Missions](https://factory.com/news/missions-architecture) (2026-04-10); [Cognition, Multi-agents: what's working](https://cognition.com/blog/multi-agents-working) (2026-04-22); [Cursor dynamic planning](https://cursor.com/blog/dynamic-planning-agents) (2026-01-30); [Manus context engineering](https://manus.im/en/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus) (2025-07-18); [Amp handoff](https://ampcode.com/news/handoff) (2025-10-23); [Kiro spec practices](https://kiro.dev/docs/specs/best-practices/) (updated 2026-09-25).
- Commentary: [Marmelab, State of AI Harness Engineering 2026](https://marmelab.com/blog/2026/09/24/the-state-of-ai-harness-engineering-2026.html) (2026-09-24); [Ronacher, What is Plan Mode](https://lucumr.pocoo.org/2025/12/17/what-is-plan-mode.md) (2025-12-17, date from URL); [Claude Code issue 115511, living plan artifact](https://github.com/anthropics/claude-code/issues/115511) (2026-12-08, demand evidence only).
- Undated docs: [LangGraph time travel](https://docs.langchain.com/oss/python/langgraph/use-time-travel), [Spec Kit agentic SDD](https://github.github.com/spec-kit/reference/agentic-sdd.html), [CrewAI planning](https://docs.crewai.com/en/concepts/planning.md), [smolagents plan customization](https://huggingface.co/docs/smolagents/examples/plan_customization), [Gemini Deep Research API](https://ai.google.dev/gemini-api/docs/interactions/deep-research).
