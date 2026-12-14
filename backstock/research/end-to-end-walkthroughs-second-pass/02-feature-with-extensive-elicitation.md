# Walk 2 (second pass). New feature with extensive up-front elicitation

**Scenario (as in the first pass):** Jon asks for "customer data export: let account admins export their organisation's records". The project Contract exists; ownership covers older areas. Export touches Jon's areas (personal data, retention, who may export, formats, cost) and the agent's (implementation, libraries, scheduling). **This pass** assumes one Contract per project with features as scope nodes (D-39), the area indirection (rank 2), and the R-F flow. The question-by-question trace of a round is walk 9; this walk follows what the feature does to scope, records and delivery.

## Step table
| # | Step | Piece | Who decides | Reads | Writes | Model sees (peak) | Enforcement |
|---|---|---|---|---|---|---|---|
| 1 | Ownership pass for the new feature | Elicitation, Human Channel | Jon (L4) | Existing ownership and area records | Ownership records for Export (user: content, access, retention, cost; agent: implementation) | Draft context about 3k | Ownership is a protected class |
| 2 | Area for a feature with no code | Architect proposes; independent approval (P2) | Agent (plan-owned predicates) | Contract terms | `area` Export with empty path predicates and fact predicates (personal-data column tagged, egress, spend) | about 3k | none |
| 3 | Elicitation rounds | Elicitor, Channel, drafter, readers, gap finder | Jon answers; code computes the frontier | Catalogue, frontier, findings | about 40 answers, about 25 clauses, scope `{at: feature/customer-export, when: [area: Export]}` | Elicitor about 5k; drafter 2k to 3k; readers 1.5k | Coverage conditions H1 to H8 |
| 4 | Checks | Acceptance author (fresh) | Agent drafts; Jon confirms critical | Clauses | `check` records at the protected store | about 3k | Protected set |
| 5 | First increment admitted | Authority, Delivery | Code | Working set `src/export/**` now added to area Export by the architect | Brief | Builder brief about 2.6k at start | A1, A2 |

## Findings
| Id | Type | Finding | Bears on |
|---|---|---|---|
| S2-2-1 | X | **Two scope hierarchies.** R-A's scope chain is harness > project > feature > task, and its worked clause carries `paths` directly. The walkthrough and R-I scope clauses to `area` records. "Export" is now both a feature (a unit of intent and work) and an area (a unit of code and ownership). A clause can be scoped either way; the resolver needs one rule for which wins, and an ownership record keyed by area does not match a clause keyed by feature. Two partitions of the same thing will drift. | J31, J56 (new); D-39; T08 |
| S2-2-2 | S | **Agent-owned area predicates bound the reach of Jon-owned clauses.** Area predicates are plan-owned (rank 2, R-I S3). If the architect moves export code to a path outside Export's predicates (or simply never adds it), Jon's export clauses stop being delivered to tasks there, and if acceptance checks are selected by scope, they stop being run there too. An agent can narrow Jon's intent without touching the Contract. P2's independent approval does not see the effect, because it reviews a predicate change, not the clauses that ride on it. | J55 (new); J31; G1 and G2 in the threat model |
| S2-2-3 | C | **Invalidation storms from area growth.** Each time the architect extends Export's predicates as code grows, the area record gets a new revision. If the phantom check at act points is "has any record matching this scope query changed after W", every in-flight item whose scope query names Export goes M3 and restarts, even when its mandatory set is unchanged. With the R-K rule "after two invalidations, wait for quiet", a growing feature stalls its own work. | J4, J57 (new); R-C §2.4; R-K §8 |
| S2-2-4 | X | **"Critical" and "mandatory" are two predicates for one purpose.** D-30 gives Jon the Given/When/Then for **mandatory** clauses; R-F H4 and D-40 require a check for **critical** clauses and let others merge unverified. Nearly every clause Jon writes is mandatory-waivable (R-A's example), so D-30 means nearly all, while H4 means a subset. The clause envelope has no `critical` field: critical lives on the question record (R-F A2), so it must be derived through basis, answer, question and catalogue item. | J58 (new); D-30, D-40, H4 |
| S2-2-5 | O | **Card count per critical answer.** A critical answer can produce: the question card, a "which reading?" card if readers split, a wording confirm card (D-04, critical only), and a Given/When/Then confirm card (D-30). That is up to four cards for one decision, which spends Jon's time without closing more gaps. | D-04, D-30; T06 |

## Proposed fixes [N]
- **S2-2-1:** scope by area only. Delivery, ownership and invalidation use areas (plus decision kinds and fact predicates); "feature" becomes a label on clauses and work items for grouping and reporting, not a level in the scope chain. One Contract per project stays (D-39). Cost: a clause meant for a whole feature that spans several areas lists those areas, or sits at project scope with a feature label. Question for Jon (it changes D-39's mechanism, not its intent).
- **S2-2-2:** (a) run the **whole** accepted acceptance suite at the queue on every merge, not only the checks selected by scope (machine time only; it is also what "test-gated" means most simply); area predicates then affect what a model is told, never what is checked. (b) A plan-owned lint: every source path belongs to at least one area; a path may leave an area that carries user-owned clauses only if the file is deleted or the path joins another area with the same owner, otherwise the change is classified as touching user-owned intent.
- **S2-2-3:** at an act point, re-run the scope queries at the new watermark and compare **results** (the set of `id@rev` that would be delivered or classified); only a changed result is M3. A changed area record that does not change any result is M1. Cost: a few set computations per act point, no model.
- **S2-2-4:** one derived predicate, `critical`: a mandatory clause whose catalogue item is in a critical class (success and proof, data and security, money, irreversibility) or that Jon marked critical on its confirm card. H4, D-30, D-40 and A9 all use it. Store it as the clause's `checks` being required, or derive it once at acceptance and cache it as a harness stamp.
- **S2-2-5:** one confirm card per critical clause showing the normalized wording and its example together (Confirm, Edit wording, Edit example). The "which reading?" card stays, because it is shown only when readers split.

## First-pass findings in this walk
| First pass | Now |
|---|---|
| Rank 2 clause scope pinned to paths | Mostly closed by area records (R-I S3); new seams S2-2-1 to S2-2-3 |
| Rank 18 frontier owner, challenger size, Contract granularity | Closed (R-F A5, H6; D-39), with S2-9-2 in walk 9 |
| Rank 5(d) acceptance before an interface exists | Closed (R-F A9: interface-free examples at elicitation) |
| Elicitation peak under about 8k | Confirmed: no context here above about 8k |
