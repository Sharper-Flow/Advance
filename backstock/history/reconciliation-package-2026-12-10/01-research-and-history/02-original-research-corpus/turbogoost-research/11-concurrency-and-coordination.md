# Concurrency and coordination: how parallel agents share state without conflict

TurboGoost research, concept 9 of 14 · Dec 9, 2026

## Short answer

Parallel agents do not share state safely by default. The 2026 literature treats this as a classic concurrency-control problem with one twist: an agent's read-to-write gap is minutes of LLM reasoning, so locks stall everyone and plain optimistic retries throw away expensive work. The designs that worked best in the sources reviewed combine four things: (1) declare write scope before starting and partition work so scopes do not overlap, (2) isolate execution (worktrees or per-agent shards), (3) commit through a short, version-checked gate that returns a diff to the loser, and (4) run a semantic check after merging, because textually clean merges still break (blind-merge interference in 105 of 108 constructed runs, [Xia et al., Sep 2026](https://arxiv.org/html/2609.25396)).

For TurboGoost the recommended default is **declared ownership + a version-checked commit gate + a test-gated merge queue**, with speculative repair (CoAgent-style) reserved for shared-state domains that have no natural partition.

Evidence quality is uneven. Most results are small preprints, most were read only through fetch summaries (dates were confirmed on arXiv listings in a second pass), and no source compares all approaches head to head. See the source list for flags.

## Critical lessons and patterns

Evidence scale used here: **Strong** = measured at scale or independently replicated; **Moderate** = measured in one study or one organization's production report; **Weak** = argument, tiny sample or constructed tasks. No lesson below reaches Strong, because every study is a single, mostly unreviewed preprint or a company self-report.

| # | Lesson | Evidence | What it means for TurboGoost |
| --- | --- | --- | --- |
| 1 | **Never hold a lock across LLM inference.** Cursor's lock-based coordination cut 20 agents to about 2-3 agents of throughput, and crashed holders broke it. | Moderate (one organization, [Cursor, 14 Jan 2026](https://cursor.com/blog/scaling-agents)), backed by Weak argument ([Tacnode](https://www.tacnode.io/post/multi-agent-concurrency-control)) | No ordinary-edit locks. Leases with fencing tokens only for rare exclusive resources. |
| 2 | **Declare write scope before work starts, and enforce it.** A planner with disjoint scopes and producer-first merge order reached 9/9 clean trees against 1/9 uncoordinated. | Moderate in simulation; Weak with live agents (small K, hand-declared scopes) ([Muku](https://arxiv.org/pdf/2610.07261), [Nikolaev](https://arxiv.org/pdf/2607.21909v1)) | Make a scope manifest a required output of decomposition. Check the planner's proposed scopes mechanically. |
| 3 | **Clean merges are not correct merges.** Patches passing alone failed together in 105 of 108 constructed runs; CRDT replicas always converged yet 5-10% of runs had semantic conflicts. Real mined PR pairs showed almost none. | Weak to Moderate: constructed tasks plus one preliminary manual check ([Xia et al.](https://arxiv.org/html/2609.25396), [Pugachev](https://arxiv.org/html/2510.18893v1)) | Always run the combined test set in a merge queue. Treat convergence as necessary, never sufficient. |
| 4 | **Isolation needs a gate; shared workspaces need mediation.** Unmediated "soft isolation" scored below a single agent (55.5 vs 57.2); worktrees plus a test-gated merge scored 63.3. A version-checked mediated workspace beat worktrees (46.2 vs 24.6 weighted). | Moderate each, from two separate preprints that were not compared with each other ([Geng and Neubig](https://arxiv.org/html/2603.21489), [Liu et al.](https://arxiv.org/html/2605.20563v1)) | Never let agents write a shared tree directly. Choose worktrees plus merge gate first; add a version-checked commit API when agents must see each other's progress. |
| 5 | **A rejection should teach, not just fail.** The agent that loses a write needs the current content, a diff and the list of stale dependencies, plus a short reservation to stop retry loops. | Weak to Moderate (one preprint, [Liu et al.](https://arxiv.org/html/2605.20563v1); the S-Bus 409 results are on a different workload) | Design the commit API's error payload as part of the agent's context. |
| 6 | **More agents is not better.** Four engineers beat eight on Commit0-Lite; Claude Code advises 3-5; Cursor's flat self-coordination made agents risk-averse until it added planner and worker roles. | Moderate ([CAID](https://arxiv.org/html/2603.21489), [Cursor](https://cursor.com/blog/scaling-agents)); vendor guidance ([Claude Code docs](https://code.claude.com/docs/en/agent-teams)) | Default concurrency cap of about 4, raised only with measured gains. Use hierarchy, not peer negotiation. |
| 7 | **File isolation does not isolate everything.** Agents still clash over APIs, configs, test environments and design decisions. | Weak (practitioner argument, [Villega](https://perevillega.com/posts/2026-06-08-one-agent-to-many/)) | Put non-file resources in the manifest too, and gate parallelism on an admission test. |

**Adopt**

- A scope manifest per work item, with an exact base version and declared produced and consumed contracts.
- Worktree or shard isolation, merged through one queue that runs the combined tests.
- A version-checked commit gate with a diff-bearing rejection, for any state agents share while running.
- Dependency-gated dispatch and a concurrency cap near four.
- A short contract note to dependent agents whenever a merge changes an interface they consume.
- Explicit reducers for shared structured state such as findings lists.

**Avoid**

- Locks or leases held across a model call for ordinary writes.
- Agents writing directly into one shared working tree.
- An agent acting as the merge integrator (Cursor dropped this role as a bottleneck).
- Relying on CRDT or textual merge success as proof of correctness.
- Peer-to-peer free-form negotiation as the main coordination channel.
- Scaling agent count before measuring conflict, rejection and retry rates.

## Key findings

1. **The problem is framed as concurrency control.** A June 2026 position paper maps multi-agent failures onto stale reads, lost updates and inconsistent outcomes, and argues concurrency control should be first-class ([Yang et al.](https://arxiv.org/abs/2608.18092)). It reports no experiments. A vendor post makes the same timing argument: classic mechanisms assume a short read-to-write gap, and agents spend seconds to minutes reasoning in it ([Tacnode, Oct 2026](https://www.tacnode.io/post/multi-agent-concurrency-control); vendor with a product in this space).
2. **Locks fail at scale.** Cursor's first design used a shared file with locks. With 20 agents, throughput fell to roughly two or three agents' worth, because agents held locks too long, crashed holding them, or skipped them. Cursor moved to optimistic checks, then to planners that create tasks and workers that execute without coordinating ([Cursor via ZenML summary](https://www.zenml.io/llmops-database/scaling-multi-agent-autonomous-coding-systems)).
3. **Version-checked writes plus a rich rejection beat worktree-only isolation in one study.** STORM mediates all file access, validates that every file an agent read is unchanged at write time, and returns the current content, a diff and the stale dependencies on rejection. On Commit0-Lite with Sonnet 4.6 it scored 46.2 weighted, against 24.6 for git worktrees and 20.7 for a single agent ([Liu et al., 2026](https://arxiv.org/html/2605.20563v1)).
4. **Worktree isolation plus merge gating also works, and soft isolation does not.** CAID gives each engineer a worktree, assigns only tasks whose prerequisites are merged, and merges after tests pass. Shared-workspace "soft isolation" scored 55.5 on PaperBench, below the single agent (57.2), while worktrees scored 63.3. Four engineers beat eight on Commit0-Lite, and wall-clock time was not substantially reduced ([Geng and Neubig, 2026](https://arxiv.org/html/2603.21489)).
5. **Declaring scope before writing is the strongest lever, when scope is accurate.** A scheduling planner that assigns disjoint file scopes and orders merges producers-first reached clean-tree success 9/9 in simulation, against 1/9 with no coordination and 4/9 with reactive detection. With live agents it reached 1.00 on contract migration for Opus 4.8 and GPT-5-Codex, and 0.60 for Haiku 4.5, against 0.00 for both baselines. Scopes were hand-declared, not inferred ([Muku, 2026](https://arxiv.org/pdf/2610.07261)). Claim Plane adds declared change intents with committed and contingent operations and fencing tokens, but its six-pair feasibility test is too small to compare ([Nikolaev, Jul 2026](https://arxiv.org/pdf/2607.21909v1)).
6. **Clean merges are not correct merges.** Patches that pass alone fail together when one changes an interface another relies on. A \~130-token description of the finished change cut synthetic interference from 2.50 to 0.04 and recovered 82% of constructed cases; mined real Django PR pairs showed almost no interference, so the constructed rates do not estimate real-world frequency ([Xia et al., Sep 2026](https://arxiv.org/html/2609.25396)). CRDTs show the same gap: CodeCRDT replicas always converged, yet an estimated 5-10% of runs had semantic conflicts ([Pugachev, Oct 2025](https://arxiv.org/html/2510.18893v1); [Meiklejohn, Dec 2026](https://christophermeiklejohn.com/ai/agents/mas-series/2026/12/06/mas-wave3-02-shared-memory-contradictions.html)).
7. **Speculative repair is a credible alternative for shared external state.** CoAgent fixes a serialization order at launch, applies writes in place, notifies affected readers, and lets the agent's LLM repair only invalidated steps, using registered inverse operations to undo misplaced writes. It stayed within 5% of serial correctness with a 1.4x speedup and near-serial token cost on ten contended workloads ([Lyu et al., Jun 2026](https://arxiv.org/abs/2606.15376)).
8. **Read-set tracking can be automated, with limits.** S-Bus rebuilds an agent's read set from its HTTP GETs and rejects stale commits with a 409. It reports zero corruptions across 427,308 conflicts, but observed only 26.1% of reads in a single step, and it hurt single-shard collaborative writing ([Khan, 2026](https://arxiv.org/html/2605.17076v1); May 2026, v2 on 22 May; page read in part).
9. **Production tools lean on ownership and file-locked claiming.** Claude Code agent teams use a shared task list with file-locked claiming and dependency blocking, and advise that each teammate own a different set of files. Same-file edits and highly dependent work are explicitly better handled by a single session ([Claude Code docs, read 9 Dec 2026](https://code.claude.com/docs/en/agent-teams)).
10. **Non-file conflicts are not covered by file isolation.** Agents can still clash over a shared API, configuration, a test environment or architectural choices; review capacity is the scarce resource ([Villega, Jun 2026](https://perevillega.com/posts/2026-06-08-one-agent-to-many/)).

## Comparison of approaches

Approaches are ordered from least to most runtime machinery. "Evidence" is the strongest result found, not a head-to-head comparison.

| Approach | How it prevents conflict | Strengths | Weaknesses | Evidence |
| --- | --- | --- | --- | --- |
| Pessimistic locks / leases | Block other writers for the whole think time; leases add expiry and fencing tokens | Simple and correct | Stalls on long inference; crashed holders; lost throughput | Cursor: 20 agents fell to about 2-3 agents of throughput ([ZenML summary](https://www.zenml.io/llmops-database/scaling-multi-agent-autonomous-coding-systems)) |
| Single-writer queue / integrator | One owner serializes writes per key or per merge | Easy to reason about | Throughput cap; bottleneck if the integrator is an agent | Cursor dropped its integrator role; Tacnode notes the cap ([Tacnode](https://www.tacnode.io/post/multi-agent-concurrency-control)) |
| Declared scope and ownership (partition up front) | Disjoint file or region scopes, merge order by dependency | Prevents most conflicts before any work; deterministic | Scope must be accurate; serializes overlapping work; hand-declared in studies | NP-Bench 9/9 clean trees vs 1/9 ([Muku](https://arxiv.org/pdf/2610.07261)); Claim Plane static 6/6 but all serialized ([Nikolaev](https://arxiv.org/pdf/2607.21909v1)) |
| Worktree isolation + merge gate | Each agent edits its own copy; merge only after tests | Easy with git; avoids in-flight overwrites | Conflicts surface late; merge-time repair is costly; does not catch semantic breaks alone | CAID +14.7 pts Commit0, +25.6 pts PaperBench vs single agent ([Geng and Neubig](https://arxiv.org/html/2603.21489)) |
| Optimistic version check with rich rejection | Reject a write if anything the agent read changed; return diff and stale dependencies; short reservation after rejection | Fine-grained; no blocking; loser repairs from a fresh baseline | Retries waste tokens under contention; file-level granularity; needs mediated tools | STORM 46.2 vs 24.6 (worktrees) on Commit0-Lite ([Liu et al.](https://arxiv.org/html/2605.20563v1)) |
| Automatic read-set capture (middleware) | Infer read sets from observed reads; reject stale commits | No agent code changes | Observes only part of reads (26.1% in one step); harmful in single-shard writing | Zero corruptions in 427,308 conflicts ([Khan](https://arxiv.org/html/2605.17076v1)); read in part |
| Speculative execution + LLM repair (saga) | Fixed serial order; in-place writes; notify readers; undo via inverse ops | Keeps parallelism and near-serial token cost | Needs undoable, footprint-declared tools; complex middleware | Within 5% of serial correctness, 1.4x speedup ([Lyu et al.](https://arxiv.org/abs/2606.15376)) |
| CRDT shared document + claim protocol | Merge concurrent edits automatically; claim TODOs by write-verify | Lock-free; no character-level merge failures | Convergence is not correctness; 5-10% semantic conflicts; quality scores lower | 600 trials, small tasks ([Pugachev](https://arxiv.org/html/2510.18893v1)) |
| Shared task list with claim locks, plus ownership advice | File lock on task claim; dependency blocking; humans or lead assign file ownership | Practical today; low machinery | Experimental; status can lag; ownership is advisory, not enforced | Vendor docs only ([Claude Code docs](https://code.claude.com/docs/en/agent-teams)) |
| Post-merge semantic check / change notes | Test-gated merge queue; describe finished changes to concurrent agents | Catches what text merges miss | Message condition assumes a complete description of a finished change | \~130-token message cut interference 98% (synthetic) ([Xia et al.](https://arxiv.org/html/2609.25396)) |

## Design patterns for TurboGoost

These are recommendations built from the findings above, not tested designs. Each names the evidence behind it.

1. **Write-scope manifest before dispatch.** Every work item declares files or regions it will write, contracts it consumes and contracts it produces, against an exact base commit. A deterministic planner admits compatible items, serializes overlaps and orders merges producers-first. Unknown overlap fails closed. (Basis: [Muku](https://arxiv.org/pdf/2610.07261), [Nikolaev](https://arxiv.org/pdf/2607.21909v1).) Since scopes were hand-declared in both studies, TurboGoost should have the planning agent propose scopes and enforce them mechanically.
2. **Single owner per resource, many readers.** One agent owns each file, shard or record for the duration of a task; others read only. This is the partition that S-Bus and Claude Code agent teams both assume ([Khan](https://arxiv.org/html/2605.17076v1), [docs](https://code.claude.com/docs/en/agent-teams)). Ownership should be enforced by the tool layer, since the Claude Code docs present it as advice.
3. **Isolated execution, mediated commit.** Agents run in worktrees or private shards and propose changes through a commit gate. The gate records the version of everything the agent read, rejects stale writes, and returns the current content, a diff since the agent's last read and the list of stale dependencies. After a rejection the agent gets a short reservation to avoid retry ping-pong. (Basis: [STORM](https://arxiv.org/html/2605.20563v1), [Tacnode](https://www.tacnode.io/post/multi-agent-concurrency-control): reason on a plain read, then commit through a short transaction.)
4. **Do not hold locks across inference.** Use leases with fencing tokens for the few cases that need exclusion (a migration, a shared environment), never for ordinary edits. (Basis: [Cursor's lock bottleneck](https://www.zenml.io/llmops-database/scaling-multi-agent-autonomous-coding-systems), Tacnode.)
5. **Dependency-gated dispatch.** Hand out only tasks whose prerequisites are already merged, and cap concurrency near three to five workers. (Basis: [CAID](https://arxiv.org/html/2603.21489): four beat eight; Claude Code docs recommend 3-5.)
6. **Contract notes on merge.** When an agent's change alters an interface, the merge step writes a short description of the finished change and delivers it to every agent whose work consumes it. (Basis: [Xia et al.](https://arxiv.org/html/2609.25396), where this is an oracle condition; generating it online is untested.)
7. **Test-gated merge queue as the last line.** Integrate one verified patch at a time and run the combined test set, because convergence and textual cleanliness do not imply correctness. (Basis: Xia et al., [CodeCRDT](https://arxiv.org/html/2510.18893v1), [Meiklejohn](https://christophermeiklejohn.com/ai/agents/mas-series/2026/12/06/mas-wave3-02-shared-memory-contradictions.html).)
8. **Reducers for non-file shared state.** For shared structured state (result lists, findings), give each key an explicit merge rule such as append-only. LangGraph parallel nodes need a reducer when they write the same key, and two overwrites of one key in one step raise an error ([LangGraph docs](https://docs.langchain.com/oss/python/langgraph/graph-api-state)).
9. **Speculative repair as an option, not the default.** Where state is external and cannot be partitioned (a cluster, a document set), adopt CoAgent's pattern: fixed order, in-place writes, notify readers, and require each mutating tool to register an inverse operation ([Lyu et al.](https://arxiv.org/abs/2606.15376)).
10. **Admission test before parallelizing.** Start parallel work only when there is a defined boundary, a known base, an observable completion condition, an integration owner and review capacity; otherwise run serially ([Villega](https://perevillega.com/posts/2026-06-08-one-agent-to-many/)).

## Overlaps with other concepts

- **Recursive decomposition and adaptive orchestration:** the dependency graph and scope manifest are produced by decomposition, and a wrong scope forces a replan. Serializing overlapping work is a runtime change of structure.
- **Context isolation:** isolation of execution (worktrees) is not isolation of context; the return path and the contract notes in pattern 6 are where they meet.
- **Dynamic delegation:** ownership is assigned at delegation time, so the owner of each resource is a delegation output.
- **Evidence-driven replanning:** a rejected write or a failed merge test is evidence that invalidates a plan; CoAgent's notify-and-repair is a replanning mechanism.
- **Verification and escalation:** the merge gate, test-gated queue and escalation when a conflict is not resolvable by the loser.
- **Durable state and memory:** versioned shared state and checkpoints are the same substrate; fencing tokens and undo logs also support resumption.
- **Budgets and stopping:** retries after rejection spend tokens; reservations and concurrency caps bound that cost.
- **Security and trust boundaries:** enforced write scopes double as permission scoping; a shared mutable store is also an injection path between agents.
- **Observability:** conflict, rejection and retry counts are the metrics that show whether coordination is working.

## Open questions

- Can scopes be inferred or proposed reliably by a planning agent, or do they need human or static-analysis input? Both scope-declaration studies hand-declared them.
- What conflict granularity is right: file, symbol or region? STORM names file-level granularity as a limit; Claim Plane's region promotion was only tested on six pairs.
- How often do real parallel workloads hit semantic conflicts? Mined Django PRs showed almost none; constructed tasks showed nearly all. Online generation of contract notes during parallel work is untested.
- When does speculative repair (CoAgent) beat declared ownership on cost and correctness, and what does it take to make arbitrary tools undoable?
- Does S-Bus-style automatic read-set capture hold when agents read through shell commands rather than HTTP?
- How do these results transfer to smaller, cheaper models? Only Muku's study reports a small model (Haiku 4.5, 0.60 vs 1.00 for larger models).
- No source compares ownership, version gating, worktrees and CRDTs on one benchmark. TurboGoost may need its own comparison harness.
- Repository coverage gap: the high-star frameworks listed below were checked for popularity only; their concurrency semantics beyond LangGraph reducers were not verified. Two on-topic repositories (clash, hadron) were read at README level only.

## Needs further review

Everything in this document is unverified at the level of the original source unless the source table says "Full". The items below are the ones to check before TurboGoost relies on them. Page text came from a fetch tool that summarizes and sometimes returns stored copies retrieved weeks earlier (Oct to Dec 2026), so figures and wording may differ from the live page.

| Priority | Item | Link | Why unverified | Check needed |
| --- | --- | --- | --- | --- |
| High | Muku, NP-Bench and planner | [arXiv 2610.07261](https://arxiv.org/abs/2610.07261) | Summary only; model names and run counts (K) came from the summary; scopes hand-declared | Read the PDF tables; confirm model versions and K; check whether scope accuracy was ever varied |
| High | Liu et al., STORM | [arXiv 2605.20563](https://arxiv.org/abs/2605.20563) | Summary only; benchmark scores quoted from the summary; not compared with CAID | Verify the Commit0-Lite and PaperBench tables and baselines; check cost per point |
| High | Geng and Neubig, CAID | [arXiv 2603.21489](https://arxiv.org/abs/2603.21489) | Summary only; the page lists v1 (23 Mar 2026) and v2 (8 Jul 2026) and I did not check which version the figures come from | Compare v1 and v2 tables; confirm the 55.5 vs 63.3 PaperBench numbers |
| High | Xia et al., stale benchmark | [arXiv 2609.25396](https://arxiv.org/abs/2609.25396) | Summary only; 105/108 and 82% figures are constructed tasks; model named GPT-5.5 in the summary | Read the method section; confirm what "constructed" means; check workshop acceptance (EXPRESS '26) |
| High | Lyu et al., CoAgent | [arXiv 2606.15376](https://arxiv.org/abs/2606.15376) | Abstract page only; 5% and 1.4x figures unchecked | Read the evaluation; confirm workloads and baselines |
| High | Yang et al., position paper | [arXiv 2608.18092](https://arxiv.org/abs/2608.18092) | Listing shows v1 on 6 Jun 2026 but the ID implies August 2026 | Open the arXiv listing and submission history to settle the date; confirm no venue |
| Medium | Khan, S-Bus | [arXiv 2605.17076](https://arxiv.org/abs/2605.17076) | Last 20,000 of 120,000 characters unread; single author; v2 differs from v1 | Read the rest; check the single-shard harm result and the author's own limitations |
| Medium | Nikolaev, Claim Plane | [arXiv 2607.21909](https://arxiv.org/abs/2607.21909) | Summary only; six pairs, one seed, author says too small for comparison | Treat as a design idea; look for a follow-up with larger evaluation |
| Medium | Pugachev, CodeCRDT | [arXiv 2510.18893](https://arxiv.org/abs/2510.18893) | Summary only; 5-10% semantic conflicts from a 60-run manual check | Read the method; check whether a larger conflict count was published later |
| Medium | Zhou et al., LatticeMind | [arXiv 2608.08236](https://arxiv.org/abs/2608.08236) | Abstract page only; EMNLP 2026 claim comes from Meiklejohn only | Confirm acceptance on the EMNLP 2026 program; read the results |
| Medium | Volkov, Li, Luo, StateFuse | [arXiv 2607.05844](https://arxiv.org/abs/2607.05844) | Abstract page only | Read the loop experiment; decide whether conflict-preserving memory applies to TurboGoost |
| Medium | Cursor, scaling long-running autonomous coding | [cursor.com/blog/scaling-agents](https://cursor.com/blog/scaling-agents) | Company self-report; summary of the post; no controlled comparison; the "20 agents to 2-3" figure is Cursor's own | Read the full post; look for any follow-up with measured numbers |
| Medium | Tacnode, six mechanisms | [tacnode.io post](https://www.tacnode.io/post/multi-agent-concurrency-control) | Vendor with a product in this space; illustrative numbers | Use for taxonomy only; cross-check against Kleppmann's fencing-token essay and database docs |
| Medium | Meiklejohn, MAS series wave 3.2 | [christophermeiklejohn.com](https://christophermeiklejohn.com/ai/agents/mas-series/2026/12/06/mas-wave3-02-shared-memory-contradictions.html) | Secondary blog; I relied on its list of preprints | Open each preprint below before citing them |
| Medium | Claude Code agent teams docs | [code.claude.com docs](https://code.claude.com/docs/en/agent-teams) | Living page, undated, marked experimental; read 9 Dec 2026 | Re-read before implementation; record the Claude Code version |
| Low | Villega, From One Agent to Many | [perevillega.com](https://perevillega.com/posts/2026-06-08-one-agent-to-many/) | Summary; practitioner blog | Optional full read |
| Low | LangGraph docs (reducers, Overwrite, Send) | [LangGraph graph API docs](https://docs.langchain.com/oss/python/langgraph/graph-api-state) | Excerpts via a docs index only | Read the full state and control-flow pages |
| Low | ZenML copy of the Cursor post | [zenml.io entry](https://www.zenml.io/llmops-database/scaling-multi-agent-autonomous-coding-systems) | Secondary; undated | Drop once the original is fully read |

### Cited by others, not opened

These come from Meiklejohn's list. Their IDs and one-line descriptions are his, so I have not confirmed titles, dates or claims.

| Item | Link | Check needed |
| --- | --- | --- |
| Chronos (Sep 2026, Zhou, Madden, Stonebraker et al.) | [arXiv 2609.14889](https://arxiv.org/abs/2609.14889) | Open; confirm relevance to shared state |
| Knowing the Store (Oct 2026, Mullick and Tüzün) | [arXiv 2610.04794](https://arxiv.org/abs/2610.04794) | Open; confirm relevance |
| Mine or Yours? (Oct 2026, Xu) | [arXiv 2610.33020](https://arxiv.org/abs/2610.33020) | Open; confirm relevance |
| Read Boundaries in Agent Memory (Nov 2026, Qiu and Chen) | [arXiv 2611.19264](https://arxiv.org/abs/2611.19264) | Open; likely relevant to snapshot-consistent reads |
| MemShift (Nov 2026, Xu et al.) | [arXiv 2611.02338](https://arxiv.org/abs/2611.02338) | Open; confirm relevance |
| Chorus (Jul 2026, MingLLM / Loom Research) | No link found | Search for the technical report; syntax-level code merging is the claim to check |

### Repositories

- **Star counts are a 9 Dec 2026 snapshot** from the GitHub search API. Re-pull them before quoting; they change daily.
- **Not read at all (popularity only):** [OpenHands](https://github.com/OpenHands/OpenHands), [MetaGPT](https://github.com/FoundationAgents/MetaGPT), [AutoGen](https://github.com/microsoft/autogen), [CrewAI](https://github.com/crewAIInc/crewAI), [OpenAI Agents SDK](https://github.com/openai/openai-agents-python), [A2A](https://github.com/a2aproject/A2A), [Google ADK](https://github.com/google/adk-python), [Yjs](https://github.com/yjs/yjs), [Automerge](https://github.com/automerge/automerge). Check: how each handles parallel writers to shared state.
- **README read only:** [clash](https://github.com/clash-sh/clash), [hadron](https://github.com/s0lda/hadron), [microsoft/agent-framework](https://github.com/microsoft/agent-framework). Check: read the code for how conflicts are detected and how stale edits are rejected; confirm agent-framework's relation to AutoGen and why its star count is low.
- **Description only:** [operator-oss](https://github.com/iishyfishyy/operator-oss). Check: read the README.
- **Docs excerpts only:** [LangGraph](https://github.com/langchain-ai/langgraph). Check: confirm behavior on current main.

## Annotated sources

Read status: **full** = fetched and read as a page; **summary** = fetched through a summarizing tool, details not independently verified; **snippet** = search result only. Numbers in this document come from summaries unless marked full. Dates are as shown on the source; where a source gave none, that is stated.

### Papers and preprints

| Date | Source | Role | Read status and caveats |
| --- | --- | --- | --- |
| 6 Dec 2026 | [Meiklejohn, MAS series wave 3.2](https://christophermeiklejohn.com/ai/agents/mas-series/2026/12/06/mas-wave3-02-shared-memory-contradictions.html) | Survey of shared-memory contradictions and CRDT limits; pointer list to later preprints | Summary. Blog, secondary. Its claim that LatticeMind appeared at EMNLP 2026 is unconfirmed: the arXiv page names no venue |
| 5 Oct 2026 | [Muku, NP-Bench and scheduling planner](https://arxiv.org/pdf/2610.07261) | Declared scopes, merge ordering, live-agent results | Summary. v1 only, no venue listed; single author; scopes hand-declared |
| 19 Oct 2026 | [Tacnode, six concurrency mechanisms](https://www.tacnode.io/post/multi-agent-concurrency-control) | Locks, leases, conditional writes, serializable transactions compared | Summary. Vendor post; illustrative numbers only |
| 21 Sep 2026 | [Xia, Wu, Park, "Passes Alone, Fails Together"](https://arxiv.org/html/2609.25396) | Semantic merge interference benchmark | Summary. Workshop paper (EXPRESS '26, per the page); constructed rates are not real-world estimates |
| 8 Aug 2026 | [Zhou et al., LatticeMind](https://arxiv.org/abs/2608.08236) | Conflict-aware memory with status tracking; reconciliation at write time | Abstract page only. v1; no peer-reviewed venue listed. Relevant to shared memory rather than code files |
| 24 Jul 2026 | [Nikolaev, Claim Plane](https://arxiv.org/pdf/2607.21909v1) | Change intents, admission control, dynamic scope | Summary. v1 only, no venue; six-pair, one-seed feasibility check |
| 7 Jul 2026 | [Volkov, Li, Luo, StateFuse](https://arxiv.org/abs/2607.05844) | Conflict-preserving CRDT memory contract | Abstract page only. All methods tied on accuracy; benefit is safer abstention |
| 13 Jun 2026 | [Lyu et al., CoAgent](https://arxiv.org/abs/2606.15376) | Speculative execution and LLM-driven repair | Summary of abstract page; results not independently checked |
| 6 Jun 2026 | [Yang et al., position paper](https://arxiv.org/abs/2608.18092) | Frames MAS failures as concurrency anomalies | Summary. Position paper, no experiments, no venue listed. Unresolved: the arXiv ID (2608) implies August, but the listing shows v1 on 6 Jun 2026 |
| 19 May 2026 | [Liu et al., STORM](https://arxiv.org/html/2605.20563v1) | Version-checked mediated workspace | Summary. v1 only, no venue listed |
| 16 May 2026 (v2 22 May) | [Khan, S-Bus](https://arxiv.org/html/2605.17076v1) | Automatic read-set reconstruction, optimistic concurrency middleware | Summary of the first 100,000 of 120,000 characters; single author; v2 added a human check of the LLM judge (kappa 0.93 on a sample); no venue |
| 23 Mar 2026 (v2 8 Jul 2026) | [Geng and Neubig, CAID](https://arxiv.org/html/2603.21489) | Worktree isolation, dependency graph, merge gate | Summary of the page; the figures may come from either version and I did not check which. No venue listed |
| 18 Oct 2025 | [Pugachev, CodeCRDT](https://arxiv.org/html/2510.18893v1) | CRDT-based lock-free code generation | Summary. Within the 2025 floor; small tasks, LLM-judged quality, 5-10% semantic-conflict estimate from a preliminary 60-run check |

### Engineering write-ups and docs

| Date | Source | Role | Read status and caveats |
| --- | --- | --- | --- |
| Read 9 Dec 2026 | [Claude Code agent teams docs](https://code.claude.com/docs/en/agent-teams) | Task claiming with file locks, ownership advice, limitations | Full. Living page, undated; marked experimental |
| Read 9 Dec 2026 | [LangGraph graph API docs, via Context7](https://docs.langchain.com/oss/python/langgraph/graph-api-state) | Reducers, super-steps, Send fan-out, overwrite errors | Excerpts through a docs index, not the full pages |
| 8 Jun 2026 | [Villega, From One Agent to Many](https://perevillega.com/posts/2026-06-08-one-agent-to-many/) | Admission test, non-file conflicts, review capacity | Summary. Practitioner blog |
| 14 Jan 2026 | [Wilson Lin, Cursor: scaling long-running autonomous coding](https://cursor.com/blog/scaling-agents) | Locks, then optimistic checks, then planner-worker; dropped integrator | Summary of the original post (date and author confirmed). Company self-report; no controlled comparison |
| Undated | [ZenML LLMOps entry on the Cursor post](https://www.zenml.io/llmops-database/scaling-multi-agent-autonomous-coding-systems) | Secondary copy of the Cursor material | Summary. Superseded by the original above; kept because some findings cite it |

### High-star GitHub repositories (star counts read 9 Dec 2026)

| Repo | Stars | Relevance | Status |
| --- | --- | --- | --- |
| [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | 95,179 | Coding agent platform; popularity check only | Not read |
| [FoundationAgents/MetaGPT](https://github.com/FoundationAgents/MetaGPT) | 71,601 | Multi-agent software team; last push Jan 2026 | Not read |
| [microsoft/autogen](https://github.com/microsoft/autogen) | 61,978 | Multi-agent framework; last push 12 Nov 2026 | Not read |
| [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | 61,641 | Role-based multi-agent framework | Not read |
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | 46,016 | Super-step parallelism with reducers | Docs excerpts read |
| [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | 31,113 | Agent SDK; popularity check only | Not read |
| [a2aproject/A2A](https://github.com/a2aproject/A2A) | 26,895 | Agent-to-agent protocol; messaging, not shared-state control | Not read |
| [yjs/yjs](https://github.com/yjs/yjs) | 23,157 | CRDT library used by CodeCRDT | Not read beyond the paper's use |
| [google/adk-python](https://github.com/google/adk-python) | 22,601 | Agent development kit | Not read |
| [automerge/automerge](https://github.com/automerge/automerge) | 6,774 | CRDT library | Not read |
| [iishyfishyy/operator-oss](https://github.com/iishyfishyy/operator-oss) | 211 | Parallel Claude Code or Codex sessions in git worktrees | Description only |
| [clash-sh/clash](https://github.com/clash-sh/clash) | 66 | MIT Rust CLI that simulates three-way merges between worktrees with git merge-tree and warns before edits (a Claude Code PreToolUse hook returns "ask" on conflict; exit code 2 for CI) | README read. Detection only, no resolution; no benchmarks or measured results |
| [s0lda/hadron](https://github.com/s0lda/hadron) | 33 | Apache-2.0; per-agent worktrees, OS sandboxing, content-hash (blake3) AST edits, and a merge gate that rebases and runs affected-crate tests | README read. Project's own claims; how stale edits are rejected is not described; early, lightly adopted |
| [microsoft/agent-framework](https://github.com/microsoft/agent-framework) | 239 | Lists sequential, concurrent, handoff and group workflows plus checkpointing; migration guides from AutoGen and Semantic Kernel suggest it is their successor | README read. Shared-state and superstep semantics not described there; low star count may reflect a recent or split repository, which I did not check |

The on-topic repositories (worktree orchestrators, conflict detectors, merge gates) have under 250 stars each. The high-star projects are general frameworks whose concurrency behavior I did not verify, apart from LangGraph's reducers. Of the on-topic ones, clash detects conflicts without resolving them, and hadron combines isolation with a test-gated merge, which matches lesson 4 above. No high-star repository found implements ownership manifests or version-gated commits for coding agents. This reflects a limited search, not proof of absence.
