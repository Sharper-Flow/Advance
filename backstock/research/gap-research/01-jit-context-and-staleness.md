# Gap research 01: just-in-time context, mandatory-rule completeness, staleness, expiry

Scope: open-questions Part A items 2 and 3, Q02, Q04, Q05. Date of research: 2026-12-11. Labels: [AGREED] = principles-and-decisions.md; [HYPOTHESIS] = architectural-hypotheses.md; [EXTERNAL EVIDENCE] = sources below, never decisions. Nothing here is promoted. Fetched pages were read through a summarising fetch tool; figures below are as returned from the fetched abstracts or pages, and full-text claims are flagged where I could not see the full paper. The existing briefs (`topics/02`, `08`, `10`) already cover compaction loss, pinned-constraint buffers and manifests; this file does not repeat them and builds on them.

---

## Q02: Which facts are injected unconditionally vs retrieved just in time, and how is mandatory-rule completeness guaranteed?

**(1) Question as stated.** "Which facts must be injected unconditionally, and which retrieved just in time? How do we guarantee mandatory-rule completeness?" (Part A.2 / Q02: "Define scope applicability, inheritance, exceptions, and completeness checks; compare against semantic retrieval alone.")

**(2) External evidence.**

- **Hybrid is the common production pattern.** Anthropic describes Claude Code as loading CLAUDE.md files up front and using glob/grep for everything else just in time, keeping "lightweight identifiers" (paths, queries) rather than preloading data ([Anthropic engineering, 2025-09-29](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), vendor blog).
- **Load triggers are deterministic by path, not by semantic judgement, in Claude Code.** Root CLAUDE.md loads at launch; subdirectory CLAUDE.md and `.claude/rules/` files with `paths:` frontmatter load on demand when matching files are touched; after `/compact`, root CLAUDE.md is re-read from disk and re-injected, while path-scoped rules reload only when a matching file is touched again ([Claude Code docs, memory page, fetched 2026-12-11](https://code.claude.com/docs/en/memory), official docs). Note the docs' own caveat: a nested file over the size limit is truncated and "until Claude chooses to [read the rest], the later instructions aren't in its context", i.e. completeness silently depends on model behaviour.
- **Skills are the opposite pattern: descriptions always in context, body loads when invoked, and invocation is model-decided** unless `disable-model-invocation` is set; after compaction only the most recent invocation of each skill is re-attached (5,000 tokens each, 25,000 combined), so older skills "can be dropped entirely" ([Claude Code docs, skills page](https://code.claude.com/docs/en/skills), official docs). So skills are retrieval-by-description, not completeness-guaranteed.
- **Instruction files are advisory, hooks are the deterministic channel.** Docs: CLAUDE.md is "context, not enforced configuration", delivered as a user message, "no guarantee of strict compliance". Hooks give "deterministic control: certain actions always happen rather than relying on the LLM". `PreToolUse` hooks can block a call (exit 2) and feed the reason back; `SessionStart` with a `compact` matcher is the documented way to re-inject critical context after compaction ([hooks guide](https://code.claude.com/docs/en/hooks-guide), official docs). Caveat from the same page: a protected-file hook can be bypassed by shell commands unless a permission deny rule is also set, so enforcement coverage is itself something to test.
- **More rules reduce adherence.** IFScale: 20 models, up to 500 simultaneous instructions; best frontier models reach only 68% at 500, with a bias toward earlier instructions ([Jaroslawicz et al., arXiv 2507.11538, 2025](https://arxiv.org/abs/2507.11538), preprint; per-model patterns not read). Claude Code docs advise under ~200 lines per CLAUDE.md because longer files "reduce adherence" (vendor guidance, no cited experiment).
- **Context rot.** Chroma tested 18 models: accuracy falls with input length even on simple tasks; one distractor already hurts; on LongMemEval a ~300-token focused prompt beat the ~113k-token full prompt ([Chroma, 2025-07-14](https://www.trychroma.com/research/context-rot), vendor technical report, deliberately simple tasks). "Lost in the middle": performance is best when relevant information is at the start or end ([Liu et al., TACL 2023](https://arxiv.org/abs/2307.03172), peer-reviewed; older models). Chroma reports needle position made no notable difference, so position effects may be model- and task-dependent.
- **Repository context files do not reliably help.** Evaluating AGENTS.md: context files "do not generally improve task success", raise inference cost by over 20%, across LLMs and for both LLM-written and developer-written files; agents do follow the instructions; recommendation is to include only non-standard practices ([Gloaguen et al., arXiv 2602.11988, Feb 2026](https://arxiv.org/abs/2602.11988); ICLR 2026 listing seen in search, not opened; numbers beyond the abstract not read).

**(3) Confidence.**
- Path/event-scoped deterministic loading and hooks as the non-model-dependent channel: **high** that the mechanisms exist and behave as documented (primary docs); **medium** that they achieve completeness in practice (no study measures rule recall of these mechanisms).
- Rule-count degradation (IFScale): **medium** (preprint, synthetic keyword-inclusion task, not coding rules).
- Context rot / lost in the middle: **medium** (one vendor report, simple tasks; peer-reviewed but old-model paper). Counter-evidence: position null result in Chroma.
- AGENTS.md result: **medium** (peer-reviewed venue per listing, SWE-bench-style tasks; may not reflect professional repos with genuinely non-obvious conventions, which is exactly the content the paper says does help).

**(4) Bearing on agreements and hypotheses.**
- Supports [AGREED] "mandatory constraints are applied reliably and deterministically by scope, not left to semantic search alone": every production tool that works reliably uses scope-keyed (path, event, tool-call) triggers, and hooks for the "must" cases.
- Refines [AGREED] "retaining applicable mandatory constraints": "applicable" must be computed by a deterministic scope function, and what is injected must be small, because adherence and cost both degrade with rule volume. That favours injecting only rules whose scope matches the current task, not all rules always.
- Challenges nothing agreed; challenges the assumption that more injected context is safer (AGENTS.md cost finding, IFScale, Chroma).
- [HYPOTHESIS] H06/H07: the evidence offers no support for a small-model selector for mandatory rules. Skills' description-matching is the closest analogue and is explicitly model-decided and lossy after compaction. Evidence is silent on whether a selector is useful for non-mandatory material.
- Distinction worth testing: completeness of *injection* (harness can guarantee, by construction) versus completeness of *compliance* (cannot be guaranteed by injection alone; needs a verifier or hook). Docs say injection is advisory; enforcement needs tool-level checks.

**(5) Remains for Jon.** Whether "mandatory" means must-be-in-context, must-be-complied-with, or both (the second needs enforcement not injection); the size budget for always-injected rules; who defines scope predicates. No existing system offers a completeness *check* (a test that every in-scope mandatory rule was present in the context actually sent); this seems unaddressed externally, and Claude Code's `InstructionsLoaded` hook (logs what loaded and why) is the nearest primitive.

---

## Q04: Contradictory, stale, superseded, rejected or unapproved information

**(1) Question as stated.** "How do we handle contradictory, stale, superseded or unapproved information?" (Q04: "Trace dependencies and ownership across harness, project, feature, and task; define who can approve exceptions.")

**(2) External evidence.**

- **Temporal knowledge graph with bitemporal edges.** Zep/Graphiti stores for each fact two timelines: valid time (t_valid, t_invalid) and transaction time (t'_created, t'_expired). When a new fact contradicts an overlapping existing one (detected by an LLM comparing against semantically related edges), the old edge's t_invalid is set to the new edge's t_valid. Old edges are invalidated, not deleted ([Rasmussen et al., arXiv 2501.13956, Jan 2025](https://arxiv.org/pdf/2501.13956), vendor paper, preprint). Reported: 94.8% vs 93.4% on DMR, up to 18.5% accuracy gain and 90% latency reduction on LongMemEval. The authors list limitations: DMR is small and weak for enterprise use, accuracy dropped on single-session-assistant questions, edge traceability not evaluated, and the contradiction detection itself is LLM-judged.
- **Mem0** reports consolidating extracted facts and 26% relative gain over OpenAI memory on LLM-judge score with ~91% lower p95 latency and >90% fewer tokens than full context ([Chhikara et al., arXiv 2504.19413, 2025](https://arxiv.org/abs/2504.19413), vendor preprint; update/delete mechanics not visible in the abstract, I did not verify them). Vendors compete on each other's benchmarks; treat comparative claims as low-to-medium.
- **Models are poor at resolving conflicting or temporally changed context on their own.** CONFLICTS benchmark: LLMs "often struggle to appropriately resolve conflicts between sources"; explicitly prompting to reason about conflicts helps ([Cattan et al., arXiv 2506.08500, 2025](https://arxiv.org/abs/2506.08500), preprint). evolveQA (AWS, Azure, WHO changelogs): up to 31% performance drops on facts that changed over time ([arXiv 2510.19172, 2025](https://arxiv.org/abs/2510.19172), preprint). A reproducibility study found prior temporal-conflict results disagreed and depended on dataset, metric and model size ([arXiv 2603.15892, 2026](https://arxiv.org/abs/2603.15892), preprint).
- Existing brief 10 already reports that memory failures arise on the write path (stale/contradictory records, summarising over summaries) and recommends contradiction checks on write; I did not re-verify that source.

**(3) Confidence.** Bitemporal invalidation as a *data model*: **high** that it is established (standard temporal-database practice, implemented in Graphiti). That it improves downstream agent correctness for engineering tasks: **low** (conversational-memory benchmarks, vendor-authored, small DMR). Model weakness at conflict resolution: **medium** (several independent preprints, but mostly QA, not coding).

**(4) Bearing.**
- Supports [AGREED] "Every record carries ... status, provenance, change-control semantics" and "Living documents hold current truth, not historical prose": invalidate-not-delete with validity interval is the same idea, history kept in git while only current truth is injected.
- Supports [AGREED] "Retrieved material is evidence to assess, not authority because it was found": the models' demonstrated weakness at resolving conflicts argues for resolving conflicts in the harness before context assembly rather than handing both versions to the agent.
- Refines [HYPOTHESIS] H05: transaction time (when we recorded it) and valid time (when it was true) are distinct; for TurboGoost, git commit history already supplies transaction time, so only status (proposed / approved / superseded / rejected) and a supersedes pointer may be needed. This is a candidate, not a finding; whether valid time is needed at all is untested.
- Challenges: Graphiti uses an LLM to decide contradiction and "newest wins". [AGREED] rules say agents cannot silently override agreements, and newest-wins would do exactly that for authoritative records. Recency must not decide between records of different authority (unapproved agent proposal vs approved user constraint). No source addresses authority-aware conflict resolution; it is a gap.
- Transfers poorly: these systems are for conversational user facts; code-state staleness (a fact about code that changed in the diff) is better handled by version binding to a commit/hash than by temporal graphs. This inference is mine, not sourced.

**(5) Remains for Jon.** Conflict precedence across harness/project/feature/task scopes (G5), who approves exceptions, whether unapproved records may enter context at all (and if so labelled), and what happens to downstream work built on a superseded record.

---

## Q05: Temporary context expiring reliably while durable information remains available

**(1) Question as stated.** "How can temporary context expire reliably while durable information remains available?" (Q05: "Compare fresh contexts and bounded tasks; do not assume selective erasure of active model context.")

**(2) External evidence.**
- **Practitioner mechanisms avoid true selective erasure of a live context.** Anthropic offers (a) context editing, which clears stale tool calls/results near token limits, and (b) a client-side memory tool (file directory persisting across conversations). Reported: memory + editing +39% and editing alone +29% on an internal agentic-search eval; 84% token reduction in a 100-turn task ([Anthropic, 2025-09-29](https://claude.com/resources/articles/context-management), vendor announcement, internal eval, not independently replicated). Note: this is removal of tool outputs by rule, not of arbitrary facts, and the removed content is simply gone from the transcript the model sees afterwards; the model's own earlier reasoning that used it remains.
- **MemGPT** frames the same thing as OS-style paging between main context and external storage, with the model issuing the paging calls ([Packer et al., arXiv 2310.08560, 2023](https://arxiv.org/abs/2310.08560), preprint; abstract-level only). This puts the retention decision on the model, which conflicts with [AGREED] "Agents do not manually decide which old transcript segments to keep"; Zep's paper also reports it could not get MemGPT to answer LongMemEval questions.
- **Fresh contexts as the expiry boundary** are the pattern in Anthropic's context-engineering note (compaction into a new window, structured notes outside the window, sub-agents returning condensed results). Brief 02 already collects measurements that single contexts beat splits on synthetic tasks and that handoffs drop rules before facts; that tension is the real design cost of fresh contexts.
- **Compaction survivors are enumerated by the tool, not the model:** Claude Code re-reads root CLAUDE.md after compaction, drops conversation-only instructions, and reloads nested/path-scoped rules only on next match (docs above). That is deterministic but shows the failure shape: temporary instructions given only in conversation silently expire, and scoped rules silently lapse until re-triggered.

**(3) Confidence.** Mechanism descriptions: **high** (primary docs). Performance claims: **low-medium** (vendor, internal evals). No source I found measures "stale temporary context leaking into later steps" directly; that is a measurement gap.

**(4) Bearing.**
- Supports [AGREED] "Selective erasure of an active model context is not assumed. Fresh contexts or task boundaries may be needed" and "Information persistence differs from context persistence": external systems either clear by rule (tool results) or restart, none delete chosen facts.
- Refines [HYPOTHESIS] H06: the useful rule seems to be that expiry is a property of *how the context is built* (assembled per task from durable stores, so temporary items are simply not re-included), rather than something removed afterwards.
- Challenges nothing agreed; challenges MemGPT-style model-driven paging as a fit for the agreed rule above.

**(5) Remains for Jon.** The task boundary definition (when does a fresh context start?), what counts as temporary (task-scoped discoveries per Durability dimension), and the acceptable cost of rebuilding context versus carrying it.

---

## Where evidence transfers poorly (all items)
Most benchmarks are QA, keyword inclusion or synthetic needle tasks, not multi-file professional changes; memory vendors benchmark on conversational facts; Anthropic and Claude Code material is vendor documentation describing their own tool; model generations change quickly (several results were measured on 2023-2025 models). None of this validates a design for TurboGoost; it only shows which mechanisms exist and what they claim.

## Candidate answers to test (not decisions)
1. A deterministic scope-keyed injector (harness/project/feature/task, path/event triggers) for mandatory rules, with a measured count/token budget; compare rule recall against semantic retrieval of the same rules (directly tests the Q02 "compare against semantic retrieval alone" note).
2. A completeness check that logs which in-scope mandatory rules were present in the context actually sent (analogue of `InstructionsLoaded`), plus a hook/CI check for the subset that is mechanically verifiable, to separate injection from compliance.
3. Records with status (proposed/approved/superseded/rejected) and a supersedes pointer; the injector excludes non-approved records by default, labels proposals if shown; supersession by authority, never by recency alone.
4. Version-bind facts about code to a commit; treat a changed hash as staleness trigger instead of timestamps.
5. Expiry by construction: build each task context from durable stores plus an explicit task brief, and measure stale-leak rate and fresh-agent resumption against a carried-context baseline; include a single-context baseline.
6. Test whether always-injected rules should be limited to non-standard practices (per AGENTS.md study) and measure adherence as count grows (IFScale-style, with real project rules).

## Sources
- Anthropic, Effective context engineering for AI agents, 2025-09-29, vendor engineering blog: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Anthropic, Managing context (memory tool, context editing), 2025-09-29, vendor announcement: https://claude.com/resources/articles/context-management
- Claude Code docs, memory: https://code.claude.com/docs/en/memory ; hooks guide: https://code.claude.com/docs/en/hooks-guide ; skills: https://code.claude.com/docs/en/skills (official docs, fetched 2026-12-11)
- Chroma, Context Rot, 2025-07-14, vendor report: https://www.trychroma.com/research/context-rot
- Liu et al., Lost in the Middle, TACL 2023: https://arxiv.org/abs/2307.03172
- IFScale, arXiv 2507.11538 (preprint): https://arxiv.org/abs/2507.11538
- Evaluating AGENTS.md, arXiv 2602.11988 (ICLR 2026 listing): https://arxiv.org/abs/2602.11988
- Zep/Graphiti, arXiv 2501.13956 (vendor preprint): https://arxiv.org/pdf/2501.13956
- Mem0, arXiv 2504.19413 (vendor preprint): https://arxiv.org/abs/2504.19413
- MemGPT, arXiv 2310.08560: https://arxiv.org/abs/2310.08560
- CONFLICTS (DRAGged into Conflicts), arXiv 2506.08500: https://arxiv.org/abs/2506.08500
- evolveQA, arXiv 2510.19172: https://arxiv.org/abs/2510.19172
- Temporal fact conflicts reproducibility, arXiv 2603.15892: https://arxiv.org/abs/2603.15892

Not covered: Cursor rules docs (the docs URL redirected to an unrelated domain, so I did not use it), Letta's current docs (only the MemGPT abstract was read), AGENTS.md specification itself.
