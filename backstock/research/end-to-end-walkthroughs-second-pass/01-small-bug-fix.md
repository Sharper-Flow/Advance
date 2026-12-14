# Walk 1 (second pass). A small bug fix in a brownfield, user-owned area

**Scenario (as in the first pass):** the invoices page's date filter excludes invoices dated on the end date; the UI label says "to (inclusive)". Cause: an exclusive upper bound in one query helper. Fix: one line plus a regression test. **Changed starting state:** the repository came up through brownfield bring-up [P R-I], so a preservation clause exists ("existing observable behaviour and passing tests are preserved unless a work item or clause says otherwise", owner Jon), the Billing area is user-owned for customer-visible behaviour, and the trigger is an issue Jon relayed (D-72 recommends that outside parties cannot start work; the issue text is still external).

## Step table
| # | Step | Piece | Who decides | Reads | Writes | Model sees (peak) | Enforcement |
|---|---|---|---|---|---|---|---|
| 0 | Intake | Orchestrator | Plain code creates the work item; Jon's relay is the trigger | Issue text (taint `external`) | Work item WI-201: trigger pointer, taint external, goal empty, state `intake` | none | D-42: trigger text cannot set scope or basis |
| 1 | Investigate | Investigator (L2, agent-owned) | Agent | Issue quoted as evidence; repository read-only | Finding F-1 (cause, file, line), taint external because its input was | 1.3k + issue 0.3k + 3 reads 6k + 1 test run 1k: **about 9k** | No workspace write, no egress beyond reads (Rule of Two) |
| 2 | Architect | Architect (L2) | Agent drafts goal, basis, declared effects | F-1; Billing area record; the one-line "reserved here" list (if adopted, rank 17) | Increment I-1 with declared effect **customer-visible behaviour change** (results now include end-date invoices); goal; basis candidates | 2.2k + finding 0.3k + plan excerpt 0.5k: **about 3k** | none |
| 3 | Admit (A1) | Authority (L0) | Plain code: ownership lookup on the declared effect | Ownership for Billing (user-owned: customer-visible behaviour), preservation clause, tier table | Classification **reserved (user-owned, behaviour change)** | none | Declared effects can only raise |
| 4 | Park | Human Channel | Jon | Question record built by code | Question Q-201 "Fix the end-date filter to match its 'inclusive' label?" | none | P3: only this item parks |
| 5 to 10 | Brief, execute, verify, merge, report | as first pass | as first pass after Jon answers | | Evidence, merge record, report line | Builder **about 11k** (tool output about 7k of it); verifier about 5k | Trusted-side checkpoints (see walk 13), gate from protected store |

## Findings
| Id | Type | Finding | Bears on |
|---|---|---|---|
| S2-1-1 | X | **The preservation clause turns every bug fix in a user-owned area into a question to Jon.** A defect fix changes existing observable behaviour. Under R-I §6 a behaviour change is a declared effect that "raises its classification to Jon when the area is user-owned". The first pass found the absurd park (W1-4) through the ownership procedure; the walkthrough fix (a `basis` naming "documented behaviour") does not rescue it, because under R-I the UI label and docs are found text with `external` taint and no authority until accepted. So the same absurd park comes back through a second door. | J53 (new); R-I Q2 (D-63); W1-4; rank 1 |
| S2-1-2 | U | **Who writes the work item's goal and basis.** Rank 1 says harness code writes the work item "from observable events", but goal and basis are judgments, and D-42 forbids the trigger from setting them. In this walk the architect drafted them; nothing says that is the rule or what checks it. | J30 |
| S2-1-3 | O | **Two tables answer "how much process does a small item get".** The first pass proposed a proportionality table (rank 16: which steps may be skipped); R-F proposed four readiness tiers (B4: what must hold before building). Both are fixed tables outside the editable layer computed from the same declared effects. Two tables can disagree. | T30, rank 16, D-58 |
| S2-1-4 | C | Peak unchanged at about 11k and still set by tool output, not the brief. No later proposal adopted paged reads or per-call output caps beyond D-08's calibration. | J21, rank 10 |

## Proposed fixes [N]
- **S2-1-1:** add one catalogue item per user-owned area at S5 (and in cold start once the area has code): *"When the code contradicts its own visible labels, messages or your accepted docs, may the agent correct the code without asking?"* Recommended answer: yes. A yes writes an ownership record for the slot `<area>.defect-correction` (agent-owned within the area); the classification then stays agent-owned for effects whose basis is a visible label or accepted doc, and the end-of-work report lists the correction under "notable decisions". Behaviour changes with no such basis still go to Jon. This keeps found text without authority (D-62) while letting an owner-accepted rule say what found text may be used for. Cost: one card per user-owned area.
- **S2-1-2:** the architect drafts goal and basis on the work item (L2, agent-owned); harness code checks that every basis entry is an accepted record, an existing test, or an owner-accepted slot such as the one above, and rejects external-tainted entries. A goal with no acceptable basis is a new behaviour and is classified by ownership.
- **S2-1-3:** merge rank 16 into R-F's tiers: one table, with a "may skip" column (architect pass and elicitation check may be skipped at T0 below a size predicate; verification and the gate never).

## First-pass findings in this walk
| First pass | Now |
|---|---|
| W1-1 no work-item record | Mostly closed: fields now arrive from four proposals (see consolidated list in the findings proposal, appendix A); S2-1-2 remains |
| W1-2 who turns a trigger into a work item | Closed by D-42 plus S2-1-2's rule |
| W1-3 untrusted trigger text | Closed (D-42, D-72) |
| W1-4 acceptance basis when the Contract is silent | **Reopened as S2-1-1** by the preservation clause |
| W1-5 proportionality | Partly closed by R-F tiers; S2-1-3 |
| W1-6, W1-7 peak is tool output; investigators in M2 | W1-7 closed (plan 11a); W1-6 open |
