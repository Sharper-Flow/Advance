# R8-A: downstream invalidation (B2/J4) and in-flight work during an Intent amendment (J5)

Date: 2026-12-11. Theoretical; options and proposals only; no technology picks (omp.sh is a working assumption, nothing here depends on it). Not a decision record: every "RECOMMENDED ANSWER" is a PROPOSAL.
Labels: [AGREED] principles-and-decisions.md; [HYPOTHESIS]; [EXTERNAL EVIDENCE H/M/L]; [INFERENCE]. Evidence strength is H/M/L.

**Source honesty.** FULL TEXT read this round: none. Fetched this round (small-model summaries, not raw text): arXiv 2609.33517 TRACE abstract page; Salsa algorithm page (salsa-rs.github.io/salsa/reference/algorithm.html); Bazel hermeticity page (bazel.build/basics/hermeticity; the summary said it does not describe the tracking mechanism, so I use it only for the "hash of inputs; undeclared inputs surface as breakage" point). Everything else is inherited from our backstock (itself summary-level, per its own labels) or is background knowledge (Make, Bazel action keys, CI path filters, migration tools), marked as such. Not read: PlanFence full body, 2611.02912, 2605.06365, GitHub merge-queue docs.

## 0. What is already agreed (do not reopen)
- [AGREED P7] Records carry version stamp, owner, status, supersedes pointer, provenance; promoted work records the Intent version it was checked against, "so stale results are detected by comparing stamps".
- [AGREED P8] "Invalidation is lazy by version stamp, with impact sets only for reserved changes"; "requires" links are authored and reviewed by owners; inferred links only in the on-demand tier; stale records withheld from default delivery, shown on request, labelled.
- [AGREED P3] Park, don't guess: a reserved decision blocks only dependent work; reversible reserved work may proceed on a branch, un-promoted.
- [AGREED P1/P2] Intent Contract change is human-reserved; "propose amendment" is a first-class action on protected files.
- [AGREED section 10] Verified increments merge through a serialized, test-gated queue run by plain code.
So B2/J4/J5 are not "whether" but the unspecified middle: which work does a plan or Intent revision touch *before* the gate, and what is done to it. The already-agreed answer to J5 in the gap text ("re-checked at the queue, not rewritten") is a starting hypothesis; this note tests it.

## 1. B2 / J4: identifying downstream work a plan revision invalidates

### 1.1 What is known (existing work first)
- Our own comparison of options R0 (lazy stamp), R1 (declared dependency set), R2 (eager cascade), R3 (re-verify at merge), with R0+R3 as the leanest pair and R1 for the pre-approval impact set: backstock/research/governance-mechanics/02-promotion-rollback-and-stale-records.md section 3.3. Edge-provenance finding (declared, owner-approved edges only in the mandatory path): governance-mechanics/01-schema-inheritance-and-mandatory-set.md section 5.3. Candidate answers 1.1 to 1.4 (stamp-and-compare, impact set before approval, three-way treatment, catch-up at the gate): gap-research/round3-b-amendment-propagation-and-experimentation.md section 1. Brief 05 (briefs/topics/05-evidence-driven-replanning.md): "lineage plus a check at commit time is the strongest invalidation primitive found" (PlanFence: 30 of 30 live workflows vs freshness-only failing every time; weak-to-moderate, abstract-verified only), repair scope should follow dependencies, step-level attribution of which decision a discovery invalidates is unsolved (about 14%, Who&When).
- The invalidation papers, as summarized in governance-mechanics/02 and /01 [E L each, synthetic, supplied edges]: 
  - 2611.19859: selective recomputation matched full context for one model at about 4% lower estimated cost, 84.8% vs 99.6% for the other; graph review matched full-context only with annotated edges (oracle 98-100%), 73-88% with extracted edges, and 0% when 30% of edges were removed; direct-only (no transitive) review about 9%; no speed advantage over flat dependency scans.
  - PACMI 2610.05732: four validity states; cascade ablation **not significant** (3 vs 11 errors, p = 0.057); premise-checking mattered more.
  - TRACE 2609.33517 (re-read this round, abstract page, summary): a returning agent reconciles its departure checkpoint with updates made while away, handling explicit and implicit invalidation and releasing a bounded "Return View" only when open obligations are covered. 92.6-98.3% valid-information availability and 98.4-99.5% invalid rejection on its derived benchmark; "Restore" (trust old state) and "Reset" (discard all) each scored 0% on one of the two dimensions; about 2.3x tokens of the strongest comparison on STALE Type II; a write-time consolidation pipeline was more accurate but 3.99x TRACE's tokens. [E L-M: author-built benchmarks, summary-level.] **New and useful:** the two failure modes are exactly our two (ship stale = Restore; lose valid work = Reset), and the paper's lever is a *bounded view gated on obligations*, which maps onto our delivery manifest.
  - Not read: 2611.02912 (State revision), 2605.06365 (Execution lineage), NeurIPS 2025 "Can dependencies induced by LLM-agent workflows be trusted?" (title suggests edge-trust is the issue; unread).
- Common lesson [E L, consistent across all five]: dependency-aware invalidation helps when edges are accurate; it collapses when edges are missing; transitive closure matters; savings are modest once edge extraction cost is counted. None used real engineering records with human-judged dependency sets.

### 1.2 Build-system and incremental-computation analogues (new this round)
- **Salsa** [E M, docs summary]: one global revision counter bumped by each input write; each input records the revision it last changed; each derived result records the inputs it read (dependencies are *recorded from execution*, not declared) and when they changed. On re-call it re-checks dependencies and re-executes only if something changed. **Backdating / early cutoff:** if a re-run yields the same value, the "changed-at" revision is kept, so dependents skip. **Durability:** inputs are tiered (rarely vs often changing); a result depending only on high-durability inputs is validated without walking edges when only low-durability inputs changed.
- **Bazel / Make / Ninja** [background knowledge, M; hermeticity page confirms only the hash-of-inputs idea]: staleness is decided by comparing input fingerprints (Make: timestamps; Bazel: content hashes in an action key) *at use time*, over a **declared** input set; undeclared inputs are the classic failure (build passes on one host, wrong elsewhere), which is why hermetic sandboxing exists. Correctness depends on declaration completeness, enforced by isolation, not by trust.
- **CI path filters** [background, M]: a cheap, declared file-glob to job mapping; coarse (over-triggers), but deterministic and zero model tokens; the known failure is a path missing from the filter (stale pass).
- **Database migrations / rebasing / API versioning** [background, M]: see section 2.

### 1.3 Declared sets vs version stamps vs hybrid [INFERENCE from 1.1 and 1.2]
| Approach | Strength | Failure | Fits our agreement |
|---|---|---|---|
| Version stamps only (R0, Make/Bazel-like at the artifact) | No graph; deterministic; catches every case where the *stamped* source changed | Coarse: a stamp on "Intent v7" invalidates everything built on v7 even if the amendment touched one clause | [AGREED P7/P8] |
| Declared dependency sets (R1) | Precision; gives an impact set *before* approval | Missing declaration = silent stale (Bazel undeclared input; 2611.19859 at 30% missing = 0%) | [AGREED]: owner-authored, reviewed links |
| Recorded-at-execution deps (Salsa-style) | Complete by construction for what was actually read | Needs read tracing; harness-specific; "read" is not "relied on" | not agreed; observable-event, fits instrumentation-over-narration |
| Hybrid | Coarse stamp as the safety net, finer set as the optimizer | Two mechanisms | proposed below |

Key insight from the analogues [INFERENCE]: in build systems the *safety* comes from a coarse, always-on check (content hash of inputs at use), while *precision* comes from fine-grained declared graphs and early cutoff. Never let the optimizer be the only check.

### 1.4 RECOMMENDED ANSWER (PROPOSAL, not a decision)
1. **Stamp at clause granularity, not whole-contract granularity.** Each work product (brief, branch, accepted result) records `built_against = {intent_clause_ids and versions it actually cites}`, not one global Intent version. A stamp mismatch on a *cited clause* = "possibly stale". This is R0 refined; it needs no graph and is deterministic. The cited set is derived by plain code from the brief the task was given (what the harness delivered, see delivery manifest), not from agent self-report. [INFERENCE; reuses the manifest the design already needs]
2. **Early cutoff at the gate (Salsa backdating analogue).** When a clause changes, a deterministic diff classifies the amendment: wording-only/non-semantic (clause hash differs, owner flags "no behavioural change") vs semantic. Non-semantic edits bump the file version but **keep the clause's "changed-at" stamp**, so no downstream work is flagged. Who may mark non-semantic is the clause owner (Jon for Intent), never the proposing agent. [INFERENCE]
3. **Declared "requires" edges only for the pre-approval impact set, and only on reserved changes** ([AGREED P8]). Computed over owner-authored edges; the impact set is shown to the approver as *a lower bound* ("at least these"), because missing edges are the known failure.
4. **Re-verify at the queue (R3) is the backstop**, and the queue rejects any change whose cited-clause stamps are behind current (catch-up check, round3-B candidate 4). So a missed edge costs rework, not a stale ship. [AGREED structure; this fixes what the check compares]
5. **Treat timeouts/ambiguity as "unverified", not "invalidated"** (brief 05 ledger states: valid, invalidated, unverified, stale).
- Evidence: M for the stamp+backstop pattern (long-standing build-system practice, consistent with brief 05); L for any agent-specific performance claim (five papers L, synthetic). Hybrid split is [INFERENCE].
- Tradeoffs: clause-level citing costs a small structured field per product; early cutoff adds one classification step on amendments; edges still carry maintenance cost.
- Context/token cost: stamps and the cited set are a few ids per work product (tens of tokens); checks run in plain code, zero model tokens; nothing is added to the working context unless a product is flagged, in which case only the changed clause diff plus the flag is delivered (consistent with [AGREED] minimum context load = what the model sees at once).
- **Needs Jon:** (a) whether Intent clauses must carry stable ids (a structure burden on the Contract author); (b) whether "non-semantic" classification may ever be delegated; (c) acceptable over-invalidation vs rework rate. No new reserved class is proposed.
- **Cheapest validation:** replay 5 to 10 real amendments (historical Intent/spec edits in Jon's repos, [AGREED] experiments may use them) against recorded work products; seed 20 known-stale and 20 known-valid items; compare whole-version stamp, clause stamp, clause stamp plus early cutoff, and clause stamp plus declared edges on (missed stale, valid work flagged, tokens). No model calls needed for the first three.

## 2. J5: in-flight work while an Intent amendment is pending or approved

### 2.1 What is known
- Our own: round3-B section 1 candidate 3 (not-started work gets fresh brief; in-flight finishes pinned or is stopped and rebased at a boundary; accepted work flagged only if it intersects the impact set); file 04/brief 03 note that in-flight work should stay pinned to the structure it started on (rainbow deployments, in-flight agents finish on the old version; inherited, not re-verified); Spec Kit's three persistence conventions (flow-back, flow-forward, living spec) with "silent divergence" as the named risk [E L-M, summary]. Trunk-based practice: branches drift; re-sync others as each change lands [E L, practitioner]. P3 already says reserved decisions block only dependent work.
- Analogues, background knowledge [M]: 
  - **Database migrations**: expand/contract (parallel change): old and new schema versions coexist for a window; old readers keep working; contract step removes the old only when no consumer is pinned to it. Lesson: a *compatibility window* with an explicit end beats a flag day.
  - **Branch rebasing**: replay your commits onto the new base; conflicts surface exactly where your change overlaps the new base; non-overlapping work needs no human. Lesson: overlap, not mere staleness, is what costs.
  - **API versioning**: old clients stay on the old version until deprecation; the version is part of the request. Lesson: pinning is cheap when the stamp travels with the work.
  - **Requirement-change impact analysis** (traceability): compute the impact set before approving the change; classic failure is link maintenance cost and missing links (same as R1).
- Gap: no source measures which in-flight policy wastes fewest tokens or ships fewest stale results.

### 2.2 Options
| Option | Mechanism | Wastes | Risks |
|---|---|---|---|
| Park | Stop in-flight dependents until amendment resolves (P3 style) | Idle time; context rebuild | Parks work the amendment never touches |
| Continue-and-recheck | Finish pinned to old stamps; re-check at the queue | Work later rejected | Wasted effort on doomed work; unwatched drift if long-running |
| Rewrite | Regenerate against new Intent | Valid work lost | Loses constraints (H01 failure mode); high tokens |
| **Split by overlap (rebase-like)** | Per product: cited clauses unaffected, continue; affected, park at next boundary; resume as a fresh-context task with the new clause diff | Minimal | Depends on section 1.4 cited-clause sets |

### 2.3 RECOMMENDED ANSWER (PROPOSAL, not a decision)
State machine keyed on the amendment's status (a record, [AGREED P7]):
1. **Amendment pending (proposed, unapproved).** Nothing is invalidated. The harness computes the impact set (cited-clause match, plus declared edges as lower bound) and shows it with the proposal. Work whose cited clauses are in the impact set continues on its branch, un-promotable (P3: reversible work on a branch), or parks if the proposer or Jon flags the clause as contested. Work outside the set is untouched. Agents cannot treat the proposed text as authority [AGREED: unapproved is evidence, not authority].
2. **Amendment approved.** Clause version bumps (with early-cutoff check, 1.4.2). Per product:
   - cited clauses unchanged: continue; its stamp is still current; no action.
   - affected and **not started or at a boundary**: new brief carrying only the clause diff; fresh context.
   - affected and **in flight**: finish the current atomic step, checkpoint, then *park-and-resume*, not rewrite: the work product stays as evidence; a fresh-context task decides, from the diff, keep / adjust / discard. The decision is an Engineering Plan change, so P2 applies (independent approver, deterministic gate) unless it hits a reserved class.
   - affected and **already accepted/merged**: flagged "needs-verification" (PACMI-like state, labelled, withheld from default delivery) and re-run through the acceptance suite that was regenerated from the new Contract; not rewritten unless the suite fails.
3. **Queue rule.** Merge requires current stamps on cited clauses; stale-but-passing work can still merge if its re-run acceptance check passes against the *new* suite ("re-checked, not rewritten"). Mechanical, plain code.
4. **Compatibility window** (migration analogue): a declared period in which both clause versions are valid for named scopes, ended by an owner record; default none (strict), allowed only where Jon marks a scope low-risk.
- Evidence: M for the pattern (pinning, overlap-based rebase, expand/contract are widely practiced), L for effectiveness on agents (unmeasured anywhere we found). The "re-check not rewrite" claim is [HYPOTHESIS] consistent with H01's regeneration risk.
- Tradeoffs: park-and-resume spends a fresh-context task per affected in-flight product; continue-and-recheck can waste work if the amendment is large; overlap computation is only as good as the cited-clause set.
- Context/token cost: pending state adds one impact line per affected task; resumed tasks receive the clause diff plus the work product pointer, not the history (small, single-area contexts); everything else is plain-code stamp checks.
- **Needs Jon:** whether an approved amendment may interrupt in-flight work at the next boundary or only apply when the task ends (round3-B left this to him); whether accepted work is presumed valid until re-verified or suspect until re-verified; whether any scope may use a compatibility window; whether pending amendments should freeze dependent work by default (more parking) or not (more waste).
- **Cheapest validation:** extend the replay in 1.4 with a simulated queue of 6 to 10 tasks in various states at amendment time (not started, mid-step, accepted); measure wasted tokens and stale merges for park-all, continue-and-recheck, and split-by-overlap; seed one amendment that touches a clause no task cited, to confirm no false parking.

## 3. Residual gaps this round did not close
- Real-engineering evidence on edge accuracy: none; the five papers are synthetic. Closest cheap close is the replay above.
- Whether the cited-clause set derived from the delivery manifest captures *reliance* (the model saw a clause; it may not have depended on it) or *omission* (it should have seen one but did not; this is the J1 working-set join, so an invalidation miss and a rule-delivery miss can compound).
- Granularity of Intent clauses: the whole approach assumes the Intent Contract is chunked into addressable clauses; how elicitation (Charcoal study, not duplicated here) produces such chunks is for that thread.
- Concurrent amendments (two pending) and amendment-of-an-amendment while work is parked: not analysed.
- Unread full text: all five invalidation papers (TRACE only abstract page this round), PlanFence body, merge-queue docs.
