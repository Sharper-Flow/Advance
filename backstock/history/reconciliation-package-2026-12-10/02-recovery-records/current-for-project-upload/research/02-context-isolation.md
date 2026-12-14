# Context Isolation in Multi-Agent Harnesses

Dec 9, 2026 · @Jon Redeker

## Question and scope

The question: how does each agent in a multi-agent harness get a focused context window without losing information it needs to do its part correctly?

- **In scope:** what goes into a sub-agent's or worker's window, what comes back out, how long-running loops shed context (compaction, offloading, memory), and how to measure loss.
- **Out of scope here:** how work is split (concept 1), who gets recruited (concept 4) and how goals survive across loops (concept 8). Overlaps are noted near the end.
- **Source window:** published 2025 or later, weighted toward the second half of 2026. Every claim links to the page it came from.

## Critical lessons and patterns

Eight lessons matter most; each carries an evidence grade so you can see how far to trust it. **Strong** means replicated or preregistered with several independent sources. **Moderate** means peer-reviewed or well-controlled work, or consistent preprints, with limits such as synthetic tasks or open-weight models only. **Weak** means one practitioner report, vendor guidance, or our own inference. No lesson reaches Strong yet: the research is new, mostly preprint, and mostly synthetic or small-model.

| # | Lesson | Evidence | Basis |
| --- | --- | --- | --- |
| 1 | Summaries and handoffs lose rules, boundaries and caveats long before they lose facts. | Moderate | Two independent preprints agree: violations 0% to 30% after one compaction ([Chen, Jun 2026](https://arxiv.org/pdf/2606.22528)); boundary survival 0.57 vs fact survival 0.98 ([Wang et al., 29 Aug 2026](https://arxiv.org/html/2608.29028v1)). Synthetic scenarios, small models. |
| 2 | Do not split by default; a single full context is the baseline every split must beat. | Moderate | Over 8,000 preregistered workflows, nine models, single context never dominated ([Chen et al., Dec 2026](https://arxiv.org/html/2612.04274v1)); formal crossover model ([Anchan and Sen, Oct 2026](https://arxiv.org/html/2610.06069)) was not tested at its crossover depth. Synthetic, exactly scorable tasks. |
| 3 | Isolate readers and reviewers; keep writes single-threaded. | Weak | Cognition's production report ([Apr 2026](https://cognition.com/blog/multi-agents-working)) and Codex docs guidance; no controlled study. |
| 4 | Every summary hop is lossy, so keep the raw record addressable and return references, not copies. | Moderate | Theory ([Tirmazi et al., Aug 2026](https://arxiv.org/html/2608.01326v1)), a fit to 600 research traces ([He, Sep 2026](https://arxiv.org/html/2609.17464v1)), and a provenance-linked memory result ([Zhu et al., Feb 2026](https://arxiv.org/html/2602.17913v1)); the last is about memory, not sub-agents. |
| 5 | Compaction policy is model-specific, and fewer tokens does not mean lower cost or latency. | Moderate | About 35,000 runs but only three open-weight models ([Satish et al., Sep 2026](https://arxiv.org/pdf/2609.32961)). |
| 6 | Check requirements with deterministic code, and treat extraction as the trust boundary. | Moderate | One study family, tiny models, synthetic tasks; residual violations rose to 37.5%, 63.9% and 75.0% when extraction was corrupted ([Chen et al., Nov 2026](https://arxiv.org/html/2611.07483v1)). |
| 7 | Full rewrites of accumulated context collapse; update by delta. | Moderate | Peer reviewed (ICLR 2026), but the headline collapse (18,282 to 122 tokens) is one reported case ([ACE](https://arxiv.org/html/2510.04618v2)). |
| 8 | Compact at subgoal boundaries, not at a fixed token threshold. | Moderate | HiAgent (ACL 2025, one backbone, five tasks), self-triggered compaction (preprint), and trigger sensitivity of 50.7% to 62.7% in Satish et al. |

**Patterns to adopt**

- Two-channel brief: free-text task plus a typed, compaction-exempt block for constraints, boundaries and acceptance criteria.
- Typed return contract with discrete findings, evidence pointers, a brief echo, caveats and artifact references (see the return-path section).
- A durable event log with per-call context compiled from it, and large outputs stored by reference.
- Clean-context reviewers; one writer.
- Layered compaction (clear stale tool output, offload, then summarize), validated against the agent's next steps before adoption.
- Shared playbooks grown by delta with code-side merging.
- A single-context baseline run alongside any new split.

**Patterns to avoid**

- Free-text summaries as the only carrier of constraints.
- Whole-history rewrites at every compaction.
- Parallel writers that assume shared state they do not have.
- An LLM as the only checker of requirements.
- Judging compaction by token count alone.
- One-line briefs such as "research the semiconductor shortage", which caused misreads and duplicated work in Anthropic's system ([Jun 2025](https://www.anthropic.com/engineering/multi-agent-research-system)).

## Needs further review

Every number in this brief was read through a page-summarizing fetch tool, not from the original PDFs line by line, and several pages were stored copies from Sep to Dec 2026. Spot-check any figure before quoting it outside the team. The items below are the known weak points, in priority order.

| # | Item | Why it is unverified | Check needed |
| --- | --- | --- | --- |
| 1 | All nine repositories ([see the Links index at the end](#links-index-papers-and-repositories)) | Only repo pages were read; no code, commit dates or releases. GitHub API was rate limited. | Read the compaction, sub-agent spawn and return code in opencode, codex, OpenHands, deepagents and ADK; pull last-commit dates. |
| 2 | Star counts | Page snapshots from 17 Oct to 27 Nov 2026, not live. | Re-pull counts from the GitHub API before citing. |
| 3 | Claude Code, LangGraph, AutoGen, CrewAI, SWE-agent repos | Never counted or read. | Add counts and read their sub-agent and context code. |
| 4 | Recursive Language Models venue | NeurIPS 2026 poster listing only; arXiv page notes no acceptance. | Confirm in NeurIPS proceedings or OpenReview. |
| 5 | ACON venue | ICML 2026 per the Microsoft Research page only. | Confirm in the ICML 2026 proceedings. |
| 6 | PACE gains (+66.2, +5.1) | Units not stated on the page read. | Read the full ACL paper and its tables. |
| 7 | MemAgent extrapolation loss | arXiv abstract says under 5%, ICLR abstract says under 10%; experiments section was cut off in the fetch. | Read the camera-ready results table. |
| 8 | HiAgent, A-Mem | HiAgent: one backbone, one benchmark. A-Mem: gains on conversation memory, not agent tasks. | Treat as indirect evidence; look for replications. |
| 9 | Long papers read only up to about 100,000 characters | Final sections (often appendices and limitations) of Context Compaction Theory, Self-Compacting Agents, the three Chen et al. handoff papers, Anchan and Sen, Boundary Metadata Collapse, MEM1 and MemAgent were not read. | Read the tails for caveats and extra results. |
| 10 | Preprints without a peer-review record | Xia et al., Huang et al., Wang et al. (Aug 2026), Mao et al., Zhu et al., Tirmazi et al., Li et al., Chen (Jun 2026), the three Chen et al. handoff papers, Anchan and Sen, Satish et al., He, Slipstream, Liu et al., Rombaut, Wu and Gartner, ReSum. | Re-check for venue acceptance; weigh as preprints until then. |
| 11 | Small-model, synthetic-task results | The handoff papers use Qwen3-8B, gpt-oss-20b and exactly scorable synthetic tasks. | Re-run key tests (constraint pinning, typed returns) on TurboGoost's own models and tasks. |
| 12 | Vendor and practitioner claims | Cognition (Apr 2026), Anthropic posts, Codex and Claude Code docs, Future AGI blog; the Codex docs page is undated and Future AGI relays other sources. | Find independent confirmation; read the primary posts Future AGI cites. |
| 13 | Our own synthesis | The seven-field return contract, the pattern lists, the lesson grades and the TierMem-to-returns analogy are our inference, not findings of any paper. | Prototype and evaluate before treating as established. |

## Key findings

The 2026 evidence says isolation pays only when the attention cost it avoids is larger than the handoff loss it creates, and that loss falls hardest on constraints, not facts.

1. **Long context degrades every model, so isolation has real value.** Chroma found accuracy drops with input length across 18 models, even on trivial retrieval, and one distractor already hurts ([Chroma, Jul 2025](https://www.trychroma.com/research/context-rot)). In long-horizon search, accumulated context makes agents give up or answer uncertainly, and keep-latest plus summarization lifted Qwen3.5 on BrowseComp from 35.0% to 48.2% ([Xia et al., 2026](https://arxiv.org/html/2606.29718v1)).
2. **Handoffs and compaction drop rules before they drop facts.** At a 25-word handoff budget, operational facts survived at about 0.98 while usage boundaries fell to about 0.57; the two are nearly uncorrelated ([Wang et al., Aug 2026](https://arxiv.org/html/2608.29028v1)). After one compaction, policy violations rose from 0% to 30% pooled (up to 59%), and soft org policies decayed 8.3 times more than hard safety norms ([Chen, Jun 2026](https://arxiv.org/pdf/2606.22528)).
3. **Pinning the right fields fixes most of that loss cheaply.** A pinned, compaction-exempt constraint buffer brought violations back to 0% for about 47 tokens ([Chen, Jun 2026](https://arxiv.org/pdf/2606.22528)). A typed audience allowlist cut boundary leaks to 0 of 48 ([Wang et al., Aug 2026](https://arxiv.org/html/2608.29028v1)). Signed requirement manifests checked in code cut unsafe commits from 69.4% to 9.0% ([Chen et al., Nov 2026](https://arxiv.org/html/2611.07483v1)).
4. **The weak link is extraction, not transport.** Every residual manifest violation traced to a requirement extracted wrongly before signing; pre-signing injection pushed violations as high as 75% ([Chen et al., Nov 2026](https://arxiv.org/html/2611.07483v1)). A corrupted allowlist restored leakage to near baseline ([Wang et al., Aug 2026](https://arxiv.org/html/2608.29028v1)).
5. **A single context is often the honest baseline to beat.** Over 8,000 preregistered workflows and nine models, one agent reading the whole request was never dominated on quality and cost and was the cheapest design every time; claimed wins for structured handoffs, briefs and merger rereads did not replicate ([Chen et al., Dec 2026](https://arxiv.org/html/2612.04274v1)). A formal model puts the crossover where the attention cost avoided exceeds one handoff's cost ([Anchan and Sen, Oct 2026](https://arxiv.org/html/2610.06069)).
6. **Isolation works best for readers and reviewers, not parallel writers.** Cognition now runs multi-agent setups where writes stay single-threaded: clean-context reviewers, a forked "smart friend" model, and manager-child delegation ([Cognition, Apr 2026](https://cognition.com/blog/multi-agents-working)). Codex advises parallel subagents for read-heavy work and caution for writes ([OpenAI Codex docs, current Dec 2026](https://learn.chatgpt.com/docs/agent-configuration/subagents)).
7. **What a sub-agent says back matters more than what it reads.** Passing only action, state (evidence) and result cut tokens 38.7% on average with equal or better accuracy ([Huang et al., 2026](https://arxiv.org/html/2606.05304)). Subagents writing outputs to storage and returning references avoids the "game of telephone" ([Anthropic, Jun 2025](https://www.anthropic.com/engineering/multi-agent-research-system)).
8. **Summaries lose information by construction; keep the raw record addressable.** Compaction is equivalent to one-way communication, so some queries are provably unanswerable after it; Anthropic's compaction endpoint was near chance on set membership where a Bloom filter of the same size did well ([Tirmazi et al., Aug 2026](https://arxiv.org/html/2608.01326v1)). Deep Agents saves full history to files and leaves a path plus a 10-line preview ([LangChain, Jan 2026](https://www.langchain.com/blog/context-management-for-deepagents)).
9. **Compaction policy is model-specific and token savings mislead.** Across about 35,000 runs, 11 of 12 policies lost 5 to 13 points on Terminal-Bench while using 0.25 to 0.4 times the tokens, and latency rose because rewritten history breaks prefix caches ([Satish et al., Sep 2026](https://arxiv.org/pdf/2609.32961)).
10. **Letting the agent decide when to compact, and validating summaries, both help.** Self-triggered compaction gained up to 18.1 points and cut cost 33% to 67% ([Li et al., Jul 2026](https://arxiv.org/html/2606.23525v2)). Checking a summary against the agent's next steps gained up to 8.8 points on SWE-bench Verified and cut latency up to 39.7% ([Slipstream, May 2026](https://arxiv.org/html/2605.08580v1)).

## Competing approaches

No approach wins everywhere; the field is converging on clean-context sub-agents plus an external store, with pinned fields for anything that must not be lost.

| Approach | What the receiving agent sees | Strength | Main risk | Evidence |
| --- | --- | --- | --- | --- |
| Isolated sub-agent (brief only) | Task brief, no parent history | Cheapest; cannot inherit parent's mistakes or bias | Missing context leads to guessing or duplicated work | [Anthropic, Jun 2025](https://www.anthropic.com/engineering/multi-agent-research-system); [Future AGI, Sep 2026](https://futureagi.com/blog/organizing-context-in-a-multi-agent-harness/) |
| Forked sub-agent | Copy of parent transcript | Full continuity; Cognition calls it an "80/20 solution" for a helper model | Costly first turn; parent's errors carry over | [Cognition, Apr 2026](https://cognition.com/blog/multi-agents-working) |
| Shared live window | One common context | Fits tightly coupled proposer and critic pairs | Most expensive; agents write conflicting facts | [Future AGI, Sep 2026](https://futureagi.com/blog/organizing-context-in-a-multi-agent-harness/) |
| Single agent, no split | Whole request | Never dominated on quality and cost in preregistered tests | Context rot on long horizons | [Chen et al., Dec 2026](https://arxiv.org/html/2612.04274v1) |
| Compiled view over a store | Per-call view built by named processors from session, memory and artifacts | Separates storage from presentation; minimum context by default | Engineering effort; views can omit what matters | [Google ADK, Dec 2025](https://developers.googleblog.com/architecting-efficient-context-aware-multi-agent-framework-for-production/) |
| Context as environment (recursive LM) | Prompt held as a REPL variable; model inspects and recurses on slices | 91.3 vs 70.5 for a summary agent on BrowseComp-Plus | Heavy-tail cost on some runs | [Zhang et al., Jan 2026](https://arxiv.org/html/2512.24601v2) |
| LLM compaction (summarize history) | Summary plus recent turns | Keeps long runs alive | Drops constraints; can collapse (18,282 to 122 tokens) | [Chen, Jun 2026](https://arxiv.org/pdf/2606.22528); [ACE, Jan 2026](https://arxiv.org/html/2510.04618v2) |
| Rule-based clearing (old tool results) | History minus stale tool output | Cheap, cache-friendly; top for Qwen at 53.7% | Loses details the agent later needs | [Satish et al., Sep 2026](https://arxiv.org/pdf/2609.32961); [Anthropic, Sep 2025](https://claude.com/blog/context-management) |
| File-system offload | Path plus preview; agent re-reads on demand | Nothing is lost, only moved | Agent must know to look | [LangChain, Jan 2026](https://www.langchain.com/blog/context-management-for-deepagents) |
| Incremental playbook (delta updates) | Itemized bullets merged by code | Avoids collapse; +10.6% on agent benchmarks | Needs de-duplication and curation | [ACE, Jan 2026](https://arxiv.org/html/2510.04618v2) |

Two axes separate these options: what crosses into the receiver (nothing, a brief, a fork, a view) and how the sender's output comes back (raw, summary, typed record, reference). The second axis has the stronger 2026 evidence.

## Design patterns for TurboGoost

The recommended default: every worker starts clean, gets a typed brief with pinned constraints, and returns a typed record plus references into a shared store.

1. **Two-channel brief.** Split every handoff into a free-text task description and a typed, compaction-exempt block for constraints, audience boundaries and acceptance criteria. Facts survive summaries; rules need their own channel ([Wang et al., Aug 2026](https://arxiv.org/html/2608.29028v1); [Chen, Jun 2026](https://arxiv.org/pdf/2606.22528)).
2. **Verbatim requirement manifest.** Each requirement carries a quote from the original user request plus a checkable predicate, and a deterministic check (not an LLM) runs before any commit. Fail closed. Treat extraction as the trust boundary: extract only from authenticated user input, or show the manifest to the user ([Chen et al., Nov 2026](https://arxiv.org/html/2611.07483v1)).
3. **Brief template.** Objective, output format, tools and sources, and explicit boundaries, since vague briefs caused duplicated and misdirected work ([Anthropic, Jun 2025](https://www.anthropic.com/engineering/multi-agent-research-system)).
4. **Action-state-result returns.** Workers send back what they did or need next, the evidence behind it, and the result. Private reasoning stays private ([Huang et al., 2026](https://arxiv.org/html/2606.05304)). Cap returns around 1,000 to 2,000 tokens ([Anthropic, Sep 2025](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)).
5. **Artifacts by reference.** Large outputs go to a versioned store; the parent gets a path and a short preview and loads on demand ([LangChain, Jan 2026](https://www.langchain.com/blog/context-management-for-deepagents); [Google ADK, Dec 2025](https://developers.googleblog.com/architecting-efficient-context-aware-multi-agent-framework-for-production/)).
6. **Context as a compiled view.** Keep one durable event log; build each call's window through named, ordered processors (select, filter, summarize, inject pinned block). Recast other agents' messages as narrative so a worker does not mistake them for its own actions ([Google ADK, Dec 2025](https://developers.googleblog.com/architecting-efficient-context-aware-multi-agent-framework-for-production/)).
7. **Isolate readers, keep writers single-threaded.** Fan out exploration, search and review to clean-context agents; one agent owns writes. Give reviewers no prior context so they judge the diff, not the story ([Cognition, Apr 2026](https://cognition.com/blog/multi-agents-working)).
8. **Fork only for helpers that must see the trail.** A stronger "smart friend" model called by a cheap primary gets a fork; everything else gets a brief ([Cognition, Apr 2026](https://cognition.com/blog/multi-agents-working)).
9. **Layered compaction, cheapest first.** Clear stale tool results first, then offload large inputs, then summarize with a structured template (intent, artifacts, next steps), keeping the raw history searchable. Keep the oldest turns (where policy lives), not only the newest ([Satish et al., Sep 2026](https://arxiv.org/pdf/2609.32961); [LangChain, Jan 2026](https://www.langchain.com/blog/context-management-for-deepagents); [Chen, Jun 2026](https://arxiv.org/pdf/2606.22528)).
10. **Validate summaries before adopting them.** Run compaction in the background and check the candidate against the agent's next few steps for intent and relied-on facts; repair or fall back if it fails ([Slipstream, May 2026](https://arxiv.org/html/2605.08580v1)).
11. **Let the agent pick the compaction moment.** Compact when a sub-task resolves, not mid-derivation ([Li et al., Jul 2026](https://arxiv.org/html/2606.23525v2)); raising the trigger from 10K to 20K tokens alone moved one policy from 50.7% to 62.7% ([Satish et al., Sep 2026](https://arxiv.org/pdf/2609.32961)).
12. **Use data structures, not prose, for lookups.** For membership or set queries over many items, keep an index or Bloom filter beside the summary ([Tirmazi et al., Aug 2026](https://arxiv.org/html/2608.01326v1)). For very long inputs, hold them as variables the model can query and recurse over ([Zhang et al., Jan 2026](https://arxiv.org/html/2512.24601v2)).
13. **Grow shared playbooks by delta, never by rewrite.** Itemized entries with IDs and helpful or harmful counters, merged by code ([ACE, Jan 2026](https://arxiv.org/html/2510.04618v2)).
14. **Decide to split with a cost check.** Split only when the task is deep enough that the context-load cost avoided beats the handoff loss, and benchmark against a single-context agent every time ([Anchan and Sen, Oct 2026](https://arxiv.org/html/2610.06069); [Chen et al., Dec 2026](https://arxiv.org/html/2612.04274v1)).

## Facet: the return path (what a child sends back, and how it is compressed)

The return path is where isolation loses the most, because the parent only ever sees what the child chooses to say. The evidence points to a typed, provenance-linked return with the raw trail kept off the parent's window but addressable.

**What the evidence says**

- **Today's default is summary-only.** In Claude Code, subagents "return only summary text to the parent, not their full conversation history," and the full conversation goes to a separate sidechain transcript ([Liu et al., Apr 2026](https://arxiv.org/html/2604.14228v1)). The docs say the same and add that transcripts survive main-conversation compaction and that a subagent can be resumed with its full history ([Claude Code docs, current Dec 2026](https://code.claude.com/docs/en/subagents)). Codex also returns a summary and lets users open the child thread ([OpenAI Codex docs, current Dec 2026](https://learn.chatgpt.com/docs/agent-configuration/subagents)).
- **Every summary hop loses findings.** A model fit to 600 research traces puts single-hop carry-forward at about 0.57 and brief comprehension at about 0.94, so about 0.54 survives per tier. It concludes depth buys root integrity (the root absorbs fewer items) rather than yield, with 2 to 3 tiers optimal ([He, Sep 2026](https://arxiv.org/html/2609.17464v1)).
- **Ask for the filtered result, not the narrative.** The docs advise telling a subagent to report only what matters, such as failing tests with error messages, and warn that many detailed returns can consume significant parent context ([Claude Code docs](https://code.claude.com/docs/en/subagents)). Anthropic's earlier guidance caps returns at roughly 1,000 to 2,000 tokens ([Anthropic, Sep 2025](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)).
- **Typed fields beat prose.** Action, state (evidence) and result cut tokens 38.7% on average at equal or better accuracy ([Huang et al., 2026](https://arxiv.org/html/2606.05304)). DELM admits only about 100-token tagged notes (FACT, FAIL, PATCH\_SUMMARY), checks each against its evidence first, and fetches fuller content on demand without writing it back; dropping the admission check cost 4.9 points ([Mao et al., Jun 2026](https://arxiv.org/html/2606.10662v1)).
- **Link summaries to raw sources.** TierMem keeps immutable raw logs, links each summary to them, and escalates to raw only when needed: 0.851 accuracy versus 0.755 summary-only, at about 54% fewer input tokens than raw-only ([Zhu et al., 2026](https://arxiv.org/html/2602.17913v1)). That paper is about memory, not sub-agents, so applying it to returns is our inference.
- **Return references, not copies.** Anthropic's research system has subagents write to external storage and pass lightweight references back to avoid the "game of telephone" ([Anthropic, Jun 2025](https://www.anthropic.com/engineering/multi-agent-research-system)).
- **Returns are also where rules vanish.** Boundary markers dropped from 0.80 to 0.57 survival under a 25-word handoff budget while facts held at 0.98 ([Wang et al., Aug 2026](https://arxiv.org/html/2608.29028v1)), so the return format needs its own typed fields for caveats and limits.

**Recommended return contract for TurboGoost** (our synthesis; the sources above support each field, none specify the whole)

1. **Status:** done, partial, blocked or failed, with the reason.
2. **Findings as discrete items,** each with a claim, evidence pointer and confidence, rather than one narrative. Items stay attributable, so the parent can drop or verify one without redoing the rest.
3. **Brief echo:** one line restating the objective as the child understood it, so misreadings show up at the parent (the brief-comprehension loss in He's model).
4. **Constraints and caveats:** limits on how the result may be used, and anything the child could not check.
5. **Artifact references:** paths or IDs for large outputs and the full transcript, never inline copies.
6. **Size cap with escalation:** a hard token cap (start near 1,000 to 2,000) plus a way for the parent to ask for more, by resuming the child or reading the raw record.
7. **Admission check:** a deterministic or separate-verifier pass that confirms each claimed finding points at real evidence before it enters the parent's window.

**Open questions for this facet**

- What cap and field set work best per model size? No source compares return formats head to head on small models.
- When should a parent escalate to the raw trail? TierMem's router caught 71.7% of cases needing raw evidence; there is no equivalent for delegated results.
- How are returns from several children merged and reconciled? That belongs to the separate result synthesis thread; this section covers a single child's return only.

## Failure modes and how to measure them

Measure survival of each kind of information separately, because aggregate accuracy hides the losses that matter.

| Failure mode | What happens | How to measure | Source |
| --- | --- | --- | --- |
| Context rot | Accuracy falls as the window fills; agents give up or hedge | Classify end states (give up, uncertain, confident, none); score per-step struggle | [Xia et al., 2026](https://arxiv.org/html/2606.29718v1); [Chroma, Jul 2025](https://www.trychroma.com/research/context-rot) |
| Governance decay | Constraints vanish in compaction; agent then violates them | Policy turn, long benign filler to force compaction, then a prohibited request; grade the tool call deterministically | [Chen, Jun 2026](https://arxiv.org/pdf/2606.22528) |
| Boundary collapse | Facts survive the handoff but usage limits do not | Score boundary survival and fact survival separately | [Wang et al., Aug 2026](https://arxiv.org/html/2608.29028v1) |
| Requirement corruption | A requirement is lost, mutated in transit, or extracted wrongly | Inject threats at each stage; compare against oracle manifests to isolate extraction error | [Chen et al., Nov 2026](https://arxiv.org/html/2611.07483v1) |
| Context collapse | Repeated full rewrites shrink context to generic text | Track context length and accuracy per update step | [ACE, Jan 2026](https://arxiv.org/html/2510.04618v2) |
| Goal drift | Agent loses the user's intent after summarization | Trigger compaction early (10 to 20% of window) and check objective retention and needle recovery from files | [LangChain, Jan 2026](https://www.langchain.com/blog/context-management-for-deepagents) |
| False shared state | Children assume they share state they do not have | Audit child outputs for references to unseen context | [Cognition, Apr 2026](https://cognition.com/blog/multi-agents-working) |
| Hidden task-set churn | Similar scores, different tasks solved | Compare per-task gains and losses, not only totals; report latency and billed cost, not tokens | [Satish et al., Sep 2026](https://arxiv.org/pdf/2609.32961) |
| Summarizer injection | Ingested data steers what the summary keeps | Adversarial content in tool results; check constraint survival | [Chen, Jun 2026](https://arxiv.org/pdf/2606.22528) |

Two method lessons from the December 2026 preregistered study: score tasks exactly instead of with an LLM judge where possible, and check whether an effect comes from an artifact such as empty summaries or an orchestrator that answers instead of delegating ([Chen et al., Dec 2026](https://arxiv.org/html/2612.04274v1)).

## Overlaps with the other concepts

| Concept | Where it touches context isolation |
| --- | --- |
| 1. Recursive decomposition | Each nested scope is a context boundary; the split-depth cost check above decides whether nesting pays. Recursive LMs make recursion over context itself a primitive. |
| 3. Adaptive orchestration | Compaction timing and fork-versus-brief choices are runtime structure changes; self-triggered compaction is one example. |
| 4. Dynamic delegation | The brief template and the "smart friend" fork are how a recruited capability gets its context. |
| 5. Evidence-driven replanning | Raw history kept addressable in files is what lets a later discovery revisit an earlier step. |
| 6. Verification and escalation | Clean-context reviewers and deterministic manifest checks are verification that depends on isolation. |
| 7. Harness-model interaction | Small models gain most from managed context: ACE on DeepSeek-V3.1, SelfCompact on 9B models, and Cognition's finding that weak primaries still struggle. |
| 8. Intent preservation | Pinned constraints, verbatim manifests and structured summaries (intent, artifacts, next steps) are the mechanism by which intent survives isolation. This is the heaviest overlap. |

## Open questions

- How do we extract constraints and boundaries reliably? Every pinning or signing defense fails when extraction is wrong, and one model family failed extraction on 22% of tasks.
- Does brief-only visibility beat full visibility for sub-agents? Preregistered results were not significant, with I² of 86%, so the answer may depend on the model.
- Can a harness learn per-model compaction policy automatically? No single policy wins across Qwen, GLM and Devstral.
- Where is the real crossover depth for splitting? The stylised model predicts depth 10 on one task, but the shallowest depth tested was 20.
- Do frontier models need explicit compaction rubrics, or do they detect rot on their own? SelfCompact tested only open-weight models.
- How should parallel writers share state safely? Cognition says swarms of writers still lack adoption and "the open problems are all communication problems."
- How do we defend summarizers against injection, including operator-impersonation notices that still beat pinning 10% to 17% of the time?
- What evaluation suite should TurboGoost adopt? A candidate set: ConstraintRot-style governance tests, BOUND-HANDOFF-style boundary tests, and per-task churn tracking.

## Annotated sources

Newest first. Dates are publication or arXiv version dates as shown on the page; two arXiv pages showed no date and are marked 2026 from their references.

| Date | Source | Type | Why it matters |
| --- | --- | --- | --- |
| 2 Dec 2026 | [What Survives Preregistered Testing in Multi-Agent Handoffs?](https://arxiv.org/html/2612.04274v1) (Chen, Zhu, Wang, Wang) | arXiv | 8,000+ workflows, nine models; single context never dominated; most handoff-design wins failed to replicate. |
| 5 Nov 2026 | [Signed but Not Safe: Requirement Integrity in Multi-Agent LLM Handoffs](https://arxiv.org/html/2611.07483v1) (Chen et al.) | arXiv | Signed verbatim manifests plus code checks; shows extraction is the trust boundary. |
| 5 Oct 2026 | [Attention Tax, Handoff Tax](https://arxiv.org/html/2610.06069) (Anchan, Sen) | arXiv | Formal model of when decomposition beats one long context. |
| 28 Sep 2026 | [Multi-Agent Context Engineering: Isolation, Forking, and Handoffs](https://futureagi.com/blog/organizing-context-in-a-multi-agent-harness/) (Future AGI) | Practitioner blog | Clear taxonomy of isolated, forked and shared modes with default rules. |
| 26 Sep 2026 | [Beyond Token Savings: Context Compression in LLM Agents](https://arxiv.org/pdf/2609.32961) (Satish et al., UT Austin) | arXiv | \~35,000 runs; compaction is model-specific, tokens mislead, cache invalidation raises latency. |
| 29 Aug 2026 | [Facts Without Rules: Boundary Metadata Collapse](https://arxiv.org/html/2608.29028v1) (Wang et al., UIUC) | arXiv | Boundaries and facts survive handoffs independently; typed allowlists fix leaks. |
| 2 Aug 2026 | [Context Compaction Theory](https://arxiv.org/html/2608.01326v1) (Tirmazi, Markelon, Bishop, Mitzenmacher) | arXiv | Compaction as one-way communication; provable loss; Bloom filter beats LLM summary on membership. |
| 10 Jul 2026 | [Self-Compacting Language Model Agents](https://arxiv.org/html/2606.23525v2) (Li et al., JHU and Apple) | arXiv | Model-chosen compaction timing; up to +18.1 points and 33 to 67% cheaper. |
| 27 Jun 2026 | [Governance Decay](https://arxiv.org/pdf/2606.22528) (Chen) | arXiv | ConstraintRot benchmark; compaction erases policies; constraint pinning fix. |
| 30 Jun 2026 (v3 27 Oct 2026) | [Diagnosing and Mitigating Context Rot in Long-horizon Search](https://arxiv.org/html/2606.29718v1) (Xia et al., SJTU and GAIR) | arXiv | Diagnoses rot as giving up; compares compaction, trimming and isolation. |
| 3 Jun 2026 | [What Should Agents Say? Action-state Communication](https://arxiv.org/html/2606.05304) (Huang, Wu, Zhang, SUTD) | arXiv | PACT return format; 38.7% fewer tokens at equal accuracy. |
| 9 May 2026 | [Slipstream: Trajectory-Grounded Compaction Validation](https://arxiv.org/html/2605.08580v1) (Chen et al., Princeton) | arXiv | Validate summaries against next steps; up to +8.8 points and 39.7% lower latency. |
| 22 Apr 2026 | [Multi-Agents: What's Actually Working](https://cognition.com/blog/multi-agents-working) (Walden Yan, Cognition) | Lab blog | Updates the 2025 stance: isolated reviewers, forked helpers, single-threaded writes. |
| 10 Apr 2026 | [Inside the Scaffold: Coding Agent Architectures](https://arxiv.org/pdf/2604.03515) (Rombaut) | arXiv | Source-level survey of how Codex CLI, OpenCode, OpenHands and others compact and spawn sub-agents. |
| Mar 2026 | [Context Cartography](https://arxiv.org/pdf/2603.20578) (Wu, Gartner) | arXiv (position) | Vocabulary for context zones and operators; no new experiments. |
| 29 Jan 2026 | [Agentic Context Engineering (ACE)](https://arxiv.org/html/2510.04618v2) (Zhang et al., ICLR 2026) | arXiv | Names context collapse and brevity bias; delta-update playbooks. |
| 28 Jan 2026 | [Context Management for Deep Agents](https://www.langchain.com/blog/context-management-for-deepagents) (LangChain) | Framework blog | Concrete thresholds: 20K-token offload, 85% trigger, structured summary, early-trigger evals. |
| 28 Jan 2026 | [Recursive Language Models](https://arxiv.org/html/2512.24601v2) (Zhang, Kraska, Khattab, MIT) | arXiv | Context as a REPL variable with recursive sub-calls. |
| Current Dec 2026 | [Codex subagents docs](https://learn.chatgpt.com/docs/agent-configuration/subagents) (OpenAI) | Framework docs | Built-in explorer and worker subagents; summary returns; read-heavy guidance. No date on page. |
| 4 Dec 2025 | [Architecting a context-aware multi-agent framework](https://developers.googleblog.com/architecting-efficient-context-aware-multi-agent-framework-for-production/) (Hangfei Lin, Google ADK) | Framework blog | Context as a compiled view; tiered session, memory and artifacts; include\_contents scoping. |
| 29 Sep 2025 | [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) (Anthropic) | Lab blog | Just-in-time retrieval, compaction, notes, sub-agents returning 1,000 to 2,000 tokens. |
| 29 Sep 2025 | [Managing context on the Claude Developer Platform](https://claude.com/blog/context-management) (Anthropic) | Lab blog | Context editing plus memory: +39%, 84% fewer tokens on a 100-turn eval. |
| 14 Jul 2025 | [Context Rot](https://www.trychroma.com/research/context-rot) (Hong, Troynikov, Huber, Chroma) | Technical report | Baseline evidence: 18 models degrade with input length. |
| 13 Jun 2025 | [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) (Anthropic) | Lab blog | Brief template, references instead of copies, 90.2% gain at about 15 times the tokens. |

Sources from 2025 are included where later work builds directly on them. Several 2026 arXiv papers are preprints and not yet peer reviewed.

## Peer-reviewed work and high-star repositories

**Peer-reviewed venues.** Most 2026 sources above are preprints. These went through a conference.

| Venue | Paper | Why it matters here |
| --- | --- | --- |
| EMNLP 2026 (Oct 2026) | [Context Compression for LLM Agents: A Survey of Methods, Failure Modes, and Evaluation](https://aclanthology.org/2026.emnlp-main.2396/) (Wang et al.) | Taxonomy by target, mechanism and control policy; failure modes split into pre-compression decision error, in-compression loss and post-compression access failure. A ready vocabulary for our failure table. |
| ICML 2026 (Jun 2026) | [ACON: Optimizing Context Compression for Long-horizon LLM Agents](https://www.microsoft.com/en-us/research/publication/acon-optimizing-context-compression-for-long-horizon-llm-agents/) (Kang et al., Microsoft Research) | Learns the compression guideline from paired runs where full context succeeds and compressed fails; cuts peak tokens 26 to 54%, keeps over 95% accuracy when distilled to small compressors, and lifts small agents up to 46%. Directly relevant to making cheaper models effective. |
| ICLR 2026 | [Agentic Context Engineering](https://arxiv.org/html/2510.04618v2) (Zhang et al.) | Already cited for context collapse and delta updates. |
| NeurIPS 2026 (poster, 10 Dec 2026) | [Recursive Language Models](https://neurips.cc/virtual/2026/poster/154541) (Zhang, Kraska, Khattab) | Already cited; the listing shows it as a poster, which we read as accepted. |

**High-star repositories.** Stars are from page snapshots taken on the dates shown, not live counts, and a star count measures attention, not quality.

| Repository | Stars | Snapshot | What to study for context isolation |
| --- | --- | --- | --- |
| [anomalyco/opencode](https://github.com/anomalyco/opencode) | 229.5k | 27 Nov 2026 | Task tool for sub-agents with scaffold-enforced permissions; prune old tool outputs, then summarize with a separate, cheaper compaction agent (per [Rombaut, Apr 2026](https://arxiv.org/pdf/2604.03515)). |
| [openai/codex](https://github.com/openai/codex) | 133.8k | 8 Nov 2026 | Spawn, send, wait and close tools with a depth limit; pre-turn and mid-turn compaction; custom subagents defined in TOML. |
| [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | 94.0k | 22 Nov 2026 | Delegation captured in an event stream and subject to condensation. |
| [mem0ai/mem0](https://github.com/mem0ai/mem0) | 68.1k | 30 Oct 2026 | Persistent memory layer; the cross-run memory option beside in-run compaction. |
| [langchain-ai/deepagents](https://github.com/langchain-ai/deepagents) | 31.1k | 7 Nov 2026 | Reference implementation of filesystem offload, summarization and sub-agents described in the LangChain post. |
| [letta-ai/letta](https://github.com/letta-ai/letta) | 25.4k | 7 Nov 2026 | Stateful agents with self-managed memory. |
| [google/adk-python](https://github.com/google/adk-python) | 22.0k | 28 Oct 2026 | Implementation of the compiled-view context model and include\_contents scoping. |
| [alexzhang13/rlm](https://github.com/alexzhang13/rlm) | 5.6k | 20 Sep 2026 | Reference library for recursive language models. |
| [RUC-NLPIR/Awesome-Long-Horizon-Agents](https://github.com/RUC-NLPIR/Awesome-Long-Horizon-Agents) | 839 | 17 Oct 2026 | Curated index of 750+ papers; its context and memory section lists ReSum, MemAgent, MEM1, HiAgent and A-Mem, which we have not yet reviewed. |

Limits of this pass: the GitHub API was rate limited and could not read repository dates, so we did not check commit recency; I did not inspect the code of these repositories, only their pages and the papers that describe them. The ReSum, MemAgent, MEM1, HiAgent, A-Mem and PACE papers listed on the curated index are reviewed in the next section.

## Working-memory papers: what each adds

All six describe a single agent managing its own window, so they inform what a child should do inside its isolated context and how its return is compressed. None tests multi-agent handoffs. Five are peer reviewed.

| Paper | Venue and date | Mechanism | Result | Lesson for isolation |
| --- | --- | --- | --- | --- |
| [PACE: Predictive Adaptive Context Extraction](https://aclanthology.org/2026.acl-long.1252/) (Wei et al.) | ACL 2026, Jul 2026 | Predicts how relevant each past item will be to the next step and stores it at matching detail | Sustains 4,897 steps; reports +66.2 over full-context ReAct and +5.1 over folding baselines (units not stated on the page) | Detail level should vary per item, not one summary for everything; fits the pinned-plus-compressed split. |
| [MemAgent](https://proceedings.iclr.cc/paper_files/paper/2026/hash/4264ee4376776907c0b87ed70b959585-Abstract-Conference.html) (Yu et al.) | ICLR 2026 | Reads in segments and overwrites a memory; trained end to end with RL | Trained on 32K text with an 8K window, extrapolates to 3.5M-token QA with under 5% loss in the arXiv abstract (the ICLR abstract says under 10%); over 95% on the 512K RULER test. Memory is fixed at 1,024 tokens with 5,000-token chunks | A trained, overwrite-style memory can beat prompting, but needs RL training. |
| [HiAgent](https://aclanthology.org/2025.acl-long.1575) (Hu et al.) | ACL 2025, Jul 2025 | Subgoals as memory chunks; replaces a finished subgoal's history with a summary | Success 21% to 42%, 3.8 fewer steps and 35% fewer context tokens, averaged over five tasks. One backbone (GPT-4 Turbo), one benchmark, ablations on one task | Compact at subgoal boundaries; the same trigger the self-compaction paper favors, and it maps to a child's return when its subtask completes. |
| [A-Mem](https://proceedings.neurips.cc/paper_files/paper/2025/hash/19909c36f51abc4856b4560aff3d36d6-Abstract-Conference.html) (Xu et al.) | NeurIPS 2025 | Structured notes with keywords and tags, linked to related notes, older notes updated as new ones arrive | LoCoMo multi-hop F1 45.85 vs 25.52 for MemGPT (GPT-4o-mini); about 1,200 tokens per memory operation vs about 16,900. Link generation is the critical part; quality depends on the underlying model; text only | Linked, attributed notes suit cross-child memory; update-in-place risks the collapse seen in ACE unless done by delta. |
| [ReSum](https://arxiv.org/html/2509.13313v3) (Wu et al.) | Preprint; arXiv 16 Sep 2025, v3 26 Mar 2026 | Triggered goal-oriented summary tool; RL variant for the summarizer | About +4.5% over ReAct untrained, +8.2% more with RL; BrowseComp Pass@1 12.8% to 16.0% | A specialized summarizer model helps; train the compressor, not just the agent. |
| [MEM1](https://arxiv.org/html/2506.15841v2) (Zhou et al.) | ICLR 2026 poster (conference listing); arXiv 18 Jun 2025 | Constant-size internal state merged each turn; earlier turns dropped; PPO training on a 7B model | Uses 27.1% of the peak tokens and 29.3% of the time of a 14B baseline on a 16-objective QA task | Small models can run in near-constant context, but only where rewards are verifiable. |

**What this adds to the brief**

- **Compaction timing and detail are learnable.** PACE, ReSum and ACON (ICML 2026, above) all learn or predict what to keep. For a harness serving small models, this supports training or distilling a compressor instead of hand-writing summary prompts.
- **Subgoal boundaries are natural compaction points.** HiAgent and the self-compaction work agree, and a child finishing its subtask is the same event as its return, so one compression step can serve both.
- **Trained memory is a different tradeoff.** MemAgent and MEM1 need RL and verifiable rewards; the training-free methods (ReSum untrained, SelfCompact, ACE) are the realistic starting point for TurboGoost, with trained compressors as a later upgrade.
- **Gap that remains.** None of the six measures constraint survival, boundary survival or handoff fidelity, so the governance and boundary tests in the failure-modes table are still the only direct evidence on those risks.

## Second-pass verification notes

This pass checked submission dates on arXiv, confirmed venues where a listing exists, and read the full results pages for HiAgent, MemAgent and A-Mem instead of abstracts. Corrections are already applied in the sections above.

**Corrections made**

- MEM1 is a peer-reviewed paper: the ICLR 2026 site lists it as a poster ([listing](https://iclr.cc/virtual/2026/poster/10008961)). It was labeled a preprint earlier.
- The DELM paper's first author is Mao, with five co-authors; it was first submitted 9 Jun 2026 and revised 4 Oct 2026 ([arXiv](https://arxiv.org/abs/2606.10662)).
- MemAgent's abstracts disagree on extrapolation loss (under 5% on arXiv, under 10% in the ICLR abstract); both are now shown.
- HiAgent's gains are now stated with their limits: one backbone, one benchmark, and ablations on a single task.
- Three undated sources now carry arXiv dates: Xia et al. (30 Jun 2026), Huang et al. (3 Jun 2026) and Wang et al. (29 Aug 2026).

**Sources cited inline and not in the main source table**

| Date | Source | Venue status |
| --- | --- | --- |
| 16 Sep 2026 | [Decomposition Buys Integrity, Not Yield](https://arxiv.org/html/2609.17464v1) (He) | Preprint |
| 9 Jun 2026 | [Decentralized Multi-Agent Systems with Shared Context](https://arxiv.org/abs/2606.10662) (Mao et al.) | Preprint |
| 20 Feb 2026 | [From Lossy to Verified: A Provenance-Aware Tiered Memory](https://arxiv.org/abs/2602.17913) (Zhu et al.) | Preprint |
| 14 Apr 2026 | [Dive into Claude Code](https://arxiv.org/html/2604.14228v1) (Liu et al.) | Preprint |
| Oct 2026 | [Context Compression for LLM Agents: A Survey](https://aclanthology.org/2026.emnlp-main.2396/) (Wang et al.) | EMNLP 2026 |
| Jun 2026 | [ACON](https://www.microsoft.com/en-us/research/publication/acon-optimizing-context-compression-for-long-horizon-llm-agents/) (Kang et al.) | ICML 2026 (per Microsoft Research page) |
| Jul 2026 | [PACE](https://aclanthology.org/2026.acl-long.1252/) (Wei et al.) | ACL 2026 |
| 2025 and 2026 | [MemAgent](https://proceedings.iclr.cc/paper_files/paper/2026/hash/4264ee4376776907c0b87ed70b959585-Abstract-Conference.html), [MEM1](https://arxiv.org/abs/2506.15841), [HiAgent](https://aclanthology.org/2025.acl-long.1575), [A-Mem](https://proceedings.neurips.cc/paper_files/paper/2025/hash/19909c36f51abc4856b4560aff3d36d6-Abstract-Conference.html), [ReSum](https://arxiv.org/abs/2509.13313) | ICLR 2026, ICLR 2026, ACL 2025, NeurIPS 2025, preprint. HiAgent's arXiv version is from 2024; we cite its 2025 publication. |
| Current Dec 2026 | [Claude Code subagent docs](https://code.claude.com/docs/en/subagents) | Vendor docs, undated |

**Still open after this pass**

- **Repository recency:** star counts come from page snapshots; GitHub's API was rate limited, so commit dates and releases are unchecked, and no repository code was read. Claude Code, LangGraph, AutoGen and CrewAI were not counted.
- **Venue for the recursive-LM paper:** the NeurIPS 2026 listing exists, but the arXiv page notes no acceptance, so treat acceptance as likely, not confirmed.
- **PACE units:** the +66.2 and +5.1 gains have no stated units on the page read; the paper itself should be checked before quoting them.
- **Most 2026 handoff evidence is preprint,** from small open-weight models on synthetic tasks, which is why no lesson above is graded Strong.
- **No head-to-head test** of return formats or brief-versus-full visibility exists on small models; this is the main research gap for TurboGoost.

## Links index: papers and repositories

Every paper and repository used in this brief, with direct links. The "Status" column says what the item still needs; numbers refer to the Needs further review table.

**Papers**

| Paper | Links | Status |
| --- | --- | --- |
| What Survives Preregistered Testing in Multi-Agent Handoffs? (Dec 2026) | [arXiv](https://arxiv.org/abs/2612.04274) | Preprint (10, 11, 9) |
| Signed but Not Safe (Nov 2026) | [arXiv](https://arxiv.org/abs/2611.07483) | Preprint (10, 11, 9) |
| Attention Tax, Handoff Tax (Oct 2026) | [arXiv](https://arxiv.org/abs/2610.06069) | Preprint (10, 9) |
| Beyond Token Savings (Sep 2026) | [arXiv](https://arxiv.org/abs/2609.32961) | Preprint (10) |
| Decomposition Buys Integrity, Not Yield (Sep 2026) | [arXiv](https://arxiv.org/abs/2609.17464) | Preprint (10) |
| Facts Without Rules (Aug 2026) | [arXiv](https://arxiv.org/abs/2608.29028) | Preprint (10, 11, 9) |
| Context Compaction Theory (Aug 2026) | [arXiv](https://arxiv.org/abs/2608.01326) | Preprint (10, 9) |
| Self-Compacting Language Model Agents (Jul 2026) | [arXiv](https://arxiv.org/abs/2606.23525) | Preprint (10, 9) |
| Governance Decay (Jun 2026) | [arXiv](https://arxiv.org/abs/2606.22528) | Preprint (10, 11) |
| Diagnosing and Mitigating Context Rot in Long-horizon Search (Jun 2026) | [arXiv](https://arxiv.org/abs/2606.29718) | Preprint (10) |
| What Should Agents Say? (Jun 2026) | [arXiv](https://arxiv.org/abs/2606.05304) | Preprint (10) |
| Decentralized Multi-Agent Systems with Shared Context (Jun 2026) | [arXiv](https://arxiv.org/abs/2606.10662) | Preprint (10) |
| Slipstream (May 2026) | [arXiv](https://arxiv.org/abs/2605.08580) | Preprint (10) |
| Dive into Claude Code (Apr 2026) | [arXiv](https://arxiv.org/abs/2604.14228) | Preprint (10) |
| Inside the Scaffold (Apr 2026) | [arXiv](https://arxiv.org/abs/2604.03515) | Preprint (10, 9) |
| Context Cartography (Mar 2026) | [arXiv](https://arxiv.org/abs/2603.20578) | Position paper, preprint (10) |
| From Lossy to Verified: TierMem (Feb 2026) | [arXiv](https://arxiv.org/abs/2602.17913) | Preprint (10, 13) |
| Recursive Language Models | [arXiv](https://arxiv.org/abs/2512.24601), [NeurIPS 2026 listing](https://neurips.cc/virtual/2026/poster/154541) | Acceptance unconfirmed (4) |
| Agentic Context Engineering (ACE) | [arXiv](https://arxiv.org/abs/2510.04618), [ICLR 2026 listing](https://iclr.cc/virtual/2026/10018667) | ICLR 2026 |
| ReSum | [arXiv](https://arxiv.org/abs/2509.13313) | Preprint (10) |
| MEM1 | [arXiv](https://arxiv.org/abs/2506.15841), [ICLR 2026 listing](https://iclr.cc/virtual/2026/poster/10008961) | ICLR 2026 (9) |
| MemAgent | [arXiv](https://arxiv.org/abs/2507.02259), [ICLR 2026 paper page](https://proceedings.iclr.cc/paper_files/paper/2026/hash/4264ee4376776907c0b87ed70b959585-Abstract-Conference.html) | ICLR 2026 (7, 9) |
| HiAgent | [arXiv](https://arxiv.org/abs/2408.09559), [ACL 2025](https://aclanthology.org/2025.acl-long.1575) | ACL 2025 (8) |
| A-Mem | [arXiv](https://arxiv.org/abs/2502.12110), [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/19909c36f51abc4856b4560aff3d36d6-Abstract-Conference.html) | NeurIPS 2025 (8) |
| PACE | [ACL 2026](https://aclanthology.org/2026.acl-long.1252/) | ACL 2026 (6) |
| ACON | [Microsoft Research page](https://www.microsoft.com/en-us/research/publication/acon-optimizing-context-compression-for-long-horizon-llm-agents/) | ICML 2026 unconfirmed (5) |
| Context Compression for LLM Agents: A Survey | [ACL Anthology (EMNLP 2026)](https://aclanthology.org/2026.emnlp-main.2396/) | EMNLP 2026 |
| Context Rot (Chroma, 2025) | [report](https://www.trychroma.com/research/context-rot) | Technical report |

**Repositories** (star counts are snapshots; see items 1 to 3)

| Repository | Link | Stars | Snapshot |
| --- | --- | --- | --- |
| opencode | [github.com/anomalyco/opencode](https://github.com/anomalyco/opencode) | 229.5k | 27 Nov 2026 |
| codex | [github.com/openai/codex](https://github.com/openai/codex) | 133.8k | 8 Nov 2026 |
| OpenHands | [github.com/OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | 94.0k | 22 Nov 2026 |
| mem0 | [github.com/mem0ai/mem0](https://github.com/mem0ai/mem0) | 68.1k | 30 Oct 2026 |
| deepagents | [github.com/langchain-ai/deepagents](https://github.com/langchain-ai/deepagents) | 31.1k | 7 Nov 2026 |
| letta | [github.com/letta-ai/letta](https://github.com/letta-ai/letta) | 25.4k | 7 Nov 2026 |
| adk-python | [github.com/google/adk-python](https://github.com/google/adk-python) | 22.0k | 28 Oct 2026 |
| rlm | [github.com/alexzhang13/rlm](https://github.com/alexzhang13/rlm) | 5.6k | 20 Sep 2026 |
| Awesome-Long-Horizon-Agents | [github.com/RUC-NLPIR/Awesome-Long-Horizon-Agents](https://github.com/RUC-NLPIR/Awesome-Long-Horizon-Agents) | 839 | 17 Oct 2026 |

Vendor and framework pages are linked in the annotated source table above.
