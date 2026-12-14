# Walk 4 (second pass). An Intent amendment while work is in flight

**Scenario (as in the first pass):** clause K3 says "exports are CSV". Item A is mid-way through the CSV writer (basis cited K3, K5). Item B is on the settings page (cited K7). Increment C merged yesterday: invoice export including the customer email column (cited K3). Jon writes: "Exports should be CSV or JSON. And never include email addresses unless the admin ticks a box." K3 gets a new revision; a new clause K12 (personal-data opt-in) appears.

## Step table
| # | Step | Piece | Who decides | Reads | Writes | Model sees (peak) | Enforcement |
|---|---|---|---|---|---|---|---|
| 1 | Jon's message enters the amendment path | Human Channel, Elicitation | Jon | K3@1 | Drafted K3@2 and K12@1; one combined confirm card each (critical: data) | Drafter about 2k; readers 1.5k each | Contract writable only through the gated route |
| 2 | Change feed hint | Records | Code | Accepted K3@2, K12@1 | Hint to Orchestrator (R-C R7) | none | Correctness waits for act points |
| 3 | A: park at the next boundary | Orchestrator | Code | A's basis; scope queries re-run at new W | Boundary after the current tool call; checkpoint; A's run ends (outcome: `superseded` per D-07, or `interrupted`?) | none | Epoch raised |
| 4 | A: resume | Orchestrator, Delivery | Code applies the resume rule | Resume rule (R-K §5) | **Per R-K: M3, so restart from findings, discard code. Per D-07: resume fresh from the clause diff, keeping the checkpoint** | New builder about 2.6k start | |
| 5 | B: unaffected | none | Code | B's scope result unchanged (M1) | nothing | none | |
| 6 | C: on main, affected by K12 | Verification, Integration | Code marks C needs-re-verification; releases in Export blocked (D-07) | C's evidence basis | Re-verification fails on K12 | Verifier about 5k | Effect intents for releases in Export refused |
| 7 | C: what happens after the failure | Integration | **Per R-K §9: a failure found by re-verification after an amendment is a revert trigger (V1, without Jon). Per D-07 and rank 12: C stays on main and a fix work item gets priority** | | | | |
| 8 | Acceptance re-authoring | Acceptance author | Agent drafts; Jon confirms the critical example | K3@2, K12@1 | New checks; old checks stale by basis | about 3k | Protected set |

## Findings
| Id | Type | Finding | Bears on |
|---|---|---|---|
| S2-4-1 | X | **Restart from findings (R-K) versus resume from the clause diff (D-07).** R-K's resume rule discards code whenever the basis check is M3 ("restart from findings ... not its code"), and labels such work `stale`, never adoptable. D-07 (round 8 J5) resumes affected work fresh from the clause diff, which keeps the code. In this walk the amendment only adds JSON; A's half-built CSV writer is still correct. R-K's rule throws it away, which is round 8's "reset" failure mode that R-K itself cites. | J5, J43, J52 (new); D-07, D-80, D-11 |
| S2-4-2 | X | **Revert first (R-K) versus keep on main (D-07).** R-K lists "an amendment" among the detections that trigger revert-first. D-07 says merged work the change affects stays on main marked needs-re-verification. Reverting C removes a correct invoice export (correct for the intent it was verified against) to fix a column the new clause forbids. | J46, J52; D-07, D-83 |
| S2-4-3 | U | **Which outcome ends A's run.** Round 8 says `superseded` (intent moved); R-K adds `interrupted` (crash). A boundary stop for an amendment is neither a crash nor a goal change. The outcome matters because routing and the attempt counters key off it. | D-11, J43 |
| S2-4-4 | O | **Three resume paths that are one.** Park-and-resume after Jon answers (P3), resume after an amendment (D-07), and resume after a crash (R-K) each rebuild a fresh context from records with a bounded extra block. They are specified in three proposals with slightly different blocks (clause diff; resume block; none). | J43, J5, P3 |

## Proposed fixes [N]
- **S2-4-1:** one resume rule for every resume. On M3, the partial work is labelled `stale` and is **adoptable by the architect's recorded decision** (adopt `ref@commit` with the clause diff as basis), not discarded by default. Adopted code goes through the full gate anyway (evidence binds to the commit), so adoption carries no verification risk; it only saves rework. Default for a purely additive diff (new clause, widened option): adopt; for a removing or reversing diff: restart from findings. The architect makes the call (agent-owned), plain code supplies the diff class.
- **S2-4-2:** revert-first applies only when main fails against the **same** clause revisions its evidence was bound to (a gate failure on main, or a defect finding at the same basis). A failure caused by a later amendment is new work: a fix work item with priority in the area, with main marked needs-re-verification and releases blocked meanwhile (D-07, rank 12). Remove "an amendment" from R-K's revert triggers.
- **S2-4-3:** a boundary stop caused by a record change ends the run with `superseded` (cooperative flag set); `interrupted` stays for crashes and lost hosts only. Both route to the one resume rule.
- **S2-4-4:** one **resume brief** for all three: the normal brief at the current watermark plus one bounded block holding whichever of these applies: the clause diff (amendment), the answer (park), the last failure and the diff pointer (crash), and the budget remaining. One cap (about 1k) for the block.

## First-pass findings in this walk
| First pass | Now |
|---|---|
| W4 clause stamps miss new clauses (rank 19) | Closed (phantom rule); S2-2-3's result-equality keeps it precise |
| W4 boundary undefined (rank 12) | Closed: after the current tool call (D-07 and R-K agree) |
| W4 suspect semantics (rank 12) | Closed: blocks releases and deployments in the area, not merges (D-07) |
| W4 failed re-verification has no route (rank 12) | Contradicted by R-K's revert trigger; S2-4-2 |
| W4 Jon's own edits bypass the path (rank 12) | Closed by D-35's "still holds?" check plus one amendment path |
