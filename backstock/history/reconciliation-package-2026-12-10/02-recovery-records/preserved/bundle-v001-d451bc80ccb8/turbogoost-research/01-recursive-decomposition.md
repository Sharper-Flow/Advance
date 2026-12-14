# Recursive decomposition: how work divides into nested scopes

Dec 9, 2026 · @Jon Redeker

## Critical lessons and patterns

Eight lessons to carry into TurboGoost's design. Evidence strength: **strong** means several independent studies or a venue-reviewed result that agree; **moderate** means one solid study or consistent practitioner reports; **weak** means anecdote or a single unreproduced report.

| # | Lesson | Evidence | Basis |
| --- | --- | --- | --- |
| 1 | Split only where pieces are weakly coupled. Tightly coupled, sequential work does worse when divided: −39% to −70% for every multi-agent variant on sequential planning, +80.8% on decomposable work. Gains also vanish once a single agent already scores above about 45%. | Strong | [Scaling Agent Systems](https://arxiv.org/abs/2512.08296) (260 configs); [SAIGE](https://arxiv.org/html/2609.19759); [ICLR 2026 noise model](https://proceedings.iclr.cc/paper_files/paper/2026/file/8d260043c9b1f0c0a97d0e1d5c225795-Paper-Conference.pdf) |
| 2 | Deeper trees cost more than they return on real tasks. In SAIGE's ablation, depth 1 beat depths 2 and 3 in every setting and used fewer tokens. Theory only needs depth for problems whose solutions are exponentially long. | Moderate | [SAIGE](https://arxiv.org/abs/2609.19759) ablation (one backbone, one harness); [Recursive Models](https://arxiv.org/html/2603.02112) for the theory |
| 3 | Unbounded recursion is a real incident class, so the harness must enforce depth, fan-out, and token limits. Claude Code now defaults to three layers and withholds the spawn tool at the limit. | Moderate | Vendor docs confirm the limit; the two runaway reports are weak (unreproduced): [#68110](https://github.com/anthropics/claude-code/issues/68110), [#68619](https://github.com/anthropics/claude-code/issues/68619) |
| 4 | A child scope should return a fold, not a transcript. Folding keeps active context up to 10x smaller at matched performance, and a good brief (objective, output format, boundaries) prevents duplicate and missing work. | Strong | [Context Folding](https://proceedings.mlr.press/v306/sun26x.html) (ICML 2026); [Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system); [Recursive Models](https://arxiv.org/html/2603.02112) (ICML 2026) |
| 5 | Unchecked parallel children amplify errors: 17.2x for independent agents versus 4.4x with centralized validation before aggregation. | Moderate | [Scaling Agent Systems](https://arxiv.org/html/2512.08296) (one study; I read the page up to its truncation) |
| 6 | Reads fan out, writes funnel. Parallel read-only children work; parallel writers fragment decisions and collide on files. | Moderate | Practitioner reports and docs, not controlled experiments: [Cognition](https://cognition.com/blog/multi-agents-working), [Codex](https://learn.chatgpt.com/docs/agent-configuration/subagents.md), [Claude Code](https://code.claude.com/docs/en/agent-teams) |
| 7 | Nobody trains the stop decision. A May 2026 survey found no RL method for it; every system relies on fixed caps, and decomposition quality is rarely scored directly (SERA's leaf-coverage signal is the exception). | Moderate | [Orchestration Traces survey](https://arxiv.org/pdf/2605.02801) (a taxonomy, not an experiment); [SERA](https://arxiv.org/abs/2610.04902v1) |
| 8 | Small models gain the most from recursion, but only where the work is parallel. Qwen3-4B went from 20% to 88% on hard synthetic tasks, yet ran about 18x slower on a sequential task. | Weak to moderate | [RAO](https://arxiv.org/html/2605.06639v1) (preprint, three benchmarks, one synthetic) |

**Adopt**

- Depth 1 by default, with branch-and-fold inside each worker. Allow depth 2 to 3 only behind an explicit, inherited budget.
- A split gate before every spawn: a clean dependency boundary, and a child that can run on a bounded summary of its prerequisites.
- A typed scope contract (goal, input references, output schema, acceptance rubric, boundaries, write permissions, remaining budget).
- Script-driven fan-out for wide, uniform work; a direct tool call for one to five children.
- Children write structured results to files and return a summary, so partial work survives an interruption.
- Central verification before aggregating any parallel results.

**Avoid**

- Pre-allocating a fixed agent topology instead of spawning on demand.
- Giving every child the spawn tool without a depth, count, and same-role-duplicate check.
- Parallel writers on the same files or decisions.
- Spawning a workaround child after a permission denial. Treat a denial as a stop signal.
- Judging a decomposition only by the final answer, or trusting a child's own report that it finished.
- Treating more agents as more intelligence. The measured result is more tokens and more coordination cost.

## TL;DR

In 2026, work divides into nested scopes when an agent treats "open a child scope" as an ordinary action, gives the child a bounded contract, and gets back only a folded result. The research has shifted from hand-built pipelines to policies that learn when to split, plus harness-enforced limits on how far they can go.

- **Decomposition is now an action, not a pipeline.** Agents call `launch_subagent(goal)`, `call`/`return`, or branch/fold from inside their own loop, and RL trains when to use it ([RAO, May 2026](https://arxiv.org/html/2605.06639v1); [Recursive Models, ICML 2026](https://arxiv.org/html/2603.02112); [Context Folding, ICML 2026](https://proceedings.mlr.press/v306/sun26x.html); [Kimi PARL, Aug 2026 rev.](https://arxiv.org/html/2602.02276)).
- **Split on dependency boundaries, not on size.** Decomposition helps sparse-dependency work and hurts tightly coupled, sequential work. Measured effects range from +80.8% to −70.0% versus a single agent ([Scaling Agent Systems, Apr 2026 v3](https://arxiv.org/abs/2512.08296); [When More Is Less, Sep 2026](https://arxiv.org/html/2609.19759)).
- **A scope is a contract.** Objective, inputs, output schema, boundaries, and increasingly a success rubric written by the parent at spawn time ([Anthropic, 2025](https://www.anthropic.com/engineering/multi-agent-research-system); [SERA, Oct 2026](https://arxiv.org/abs/2610.04902v1)).
- **Children return results, not transcripts.** The fold on return is what keeps each active context small. Context Folding reports up to 10x smaller active context at matched performance.
- **Wide fan-out works best from code.** Parents that write a script spawning N tasks beat one-tool-call-per-child on long-context aggregation ([RLM, Jan 2026](https://arxiv.org/html/2512.24601v2); [Recursive Agent Harnesses, Jun 2026](https://arxiv.org/html/2606.13643)).
- **Theory favors depth, practice caps it at 1 to 3.** Constant-depth recursion is provably no stronger than summarization, yet production defaults to one worker level because runaway recursion is a documented failure ([Claude Code issue #68110](https://github.com/anthropics/claude-code/issues/68110); [Zylos, Aug 2026](https://zylos.ai/research/2026-08-01-recursive-multi-agent-systems-depth-limits-production-risk/)).
- **Reads fan out, writes funnel.** Parallel read-only children are the pattern that works in production; parallel writers still fragment decisions ([Cognition, Apr 2026](https://cognition.com/blog/multi-agents-working); [Codex subagents docs](https://learn.chatgpt.com/docs/agent-configuration/subagents.md)).

## Key findings

### 1. Recursion is now a trainable policy action

The strongest 2026 results come from one model running at every node of a tree it builds itself.

- [Recursive Agent Optimization](https://arxiv.org/html/2605.06639v1) (CMU and Amazon, 7 May 2026) adds an async `launch_subagent(goal, ...)` call to a Python REPL. Each node's reward is its own success plus λ times its children's average success, which stops agents from spawning children just to collect a bonus. A Qwen3-4B recursive agent hit 88% on hard TextCraft-Synth tasks versus 20% for a single agent. On sequential DeepDive it was about 18x slower, so recursion pays only where the work is parallel.
- [Recursive Models for Long-Horizon Reasoning](https://arxiv.org/html/2603.02112) (TTIC, ICML 2026) gives the model two tools: `call` opens a fresh isolated context and `return` discards everything but the answer. Deep recursion needs exponentially less local context than chain-of-thought, while constant-depth recursion is no stronger than summarization. On 4×4 Go, the recursive model's active context peaked at 54 tokens against 16,356 for chain-of-thought.
- [Context Folding](https://proceedings.mlr.press/v306/sun26x.html) (ICML 2026, published 29 Sep 2026) does the same inside a single agent: branch into a sub-trajectory, then fold it into a short summary. FoldGRPO trains this with process rewards and matches baselines with up to 10x smaller active context.
- [Kimi K2.5 Agent Swarm / PARL](https://arxiv.org/html/2602.02276) (v2 stamped 7 Aug 2026) trains only the orchestrator, treating frozen subagents as environment. Its reward names the two failure modes to design against: **serial collapse** (never parallelizing) and **spurious parallelism** (spawning many children without real decomposition). It reports up to 4.5x lower latency on wide search.

### 2. Whether to split depends on dependency structure

Task size is a weak signal. Coupling is the strong one.

- [Towards a Science of Scaling Agent Systems](https://arxiv.org/abs/2512.08296) (Google and MIT, v3 8 Apr 2026) ran 260 configurations. Multi-agent results ranged from +80.8% on decomposable financial reasoning to −70.0% on sequential planning. Gains also saturate once the single-agent baseline is strong.
- [Rethinking Multi-Agent Collaboration: When More Is Less](https://arxiv.org/html/2609.19759) (17 Sep 2026) proposes SAIGE, which spawns a child only at a clean dependency boundary. A single agent stayed best on Terminal Bench 2.1 (76.71 vs 75.50). SAIGE won on AgentIF-OneDay (71.80 vs 53.57). Coupled tasks caused deadlocks in multi-agent setups; decomposable tasks caused premature termination in single agents.

### 3. A scope is a contract plus a fold

- Anthropic's research system requires each subagent brief to state an objective, output format, tool and source guidance, and task boundaries. Vague briefs produced duplicate and missing coverage, and early versions spawned 50 subagents for simple queries ([Anthropic, 13 Jun 2025](https://www.anthropic.com/engineering/multi-agent-research-system)).
- [Self-Evaluating Recursive Agents](https://arxiv.org/abs/2610.04902v1) (4 Oct 2026) has the parent write a weighted rubric for each subtask before delegating. The child trains against that rubric, and a separate leaf-coverage signal scores the decomposition itself. It gains +13.14 points on TextWorld-Sync over recursive baselines.
- [Task-Decoupled Planning](https://arxiv.org/html/2601.07577) (Jan 2026) gives each DAG node only its spec, its prerequisites' outcomes, and its own trace. Replanning stays local to the active node, cutting tokens by 70 to 82% versus Plan-and-Act.

### 4. Programmatic fan-out beats tool-call fan-out for wide work

- [Recursive Language Models](https://arxiv.org/html/2512.24601v2) (MIT, v2 28 Jan 2026) keep the input as a REPL variable and let the model write code that chunks, filters, and calls sub-LMs. GPT-5 as an RLM scored 58.0 on OOLONG-Pairs versus 0.1 for the base model. Cost has a long tail.
- [Recursive Agent Harnesses](https://arxiv.org/html/2606.13643) (PwC, 11 Jun 2026) makes the recursive unit a full harness. The parent writes an `asyncio.gather` script over `Task()` calls for wide work and uses a direct tool call for about one to five children. Default depth is 3. It reached 81.36% on Oolong-Synthetic with GPT-5, +9.61 over Codex on the same backbone.

### 5. Production systems cap depth and funnel writes

- Claude Code agent teams forbid nested teams and use a shared task list with dependencies. Its subagents can nest, to three layers below the main conversation by default. At the limit the Agent tool is withheld, so the subagent does the work itself and returns one summary. The CLAUDE\_CODE\_MAX\_SUBAGENT\_SPAWN\_DEPTH setting changes the limit, and 1 turns nesting off ([sub-agents docs](https://code.claude.com/docs/en/sub-agents.md)). The docs recommend 3 to 5 teammates and 5 to 6 tasks each ([Claude Code docs](https://code.claude.com/docs/en/agent-teams)).
- Codex caps open threads with `agents.max_concurrent_threads_per_session` and recommends parallel agents for read-heavy work ([Codex docs](https://learn.chatgpt.com/docs/agent-configuration/subagents.md)).
- Cognition calls the working pattern "map-reduce-and-manage": intelligence fans out, writes stay single-threaded ([Cognition, 22 Apr 2026](https://cognition.com/blog/multi-agents-working)).
- Unbounded recursion is a real incident class. One report saw 48+ concurrent agents and about 1.5M tokens for one research ask ([issue #68110](https://github.com/anthropics/claude-code/issues/68110)). Another reported 50+ nested levels ([Zylos, 1 Aug 2026](https://zylos.ai/research/2026-08-01-recursive-multi-agent-systems-depth-limits-production-risk/)).

## Competing approaches and tradeoffs

No approach wins everywhere. The choice turns on who decides to split (a planner up front, the running agent, or a trained policy) and what a child returns.

| Approach | Who decides the split | Typical depth | Strengths | Weaknesses | Examples |
| --- | --- | --- | --- | --- | --- |
| Learned recursive policy | One model at every node, trained with RL | 2 to 6 (capped in training) | Learns when to split; small models gain the most | Costly rollouts; subtasks mostly look like smaller copies of the parent | [RAO](https://arxiv.org/html/2605.06639v1), [SERA](https://arxiv.org/abs/2610.04902v1), [Recursive Models](https://arxiv.org/html/2603.02112) |
| In-agent branch and fold | The running agent, no separate workers | Nested branches | Up to 10x smaller active context; no coordination overhead | No parallelism; needs training to fold well | [Context Folding](https://proceedings.mlr.press/v306/sun26x.html) |
| Programmatic fan-out | Parent writes code that spawns N tasks | 1 to 3 | Scales to thousands of chunks; deterministic aggregation | Parent may skip spawning; long cost tail | [RLM](https://arxiv.org/html/2512.24601v2), [RAH](https://arxiv.org/html/2606.13643) |
| Trained orchestrator, frozen workers | Orchestrator policy only | 1 | Big latency wins on wide tasks; workers swappable | Needs anti-collapse and anti-spam rewards | [Kimi PARL](https://arxiv.org/html/2602.02276) |
| Up-front DAG with scoped replanning | Supervisor builds a dependency graph | 1, plus graph edits | Local replanning; 70 to 82% fewer tokens | Brittle if the first graph is wrong; granularity not tuned | [TDP](https://arxiv.org/html/2601.07577), [ReAcTree](https://arxiv.org/abs/2511.02424) |
| On-demand split at dependency boundaries | Agent spawns only when a clean boundary appears | 1 | Avoids losses on coupled tasks | Mispredicted boundaries cause deadlock | [SAIGE](https://arxiv.org/html/2609.19759) |
| Orchestrator-worker, prompted | Lead agent with effort-scaling rules | 1 | Simple; production-proven for research | Duplicate and missing coverage when briefs are vague | [Anthropic research](https://www.anthropic.com/engineering/multi-agent-research-system), [Codex](https://learn.chatgpt.com/docs/agent-configuration/subagents.md) |
| Peer team with shared task list | Lead creates tasks; peers self-claim | 1 (no nesting) | Dependencies tracked; peers can challenge each other | Higher token cost; task status can lag | [Claude Code agent teams](https://code.claude.com/docs/en/agent-teams) |
| Latent recursion | Agents pass hidden states, decode once | Rounds, not tree depth | 34.6 to 75.6% fewer tokens | Needs trained links and model access; opaque | [RecursiveMAS](https://recursivemas.github.io/) |

The main fault line is depth. Theory says only unbounded depth buys more power than summarization ([Recursive Models](https://arxiv.org/html/2603.02112)). Every production system and most papers cap depth at 1 to 3, and the one depth ablation I found, in SAIGE, scored depth 1 above depths 2 and 3 in every tested setting ([Zylos](https://zylos.ai/research/2026-08-01-recursive-multi-agent-systems-depth-limits-production-risk/) notes RAH has no depth ablation).

## Design patterns for TurboGoost

These ten patterns turn the findings into harness mechanics. Each names the source it rests on.

1. **Scope contract as a first-class object.** Every child scope gets a typed record: goal, input references (paths or IDs, not copies), output schema, acceptance rubric, boundaries, write permissions, and a remaining budget. Sources: [Anthropic brief fields](https://www.anthropic.com/engineering/multi-agent-research-system); [SERA rubrics](https://arxiv.org/abs/2610.04902); [RAH bounded context](https://arxiv.org/abs/2606.13643).
2. **Split gate before spawn.** Spawn only when the subtask can run on a bounded summary of its prerequisites and nothing upstream will change under it. Otherwise continue inline. Sources: [SAIGE](https://arxiv.org/abs/2609.19759); [Scaling Agent Systems](https://arxiv.org/abs/2512.08296).
3. **Branch-and-fold as the default, spawn as the upgrade.** Most nested scopes do not need a separate agent. Fold a sub-trajectory into a summary first; promote it to a parallel worker only when siblings are independent. Sources: [Context Folding](https://arxiv.org/abs/2510.11967); [RAO wall-clock results](https://arxiv.org/abs/2605.06639).
4. **Two spawn paths.** Use a direct tool call for one to five children. Use a generated script (map over N items, gather results) for wide fan-out. Source: [RAH](https://arxiv.org/abs/2606.13643).
5. **Budgets propagate down and are enforced by the harness.** Depth decrements per level; tokens and fan-out are split from the parent's allowance. Same-role duplicates are blocked at spawn. Prompts alone did not stop runaway trees. Sources: [issue #68110](https://github.com/anthropics/claude-code/issues/68110); [Zylos guardrails](https://zylos.ai/research/2026-08-01-recursive-multi-agent-systems-depth-limits-production-risk/).
6. **Results return as files plus a summary.** Children write structured output to a known path; the parent reads the summary and opens files only when needed. Partial results survive interruption. Sources: [RAH JSON records](https://arxiv.org/abs/2606.13643); [Zylos](https://zylos.ai/research/2026-08-01-recursive-multi-agent-systems-depth-limits-production-risk/).
7. **Reads fan out, writes funnel.** Parallel children are read-only by default. One owner per file or resource for writes. Sources: [Cognition](https://cognition.com/blog/multi-agents-working); [Codex docs](https://learn.chatgpt.com/docs/agent-configuration/subagents.md); [Claude Code file-ownership advice](https://code.claude.com/docs/en/agent-teams).
8. **Dependency graph with scoped replanning.** Keep scopes in a DAG. When a node fails or finds something new, replan that node, and let the supervisor edit only unfinished nodes. Source: [TDP](https://arxiv.org/abs/2601.07577). (Detail belongs to concept 5.)
9. **Effort scaling table in the planner.** Map task class to child count and tool-call budget, for example 1 agent for fact lookup, 2 to 4 for comparisons, 10+ only for broad research. Source: [Anthropic](https://www.anthropic.com/engineering/multi-agent-research-system).
10. **Anti-collapse and anti-spam checks.** Track serial collapse (never splits when it should) and spurious parallelism (splits with no real gain) as harness metrics. A permission denial stops the branch instead of spawning a workaround child. Sources: [Kimi PARL](https://arxiv.org/abs/2602.02276); [Zylos](https://zylos.ai/research/2026-08-01-recursive-multi-agent-systems-depth-limits-production-risk/).

## Overlaps with the other seven concepts

| Concept | Where it touches decomposition |
| --- | --- |
| 2. Context isolation | The fold on return and the bounded child context are the same mechanism seen from two sides ([Recursive Models](https://arxiv.org/abs/2603.02112), [Context Folding](https://arxiv.org/abs/2510.11967), [RAH](https://arxiv.org/abs/2606.13643)). |
| 3. Adaptive orchestration | [TDP](https://arxiv.org/abs/2601.07577)'s supervisor edits unfinished DAG nodes at runtime; agent teams unblock dependents automatically. |
| 4. Dynamic delegation | TaReD splits tasks along a tool-capability hierarchy, so the shape of the tree follows which tools each level needs ([TaReD, Oct 2026](https://arxivsignals.io/papers/2610.11268)). |
| 5. Evidence-driven replanning | Scoped replanning keeps a discovery from invalidating sibling scopes ([TDP](https://arxiv.org/abs/2601.07577)). |
| 6. Verification and escalation | Parent-written rubrics ([SERA](https://arxiv.org/abs/2610.04902)) and the MAST finding that 23.5% of multi-agent failures are verification failures ([MAST, Oct 2025 v3](https://arxiv.org/html/2503.13657v3)). |
| 7. Harness-model interaction | Recursion lifts small models most: Qwen3-4B in [RAO](https://arxiv.org/abs/2605.06639), the fine-tuned 8B [RLM](https://arxiv.org/abs/2512.24601) (+28.3% on average), and a 3B SAT solver at 64% on unseen hard instances. |
| 8. Intent preservation | Recursive Models prepends the root problem to every child; MAST lists task-spec violations at 11.8% and task derailment at 7.4%. |

## Open questions

- **Does depth beyond 1 pay on natural tasks?** Theory says yes. The one ablation found ([SAIGE](https://arxiv.org/abs/2609.19759), one backbone and one harness) says no: depth 1 beat depths 2 and 3 in every tested setting, with fewer tokens. [RAH](https://arxiv.org/abs/2606.13643) does not ablate depth, and none controls compute across depths.
- **How should a scope decide to stop splitting?** A May 2026 survey found no explicit RL method for the stop decision in an 84-paper pool ([Orchestration Traces survey](https://arxiv.org/pdf/2605.02801)). [RAO](https://arxiv.org/abs/2605.06639), [RAH](https://arxiv.org/abs/2606.13643), and [SAIGE](https://arxiv.org/abs/2609.19759) all rely on fixed caps.
- **Can we predict dependency boundaries reliably?** SAIGE's wins depend on it, and wrong predictions cause deadlocks.
- **How do we decompose into different kinds of work?** RAO's subtasks mostly mirror the parent; retrieval, verification, and debugging children are future work.
- **How do we score a decomposition directly?** SERA's leaf-coverage signal is the only direct measure found; most systems judge only the final answer.
- **How do we control cost tails?** RLM median cost is low but some runs cost far more than any base query; agent teams scale tokens linearly with members.
- **What should TurboGoost's default depth be?** The evidence supports depth 1 with branch-and-fold inside each worker, with depth 2 to 3 only behind an explicit budget.

## Needs further review

Every item below is unverified or only partly verified. Nothing here changes the lessons above, but check these before building on them. Star counts and benchmark numbers were never re-run or re-measured.

| Item | What is unverified | Check needed |
| --- | --- | --- |
| Star counts for all 11 repos | Read from cached page captures dated 20 Sep to 6 Dec 2026, not live | Re-read each repo's live star count; update the table |
| [Scaling Agent Systems](https://arxiv.org/abs/2512.08296) (17.2x vs 4.4x error amplification, 45% threshold, −39% to −70%) | I read the HTML only up to its truncation (about 100k of 120k characters). The numbers come from that partial read | Read the full paper; confirm how "trace-level error amplification" and the 45% threshold are defined |
| [SAIGE](https://arxiv.org/abs/2609.19759) depth ablation | Tables read from an excerpt that lost the default-setting markup; one backbone (DeepSeek-V4-Pro) and one harness (Codex CLI); second table's benchmark not named in the excerpt | Read the full ablation section; identify the benchmark behind the second table; ideally replicate on another backbone |
| [RLM](https://arxiv.org/abs/2512.24601), [RAO](https://arxiv.org/abs/2605.06639), [Recursive Models](https://arxiv.org/abs/2603.02112), [RAH](https://arxiv.org/abs/2606.13643), [Kimi K2.5](https://arxiv.org/abs/2602.02276) | Each fetch covered about the first 100k of roughly 120k characters; appendices and final sections unread. Kimi's subagent and step limits (Appendix E.8) were not seen | Read the remainder of each, starting with Kimi Appendix E.8 and RAO's limitations |
| [Orchestration Traces survey](https://arxiv.org/abs/2605.02801) | Read only the spawn and stop sections of a partial text; "no RL method for stopping" is the authors' claim about their 84-paper pool as of 4 May 2026 | Search for stop-decision work published after May 2026 |
| Venue unconfirmed: RAO, TaReD, TDP, ReAcTree, Scaling Agent Systems | Their arXiv pages list no venue or comments field | Check OpenReview, DBLP, or the authors' pages |
| Venue unchecked: SERA, SAIGE, RAH | I did not open their arXiv abstract pages | Open the three abstract pages and check comments and journal fields |
| [Recursive Models](https://arxiv.org/abs/2603.02112) and [RecursiveMAS](https://arxiv.org/abs/2604.25917) venues and dates | Venue taken from the page or project site; Recursive Models page showed no date | Confirm in the ICML 2026 and NeurIPS 2026 proceedings |
| [Task-Decoupled Planning](https://arxiv.org/abs/2601.07577) date | Page showed no date; "2026-01" is inferred from the arXiv ID | Confirm the submission date on the abstract page |
| [TaReD](https://arxiv.org/abs/2610.11268) results | The "+40 points" figure comes from the abstract; baselines are not named there | Read the paper and its [code](https://github.com/WeiXiang-Mao/TaReD) |
| [MAST](https://arxiv.org/abs/2503.13657) percentages | Read from a partial page (about 100k of 120k characters) | Verify the category totals against the full paper |
| Benchmark numbers in general | All author-reported; none reproduced. [RAH](https://arxiv.org/abs/2606.13643) baselines were copied from another paper, and its cost and latency were not measured | Treat as indicative; re-run on TurboGoost's own tasks |
| Repo code | I read only READMEs and repo pages, never the code. Open questions: whether [deepagents](https://github.com/langchain-ai/deepagents) subagents can nest, whether [OpenHands](https://github.com/OpenHands/OpenHands) has built-in delegation, [rlm](https://github.com/alexzhang13/rlm)'s default `max_depth`, and the [claude-code](https://github.com/anthropics/claude-code) license | Read the source or docs for each |
| Vendor docs ([Claude Code sub-agents](https://code.claude.com/docs/en/sub-agents.md), [agent teams](https://code.claude.com/docs/en/agent-teams), [Codex](https://learn.chatgpt.com/docs/agent-configuration/subagents.md)) | Undated pages; the sub-agents page was read up to its last 13k characters (the fork section is incomplete); the Codex page said nothing on depth limits | Note version numbers; read the fork section; find Codex's depth setting |
| Runaway-recursion reports [#68110](https://github.com/anthropics/claude-code/issues/68110) and [#68619](https://github.com/anthropics/claude-code/issues/68619) | No filing dates or maintainer responses visible; unreproduced | Check status and fix version on GitHub; test whether the documented depth limit of 3 binds |
| [Zylos analysis](https://zylos.ai/research/2026-08-01-recursive-multi-agent-systems-depth-limits-production-risk/) | Secondary source with no named author; guardrails are its judgment, not experiments | Treat as opinion; seek primary evidence |
| [Anthropic research system post](https://www.anthropic.com/engineering/multi-agent-research-system) | Published 13 Jun 2025; page metadata shows a 2026 modification | Check whether numbers (4x, 15x tokens; 90.2%) changed |
| Comparison table and "Adopt / Avoid" lists | The depth and strengths columns are my synthesis, not reported by the sources | Review with the team before treating them as requirements |

## Annotated sources

All sources were opened for this review. Dates are publication or latest-version dates. Newest first.

| Date | Source | Type | Why it matters |
| --- | --- | --- | --- |
| 2026-10-08 | [TaReD: Tool-Aware Recursive Decomposition](https://arxivsignals.io/papers/2610.11268) | Paper | Splits along a tool-capability hierarchy; reports up to +40 points task success. Baselines not named in the abstract; code is on GitHub (WeiXiang-Mao/TaReD). |
| 2026-10-04 | [Self-Evaluating Recursive Agents (SERA)](https://arxiv.org/abs/2610.04902v1) | Paper | Parent writes per-subtask rubrics; leaf-coverage reward scores decomposition. |
| 2026-09-29 | [Scaling Long-Horizon Agent via Context Folding](https://proceedings.mlr.press/v306/sun26x.html) | ICML 2026 | Branch and fold inside one agent; up to 10x smaller active context. |
| 2026-09-17 | [Rethinking Multi-Agent Collaboration: When More Is Less (SAIGE)](https://arxiv.org/html/2609.19759) | Paper | Spawn only at dependency boundaries; single agent still wins on coupled tasks. |
| 2026-08-07 | [Kimi K2.5 / Agent Swarm (PARL)](https://arxiv.org/html/2602.02276) | Tech report v2 | Trained orchestrator; names serial collapse and spurious parallelism. |
| 2026-08-01 | [Recursive Multi-Agent Systems: depth limits and production risk](https://zylos.ai/research/2026-08-01-recursive-multi-agent-systems-depth-limits-production-risk/) | Industry analysis | Guardrail list; documents runaway nesting incidents. Secondary source. |
| 2026-06-11 | [Recursive Agent Harnesses](https://arxiv.org/html/2606.13643) | Paper | Full-harness recursion; code fan-out vs tool-call spawning; depth 3 default. |
| 2026-05-07 | [Recursive Agent Optimization](https://arxiv.org/html/2605.06639v1) | Paper | RL for `launch_subagent`; delegation bonus; strong small-model gains. |
| 2026-05-04 | [RL for Multi-Agent Systems through Orchestration Traces](https://arxiv.org/pdf/2605.02801) | Survey | Frames when-to-spawn and when-to-stop as learnable decisions; finds no RL method for stopping. |
| 2026-04-22 | [Multi-Agents: What's Actually Working](https://cognition.com/blog/multi-agents-working) | Lab blog | Map-reduce-and-manage; writes single-threaded. |
| 2026-04-08 | [Towards a Science of Scaling Agent Systems](https://arxiv.org/abs/2512.08296) | Paper v3 | 260 configs; +80.8% to −70.0% depending on task structure. |
| 2026 (NeurIPS) | [Recursive Multi-Agent Systems (RecursiveMAS)](https://recursivemas.github.io/) | Paper | Recursion in latent space; large token savings. Exotic for a harness. |
| 2026 (ICML) | [Recursive Models for Long-Horizon Reasoning](https://arxiv.org/html/2603.02112) | Paper | `call`/`return` theory; depth matters, constant depth does not beat summarization. |
| 2026-02-10 | [ReAcTree](https://arxiv.org/abs/2511.02424) | Paper v2 | Agent trees with control-flow nodes; 61% vs 31% for ReAct on WAH-NL. |
| 2026-01-28 | [Recursive Language Models](https://arxiv.org/html/2512.24601v2) | Paper v2 | Context as a REPL variable; code-driven sub-calls; inputs past 10M tokens. |
| 2026-01 | [Task-Decoupled Planning](https://arxiv.org/html/2601.07577) | Paper | DAG of scoped nodes; local replanning; big token savings. |
| 2026 (current) | [Claude Code agent teams docs](https://code.claude.com/docs/en/agent-teams) | Framework docs | Shared task list with dependencies; no nested teams; sizing guidance. |
| 2026 (current) | [Codex subagents docs](https://learn.chatgpt.com/docs/agent-configuration/subagents.md) | Framework docs | Thread caps; read-heavy parallelism guidance. |
| 2026 (undated) | [Claude Code issue #68110](https://github.com/anthropics/claude-code/issues/68110) | Bug report | 48+ agents, about 1.5M tokens from unbounded sub-agent recursion. A second report, #68619 (v2.1.177), describes 50+ nested levels and 1.2M+ tokens in about 30 minutes. Neither page shows a maintainer response, and neither is independently reproduced. |
| 2025-10-26 | [Why Do Multi-Agent LLM Systems Fail? (MAST)](https://arxiv.org/html/2503.13657v3) | Paper v3 | Failure taxonomy across 1,642 traces. |
| 2025-06-13 | [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) | Lab blog | Effort scaling rules; brief fields; decomposition failure modes. |

### High-star GitHub repositories

Star counts come from page captures dated 20 Sep to 6 Dec 2026, so treat them as approximate. Sorted by stars.

| Repo | Stars | License | What it shows about decomposition |
| --- | --- | --- | --- |
| [anthropics/claude-code](https://github.com/anthropics/claude-code) | 158.3k | See repo `LICENSE.md` | Home of the subagent and agent-team behavior cited above, and of runaway-recursion issue #68110. The README itself says nothing about subagents. |
| [openai/codex](https://github.com/openai/codex) | 133.8k | Apache-2.0 | Codex CLI. Subagent behavior is documented separately ([docs](https://learn.chatgpt.com/docs/agent-configuration/subagents.md)), not in the README. |
| [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | 94.0k | MIT | Runs multiple agents through an Agent Server. The README does not confirm built-in delegation. |
| [bytedance/deer-flow](https://github.com/bytedance/deer-flow) | 84.8k | MIT | Long-running harness with sandboxes, memory, skills, and subagents. The README gives no detail on planner structure or depth. |
| [microsoft/autogen](https://github.com/microsoft/autogen) | 61.8k | MIT (code), CC-BY-4.0 (docs) | Archived and no longer maintained; the README points new projects to Microsoft Agent Framework. A cautionary data point: popularity does not mean the pattern endures. |
| [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | 60.6k | MIT | Hierarchical process: an auto-assigned manager delegates to agents and validates results. Matches the "Orchestrator-worker, prompted" row in the comparison table. |
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | 44.0k | MIT | Graph runtime. Branching and subgraphs are the building blocks for nested scopes. |
| [langchain-ai/deepagents](https://github.com/langchain-ai/deepagents) | 31.1k | MIT | Subagents with isolated context windows; any LangGraph graph can be a subagent. The README does not say whether subagents can nest. |
| [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | 30.4k | MIT | Handoffs and agents-as-tools as the two delegation primitives. |
| [huggingface/smolagents](https://github.com/huggingface/smolagents) | 30.3k | Apache-2.0 | Code-writing agents and multi-agent hierarchies. Its claim of about 30% fewer steps from code actions supports the programmatic fan-out pattern. |
| [alexzhang13/rlm](https://github.com/alexzhang13/rlm) | 5.6k | MIT | Reference implementation of Recursive Language Models. Recursive sub-calls via `rlm_query` and `rlm_query_batched`, with `max_concurrent_subcalls` bounding fan-out. A max\_depth above 1 enables recursion; at the limit a child becomes a plain LM call. No default is documented. The default local REPL runs code unsandboxed and is flagged as unsafe for production. |
| [sunnweiwei/FoldAgent](https://github.com/sunnweiwei/FoldAgent) | 201 | Apache-2.0 | Open re-implementation of Context Folding with RL training code. The README warns it may differ from the paper's code. |

The high-star repos are mostly general agent frameworks. The repos that implement recursion itself (RLM, FoldAgent) are small. The research ideas have not yet reached the big frameworks, which cap depth and fan-out instead.

### Peer-reviewed work

The main findings above lean on arXiv preprints. These are the sources with a confirmed venue, plus papers found in this pass.

| Venue | Paper | Why it matters |
| --- | --- | --- |
| ICML 2026 | [Scaling Long-Horizon Agent via Context Folding](https://proceedings.mlr.press/v306/sun26x.html) | Branch and fold with RL; 10x smaller active context. Already cited above. |
| ICML 2026 | [Recursive Models for Long-Horizon Reasoning](https://arxiv.org/html/2603.02112) | Theory of `call`/`return` recursion. Venue as stated on the paper page. |
| NeurIPS 2026 | [Recursive Multi-Agent Systems](https://recursivemas.github.io/) | Latent-space recursion. Venue as stated on the project page. |
| NeurIPS 2026 | [Recursive Language Models](https://neurips.cc/virtual/2026/poster/154541) | Confirmed on the conference page as a poster, session of 10 Dec 2026. |
| ICLR 2026 | [CoAct-1: Computer-Using Multi-Agent System with Coding Actions](https://proceedings.iclr.cc/paper_files/paper/2026/file/ce65173b994cf7c925c71b482ee14a8d-Paper-Conference.pdf) | An orchestrator splits the goal and routes each subtask to a GUI operator or a code-writing programmer. Each executor's memory is cleared after its subtask. 60.76% on OSWorld versus 55.98% for the best compared baseline; ablation shows the combination beats either executor alone (35.73% and 50.68%). |
| ICLR 2026 | [When Does Divide and Conquer Work for Long Context LLM?](https://proceedings.iclr.cc/paper_files/paper/2026/file/8d260043c9b1f0c0a97d0e1d5c225795-Paper-Conference.pdf) | A planner, workers, and a manager. Models error as task noise (cross-chunk dependencies), model noise (long-input degradation), and aggregator noise. Chunking wins when model noise dominates, which gives a principled version of the "split only on weak coupling" rule. |
| Findings of ACL 2026 | [From Coarse to Fine: Self-Adaptive Hierarchical Planning for LLM Agents](https://aclanthology.org/2026.findings-acl.77.pdf) | AdaPlan-H learns how many plan levels a task needs. On ALFWorld (seen), fixed 1, 2, and 3-level plans scored 0.257, 0.529, and 0.500; the adaptive planner scored 0.543. Direct evidence that the right granularity varies by task. |
| INLG 2026 | [Hierarchical Experience Memory for Multi-Agent Task Planning](https://aclanthology.org/2026.inlg-long.31/) | A meta-agent splits queries into subtasks, with memory of past good and bad decompositions. Small evaluation (150 training examples) and no baseline comparison on the page, so weak evidence. |
| ICLR 2026 | [ATLAS: Constraints-Aware Multi-Agent Collaboration for Travel Planning](https://proceedings.iclr.cc/paper_files/paper/2026/file/6c78ae0c1140902bf3a430b1725bcc4e-Paper-Conference.pdf) | Role-split pipeline, not a true hierarchy. Included only as a contrast case: fixed roles with a re-search loop rather than dynamic nesting. |

Not peer-reviewed as far as I could confirm: RAO, RAH, SERA, SAIGE, TaReD, TDP, ReAcTree, and Scaling Agent Systems. The arXiv pages for RAO, TaReD, TDP, ReAcTree, and the scaling study list no venue or comments field. I did not check the abstract pages for SERA, SAIGE, or RAH. Treat all eight as preprints.

Not used: a Feb 2026 preprint on adaptive decomposition for ALFRED ([Preprints.org](https://www.preprints.org/manuscript/202602.1841)) is not peer-reviewed and gives no variance. LangChain Deep Agents v0.5 (7 Apr 2026) adds async subagents but says nothing about nesting ([post](https://www.langchain.com/blog/deep-agents-v0-5)).

### Link index

Direct links for every paper and repository cited in this doc.

| Item | Link |
| --- | --- |
| Recursive Language Models (Zhang, Kraska, Khattab) | [arXiv 2512.24601](https://arxiv.org/abs/2512.24601) · [NeurIPS 2026 poster](https://neurips.cc/virtual/2026/poster/154541) |
| Recursive Agent Optimization (RAO) | [arXiv 2605.06639](https://arxiv.org/abs/2605.06639) |
| Recursive Models for Long-Horizon Reasoning | [arXiv 2603.02112](https://arxiv.org/abs/2603.02112) |
| Context Folding | [arXiv 2510.11967](https://arxiv.org/abs/2510.11967) · [ICML 2026 (PMLR)](https://proceedings.mlr.press/v306/sun26x.html) |
| Kimi K2.5 / Agent Swarm | [arXiv 2602.02276](https://arxiv.org/abs/2602.02276) |
| Recursive Agent Harnesses (RAH) | [arXiv 2606.13643](https://arxiv.org/abs/2606.13643) |
| Self-Evaluating Recursive Agents (SERA) | [arXiv 2610.04902](https://arxiv.org/abs/2610.04902) |
| When More Is Less (SAIGE) | [arXiv 2609.19759](https://arxiv.org/abs/2609.19759) |
| TaReD | [arXiv 2610.11268](https://arxiv.org/abs/2610.11268) |
| Towards a Science of Scaling Agent Systems | [arXiv 2512.08296](https://arxiv.org/abs/2512.08296) |
| Why Do Multi-Agent LLM Systems Fail? (MAST) | [arXiv 2503.13657](https://arxiv.org/abs/2503.13657) |
| Task-Decoupled Planning (TDP) | [arXiv 2601.07577](https://arxiv.org/abs/2601.07577) |
| ReAcTree | [arXiv 2511.02424](https://arxiv.org/abs/2511.02424) |
| RL for Multi-Agent Systems through Orchestration Traces | [arXiv 2605.02801](https://arxiv.org/abs/2605.02801) |
| RecursiveMAS | [arXiv 2604.25917](https://arxiv.org/abs/2604.25917) · [project page](https://recursivemas.github.io/) |
| CoAct-1 | [ICLR 2026 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/ce65173b994cf7c925c71b482ee14a8d-Paper-Conference.pdf) |
| When Does Divide and Conquer Work for Long Context LLM? | [ICLR 2026 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/8d260043c9b1f0c0a97d0e1d5c225795-Paper-Conference.pdf) |
| ATLAS | [ICLR 2026 PDF](https://proceedings.iclr.cc/paper_files/paper/2026/file/6c78ae0c1140902bf3a430b1725bcc4e-Paper-Conference.pdf) |
| From Coarse to Fine (AdaPlan-H) | [Findings of ACL 2026 PDF](https://aclanthology.org/2026.findings-acl.77.pdf) |
| Hierarchical Experience Memory | [INLG 2026](https://aclanthology.org/2026.inlg-long.31/) |
| anthropics/claude-code | [GitHub](https://github.com/anthropics/claude-code) |
| openai/codex | [GitHub](https://github.com/openai/codex) |
| OpenHands/OpenHands | [GitHub](https://github.com/OpenHands/OpenHands) |
| bytedance/deer-flow | [GitHub](https://github.com/bytedance/deer-flow) |
| microsoft/autogen | [GitHub](https://github.com/microsoft/autogen) |
| crewAIInc/crewAI | [GitHub](https://github.com/crewAIInc/crewAI) |
| langchain-ai/langgraph | [GitHub](https://github.com/langchain-ai/langgraph) |
| langchain-ai/deepagents | [GitHub](https://github.com/langchain-ai/deepagents) |
| openai/openai-agents-python | [GitHub](https://github.com/openai/openai-agents-python) |
| huggingface/smolagents | [GitHub](https://github.com/huggingface/smolagents) |
| alexzhang13/rlm | [GitHub](https://github.com/alexzhang13/rlm) |
| sunnweiwei/FoldAgent | [GitHub](https://github.com/sunnweiwei/FoldAgent) |
| WeiXiang-Mao/TaReD | [GitHub](https://github.com/WeiXiang-Mao/TaReD) |
