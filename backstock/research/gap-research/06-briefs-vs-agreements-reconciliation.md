# Briefs vs agreements: reconciliation (2026-12-11)

Scope: the 14 briefs in `backstock/research/briefs/topics/` against `core/agreements/principles-and-decisions.md`. Nothing here is promoted to an agreement. Q19 second principle and Q16 metric are not inferred.

**Labels.** [AGREED P§n] = principles file section n. [HYPOTHESIS Hnn] = architectural-hypotheses.md. [EXTERNAL EVIDENCE] = a brief claim (not a decision). Confidence H/M/L is my confidence in the reading or verification, not in the brief's science.

**Method limits.** I read every brief's summary, lessons, adopt/avoid, design patterns, overlaps, open questions and "Needs further review" in full; "Key findings", annotated-source tables and repo tables were skimmed or skipped. Spot-checks used arXiv abstract pages through a fetch tool that returned stored copies (Oct to Nov 2026), so only abstract-level claims could be checked, not tables. GitHub issues could not be checked (repo access not enabled).

## 1. Cross-cutting findings

1. **All 14 briefs self-report as unverified at full-text level.** Each carries a "Needs further review" section saying numbers came from fetch-tool summaries; none ran experiments; most cite preprints, and several (10, 11) say no source is confirmed peer-reviewed. [EXTERNAL EVIDENCE] Treat every figure as a lead. Confidence H.
2. **Topic numbering is swapped inside the briefs, as the README warned.** Files are named 06 = harness-model and 07 = verification (matching [AGREED P§8]), but the cross-reference tables in briefs 01-05, 07-12 and 14 use the old numbering (6 = verification, 7 = harness-model). Brief 06's own overlap table lists "6. Verification" and omits 7 (itself); brief 07's lists "Harness-model interaction (7)" and omits 6. Briefs 09-14 also refer to later topics as "new concepts". Any quote like "see concept 7" in a brief must be read as the old numbering. Confidence H.
3. **Evidence grades are not comparable across briefs.** Brief 08 grades "summaries keep facts and drop rules" **Strong**; brief 02 grades the same finding (same Chen and Wang preprints) **Moderate** and says no lesson reaches Strong. Brief 08's Strong rests on author-built benchmarks. Each brief uses its own scale. Confidence H.
4. **Isolation versus shared writers is unresolved across briefs (matters for H11).** Briefs 01 ("reads fan out, writes funnel"), 02, 05 (single-threaded writes) and 09 (single reducer) lean to single-writer/isolation, citing Cognition practitioner reports. Brief 11 reports a version-checked mediated shared workspace (STORM) beating git worktrees, and also that unmediated shared workspaces lose to worktrees plus a test-gated merge (CAID); the two studies were never compared. This matches H11's own note that isolation is not overturned universally. No brief resolves it. Confidence M.
5. **The "no RL method for the stop decision" claim appears in 01, 04 and 12 with three different read depths** (01: spawn and stop sections read; 04: abstract only; 12: "never opened, known through a blog"). Abstract check confirms the claim as the author's, scoped to an 84-entry pool as of 4 May 2026. It is one source counted three times. Confidence H.
6. **Same-source drift between briefs:** 01 quotes "+80.8%" for Scaling Agent Systems; 04 quotes "80.9%" taken from a Google blog; 01 and 04 give "-39% to -70%" while the abstract gives one value (-70.0% on sequential planning). Brief 01 titles SAIGE "When More Is Less"; the abstract page titles it "When to Use Subagents". Brief 02 cites Wang et al. as 0.57 boundary vs 0.98 fact survival; brief 08 cites 0.80 and 0.57; the abstract gives 0.57 (25-word budget), 0.80 (uncompressed free text) and "near ceiling" for facts. Confidence H.
7. **Coverage is uneven:** briefs 09, 10, 14 are PDF-text conversions with no TL;DR and are shorter (about 30-37 KB); 01-08 and 11-13 follow the full template.

## 2. Spot-verification (11 sources checked)

| # | Claim and brief | Source | Result |
|---|---|---|---|
| 1 | Decomposition gains +80.8% / losses to -70.0%; 17.2x vs 4.4x error amplification; ~45% threshold (01, 04, 12) | arXiv 2512.08296 (Kim et al., v1 9 Dec 2025, v3 8 Apr 2026, 260 configs) | **Verified in part.** Exists; 260 configs; +80.8% and -70.0% confirmed. 17.2x/4.4x and the 45% figure are not on the abstract (brief 01 admits partial read). "-39%" lower bound not on abstract. 04's 80.9% is a mismatch. |
| 2 | Compaction raises violations 0% to 30% (up to 59%); pinning restores 0% (02, 08) | arXiv 2606.22528 (Chen, "Governance Decay", 21 Jun 2026) | **Verified.** 7 model families, 1,323 episodes, 30%/59%/0% match. Single author, author-built benchmark (as 08 flags). Highest-value support for [AGREED P§7] pinned mandatory constraints. |
| 3 | Boundary survival 0.57 vs fact 0.98 (02); 0.80/0.57 (08) | arXiv 2608.29028 (Wang et al., 29 Aug 2026) | **Partly verified.** 0.57 and 0.80 confirmed; 0.98 not on abstract ("near ceiling"). 02's figure is plausible but unconfirmed. |
| 4 | Depth 1 beat depths 2 and 3 in every setting (01, 12) | arXiv 2609.19759 (SAIGE, 18 Sep 2026, v3 24 Nov 2026) | **Unverifiable at abstract level.** Abstract says more agents or deeper recursion "does not reliably improve"; no depth numbers. Direction consistent, specifics unconfirmed. Title mismatch (see 1.6). |
| 5 | Random split 53.3% vs intelligent 61.7% vs baseline 3.3% (03 lesson 3) | arXiv 2607.20488 (ATM, Sidik et al.) | **Mismatch/unverifiable.** Paper exists; 3.3% to 61.7% confirmed; 53.3% random baseline not on abstract. Page states submission "June 4, 2026" but the ID is 2607.xxxxx (July); date anomaly unresolved. 03's lesson 3 (restructuring per se helps) therefore rests on an unchecked number. |
| 6 | Ungated evolution path persisted 40/40 attacks, approval gate blocked all (03) | arXiv 2606.23075 (Lin et al., 22 Jun 2026) | **Partly verified.** 40/40 persistence confirmed (for "evolution-native" design); approval-gate-blocks-all not on abstract; abstract says co-located scanners block only 2.5%. |
| 7 | MAST: 23.5% of failures are verification failures, 1,642 traces (01, 07) | arXiv 2503.13657 (Cemri et al.) | **Partly verified.** Paper real, v3 26 Oct 2025; "1600+ traces" consistent; 23.5% not on abstract. Brief 07's "NeurIPS 2025 spotlight" is unconfirmed on arXiv (brief 08 says NeurIPS 2025 confirmed; 07 says track not stated). |
| 8 | STORM 46.2 vs worktrees 24.6 vs single 20.7 (11) | arXiv 2605.20563 (Liu et al., 19 May 2026) | **Mismatch/unverifiable.** Abstract gives +18.7 over worktrees on Commit0-Lite, which does not match 46.2-24.6 = 21.6 (could be raw vs weighted). Do not quote. |
| 9 | CAID 55.5 vs 63.3 vs 57.2; four beat eight (11) | arXiv 2603.21489 (Geng and Neubig, v2 8 Jul 2026) | **Unverifiable.** Paper exists; abstract gives +25.6 (PaperBench) and +14.7 (Commit0) over single agent; the quoted scores are not on it. Brief 11 itself flags v1/v2 ambiguity. |
| 10 | "No RL method for stopping" (01, 04, 12) | arXiv 2605.02801 (Zhang, 4 May 2026) | **Verified** as author's claim about an 84-entry pool. |
| 11 | 93% of permission prompts approved; 3-consecutive/20-total escalation; 10-17% miss rate (07) | Anthropic auto-mode post (25 Mar 2026, modified 13 Nov 2026) | **Verified.** 93%, 3/20, 17% full-pipeline false-negative on overeager actions (6.6% stage 1) confirmed. Vendor-measured. |
| 12 | Runaway-recursion reports claude-code #68110, #68619 (01) | GitHub | **Unverifiable** here (access not enabled). Brief 01 already grades them weak. |

Summary: 3 verified, 4 partly verified, 3 mismatched or unverifiable numbers, 1 date anomaly, 1 unverifiable. No fabricated paper found; the pattern is real papers with figures that cannot be traced to the abstract. Confidence M (abstract-level only; stored copies).

## 3. Per-topic reconciliation

### 01 Recursive decomposition
| Supports | Challenges | Gaps (agreements need, brief lacks) | Unverified |
|---|---|---|---|
| [AGREED P§3] split by dependencies and coupling, not size (lesson 1, 4); bounded depth/fan-out/stop (§8 topic 01) supported by caps and harness-enforced limits (lesson 3). [AGREED P§1] code-driven fan-out (RLM/RAH scripts) is evidence for the code-as-orchestration direction. | [HYPOTHESIS H03] nested composable loops: the brief's only depth ablation prefers depth 1 and says default depth 1. Does not contradict [AGREED P§3] ("candidates, no fixed tiers") but cuts against H03's upside. | No evidence on stopping policy (admitted); no scoring of decomposition quality beyond one signal; nothing on exploration vs production decomposition. | Scaling Agent Systems 17.2x/4.4x/45%; SAIGE depth ablation; runaway issues. |

### 02 Context isolation
| Supports | Challenges | Gaps | Unverified |
|---|---|---|---|
| [AGREED P§7] "do not compress away exceptions, qualifiers"; [AGREED P§6] mandatory constraints applied deterministically, not by semantic search alone: two-channel brief, pinned compaction-exempt block, deterministic manifest check (confirmed by Governance Decay). [AGREED P§7] fresh contexts/task boundaries rather than selective erasure. | [AGREED P§7] "agents do not manually decide which old transcript segments to keep" vs pattern 11 (agent picks compaction moment): partial tension (moment vs segments). Lesson 2 (single full context is the baseline to beat) pushes against "ephemeral by default" as a presumption. Extraction of constraints fails (22% in one family), a limit on deterministic completeness (Open Q2). | No retrieval-recall or missed-constraint metric tied to downstream correctness [Open Q6]; no small-model selector evidence [H07]. No scope-inheritance study [Open Q1]. | Most evidence small open-weight models on synthetic tasks (brief says so). Wang 0.98. |

### 03 Adaptive orchestration
| Supports | Challenges | Gaps | Unverified |
|---|---|---|---|
| [AGREED P§1] inspectable executable coordination; [AGREED P§5] "git alone does not enforce approval": limits enforced in code the orchestrator cannot edit (supports H02). Within-task vs cross-task separation matches P§1. | [HYPOTHESIS H01] lists typed graph / generated scripts / regeneration as open; the brief favours small typed edits from a proven structure and a gated commit; 01 favours generated scripts for fan-out. Lesson 3 (any restructuring helps) unchecked and would weaken "intelligent regeneration" claims. | No matched comparison of fixed vs graph-edit vs regeneration (H01's own experiment); nothing on COS, GAD or Loop Engineering named in the synthesis. | ATM 53.3%; Lin approval-gate claim; ATM date. |

### 04 Dynamic delegation
| Supports | Challenges | Gaps | Unverified |
|---|---|---|---|
| [AGREED P§3] dynamic recruitment "candidate, no fixed tiers", not agent-count maximizing; [AGREED P§4] attenuating scopes and authority; escalate material change. | [HYPOTHESIS H03] "dynamic recruitment can improve some shapes": brief says delegation is net-negative by default (MS-Eval, UIUC study) and gains shrink with newer models. | Agent choosing among technical alternatives with license/security/compatibility checks [AGREED P§3] is not covered (brief covers capability-card injection only). | MS-Eval and UIUC numbers; Google figures taken from blog. |

### 05 Evidence-driven replanning
| Supports | Challenges | Gaps | Unverified |
|---|---|---|---|
| [AGREED P§5] workers update status, scope/criteria gated; [AGREED P§3] independent verification not self-reflection (Tao, ExecCritic); invalidation of downstream work (§8 topic 05) via lineage checks. | [AGREED P§5] "living documents hold current truth, not historical prose" and [AGREED P§3] "avoid context-heavy decision journals" vs the brief's append-only history of failed approaches and superseded decisions. Reconcilable only if history lives in git/change metadata. | No evaluated schema for decision supersession (admitted); sibling propagation open. | Tao figures, LOGIV, PlanFence replay; star-count conflict. |

### 06 Harness-model interaction
| Supports | Challenges | Gaps | Unverified |
|---|---|---|---|
| [AGREED P§7] "evaluate cost of correct context"; cost per accepted outcome (lesson 7) supports H01/H07 evidence columns; deterministic guardrails before models; escalate on observable signals. | [HYPOTHESIS H07] four tiers (deterministic, small, strong, human): brief says stop at two model tiers without a validated deferral score and warns a cheap selector may cost more; cache economics penalize switching. Harness help can hurt stronger models. | No direct evidence that a small model is good at context relevance routing ("unvalidated whether a separate small model is useful"); evidence is on executing bounded tasks. | Mingbird/Harness Leverage (same authors); Yang 90%@4%; CodeRescue. |

### 07 Verification and escalation
| Supports | Challenges | Gaps | Unverified |
|---|---|---|---|
| [AGREED P§3] "independent verification, not self-attestation"; [HYPOTHESIS H09]; named abstention and end states [§8 topic 07]; deterministic gates [AGREED P§4]. | [AGREED P§4] human approvals as a domain: evidence says per-action approval is rubber-stamped (93% verified), so how approvals are implemented needs thought; not a contradiction of the domain. A second agent is not automatically independent: brief acknowledges same-model blind spots (matches H09). | [Open Q10] test ownership/TDD/properties and validating the requirement itself: no coverage. The agreement's core worry (tests and implementation share a wrong interpretation) is only touched via consensus-can-be-wrong (34%). | MAST 23.5%; VeriHarness; V-model pilot (47 runs, 8B). |

### 08 Intent preservation
| Supports | Challenges | Gaps | Unverified |
|---|---|---|---|
| [AGREED P§5] protected intent, only scope owner/human changes constraints; [AGREED P§7] constraints pinned outside compaction (verified); human mid-run correction as record update; [HYPOTHESIS H06]. | Decision log with rationale and rejected alternatives is heavier than [AGREED P§5] "concise rationale in change metadata" and P§3 "avoid decision journals". The brief's "scope owner may change constraints" differs from P§5 (user approval for protected intent); the brief itself leaves authority to amend unresolved. | Minimum schema [Open Q1, G4]: the brief's envelope lacks durability, enforcement and change-control fields; [Open Q7] both-docs-edited-together case untested. No rationale-survival benchmark (admitted). | Liu chain-of-notes, Gamage, Must Becomes Maybe 85.2% to 0%. |

### 09 Result synthesis
| Supports | Challenges | Gaps | Unverified |
|---|---|---|---|
| [AGREED P§8 topic 09] reconcile by provenance; [AGREED P§6] retrieved material is evidence, not authority; agreement is not corroboration (evidence-root dedup). | Single reducer for shared state sits with 01/02/05 against brief 11's mediated shared writes. | No study of merging partial results from different subtasks (admitted: main TurboGoost case). | Selection-beats-synthesis (42 tasks, LLM judge); Gao, Bara figures. |

### 10 Durable state and memory
| Supports | Challenges | Gaps | Unverified |
|---|---|---|---|
| [AGREED P§7] information persistence differs from context persistence; fresh agents resume from journal; [AGREED P§6] promotion only after validation, provenance on records; skill-promotion collapse (77.77% to 0.99%) supports caution in [HYPOTHESIS H10]. | "Three stores, three lifetimes" vs [AGREED P§6] separate logical stores before physical (compatible if kept logical). Reset logic "no longer needed on Opus 4.5" tempers [AGREED P§7] "fresh contexts may be needed". | [Open Q3] promotion point (task/checkpoint/merge) and who authorizes: brief gates skills, not facts; Q4 conflicting/stale records only via write-time checks. | Everything is preprint or vendor; EvoClawBench, Zylos, Diagrid (vendor). |

### 11 Concurrency and coordination
| Supports | Challenges | Gaps | Unverified |
|---|---|---|---|
| [HYPOTHESIS H11] mechanism depends on interference and ownership; ownership manifest, merge queue; [AGREED P§8 topic 11] stale results via version-checked commits. | Contradicts a universal isolation reading and the funnel-writes lean of 01/02/05/09 (section 1.4). Declared-scope results used hand-declared scopes. | No head-to-head of ownership/version gate/worktree/CRDT (admitted). | STORM 46.2/24.6/20.7 mismatch; CAID figures unconfirmed; date anomaly for Yang position paper. |

### 12 Budgets and stopping
| Supports | Challenges | Gaps | Unverified |
|---|---|---|---|
| [AGREED P§8 topic 12] bounded resources and defined termination outcomes: typed terminal states, parent-allocated budgets, a hard cap behind a soft countdown (harness manages what the agent needs to know, P§7). | None direct. Capped runs return no result in the Agent SDK: a failure class to avoid. | [Open Q13] failed-verification and escalating-disagreement outcomes only partly; no human-attention budget; stop signal for non-checkable work open. | SDK overshoot and fail-open claims read from docs, not run. |

### 13 Observability and evaluation
| Supports | Challenges | Gaps | Unverified |
|---|---|---|---|
| [AGREED P§3] "instrumentation over narration": full-input spans, handoff spans; outcome and process graded separately; pass^k; cost across attempts supports [HYPOTHESIS H01] evidence column; holdout for harness evolution supports H10. | None direct; full-input capture has privacy/storage cost (open). | Measures of retrieval recall, missed constraints and total correct-context cost [Open Q6]: none defined. No [Open Q16] comprehension metric. | Attribution accuracies come from different benchmarks; arXiv "blocked" so stored copies. |

### 14 Security and trust boundaries
| Supports | Challenges | Gaps | Unverified |
|---|---|---|---|
| [AGREED P§8 topic 14] enforce independently of model compliance; [AGREED P§4] deterministic enforcement; [HYPOTHESIS H02] protected core; retrieved content as tainted evidence matches [AGREED P§6]. | "Fence at first untrusted read" (lose tools for the session) conflicts with [AGREED P§3] agents researching docs and then acting, and with coding workflows (brief's own open question). | Supply-chain/license checks for library choice [AGREED P§3] not covered. | Dongol (undated single author); Paul and Nandy 31.2% to 4.2% from one 6-agent system. |

## 4. Agreements with no or thin brief coverage
- Architecture optimized for agent discoverability, semantic vs structural proximity [AGREED P§3 last bullet; H08; Q16]: no brief covers it; RepoNav/CodeStruct/graph-hop appear only in the conversation (not recovered).
- Exploration vs production threshold and architecture agreement [AGREED P§3; Q09]; five decision dimensions as a schema [AGREED P§4; Q01]; established policy as an authority category [G1, Q08].
- Concord, Jev, Charcoal, COS, GAD, Loop Engineering [Q18, Q20]: not in the 14 briefs.
- Cross-task harness evolution regression gates [Q17]: only touched by 06 and 13 (gated component edits, holdouts).
- Standalone fourteen-criterion expansion and its 19 sources: still unrecovered.

## 5. Prioritized items needing Jon's decision
1. **Evidence-use rule.** Confirm that brief claims are leads, not citable evidence, until a stated audit threshold (suggest: any figure that feeds a decision must be traced to the paper's table). Section 2 shows 7 of 12 checked claims could not be fully confirmed.
2. **Isolation vs shared writers (H11).** Keep open; decide whether to commission one matched comparison before any concurrency design, or defer.
3. **History vs "current truth" (P§3, P§5 vs briefs 05, 08).** Decide what rationale/history record is acceptable (git metadata only, or an append-only decision log) before schema work (Q01).
4. **Tier count in the tiered orchestration hypothesis.** Brief 06 suggests two model tiers unless a deferral score is shown; decide whether the hypothesis wording stays as is and is tested, or is narrowed. No promotion proposed.
5. **Research-first vs untrusted-read fence (P§3 vs brief 14).** Decide how much autonomy agents keep after reading untrusted sources; affects security design for topic 14.
6. **Authority to amend intent (P§5 vs brief 08).** Brief 08's scope-owner model is not agreed; confirm P§5 stays as the rule and the brief's mechanism is only a candidate.
7. **Numbering convention.** Confirm file names and P§8 govern; approve a short note (not edits to originals) mapping the briefs' old numbering.
8. **Commission gap research:** discoverability/proximity (without guessing the recalled metric), test-ownership/validation of requirements (Q10), exploration-vs-production, library license/compatibility checks, and promotion rules for facts.
9. **Human approval mechanism** (93% rubber-stamp): whether the harness may use an AI reviewer at the permission boundary while P§4 keeps human judgment for consequential approvals.
10. **Stop decision:** accept that no external method exists and treat stopping as a harness-owned design problem (Q13) to be tested.
