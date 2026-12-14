# Walk 13 (new). A crash and resume in the middle of an increment

**Scenario:** WI-401, increment 2, builder at tool call 23 (eleven files changed so far, last test run failing on one case). Two variants: (a) the agent's container dies and the trusted domain survives; (b) the whole host dies, trusted pieces included, and restarts ten minutes later. Snapshots are taken by the trusted side (S2-6-2).

## Step table, variant (a)
| # | Step | Piece | Who decides | Reads | Writes | Model sees | Enforcement |
|---|---|---|---|---|---|---|---|
| 1 | Container dies | none | | | Last snapshot was after tool call 22 (tool call 23 was a read) | | |
| 2 | Lease expires | Orchestrator sweep | Code | Lease, last renewal | Conditional write: epoch 4 to 5; termination record `interrupted`, cooperative false | none | Records rejects epoch-4 writes from now on (M4) |
| 3 | Revoke | Enforcement | Code | | Epoch-4 ref frozen; no agent credential to revoke (S2-6-2) | none | |
| 4 | Resume rule | Orchestrator | Code | Basis check at current W: M1 (unrelated churn only); attempt ledger (crash) 1 of 2 | Decision: resume | none | |
| 5 | Workspace | Trusted side | Code | Epoch-4 ref at snapshot 22 | Epoch-5 ref from it; fresh container from that commit | none | |
| 6 | Resume brief | Delivery | Code | Work item, records at current W | Normal brief plus resume block: diff pointer since increment base, last failure (the failing test name from the agent's own run? see S2-13-2), budget remaining | **about 2.9k at start** | Never a transcript (I1) |
| 7 | Builder continues | Builder | Agent | Re-reads the changed files it needs | Commits through snapshots | Peak about 11k again; about 6k of re-reading repeated | |

## Variant (b): the trusted side restarts too
Every piece restarts on its one start path (crash-only, RR2) and reconciles from Records and the host's refs. While Records was down, no lease could be renewed. On restart the sweep sees every lease expired, including those of runs whose containers on other hosts kept working, and interrupts all of them.

## Findings
| Id | Type | Finding | Bears on |
|---|---|---|---|
| S2-13-1 | R | **Resume is an act point that the act-point table does not list.** R-K checks the basis "at the resume act point"; R-C's table has A1 to A8, and A2 (issue a brief) "pins W, nothing to check". The resume needs a check of the old run's basis against the current watermark to choose resume, restart or escalate. | J43, J63 (new); R-C §2.3 |
| S2-13-2 | U | **The resume block's progress section is empty mid-increment.** R-K derives met and unmet sub-items "from evidence, never from notes". Evidence comes from verification, which runs after execution, so inside an increment nothing is met yet, and the builder's own test runs are agent claims. The useful content is the diff pointer and the last failure; the last failure is only known if a trusted piece observed a test run. | J43, R-K §5 |
| S2-13-3 | S | **Where the lease wrapper runs.** R-K's wrapper renews the lease "while the process lives" and is "harness code around the agent process". If it runs inside the agent domain, the agent can keep a dead-looking run alive or let a live one lapse; R-J's trusted domain is not mentioned in R-K. | J43, J38; TM-1 |
| S2-13-4 | X | **A store outage interrupts every live run (variant b).** Leases need Records to renew; when Records returns, all leases have expired at once and every live run is fenced and resumed, losing at most one tool call each but repeating every context. With several hosts this turns one outage into a fleet-wide restart. | J43; R-K §4 |
| S2-13-5 | — | Invariants I1, I2, I3, I11 and I13 held on paper: no transcript entered the resume brief; state came from Records plus refs; the old epoch could not write; nothing marked the item done; recovery cost zero model tokens apart from the resumed work. | R-K §12 |

## Proposed fixes [N]
- **S2-13-1:** add **A9 Resume or re-admit** to the act-point table, owned by Authority and the Orchestrator: re-run A1's classification and the old run's scope queries at the current watermark; M0 to M2 resume, M3 applies the one resume rule (S2-4-1), M4 cannot occur (the new epoch is being created). Parked work resuming after Jon's answer uses the same act point.
- **S2-13-2:** the resume block holds only: the diff pointer, the last failure observed by a trusted piece (snapshots plus a gateway or runner observation; otherwise none), and budget remaining. Sub-item status appears only between increments. Cap stays about 1k; typically it is a few hundred tokens.
- **S2-13-3:** the lease wrapper runs in the trusted domain and observes the agent's container from outside (liveness of the container, plus model traffic at the gateway if there is one). Nothing in the agent domain renews a lease.
- **S2-13-4:** the lease clock counts only time during which Records accepted writes; after an outage, each lease gets a grace period of one renewal interval before it can expire. Runs that are still alive renew in that window and keep their epoch.
