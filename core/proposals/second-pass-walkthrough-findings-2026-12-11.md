# Second-pass end-to-end walkthroughs: contradictions between proposals, closed and new joins, and what could be cut (round R-H)

**Status:** proposal for Jon from research round R-H. Nothing here is approved; no technology is selected; omp.sh appears only as the working assumption behind measured floor figures [A §11]. **Date:** 2026-12-11.
**Evidence:** fourteen paper walks (the eight first-pass scenarios re-walked, six new ones), a joins ledger and a simplicity audit in [backstock/research/end-to-end-walkthroughs-second-pass/](../../backstock/research/end-to-end-walkthroughs-second-pass/README.md). Finding ids (S2-6-2 and so on) point to the walk files.
**What was walked:** the design with **every** current proposal applied together, each D item in the tracker answered as recommended: record schema (R-A), first-pass fixes (R-B), piece contracts (R-C), model slots and decision ladder (R-D), grill-me flow and reports (R-F), gap finder, brownfield and cold start (R-I), threat model (R-J), crash recovery (R-K) and round 8.
**Labels:** [A §n] agreed; [P] existing proposal; **[N] new proposal from this round**; [E] external evidence; [I] inference; [O] open.

## 0. The answer in one screen
1. **The minimum-context goal held everywhere.** In fourteen walks no model saw more than about 12k tokens at once. Every peak was set by tool input and output (file reads, test runs), not by anything the harness delivers. Elicitation, bring-up, recovery and reports added no standing context. The only standing additions in the combined design are about 0.3k of agent-facing surface.
2. **The proposals do contradict each other, in eleven places.** The five already flagged are real, and three are worse than flagged. (1) The checkpoint commits run planted Git code. (2) "The builder cannot read the test" is impossible with an ordinary clone. (3) There are five or more retry counters, not two. (4) A bounce is described by four or five vocabularies, not two. (5) The floor was never measured on one version with the final tool surface. Six more contradictions are new. R-K reverts work that D-07 keeps on main, and discards code that D-07 resumes. The preservation clause sends every bug fix in Jon's areas back to Jon. Agent-owned area predicates can narrow the reach of Jon's clauses. "Critical" and "mandatory" are two predicates for one rule. The flaky-test re-run can be gamed.
3. **First-pass joins:** of the 23 ranked findings, 10 are now closed, 8 mostly closed, 4 still open (stale restatements, the architect blind to ownership, slots on mandatory records, read sets) and 1 partly contradicted (amendment mechanics). This pass adds **20 new joins, J48 to J67**.
4. **Every fix is small, plain code, and costs no context.** The largest is one change of placement: the trusted side, not the agent's workspace, takes checkpoints and pushes them. With that change the agent holds no credential at all.
5. **The design is simple for context, but not simple to build.** It has about twenty overlapping vocabularies, about twenty-five record types and a trusted code base that is no longer small. Section 4 proposes 4 merges, 5 cuts and 6 deferrals with named triggers. Two items are replaced and one rule is kept for later. No cut raises any model's context.

## 1. The five flagged contradictions: verdict and fix
| # | Flag | Verdict | Proposed fix [N] | Join |
|---|---|---|---|---|
| F1 | Harness checkpoint commits (D-80) versus Git hardening (TM-3) | **Real.** Committing in the agent's workspace runs planted hooks, `core.fsmonitor`, filters and repository config. If trusted code does it, that is GitSpawn's escape. If agent-side code does it, the crash guarantee rests on agent-controlled code and the push credential sits in the agent domain. The trigger ("after a tool call that changed files") also comes from the base harness's untrusted event stream | The trusted side snapshots the **work tree only** from outside the agent domain. It commits the snapshot in its own clean clone with hooks, filters, fsmonitor and repository config disabled, and pushes it to the current-epoch ref with its own credential. **The agent domain holds no push credential**, so late pushes from dead runs become impossible rather than refused. Protected-path writes are denied within one tool call instead of at merge. Trigger: a model-call gateway outside the agent domain (R-J T31's option) snapshots before forwarding each model request. Without a gateway, the event stream is a hint and a periodic snapshot is the bound. Machine time only | J48, J40 |
| F2 | What a builder sees of the acceptance check (D-32) | **Option (b) is not implementable as specified.** With the suite in the product repository, the builder's clone holds every test's history in `.git/objects` | Keep the **executable acceptance suite in its own protected store, outside the product repository**, composed with the product commit only inside the clean runner. The builder sees the clause and the examples Jon confirmed, never the tests. The acceptance author must add at least **one held-out case per critical clause** that the visible examples do not determine (a different actor, values or boundary). Without it, hiding the tests hides nothing. Recommended for D-32 | J35, J49 |
| F3 | Two retry counters (K verifier returns, N queue losses) | **Worse than flagged.** There are also R resumes, two invalidations before waiting, noise re-runs, TM-8 flags and repeated denials. They multiply, and nothing says whether a new epoch resets them; if it does, a crash loop escapes every bound but the budget | **One attempt ledger on the work item**, keyed by (increment, cause) and never reset by an epoch, resume or repair. One rule for every key: **two strikes, then one rung up** (builder, architect, Jon only for reserved or budget). The budget stays the only hard backstop; the numbers stay parameters set by X1 and X2 | J51 |
| F4 | One rejection payload, two classification schemes | **Worse than flagged:** walkthrough rejection classes, R-K causes, verifier finding classes plus TM-8, R-C mismatch classes, and perimeter denials | **One return record**, written by the harness and bounded to about 0.5k: `stage` (verify, queue, act point, perimeter, resume); one closed `class` list with each value owned by one stage; `cause` (self, other work, producer, noise, intent change); `route` derived by one table; `counter_key`; pointers and the basis diff. M0 to M5 stay as act-point results | J50 |
| F5 | omp version mismatch between measurements | **Real, and incomplete.** The floor (1.9k) is for omp 19.4.11 with four tools. The threat model read 19.5.1. The final surface (lookup, emit, TM-8 value, TM-5 profile) was never measured together | Measure the floor **per base-harness profile revision** (TM-5's profile record pins version and hash) as the first model-free step of pilot Block 0. Every context figure cites `profile@rev`. An upgrade (reserved, D-78) re-measures before use. Walks here use about 2.2k as an estimate | J62 |

## 2. Other contradictions and seams, ranked by how much rests on them
| Rank | Finding | Type | Proposed fix [N] | Join | Walk |
|---|---|---|---|---|---|
| 1 | **Restart versus resume, revert versus keep.** R-K discards code on any meaning change (M3) and lists "an amendment" as a revert-first trigger. D-07 resumes from the clause diff and keeps affected merged work on main. In walk 4 that would discard a still-correct CSV writer and revert a correct invoice export | X | One resume rule for crash, amendment and park. Stale partial work is **adoptable by the architect's recorded decision**: by default adopt when the diff only adds, restart when it removes or reverses. Adopted code is re-gated anyway. Revert-first only when main fails against the **same** clause revisions its evidence was bound to. Amendment-caused failures become priority fix work. A boundary stop is `superseded`; `interrupted` is for crashes only. One resume brief with one bounded block | J52 | 4 |
| 2 | **The preservation clause sends every bug fix in Jon's areas to Jon.** A fix changes observable behaviour; R-I raises such effects to Jon in user-owned areas; visible labels and docs are found text without authority, so they cannot serve as the fix's basis | X | One card per user-owned area at S5: "When the code contradicts its own visible labels or your accepted docs, may the agent correct the code without asking?" (recommended yes). A yes is an ownership record for `<area>.defect-correction`; other behaviour changes still ask | J53 | 1, 12 |
| 3 | **Existing tests carry the preservation clause and are agent-editable.** A builder can weaken a test beside the behaviour change it hides | S | At merge, also run the **base's** test files against the candidate. A failing base test must already be a declared effect naming that test, classified by ownership as usual | J54 | 12, 14 |
| 4 | **Agent-owned area predicates bound Jon's clauses.** Moving code out of an area's predicates stops delivery and, if checks are chosen by scope, verification of Jon's clauses there | S | Run the **whole** acceptance suite at every merge, so areas decide what a model is told, never what is checked. Add a lint: every path is in an area, and a path may leave an area holding user-owned clauses only by deletion or by joining an area with the same owner | J55 | 2 |
| 5 | **Flaky re-run can be gamed.** D-85 lets a fail-then-pass re-run through; a builder that makes a test nondeterministic gets about 75% through | S | A re-run pass counts only for a test with a flakiness record **on main**; otherwise it is a failure with cause self | J66 | 14 |
| 6 | **Feature and area are two scope hierarchies** (R-A's chain versus area records) | X | Scope by area only; "feature" becomes a label on clauses and work items. One Contract per project stays (D-39) | J56 | 2 |
| 7 | **Critical versus mandatory.** D-30 uses mandatory; H4 and D-40 use critical; the clause envelope has no critical field. Up to four cards per critical answer | X | One derived `critical` predicate (catalogue class success and proof, data and security, money, irreversibility, or marked by Jon) used by H4, D-30, D-40 and A9. One combined confirm card (wording plus example); the "which reading?" card only on a split | J58 | 2, 9 |
| 8 | **Lease wrapper location and store outages.** R-K's wrapper is unplaced relative to the trusted domain. A Records outage expires every lease at once and restarts the fleet | S | The wrapper runs in the trusted domain and watches the container from outside. The lease clock counts only time Records accepted writes, with a grace of one renewal interval after an outage | J67 | 13 |
| 9 | **Resume is an act point the table does not list** | R | Add **A9 Resume or re-admit**: re-run classification and the old scope queries at the current watermark; the M class chooses resume or the resume rule | J63 | 13 |
| 10 | **Invalidation storms from area growth.** Touch-based phantom checks restart work each time an area's predicates grow | C | Compare the **results** of scope queries at act points; only a changed result is M3 | J57 | 2 |
| 11 | **Harness self-governance is undefined,** so crystallization has no gate to go through, and its demotion depends on fail-open Instrumentation | U | The harness's editable layer is a project whose Contract Jon owns. Its trusted pieces are a protected area (D-78); its editable layer is agent-owned and changed through work items and P2. A crystallized step ships dark and a slot-assignment record switches it on, with a dead-man lapse back to the model | J61 | 11 |
| 12 | **The digest's action list comes from a fail-open piece** | X | "Answer now" and "Held" come from the question queue in Records; "Done while away" from Instrumentation, labelled with its own watermark | J60 | 10 |
| 13 | **The challenger has no input when the gap finder is absent** (H6 is hard; R-C forbids loading more) | X | Residue computed by code: items not decided, clauses without checks, open implication edges, divergence splits, plus gap-finder output when it ran; one area at a time | J59 | 9 |
| 14 | **Degradation to a cheaper tier contradicts fixed tiers (D-46)** | X | Exhaustion stops with a record; no degradation | J9 | 8 |
| 15 | **Tier triggers over-tier.** An additive, unreleased endpoint is T2; a straddled increment takes the T3 ceremony for its reversible code too | O | "Public interface changed or removed" is T2, "added" is T1 until released; tier per split part | J65 | 3, 12 |
Smaller items, fixed in the walk files: ask-cap unit (S2-3-1), new recurring spend inside the ceiling (S2-3-2, a question), who drafts a work item's goal and basis (S2-1-2), the last unechoed clause (S2-9-2), taint labels on recommended answers (S2-9-3), the unknown-outcome card's options (S2-10-3), the definition of "returned" for the digest (S2-10-2), a dismissed TM-8 flag counted in the ledger (S2-6-4), and the harness-taint origin rule that D-41 relies on (S2-7-3).

## 3. First-pass joins after this pass
Full table: [15-joins-ledger.md](../../backstock/research/end-to-end-walkthroughs-second-pass/15-joins-ledger.md).
- **Closed (10):** verifier reading (J7), effects outside records (T20, J13, J28, J29), self-granted capability (J36), human asks (J33), challenges and taint, untrusted triggers (J37), elicitation internals (J24), new-clause invalidation (J4), duplicated origin tagging (J8, J11), retention (J14).
- **Mostly closed (8):** work-item record (J30; this file's appendix A consolidates its fields), area indirection (J31), declared effects (J32; per-language checking deferred), acceptance mechanics (J35; D-32 now answerable), peak measure (J21, J22; output caps not adopted), queue rejections (J6), termination and budget (J9; degradation cut), proportionality (T30; merge the tables).
- **Open (4):** stale restatements (J34): require `basis` on restating records, as a promotion lint. The architect is blind to ownership (rank 17): one reserved-here line per touched area, about 50 tokens. Slots on mandatory records (J10): a lint at A7. Read sets (J20): left to experiment E6.
- **Contradicted in part (1):** amendment mechanics (J5), by R-K; rank 1 above.

## 4. Is the combined design still simple enough? Candidate cuts
Full audit: [16-simplicity-audit.md](../../backstock/research/end-to-end-walkthroughs-second-pass/16-simplicity-audit.md).
**Judgment [I].** For context, yes: nothing the harness adds sits in a model's context. For building and trusting it, no longer. The trusted side now holds most policy logic, and R-J's own residual risk says the trusted pieces must stay small because a bug there fails every guarantee at once. The spine is sound. The excess is overlapping vocabularies and machinery built ahead of need.
| Action | Items | Cost |
|---|---|---|
| **Merge** | One return record (K1); one attempt ledger (K2); one tier table with a "may skip" column (K3); one confirm card and one `critical` predicate (K4) | None found |
| **Cut** | `feature` scope level (K5); cheaper-tier degradation (K6); capture-recapture estimate (K7); report layout C (K8); per-run agent push tokens, replaced by trusted snapshots (K9) | Feature-wide clauses list their areas; some runs stop earlier |
| **Replace** | Base-harness pre-call hook spikes by the model-call gateway (K10); three deployable zones by two, with the Human Channel inside the trusted side (K11) | One more trusted component; the channel sits in the trusted unit |
| **Defer, with a trigger** | External-effect intents and receipts: v1 performs no external effects, so Jon or his pipeline deploys and publishes (K12). Crystallization machinery, until a high-volume slot appears (K13). Gap finder beyond catalogue and implication map, until E9 (K14). Right of way and revert chains, until E6 or X2 shows contention (K15). Pairwise conflict verifier, until E4 (K16). Interface parsers for every language, until E6 shows consumer breaks (K17) | Longer stalls under contention; more total tokens; manual deploys |
| **Keep for later** | Must-understand fields and backward-transitive readers stay a rule, built at the first schema change (K18) | None until then |
**Not cut**, because a walk needed each: the envelope and stamps, the scope resolver with areas, act points with result equality, the Human Channel, the separate acceptance store with held-out cases, base tests against the candidate, the trusted domain, protected set and base profile, the clean runner, resume from records, ownership lookup with declared effects, and coverage conditions H1 to H8.

## 5. Context, per walk (estimates [I], floor about 2.2k, see F5)
| Walk | Largest context | Where the peak comes from |
|---|---|---|
| 1 Bug fix | about 11k builder | Tool output (about 7k) |
| 2 Feature elicitation | about 8k | Investigators; elicitors about 5k |
| 3 Contract silent | about 12k builder (tentative) | Tool output |
| 4 Amendment | about 11k builder | Tool output; drafters about 2k |
| 5 Queue overlap | about 8k repair | Rejection payload about 0.5k |
| 6 and 14 Gaming | about 11k builder | Denials about 40 tokens each |
| 7 Stale rule | about 10k investigator | Fetched pages |
| 8 Budget | about 12k investigator | Benchmark output |
| 9 Elicitation round | about 6k | Investigators; elicitor about 4.5k |
| 10 Away digest | 0 for the digest | Built by code |
| 11 Crystallization | about 6k | Proposal drafting |
| 12 Brownfield | about 6k in bring-up; about 12k first build | Tool output |
| 13 Crash | about 11k after resume | Re-reading (about 6k repeated) |
No peak comes from the brief, the mandatory set, reports or recovery. The lever on the peak is still paged reads and per-call output caps (first-pass rank 10). They should be adopted as harness-enforced parameters calibrated in the pilot (D-50), not only measured.

## 6. What should change in documents this thread does not edit
For the thread that maintains them; each change stays a proposal until Jon answers.
- **Architecture plan:** Part 3 item 6 gets the separate acceptance store and held-out cases (D-32 recommendation). Item 7a gets trusted snapshots, A9, one resume rule and the store-outage grace. Item 9 gets "agents hold no credentials" and the gateway as the one trusted observer of model traffic. Item 2 gets the defect-correction card. Item 5 gets areas only, the `critical` predicate, and the restatement and slot lints. Item 8 gets crystallization deferred plus harness self-governance. Item 11 gets the floor per `profile@rev` and output caps enforced. Item 12 gets two zones, with a first slice without the gap finder or crystallization. Add a short Part on **v1 core versus deferred with triggers** (section 4). Part 1's "not yet figured out" gains "one record catalogue".
- **Completion tracker:**
  - Mark R-H done. Add joins J48 to J67. Mark J34, rank 17 and J10 still open, and J5 as contradicted by R-K until Q-H4 is answered.
  - D-32: recommendation (b) with the separate store and held-out cases.
  - Notes on D-07 and D-83 (one resume rule; revert triggers narrowed), D-73 and D-80 (no agent credentials; trusted snapshots), D-85 (flakiness on main), D-39 (areas only), D-04, D-30 and D-40 (one `critical` predicate and one card), D-58 (tier triggers), D-11 (no degradation; boundary stop is `superseded`), D-47 and D-78 (self-governance), D-63 (base tests against the candidate).
  - Section 9's five flagged items are answered here.
  - Add Q-H1 to Q-H11 as D items (suggest D-86 to D-96).
  - Experiments: E13 gains history-read, flaky-nondeterminism, area-narrowing and snapshot-tamper canaries. E14 gains a store-outage variant. X1 and X2 set the ledger numbers. E2 gains an area-growth case for result equality. Block 0 measures the floor per profile.
- **Architecture components and flows:** §4 is replaced by appendix A's catalogue. §2 and §3 add A9 and the snapshotter. §6 adds the gateway and the clean clone for snapshots. §3's base-harness requirement 2 (pre-call point) becomes optional if the gateway is adopted. §10 adds J48 to J67.
- **Other proposals (notes only):**
  - R-A adds the `area` kind, the `critical` derivation, and the basis and slot lints.
  - R-C adds A9, result equality and two zones.
  - R-F adds the residue definition, one confirm card, the digest split, the V3 cut, the tier triggers and the ask-cap unit.
  - R-I adds the defect-correction card, base tests, and invariants into the acceptance store.
  - R-J changes TM-2 to no agent credentials, and adds the snapshotter and flakiness canaries.
  - R-K adds the one resume rule, the narrowed revert triggers, the lease placement and grace, and the ledger.
  - Round 8 drops degradation.
- **Principles:** no change. Nothing here alters an agreement; Jon's answers would be recorded there with his message ids.

## 7. Questions that need Jon (each recommended answer is a proposal)
Reply "approve all", or name the ones you want to change. Engineering-side fixes (F3, F4, F5; ranks 3 to 5 and 8 to 14 except where a question below covers them; the lints) are agent-owned design and need only the usual approval of proposals into the plan.
| # | Question | Recommended answer | Replaces or refines |
|---|---|---|---|
| Q-H1 | What should a builder see of an acceptance check: your clause and the examples you confirmed, with the executable tests kept in their own protected store outside the product repository (so the builder's copy has no trace of them), and at least one hidden extra case per critical clause? | Yes. This settles D-32 as option (b), made workable | D-32 |
| Q-H2 | Should agents hold no credentials at all? The harness itself would snapshot their work and push it to their branch, and model calls would go through a gateway outside the agents' environment that also counts budget and measures context size | Yes | D-73, D-80 |
| Q-H3 | When code contradicts its own visible labels or your accepted docs in an area you own, may the agent correct the code without asking? You would be asked once per area at bring-up | Yes, as the recommended answer on each area's card | D-63 |
| Q-H4 | If a later change you make to the Contract shows that merged work is now wrong, is that fixed forward by a priority work item rather than reverted automatically? Automatic revert would stay for work that fails the same intent it passed | Yes | D-07, D-83 |
| Q-H5 | Should your clauses be scoped to areas of the product, with features used only as labels for grouping and reports? | Yes. Still one Contract per project | D-39 |
| Q-H6 | Should "critical" have one meaning (success and proof, data and security, money, irreversibility, or anything you mark critical)? Critical clauses would get one confirmation card showing the wording and its example together | Yes | D-04, D-30, D-40 |
| Q-H7 | Should adding a public interface count as standard risk (T1) until it is released, with changing or removing one counted as consequential (T2)? And should risk be judged separately for each part of a split decision? | Yes | D-58 |
| Q-H8 | Is any new recurring cost (a monthly service, for example) yours to approve even when it fits inside the budget ceiling? | Yes, because a recurring cost outlives the work item's budget | P1 reading, D-11 |
| Q-H9 | A test that fails and then passes on an automatic re-run: should that count as a pass only if the same test has failed intermittently on main before? | Yes | D-85 |
| Q-H10 | Should TurboGoost's own editable layer be governed as a project whose Contract you own? Self-evolution (turning consistent model steps into code) would be deferred until the pilot shows a step that runs often, and a step switched back to the model would never need approval | Yes | D-47, D-78 |
| Q-H11 | Should these be deferred until the named evidence or need appears: no external effects performed by TurboGoost in v1 (you or your pipeline deploy and publish); the gap finder beyond the catalogue and implication map; queue right-of-way tuning and revert chains; the pairwise conflict checker; interface parsers for every language? And should the cheaper-model fallback on budget exhaustion and the residual-gap estimate be cut? | Yes | D-11, D-24, D-81, D-82, R-F V3 |

## 8. What would change these findings
- If Jon prefers D-32 option (a), F2 shrinks to "read-only path plus held-out cases", and the separate store is still worth having for the Git-hardening reasons.
- If no model-call gateway is accepted, F1's trigger falls back to a periodic snapshot. The loss bound becomes "one tool call or one period". Counting and M2 measurement go back to depending on the base harness.
- If experiment E2 shows clause paths stay accurate without areas, J55 to J57 weaken. If E6 shows frequent consumer breaks, read sets and K17's parsers come back.
- If the pilot never performs external effects, K12's deferral costs nothing. If Jon wants automated deploys early, R-K's effect machinery returns as written.

## Appendix A. One record catalogue (consolidates J64; proposal)
Records that carry the R-A envelope (authored fields plus `rev`, `seq`, `origin`):
| Kind | Owner, typically | Written by | Load | From |
|---|---|---|---|---|
| clause | Jon | Drafter, Jon confirms | task | R-A |
| ownership | Jon (agent-owned slots via "You decide") | Elicitation, Jon confirms | never | R-A, R-F |
| area | plan | Architect, P2 approval | never (resolver input) | R-B rank 2, R-I |
| rule (including base-harness profile, isolation profile, slot assignment) | harness, org or Jon | Owner | always, task or on-violation | R-A, R-J, this round |
| decision (including readiness declaration) | plan or Jon | Architect or Jon | task | R-A, R-F |
| waiver | owner of the target | Owner | never | R-A |
| check (examples part of the clause; executable tests in the acceptance store; ratchet baseline) | Jon via the protected set; plan for regression | Acceptance author | never as text | R-A, R-I, this round |
| answer (with a response field) | Jon | Human Channel, verbatim | never | R-A, R-F |
| finding, evidence, amendment, capability request | per kind | Investigator; Verification and CI; any agent; requester (approved by the ceiling owner) | on-demand or never | R-A, R-B, R-J |
Operational records (harness-written, no envelope, cite `id@rev`): **work item**, question, brief with manifest and basis sidecar, return (one record), termination record (nine outcomes), lease, partial-work reference with label, effect intent and receipt (deferred in v1), intake manifest, deployed-configuration record, event, reports.
**Work-item fields, in one place:**
- Identity and origin: id; trigger pointer with taint.
- What it answers to: goal and basis (drafted by the architect, checked by code, S2-1-2); areas; feature label; increments with their declared effects and tier.
- Budget and attempts: budget lines (allocated, used, tentative cap); the attempt ledger.
- Progress: checkable sub-items; parked dependencies (question ids).
- Run control: epoch; lease; orchestration version.
- State and result: state; partial-work references; outcome. Left undone is derived.
