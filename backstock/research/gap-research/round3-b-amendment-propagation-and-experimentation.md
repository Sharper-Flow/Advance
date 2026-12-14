# Round 3-B: amendment propagation, checkpoint triggers, bounded experimentation, delegated authority

Date: 2026-12-11. Theoretical research only: no decisions, no technology picks. Q16 and Q19 untouched.
Labels: [AGREED] = core/agreements/principles-and-decisions.md; [HYPOTHESIS] = H01-H11 / FULL-PICTURE; [EXTERNAL EVIDENCE] = sources below, with confidence H/M/L. Targets are four "Open questions" in the 2026-12-09 addendum.

**Source-reading honesty.** The shared web-fetch budget ran out mid-round (HTTP 403, 100/hour shared). Every fetched page below was returned as a *summary by a small model, not raw full text*, so I mark it "fetched (summarized)". Items marked "search-listing only" were seen only as a title/URL in search results: not read, no claim about content is made beyond the title. Nothing here is verified FULL TEXT except where file 04 said so (inherited, marked "(04)"). Several pages carried cached retrieval dates (Sept-Dec 2026) rather than today's; dates below are those reported.

---

## 1. How an approved intent/spec amendment propagates to active branches, in-flight agents and accepted work

**Existing practice**
- *Spec-driven tools.* GitHub Spec Kit `spec-driven.md` (fetched, summarized; vendor/OSS doc, retrieved 2026-09-29): changes after implementation begin are handled by revising the spec and regenerating plans, "not hand-editing code"; changed acceptance criteria "flag the technical decisions they affect"; incidents feed back into the spec as new constraints. It does not say how already-running code is reconciled with a regenerated plan. Its spec-persistence page (https://github.github.com/spec-kit/concepts/spec-persistence.html, fetched summarized, 2026-09-23) names three conventions and prescribes none: *flow-back* (any artifact may change; risk "silent divergence"), *flow-forward* (completed feature directories immutable; new requirements get a new directory; risk fragmented context), *living spec* (spec first, regenerate plan/tasks; risk losing rationale when derived files are discarded). It describes no drift-detection tooling. Kiro (AWS): I located docs and workshop pages only as search listings (kiro.dev/docs/specs/best-practices; awsugbne.github.io/kiro-workshop-feb26/iteration/iterating-with-specs); not read, so no Kiro claim.
- *Trunk/branch practice.* trunkbaseddevelopment.com short-lived-feature-branches (fetched, summarized, 2026-12-10; practitioner site): branches live "a couple of days", trunk merges into branches are expected, and in-flight branches "drift away from trunk's HEAD"; with agents and worktrees, re-sync the others as each change lands and delete stale worktrees rather than let them linger. This is practice advice, not measured.
- *Merge queues.* I tried the GitHub merge-queue docs; the fetch was refused. Not read. Briefly, from file 04 (brief 11, not re-verified): version-checked commit gates beat bare worktrees in one study; clean merges can be semantically broken (constructed tasks).
- *Stale-result invalidation in agent systems.* Search-listing only (titles, not read): "When Facts Change, Which Decisions Break? Dependency-Aware Context Graphs for Agents" (arXiv 2611.19859), "PACMI: Provenance-Aware Cascading Memory Invalidation" (2610.05732), "A State Change Is Local, Its Consequences Are Not: Dependency-Aware State Revision" (2611.02912), "From Agent Loops to Deterministic Graphs: Execution Lineage" (2605.06365), "Can Dependencies Induced by LLM-Agent Workflows Be Trusted?" (NeurIPS 2025). These show the problem is being named as dependency-tracking plus cascading invalidation; I cannot report their method or results. Next round: read abstracts.
- *Classic requirements engineering.* Traceability and change-impact analysis (requirement-to-design-to-test links, impact set before approving a change) is a long-established discipline; I did not fetch a source this round, so treat as background knowledge, [EXTERNAL EVIDENCE] confidence M that it is standard practice, L that it transfers cheaply to agents (link maintenance cost is the classic failure).
- *In-flight pinning.* File 04 (from brief 03, not re-verified): in-flight work should stay pinned to the structure it started on; Anthropic's rainbow deployments let in-flight agents finish on the old version (04, fetched there).

**Evidence quality.** Vendor/OSS docs and practitioner advice; the invalidation papers unread. No source measures how often agents continue on stale intent or what propagation policy yields the fewest wasted tokens. Confidence: M that "amend the source, then re-derive downstream, with an impact set" is the shared pattern; L on any specific policy.

**Bearing on agreements.** [AGREED] "Living documents hold current truth; Git baseline then diffs" and "Plan revised within Contract" fit Spec Kit's *living spec* convention, and the warning about silent divergence is exactly the risk where an Intent Contract changes but the Plan and branches do not. [AGREED] concern 05 ("invalidate affected downstream work") and 11 ("stale results") are the same problem at the agent level. Tension to note: living-spec regeneration risks losing rationale, which interacts with [AGREED] "concise rationale in change metadata". Spec Kit's "regenerate" posture also conflicts with [HYPOTHESIS] H01's stated failure mode (regeneration losing constraints) if applied to the Plan wholesale.

**Minimal candidate answers to test (not adopted)**
1. *Version-stamp and compare:* every branch, brief and accepted result records the Intent Contract version it was built against; an amendment makes any older stamp "possibly stale" by a deterministic check, no model needed. Test: do stamps catch all seeded stale cases in 3 scenarios?
2. *Impact set before approval:* an amendment proposal lists affected Plan sections, open branches and accepted items (from traceability links or a cheap diff-scope check); the owner approves knowing the blast radius. Test: link-maintenance cost vs omissions.
3. *Three-way treatment:* not-started work gets a fresh brief; in-flight work either finishes pinned to the old version or is stopped and rebased at a boundary; already-accepted work is flagged for re-verification only if it intersects the impact set (flow-forward style immutability for accepted items). Test: wasted-work cost per policy on replayed amendments.
4. *Catch-up at the merge gate:* the gate rejects any change whose stamp is older than the current amendment-relevant version (short-lived-branch discipline enforced mechanically).

**Only Jon can decide:** whether amendments are allowed to interrupt in-flight work or only apply at boundaries; whether accepted work is presumed valid until shown otherwise or presumed suspect until re-verified; how much cost for traceability links is acceptable (the token-cost lens); whether silent divergence is tolerated in low-risk scopes.

---

## 2. Events that should trigger an Engineering Plan checkpoint or rationale record

**Existing practice**
- *ADR significance.* Zimmermann's "Architectural Significance Test" (https://medium.com/olzzio/architectural-significance-test-9ff17a9b4490, fetched summarized; practitioner blog, undated in fetch) lists seven questions: business value/risk; important-stakeholder concern; runtime QoS exceeding what the architecture provides; external dependencies that may behave unpredictably; cross-cutting impact; first-of-a-kind for the team; past trouble with similar requirements. He says the list is from peers and own heuristics, is incomplete, and items 1-5 are more objective than 6-7. This is the "architecturally significant requirement" idea; it is a screening heuristic, not an empirically validated classifier. The MADR/adr.github.io page (fetched summarized, 2026-12-10) gives only "decisions that matter" and points to ISO/IEC/IEEE 42010; no criteria. Spotify's "When should I write an ADR" post: fetch refused; search-listing only, so unread.
- *Fowler ADR note* (04, fetched there, 24 Mar 2026): ~1-page record with decision, context, alternatives, confidence, and *revisit triggers*; supersede, don't edit.
- *Reversibility axis* (04): one-way/two-way door heuristic; Q09 candidate: a short list of one-way categories (data, public contract, security, spend, user-visible commitments).
- *Agent harness events.* Claude Code hooks (https://code.claude.com/docs/en/hooks, fetched summarized, first 100k of 120k chars): events include PreCompact/PostCompact, SubagentStart/SubagentStop, PermissionRequest/PermissionDenied, ConfigChange, InstructionsLoaded. The summary found *no checkpoint event*; these are the natural hook points where a harness could capture state mechanically. Compaction is a boundary where information is lost (04), hence a natural capture moment. Other harness events (PR opened, test failure, budget cap) from 04: SDK result subtypes on turn/budget caps.

**Evidence quality.** Practitioner heuristics (M-L); the hook list is a vendor doc (M for existence of events, nothing on whether any trigger set works). No study of which events predict a later-needed rationale. Confidence: M that significance is best judged on cross-cutting/irreversible/external-dependency/first-of-a-kind features; L that any list is complete.

**Bearing.** Supports [AGREED] "agents may substitute within constraints; escalate material changes in outcome, cost, risk or user-approved choices", and "record concise rationale for material changes, ideally in commit metadata". Zimmermann criteria 1,3,4,5 map to the agreement's "outcome, cost, risk, tradeoff" test. Counter-point: [AGREED] "instrumentation over narration" argues for triggers that are *observable events* (dependency manifest changed, public interface changed, protected-file touched, new external service, permission request) rather than agent judgement about significance, since "significance" judged by the proposing agent is self-attestation.

**Candidate answers to test**
1. *Observable-event trigger set:* record rationale when a diff touches a declared category: dependency manifest, public/contract interface, schema/migration, auth/security config, CI/branch-protection, or a path listed in the Plan as owned-by-decision. Deterministic, near-zero token cost. Test: compare against retrospective human labelling of which commits needed rationale (precision/recall).
2. *Boundary checkpoints:* Plan checkpoint at task boundary, before compaction, at subagent hand-back, and at amendment approval, saving a few lines of state, not a narrative.
3. *Two-tier record:* trigger fires -> one-line rationale in commit metadata; only Zimmermann-style multiple-criteria hits promote it to an ADR-like file with a revisit trigger.
4. Test whether the record helps a fresh agent: resume from record vs from diff alone (nobody has measured this).

**Only Jon can decide:** the one-way/significant category list; whether any rationale is mandatory or only for escalated items; whether a "revisit trigger" field is wanted given the no-journal stance; who may waive a trigger.

---

## 3. How experimentation is bounded and promoted into production-intended change

**Existing practice**
- *Spikes* (04, Shore, fetched there): small, isolated, throwaway, answer one question, stop, never copied to production. This is the closest existing practice to [AGREED] "exploratory code may precede agreement".
- *Trunk-based development* (fetched summarized above): short-lived branches, daily integration; the site also treats feature flags and branch-by-abstraction as the ways to keep incomplete work off the production path (general knowledge; the page summary I got did not cover flags, so confidence on that attribution is L). Canary/progressive delivery: not fetched this round; background only.
- *Agent sandbox-to-PR flows.* Claude Code subagents offer worktree isolation and tool allow/deny lists; worktrees branch from the default branch, not the parent HEAD (04, fetched there). The Agent SDK "plan" mode routes edits to an approval callback (04). Geng & Neubig (arXiv 2603.21489, abstract fetched in 04): worktrees plus git commit/merge as isolation primitives. These show the mechanics (isolated workspace, PR/merge as the promotion act); none studies promotion criteria.
- *Separation of exploratory and production code.* Directory/branch/namespace conventions and CI path rules are standard practice; I found no research this round on contamination rates (exploratory code leaking into production). Confidence L-M.

**Evidence quality.** Mostly practitioner guidance; mechanics documented by vendors; no agent-specific evidence on promotion discipline.

**Bearing.** [AGREED] section 3 (exploration vs production; "consequential production work needs sufficient agreement and validated prerequisites, scaled to risk and reversibility") and L4 in FULL-PICTURE (promotion gate outside the proposing agent). The spike rule "learn the answer, discard the code" matches "never promoted by copying" candidate in 04 Q09. Tension: agents make rewriting cheap, which weakens the economic reason for throwaway code but not the reason for separating *evidence* from *production authority*.

**Candidate answers to test**
1. *Promote findings, not code:* exploratory output is a branch or workspace with a short result note; production change is a fresh implementation against the answer, passing the same gates as any change. Test on 3 scenarios (library swap, schema migration, banner design): compare rework and defects against promote-by-merge.
2. *Mechanical containment:* exploratory work lives in a labelled location the merge gate refuses to accept from; promotion requires a new branch plus the gate.
3. *Boundedness by budget and question:* a spike declares a question and a cap; exceeding the cap is a named terminal outcome (04 Q13), not silent continuation.
4. *Flag-gated partial changes* only where production-intended and incomplete; test whether flags add leftover-state cost in agent-written code.

**Only Jon can decide:** whether promoting by copying is ever allowed; promotion stages and who approves each; whether exploration costs have a default cap; whether canary/flag use is part of the harness or per-project.

---

## 4. Delegated authority in multi-agent environments

**Existing practice**
- *Capability delegation with attenuation.* CAPMAS (arXiv 2609.06500, Veski, Guerraoui, Froelicher, submitted 6 Sep 2026; abstract fetched; preprint): macaroon-style tokens where privileges can only shrink down the chain; a learned query-to-privilege-bundle mapper; reported ~30x faster delegation ops than OAuth token exchange (RFC 8693) and 99.5% fewer unnecessary privileges than passing all user privileges. These are abstract-only figures, methodology unchecked; the privilege-bundle mapping uses a model to scope privileges, which is itself a model-in-the-authority-path concern for anything mandatory.
- *Standards drafts.* IETF individual Internet-Draft "Agent Delegation Chain" (draft-asor-wimse-agent-delegation-chain, versions 00-03, Aug-Oct 2026): search-listing only; fetch refused. I do not know its content or whether adopted by a working group; do not cite beyond "exists".
- *Other surveys* (search-listing only, unread): "Identity Management for Agentic AI" (arXiv 2510.25819), "Authorization Architectures for Tool-Using AI Agents" (2609.15906), "Rethinking Access Control for AI Agents" (2611.06764), "A Five-Plane Reference Architecture for Runtime Governance of Production AI Agents" (2606.12320). Next-round targets.
- *Agent frameworks.* Claude Code subagent tool allow/deny lists and permission requests, PermissionRequest/Denied hook events (fetched summarized / 04); SDK budget cap applies to subagent spend (04). Approval is per-tool-call, not per-decision-type, in the sources I read.
- *Repo-level authority.* CODEOWNERS, branch protection and rulesets enforce who approves what for repo paths (FULL-PICTURE L2, 04-adjacent briefs, not re-fetched).

**Evidence quality.** The delegation-with-attenuation principle is well established in security literature (capabilities, macaroons; background knowledge, M-H); agent-specific evaluations are fresh preprints (L-M). Nothing found studies approval chains for engineering decisions (as opposed to tool permissions), i.e. who may approve a Plan change versus an Intent amendment.

**Bearing.** [AGREED] decision governance (authority dimension; "agents may propose, cannot silently override"; "authority boundaries in the Intent Contract") and concern 04 and 14. Attenuation fits "capabilities recruited within bounded responsibility": a sub-agent gets no more authority than its parent, and scope narrows down the tree. Open fit issue: the existing mechanisms govern *tool/resource access*, while TurboGoost's authority question is partly about *decision rights* (who accepts a Plan change, a spike promotion, a waiver); these are different objects and I found no source that unifies them.

**Candidate answers to test**
1. *Authority as a field plus a gate:* each record carries an authority field naming the approver class (user / Plan-owner agent / automated gate); a gate outside the proposing agent checks the approver class matches; delegation can only narrow it.
2. *Attenuation by construction:* a child task's permitted paths, tools, budget and decision classes are a subset of the parent's; widening requires going up to the original approver.
3. *Non-delegable core:* Intent Contract changes and one-way-category decisions cannot be delegated to agents at all (consistent with [AGREED]); test that no delegation path reaches them.
4. *Separation of proposer and approver:* no agent approves its own proposal (H09: a second agent is not automatically independent; so approver must be user, a gate, or an agent with separate evidence).

**Only Jon can decide:** which decision classes may ever be delegated beyond Jon; whether delegation is time- or task-limited; whether an agent may approve another agent's Plan change; the escalation path when the approver is unavailable (wait, park, or default-deny).

---

## Cross-cutting observations
- Questions 1 and 3 meet at one object: a stamped record of *which intent version and which authority* a piece of work was produced under. The same stamp supports stale detection (1), promotion checks (3) and approval checks (4). This is an observation from the sources, not a design.
- Questions 2 and 4 share an event vocabulary (diff categories, permission requests). Observable events beat agent self-report for triggers, matching the [AGREED] instrumentation-over-narration stance.
- Token-cost lens: candidates 1.1, 1.4, 2.1 and 4.1 are deterministic and cost almost no model tokens; 1.2 (impact set) is the one with real maintenance cost and should be tested first.

## Limits and next round
Unread (search-listing only): Spotify ADR post, Kiro docs, merge-queue docs, IETF draft, the five invalidation papers and four authorization papers. Highest priority reads: 2611.19859 and 2610.05732 (invalidation), 2609.15906 (authorization architectures), Kiro iteration docs, GitHub merge-queue docs, Nygard's original ADR post. All "fetched" items above were summaries, not raw text; quotes should be re-verified before use in any brief.

## Sources
- Spec Kit, spec-driven.md, https://github.com/github/spec-kit/blob/main/spec-driven.md (fetched summarized; retrieved 2026-09-29)
- Spec Kit, Spec Persistence Models, https://github.github.com/spec-kit/concepts/spec-persistence.html (fetched summarized; 2026-09-23)
- Trunk Based Development, short-lived feature branches, https://trunkbaseddevelopment.com/short-lived-feature-branches/ (fetched summarized; 2026-12-10)
- Zimmermann, Architectural Significance Test, https://medium.com/olzzio/architectural-significance-test-9ff17a9b4490 (fetched summarized; undated)
- ADR templates, https://adr.github.io/adr-templates/ (fetched summarized; 2026-12-10)
- Claude Code hooks, https://code.claude.com/docs/en/hooks (fetched summarized, first 100k chars)
- CAPMAS, https://arxiv.org/abs/2609.06500 (abstract; submitted 2026-09-06)
- Search-listing only: arXiv 2611.19859, 2610.05732, 2611.02912, 2605.06365, 2510.25819, 2609.15906, 2611.06764, 2606.12320; IETF draft-asor-wimse-agent-delegation-chain-03; Spotify ADR post (engineering.atspotify.com/2020/4/when-should-i-write-an-architecture-decision-record); Kiro docs (kiro.dev/docs/specs/best-practices)
- Inherited from file 04 (not re-fetched): Fowler ADR (2026-03-24), Shore spike solutions, Claude Code subagents docs, Agent SDK agent loop, Geng & Neubig arXiv 2603.21489, briefs 03/11/12
