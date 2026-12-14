# Walk 7 (second pass). Stale rule, conflicting rules, a tainted finding, promotion

**Scenario (as in the first pass):** R12 (project, Jon, mandatory-waivable): "Use HTTP client library L1." R7 superseded by R7@2 ("exponential backoff, at most five"). Plan prose: "Outbound calls use L1 with three retries (see R7)." An investigator on a payments task reads a blog post and a vendor advisory: L1 has an unpatched request-smuggling flaw; use L2. Decision D33 (payments, agent-owned, accepted last week by independent approval): "Use L3 in payments for its signing support."

## Step table
| # | Step | Piece | Who decides | Reads | Writes | Model sees (peak) | Enforcement |
|---|---|---|---|---|---|---|---|
| 1 | Brief for the payments builder (A2) | Delivery (L0) | Code | M(task): R12, R7@2, D33, plan record | Brief; R7@1 withheld as superseded | Builder brief about 2.7k | Manifest |
| 2 | Plan prose restating R7@1 | Delivery | Code | Plan record **with no basis** | Delivered: "three retries (see R7)" | included | **Stale restatement leaks** (rank 8) |
| 3 | Investigator finding | Investigator | Agent | Blog, advisory (external) | Finding F-9 "L1 vulnerable; use L2", taint `external` | about 10k | Quarantined; typed output |
| 4 | Harness check of the claim | Enforcement or Verification (L1) | Code | Lockfile, a vulnerability database query run by harness code | Evidence E-9 "L1 version x has advisory Y", taint `harness` | none | Second independent origin (rank 14) |
| 5 | Challenge to R12 | Authority, Human Channel | Jon (L4; R12 is Jon's) | F-9, E-9 | Question: "Agent challenges R12 with evidence: keep, change, or waive for payments?" built by code, agent argument labelled (TM-7) | none | D-41: harm confirmed by a trusted check, so dependent payments work parks |
| 6 | D33 versus R12 | Promotion (L0) | Code, if both carry slot `lib.http-client` | Slot keys | Conflict routed to Jon (owner of the wider mandatory record) | none | Same-slot rule (D-29) |

## Findings
| Id | Type | Finding | Bears on |
|---|---|---|---|
| S2-7-1 | X | **Stale restatements still leak.** Rank 8's fix (require `basis` on records that restate or depend on another, or forbid restating rule text) was not adopted by R-A, whose `basis` stays optional on authored records. No later round picked it up. | J34; D-25 |
| S2-7-2 | X | **D33 slipped past R12.** D33 was accepted by independent agent approval. If D33 has no slot, R-A says it "can only add", so a narrower contradicting requirement goes undetected (rank 20). If it has the slot, the gate needed Jon's acceptance as owner of the wider mandatory record, and P2's independent approval was not enough. Either way the walk shows the rule "every mandatory requirement-type record carries a slot" is load-bearing and is still only a first-pass suggestion. | rank 20, J10; D-29 |
| S2-7-3 | U | **A harness-run vulnerability check as a second origin** is what made D-41's exception fire here. The rank 14 proposal ("a harness-run deterministic check yields a harness-taint evidence record and counts as a second independent origin") is used by D-41 but not stated in D-12 or R-A. | D-12, D-41, J11 |
| S2-7-4 | — | The model never decided anything in the authority path: classification, slot conflict, taint and parking were code; Jon decided R12. The ladder held. | D-19, D-45 |

## Proposed fixes [N]
- **S2-7-1:** adopt rank 8 as a lint at the promotion gate: a plan or decision record whose statement names another record id must list that id@rev in `basis`; a record that restates rule wording without citing it is rejected at A7. Cost: one lint, zero context.
- **S2-7-2:** adopt rank 20: every mandatory record whose kind is `rule`, `decision` or `clause` and whose statement prescribes a choice carries a `slot`; the lint is at A7. Records without slots are additive only, as R-A says.
- **S2-7-3:** add to D-12's text: evidence produced by harness code from trusted inputs carries taint `harness` and counts as one independent origin.

## First-pass findings in this walk
| First pass | Now |
|---|---|
| Rank 8 stale restatements | **Open** (S2-7-1) |
| Rank 14 comply or park during a challenge | Closed (D-41); S2-7-3 makes its trigger explicit |
| Rank 20 rule kind and slot | **Open** (S2-7-2) |
| Taint clearing only by owner re-authoring | Closed in practice by harness-taint evidence counting as an origin |
