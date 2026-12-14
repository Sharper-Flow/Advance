# Walk 11 (new). A crystallized step promoted to code, then demoted

**Scenario:** slot S02, "is this a fact to look up or a decision to ask?", runs as a bounded model call (L2, agent-owned, about 2k to 3k per call) before each elicitation question is admitted. Over a pilot month it ran about 300 times. Its output agreed with a simple rule ("the question cites an investigation whose finding answers it: fact; otherwise decision") in 97% of calls, and downstream signals (Jon's "Wrong question" answers, later investigator results) agreed with the rule at least as often as with the model. Under D-47 this is the first form of self-evolving orchestration: replace the model step by code through the promotion gate, with a demotion trigger [P R-D]. Six weeks later the catalogue gains a new kind of item (pure preferences with no investigation possible) and the rule starts misfiling.

## Step table
| # | Step | Piece | Who decides | Reads | Writes | Model sees | Enforcement |
|---|---|---|---|---|---|---|---|
| 1 | Consistency report | Instrumentation | Code | S02 calls, outputs, downstream signals | Report: agreement 97%, window, labels used | none | |
| 2 | Crystallization proposal | Architect on the harness's own editable layer | Agent drafts | Report, slot inventory | Code for the rule (merged dark, inactive); a **slot-assignment record** "S02: implemented by rule v1; demotion trigger: shadow disagreement above 5% over 100 calls, or any rise in Wrong-question answers on rule-filed items" | about 6k | |
| 3 | Regression gate | Verification (L1) | Code | Labelled window | Evidence: rule reproduces labels without the model | none | Deterministic |
| 4 | Approval | Promotion (A7) | Independent agent approval (P2); Jon only if the slot were in the authority path (D-47, D-78) | Proposal, evidence | Slot assignment accepted | Approver about 4k | Crystallized code may not enter a trusted piece (D-78) |
| 5 | Running as code | Elicitation | L0 | Question records | Triage labels; 1 in 20 calls also runs the model in shadow | Shadow call 2.5k, 5% of calls | |
| 6 | Drift | Instrumentation, then Promotion | Code | Shadow disagreements 9% over 100 calls | Demotion: the slot assignment is superseded back to the model, automatically | none | Moving a slot back up the ladder needs no approval |
| 7 | In-flight work | Orchestrator | Code | Work items pinned to an orchestration version (R-K §4) | Next S02 call uses the model | none | |

## Findings
| Id | Type | Finding | Bears on |
|---|---|---|---|
| S2-11-1 | U | **Nobody governs the harness's own editable layer.** D-78 sends changes to trusted pieces to Jon, and D-47 sends anything in the authority path to Jon. A crystallized step lives in the Orchestrator or Elicitation, which are editable. Which Intent Contract, ownership records, queue and approval route apply to TurboGoost changing its own editable code is not written anywhere. Without it "through the promotion gate" has no gate to go through: C8 promotes records, and code reaches a branch through a work item. | T19, J61 (new); D-47, D-78 |
| S2-11-2 | X | **The demotion trigger depends on a fail-open piece.** Drift is detected from Instrumentation's measurements; Instrumentation fails open by design (R-C). If it lags or stops, the crystallized rule keeps running unwatched, which inverts the ladder's safety rule (errors should push decisions up, never leave them low). | J61; R-C piece 13; D-47 |
| S2-11-3 | U | **Pinning versus slot switches.** R-K pins in-flight work to the orchestration version it started under. If a slot's implementation is part of that version, a demotion does not reach in-flight work; if it is not, the pin is narrower than R-K's text implies. | J43; R-K §4 |
| S2-11-4 | O | **Crystallization does not move the leading measure.** S02's 2k to 3k context is well under the elicitor's 4.5k, so replacing it by code leaves the peak where it was. It saves total tokens (about 0.75M here), latency and variance, and it makes behaviour auditable. Those are real, but secondary to the agreed measure [A §11]. | T19; D-47 |
| S2-11-5 | — | **The ladder's asymmetry held:** promotion needed evidence and an independent approval; demotion was automatic, because it moves a decision up the ladder, which the ladder always allows. | D-19 |

## Proposed fixes [N]
- **S2-11-1:** treat the harness's editable layer as a project like any other: its Intent Contract is owned by Jon, its trusted pieces are a protected area whose changes are reserved (D-78), and its editable layer is an agent-owned area whose changes go through ordinary work items, independent approval (P2) and the queue. A crystallization is a work item there plus a slot-assignment record promoted at A7. The code ships dark; the record switches it on; superseding the record switches it off.
- **S2-11-2:** a dead-man rule in the slot assignment itself: if no monitor result has been recorded within its window, the assignment lapses and the slot reverts to the model at its next call. Checking the lapse is one timestamp comparison at the slot's call site, in plain code, not in Instrumentation.
- **S2-11-3:** pinning covers workflow structure (steps, order, gates); slot implementations are looked up per call from the current slot-assignment record and cited in the output's basis.
- **S2-11-4:** defer building crystallization machinery (consistency reports, shadow sampling, slot-assignment records) until the pilot shows a slot with high call volume; keep it as the research form of self-evolution, with E7's crystallization arm as the test.
