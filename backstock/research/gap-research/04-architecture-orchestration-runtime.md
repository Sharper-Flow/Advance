# Gap research 04: architecture, orchestration, runtime (Q09, Q11, Q12, Q13, Q14)

Date: 2026-12-11. Labels: [AGREED] = principles-and-decisions.md; [HYPOTHESIS] = architectural-hypotheses.md (H01-H11); [EXTERNAL EVIDENCE] = sources below. Nothing here is a decision. Q16 and Q19 are untouched. Pages I fetched myself are marked "fetched"; claims marked "(brief)" are inherited from the existing external-research briefs 03, 11, 12 and were not re-verified by me.

Cross-cutting caveat: nearly all agent-specific evidence is vendor documentation, engineering blogs and single preprints. Almost none is matched-baseline, replicated, professional-software-engineering evidence (cf. Q15).

---

## Q09. What constitutes sufficient architectural agreement before consequential production work?

**External evidence**
- One-way/two-way doors. Bezos's shareholder letter (published 2017, i.e. the FY2016 letter; fetched via Fortune, 11 May 2017, news report of a primary source) separates irreversible "Type 1" decisions from reversible "Type 2" ones and says most decisions are reversible. I could not fetch the passage on over-applying heavy process to Type 2 decisions, so I do not rely on it. [EXTERNAL EVIDENCE: practitioner heuristic, not empirical.]
- Spikes. The XP "spike solution" (James Shore, *Art of Agile Development*, fetched) is a small, isolated, usually throwaway experiment that answers one specific question before production code, stops when answered, and must not be copied into production. This maps closely to the [AGREED] exploration/production distinction.
- ADRs. Fowler's bliki (24 Mar 2026, fetched; practitioner source) describes ~1-page records: decision, context, alternatives, confidence, and triggers for reevaluation; statuses proposed/accepted/superseded; accepted ADRs are superseded, not edited; stored in the repo, one file each. Thoughtworks Radar placed lightweight ADRs at "Adopt" (May 2018, fetched). Nygard's original post was not fetched.
- Existing agent tooling treats plan-before-edit as a permission mode, not an agreement threshold: Claude Agent SDK "plan" mode routes edits to an approval callback (fetched, docs.claude.com agent-loop page).

**Confidence:** medium that risk/reversibility is the right axis (broad practitioner convergence); low that any threshold is empirically calibrated. No study I found measures "sufficient agreement" for agent-driven work.

**Bearing.** Supports [AGREED] section 3 (agreement "scaled to risk and reversibility", exploratory code may precede agreement). Supports [HYPOTHESIS] H04 (version history as accountability) and suggests ADR-style supersede-not-edit plus "revisit triggers" as a cheap rationale format consistent with "concise rationale in change metadata". Counter-evidence/poor transfer: door metaphors came from business decisions; in software, reversibility is a property of data migrations, published APIs, schemas, security posture and cost commitments, not of code in general, and agents make code cheap to rewrite, which may shift more decisions into two-way territory. ADRs record decisions for humans; their value for agent consumption is untested. Heavy ADR habits can become the "decision journal" that [AGREED] says to avoid.

**Remains for Jon:** whether the threshold is a named list of one-way categories (data, public contract, security, spend, user-visible commitments) or a per-task risk judgement; who may declare "sufficient" (user vs agent within Engineering Plan); whether spikes are required before specific one-way categories.

---

## Q11. Fixed workflows vs graph edits vs code regeneration

**External evidence**
- Anthropic, "Building effective agents" (19 Dec 2024, fetched; vendor engineering post): workflows = predefined code paths; agents = LLM dynamically directs process. Recommends the simplest solution, adding complexity only when needed; warns of higher cost and compounding errors; suggests stopping conditions (max iterations) and human checkpoints.
- Anthropic, multi-agent research system (13 Jun 2025, modified Oct 2026, fetched): effort-scaling rules embedded in prompts; resume-from-error with checkpoints; rainbow deployments for in-flight agents; ~4x tokens for agents, ~15x for multi-agent; early failures of 50 subagents for simple queries and duplicate work; says most coding tasks have fewer parallelizable parts and shared-context domains are poor fits.
- Code as action: CodeAct (Wang et al., arXiv 2402.01030, ICML 2024, fetched) reports up to 20% higher success than JSON/text actions across 17 LLMs. This is evidence for code as the action space, not for regenerating the orchestration itself.
- AutoGen (arXiv 2308.08155, Aug 2023, fetched): conversation patterns programmed in natural language and code; abstract states no limitations.
- LangGraph (docs, fetched) offers explicit graph state with checkpointers keyed by thread_id; I found no statement there about graph self-modification.
- Orchestration-edit literature (brief 03, not re-verified): small typed edits from a proven structure are the most credible learned approach (MorphFlow, MASS); a random restructure nearly matched an intelligent one against a weak baseline (ATM); mutation trials cost about 17% extra budget; ungated self-evolution persisted 40/40 attacks; protected limits must live in code the agent cannot edit; in-flight work should stay pinned to the structure it started on.
- Claude Code subagents (docs, fetched): fresh context per subagent, only summary returns, optional worktree isolation, tool allow/deny lists, nesting up to 3 layers by default (configurable), 20 concurrent by default.
- MAST (Cemri et al., arXiv 2503.13657, Mar 2025 rev Oct 2025, fetched): 14 failure modes in 3 groups (system design, inter-agent misalignment, task verification), 1,600+ annotated traces; multi-agent systems often show minimal gains.

**Confidence:** high that "start simple, add autonomy only where open-ended" is vendor consensus; medium that local typed edits are safer than full regeneration; low on the head-to-head (no matched comparison of fixed vs graph-edit vs regenerated code exists in what I found, which is exactly H01's experiment).

**Bearing.** [AGREED] code-as-orchestration is a direction, not a selection; this evidence does not contradict it but shows the safer end of the spectrum is bounded, typed, gated edits with version-pinned in-flight work. Supports [HYPOTHESIS] H01 (and its stated failure mode of regeneration losing constraints), H02 (enforcement outside the mutable layer), H03 (extra agents add overhead and correlated errors). Poor transfer: most evidence is research/QA/benchmarks, not professional SWE with brownfield code.

**Remains for Jon:** whether orchestration revision within a task is allowed to touch anything beyond a declared edit vocabulary; whether in-task adaptation and regeneration are separate tiers; which task shapes justify the H01 experiment first.

---

## Q12. Which of the fourteen concerns share mechanisms; where do they conflict?

**External evidence.** I found no source that maps these fourteen concerns; the list is project-specific. What exists is mechanism-level overlap visible in the sources above:
- One event/state log serves several concerns: Temporal's Event History is "the source of truth" and replay input (fetched, docs.temporal.io/workflows); this is the same substrate needed for durable state (10), observability/replay (13), resumption, and budget accounting (12). The Agent SDK result carries cost, usage, turns and session_id on every outcome (fetched), i.e. accounting and resumption keyed to one id.
- A scope/capability manifest serves decomposition (01), delegation (04), concurrency ownership (11) and security (14) (brief 11 lesson 2; Claude Code tool allow-lists, fetched).
- Hooks (PreToolUse, Stop, SubagentStart/Stop; fetched) are a single enforcement point for security, budget, verification gating and observability, running outside model context.

**Likely conflicts (reasoned from sources, not measured):** context isolation (02) vs result synthesis (09): a subagent returns only a summary, so dependency detail can be dropped; compaction (SDK docs, fetched) may drop early instructions, conflicting with intent preservation (08); budget stops (12) vs durable resumption (10) if a cap discards work; parallelism (11) vs budget (12) since spend overshoots by running subagents; replanning (05) invalidating work vs accepted, retained results; adaptive orchestration (03) vs security (14) because self-modification is the attack surface.

**Confidence:** medium on the shared substrates (consistent across tools); low on the conflict list (inferred). 

**Bearing.** Consistent with [AGREED] "design questions, not fourteen required services" and "logical separation before physical databases". Suggests [HYPOTHESIS] H02/H05 may share one append-only evidence log rather than separate stores. Not a decision.

**Remains for Jon:** whether to build the cross-criterion scenario set first (open-questions Q12 asks for this) and pick which pairs (e.g. 02x09, 10x12, 03x14) to trace.

---

## Q13. Budgets, stopping, false completion, escalation

**External evidence**
- Claude Agent SDK (fetched): caps `max_turns`, `max_budget_usd`; hitting either yields an error result subtype with no `result` field, but cost, usage and session_id are still returned so work can be resumed; spend can exceed the cap by one response plus running subagents; subagent spend counts toward the cap and spawning fails after it. Docs recommend a budget as the default for production agents.
- Brief 12 (not re-verified): hard caps overshoot and some enforcers fail open; stopping needs its own signal; soft budget awareness helps; calibrated stopping works only where an answer is checkable; delegation pays only when a bounded summary can carry the dependency.
- Anthropic (fetched): scale effort to query complexity; stopping conditions and human checkpoints.
- MAST (fetched) lists task-verification failures as one of three failure families, supporting [AGREED] "independent verification, not self-attestation". I did not extract per-mode rates.
- Brief 03/07 style evidence on false completion is outside what I fetched.

**Confidence:** high that caps must be paired with named terminal states and retained work (documented behavior); medium on the rest.

**Bearing.** Supports [AGREED] independent verification and Q13's "retained valid work". Supports [HYPOTHESIS] H09 (a second agent is not automatically independent). Counter-evidence/transfer: budget literature is mostly QA/math; for SWE, a "done" signal can be external (tests, CI, acceptance criteria) which is stronger than the model-confidence stopping in those papers. Frontier behavior is moving fast; defaults documented here are version-specific (SDK v2.1.217+).

**Remains for Jon:** the named outcome set (e.g. success, blocked-needs-user, budget-exhausted-with-partials, failed-verification, abandoned); which authority may raise a budget; who decides when failed verification means "escalate to Jon" vs "agent retries".

---

## Q14. Trustworthy recovery and safe concurrency

**External evidence**
- Durable execution. Temporal (fetched): workflow code must be deterministic and replayable from Event History; Activities (API, LLM calls, file I/O) record results reused on replay; Activities "may be executed multiple times and may even partially complete more than once", so should be idempotent, with idempotency keys such as run ID + activity ID. LangGraph (fetched): checkpointer per thread_id for fault tolerance, persistent backend needed in production; the page does not describe replay semantics or side-effect handling, so I cannot report them. Temporal worker versioning for pinning in-flight runs (brief 03, not re-verified). Anthropic multi-agent system: resume from the failure point, not restart (fetched).
- Concurrency (brief 11 findings; Geng and Neubig, arXiv 2603.21489, submitted 23 Mar 2026, abstract fetched: worktrees plus git commit/merge as isolation primitives; +25.6 points PaperBench, +14.7 Commit0 over single agent). Brief claims not re-verified by me: unmediated shared workspaces underperformed a single agent; version-checked commit gates beat worktrees in one study; declared write scope reduced conflicts; clean merges can still be semantically broken (constructed tasks; real PR pairs showed little); locks held across inference collapse throughput (Cursor); about 4 agents often beats 8.
- Anthropic says most coding tasks are poorly parallelizable (fetched). Claude Code subagent worktrees branch from the default branch, not the parent's HEAD (fetched), which is a hidden version-binding trap.
- Resume caveat: Claude Code resumed subagents keep full conversation history (fetched), so resume restores context, not just state; this differs from [AGREED] "fresh agents resume from durable state without old transcripts".

**Confidence:** high on durable-execution principles (mature, primary docs; but built for deterministic code, and LLM calls are non-deterministic so they must be recorded activities); medium on worktree isolation plus gated merge; low on semantic-conflict rates in real repositories (evidence is constructed).

**Bearing.** Supports [HYPOTHESIS] H11 (concurrency depends on interference and ownership) and the principle's "stale results" concern. Suggests an unstated requirement for H06/[AGREED] resumption: side-effecting steps need idempotency keys and recorded results, otherwise "resume" can repeat external effects (pushes, deploys, tickets). Poor transfer: Temporal assumes a deterministic orchestrator; a code-regenerating orchestrator (H01) breaks replay unless history is pinned to the code version that produced it.

**Remains for Jon:** whether recovery guarantees apply to external side effects or only to repo state; which tasks are admitted to parallelism (ownership manifest) vs serialized; the standard for "trustworthy" (replay reproduces the same accepted state? or just resumable?).

---

## Candidate answers to test (not decisions)
1. Q09: define one-way categories as a short list; require an ADR-style record (decision, alternatives, confidence, revisit trigger) and user approval only for those; spikes allowed anywhere but never promoted by copying. Test on 3 scenarios (library swap, schema migration, banner design).
2. Q11: H01 experiment with a typed edit vocabulary: fixed workflow baseline vs bounded local edits vs full regeneration, matched tasks, all-attempt cost.
3. Q12: build 4-6 cross-concern scenarios; test whether one append-only log plus one enforcement hook layer covers 10, 12, 13, 14.
4. Q13: define terminal outcomes that always return partial work and a resume handle; reserve budget for wrap-up; external check, not agent claim, closes "done".
5. Q14: ownership manifest + worktree per writer + test-gated merge queue; idempotency keys on external effects; version-pin in-flight runs to the orchestration they started under; verify by kill-and-resume drills.

## Sources
- Anthropic, Building effective agents, 19 Dec 2024, https://www.anthropic.com/engineering/building-effective-agents (vendor post; fetched)
- Anthropic, How we built our multi-agent research system, 13 Jun 2025 (mod. Oct 2026), https://www.anthropic.com/engineering/multi-agent-research-system (vendor post; fetched)
- Claude Code subagents docs, https://code.claude.com/docs/en/sub-agents (vendor docs; fetched, first 100k chars)
- Claude Agent SDK agent loop, https://code.claude.com/docs/en/agent-sdk/agent-loop (vendor docs; fetched 2026-12-11)
- LangGraph durable execution, https://docs.langchain.com/oss/python/langgraph/durable-execution (docs; fetched, partial)
- Temporal Workflows, https://docs.temporal.io/workflows ; Activity definition, https://docs.temporal.io/activity-definition (docs; fetched)
- Wang et al., CodeAct, https://arxiv.org/abs/2402.01030 (ICML 2024; abstract fetched)
- Wu et al., AutoGen, https://arxiv.org/abs/2308.08155 (preprint, 2023; abstract fetched)
- Cemri et al., Why Do Multi-Agent LLM Systems Fail?, https://arxiv.org/abs/2503.13657 (preprint; abstract fetched)
- Geng and Neubig, https://arxiv.org/abs/2603.21489 (preprint, Mar 2026; abstract fetched)
- Bezos letter via Fortune, https://fortune.com/2017/05/11/jeff-bezos-shareholder-letter/ (news; fetched, thin)
- Fowler, Architecture Decision Record, https://www.martinfowler.com/bliki/ArchitectureDecisionRecord.html (24 Mar 2026; fetched)
- Thoughtworks Radar, lightweight ADRs, https://www.thoughtworks.com/en-us/radar/techniques/lightweight-architecture-decision-records (May 2018; fetched)
- Shore, Spike Solutions, https://www.jamesshore.com/v2/books/aoad1/spike_solutions (book site; fetched)
- Project briefs (inherited, not re-verified): backstock/research/briefs/topics/03, 11, 12.
