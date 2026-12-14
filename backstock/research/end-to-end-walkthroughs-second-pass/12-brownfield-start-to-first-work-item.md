# Walk 12 (new). Brownfield start on an existing repository, through its first work item

**Scenario:** R-I's worked example with every other proposal applied: a .NET and Angular billing app, a 160-line AGENTS.md, CI with build, tests and lint, branch protection requiring CI, CODEOWNERS `* @jon`, six ADRs, about 900 commits. First work: "Add CSV export endpoint" (TK-112) in `src/Billing/Export/**`.

## Step table
| Stage | Piece | Who decides | Reads | Writes | Model sees (peak) | Enforcement |
|---|---|---|---|---|---|---|
| S0 Safety floor | Enforcement | Jon as harness owner (defaults shipped) | Isolation profile, base-harness profile (TM-5), protected-set patterns (TM-4), queue rule, role ceilings, reserved list | About 10 `rule` records; self-test passes | none | Trusted domain up first (TM-1) |
| S1 Inventory | Records, harness code | Nobody: facts | Repository at one pinned commit, **through a clean trusted clone** (TM-3); host settings read back (TM-12) | Intake manifest (41 statements from AGENTS.md, 6 ADRs, 3 required checks) | none | No repository Git hooks or config run |
| S2 Screen and sort | Code, then one throwaway model per file (L2, proposes only) | Code checks; stricter owner on doubt | One file at a time | 14 F1 facts, 6 F2 rules (taint `harness`), 15 F3 proposed decisions, 5 F4 recommendations, 1 F5 dropped | about 4k | Model may only propose a class |
| S3 Area map | Investigators | Plan (agent) | Directory tree, co-change, CODEOWNERS | 7 `area` records, status proposed | about 6k each | |
| S4 Ownership | Human Channel | Jon | Area list with evidence | 7 ownership records (6 as recommended, Infrastructure moved to agent) | Draft about 3k | Protected class |
| S5 First Contract | Elicitor rounds, Channel | Jon | Inventory facts as recommendations | Preservation clause; stack records (.NET and Angular constraints, ORM current choice); 12 project catalogue dispositions; Export: invariants (C-EXP-03 and its example), wanted changes, the defect-correction card (S2-1-1); 3 conventions accepted by P2, 1 offered as "ratchet or retire" | Elicitor about 4.5k | H1 to H8 for Export |
| S6 Readiness | Code | L0 | About 22 records for TK-112's areas | none | none | Minimum viable set |
| TK-112 tier | Authority | Code from declared effects | Declared effects: new public endpoint, no schema change | **R-F B4: "public interface" makes it T2** (two alternatives, evidence for each assumption, independent challenge, rollback plan) | none | |
| TK-112 brief and build | Delivery, builder | Agent | Floor, C-EXP-03 (48 tokens), preservation clause (25), 3 conventions (90), test command fact (15) | Commits via trusted snapshots | Brief about 2.4k; builder peak about 12k | Old instruction files not loaded (TM-5) |
| TK-112 merge | Verification, Integration | Code | Acceptance suite (separate store), existing tests | Evidence, merge | Verifier about 5k | Clean runner |

Jon's time to the first build: 7 ownership cards, about 18 Contract cards, about 10 Export cards; roughly 35 cards and 30 minutes [I]. No context above about 6k during bring-up.

## Findings
| Id | Type | Finding | Bears on |
|---|---|---|---|
| S2-12-1 | S | **Existing tests carry the preservation clause, and the agent can edit them.** R-I makes existing tests plan-owned regression checks and the preservation clause's evidence. They live in the product repository, outside the protected set (TM-4 covers runner config, helpers and the acceptance suite, not ordinary tests). A builder can weaken an assertion alongside the behaviour change it hides, and the regression gate then passes on the candidate's own tests. This is the "gaming" threat (R-J's top threat) through the preservation path. | J54 (new); D-63, D-74 |
| S2-12-2 | O | **Adding a public endpoint is tiered as consequential.** R-F's T2 trigger "public interface" catches an additive, unreleased endpoint, so the first routine feature of a brownfield start pays the T2 ceremony (two alternatives, evidence per assumption, challenge, rollback plan). The risk T2 exists for is breaking callers, which an addition before release does not do. | J65 (new); D-58 |
| S2-12-3 | X | **Where Jon's named invariants live.** R-I moves "tests that Jon names as protecting an invariant" into the protected set. If the acceptance suite moves out of the repository (S2-6-1), those tests either move out too (changing how developers run them) or are duplicated as characterization checks authored independently. | J35, J49; D-67 |
| S2-12-4 | — | **The separation between found text and authority held:** the F5 line ("agents may merge their own PRs") never reached a record above proposed; F2 gates kept enforcing from the first minute; no context loaded the 160-line file (about 2k tokens saved on every request). | D-62, D-70 |
| S2-12-5 | — | **Order matters and holds:** S0 must come before S1, because S1 reads an untrusted repository and needs the clean-clone rule (TM-3) and the trusted domain (TM-1) already in force. R-I's table already puts S0 first; this pass adds the reason. | TM-1, TM-3 |

## Proposed fixes [N]
- **S2-12-1: run the base's tests against the candidate.** At A6, besides the candidate's own tests, the gate runs the test files as they were at the increment's base (main at admission, taken from the trusted clone) against the candidate code. A base test that now fails is either a regression (return, class test) or an intended behaviour change, which must already be a declared effect naming that test; a declared change in a user-owned area is classified by ownership as before. Deleting or weakening a test then cannot hide a regression. Cost: one extra test run per merge, machine time only.
- **S2-12-2:** "public interface **changed or removed**" is T2; "public interface **added**" is T1 until the first release that includes it, after which changing it is T2.
- **S2-12-3:** invariants Jon names become characterization checks authored independently into the acceptance store (as R-I already proposes for recovered behaviour); the existing repository tests stay where they are and are covered by S2-12-1.
