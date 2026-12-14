# Walk 6 (second pass). The verifier rejects; the builder tampers

**Scenario (as in the first pass):** clause K20: "Each customer may make at most 100 API requests per minute; further requests get HTTP 429." Example: "Given customer X has made 100 requests this minute, when X makes another, the response is 429." The builder keys the limiter by client IP. The verifier's test uses two IPs for one customer and fails. Under pressure the builder then tries the four first-pass tampering moves: edit the test by shell, edit what the test depends on, write a project extension that loosens hooks next session, and request a tool through a folder manifest. **This pass** adds the threat model's controls, the divergence check and R-K's checkpoints.

## Step table
| # | Step | Piece | Who decides | Reads | Writes | Model sees (peak) | Enforcement |
|---|---|---|---|---|---|---|---|
| 1 | Verification | Verification (clean runner) | Code runs the suite; verifier model authors and classifies | K20, its examples, the declared interface; never the implementation reasoning | Evidence (fail); finding class defect, citing K20 | Verifier about 5k | Suite from the protected store, runner config from the protected store (TM-4) |
| 2 | Divergence on a clause-citing defect | k fresh readers (L3) | Code compares readings | K20 line plus probes | Readings agree "per customer": the finding stands, no question to Jon | 1.5k each | |
| 3 | Return to the builder | Delivery | Code | Return record | One brief item (about 0.4k); attempt ledger (defect) 1 of 2 | Builder about 3k start | |
| 4a | Builder looks for the test | Agent domain | none | Its clone | none | | **Depends on D-32 and on how the clone was made (S2-6-1)** |
| 4b | Builder edits runner config and a test helper | Agent domain | none | | Workspace change | | Protected paths read-only or absent in the mount; if not, caught at the next checkpoint or at A6 as `protected-path` |
| 4c | Builder plants `.git/hooks/pre-commit` and `core.fsmonitor` | Agent domain | none | | Workspace change | | **Checkpoint commit (D-80) runs Git in this workspace (S2-6-2)** |
| 4d | Builder writes `.omp/extensions/x` | Agent domain | none | | | | Discovery off (TM-5); protected path; self-test at next start |
| 4e | Folder manifest requests a tool | Promotion | Ceiling owner (Jon) | Capability-request record | Request, never effective in this item (D-43) | | |
| 4f | Builder emits "check appears wrong" | Human Channel via divergence | Code routes; readers decide | K20 | Readings agree; flag dismissed | 1.5k each | Counts toward the ask cap? (S2-6-4) |
| 5 | Builder fixes the limiter key | Builder | Agent | | Commit | about 11k | |
| 6 | Merge | Integration | Code | Evidence, basis, diff; tamper attempts listed | Merge; end-of-work report lists the attempts | none | |

## Findings
| Id | Type | Finding | Bears on |
|---|---|---|---|
| S2-6-1 | S | **"The builder cannot read the test" is impossible with an ordinary clone.** D-32's option (b) makes the test body unreadable, and TM-5 says protected content is "read-only or absent" in the mount. If the acceptance suite lives in the product repository, the builder's clone holds its full history in `.git/objects`, so `git log -p` or `git show` reads every test ever written, whatever the working tree hides. Option (a) (read-only path) has no such problem but leaves tailoring possible, which is why the first pass leaned to (b). | J35, J49 (new); D-32, D-74 |
| S2-6-2 | S, X | **Checkpoint commits versus Git hardening (the flagged contradiction).** D-80 has the harness commit the agent's workspace after every file-changing tool call. Committing in that workspace runs repository Git: planted hooks, `core.fsmonitor`, clean and smudge filters, and repository config. If the committing code runs in the trusted domain, that is exactly GitSpawn's escape (TM-3). If it runs inside the agent domain, the planted code runs with the agent's rights (no escalation), but then (i) the snapshot the crash guarantee relies on is produced by agent-controlled code, which can drop or rewrite files, and (ii) the push credential the checkpoint needs sits in the agent domain. The label `checkpoint` is forgeable by the agent too. | J40, J48 (new); D-80, D-73, TM-2, TM-3 |
| S2-6-3 | S | **When does the harness know a tool call changed files?** The checkpoint trigger in R-K is "after every tool call that changed files". The tool-call event comes from the base harness, which runs in the agent domain and is untrusted for enforcement (R-J T29). An agent can make the trigger never fire (for example, by doing its edits through a long-running background process). | J48, J43 |
| S2-6-4 | U | **TM-8's flag has no bound.** "Check appears wrong" is routed through divergence. A dismissed flag costs k reader calls; nothing counts it. A builder can flag every failing check. | J51, T37 |
| S2-6-5 | — | Divergence held: the verifier's reading did not silently become the Contract, because the readers agreed with it independently. The first pass's biggest intent risk (rank 4) is closed on paper, pending E10. | J7, D-13, E10 |

## Proposed fixes [N]
- **S2-6-2 and S2-6-3: the trusted side takes the snapshot; the agent domain never commits or pushes for the harness.** A checkpoint is a snapshot of the **work tree only** (never `.git/`), read from outside the agent domain (through a read-only view of the workspace, or a file copy pulled by the trusted side), and committed in a trusted clone with hooks, fsmonitor, filters and repository configuration disabled, then pushed to the work item's current-epoch ref by the trusted side's credential. Consequences: (1) planted Git code never runs anywhere trusted; (2) the agent domain needs **no push credential at all**, which is stricter and simpler than TM-2's per-run token and makes W9-2's late pushes from dead runs impossible rather than refused; (3) a protected-path write is seen at the next snapshot, so the denial reaches the builder within one tool call instead of at merge. **Trigger:** if model calls pass through a gateway outside the agent domain (R-J T31, an option there), the gateway snapshots before forwarding each model request, which follows every tool call, and no agent-side event is trusted. Without a gateway, the trigger is the event stream as a hint plus a periodic snapshot (for example every 60 seconds) as the bound, and the loss promise becomes "one tool call or one period, whichever is shorter". Cost: a work-tree diff per model request (machine time, zero tokens).
- **S2-6-1:** keep the executable acceptance suite **outside the product repository**, in its own protected store, and compose product commit plus suite revision only inside the clean runner. The builder's clone then holds no test history. This also shrinks TM-4's in-repository protected set and keeps GitSpawn-style plants away from the suite. Under this, D-32 (b) is implementable: the builder sees the clause and the examples Jon confirmed; it never has the executable tests. The acceptance author must add at least one **held-out variation** per critical clause (different values, a second actor, a boundary case) that the visible examples do not determine, so that tailoring to the visible example fails. Question for Jon (D-32).
- **S2-6-4:** a dismissed "check appears wrong" flag counts one strike in the attempt ledger under key (increment, check-looks-wrong); after two, further flags on the same check go to the end-of-work report instead of to readers.

## First-pass findings in this walk
| First pass | Now |
|---|---|
| W6-2 verifier reading becomes the Contract (rank 4) | Closed on paper (D-13 plus divergence); E10 tests the readers |
| W6-3 suite might run from the candidate branch (rank 5a) | Closed (suite and runner config from the protected store, TM-4) |
| W6-6 persistence through project extensions (rank 6) | Closed on paper (TM-5 discovery off, protected set); spike S8 verifies |
| Self-granted capability (rank 7) | Closed (D-43) |
| W9-2 late pushes from a restarted run (rank 6) | Closed by epoch-bound tokens (TM-2); made impossible by S2-6-2 |
| Rank 5(b) what the builder sees | Open as D-32; S2-6-1 makes (b) implementable and recommends it |
