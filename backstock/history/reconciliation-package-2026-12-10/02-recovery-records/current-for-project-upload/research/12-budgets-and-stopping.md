# Budgets and stopping: research

Research as of Dec 9, 2026. Question: how are token, cost and time limits allocated, and how does the system decide it is done or should give up?

## Short answer

Treat a budget as a hierarchical, multi-dimensional contract (tokens, tool calls, dollars, wall-clock time) that a parent issues to each child, and treat stopping as its own explicit decision with typed outcomes. Three findings carry most of the weight:

1. **Showing the model its remaining budget helps, but only as a soft signal.** Budget-aware agents stop for fewer wrong reasons and spend more efficiently ([BATS, Aug 2026](https://arxiv.org/html/2511.17006v2); [Anthropic task budgets](https://platform.claude.com/docs/en/build-with-claude/task-budgets), beta). Soft signals can be overshot, so a hard cap must sit behind them.
2. **Hard caps are blunt and late.** The Claude Agent SDK's `max_turns` and `max_budget_usd` fire after the fact, can overshoot by one response plus any running subagents, and return no final result when hit ([Agent SDK docs](https://code.claude.com/docs/en/agent-sdk/agent-loop)).
3. **"Done" is the least solved part.** Calibrated early stopping works for math-style reasoning with a checkable signal and fails to certify on harder sets ([Jul 2026](https://arxiv.org/html/2606.30852v2)). A May 2026 post, relaying a survey, says no RL method exists for the multi-agent stopping decision ([weak evidence, see sources](https://vanshverma.com/notes/multiagent-stopping-decision)).

**Recommendation for TurboGoost:** parent-allocated budgets with a reserve, a budget countdown shown to every agent, hard enforcement in the harness, and a stop controller that always ends in one of a few typed terminal states with a partial-result handoff.

## Critical lessons and patterns

Evidence strength: **Strong** = primary docs or code, or measured in a paper with a benchmark. **Moderate** = a paper with narrow scope or the authors' own implementation. **Weak** = vendor or blog guidance with no measurement.

### Must-know lessons

| # | Lesson | Evidence | Source |
| --- | --- | --- | --- |
| 1 | A budget stop that throws away the work is the worst failure. Hitting a cap returns no result in the Claude Agent SDK, ends a child as non-resumable in Codewhale, and silently clips its report to 4,000 characters. | Strong (docs and a closed issue) | [Agent SDK](https://code.claude.com/docs/en/agent-sdk/agent-loop), [Codewhale #7434](https://github.com/codewhale-hq/Codewhale/issues/7434) |
| 2 | Hard caps overshoot. Spend passes the cap by one response plus running subagents, and LiteLLM spend can lag about 20 seconds in the database. Set caps with headroom and reserve budget for wrap-up. | Strong | [Agent SDK](https://code.claude.com/docs/en/agent-sdk/agent-loop), [LiteLLM docs](https://docs.litellm.ai/docs/proxy/users) |
| 3 | Soft budget awareness works, and it fixes early stopping as well as overspending. Plain agents quit with budget left. | Moderate (search tasks, one lab) | [BATS](https://arxiv.org/html/2511.17006v2) |
| 4 | Budget enforcement that fails open is a hidden risk. LiteLLM's `max_budget` fails open without its database, and `disable_budget_reservation` lets concurrent requests overshoot. | Strong (docs) | [LiteLLM docs](https://docs.litellm.ai/docs/proxy/users) |
| 5 | Stopping needs its own signal. Calibrated stopping works on math with a checkable answer, and certifies nothing on AIME or GPQA. Whether early exit saves money depends on cache behavior, from 32% saved to 121% extra. | Moderate | [Jul 2026](https://arxiv.org/html/2606.30852v2), [ICML 2026](https://arxiv.org/html/2602.03814v2) |
| 6 | More agents is not more capability at equal budget. Delegation pays only when a bounded summary can carry the dependency. | Moderate (two benchmarks, one new method) | [Tran and Kiela](https://arxiv.org/html/2604.02460v1), [SAIGE](https://arxiv.org/html/2609.19759) |
| 7 | Frameworks differ wildly on defaults and on what happens at the limit: raise, stop quietly, one final call, or hand to a handler. | Strong for the OpenAI SDK (code), moderate for the rest (a blog) | [OpenAI Agents SDK source](https://raw.githubusercontent.com/openai/openai-agents-python/main/src/agents/run.py), [LeanOps](https://leanopstech.com/blog/ai-agent-max-turns/) |
| 8 | Scheduled reallocation of budget did not help in the one study that tried it. Reallocate on discovery events. | Moderate (one paper, small benchmarks) | [ZEBRA](https://arxiv.org/pdf/2605.20485) |

### Patterns to adopt

- **Budget contract per scope, children sum to at most the parent minus a reserve.** ([Agent Contracts](https://arxiv.org/pdf/2601.08815), moderate.)
- **Soft countdown plus hard external cap.** Neither alone is enough (lessons 2 and 3).
- **Typed stop reasons with a checkpoint and partial-result handoff.** Labels such as done\_verified, budget\_exhausted, no\_progress, max\_iterations and human\_abort make exits observable ([Agent Native, Jul 2026](https://www.agentnative.dev/patterns/agent-loop-termination-pattern), weak: guidance only). Reserve about 5% of budget for the wrap-up summary ([Cycles, Apr 2026](https://runcycles.io/blog/when-budget-runs-out-graceful-degradation-patterns-for-ai-agents), weak: vendor, no measurements).
- **Handler at the limit, not an exception.** The OpenAI Agents SDK lets a registered error handler turn `max_turns` into a validated final output, which is the closest existing code to lesson 1's fix.
- **Degrade before stopping.** Step down model tier, narrow tools to read-only, queue deferrable work, then summarize and stop (Cycles, weak).
- **Separate verifier and stop controller from the working agent.**

### Patterns to avoid

- **A single global turn cap as the only control.** It ignores cost and progress, and the defaults span 5 to 10,007.
- **A cap that returns an error with no payload.**
- **Silent truncation of child results.** If compression is needed, label it, state the size lost, and keep the full transcript retrievable.
- **Fail-open budget checks and per-instance counters.** Shared spend counters need shared state.
- **Letting the working agent decide it is finished with no check.**
- **Reallocation on a timer.**

Lessons 1, 2 and 4 come from reading docs and one issue thread; I have not run any of these systems. TurboGoost should test its own caps for overshoot.

## Key findings

**Allocation**

- **Budgets are multi-dimensional and conserved down the tree.** The Agent Contracts paper defines a contract with resource bounds (tokens, API calls, iterations, searches, time, cost), requires child budgets to sum to at most the parent's, and suggests a 10 to 15% reserve. Every contract ends in exactly one terminal state: fulfilled, violated, expired or terminated. In the authors' small experiments (one model family, own implementation) token use fell 90% on code review at a statistically insignificant success drop (52.9% vs 60.0%), and a runaway agent was halted at 56K against a 40K budget ([Ye and Tan, early 2026](https://arxiv.org/pdf/2601.08815); no explicit date on the page).
- **The Agent SDK already enforces this shape for dollars.** The `max_budget_usd` cap counts subagent spend, blocks new subagents once reached, and stops background ones. It is checked after each response, so spend can pass the cap by one response plus running subagents ([docs](https://code.claude.com/docs/en/agent-sdk/agent-loop)).
- **Effort scaling by task size is a proven prompt-level allocator.** Anthropic's research system embeds rules such as 1 agent with 3 to 10 tool calls for simple fact-finding, 2 to 4 subagents for comparisons, and 10+ for complex research. Token use alone explained about 80% of BrowseComp variance, and multi-agent runs cost about 15x a chat ([Jun 2025, page modified Oct 2026](https://www.anthropic.com/engineering/multi-agent-research-system)).
- **More agents at an equal token budget do not help on multi-hop reasoning.** Single-agent systems matched or beat multi-agent ones at equal thinking-token budgets, with diminishing returns above roughly 1,000 to 2,000 tokens ([Tran and Kiela, Apr 2026](https://arxiv.org/html/2604.02460v1); limited to two benchmarks).

**Budget awareness**

- **Agents without budget awareness hit a ceiling.** Raising a tool-call budget alone did not help; a plug-in Budget Tracker showing used and remaining calls matched ReAct at 100 calls using a budget of 10 on BrowseComp (12.8% vs 12.6%), with about 40% fewer search calls and 31% lower cost. The fuller BATS method adds a verifier that labels each answer SUCCESS, CONTINUE or PIVOT ([Google, v2 Aug 2026](https://arxiv.org/html/2511.17006v2)).
- **Budget can steer search, not just cap it.** Budget-Aware Value Tree search shifts from broad exploration to greedy exploitation as the remaining ratio falls, and forces an answer when the tool budget hits zero or the token ratio reaches 0.2. At 5 tool calls it scored 0.338 EM, against 0.334 for a parallel-sampling baseline at 20 calls ([Li et al., 2026](https://arxiv.org/html/2603.12634v1); four multi-hop QA sets only).
- **Anthropic ships this as a beta API feature.** `task_budget` (minimum 20,000 tokens) injects a countdown marker the model alone can see. It is an advisory soft hint across the whole loop, not a cap, and `max_tokens` stays the hard per-request limit. Effort tunes depth while task budgets tune breadth ([docs](https://platform.claude.com/docs/en/build-with-claude/task-budgets)). It is not available in Claude Code and not on several model versions.

**Stopping**

- **Frameworks disagree widely on loop limits.** Defaults listed in a July 2026 comparison: OpenAI Agents SDK `max_turns` 10, LangGraph `recursion_limit` 10,007, CrewAI `max_iter` 20 to 25, Mastra `maxSteps` 5, Claude Agent SDK unlimited. Behavior at the limit also differs (raise, stop quietly, or one final call). Only the Claude SDK has a built-in dollar cap ([LeanOps, Jul 2026](https://leanopstech.com/blog/ai-agent-max-turns/); third-party blog, each default links to project docs).
- **Stopping early is also a failure mode.** Plain ReAct agents often stop with budget left because they believe they have an answer or are stuck ([BATS](https://arxiv.org/html/2511.17006v2)). Anthropic names the opposite failures: 50 subagents for a simple query, endless searching for nonexistent sources, and continuing after enough results.
- **Calibrated stopping has guarantees but narrow scope.** Conformal Thinking picks stop thresholds so that the early-stop error rate stays under a target with high probability, using a two-sided rule (stop when confident, stop when confidence stalls). It was tested only on math and science reasoning ([Wang et al., ICML 2026](https://arxiv.org/html/2602.03814v2)).
- **Learned stopping wins only in some regimes.** A cost-aware study found learned stopping saves 33.8 to 51.4% of tokens on free-form math, scalar confidence exits win on MMLU-Pro, and AIME and GPQA allow no certifiable aggressive policy. The same policy saves 32.2% of tokens with KV-cache forking but costs 120.9% extra under black-box repeated prefilling, so serving infrastructure decides whether it pays ([Dong, Qin and Shah, Jul 2026](https://arxiv.org/html/2606.30852v2)).
- **Load-aware stopping is an untested idea.** One post argues the stop decision should see queue depth and prefill latency. Its numbers are illustrative, not measured ([May 2026](https://vanshverma.com/notes/multiagent-stopping-decision)).

**Allocation across agents (newest work, H2 2026)**

- **A router can spend the budget as it builds the agent graph.** MeterRouter gives each query a dollar budget, feeds the remaining budget into every role and model choice, only scores affordable models, and can choose to stop adding agents. The authors report comparable accuracy at 82% lower cost than the strongest multi-agent router ([Xu et al., 25 Nov 2026](https://arxiv.org/html/2611.34327v1); limitations not read).
- **Splitting budget across pipeline phases works once, up front.** ZEBRA estimates a utility curve per phase and water-fills the budget, keeping 92 to 94% of unconstrained quality on APPS. Estimating the curves costs about 33% of the budget, and mid-run reallocation did not help ([Hamri and Talgam-Cohen, 2026](https://arxiv.org/pdf/2605.20485); mostly gpt-4o, small benchmarks, no date shown).
- **Delegating costs tokens, so delegate only when a bounded summary covers the dependency.** SAIGE spawns a subagent only at a single-step dependency boundary. It used about the same tokens as a single agent, and beat it on two of four benchmarks while trailing on Terminal Bench 2.1 (75.50 vs 76.71). Multi-agent runs deadlock more on tightly coupled work, while single agents stop early more on decomposable work ([Yuan et al., 17 Sep 2026](https://arxiv.org/html/2609.19759)).
- **Budget conservation can be checked before any model call.** A topology router that picks FASTPATH, SUBAGENT, MULTIAGENT or DEEPRESEARCH from a code-complexity vector pairs with a budget algebra whose conservation is verified statically. Results come from a proxy harness, not SWE-bench ([Talluri et al., 2026](https://arxiv.org/html/2605.05657); independent researchers, no date shown).
- **"Done" can be a risk budget instead of a token budget.** Budgeted Act-or-Defer lets the user set a wrong-action budget, debates for up to 4 rounds, acts when a calibrated lower bound clears the bar, and otherwise defers to a human. It acts on 84.4% of BBH at 96.4% accuracy but only 9.0% of MuSR ([Wang et al., AWS, 2026](https://arxiv.org/pdf/2606.29654); multiple-choice only, no date shown).

**Open-source evidence (stars read from stored page copies; fetch dates in Sources)**

- Budget handling in the big frameworks is a set of knobs, and the limit behavior is where they differ. Second-pass reads below. Stars as of the fetch dates in Sources.
- The research artifacts are tiny by comparison: Google's budget-aware-agent repo had 24 stars. Higher-star repos found for "token budget" were [mercury-agent](https://github.com/cosmicstack-labs/mercury-agent) (4.1k) and [opensquilla](https://github.com/TokenRhythm/opensquilla) (7.2k), but I read only their search descriptions.
- **OpenAI Agents SDK (about 30.4k stars):** `max_turns` is enforced in the run loop, and when `current_turn > max_turns` it raises `MaxTurnsExceeded` unless a registered error handler returns a result. A handler's output goes through output guardrails and becomes the run's `final_output`, so a capped run can still return validated work ([run.py source](https://raw.githubusercontent.com/openai/openai-agents-python/main/src/agents/run.py); page truncated, so the default value was not seen).
- **LiteLLM (about 61.3k stars):** `max_budget` and `budget_duration` apply at global, team, member, user, key and per-model scope, with multiple windows per key and `budget_fallbacks` to another model. It reserves an estimated maximum cost before a request and replaces it with actual cost. Limits: needs a database or it fails open, spend can lag about 20 seconds, `disable_budget_reservation` allows overshoot, and per-instance rate limits without Redis can exceed limits N times ([docs, fetched 8 Dec 2026](https://docs.litellm.ai/docs/proxy/users); the budget hook source returned a fetch rate limit and was not read).
- **OpenHands (about 94.0k stars):** a controller step compares iteration count with `max_iterations` and accumulated cost with `max_budget_per_task`. Hitting either sets a throttling state and then an error state. In interactive use a user message or resume extends the limit by the initial amount, in headless mode it does not. A separate stuck detector raises `AgentStuckInLoopError`. I read this only from a stale mirror copy (about two years old, a personal Hugging Face space), so current V1 behavior is unconfirmed. The V1 docs page had no limit settings.
- **Codewhale (stars not shown on the page):** a closed issue shows a sub-agent budget stop ended the child as non-resumable and clipped its report to 4,000 characters without telling the parent. The fix labeled the clip and corrected the docs rather than adding resumption ([issue #7434, Nov 2026](https://github.com/codewhale-hq/Codewhale/issues/7434)).
- **Graceful exhaustion is mostly guidance, not measurement.** Posts recommend a degradation ladder (cheaper model, read-only tools, deferral, partial completion with summary, then stop) and a stop-reason taxonomy, but neither shows data ([Cycles, Apr 2026](https://runcycles.io/blog/when-budget-runs-out-graceful-degradation-patterns-for-ai-agents), vendor; [Agent Native, Jul 2026](https://www.agentnative.dev/patterns/agent-loop-termination-pattern), commercial site).

## Comparison of approaches

| Approach | Decides | Enforcement | Strengths | Weaknesses | Evidence |
| --- | --- | --- | --- | --- | --- |
| Turn or step cap (`max_turns`, `recursion_limit`, `max_iter`) | Stop after N loops | Hard, harness | Trivial, predictable | Unrelated to cost or progress; defaults range from 5 to 10,007 | [LeanOps, Jul 2026](https://leanopstech.com/blog/ai-agent-max-turns/) |
| Dollar cap (`max_budget_usd`) | Stop at spend threshold | Hard, after each response | Covers subagents, blocks new spawns | Overshoots by one response plus running subagents; no result returned | [Agent SDK docs](https://code.claude.com/docs/en/agent-sdk/agent-loop) |
| Advisory task budget | Model paces itself | Soft, model-side countdown | Graceful wrap-up, no new infra | Can be exceeded; beta, absent from Claude Code and several models | [Task budgets](https://platform.claude.com/docs/en/build-with-claude/task-budgets) |
| Budget Tracker / BATS | Continue, pivot or answer | Soft, in-context status plus verifier | Large cost cut at equal accuracy; counters early stopping | Tested on search tasks, one tool-call budget per tool | [Google, Aug 2026](https://arxiv.org/html/2511.17006v2) |
| Budget-shaped search (BAVT) | Explore vs exploit | Forced answer at low budget | Cheap budget beats expensive baseline | Critic spends budget; one uniform tool cost | [Li et al., 2026](https://arxiv.org/html/2603.12634v1) |
| Contracts with conservation | Child allocations | Hard monitor between actions | Child sums bounded by parent; typed terminal states | Single call can overshoot; small experiments | [Ye and Tan, 2026](https://arxiv.org/pdf/2601.08815) |
| Budget-aware router (MeterRouter) | Role, model, stop | Policy sees remaining dollars | Large cost savings | Needs RL training on execution graphs | [Xu et al., Nov 2026](https://arxiv.org/html/2611.34327v1) |
| One-shot phase split (ZEBRA) | Budget per phase | Computed before run | No training, robust to noisy curves | Needs discrete phases; curve estimation costs about 33% | [Hamri and Talgam-Cohen, 2026](https://arxiv.org/pdf/2605.20485) |
| Effort-scaling prompt rules | Agents and calls by query size | Soft, prompt | Simple, proven in production | Relies on model compliance; failure modes persist | [Anthropic, Jun 2025](https://www.anthropic.com/engineering/multi-agent-research-system) |
| Calibrated early stop (conformal, learned) | Stop reasoning | Statistical guarantee | Bounded error rate | Math and science only; cache regime decides savings | [ICML 2026](https://arxiv.org/html/2602.03814v2), [Jul 2026](https://arxiv.org/html/2606.30852v2) |
| Risk-budget act or defer | Act vs hand to human | Calibrated bound | Explicit escalation path | Multiple choice only; defers often on hard sets | [Wang et al., 2026](https://arxiv.org/pdf/2606.29654) |

## Design patterns for TurboGoost

These are my synthesis of the sources above, not findings from any one of them.

1. **Budget contract per scope.** Every nested scope carries a record with limits on tokens, tool calls, dollars and wall-clock time, plus success criteria and a parent id. Children's allocations sum to at most the parent's, minus a 10 to 15% reserve the parent keeps for synthesis and recovery ([Agent Contracts](https://arxiv.org/pdf/2601.08815)).
2. **Two layers of enforcement.** Show the agent a countdown (soft, like task budgets or the Budget Tracker), and run an external monitor that halts between actions (hard). Set the hard cap with headroom for one response plus running children, since the SDK itself overshoots by that much.
3. **Typed terminal states, always with a handoff.** Every scope ends as one of: done and verified, budget exhausted, stuck (no progress), refused, or escalated. A capped scope must still return partial findings, because `error_max_turns` and `error_max_budget_usd` return no result today.
4. **A separate stop controller.** Do not leave stopping to the working agent, which both quits early and runs on too long. A cheap controller reads verifier output (SUCCESS, CONTINUE, PIVOT as in [BATS](https://arxiv.org/html/2511.17006v2)), progress since the last checkpoint, and remaining budget, then decides continue, pivot, finish or escalate.
5. **Allocate by task size, then reallocate sparingly.** Start with effort-scaling rules (one agent for simple lookups, more for broad ones). ZEBRA found mid-run reallocation did not help, so reallocate only on a discovery event, not on a schedule.
6. **Delegation tax check.** Delegate only when a bounded summary can carry the dependency, as SAIGE does. Otherwise the parent keeps working, since single agents matched or beat multi-agent ones at equal budgets on tightly coupled work.
7. **Spend cheap models on the loop, expensive ones on the verifier.** A budget-aware router can choose model tier per role from the remaining dollars ([MeterRouter](https://arxiv.org/html/2611.34327v1)). This is the budget side of making smaller models effective.
8. **Escalate on a risk budget.** When a calibrated confidence bound does not clear the bar by the last round, hand the question to a person with the evidence gathered, as in [Act-or-Defer](https://arxiv.org/pdf/2606.29654), instead of burning the remaining budget.
9. **Account for everything.** Track usage across the whole tree, not only the main loop; the Agent SDK's `usage` covers the main loop only and `modelUsage` covers the tree. Log turns used, cap hits and cost per run to tune caps.

## Overlaps with other concepts

- **Recursive decomposition (1):** budgets must nest with scopes, and the conservation rule is what limits recursion depth and fan-out.
- **Context isolation (2):** the context a child returns is bounded by its budget; summary size is itself a budgeted resource.
- **Adaptive orchestration (3) and dynamic delegation (4):** topology and model-tier choices are budget decisions (MeterRouter, topology routing).
- **Evidence-driven replanning (5):** a discovery can justify reallocating budget, but ZEBRA found scheduled reallocation unhelpful.
- **Verification and escalation (6):** the stop controller consumes verifier output, and escalation to a person is a terminal state.
- **Harness-model interaction (7):** countdown markers, effort levels and cache behavior (a changed task budget invalidates cache entries) are shared territory.
- **Intent preservation (8):** a budget-forced early stop must record what was left undone and why.
- **Not yet researched here:** durable state (resuming after a cap), concurrency (shared spend counters across parallel children), observability (cost attribution per step) and security (a runaway or injected agent as a budget attack).

## Open questions

- How should a parent split budget for open-ended agent loops with no discrete phases? ZEBRA needs phases; effort rules are coarse.
- Which progress signal detects "stuck" in work with no checkable answer, such as code or design tasks? Calibrated stopping has only been shown on math and science.
- What should a hard cap do to in-flight work: kill, let the current response finish, or request a wrap-up summary first?
- Does a countdown change quality on small, cheap models, or only on frontier models? Most budget-awareness results use Gemini or Claude-class models.
- How should wall-clock limits interact with token limits under load? The only treatment found is an unmeasured blog argument.
- What is a fair budget for verification? BATS and Act-or-Defer both spend budget on checking, and the best ratio is untested.
- Do the headline savings survive long-horizon coding tasks? Several results use short QA or multiple-choice benchmarks.

## Needs further review

Nothing below was verified beyond a fetch-tool summary of the page, so each item needs the check named. Items are ordered by how much a design decision leans on them.

| Item | Link | Why it is unverified | Check needed |
| --- | --- | --- | --- |
| Claude Agent SDK caps, overshoot and `error_max_*` results (lessons 1, 2) | [docs](https://code.claude.com/docs/en/agent-sdk/agent-loop) | Read as a summary of the docs, not run | Run a capped job and a capped job with subagents; measure overshoot and what the caller gets back |
| Anthropic task budgets | [docs](https://platform.claude.com/docs/en/build-with-claude/task-budgets) | Beta feature, read as a summary | Confirm model support and header against the live page before relying on it |
| OpenHands limit and stuck logic | [mirror](https://huggingface.co/spaces/ar08/zzz/blob/main/openhands/controller/agent_controller.py), [official repo](https://github.com/All-Hands-AI/OpenHands) | Mirror is about two years old; official files would not fetch | Read the current controller or SDK code in the official repo |
| LiteLLM budget enforcement | [docs](https://docs.litellm.ai/docs/proxy/users), [repo](https://github.com/BerriAI/litellm) | Docs summary only; hook source not read | Read `max_budget_limiter.py` and test the fail-open and overshoot claims |
| OpenAI Agents SDK `max_turns` handler | [run.py](https://raw.githubusercontent.com/openai/openai-agents-python/main/src/agents/run.py), [repo](https://github.com/openai/openai-agents-python) | Page truncated at 100,000 characters; default value not seen | Read the rest of the file; confirm the default and the handler API in current docs |
| Codewhale sub-agent budget stop | [issue #7434](https://github.com/codewhale-hq/Codewhale/issues/7434) | Star count and repo reach unknown | Check the repo's size and adoption before treating it as representative |
| Budget-aware agent paper (Budget Tracker, BATS) | [arXiv 2511.17006](https://arxiv.org/abs/2511.17006), [repo](https://github.com/google-research/budget-aware-agent) | Appendix and limitations not read; v2 date 17 Aug 2026 taken from page header; COLM 2026 claim from the repo page | Read the limitations appendix; confirm venue; spot-check Table 1 numbers |
| Budget-aware value tree search | [arXiv 2603.12634](https://arxiv.org/abs/2603.12634) | No date on page; four QA benchmarks only | Confirm date and venue; check whether long-horizon tasks were tried |
| Agent Contracts | [arXiv 2601.08815](https://arxiv.org/abs/2601.08815) | No date on page; COINE 2026 claim from the paper; own implementation, small samples | Confirm acceptance and date; check whether anyone replicated it |
| MeterRouter | [arXiv 2611.34327](https://arxiv.org/abs/2611.34327) | Limitations and appendix not read; 82% saving is the abstract's claim | Read budget-compliance appendix; check "rarely exceeding" |
| Budgeted Act-or-Defer | [arXiv 2606.29654](https://arxiv.org/abs/2606.29654) | No date on page; multiple choice only | Confirm date and venue |
| ZEBRA | [arXiv 2605.20485](https://arxiv.org/abs/2605.20485) | No date on page; page truncated | Confirm date; read the full results and the 33% overhead analysis |
| Retrieval-conditioned topology selection | [arXiv 2605.05657](https://arxiv.org/abs/2605.05657) | No date; independent authors; proxy harness | Confirm date; find a SWE-bench run if one exists |
| SAIGE (When to Use Subagents) | [arXiv 2609.19759](https://arxiv.org/abs/2609.19759) | Page truncated before ablations and conclusion | Read the ablations; check the token table |
| Single-agent vs multi-agent at equal budgets | [arXiv 2604.02460](https://arxiv.org/abs/2604.02460) | Appendix not read; Gemini budget accounting artifacts noted by the authors | Read Appendix C |
| Conformal Thinking | [arXiv 2602.03814](https://arxiv.org/abs/2602.03814) | ICML 2026 claim from the page; no date | Confirm the proceedings entry |
| Cost-aware early exits study | [arXiv 2606.30852](https://arxiv.org/abs/2606.30852) | Authors' own date (7 Jul 2026); probe cost is approximated | Spot-check the serving-regime table |
| RL for multi-agent orchestration survey | [arXiv 2605.02801](https://arxiv.org/abs/2605.02801) | Never opened; known only through a blog post | Read it and confirm the "no RL method for stopping" claim |
| Star counts: OpenHands, LiteLLM, LangGraph, OpenAI Agents SDK, mini-swe-agent | [OpenHands](https://github.com/All-Hands-AI/OpenHands), [LiteLLM](https://github.com/BerriAI/litellm), [LangGraph](https://github.com/langchain-ai/langgraph), [Agents SDK](https://github.com/openai/openai-agents-python), [mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent) | From stored page copies fetched 15 Oct to 1 Dec 2026 | Refresh counts from the live repo pages |
| opensquilla, mercury-agent | [opensquilla](https://github.com/TokenRhythm/opensquilla), [mercury-agent](https://github.com/cosmicstack-labs/mercury-agent) | Description only; never opened | Open the repos and see whether they implement real budget enforcement |
| Blog and vendor posts | [Cycles](https://runcycles.io/blog/when-budget-runs-out-graceful-degradation-patterns-for-ai-agents), [Agent Native](https://www.agentnative.dev/patterns/agent-loop-termination-pattern), [LeanOps](https://leanopstech.com/blog/ai-agent-max-turns/), [Vansh Verma](https://vanshverma.com/notes/multiagent-stopping-decision) | Guidance or argument without measurements; some vendor-authored | Treat as hypotheses; test any pattern adopted from them |
| Anthropic multi-agent research post | [post](https://www.anthropic.com/engineering/multi-agent-research-system) | Dated June 2025, before the preferred window; page modified Oct 2026 | Confirm the numbers still hold for current models |

Also not done: a live GitHub search for more budget-specific repos with their own star counts, because the API was rate limited.

## Sources

All pages were opened through a fetch tool that returns a model-written summary of the page, not the raw text. Treat every item as read via summary. Where a page showed no date, that is stated.

### Papers

| Date | Source | Note |
| --- | --- | --- |
| 25 Nov 2026 | [MeterRouter, Xu et al.](https://arxiv.org/html/2611.34327v1) | Dollar-budget routing for multi-agent graphs. Limitations section not read. |
| 17 Sep 2026 | [When to Use Subagents (SAIGE), Yuan et al.](https://arxiv.org/html/2609.19759) | Delegation tax and when subagents help. Ablations cut off. |
| Jul 2026 | [When Does Learning to Stop Help?, Dong, Qin, Shah](https://arxiv.org/html/2606.30852v2) | Cost-aware early exits; serving regime matters. Stated date 7 Jul 2026. |
| Aug 2026 (v2) | [Budget-Aware Tool Use Enables Effective Agent Scaling, Liu et al. (Google)](https://arxiv.org/html/2511.17006v2) | Budget Tracker and BATS; COLM 2026 per the repo. Original posting Nov 2025. Appendix not read. |
| 2026, undated | [Budget-Aware Value Tree Search, Li et al.](https://arxiv.org/html/2603.12634v1) | Budget-shaped exploration. Four QA benchmarks only. |
| 2026, ICML | [Conformal Thinking, Wang et al.](https://arxiv.org/html/2602.03814v2) | Risk control for early stopping. Math and science only. |
| 2026, undated | [Budgeted Act-or-Defer, Wang et al. (AWS)](https://arxiv.org/pdf/2606.29654) | Risk-budget stop and human deferral. Multiple choice only. |
| 2026, undated | [ZEBRA, Hamri and Talgam-Cohen](https://arxiv.org/pdf/2605.20485) | One-shot phase budget split. Small benchmarks. |
| 2026, undated | [Retrieval-conditioned topology selection, Talluri et al.](https://arxiv.org/html/2605.05657) | Static budget conservation. Independent authors, proxy harness. |
| 2026, undated | [Agent Contracts, Ye and Tan](https://arxiv.org/pdf/2601.08815) | Contract tuple with conservation. COINE 2026 at AAMAS. Small experiments, own implementation. |
| 2 Apr 2026 | [Single-Agent LLMs Outperform Multi-Agent Systems, Tran and Kiela](https://arxiv.org/html/2604.02460v1) | Equal thinking-token budgets. Appendix not read. |
| May 2026 | [RL for LLM-based Multi-Agent Systems through Orchestration Traces](https://arxiv.org/abs/2605.02801) | Survey. Listed in search only; not opened. I know its content only through the blog below. |

### Vendor docs and engineering posts

| Date | Source | Note |
| --- | --- | --- |
| Current, Dec 2026 | [Claude Agent SDK: how the agent loop works](https://code.claude.com/docs/en/agent-sdk/agent-loop) | `max_turns`, `max_budget_usd`, result subtypes, headroom. Primary doc. |
| Beta, header dated 2026-03-13 | [Claude API: task budgets](https://platform.claude.com/docs/en/build-with-claude/task-budgets) | Advisory budget, 20,000 token minimum. Primary doc. |
| 13 Jun 2025, modified Oct 2026 | [Anthropic: multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) | Effort scaling and overspend failure modes. |

### Third-party writing (weaker evidence)

| Date | Source | Note |
| --- | --- | --- |
| 12 Jul 2026 | [LeanOps: default loop limits in 5 frameworks](https://leanopstech.com/blog/ai-agent-max-turns/) | Defaults linked to project docs, but cost estimates are the author's. |
| 27 May 2026 | [Vansh Verma: nobody trained an RL model for the stopping decision](https://vanshverma.com/notes/multiagent-stopping-decision) | Argument post. Its numbers are illustrative and its claims are not backed by experiments. |

### GitHub repositories

Star counts come from stored page copies (fetch date shown) except where noted. None had its code read, so none supports a claim about its stopping logic.

| Repo | Stars | Fetched | Relevance |
| --- | --- | --- | --- |
| [OpenHands/OpenHands](https://github.com/All-Hands-AI/OpenHands) | about 94.0k | 22 Nov 2026 | Coding-agent platform; budget and stuck-detection features not confirmed from page. |
| [BerriAI/litellm](https://github.com/BerriAI/litellm) | about 61.3k | 15 Oct 2026 | Gateway with spend tracking and virtual keys; budget fields not confirmed. |
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | about 44.0k | 28 Oct 2026 | Recursion limit documented by LeanOps, not on the repo page. |
| [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | about 30.4k | 28 Oct 2026 | `max_turns` default 10 per LeanOps; guardrails listed on page. |
| [SWE-agent/mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent) | about 10.2k | 1 Dec 2026 | Minimal agent loop; cost and step limits not confirmed from page. |
| [TokenRhythm/opensquilla](https://github.com/TokenRhythm/opensquilla) | 7,185 | 9 Dec 2026 (live search) | Description only: token-efficient agent. Not opened. |
| [cosmicstack-labs/mercury-agent](https://github.com/cosmicstack-labs/mercury-agent) | 4,111 | 9 Dec 2026 (live search) | Description only: token budgets and permission-scoped tools. Not opened. |
| [google-research/budget-aware-agent](https://github.com/google-research/budget-aware-agent) | 24 | 13 Nov 2026 | Reference code for Budget Tracker and BATS; Apache-2.0. |

Second-pass reads of repo code and docs (each opened through a fetch tool, summaries only):

- [openai-agents-python `run.py`](https://raw.githubusercontent.com/openai/openai-agents-python/main/src/agents/run.py): `max_turns` enforcement and error handlers. Stored copy fetched 1 Nov 2026; truncated at 100,000 characters.
- [LiteLLM proxy budgets doc](https://docs.litellm.ai/docs/proxy/users): scopes, reservation, limits. Fetched 8 Dec 2026. The budget hook source file was not read because the fetch service was rate limited.
- [OpenHands `agent_controller.py` (mirror)](https://huggingface.co/spaces/ar08/zzz/blob/main/openhands/controller/agent_controller.py): limit and stuck handling. A paused personal copy, about two years old, so weak evidence for today's code. The official repo files could not be fetched.
- [Codewhale issue #7434](https://github.com/codewhale-hq/Codewhale/issues/7434): sub-agent budget stop and clipped results, opened 20 Nov 2026, closed 24 Nov 2026. Star count not shown.
- [Cycles: when budget runs out](https://runcycles.io/blog/when-budget-runs-out-graceful-degradation-patterns-for-ai-agents), 6 Apr 2026: vendor post, no measurements.
- [Agent Native: loop termination pattern](https://www.agentnative.dev/patterns/agent-loop-termination-pattern), 26 Jul 2026: commercial site, guidance without measurements.

Still open: a live GitHub search for budget-specific repos and the budget hook code in LiteLLM are not done, because the live GitHub API was rate limited and the fetch service capped visits to github.com. Search results also surfaced unread small repos and posts on runaway-agent guardrails (for example [agentic-ready](https://www.getreadyforagents.com/blog/agent-cost-runaway-detection-token-enforcement-production/)); they are not used as evidence.
