# Walk 3 (second pass). Contract silent, ownership unclear, Jon away

**Scenario (as in the first pass):** architecting increment 3 of export, large exports time out. Option (a) stream synchronously; option (b) a job queue on a new managed service that costs money monthly and delivers exports by email up to 15 minutes later. Ownership: implementation agent; customer-visible export behaviour Jon; budget Jon (ceiling declared). Nothing covers "new hosted infrastructure". Jon is away 14 hours.

## Step table
| # | Step | Piece | Who decides | Reads | Writes | Model sees (peak) | Enforcement |
|---|---|---|---|---|---|---|---|
| 1 | Architect compares (a) and (b) | Architect (L2) plus two investigators | Agent (implementation is agent-owned) | Area Export, reserved-here line, findings | Plan increment I-3b with declared effects: new external service, recurring spend, customer-visible latency and delivery change, external integration | Architect about 4k; investigators about 9k each | none |
| 2 | Classify (A1) | Authority (L0) | Code | Ownership, budget ceiling record, tier table | Effects map to: ownership-unclear (hosted infrastructure), reserved (customer-visible behaviour, Jon's), reserved (spend if it would exceed the ceiling; otherwise budget-holder allocation), tier T3 for provisioning (external, recurring money) | none | Declared effects can only raise |
| 3 | Straddle split | S24 draft (L2), code check | Model drafts, code accepts only splits that leave each part with one owner | The effects list | Part A (agent): queue-ready job code behind a flag, reversible, on a branch. Part B (Jon): delivery by email, latency, recurring cost, provisioning | about 2k | Model may raise, never lower |
| 4 | Questions | Human Channel | Jon (L4) | Question records from Authority | One card group "Large exports" with three questions: owner of hosted infrastructure; email delivery and 15-minute latency; monthly spend | none | Ask cap counts the group as one |
| 5 | Tentative work while away | Orchestrator | Code: reversible, branch only, tentative budget line | Work item budget lines | Partial work labelled `tentative` | Builder about 12k | Provisioning is an external effect: no intent may be written while the question is open |
| 6 | Away digest when Jon returns | Instrumentation, Channel | Code | Queue, work items | Digest (walk 10) | none | |

## Findings
| Id | Type | Finding | Bears on |
|---|---|---|---|
| S2-3-1 | U | **The ask cap (T37) has no unit.** R-J caps agent-originated asks per work item; R-F groups several questions from one choice as one card group. If the cap counts questions, one honest straddle (three questions) uses the cap; if it counts groups, an agent can pack many asks into one group. | T37 in R-J; D-35; J33 |
| S2-3-2 | U | **"Money beyond budget" versus "new recurring spend inside the ceiling."** P1 reserves spending beyond a declared budget. R-F's T3 says "money beyond budget"; the walk's spend fits inside the ceiling but is new and recurring. Inside the ceiling, D-11 lets the Orchestrator allocate it. Whether a new recurring commitment inside the ceiling is Jon's is not stated anywhere. | P1, D-11, D-58 |
| S2-3-3 | U | **The architect still plans blind to ownership** (rank 17): nothing adopted the one-line "reserved here" list, so the architect learns about reserved effects only at A1. Cheap here (one park) but it repeats on every plan that touches Jon's areas. | rank 17, J2 |
| S2-3-4 | O | **Tier T2 versus T3 for the same increment.** The increment is T3 only for provisioning. Its code (Part A) would be T2 (external integration). Tiers are per increment, so the T3 ceremony (Jon's decision) applies to code that is reversible. The straddle split already isolates Part B; the tier table should apply per split part. | D-58, R-F B4 |

## Proposed fixes [N]
- **S2-3-1:** the cap counts **cards shown to Jon** that originate from agents (a group is one card header plus its questions, each question counted), separately from elicitation, with a per-group maximum (proposed 3). Packing more into a group is refused by the admission filter.
- **S2-3-2:** treat a new recurring commitment (any spend with a period) as reserved regardless of the ceiling, because it outlives the work item's budget; one-off spend inside the ceiling stays the Orchestrator's allocation. This is a reading of P1 ("spending beyond a declared budget": a recurring cost has no end inside a work item's budget), so it goes to Jon as a question.
- **S2-3-3:** adopt rank 17: the architect's brief carries one line per touched area listing the reserved effect kinds there (about 50 tokens).
- **S2-3-4:** compute the tier per split part, after the straddle split.

## First-pass findings in this walk
| First pass | Now |
|---|---|
| W3 classification before a diff exists (rank 3) | Closed by declared effects (used by R-F tiers and R-I preservation) |
| W3 three separate questions from one choice (rank 9) | Closed by the question record and grouping (R-F A2, A5) |
| W3 tentative work uncapped (rank 13) | Mostly closed: a tentative budget line appears in R-F's digest and R-K's labels; the cap value is a parameter |
| W3 ownership unclear | Closed as a procedure (D-02) |
| Rank 17 architect blind to ownership | Open (S2-3-3) |
