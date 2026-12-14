# 02. Promotion to durable truth, rollback and invalidation, stale/contradictory/superseded records

Labels: **[A]** agreed, **[H]** hypothesis, **[E]** external evidence (confidence H/M/L), **[I]** my inference. No decisions. Extends gap-02 (three promotion stages, supersede-don't-edit), gap-01 Q04, round3-A (GovMem, poisoning) and round3-B (amendment propagation). New here: database-migration analogues, merge-queue analogue, agent instruction-file staleness studies, dependency-invalidation papers read beyond titles.

## 1. Promotion

### 1.1 Record classes need different promotion rules [I]
The agreed text says discoveries are promoted "only after validation and authorization" [A §6] without saying the rule is the same for everything. Four classes with different risk:

| Class | Example | Who may accept (candidate) | Natural gate |
|---|---|---|---|
| Facts about code or world | "module X calls Y", "test T is flaky" | Automated or independent check; no owner approval | Version-bound to a commit; expires or is re-checked when the anchor changes |
| Engineering Plan decisions | library choice, architecture step | Agent-governed [A §5], within the Contract | Merge gate with CI; rationale recorded when an observable trigger fires (round3-B) |
| Rules and constraints | "no raw SQL in handlers" | Owner of the rule's scope | Owner approval outside the proposing agent |
| Intent Contract amendments | acceptance criteria, protected constraints | User only [A §5] | Protected-path gate, non-delegable |

### 1.2 Where migration practice helps
[E, M] Database schema migration tools solve a structurally similar problem: an ordered chain of changes where applied history must not be silently altered.
- Flyway stores each applied migration's checksum in its history table to detect whether a migration changed after being applied; the docs call this detecting "accidental changes", and say it is best practice not to change existing versioned migrations once applied downstream, but to add a new one and roll forward. Versions must be unique and are ordered numerically (Redgate docs, WebFetch summary).
- `validate` reports applied migrations whose files are *missing* (older than the latest it can find) or *future*, new files with a version *below* the current one as *ignored* (out-of-order), and checksum mismatches. `repair` refreshes checksums, updates descriptions and marks missing migrations as *deleted* (Redgate, WebFetch summary).
- Undo scripts exist but need a defined starting version, cannot serve as rollback for a failed migration left in an unknown state without heavy modification, and data loss limits what can be undone; the article's recommended recovery for failures is writing tested rollback scripts, with manual cleanup and `repair` otherwise (Redgate "Rollbacks, Undos and Undonts", WebFetch summary).

Mappings for TurboGoost [I, an analogy not a finding]:
| Migration idea | Candidate analogue |
|---|---|
| Applied-history checksum | Content hash of each accepted record stored in the promotion log; a mismatch means someone edited an accepted record in place, which is a violation of supersede-don't-edit and is detectable without a model |
| `validate`: missing / ignored / mismatch | A cheap integrity check at task start and pre-merge: accepted record absent, accepted record with a stamp older than head, hash mismatch |
| Roll forward by default | Rollback of a rule = a new superseding record, not deletion (agrees with ADR practice, gap-02) |
| `repair` | An explicit privileged act (owner-only, recorded). Not available to the proposing agent |
| Undo limited by data | Rolling back a *promotion* is easy; rolling back *work derived from it* is not (section 3) |

### 1.3 Merge-queue analogue: validate against what will actually be true
[E, M] A GitHub merge queue builds a temporary branch of the latest target plus queued changes ahead and requires checks to pass there before merging, removing a change from the queue if checks fail or a conflict appears (GitHub docs, WebFetch summary).
[I] Promotion candidates have the same race: two candidate rules, each consistent with the current accepted set, may conflict with each other. Option: serialize promotion and re-run the conflict check against *accepted set + candidates ahead in the queue*. Cost: a queue concept. Cheaper option: single owner approves one at a time, conflict check runs against head at approval time.

### 1.4 When to promote: options
| Trigger | Pros | Cons |
|---|---|---|
| Task completion | Fast; discoveries not lost | Highest risk of promoting unvalidated claims (the GovMem concern) |
| Merge of the task's change | Single enforceable gate exists in git practice (gap-02); evidence and code travel together | Discoveries not tied to a merge (dead ends, research findings) never promote |
| Explicit checkpoint | Can batch review | Adds an event type and review burden |
| Never auto; owner pulls | Safest | Review bottleneck |
Evidence on review cost: GovMem's safety gains were bought with review burden 0.69 to 0.75 (round3-A, E:L-M, small, synthetic-heavy). Whether a *tiered* trigger by record class (1.1) beats a single trigger has not been tested.

### 1.5 Self-written memory is an attack and pollution surface
Already established in round3-A (MINJA, AgentPoison, E:M). New implication for schema: the promotion log must record the *actor* that wrote and the actor that accepted; an agent must not be both [H09 spirit]. A promotion by "same agent that proposed" should be structurally impossible, not policy-discouraged.

## 2. Stale, contradictory, superseded, rejected, unapproved records

### 2.1 What the studies of agent instruction files show (new)
[E, M, narrow] NC State preprint on stale instructions (arXiv 2611.09802; WebFetch summary; 22 tasks, 3 stale cases, 732 runs, two same-vendor models, authors list three-case confounding and small seeded bugs as limits):
- Stale-path use when the instruction was stale: 78/80 (stale test command), 55/80 (stale procedure), 0/84 (stale code location); zero in corrected runs. Agents follow stale rules when they are wrong.
- Task success was essentially unchanged across stale, corrected and removed conditions (p = 1.0). Cost effects were small and mostly did not survive multiplicity correction (e.g. 7.8 vs 5.8 tool calls for one model on one case, exploratory).
- Agents recovered by searching in 130 of 133 encounters, but only 21 of 133 final reports mentioned the mismatch and **0 of 732 runs edited the instruction file or proposed a fix**.
[I] Implications: (a) task success is an insensitive metric for stale-rule damage; (b) agents will not self-report or repair stale rules, so detection must be mechanical; (c) the finding is about commands and paths, which are mechanically checkable anchors; semantic staleness was not tested.

[E, L, n=1] A single-author six-week log (arXiv 2610.32578; WebFetch summary; author designed the fixes and answer key; three runs per cell): of 118 recorded agent failures, 48 (40.7%) were stale documentation; each new check fixed one form of staleness and another appeared within one to nine days; no automated way existed to retire lessons; LLM audits found 26% to 50% of real drift per run (pooled 64% for one model) at precision 0.93 to 1.00; three of four replayed tasks showed the guarded failure did not occur even *without* its rule on the newer model. The author recommends recording the model version that motivated each lesson, scheduled re-tests, retiring obsolete prose rules, and executable checks for structural invariants. Treat as hypothesis-generating only.

[E, L-M] A survey-style template study (arXiv 2611.02383, 3,387 instruction files, 1,000 repos; WebFetch summary, last ~6k chars unread) found maintenance is thin: median 2 touches per file, 40.4% touched once, edits are mostly additions, and no downstream agent-performance measure. Consistent with "rules accrete, rarely retire".

[E, M] ADR adoption is shallow: about half of repositories with ADRs hold one to five (IEEE Access 2023 MSR study, abstract only; and a 2026 preprint on ADR generation context citing the same gap). Separately, in ADR *generation* experiments, a window of about 3 to 5 prior records performed about as well as full history (arXiv 2604.03826, WebFetch summary; similarity metrics against human text, not decision quality). [I] A weak hint that supplying recent decisions may suffice for some tasks; it says nothing about mandatory constraints.

### 2.2 Handling table (candidates, not adopted)
| Situation | Detection | Candidate handling | Who resolves |
|---|---|---|---|
| Superseded record | `supersedes` pointer; status | Excluded from default context; kept in history; listed as historical when asked | Automatic |
| Stale anchor (path, symbol, command no longer exists) | Lint: resolve every anchor at task start / pre-merge | Mark `needs-review`; deliver with a "possibly stale" label *or* withhold, by strength class; open a proposal to fix | Rule owner |
| Stale by model/time (lesson motivated by an old failure) | `review_when` trigger, e.g. model version change | Re-test or re-justify; do not auto-delete | Owner or independent check |
| Contradiction, structured | Two accepted records claim the same *slot* (subject key) at overlapping scope | Conflict error; escalate; never newest-wins for authoritative records | Owner of the higher scope |
| Contradiction, free text | Needs semantic comparison | Review at promotion time; model detectors only advise | Owner |
| Rejected record | `status=rejected` | Kept so the same proposal isn't re-promoted; shown to proposers, not injected | Automatic |
| Unapproved / proposed | `status=proposed` | Not in mandatory set; if shown, labelled evidence not authority [A §6] | Automatic |

Key design lever, [I]: **"slots"**. If records that make claims about the same decision (e.g. `ui.framework`) carry a subject key, contradiction becomes deterministic (same key, overlapping scope, different value). Free-text records cannot. Tradeoff: structure burden per record vs. reliance on model contradiction detection, which the evidence says is weak (gap-01: CONFLICTS benchmark, Graphiti LLM-judged invalidation, E:M). Hybrid: optional slot; unslotted rules require review at promotion.

Recency must not decide between records of different authority (gap-01 Q04). New point: **Graphiti-style "newest wins" is also a silent-override mechanism for authoritative records** and so is excluded by [A §4] for that class.

### 2.3 Can a model check "does this diff violate this decision?"
[E, L-M] A 2026 preprint evaluated small open models (7.6B to 14.8B) detecting violations of accepted ADRs on 109 repos (1,317 accepted decisions, 305 hand-validated): accuracy 0.83 to 0.91, macro-F1 0.80 to 0.88, with the authors' own error analysis reporting 92 of the 305 sampled cases (30%) with incorrect outputs, concentrated in infrastructure-specific and intent-oriented decisions, and errors from semantic misreading and missing implicit context (arXiv 2602.07609; WebFetch summary). [I] Supports a split: explicit, code-visible decisions may be advisory-checkable by a model; non-code and intent decisions need human review. Matches G2.

## 3. Rollback and invalidation

### 3.1 Two different problems
1. **Revoking a promotion**: easy if done as a superseding record (roll-forward, 1.2).
2. **Invalidating what was built on the revoked record**: the hard part. Migration tools do not solve this; data-level undo is limited (1.2).

### 3.2 What the dependency-aware invalidation papers add
Both read via WebFetch summary, both synthetic, both with supplied edges:
- **PACMI** (arXiv 2610.05732; 100 cases, 300 queries, five domains, fixed two-hop chain): four validity states (ACTIVE, NEEDS-VERIFICATION, HISTORICAL-ONLY, SUPERSEDED), cascade along *supports* edges to needs-verification and along *used-by* edges to historical-only, nothing deleted. 0.99 vs 0.90 for the best baseline; but removing cascading propagation was **not significant** (3 vs 11 errors, p = 0.057) and the premise-checking component accounted for more. Authors: edges were annotated; over-invalidation and multi-path cases not really tested; judge same family as generator. [E, L]
- **Dependency-aware context graphs** (arXiv 2611.19859; 120 + 60 synthetic workflows, four updates each): selective recomputation along dependency edges matched full context for one model (100%) at about 4% lower estimated cost; 84.8% vs 99.6% for the other; savings small once extraction and initial planning are counted; fragile to missing edges (section 5.3 of file 01). [E, L]
- **TRACE** (arXiv 2609.33517; summary truncated): readmitting retained memory after shared state changed; gains on implicit invalidation at about 2.3x tokens; failures when dependencies are missed (stale admitted) or checks are too broad (useful context discarded). [E, L]
Common limit: none uses real engineering records with human-judged dependency sets.

### 3.3 Options for TurboGoost [I]
| Option | Mechanism | Cost | Failure mode |
|---|---|---|---|
| **R0 lazy stamp check** | Every derived artifact (brief, branch, accepted result) carries `built_against` stamps; at use or merge, mismatch with current accepted versions flags it | Near zero; no graph | Cannot tell *which* downstream items are affected, only that stamps differ; over-flags |
| **R1 declared dependency set** | Each record lists what it depends on; an amendment computes the impact set before approval (round3-B candidate 2) | Link maintenance (classic traceability failure) | Missing links: silent stale |
| **R2 eager cascade** | PACMI-like states propagated along edges at promotion time | Edge store + traversal | Over/under-invalidation; edge completeness |
| **R3 re-verify on merge only** | Rely on CI and independent acceptance at the merge gate | None extra | Late discovery; wasted work |
R0 + R3 is the leanest pair; R1 adds precision where the impact set is needed *before* approval. Test with replayed amendments and count wasted work vs missed stale items (see file 03).

### 3.4 What "rollback" should preserve [A]
Git history stays; living docs hold current truth only [A §5]; superseded and rejected records are removed from default context but not deleted. Rationale for the reversal goes in change metadata.

## 4. Open for Jon (theory only)
1. Which record classes (1.1) may auto-promote on evidence alone and which always need an owner.
2. Promotion trigger: merge-tied, checkpoint, or owner-pulled; and the acceptable review burden.
3. Whether unslotted free-text rules are allowed in the mandatory set.
4. Whether superseded or `needs-review` records may appear in context labelled, or never.
5. Eager cascade vs lazy stamp checks for invalidation.
