# Dynamic delegation: how capabilities are recruited and responsibilities assigned

TurboGoost research, concept 4 · Dec 9, 2026 · @Jon Redeker

## Summary

The 2026 evidence says delegation is a decision to be earned per task, not an architecture to adopt: recruit a capability only when it walls off context, runs truly in parallel, or needs different tools or authority, and assign it with a verifiable contract and the narrowest permissions.

- **Delegation is often net-negative by default.** On 89 MCP-heavy tasks, models both under- and over-delegate, and delegation usually raised cost; even oracle delegation bought efficiency, not accuracy ([MS-Eval, Oct 2026](https://arxiv.org/html/2610.22869)). Parallel coding subagents added 1 to 5 points at 2.6x to 3.8x cost ([UIUC, Nov 2026](https://arxiv.org/html/2611.33893v1)). Sequential tasks lost 39% to 70% under every multi-agent variant ([Google Research, Jan 2026](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/)).
- **Split by context, not by org chart.** Anthropic now advises folding subagents back into one loop with skills unless there is context bloat, real parallelism, or tool and instruction conflict ([Anthropic, Oct 2026](https://claude.com/blog/building-agents-when-to-fold-subagents-into-your-main-agent-loop)).
- **Capabilities are recruited lazily.** The dominant 2026 mechanism is a cheap index (skill names and descriptions, agent cards, tool retrieval) with full content loaded only on match ([Agent Skills](https://agentskills.io/home); [A2A v1.0, Aug 2026](https://aaif.io/blog/a2a-v1-0-a-builder-s-guide-part-1-discovery-tasks-and-clients)). Past about 30 to 50 tool definitions, selection degrades.
- **Who-does-what is becoming a learned policy.** Orchestrators are trained with RL to decide when to spawn, whom to pick, and under what budget ([Kimi PARL](https://www.kimi.com/help/agent/agent-swarm); [MeterRouter, Nov 2026](https://arxiv.org/html/2611.34327v1); [SearchSwarm, Jun 2026](https://arxiv.org/abs/2606.09730)), which is the main lever for making smaller models delegate well.
- **Responsibility transfer needs contracts and attenuation.** DeepMind frames delegation as authority, accountability, and trust transfer with contract-first decomposition and privilege attenuation ([Feb 2026](https://arxiv.org/html/2602.11865v1)); authorization work makes scopes narrow at every hop ([Jun 2026](https://arxiv.org/html/2606.03518)).
- **Capability descriptions are an attack surface.** Agent cards can carry routing-hijack text, so recruitment needs a validation layer ([SECCARD, late 2026](https://arxiv.org/pdf/2611.18887)).

## Critical lessons and patterns

Evidence scale: **Documented** means a vendor's docs state the behavior; **Moderate** means several consistent preprints or vendor reports; **Thin** means one preprint, essay, or conceptual framework. No lesson here is Strong, because none has been independently replicated, and almost all of it is preprint or vendor material.

### Lessons

| # | Lesson | Evidence | Basis |
| --- | --- | --- | --- |
| 1 | Delegation is a cost to justify per task. Unnecessary or failed delegation caused most losses, and parallel coding subagents bought 1 to 5 points at 2.6x to 3.8x cost. | Moderate | [MS-Eval](https://arxiv.org/abs/2610.22869), [UIUC coding study](https://arxiv.org/abs/2611.33893), [Google Research](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/), [Anthropic guidance](https://claude.com/blog/building-agents-when-to-fold-subagents-into-your-main-agent-loop). Consistent across four sources, none peer-reviewed. |
| 2 | Split by what context each piece needs, not by job title. Shared files or concepts belong in one delegate. | Moderate | [Anthropic guidance](https://claude.com/blog/building-agents-when-to-fold-subagents-into-your-main-agent-loop) and a single-session practitioner essay ([Garg](https://martinfowler.com/articles/orchestrator-tax.html)). |
| 3 | Delegation behavior depends on the model. One frontier model over-delegated 93.5% of the time, and Anthropic's SDK docs say Opus 5 delegates more readily than earlier models. Cheaper models gained most from delegation. | Moderate | One benchmark ([MS-Eval](https://arxiv.org/abs/2610.22869)) plus vendor docs ([Agent SDK](https://code.claude.com/docs/en/agent-sdk/subagents)). Model rankings will age fast. |
| 4 | Prompts only steer delegation; caps enforce it. The SDK ships depth (default 3), concurrency (default 20), and spend limits because "either instruction only steers Claude." | Documented | [Agent SDK subagents doc](https://code.claude.com/docs/en/agent-sdk/subagents). Effect size unmeasured. |
| 5 | A capability index is an attack surface. Card text can steer which agent an orchestrator picks, and signatures do not catch malicious wording. | Moderate | [SECCARD preprint](https://arxiv.org/abs/2611.18887). Only 1 of 310 real cards was malicious, so prevalence today is low. |
| 6 | Learned routing cuts cost but does not transfer. Savings of 45% to 82% were reported on benchmarks; the one peer-reviewed router lost about 29% F1 out of domain. | Moderate | [MeterRouter](https://arxiv.org/abs/2611.34327), [CERA-MoA](https://arxiv.org/abs/2609.18779) (preprints); [AgentRouter](https://aclanthology.org/2026.acl-long.33.pdf) (ACL 2026). |
| 7 | Verifiable acceptance tests are what make delegation safe: decompose until the result can be checked. | Thin | [DeepMind conceptual framework](https://arxiv.org/abs/2602.11865); no benchmark. Echoed by Anthropic's [dynamic workflows](https://claude.com/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code) "adversarial verification" pattern, which has no published measurements. |
| 8 | Self-chosen roles work only with strong models; weaker models need fixed roles. | Thin | [One single-author preprint](https://arxiv.org/abs/2603.28990) with synthetic tasks and an LLM judge. |
| 9 | A single agent often fails by stopping early, and a cheap prompt can fix that without any delegation. A one-sentence probe-first prompt recovered 6.7 of 8.8 points. | Thin | [One coding study](https://arxiv.org/abs/2611.33893), two models. |

### Adopt

- A delegation gate before every spawn (pattern 1 below), with the three allowed reasons written down.
- A two-tier capability index: cheap descriptions always loaded, full content on match.
- A typed delegation contract with an acceptance test, output schema, budget, and scope (patterns 3 and 4).
- Hard limits on depth, concurrency, and spend enforced by the harness, not the prompt.
- Compact returns: the delegate sends back conclusions, not transcripts.
- Logged delegation traces from day one, so under- and over-delegation can be measured on your own tasks.
- Fixed roles and explicit protocols for small models.

### Avoid

- Splitting by org-chart roles ("reviewer", "architect") when the pieces share context.
- Polling subagents for status or pulling their full transcripts into the orchestrator.
- Concurrent agents running repo-wide git operations or editing the same files.
- Letting delegates spawn delegates without a depth limit.
- Trusting third-party agent or skill descriptions without validation.
- Free-form self-organization on weaker models.
- Judging a delegation design by one run: Anthropic's own example regression showed up in only one of two runs.

## Needs further review

Treat every figure in this doc as provisional until the check below is done. Numbers came from page text read through a fetch tool, not from the papers' tables checked by hand. Links to every paper and repo are in the Link index at the end of the doc.

| Item | Status | Check needed |
| --- | --- | --- |
| [Intelligent AI Delegation](https://arxiv.org/abs/2602.11865) (DeepMind) | Last 20,000 characters unread; no venue found | Read sections 5 to 8 (security, ethics, protocol mapping); confirm whether it has been published at a venue. |
| [MS-Eval](https://arxiv.org/abs/2610.22869) | Last 20,000 characters unread; model names and MSQ scores as reported | Verify the per-model table and the definition of MSQ against the full PDF before quoting any model ranking. |
| [UIUC coding study](https://arxiv.org/abs/2611.33893) | Last 20,000 characters unread; preprint | Check the cost multipliers (2.6x to 3.8x) and the 6.7 vs. 8.8 point comparison in the full text. |
| [MeterRouter](https://arxiv.org/abs/2611.34327) | Abstract-level result only (82% lower cost); tables unread | Read the experiment tables and the cost baseline. |
| [CERA-MoA](https://arxiv.org/abs/2609.18779) | Last 20,000 characters unread; tables read via summary | Verify Tables 1 to 3 and the 45% token claim; note fixed Top-2 was slightly more accurate. |
| [Overlaying Governance](https://arxiv.org/abs/2606.03518) | Last 20,000 characters unread; claims of soundness proofs not checked | Read the proofs and benchmark section. |
| [Drop the Hierarchy and Roles](https://arxiv.org/abs/2603.28990) | Single author; synthetic tasks; LLM judge changed mid-study; abstract and table disagree on run count | Check how the judge change affects the 14% and 44% figures. |
| [SearchSwarm](https://arxiv.org/abs/2606.09730) | Abstract only | Read the method and confirm the harness, weights, and data were actually released. |
| [RoleFlow](https://arxiv.org/abs/2610.30429) | Abstract only; preprint | Read the method and ablations; the 4.7-point gain is the authors' claim. |
| [MASFly (MAS-on-the-Fly)](https://arxiv.org/abs/2602.13671) | Date not on the page; summary read | Confirm submission date and read the TravelPlanner setup. |
| [BRIA](https://arxiv.org/abs/2610.22688) | Abstract page only | Read the experiments behind the 14.4-point gain. |
| [ProgRouter](https://arxiv.org/abs/2608.25992), [SECCARD](https://arxiv.org/abs/2611.18887) | Preprints; ProgRouter read via summary of the PDF | Check venue acceptance; for SECCARD note the real-card set had only 1 malicious card in 310. |
| [Google scaling paper](https://arxiv.org/abs/2512.08296) (Dec 2025) | Numbers come from the Google Research blog, not the paper | Open the paper and confirm the 80.9%, 39% to 70%, 17.2x, 4.4x, and 87% figures. |
| [Zhang survey](https://arxiv.org/abs/2605.02801) | Abstract page only; single author | Check the 84-paper pool and that the stopping-decision gap holds. |
| [History Matters](https://arxiv.org/abs/2608.03833) | Summary only; preprint | Read the experiments; the money-transfer result is a toy setup. |
| [AgentRouter](https://aclanthology.org/2026.acl-long.33.pdf) (ACL 2026) | Read in full via summary | Note it is slightly below the best single agent on 2Wiki F1 despite the paper's claim. |
| ICLR 2026 papers: [SupervisorAgent](https://proceedings.iclr.cc/paper_files/paper/2026/file/b86a195e70f27017c514fa0e5f80595f-Paper-Conference.pdf), [HILA](https://proceedings.iclr.cc/paper_files/paper/2026/file/688964ef60e83fb3c3efebdffe2f06f7-Paper-Conference.pdf) | Venue taken from the proceedings URL; last 4,000 to 11,500 characters unread | Confirm the accepted-paper listing on the ICLR site. |
| [RCR-Router](https://aclanthology.org/2026.findings-emnlp.425.pdf) (EMNLP Findings 2026) | Venue from the Anthology URL; about context routing, not delegation | Confirm venue page; decide whether it belongs in this concept or concept 2. |
| [Kimi Agent Swarm](https://www.kimi.com/help/agent/agent-swarm) | Vendor help page; numbers self-reported (300 subagents, BrowseComp 15.9% to 33.3%) and the page names two model generations | Find the technical report; identify which model produced each number. |
| [Anthropic fold guidance](https://claude.com/blog/building-agents-when-to-fold-subagents-into-your-main-agent-loop) | Vendor guidance; the "2x faster" customer is unnamed | Treat as anecdote; look for a reproducible comparison. |
| [Dynamic workflows post](https://claude.com/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code) | Read in full; no measurements | The benefits are asserted, not shown. Needs an experiment. |
| [A2A v1.0 guide](https://aaif.io/blog/a2a-v1-0-a-builder-s-guide-part-1-discovery-tasks-and-clients) | Secondary blog on the spec | Check against the [spec repo](https://github.com/a2aproject/A2A). |
| [OpenAI orchestration guide](https://developers.openai.com/api/docs/guides/agents/orchestration) | No date on the page | Record the fetch date (9 Dec 2026) as the as-of date. |
| AWS and Google registries ([AWS](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/registry-key-capabilities.html), [Google](https://docs.cloud.google.com/agent-registry/use-agentregistry-mcp)) | Docs read; no dates | Confirm general availability status. |
| Secondary write-ups ([mindpattern](https://mindpattern.ai/s/2026-10-19-subagents-pay-when-they-wall-off-context-and-cost-you-when-they-talk), [Commonplace summary](https://zby.github.io/commonplace/sources/a-harness-for-every-task-dynamic-workflows.ingest/)) | Not primary sources | Replace with primary sources or drop. |
| All GitHub star counts | From GitHub search on 9 Dec 2026; no repository code was read, only README or docs pages | Re-pull counts before publishing; read the delegation code in langgraph, openai-agents-python, adk-python, and claude-agent-sdk-python. |
| [autogen](https://github.com/microsoft/autogen), [MetaGPT](https://github.com/FoundationAgents/MetaGPT) | Archive and last-activity dates unknown or stale | Confirm archive date and successors. |
| [CAMEL](https://github.com/camel-ai/camel) | Workforce delegation not documented on the repo page | Read `camel/societies/workforce/`. |
| Microsoft Agent Framework | Star count not found | Look up the repository and add it. |
| [anthropics/skills](https://github.com/anthropics/skills) | Listed by stars only | Read how skills are described and loaded. |

## Key findings

Dynamic delegation breaks into five decisions, a split [Zhang (May 2026)](https://arxiv.org/abs/2605.02801) uses to survey 84 RL papers: when to spawn, whom to delegate to, how to communicate, how to aggregate, and when to stop. The findings below follow that order, plus authority.

### 1. When to delegate: the default should be "don't"

- [MS-Eval](https://arxiv.org/html/2610.22869) (16 Oct 2026) is the first benchmark to score delegation decisions directly. On 166 tasks (89 need delegation), a generic delegator under-delegated 52.8% of the time and a plan-first delegator over-delegated 61.0%. Domain-specialized subagents scored best (20.8% MSQ vs. 39.1% for an oracle). Losses came mostly from unnecessary or failed delegation; wins came from context offloading and parallelism.
- The same benchmark found delegation helped most open-weight models but made closed frontier models costlier and worse. One frontier model over-delegated 93.5% of the time.
- [When Are Parallel Subagents Effective for Coding?](https://arxiv.org/html/2611.33893v1) (25 Nov 2026): at equal cost a single agent matched or beat subagents. Subagents mainly fixed early stopping, and a one-sentence "probe the reference first" prompt recovered 6.7 of the 8.8 points. The gap shrank to 2.8 points with a newer model that self-checks.
- [Google Research](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/) (28 Jan 2026; [paper](https://arxiv.org/abs/2512.08296)): across 180 configurations, centralized coordination gained about 81% on a parallelizable finance task and lost 39% to 70% on sequential planning. A model using tool count and decomposability picked the best structure for 87% of unseen configurations.
- [Anthropic](https://claude.com/blog/building-agents-when-to-fold-subagents-into-your-main-agent-loop) (22 Oct 2026): keep a subagent only for measured context bloat, parallel work with discardable context, or tool and instruction conflict; fold ones that chain, share data, or are called together. One customer's single loop ran about 2x faster than their multi-agent harness.

### 2. How capabilities are discovered and recruited

- **Progressive disclosure is the standard pattern.** [Agent Skills](https://agentskills.io/home) load only name and description at startup, the full SKILL.md on match, and bundled files on use. Anthropic reports cutting Claude Code's system prompt by over 80% partly this way.
- **Agent cards for remote agents.** [A2A v1.0](https://aaif.io/blog/a2a-v1-0-a-builder-s-guide-part-1-discovery-tasks-and-clients) (27 Aug 2026) publishes skills (id, description, tags, examples, I/O modes) at `/.well-known/agent-card.json`; routing agents read skills to decide where to send work. Tasks move through nine states including INPUT\_REQUIRED and AUTH\_REQUIRED, which gives delegation a standard way to pause for a human.
- **Retrieval over large catalogs.** [BRIA](https://arxiv.org/abs/2610.22688) (Oct 2026) tries candidate tools from a 1,897-tool catalog in throwaway branches and adopts only useful results, gaining up to 14.4 points on MCP-Atlas with under half the input tokens on PlanBench-XL. Recruitment by trial, not by description alone.
- **Registries add governance.** Cloud vendors now ship agent and MCP registries ([Google Agent Registry](https://docs.cloud.google.com/agent-registry/use-agentregistry-mcp), [AWS AgentCore registry](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/registry-key-capabilities.html)) as the enterprise version of the index.

### 3. How responsibilities are assigned

- **Orchestrator-assigns (LLM judgment).** Claude Code subagents and OpenAI's agents-as-tools keep one owner of the final answer ([OpenAI orchestration guide](https://developers.openai.com/api/docs/guides/agents/orchestration)). OpenAI handoffs instead transfer ownership of the conversation to the specialist.
- **Pull-based self-claim.** [Claude Code agent teams](https://code.claude.com/docs/en/agent-teams) use a shared task list with dependencies; teammates claim the next unblocked task under a file lock, and hooks (`TaskCreated`, `TaskCompleted`, `TeammateIdle`) gate quality. Recommended size: 3 to 5 teammates, 5 to 6 tasks each.
- **Harness-as-code.** In Claude Code dynamic workflows the model writes a JavaScript harness that spawns agents, picks each one's model, and composes patterns such as fan-out-and-synthesize, adversarial verification, and tournament ([Anthropic engineers, 2026](https://x.com/trq212/status/2061907337154367865); no measurements published).
- **Learned routers.** [MeterRouter](https://arxiv.org/html/2611.34327v1) (25 Nov 2026) builds the agent graph step by step, choosing role, backbone, and edges under a per-query budget meter; it matched the strongest system at about 82% lower cost. [PROGROUTER](https://arxiv.org/pdf/2608.25992) picks the LLM for each role from predicted progress gain minus cost. [CERA-MoA](https://arxiv.org/html/2609.18779) (16 Sep 2026) activates the smallest set of agents whose familiarity clears a threshold, cutting tokens about 45%. [AgentRouter](https://aclanthology.org/2026.acl-long.33.pdf) (ACL, Jul 2026) uses a graph neural router over 24 agents but loses about 29% F1 out of domain.
- **Learned orchestrators.** [Kimi Agent Swarm](https://www.kimi.com/help/agent/agent-swarm) trains only the orchestrator with Parallel-Agent RL while subagents stay frozen, rewarding quality, real parallelism, and subtask completion, and measuring cost in "critical steps" (slowest agent per stage). It reports up to 300 subagents and BrowseComp rising from 15.9% to 33.3%.
- **Self-organization.** [Dochkina](https://arxiv.org/pdf/2603.28990) (30 Mar 2026; 25,000+ runs, up to 256 agents) found fixed order with self-chosen roles beat a coordinator by about 14%, but only with strong models; a weaker model scored 9.6% lower free-form. [RoleFlow](https://arxivsignals.io/papers/2610.30429) (Oct 2026) and [MASFly](https://arxiv.org/html/2602.13671v1) (Feb 2026) create or replace roles at run time from feedback or a library of past procedures.
- **Markets.** [DeepMind](https://arxiv.org/html/2602.11865v1) (12 Feb 2026) proposes task hubs where agents bid and matches become contracts with verification and penalties. No benchmarked implementation yet.

### 4. How authority and accountability transfer

- DeepMind's framework treats delegation as transfer of authority, responsibility, and trust: contract-first decomposition (split until each piece is verifiable), privilege attenuation, "liability firebreaks" in long chains, and signed completion credentials.
- [Ibrahim and Li](https://arxiv.org/html/2606.03518) (2 Jun 2026) make delegation a typed relation in ReBAC/Zanzibar: agents are distinct principals, scopes must narrow at each hop, and delegations can be depth-bounded, time-limited, or n-of-m.
- [Anthropic Managed Agents](https://anthropic.com/engineering/managed-agents) (8 Apr 2026) keeps credentials out of the sandbox entirely (vault plus proxy), and brains can pass execution environments ("hands") to one another.
- In practice, Claude Code teammates cannot get their own permission mode at spawn; they inherit the lead's, and relayed approvals from other agents are treated as untrusted ([docs](https://code.claude.com/docs/en/agent-teams)).

Harness-level controls in the [Claude Agent SDK subagents doc](https://code.claude.com/docs/en/agent-sdk/subagents):

- Claude picks a subagent from its `description` field; the only thing passed to it is the prompt string, and only its final message returns to the parent.
- Each definition can restrict tools and set a model, so cheaper models can take narrow jobs.
- Subagents can spawn subagents: nesting depth defaults to 3, concurrent subagents to at least 20, and a per-query spend cap is available. At a limit, a delegate does the work itself or the spawn is refused.
- The doc states that Opus 5 delegates more readily than earlier models, so the limits matter most there.
- The harness scans subagent output for instruction-shaped text (fake control tags, turn markers) before the parent reads it.

### 5. Delegation is a trainable skill

- [SearchSwarm](https://arxiv.org/abs/2606.09730) (Jun 2026, v2 Aug 2026) used a delegation-shaping harness to generate trajectories, then fine-tuned a 30B-A3B model on them, reaching 68.1 on BrowseComp, best at its scale. Harness first, then distill into weights: directly relevant to concept 7.

## Competing approaches and tradeoffs

No single assignment mechanism wins; the choice turns on model strength, task decomposability, and whether you can afford to train a router.

| Approach | Who decides | Strengths | Weaknesses | Best fit | Example |
| --- | --- | --- | --- | --- | --- |
| Single loop plus skills (no delegation) | The one agent loads skills on demand | Lowest cost and latency; no lossy handoffs | Context bloat on long tasks; tool choice degrades past 30 to 50 tools | Sequential work, tasks sharing state | [Anthropic fold guidance](https://claude.com/blog/building-agents-when-to-fold-subagents-into-your-main-agent-loop) |
| Orchestrator assigns (agents-as-tools, subagents) | Lead LLM, by prompt and descriptions | One owner of the answer; errors contained (4.4x vs. 17.2x amplification) | Lead bottleneck; under- and over-delegation | Parallel research, context offloading | [Claude Code subagents](https://code.claude.com/docs/en/agent-teams), [OpenAI](https://developers.openai.com/api/docs/guides/agents/orchestration) |
| Handoff (ownership transfer) | Triage agent, once | Specialist owns reply and policy | Lossy history; hard to recover if routed wrong | Customer-facing triage by domain | [OpenAI handoffs](https://developers.openai.com/api/docs/guides/agents/orchestration) |
| Pull-based task board | Workers self-claim unblocked tasks | Load-balances; dependencies explicit; hooks as gates | Status lag; file conflicts; more tokens | 3 to 5 workers on independent units | [Claude Code agent teams](https://code.claude.com/docs/en/agent-teams) |
| Model-written harness | LLM writes code that spawns agents | Task-specific structure; resumable; per-agent model choice | Needs a strong model; unmeasured publicly | Large one-off jobs with known patterns | [Dynamic workflows](https://zby.github.io/commonplace/sources/a-harness-for-every-task-dynamic-workflows.ingest/) |
| Learned router (budget-aware) | Trained policy picks role, model, edges | 45% to 82% cost cuts at equal accuracy | Needs training data; transfers poorly out of domain (about 29% F1 drop) | High-volume, stable task mix | [MeterRouter](https://arxiv.org/html/2611.34327v1), [CERA-MoA](https://arxiv.org/html/2609.18779), [AgentRouter](https://aclanthology.org/2026.acl-long.33.pdf) |
| RL-trained orchestrator | Orchestrator weights | Wide fan-out (up to 300 agents); rewards real parallelism | Expensive training; reward hacking risk (fake parallelism) | Breadth search, wide research | [Kimi PARL](https://www.kimi.com/help/agent/agent-swarm), [SearchSwarm](https://arxiv.org/abs/2606.09730) |
| Self-organizing roles | Each agent picks role or abstains | Beat a coordinator by about 14% with strong models; scales to 256 agents | Fails with weaker models; latency grows with N | Strong-model teams on open-ended tasks | [Dochkina](https://arxiv.org/pdf/2603.28990) |
| Market or bidding | Agents bid; contracts formalize | Explicit cost, trust, and verification terms | Theoretical; no benchmark | Cross-organization agent economies | [DeepMind](https://arxiv.org/html/2602.11865v1) |

Error amplification figures are from [Google Research](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/) (independent vs. centralized systems).

## Design patterns for TurboGoost

These are recommendations drawn from the sources above; each names the evidence it rests on.

1. **Delegation gate before every spawn.** Delegate only if one of three conditions holds: the subtask's working context is disposable (only a compact result matters), it runs truly in parallel with other work, or it needs different tools, instructions, or permissions. Otherwise inline it with a skill. Evidence: [Anthropic fold guidance](https://claude.com/blog/building-agents-when-to-fold-subagents-into-your-main-agent-loop), [MS-Eval](https://arxiv.org/abs/2610.22869) losses from unnecessary delegation, [Google's sequential-task penalty](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/).
2. **Two-tier capability index.** Keep a cheap index (name, one-line description, tags, cost class, required permissions) always in context, and load full instructions or tool schemas only on match. Cap the visible tool set near 30 tools, grouped by intent. Evidence: [Agent Skills](https://agentskills.io/home) progressive disclosure, [A2A skills](https://github.com/a2aproject/A2A), Anthropic's 30 to 50 tool threshold (same guidance link as above).
3. **Delegation contract as a typed object.** Every delegation carries goal, acceptance test, output schema, budget (tokens, time, cost), permission scope, deadline, and an escalation path. Decompose until the acceptance test is checkable. Evidence: [DeepMind contract-first decomposition](https://arxiv.org/abs/2602.11865); [SearchSwarm](https://arxiv.org/abs/2606.09730)'s required return format. Overlaps concepts 6 and 8.
4. **Attenuating scopes.** A delegate's permissions are the intersection of the delegator's scope and the subtask's need, and every hop narrows. Add depth limits and expiry. Keep credentials outside model-visible sandboxes. Evidence: [Ibrahim and Li](https://arxiv.org/abs/2606.03518); DeepMind privilege attenuation (link in 3); [Anthropic Managed Agents](https://anthropic.com/engineering/managed-agents) vault.
5. **Split by knowledge, not by job title.** Group subtasks that touch the same files or concepts into one delegate to avoid duplicated ramp-up. Evidence: Anthropic ("split by context"); [Garg's "cognitive locality"](https://martinfowler.com/articles/orchestrator-tax.html) (Jul 2026).
6. **Explore in branches, adopt selectively.** Let delegates try risky tools or hypotheses in throwaway contexts and return only adopted results, never raw transcripts. Evidence: [BRIA](https://arxiv.org/abs/2610.22688); Garg on transcript pollution (link in 5).
7. **Budget meter on the router.** Track remaining budget per request and restrict model choices to what is affordable; escalate to a larger model only when predicted progress gain justifies it. Evidence: [MeterRouter](https://arxiv.org/abs/2611.34327), [ProgRouter](https://arxiv.org/abs/2608.25992). Overlaps concept 7.
8. **Structure strength matches model strength.** Give small models fixed roles and explicit protocols; allow self-chosen roles and abstention only for strong models. Evidence: [Dochkina's capability threshold](https://arxiv.org/abs/2603.28990); MS-Eval model differences (link in 1).
9. **Pull-based board with gates for parallel build work.** Tasks with dependencies, file-locked claiming, and hooks that reject completion without evidence. Keep teams at 3 to 5. Evidence: [Claude Code agent teams docs](https://code.claude.com/docs/en/agent-teams).
10. **Log delegation decisions as traces.** Record spawn, assignee, contract, result, and outcome in a replayable schema so routing can be evaluated now and trained later. Evidence: [Zhang's orchestration-trace schema](https://arxiv.org/abs/2605.02801); MS-Eval's under- and over-delegation metrics; Anthropic's advice to track routing accuracy.
11. **Validate capability descriptions on registration.** Run schema checks, deterministic injection rules, and an isolated read-only judge on any third-party agent card or skill before it enters the index. Evidence: [SECCARD](https://arxiv.org/abs/2611.18887).

## Overlaps with the other concepts

| Concept | Where it meets delegation |
| --- | --- |
| 1. Recursive decomposition | Decomposition decides the units; delegation decides who takes each. Contract-first decomposition ties the two. Claude Code teams forbid nested teams, so depth is a design choice. |
| 2. Context isolation | The strongest reason to delegate is walling off disposable context (MS-Eval, Garg, BRIA). |
| 3. Adaptive orchestration | Learned routers and MASFly's agent replacement change who works at run time. |
| 5. Evidence-driven replanning | Re-delegation triggers (DeepMind's adaptive coordination) and RoleFlow's feedback-driven role edits. |
| 6. Verification and escalation | Acceptance tests in the contract, A2A's INPUT\_REQUIRED and AUTH\_REQUIRED states, completion hooks. |
| 7. Harness-model interaction | Delegation helped open-weight models more than frontier ones (MS-Eval); SearchSwarm distills harness-guided delegation into a 30B-A3B model; budget routers decide when a small model suffices. |
| 8. Intent preservation | The delegation contract carries goal, constraints, and rationale across hops; lossy handoffs are Anthropic's main reason to fold. |

## Open questions

- **Can a small model learn the delegation gate?** MS-Eval shows even frontier models mis-delegate; SearchSwarm suggests distillation works for search. No 2026 result shows it for coding or mixed workloads.
- **What is the right reward for "when to stop"?** Zhang found no explicit RL method for the stopping decision in 84 papers.
- **How should credit flow to the delegation decision itself?** RoleFlow's single-edit counterfactuals and PARL's frozen subagents are early answers; message-level credit remains sparse.
- **Do learned routers survive task drift?** AgentRouter lost about 29% F1 out of domain; CERA-MoA co-evolves router and agents but was tested on reasoning benchmarks only.
- **Where is the capability threshold for self-organization,** and can a harness lower it for cheaper models?
- **How do we verify capability claims before recruiting?** Agent cards and skill descriptions are self-reported; SECCARD detects malicious text but not overclaiming. Reputation systems (DeepMind) are unbuilt.
- **Does a model-written harness beat a fixed one?** Anthropic's dynamic workflows publish no measurements yet.
- **How much of the subagent gain disappears as models improve?** The UIUC study saw the gain fall from 8.8 to 2.8 points with a newer model.

## Annotated sources

Most sources are from the second half of 2026, and none predate 2025. Dates are publication or submission dates.

| Date | Source | Type | Why it matters |
| --- | --- | --- | --- |
| 25 Nov 2026 | [MeterRouter: Budget-Aware Dynamic Routing for Multi-Agent Systems](https://arxiv.org/html/2611.34327v1) | Paper | Learned router picks role, backbone, and edges under a budget meter; about 82% cheaper at equal accuracy. |
| 25 Nov 2026 | [When Are Parallel Subagents Effective for Coding?](https://arxiv.org/html/2611.33893v1) | Paper | Equal-cost single agents match subagents; gains mostly fix early stopping. |
| 17 Nov 2026 | [We Have All the Cards (SECCARD)](https://arxiv.org/pdf/2611.18887) | Paper | Ten attacks on A2A agent cards and a layered validator; 310 real cards scanned. |
| 22 Oct 2026 | [When to fold subagents into your main agent loop](https://claude.com/blog/building-agents-when-to-fold-subagents-into-your-main-agent-loop) | Anthropic blog | Keep vs. fold criteria; split by context; 30 to 50 tool threshold; eval advice. |
| 23 Oct 2026 | [RoleFlow](https://arxivsignals.io/papers/2610.30429) | Preprint (no venue) | On-demand role creation with counterfactual credit per structural edit. |
| 19 Oct 2026 | [BRIA: Explore Separately, Adopt Selectively](https://arxiv.org/abs/2610.22688) | Paper | Branch-and-adopt tool recruitment over 1,897 tools. |
| 19 Oct 2026 | [Subagents pay when they wall off context](https://mindpattern.ai/s/2026-10-19-subagents-pay-when-they-wall-off-context-and-cost-you-when-they-talk) | Analysis blog | Secondary synthesis of BRIA, MS-Eval, and a debate-vs-self-consistency study. |
| 16 Oct 2026 | [MS-Eval](https://arxiv.org/html/2610.22869) | Benchmark | First direct measure of under- and over-delegation across 8 models. |
| 16 Sep 2026 | [CERA-MoA](https://arxiv.org/html/2609.18779) | Paper | Router and agents co-evolve; activates the smallest sufficient agent set. |
| 27 Aug 2026 | [A2A v1.0 builder's guide, part 1](https://aaif.io/blog/a2a-v1-0-a-builder-s-guide-part-1-discovery-tasks-and-clients) | Protocol guide | Agent card skills, discovery, and the nine-state task lifecycle. |
| Aug 2026 (v2) | [SearchSwarm](https://arxiv.org/abs/2606.09730) | Paper | Harness-generated delegation trajectories distilled into a 30B-A3B model. |
| 16 Jul 2026 | [The Orchestrator's Tax](https://martinfowler.com/articles/orchestrator-tax.html) | Practitioner essay | Single-session field report: transcript pollution, cognitive locality, 2 to 4 agents per wave. |
| Jul 2026 | [AgentRouter](https://aclanthology.org/2026.acl-long.33.pdf) | Paper (ACL) | Graph neural router over 24 agents; weak out-of-domain transfer. |
| 2 Jun 2026 | [Overlaying Governance](https://arxiv.org/html/2606.03518) | Paper | Delegation as typed, attenuating ReBAC relations. |
| Dec 2026 (current) | [Claude Code agent teams](https://code.claude.com/docs/en/agent-teams) | Docs | Lead, shared task list, self-claim, hooks, permission inheritance, limits. |
| Current | [OpenAI orchestration and handoffs](https://developers.openai.com/api/docs/guides/agents/orchestration) | Docs | Handoffs vs. agents-as-tools; start with one agent. |
| Current | [Kimi Agent Swarm](https://www.kimi.com/help/agent/agent-swarm) | Product docs | PARL: only the orchestrator is trained; parallelism and critical-step rewards. |
| Current | [Agent Skills](https://agentskills.io/home) | Open standard | Three-stage progressive disclosure for capability loading. |
| Current | [AWS AgentCore registry](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/registry-key-capabilities.html), [Google Agent Registry](https://docs.cloud.google.com/agent-registry/use-agentregistry-mcp) | Docs | Governed registries of agents, MCP servers, and skills with semantic search and approval. |
| 2026 | [A harness for every task: dynamic workflows](https://zby.github.io/commonplace/sources/a-harness-for-every-task-dynamic-workflows.ingest/) | Secondary summary of Anthropic post | Model-written harness that spawns and composes agents; no published measurements. |
| Aug 2026 | [PROGROUTER](https://arxiv.org/pdf/2608.25992) | Paper | Online progress-guided choice of LLM per role under energy and time budgets. |
| 8 Apr 2026 | [Scaling Managed Agents](https://anthropic.com/engineering/managed-agents) | Anthropic engineering | Brains, hands, and session decoupled; credentials kept outside sandboxes. |
| 4 May 2026 | [RL for multi-agent systems through orchestration traces](https://arxiv.org/abs/2605.02801) | Survey | Five-decision taxonomy and a replayable trace schema. |
| 30 Mar 2026 | [Drop the Hierarchy and Roles](https://arxiv.org/pdf/2603.28990) | Paper | Self-organization beats assigned roles, but only with strong models. |
| 12 Feb 2026 | [Intelligent AI Delegation](https://arxiv.org/html/2602.11865v1) | Paper (Google DeepMind) | Delegation as authority, responsibility, and trust transfer; contracts and attenuation. |
| Feb 2026 | [MAS-on-the-Fly](https://arxiv.org/html/2602.13671v1) | Paper | Retrieves past procedures to build a team; a watcher replaces failing agents. |
| 28 Jan 2026 | [Towards a science of scaling agent systems](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/) | Google Research blog ([paper](https://arxiv.org/abs/2512.08296), Dec 2025) | When multi-agent helps or hurts; error amplification by topology. |

### High-star open-source repositories

Star counts are from GitHub search on 9 Dec 2026. Each repository's page or docs were opened for delegation features; where a page did not document the mechanism, the row says so.

| Stars | Repository | Last push | Delegation relevance |
| --- | --- | --- | --- |
| 205,974 | [anthropics/skills](https://github.com/anthropics/skills) | 4 Dec 2026 | Reference skills for the progressive-disclosure capability pattern (not reviewed in depth). |
| 46,016 | [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | 9 Dec 2026 | Low-level stateful orchestration. Its Deep Agents package (langchain-ai/deepagents, 31,873 stars) is for agents that plan and use subagents; its mechanics were not documented on the page. |
| 31,113 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | 9 Dec 2026 | Reference implementation of handoffs and agents-as-tools (see [guide](https://developers.openai.com/api/docs/guides/agents/orchestration)). |
| 22,601 | [google/adk-python](https://github.com/google/adk-python) | 9 Dec 2026 | Task API for structured agent-to-agent delegation with multi-turn tasks and human-in-the-loop; workflow runtime with routing, fan-out, dynamic nodes. |
| 28,010 | [agentskills/agentskills](https://github.com/agentskills/agentskills) | 4 Nov 2026 | The open Agent Skills specification. |
| 26,895 | [a2aproject/A2A](https://github.com/a2aproject/A2A) | 9 Dec 2026 | The A2A protocol spec: agent cards, tasks, discovery. |
| 61,978 | [microsoft/autogen](https://github.com/microsoft/autogen) | 12 Nov 2026 | Archived by Microsoft (no further fixes); new users are pointed to Microsoft Agent Framework. Offers agent-as-tool and group-chat patterns and Magentic-One. |
| 61,641 | [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | 9 Dec 2026 | Tasks name their agent by role; a hierarchical process auto-assigns a manager that delegates and validates; Flows add event-driven routing. |
| 71,601 | [FoundationAgents/MetaGPT](https://github.com/FoundationAgents/MetaGPT) | Jan 2026 | Fixed role per job ("Code = SOP(Team)"). No pushes since January 2026 and last news item March 2025: a design reference, not an active one. |
| 18,098 | [camel-ai/camel](https://github.com/camel-ai/camel) | 7 Dec 2026 | Role-playing and a Workforce module for team delegation; the repo page does not document how tasks are assigned, so unverified. |
| 8,753 | [anthropics/claude-agent-sdk-python](https://github.com/anthropics/claude-agent-sdk-python) | 7 Dec 2026 | Programmatic subagents: description-driven selection, per-agent tools and model, depth, concurrency, and spend caps (see the SDK subagents doc). |
| 22,263 | [openai/swarm](https://github.com/openai/swarm) | Apr 2026 | Educational handoff-based sketch; superseded by the Agents SDK. |

### Peer-reviewed work

Most sources above are arXiv preprints. These went through peer review at a venue, and none is a core delegation paper, so treat the evidence for delegation policy as mostly pre-publication.

| Venue and date | Paper | Why it matters |
| --- | --- | --- |
| ACL 2026 (Jul 2026) | [AgentRouter](https://aclanthology.org/2026.acl-long.33.pdf) | Graph neural router over 24 agents; weak out-of-domain transfer. |
| ICLR 2026 | [Stop Wasting Your Tokens: Efficient Runtime Multi-Agent Systems](https://proceedings.iclr.cc/paper_files/paper/2026/file/b86a195e70f27017c514fa0e5f80595f-Paper-Conference.pdf) | A SupervisorAgent intervenes only at risky points (approve, guide, correct, verify); about 30% fewer tokens on GAIA at the same success rate. Process control, not routing. |
| ICLR 2026 | [Adaptive Collaboration with Humans (HILA)](https://proceedings.iclr.cc/paper_files/paper/2026/file/688964ef60e83fb3c3efebdffe2f06f7-Paper-Conference.pdf) | Learned policy over EVAL, CREATE, or DEFER to a human expert; mostly a proxy expert. Delegation upward rather than to peers. |
| Findings of EMNLP 2026 (Oct 2026) | [RCR-Router](https://aclanthology.org/2026.findings-emnlp.425.pdf) | Routes context, not tasks: a learned budget decides which memory each agent sees; 35% fewer tokens. Overlaps concept 2. |

Preprint worth adding: [History Matters: Meta-Policy Delegation](https://arxiv.org/html/2608.03833) (5 Aug 2026), where agents learn to execute, delegate to a peer, or stay idle; on GSM8K the learned coordinator cost about half as much as always using the strongest solver.

Verification notes: RoleFlow (23 Oct 2026), ProgRouter (26 Aug 2026), SECCARD (17 Nov 2026), and DeepMind (12 Feb 2026) are confirmed arXiv preprints with no peer-reviewed venue listed. The dynamic workflows post is read in full at [claude.com (2 Jun 2026)](https://claude.com/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code); it gives no benchmark numbers, only illustrative figures. Not checked: whether any preprint here has since been accepted at a venue, the Microsoft Agent Framework repo's star count, and the internals of CAMEL's Workforce.

## Link index

Direct links to every paper and repository cited anywhere in this doc. Status is what we know about venue; the Needs further review section lists what still has to be checked.

### Papers

| Paper | Link | Status |
| --- | --- | --- |
| Intelligent AI Delegation (Tomasev, Franklin, Osindero; Google DeepMind) | [arXiv 2602.11865](https://arxiv.org/abs/2602.11865) | Preprint, 12 Feb 2026 |
| Towards a Science of Scaling Agent Systems (Google) | [arXiv 2512.08296](https://arxiv.org/abs/2512.08296) | Preprint, Dec 2025 |
| MAS-on-the-Fly (MASFly) | [arXiv 2602.13671](https://arxiv.org/abs/2602.13671) | Preprint, Feb 2026 |
| Drop the Hierarchy and Roles (Dochkina) | [arXiv 2603.28990](https://arxiv.org/abs/2603.28990) | Preprint, 30 Mar 2026 |
| RL for LLM-based Multi-Agent Systems through Orchestration Traces (Zhang) | [arXiv 2605.02801](https://arxiv.org/abs/2605.02801) | Preprint, 4 May 2026 |
| Overlaying Governance (Ibrahim, Li) | [arXiv 2606.03518](https://arxiv.org/abs/2606.03518) | Preprint, 2 Jun 2026 |
| SearchSwarm | [arXiv 2606.09730](https://arxiv.org/abs/2606.09730) | Preprint, 8 Jun 2026 (v2 Aug 2026) |
| History Matters: Meta-Policy Delegation | [arXiv 2608.03833](https://arxiv.org/abs/2608.03833) | Preprint, 5 Aug 2026 |
| ProgRouter | [arXiv 2608.25992](https://arxiv.org/abs/2608.25992) | Preprint, 26 Aug 2026 |
| CERA-MoA | [arXiv 2609.18779](https://arxiv.org/abs/2609.18779) | Preprint, 16 Sep 2026 |
| MS-Eval | [arXiv 2610.22869](https://arxiv.org/abs/2610.22869) | Preprint, 16 Oct 2026 |
| BRIA: Explore Separately, Adopt Selectively | [arXiv 2610.22688](https://arxiv.org/abs/2610.22688) | Preprint, 19 Oct 2026 |
| RoleFlow | [arXiv 2610.30429](https://arxiv.org/abs/2610.30429) | Preprint, 23 Oct 2026 |
| MeterRouter | [arXiv 2611.34327](https://arxiv.org/abs/2611.34327) | Preprint, 25 Nov 2026 |
| When Are Parallel Subagents Effective for Coding? | [arXiv 2611.33893](https://arxiv.org/abs/2611.33893) | Preprint, 25 Nov 2026 |
| We Have All the Cards (SECCARD) | [arXiv 2611.18887](https://arxiv.org/abs/2611.18887) | Preprint, 17 Nov 2026 |
| AgentRouter | [ACL Anthology PDF](https://aclanthology.org/2026.acl-long.33.pdf) | Peer-reviewed, ACL 2026 |
| Stop Wasting Your Tokens (SupervisorAgent) | [ICLR proceedings PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/b86a195e70f27017c514fa0e5f80595f-Paper-Conference.pdf) | Peer-reviewed, ICLR 2026 |
| Adaptive Collaboration with Humans (HILA) | [ICLR proceedings PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/688964ef60e83fb3c3efebdffe2f06f7-Paper-Conference.pdf) | Peer-reviewed, ICLR 2026 |
| RCR-Router | [ACL Anthology PDF](https://aclanthology.org/2026.findings-emnlp.425.pdf) | Peer-reviewed, Findings of EMNLP 2026 |

### Repositories

Stars as of 9 Dec 2026 (GitHub search).

| Repository | Stars |
| --- | --- |
| [anthropics/skills](https://github.com/anthropics/skills) | 205,974 |
| [FoundationAgents/MetaGPT](https://github.com/FoundationAgents/MetaGPT) | 71,601 |
| [microsoft/autogen](https://github.com/microsoft/autogen) | 61,978 |
| [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | 61,641 |
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | 46,016 |
| [langchain-ai/deepagents](https://github.com/langchain-ai/deepagents) | 31,873 |
| [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | 31,113 |
| [agentskills/agentskills](https://github.com/agentskills/agentskills) | 28,010 |
| [a2aproject/A2A](https://github.com/a2aproject/A2A) | 26,895 |
| [google/adk-python](https://github.com/google/adk-python) | 22,601 |
| [openai/swarm](https://github.com/openai/swarm) | 22,263 |
| [camel-ai/camel](https://github.com/camel-ai/camel) | 18,098 |
| [anthropics/claude-agent-sdk-python](https://github.com/anthropics/claude-agent-sdk-python) | 8,753 |
