# Governance mechanics: rule delivery, inheritance, promotion, rollback, protection, measurement

Date: 2026-12-11. Theory only: options and tradeoffs, no decisions, no technology picks. Not edited: anything in `core/` or other threads' files. Q19 and Q16 untouched.
Labels: **[A]** agreed (principles-and-decisions.md), **[H]** hypothesis, **[E]** external evidence with confidence H/M/L, **[I]** my inference, not sourced.

## Files
| File | Covers |
|---|---|
| [01-schema-inheritance-and-mandatory-set.md](01-schema-inheritance-and-mandatory-set.md) | Minimum schema in three sizes; strength vs mechanism; inheritance algebra; small always-on set; what "complete" can mean; **answer to the architecture-map question on graph edges** |
| [02-promotion-rollback-and-stale-records.md](02-promotion-rollback-and-stale-records.md) | Promotion by record class; migration and merge-queue analogues; stale/contradictory/superseded handling; invalidation options |
| [03-protecting-intent-and-measurement.md](03-protecting-intent-and-measurement.md) | Layered protection of the Intent Contract; measurement sketch and cost model |

## Headline findings (all candidates, none adopted)
1. **Schema.** A 5-field core plus 3 more fields covers authority, scope, status, provenance and supersession; durability can be derived. One refinement candidate: separate enforcement *mechanism* (how checked) from *strength* (advisory / mandatory-waivable / mandatory-fixed), after Sentinel's levels. This would make G3 and G5 representable; whether it counts as a new dimension is Jon's call.
2. **Inheritance.** Precedents choose precedence per rule effect type: restrictions compose strictest-wins, defaults resolve nearest-wins, same-scope disagreement on authoritative rules is best an error, not an order. Error semantics decide whether a mandatory rule is really mandatory (Cedar skips an erroring policy; XACML denies).
3. **Completeness.** Only *delivery* completeness is guaranteeable, and only relative to the scope predicates. Wrongly narrow scope is the residual risk and needs lint, mandatory-set diffs and mutation-style checks. *Compliance* is bounded by gates, not by injection. Enforceable rules can be delivered by denial feedback at zero standing token cost.
4. **Graph edges.** Scope chains, supersession, and `requires` closure are deterministic over a small typed graph, no graph database needed on current evidence. What breaks determinism is *inferred or unreviewed edges* in the mandatory path; a missing 30% of edges collapsed accuracy to 0% in one synthetic study. See 01 §5.
5. **Promotion and rollback.** Treat record classes differently. Database-migration practice (checksummed immutable history, validate, roll forward, repair as privileged act) and merge queues (validate against head plus queued changes) are close analogues. Invalidating downstream work is the unsolved part; the lean option is lazy version-stamp checks plus gate re-verification, with declared dependency sets only where an impact set is needed before approval.
6. **Staleness.** In the one controlled study found, agents followed stale commands (78/80) yet task success did not change, and no run (0/732) edited or proposed fixing the instruction; so stale-rule damage is invisible to success metrics and must be detected mechanically.
7. **Protection.** Path protection (owned CODEOWNERS-style file + required owner review at the host) is necessary, not sufficient; semantic erosion needs independent acceptance. Make the amendment path first-class so agents are not pushed to circumvent.
8. **Measurement.** Separate scope-function recall, delivery recall, compliance, stale-leak, promotion error and review burden, invalidation precision/recall, protection bypass matrix, and accepted outcomes per total cost. A mutation-testing idea for rules and a stale/corrected/removed triple are the new designs.

## Evidence ledger (what was read, how deeply, how far to trust)
**Read method caveat:** every web source below was read through WebFetch, which returns a summary produced by a small model, not raw text. Figures are as the summary reported them. Where a fetch failed or was cut, it is stated. I did not independently verify any arXiv result. Several arXiv IDs carry 2026 numbering as returned by the tool.

| Source | Type | Read depth | Used for | Confidence |
|---|---|---|---|---|
| HashiCorp Sentinel enforcement levels | Vendor docs | Page summary; no override-authority detail | strength levels, override non-repudiation | M |
| Cedar authorization doc | Vendor docs (AWS) | Page summary; order independence not stated there | default deny, forbid>permit, error skip | M |
| Cedar terminology page | Vendor docs | Fetched, no useful content | none | n/a |
| OASIS XACML 3.0 core spec | Standard | First ~100k of 120k chars summarized; Appendix C missing | combining algorithms, deny on Indeterminate, obligations | M for what was seen |
| ESLint flat config docs | Project docs | Summary; child-vs-ancestor merge not stated | later-overrides merge, upward lookup | M |
| agents.md | Spec site | Summary | closest file wins | M |
| Cursor rules docs | Vendor docs | **Failed** (redirected to an unrelated domain), not used | none | n/a |
| Flyway docs / Redgate articles (versioned migrations, validate, rollbacks/undos) | Vendor docs | Summaries | checksums, validate categories, repair, undo limits | M |
| GitHub merge queue docs | Vendor docs | Summary | validate against latest base plus queued | M |
| MSR study of ADRs in OSS (IEEE Access 2023) | Peer-reviewed | **Abstract only** | adoption shallow | L-M |
| arXiv 2604.03826 (ADR generation with prior ADRs as context) | Preprint | Summary; not an adoption study as search title suggested | 3 to 5 prior ADRs ≈ full history for generation | L |
| arXiv 2602.07609 (LLM detection of ADR violations) | Preprint | Summary | model checks of explicit decisions; 30% error in sample | L-M |
| arXiv 2611.09802 (stale instruction files) | Preprint | Summary | stale-path use, flat success, 0/732 edits | M narrow (3 cases, 2 models) |
| arXiv 2610.32578 (rules for coding agents, 6-week case) | Preprint, n=1 | Summary | drift as top failure class, no retirement | L |
| arXiv 2611.02383 (instruction-file template study) | Preprint | Summary; last 6k chars unread | thin maintenance | L-M |
| arXiv 2606.25257 (maintenance of agent instructions) | Registered report | Summary: **no results** | none | n/a |
| arXiv 2611.19859 (dependency-aware context graphs) | Preprint, synthetic | Summary | edge fragility, small savings | L |
| arXiv 2610.05732 (PACMI) | Preprint, synthetic, annotated edges | Summary | validity states; cascade ablation not significant | L |
| arXiv 2609.33517 (TRACE) | Preprint | Summary, truncated | implicit invalidation costs ~2.3x tokens | L |
| Prior project notes (gap-research files) | Internal | Read selected sections; not re-verified | inherited claims, marked as inherited | as in source |

Not read or not fetched: Cedar/OPA policy-testing tooling, Kubernetes admission details, Liquibase/Alembic, GitHub ruleset docs (relied on earlier notes), arXiv 2609.00243 and 2611.02912 (seen as search listings only), the IEEE Access ADR paper body.

## What changed versus earlier notes
- Added strength-vs-mechanism split and waiver semantics (not in gap-02).
- Added Cedar's error-skip and XACML's deny-on-Indeterminate as fail-closed design inputs.
- Added the three-claim decomposition of "completeness" and the feedback-delivery route.
- Added the graph-edge provenance condition and options matrix for the architecture map.
- Added migration and merge-queue analogues; added first controlled evidence on stale instruction files and a single-case study of rule drift.
- Qualified PACMI: its cascade component was not significant in its own ablation.

## For Jon (collected, theory only)
Strength/mechanism split; record classes and auto-promotion limits; promotion trigger; slot keys for contradiction detection; declared `requires` edges (and who approves them); labelled-stale vs withheld; eager vs lazy invalidation; who holds waiver and bypass; protected set and amendment path; gating metrics.
