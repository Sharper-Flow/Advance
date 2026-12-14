# Walk 9 (new). A full elicitation round: grill-me flow plus the gap finder

**Scenario:** the "Invoice export" area has just been confirmed as Jon's for content, access and retention (R-F A15, continued). Nine catalogue items are on the frontier; six placeholders wait behind them. The gap finder is deployed. Jon answers in two sittings with a night between. Every proposal is assumed approved with its recommended answer.

## Step table
| # | Step | Piece | Who decides | Reads | Writes | Model sees (peak) | Enforcement |
|---|---|---|---|---|---|---|---|
| 1 | Frontier | Elicitation (code) | L0 | Catalogue, dispositions, owner-reviewed dependency edges, ownership | Frontier list (9 items) | none | |
| 2 | Facts first | Investigators (L2) | Agent | Repository read-only | 2 findings (Status enum values; existing CSV helper) | about 6k each | No workspace write |
| 3 | Elicitor round | Elicitor (L2, fresh) | Agent writes questions | Floor, area, 9 frontier items, one-line dependencies, 2 findings, gap seeds (none yet) | 9 question records, 6 placeholder nodes | about 4.5k | Admission filters A4 (owner is Jon; decision not fact; complete card; not duplicate; basis current) |
| 4 | One card at a time | Human Channel (no model) | Jon | Question records | 9 verbatim answers; 7 `accepted_default`, 1 other option, 1 "You decide" (writes an ownership record) | none | A3 basis check at display |
| 5 | Unlock and re-rank | Channel (code) | L0 | Answers | Retention node unlocked; next round requested for the area | none | |
| 6 | Clause drafting | Drafter (L2, fresh per answer group) | Agent drafts; Jon confirms | Answers, catalogue items, existing one-liners | 8 draft clauses | 2k to 3k | |
| 7 | Divergence | 5 readers per critical clause (L3) | Code compares | One clause each | 2 critical clauses read; 1 splits ("voided" versus "voided or cancelled") | 1.5k each | |
| 8 | Gap finder run 1 | Gap Finder service | Raises only (G3) | Clauses at W, catalogue, implication map | 2 seeds ("exports over 10,000 rows"; "who is told when an export fails") | 0 for index layers | Fail-open |
| 9 | Night | none | | | Queue persisted; no context alive | none | |
| 10 | Resume | Channel | Jon | Resume header, then the "which reading?" card, then round 2 (6 questions) | Answers; combined confirm cards for critical clauses (S2-2-5) | Elicitor round 2 about 4.5k | |
| 11 | Challenge (H6) | Challenger (L2, fresh) | Agent raises; Jon answers what it raises | **The residue** | 1 finding becomes a question | about 4k | |
| 12 | Coverage report and declaration | Instrumentation, Channel | Jon declares | Records at W | Readiness declaration (owner Jon, basis W) | none | H1 to H8 computed |

Peak across the round: about 6k (investigators), elicitor about 4.5k. Jon's time: 3 rounds, about 25 cards, about 25 minutes [I]. Total model calls: about 30.

## Findings
| Id | Type | Finding | Bears on |
|---|---|---|---|
| S2-9-1 | X | **The challenger's input is undefined when the gap finder is absent.** H6 (a hard condition) says the challenger runs "on the residue"; the gap-finder proposal says the residue is what the service hands over. The gap finder fails open by design. Without it, the challenger has either nothing (H6 cannot hold without a waiver) or the whole Contract, which R-C's rule forbids ("no absence fallback may load more"). | J24, J59 (new); D-03, H6 |
| S2-9-2 | U | **The last echo of a session has no next card.** Non-critical clauses are confirmed by an echo on Jon's next card (A9). The last clause drafted before a pause or before the coverage report is never echoed, so H5 ("no drafted clause remains unconfirmed") fails for a reason Jon cannot see. | H5, D-04 |
| S2-9-3 | S | **Recommendations carry taint into Jon's quick yes.** A recommended answer is drafted from investigator findings that may be `external` (a vendor page, a found README line in brownfield). "Yes (recommended)" writes an owner-tainted clause. That is the agreed rule (owner re-authors), but a long run of quick defaults is exactly T18's rubber stamp. TM-7's labelling of agent arguments covers amendment cards, not elicitation cards. | T37/T18 in R-J; D-56, D-61 |
| S2-9-4 | — | **No elicitation context grows with the number of questions.** Rounds, drafters, readers and the challenger each see one area or one clause. Confirmed. | A §11; D-03 |
| S2-9-5 | O | **Capture-recapture (V3) never shows a number** in practice: it needs four independent gap sources, and its known bias is to underestimate. It is advisory and costs code. | R-F V3 |

## Proposed fixes [N]
- **S2-9-1:** define the residue by code, with or without the gap finder: catalogue items not `decided`, clauses without a check, open implication-map edges, and divergence splits, plus the gap finder's ranked gaps when it ran. The challenger runs once per area on that area's residue, so its context stays bounded either way.
- **S2-9-2:** the coverage report lists unechoed clauses on its first screen as one "confirm these n" card; a pause also offers it.
- **S2-9-3:** a card whose recommendation rests on any `external` or `agent`-tainted evidence shows a one-line label ("recommended from an outside source" or "from code the agent read"), built by the Channel from the evidence's taint, at zero model cost.
- **S2-9-5:** cut V3 from the coverage report until E9 shows it is calibrated.

## Joins exercised
J24, J33, J25 (A3 withdrawal on the split card), J15 (coverage report). All crossed except S2-9-1.
