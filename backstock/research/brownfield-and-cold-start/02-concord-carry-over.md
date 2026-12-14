# 02. Concord carry-over: what a Concord-governed repository holds and where each piece would go

**Date:** 2026-12-11. Round R-I. **Sources:** no new clone this round. Built from [concord-and-base-harness/01-concord-deep-read.md](../concord-and-base-harness/01-concord-deep-read.md) (read in full for this round) and [concord-best-parts/concord-best-parts-ranked.md](../concord-best-parts/concord-best-parts-ranked.md) (read the first 16k characters, covering items 1 to 7 in detail and the summary table for all 13). Those reads covered about 13 of Concord's 113 decision records; anything about the rest is **unverified**. Concord's elements were approved as sources of ideas, not practices (principles sections 10 and 12). The mapping below is a proposal input, not a decision.

| Concord artifact (where it lives) | What it is | TurboGoost landing (proposed) | Authority on arrival |
|---|---|---|---|
| `.concord/law/constitution/`, `specs/`, `decisions/` in a product repository | Law by location, enacted by reviewed pull request, cited by path, commit and SHA-256 | Candidate records of the matching kind: product intent becomes candidate `clause`; engineering choices become candidate `decision` (owner `plan`); enforced rules become `rule`. `basis` = `path@commit#sha256`, which Concord already supplies | Status `candidate` (it passed a reviewed route once, so it is more than found text), taint `external` until the TurboGoost owner confirms. Jon confirms user-owned ones in bulk by kind; plan-owned ones pass P2 independent approval |
| Concord's own law about Concord (constitution, workflow and tool-surface specs) | Law about the harness itself | Not carried as records. Read as research when designing TurboGoost pieces (already done in earlier rounds) | None |
| Lessons (reviewed markdown, CD-0026, CD-0106) | Proven, product-scoped knowledge | `finding` records, retention back-stock, load on-demand; may be re-authored into decisions later | Evidence only |
| Operator approval classes (CD-0243 D2) | Six human-reserved classes | Already covered by P1; per-repository differences become a question to Jon, not a record | P1 governs |
| `scripts/check-*.py`, lefthook, required CI checks | Rules enforced in CI | `rule` records with `checks` pointing at the existing gate; load on-violation | Keep enforcing from day one; owner confirms the record |
| Role profiles generated from `contracts/agent-primary-profiles.v1.json` | Host permission rules per role | Role-ceiling rules (harness-owned, in a location agents cannot write), regenerated for whichever base harness is used | Harness owner |
| SQLite work state, plans, pins, boot packets | Current state, no history (CD-0242) | Not migrated. Open items are finished or drained under Concord, or re-admitted as new TurboGoost work items whose intent text is quoted, untrusted basis (proposed D-42) | None |
| Linear backlog (Concord-Planner) | Planning | Untrusted trigger source (proposed D-42); items become work items only when admitted | None |
| AGENTS.md in a Concord repository | "Host instruction, not law" in Concord's own words | Found text, screened and split like any instruction file | None until confirmed |
| Maturity rung (CD-0091) | Product maturity with evidence bars | Optional; a project-level clause if Jon wants it | Jon |

**Two Concord ideas that bear directly on cold start [R, I].** (1) The boot packet is bounded and its references carry no authority and refuse when stale; TurboGoost's brief already follows that shape. (2) CD-0106's removal of an unused memory store (7 rows, none used) is a warning against building ingestion stores before demand: ingest lazily, per area, when work reaches it.

**Unverified and worth checking before a real migration:** whether Jon's product repositories hold `.concord/law/` content at all (the deep read looked at the Concord repository itself); how many records each holds; whether any carries mandatory product intent that is not also enforced in CI.
