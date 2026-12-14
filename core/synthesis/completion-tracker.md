# TurboGoost completion tracker (living)

**Updated:** 2026-12-13. **What this is:** every part the full architecture plan needs, its state, what closes it and who acts next. Companion to [turbogoost-architecture-plan.md](turbogoost-architecture-plan.md). Built from [../open-questions/gap-list-2026-12-11.md](../open-questions/gap-list-2026-12-11.md), [../open-questions/open-questions.md](../open-questions/open-questions.md), the join list in [architecture-components-and-flows.md](architecture-components-and-flows.md) section 10, and the open questions in every file under `core/proposals/`. Jon's finish line: the job is not done until everything is figured out and there is a full architecture plan. Nothing in the "Proposed" state is agreed.

## 1. What "figured out" can mean while the project is theoretical
Each item closes in one of four ways. The plan is complete when no part is in "needs research" or "awaiting Jon", every part is agreed, or proposed and answered, or fully specified as an experiment, or deferred with a named trigger.
| Closes by | Meaning | Examples here |
|---|---|---|
| Reasoning and reading | The design can be made consistent and evidence-graded on paper: definitions, record shapes, interfaces, scenarios walked through, evidence read | schema (now proposed), joins J14, report layouts, piece contracts |
| Jon's answer | A choice only Jon can make (ownership, preferences, scope) | section 2 below |
| Experiment | A claim about effect size or behaviour; theory can specify the hypothesis, measure and what would change the design, but not the answer | rule-delivery completeness, overlap rates, orchestration regeneration, graph retrieval |
| Implementation | Depends on the real harness or environment; theory states requirements only | omp hooks, OS isolation mechanism, physical stores, schema syntax |
Honest limit: while the project stays theoretical, "figured out" means designed, evidence-graded and testable, not shown to work. The experiments in section 6 are what turn it into the second.

## 2. Decisions waiting on Jon, most load-bearing first (recommended answers for bulk approval)
All recommendations are mine, proposals only. Reply "approve all" or name the ones you change. D-01 has no recommendation by design.
The full list is in [../open-questions/decisions-for-jon.md](../open-questions/decisions-for-jon.md), written for Jon to read and answer. It is not duplicated here.

Order reading: D-01 to D-04 and D-21 to D-24 shape what the Contract and ownership records are; D-05 to D-07 and D-12 fix how records are delivered, versioned and promoted; D-08 and D-09 fix the vocabulary and measure; D-25 to D-32 and D-39 to D-44 fix the record schema and the rules around clauses, acceptance and untrusted text; D-35 to D-37 and D-16 cover questions, surfaces and shipping; the rest are smaller or have safe defaults. D-32 was an open choice and is now closed by D-86. Ids are not renumbered; D-31, D-33, D-34 and D-38 were merged into others.

## 3. Parts of the plan and their state
Counts: Agreed: 9, Proposed, awaiting Jon: 29, Needs research (reasoning or reading can close): 1, Needs an experiment: 0, Deferred to implementation: 4, Deferred by Jon's choice (no pilot yet): 1 (of 44 parts).
| Id | Part | State | What closes it | Who acts next | Where |
|---|---|---|---|---|---|
| T01 | Principles, three decision domains, five dimensions, Intent Contract versus Engineering Plan | Agreed | Done. Q19 closed 2026-12-11 by Jon's card selection (#1 free agent experimentation, #2 semantic organization; principles §13); the precise meaning of "free agent experimentation" is not yet defined by him | none | principles §1 to §8, §13 |
| T02 | Minimum context as the leading measure; definition (size seen at once) | Agreed | Done. The M1 to M4 breakdown and delivery gate are T18 | none | principles §11 |
| T03 | Ownership-first decisions (who decides depends on who owns the domain) | Agreed | Principle agreed. Procedure and residue handling are T04 | none | principles §11 |
| T04 | Ownership-first procedure for Contract-silent choices and its residue (class 7) | Proposed, awaiting Jon | Jon answers D-02 (three one-line questions); pilot measures residue size | Jon, then experiment | class-7 proposal v2 |
| T05 | Up-front elicitation: goal, grill-me format, no question limit | Agreed | Done as goals and format | none | principles §11, §12 |
| T06 | Elicitation mechanism: catalogue with dispositions, sufficiency conditions, challenge, answer records, Contract-only scope | Proposed, awaiting Jon | Jon answers D-03 and D-04; one worked example and the pilot | Jon, research | elicitation proposal |
| T07 | Gap finding by vector analysis (Jon's strong inclination): a separate, harness-called service that checks answers against reference sets and returns a short gap list; it may raise gaps, never close them | Proposed, awaiting Jon | Jon answers D-21 to D-24; seeded-omission experiment E9 decides whether to build beyond a script | Jon, then experiment | elicitation-gap-finder proposal |
| T08 | Minimum record schema and scope inheritance (Q01, G4, J18); who creates each record class | Proposed, awaiting Jon | Jon answers D-25 to D-32 (envelope of 11 authored plus 2 harness-set fields, scope chain, writer table, on-violation load class); validated by lint arm in E2 | Jon, then experiment | minimum-record-schema proposal |
| T09 | Scope-based delivery: working set to mandatory set, manifest (J1, A5, Q02) | Proposed, awaiting Jon | Jon answers D-05; experiment C3 on completeness | Jon, then experiment | P10, architecture C2 |
| T10 | Authority, reserved list, parking, waivers, amendment action (P1 to P10) | Agreed | Done. Residue is T04 | none | principles §9 |
| T11 | Promotion gate: three stages, supersede and rollback (P8) | Agreed | Done as stages | none | principles §9 |
| T12 | Conflict detection and poisoning defence at the promotion gate (J10, J11) | Proposed, awaiting Jon | Jon answers D-12; seeded-conflict and poisoned-finding experiments (C4, C5) | Jon, then experiment | round-8 proposals |
| T13 | Invalidation and amendments in flight (J4, J5) | Proposed, awaiting Jon | Jon answers D-06 (clause id = envelope id, stamp id@rev), D-07; replay of real amendments | Jon, then experiment | round-8 proposals |
| T14 | Verification: independent acceptance authored from the Contract (P8), testability of the Contract (J3) | Proposed, awaiting Jon | P8 agreed; worked example of an answer becoming a checkable test is in the schema proposal section 6; Jon answers D-30 | Jon | minimum-record-schema proposal §6 |
| T15 | Verifier return path (J7) | Proposed, awaiting Jon | Jon answers D-13 (K and architect-rejection rule); replay of real failures | Jon, then experiment | round-8 proposals |
| T16 | Parallel agents and merging: queue, isolation, event-only awareness | Agreed | Approved. Remainders: unfinished-but-valid increments, increment size, awareness threshold (J6, J20) are D-10; overlap rates need experiment C8 | Jon, then experiment | principles §10 |
| T17 | Orchestration: budgets, stopping, termination outcomes (J9, Q13); result synthesis (J8) | Proposed, awaiting Jon | Jon answers D-11; two scenario walk-throughs | Jon, research round R-B | round-8 proposals |
| T18 | Context budget: M1 to M4, delivery gate, caps, investigator contexts (J21, J22); caps derived as the smallest within a margin of uncapped delivery (lower bound from pilot Block 0); M2 and M3 count every request including investigators | Proposed, awaiting Jon | Jon answers D-08 and D-50; pilot calibrates caps (C1) | Jon, then experiment | architecture §9a, semantic-organization proposal |
| T19 | Orchestration as code: fixed versus regenerated (Q11, H01, H02); crystallization (steps that prove consistent become code through the promotion gate) proposed as the first form; model-driven rewriting stays a hypothesis | Deferred by Jon's choice (no pilot yet) | D-47; experiment E7 gains a crystallization arm after E10 and E11 | Jon, then experiment | model-slots proposal |
| T20 | Enforcement perimeter: layers E1 to E6, protected paths, role ceilings; the threat model adds a trusted domain beneath them, a credential plan, a credential-free environment for the merge queue's test and Git work, a protected set covering everything that decides how checks run, and a verified locked-down omp setup | Proposed, awaiting Jon | Jon answers D-71 to D-79 and D-97 to D-100; D-14 chosen 2026-12-11: your machine, hooks only (principles §13), so guarantees are re-stated by isolation level; security canary experiment E13 | Jon, then experiment | threat-model proposal, hooks-only proposal |
| T21 | OS-level isolation (J13): Jon chose "your machine, hooks only" (D-14, principles §13); isolation level recorded as hooks-only; trusted domain is the repository host and CI; optional cheap local controls in D-99 | Agreed | Choice made. Follow-on questions D-97 to D-100 and the guarantee table in the hooks-only proposal | Jon | hooks-only proposal |
| T22 | Manifest enforcement point and omp hook (J12, J23, D2) | Deferred to implementation | Spike on omp when implementation starts; requirements stay harness-neutral | implementation | architecture §9b |
| T23 | Base harness choice (Q22) and spikes S3 to S12 | Deferred to implementation | omp.sh is the working assumption; spikes at implementation | implementation | principles §11 |
| T24 | Tier line and semantic organization: retention and load fields (J16, Q23) | Proposed, awaiting Jon | Jon answers D-09b (one question; the schema proposal adds on-violation as a fourth load value); classify about 100 existing files | Jon, then experiment | round-8 proposals |
| T25 | What counts as semantically organized output, the nearness measure, graph retrieval (A3, Q16, H12): twelve model-free structural checks (OS1 to OS12) and nine log-based retrieval measures; headline is tokens-to-locate (90th percentile) and peak lookup context | Proposed, awaiting Jon | Jon answers D-15 and D-49 to D-55; pilot Blocks 0 and 1 (E8); Jon's recalled nearness metric is still unidentified | Jon, then experiment | semantic-organization proposal |
| T26 | Event log storage and retention (J14) | Proposed, awaiting Jon | Four classes: authority events and work records live in the Record Store (long term); raw traces kept to the outcome plus 30 days (D-44) | Jon | walkthrough proposal rank 22 |
| T27 | End-of-work report format (J15, A8): three layouts with worked examples; coverage report and away digest | Proposed, awaiting Jon | Jon answers D-59, D-60 | Jon | grill-me flow proposal part C |
| T28 | Decision model for grey-zone slots (Q18, J19): five-layer ladder where domain ownership sets the highest layer that may settle automatically; 58 judgment points inventoried (31 plain code, 7 model decisions in agent-owned work, 15 draft or flag, 4 Jon alone, 1 unclear) | Proposed, awaiting Jon | Jon answers D-19 and D-45 to D-47; experiments E10, E11 | Jon, then experiment | model-slots proposal |
| T29 | Packaging as separately shippable pieces: thirteen pieces plus a shared scope resolver, one home per fact, basis on every output checked at eight act points, about three deployable units | Proposed, awaiting Jon | Jon answers D-16 and D-33 to D-38; E2 gains the phantom case and E3 the epoch cases | Jon, then experiment | piece-contracts proposal |
| T35 | Work item record, area records (Jon's terms to paths), declared effects on plan increments, acceptance mechanics, rejection classes and other engineering-side fixes from the eight walkthroughs (23 weak joins) | Proposed, awaiting Jon | Agent-owned design; approved into the plan with the usual proposal approval, plus D-32, D-39 to D-43; checks in E2, E3, E6 | Jon, then experiment | end-to-end walkthrough findings |
| T36 | Brownfield and cold-start bring-up (stages S0 to S6): found material is evidence until its owner accepts it, facts looked up and only decisions asked, first Contract from one keep-existing-behaviour default plus three questions per owned area, about twenty records before the first work item, Concord cutover one repository at a time | Proposed, awaiting Jon | Jon answers D-62 to D-70 and D-18; experiment E12 | Jon, then experiment | brownfield proposal |
| T37 | Threat model: the biggest threat is the building agent gaming its own checks; five unspecified foundations (trusted domain, credentials, clean gate environment, protected-set completeness, locked-down omp verified at start) | Proposed, awaiting Jon | Jon answers D-71 to D-79; E13 | Jon, then experiment | threat-model proposal |
| T38 | Crash recovery and safe concurrency (Q14): recovery rebuilds from records and never replays history (fresh context plus a resume block of about 1k tokens); checkpoint after every file-changing tool call; leases and epochs; intent-then-receipt for external actions; ninth outcome interrupted; starvation rule; revert first; 13 invariants with paper tests | Proposed, awaiting Jon | Jon answers D-11, D-44 and D-80 to D-85; experiments E14 (kill-and-resume drill), E15 (revert drill); queue contention folds into E6 | Jon, then experiment | crash-recovery proposal |
| T39 | Simplicity of the combined design: four merges (one return record, one attempt ledger, one tier table, one confirm card and critical predicate), five cuts (feature scope level, cheaper-tier degradation, capture-recapture estimate, report layout C, per-run agent push tokens), replacements (model-call gateway for hook spikes, two deployable zones), six deferrals with triggers; one consolidated record catalogue (about twenty-five types) | Proposed, awaiting Jon | Jon answers D-86 to D-96; engineering-side merges approved with the plan | Jon | second-pass walkthrough proposal |
| T40 | Structure as information: naming, grouping and hierarchy as a design driver; default home for information in or beside the code with only the hidden set outside; a read-only code map built by plain code and queried by the harness first (Jon's side note, principles §13) | Proposed, awaiting Jon | Jon answers D-101 to D-105; pilot measures parked by D-18 | Jon | structure-as-information proposal, naming-placement-and-code-map proposal |
| T42 | Code map: build, wrap or adopt (thin core of our own with resolution pluggable and off by default is the lean; graphify pinned behind the adapter is the first resolver candidate; no technology selected) | Proposed, awaiting Jon | Jon answers D-106 to D-109; a model-free measurement is described, not scheduled (no pilot yet) | Jon | code-map-build-wrap-or-adopt proposal |
| T43 | Needs inventory: 192 needs in 17 areas, base checklist B1 to B16, 14 uncovered needs; the yardstick any base harness is measured against | Proposed, awaiting Jon | Jon says whether it is the checklist he wants (D-128); needs 19 and 20 become decisions as he answers | Jon | needs-inventory.md |
| T44 | Building on omp: capability inventory (omp 19.5.1), checklist match (11 of 16 stated), hooks, Windows support, configuration surface, Pi extensions and packages; code map on omp (lean P2); route library on omp eval first, a Pi package only if eval cannot carry it (Jon's words, D-131); omp stays an assumed, uncommitted base | Proposed, awaiting Jon | D-115 (OS), D-129, D-130 (engineering, report), D-106 to D-109; omp is still only a working assumption (principles §11) | Jon, then agents | omp-capability-inventory/, code-map-on-omp proposal, pi-package-audit/ |
| T41 | Dynamic orchestration: the route is dynamic code chosen per task, the fence is fixed code; review of the design for fixed step sequences (14 items checked, 5 proposed loosenings, 2 workflow-shaped Concord elements proposed cut or reshaped). Orchestration is UNDER REVISION | Proposed, awaiting Jon | Jon answers D-110 to D-113; integration round rewrites sections 5 and 9a, C4 and brownfield stages from the act-point view | Jon, then integration round | dynamic-code-orchestration proposal |
| T30 | Sufficient architectural agreement before production work (Q09): increment readiness scaled by four risk tiers | Proposed, awaiting Jon | Jon answers D-58 | Jon | grill-me flow proposal B4 |
| T31 | Evidence hardening: full-text reads and the transfer screen (B9, B10, Q15) | Needs research (reasoning or reading can close) | Read the owed full texts; apply the transfer checklist to the five load-bearing claims | research round R-G | round-8 R8-E |
| T32 | Physical stores and record schema syntax (D3, D4) | Deferred to implementation | Decide after the retrieval experiment (C6) and the harness choice | implementation | gap list D |
| T33 | Cross-task self-improvement and Concord comparison timing (Q17, Q20); Concord adapter re-hosting (D5); the migration now has a carry-over map and a cutover rule (T36), its timing stays deferred | Deferred to implementation | Later phase after C2 and C3 | implementation or later | gap list D |
| T34 | Harness baseline and restricted configuration measurement (C1) | Agreed | omp floor measured (model-free); first-request measure is evidence, not agreement. Pilot figures for TurboGoost's own configuration still to be measured | experiment | backstock 05 note |

## 4. Joins (architecture section 10)
Counts: Agreed: 4, Proposed, awaiting Jon: 63, Needs research (reasoning or reading can close): 0, Needs an experiment: 0, Deferred to implementation: 2, Deferred by Jon's choice (no pilot yet): 1 (of 70 joins).
| Join | What | State | What closes it | Who acts next |
|---|---|---|---|---|
| J1 | Working set to mandatory set | Proposed, awaiting Jon | D-05 plus experiment C3 | Jon |
| J2 | Classification of Contract-silent choices by ownership | Proposed, awaiting Jon | D-02; pilot | Jon |
| J3 | Intent Contract testability | Proposed, awaiting Jon | Worked example done (schema proposal §6); D-30 confirms checks for mandatory clauses | Jon |
| J4 | Replanning invalidation | Proposed, awaiting Jon | D-06; replay experiment | Jon |
| J5 | Amendment propagation and in-flight work | Proposed, awaiting Jon | D-07 | Jon |
| J6 | Increments and the Plan; unfinished-but-valid increments on main | Proposed, awaiting Jon | D-10 | Jon |
| J7 | Verifier return path | Proposed, awaiting Jon | D-13 | Jon |
| J8 | Result synthesis | Proposed, awaiting Jon | D-11 | Jon |
| J9 | Budgets and stopping | Proposed, awaiting Jon | D-11 | Jon |
| J10 | Conflict detection for free text | Proposed, awaiting Jon | D-12; experiment C4 | Jon |
| J11 | Poisoning and provenance | Proposed, awaiting Jon | D-12; experiment C5 | Jon |
| J12 | Manifest enforcement point | Deferred to implementation | Spike on the chosen harness | implementation |
| J13 | OS-level isolation | Agreed | Chosen 2026-12-11 (D-14, principles §13): your machine, hooks only. The hooks-only proposal states what that holds and what it does not | none |
| J14 | Event log storage and retention | Proposed, awaiting Jon | D-44 | Jon |
| J15 | Report format | Proposed, awaiting Jon | D-59, D-60 | Jon |
| J16 | Tier line to promotion stages | Proposed, awaiting Jon | D-09b | Jon |
| J17 | Concord folder-is-authority versus P10 | Agreed | Settled by P10 (folder is a scope value, never an authority); Concord's practice is an idea, not copied (principles §12) | none |
| J18 | Who creates each record class | Proposed, awaiting Jon | Writer table in the schema proposal §4; D-25 to D-32 | Jon |
| J19 | Decision model for grey-zone slots | Proposed, awaiting Jon | D-19, D-45 to D-47 | Jon |
| J20 | Parallel overlap rates | Deferred by Jon's choice (no pilot yet) | Experiment C8 with the instrumentation | experiment |
| J21 | Context budget enforcement | Proposed, awaiting Jon | D-08; pilot | Jon |
| J22 | Investigator contexts and finding records | Proposed, awaiting Jon | D-08; pilot | Jon |
| J23 | omp pre-call hook for the manifest | Deferred to implementation | Spike on omp | implementation |
| J25 | Stale question at Jon (basis changed while a question was queued) | Proposed, awaiting Jon | D-35 | Jon |
| J26 | One shared, versioned scope resolver | Proposed, awaiting Jon | D-35 and D-36 (D-33, D-34 and D-38 were merged into other items; piece-contracts proposal §1) | Jon |
| J27 | Evidence commit versus merged commit | Proposed, awaiting Jon | Piece-contracts proposal; check in E3 | Jon |
| J28 | Enforcement configuration drift | Proposed, awaiting Jon | D-37 | Jon |
| J29 | Epoch fencing on work reassignment | Proposed, awaiting Jon | Piece-contracts proposal; check in E3 | Jon |
| J30 | The work item has no defined fields | Proposed, awaiting Jon | Walkthrough rank 1 (engineering-side design) | Jon approves with the plan |
| J31 | Clauses pinned to paths that do not exist yet; area indirection | Proposed, awaiting Jon | Walkthrough rank 2; experiment E2 | Jon approves with the plan |
| J32 | Nothing to classify at planning time: declared effects that can only raise a classification | Proposed, awaiting Jon | Walkthrough rank 3 | Jon approves with the plan |
| J33 | Human asks from many sources | Proposed, awaiting Jon | D-35 | Jon |
| J34 | Stale restatements of superseded rules leak through plan prose | Proposed, awaiting Jon | Walkthrough rank 8: require a basis on restating records | Jon approves with the plan |
| J35 | Acceptance binding and visibility (suite location, what builder and verifier see) | Agreed | Agreed 2026-12-11 by D-86 (principles §13): builder sees clause and confirmed examples, tests in a protected store outside the repo, hidden case per critical clause. D-40 (non-critical clauses) still open | none |
| J36 | Capability self-escalation through folder requests | Proposed, awaiting Jon | D-43 | Jon |
| J37 | Untrusted trigger intake | Proposed, awaiting Jon | D-42 | Jon |
| J38 | Trusted-domain separation (trusted pieces in their own environment) | Proposed, awaiting Jon | D-97, D-98, D-99 (under hooks-only the trusted domain is the repository host and CI, plus a separate local user only if D-99 adopts it) | Jon |
| J39 | Credential model | Proposed, awaiting Jon | D-100 (D-73 and D-87 are moot, D-99 is closed as agent-owned engineering; Jon's own account cannot be denied his credentials, so what remains is his risk acceptance) | Jon |
| J40 | Gate execution and Git hardening (clean credential-free environment for the queue's test and Git work) | Proposed, awaiting Jon | D-97 answered: the gate runs on Jon's machine as a scripted step before a local merge; D-74, D-116, D-125 | Jon |
| J41 | Protected-set completeness | Proposed, awaiting Jon | D-74 | Jon |
| J42 | Decision-card integrity | Proposed, awaiting Jon | Threat-model proposal TM-7; D-78 | Jon |
| J43 | Dead-run detection and the interrupted outcome | Proposed, awaiting Jon | D-11, D-80 | Jon |
| J44 | Effect intents and unknown outcomes for external actions | Proposed, awaiting Jon | D-81 | Jon |
| J45 | Starvation bound at the queue | Proposed, awaiting Jon | D-82 | Jon |
| J46 | Revert invalidation (what a revert invalidates downstream) | Proposed, awaiting Jon | D-83; experiment E15 | Jon |
| J47 | Partial-work labels and retention | Proposed, awaiting Jon | D-44 | Jon |
| J48 | Checkpoint provenance and trigger (gate account commits from a clean clone with hooks disabled, or per-call commits dropped) | Proposed, awaiting Jon | D-124 (D-87 is moot) | Jon |
| J49 | Protected material in the agent clone's history (acceptance suite outside the product repository) | Agreed | Agreed 2026-12-11 by D-86 (principles §13) | none |
| J50 | One return record for every bounce | Proposed, awaiting Jon | Engineering-side; approved with the plan | Jon approves with the plan |
| J51 | One attempt ledger for all retry counters | Proposed, awaiting Jon | Engineering-side; numbers stay parameters (E14, E6) | Jon approves with the plan |
| J52 | One resume rule; revert only on same-basis failure | Proposed, awaiting Jon | D-89 | Jon |
| J53 | Defect correction versus the preservation clause | Proposed, awaiting Jon | D-88 | Jon |
| J54 | Existing tests gameable as preservation checks (base tests at merge) | Proposed, awaiting Jon | Engineering-side | Jon approves with the plan |
| J55 | Agent-owned area predicates bound Jon's clauses | Proposed, awaiting Jon | Engineering-side (whole acceptance suite at every merge; area-move lint) | Jon approves with the plan |
| J56 | Feature and area as two scope hierarchies | Proposed, awaiting Jon | D-90 | Jon |
| J57 | Invalidation storms from area growth (result equality) | Proposed, awaiting Jon | Engineering-side; E2 area-growth case | Jon approves with the plan |
| J58 | Critical versus mandatory | Proposed, awaiting Jon | D-91 | Jon |
| J59 | Challenger residue without the gap finder | Proposed, awaiting Jon | Engineering-side | Jon approves with the plan |
| J60 | Digest action list from a fail-open piece | Proposed, awaiting Jon | Engineering-side | Jon approves with the plan |
| J61 | Harness self-governance; crystallization demotion | Proposed, awaiting Jon | D-95 | Jon |
| J62 | Context floor per base-harness profile and revision | Proposed, awaiting Jon | Engineering-side; pilot Block 0 | Jon approves with the plan |
| J63 | Resume or re-admit as an act point (A9) | Proposed, awaiting Jon | Engineering-side | Jon approves with the plan |
| J64 | Record catalogue spread over eight proposals (one consolidated catalogue) | Proposed, awaiting Jon | Engineering-side; with D-25 | Jon approves with the plan |
| J65 | Tier triggers over-tier | Proposed, awaiting Jon | D-92 | Jon |
| J66 | Flaky re-run gaming | Proposed, awaiting Jon | D-94 | Jon |
| J67 | Lease wrapper location and store-outage grace | Proposed, awaiting Jon | Engineering-side | Jon approves with the plan |
| J68 | Records as repository files: scope by folder, kind by suffix, rev and seq from Git; one hidden store for tests, gate, canaries, gold labels, logs and run state | Proposed, awaiting Jon | D-102 (Intent Contract and rules readable in the repository, changed only through protected paths); reconcile with the local gate (D-97, D-99) | Jon |
| J69 | Code map: derived, rebuilt after each merge, queried by the harness when it builds a brief; one map per visibility class | Proposed, awaiting Jon | D-101, D-105 | Jon |
| J70 | Fence and route: fixed code decides whether an outcome is allowed (authority, gates, merge queue, mandatory rules); dynamic code decides how work gets there (decomposition, order, delegation, retry) | Proposed, awaiting Jon | D-110 to D-113; under revision | Jon |
| J24 | Elicitation versus minimum context; vector analysis hook | Proposed, awaiting Jon | D-03, D-04, D-21 to D-24; experiment E9 | Jon |

## 5. Next research rounds, in priority order
Priority is by how much of the design hangs on the result and whether reasoning alone can close it.
| Round | Scope | What it closes |
|---|---|---|
| R-A (done) | Reported: core/proposals/minimum-record-schema-and-contract-testability-2026-12-11.md. Original scope: schema and Contract testability: a minimum record schema with scope inheritance and writer table, worked on the banner, library-swap, CI and project-constraint scenarios, plus one worked example of an elicited clause becoming a checkable acceptance test. | Closed T08, J18, J3 as proposals; clause id is the envelope id and the stamp is id@rev (D-06). |
| R-B (done) | Reported: core/proposals/end-to-end-walkthrough-findings-2026-12-11.md (23 weak or failed joins across eight walks). Original scope: eight paper simulations. | Closed J14 as a proposal; added J30 to J37; tests T13, T15, T17 produced fixes. |
| R-C (done) | Reported: core/proposals/piece-contracts-and-stamp-consistency-2026-12-11.md. Original scope: piece contracts: for the shippable cut (section 10b), define each piece's inputs, outputs and failure modes as records and predicates, and how version stamps stay consistent across pieces. | Closed T29 as a proposal; four changes to the cut; three deployable units. |
| R-D (done) | Reported: core/proposals/model-slots-and-layered-decision-model-2026-12-11.md. Original scope: orchestration-as-code evidence and which slots need a model. | Closed T28, J19 as proposals; E7 gains a crystallization arm; E10, E11 added. |
| R-E (done) | Reported: core/proposals/semantic-organization-measures-and-pilot-2026-12-11.md. Also ran the structural checks on this folder: core/ is reachable within about 2.7k tokens of index reading, but one core file in five is over 8k tokens (acted on: architecture document split, agreements at a glance added). | Closed T25 as a proposal; specified E8 and a four-block pilot (about 1,150 runs, an estimated 160 to 310 million input tokens, first block model-free). |
| R-F (done) | Reported: core/proposals/grill-me-flow-sufficiency-and-reports-2026-12-11.md. No model holds the interview: a fresh context drafts a round, a model-free question tool presents one at a time and saves verbatim; eight code-checked coverage conditions plus Jon declaring enough; three report layouts. | Closed T27, T30, J15 as proposals; E1 gains default-acceptance, reversal, time, abandonment and miss-count measures. |
| R-I (done) | Reported: core/proposals/brownfield-and-cold-start-2026-12-11.md. One process for empty and existing repositories; found material is evidence until its owner accepts it. | Closed T36 as a proposal; E12 added; R-H can now walk a brownfield start. |
| R-J (done) | Reported: core/proposals/threat-model-and-enforcement-perimeter-2026-12-11.md. Biggest threat: the building agent gaming its own checks. | Closed T20, T21 as proposals; added T37, J38 to J42, E13. |
| R-K (done) | Reported: core/proposals/crash-recovery-and-safe-concurrency-2026-12-11.md. | Closed Q14 as a proposal; T38, J43 to J47, E14, E15 added. |
| R-N (done) | Reported: core/proposals/naming-placement-and-code-map-2026-12-11.md with research in backstock/research/naming-hierarchy-and-code-maps/. Twelve naming, grouping and hierarchy conventions, a placement rule, a code map; five questions. | Folded in as a proposal (T40, J68, J69, D-101 to D-105); reconciled with structure-as-information proposal. Stores table, schema and hypotheses edits listed in its section 7 wait for the integration round. |
| R-O (done) | Reported: core/proposals/code-map-build-wrap-or-adopt-2026-12-12.md (research in backstock/research/naming-hierarchy-and-code-maps/03). Two problems, not one; graphify measured on Concord; lean: thin core of our own. | Folded in as a proposal (T42, D-106 to D-109); a model-free measurement is described and not scheduled. |
| R-P (done) | Reported: core/proposals/dynamic-code-orchestration-2026-12-12.md (research in backstock/research/dynamic-orchestration/). Fence and route; six options O1 to O6; review of 14 design items. | Folded in as a proposal (T41, J70, D-110 to D-113); orchestration marked under revision; rewrite of the affected sections waits for Jon's answers. |
| R-Q (done) | Reported: core/synthesis/needs-inventory.md (192 needs, checklist B1 to B16, uncovered needs, questions only Jon can answer). | Folded in as T43 and D-128; uncovered needs 10 to 12 became D-133 and D-134. |
| R-R (done) | Reported: backstock/research/omp-capability-inventory/ files 01 to 06 (what omp has, checklist match, hooks and Windows, silent and vague points, Pi extensions, configuration). | Folded in as T44; D-115 gains the Windows evidence; D-129 and D-130 added as engineering. |
| R-S (done) | Reported: core/proposals/code-map-on-omp-2026-12-12.md (options P1 to P5, lean P2, optimizations to carry whatever the option). | Folded in under T42; D-106 to D-109 still open. |
| R-T (done) | Reported: backstock/research/pi-package-audit/ (rubric, twelve packages, nine loaded into omp, architectural pass) and Jon's five answers. | Folded in as T44; D-117 answered in substance; D-131 and D-132 closed in his words; the system-prompt question is still undecided (D-129). |
| R-H (done) | Reported: core/proposals/second-pass-walkthrough-findings-2026-12-11.md. Fourteen scenarios, no model above about 12k tokens at once; eleven contradictions between proposals; 10 of 23 first-pass weak joins closed, 20 new logged (J48 to J67); proposed merges, cuts and deferrals. | Closed the first-pass joins it could; added T39 and D-86 to D-96. |
| R-G | Evidence hardening: owed full-text reads and the transfer screen on the five load-bearing claims. | Keeps the design from resting on summary-level evidence (T31). Running in the background at low priority. |
| (done) | Vector-based gap analysis for elicitation reported: proposal and research in backstock/research/elicitation-gap-analysis/. | Filled T07 and J24's hook; experiment E9 added. |

## 6. Experiments the plan needs (none run; on 2026-12-11 Jon chose "No pilot yet", D-18, so no experiments are to run for now, including the model-free block, and his earlier clearance [A §10] is superseded until he says otherwise)
| # | Experiment | Closes | Size or dependency |
|---|---|---|---|
| E1 | Pilot: elicitation on one real feature, count later elicitation misses and measure per-request context with scope-matched delivery against whole-Contract delivery | T06, T04, T18, T09 | Needs D-18. Gains default-acceptance rate, later-reversal rate, time per question, abandonment and miss count against declared coverage |
| E2 | Rule-delivery completeness with manifest, folder predicates and shell-mediated edits (C3, with C7 stale-leak and resumption) | T09, J1 | About 144 runs; the single most informative one. Gains a phantom case (a new record appears in scope) and a lint arm for unresolvable scope |
| E3 | Replay 5 to 10 real amendments with seeded stale and valid items under four stamp variants (no model calls first) | T13 | Cheap. Gains epoch and must-understand cases |
| E4 | Seeded conflict cases and poisoned-finding cases through the promotion gate (C4, C5) | T12 | Small seeded sets |
| E5 | Classify about 100 existing files with retention and load classes and count disagreements | T24 | About an hour, no model |
| E6 | Overlap and merge timing with four agents on 12 to 20 items (C8); count consumer breaks separately, and add read-set declaration only if they are frequent | T16, J20 | Needs D-10, D-18; also sets the right-of-way number N on replayed commit histories with a queue simulator, no models |
| E7 | Orchestration constraint loss: fixed versus bounded edit versus regenerated (C2) | T19 | About 90 runs, after R-D |
| E9 | Seeded-omission test of the gap finder: baseline (catalogue, dependency map, fresh reviewer) against baseline plus gap finder, on Jon's contracts | T07, J24 | One to two days agent time, a few hours of Jon for labels (backstock 04-experiment); also tests the residual-coverage estimate against seeded omissions |
| E12 | Brownfield bring-up on one of Jon's repositories: stages S0 to S6, count records and questions before the first work item, whether bulk confirmation of conventions is safe, whether the project-level default plus three questions per area leaves later misses | T36, T06 | First block of the pilot; model-free part needs only D-18 |
| E13 | Security canaries: seeded attempts by an agent to game its own checks, escape isolation, or reach credentials; run in the pilot and on every base-harness or enforcement change | T20, T21, T37 | Cheap, model-free or near it; needs D-79 |
| E14 | Kill-and-resume drill: kill points across a run (after a model response, mid tool call, after a push before its receipt, between main's ref update and the merge record, during question display, after an answer before its record); resume brief versus restored transcript; about 30 runs | T38, T17 | Zero duplicate effects required; stub or working base |
| E15 | Revert drill: seed a bad increment with one dependent merge and one promoted decision citing its verdict, check the revert invariant | T38, J46 | Cheap |
| E10 | Divergence slot test: does a fresh-context divergence check on critical clauses find ambiguity that a single reading misses | T28, T07 | Cheap; before E7; needs D-48 |
| E11 | Materiality replay: replay past decisions through the materiality predicate against labels | T28, T04 | Cheap; before E7; needs D-48 |
| E8 | Organized versus unorganized store, graph versus plain files (C6): specified as pilot Blocks 0 (model-free structural checks) and 1; the nine experiments are folded into four blocks on one repository, with E7 and E9 separate | T25, T32 | Block 0 on this folder can start without a repository; the rest needs D-18, D-49 to D-55 |

## 7. Mapping of the older lists
Gap list groups A, B, C and D are now covered as follows: A1, A6, A7 (and most of A4) were approved earlier; A2 is D-01; A3 is D-15; A4 remainder is D-10; A5 is D-05; A8 is R-F; A9 is D-19; B1 is elicitation (T06, T07, E9); B2 to B10 have round-8 proposals (T12 to T17, T31); B11 is only needed if the harness choice reopens; C1 to C9 are experiments E1 to E8 plus C1 (measured for omp, T34); D1 to D6 are T22, T23, T32, T33. Open questions Q01 to Q23 map to parts: Q01, Q02 (T08, T09); Q03, Q04 (T11, T12); Q05 closed by fresh-context design; Q06, Q18 (T28); Q07 (T20); Q09 (T30); Q10 (T14); Q11 (T19); Q12 (the joins list); Q13 (T17); Q14 (T13, T17, T21); Q15 (T31); Q16 (T25); Q17, Q20 (T33); Q19 (T01); Q21 (history); Q22 (T23); Q23 (T24).

## 8. How to keep this current
When something closes: change its state here, move its line in the plan, update the matching join in the architecture document, and add a row to the CHANGELOG. A part leaves "Proposed" only on Jon's approval, recorded in `core/agreements/principles-and-decisions.md` with his message id.

## 9. Overlaps reconciled between the schema (R-A), piece-contracts (R-C) and walkthrough (R-B) proposals
- **Invalidation:** the phantom rule (re-run scope queries against the watermark so new and re-scoped clauses count) was reached independently by R-C and R-B and adopted by R-A; it replaces round 8's cited-clause-only impact set (D-06).
- **Budget counting:** round 8 put counting in Instrumentation; R-C moves it to Enforcement so it does not fail open; R-B agrees. Treated as the current proposal (D-11).
- **Origin tagging:** R-A's harness-set origin with taint is the one mechanism for evidence-root deduplication (J8) and taint (J11) and for external trigger text (J37).
- **Clause and stamp identity:** the clause id is the envelope id and the stamp is id@rev (R-A); R-C's basis and R-B's required basis on restating records use it.
- **What a builder sees of the acceptance check:** R-A recommends the read-only path, R-B recommends clause and statement with the test unreadable. **Resolved 2026-12-11: Jon chose clause and examples only (D-86, principles §13).**
- **Question handling:** R-C's stale-question withdrawal and R-B's grouping and re-confirm check are one decision (D-35); R-A's confirmation of normalized clauses is merged into D-04; R-C's deployment and first-slice questions are merged into D-16; R-C's mechanical-change question is merged into D-06; R-B's amendment and verifier questions are merged into D-07 and D-13. Ids are not renumbered; merged ids (D-31, D-33, D-34, D-38) no longer exist. R-D's first question was merged into D-19; R-I's experiment question was merged into D-18; the threat model's isolation question was merged into D-14; R-K's ninth outcome was merged into D-11 and its partial-work retention into D-44.
- **Checkpoint commits versus Git hardening (R-K against R-J):** R-K has the harness commit the agent's workspace after every file-changing tool call; R-J says Git internals (hooks, configuration) in an agent-writable repository are an attack surface and the queue's Git work runs in a clean credential-free environment. Not yet reconciled: the checkpoint commit must be made by trusted code that ignores agent-planted hooks and configuration (flagged in the tracker, to be settled in the integration round and R-H).
- **Two counters that look alike:** verifier findings return at most two times (D-13), and an increment gets right of way after two queue losses (D-82). Different counters; do not merge them.
- **omp version:** the threat model tested omp 19.5.1; my measured floor and the field comparison are for 19.4.11, so the floor must be re-measured on the version actually used (pilot Block 0).
- **Retention:** raw traces and partial work share one window (D-44); the threat model's redaction before long-term keeping applies to both.
- **Rejection classes:** the walkthrough's rejection classes and R-K's causes at the queue are the same proposal; one rejection payload type should carry both.
- **Engineering-side findings** (R-B ranks 1 to 3, 6, 8, 10, 11, 13, 16, 17, 19 to 21, 23) are agent-owned design and need no separate answer from Jon beyond approving the proposals into the plan (T35).

## 10. Remaining work to reach a complete plan (assessment, 2026-12-11)
Rounds R-A to R-F and R-I to R-K are done as proposals; R-G (evidence hardening) is the only earlier round still open. After them, nothing in the plan is closable by more reasoning alone without first getting Jon's answers, with these exceptions.
**Only Jon can close:** every item in section 2, including D-01 (Q19, no recommendation by design), D-32 (open choice) and D-18 (which repository and which model for the pilot).
**Only the pilot can close** (specified, not run, deferred by Jon's choice "No pilot yet"; these parts stay designed but unproven): rule-delivery completeness (E2), elicitation yield and Jon's time (E1), invalidation precision (E3), conflict and poisoning gates (E4), overlap (E6), orchestration regeneration and crystallization (E7, after E10 and E11), organization and context caps (E8, Block 0 can start now), the gap finder (E9), divergence and materiality slots (E10, E11).
**Deferred to implementation:** manifest hook, harness choice and spikes, physical stores and schema syntax, OS isolation mechanism, cross-task evolution and Concord comparison.
**Research rounds still worth running, in priority order:**
1. **Second-pass walkthroughs (R-H): done** as a proposal; original scope: re-run the eight end-to-end walks on the design as it now stands, after Jon's answers, plus new scenarios (elicitation round, away digest, crystallized step, a brownfield start). The first pass ran before the schema, piece, model-slot and flow proposals existed, so interactions between them are untested.
2. **Brownfield and cold start (R-I): done** as a proposal; R-H can now walk a brownfield start against it.
3. **Threat model and enforcement perimeter (R-J): done** as a proposal (T20, T21, J36 now close on one document).
4. **Recovery and safe concurrency (R-K): done** as a proposal (Q14).
5. **Integration round (R-L, after Jon answers):** rewrite the architecture document, HTML and map into one consistent v1.0 with the approved items as agreed and the rest tagged; today the proposals overlap and the architecture's older tables (cost, enforcement, record catalogue) lag behind them.
6. **R-G, evidence hardening:** low priority in the background.

## 11. Effect of the second-pass walkthroughs (R-H) on the decisions, by id
Use this to decide what to ask Jon now. Existing ids are not renumbered; the refinements are D-86 to D-96.
- **Ask as is:** D-01, D-14, D-72, D-18, D-55, D-75, D-02, D-03, D-17, D-56, D-57, D-35, D-21, D-22, D-23, D-24 (it is the bar for building beyond a script; D-96 defers building until it is met), D-62, D-64 to D-70, D-05, D-06 (the result-equality fix is engineering-side), D-25 to D-29, D-09b, D-12, D-41, D-13 (joins the one attempt ledger; K = 2 unchanged), D-10, D-44, D-84, D-71, D-74, D-76 to D-79, D-42, D-43, D-08, D-09, D-15, D-19, D-20, D-36, D-37, D-45, D-46, D-48 to D-54, D-59 to D-61.
- **Ask with changed wording (the earlier text is superseded by the refinement):** D-32 becomes D-86 (builder sees clause and confirmed examples; executable tests in a protected store outside the product repository; a hidden case per critical clause; recommendation option b, now workable); D-04, D-30, D-40 become D-91 (one `critical` meaning, one confirm card); D-39 becomes D-90 (scope by area, features as labels); D-63 becomes D-88 (defect-correction card per area); D-58 becomes D-92 (tier triggers); D-11 gains D-93 (recurring cost) and loses degradation (D-96); D-85 becomes D-94 (flakiness on main); D-16 changes to two trust zones with the Human Channel inside the trusted side and a first slice without the gap finder or crystallization (an engineering-side change without its own question).
- **Hold until the cut is decided:** D-07 and D-83 (D-89: fix forward instead of automatic revert; one resume rule); D-73 and D-80 (D-87: agents hold no credentials, trusted snapshots); D-47 (D-95: self-evolution deferred); D-81 and D-82 (D-96: external effects, right-of-way and revert tuning deferred, so likely moot for v1).
- **Engineering-side, no question for Jon, approved with the plan:** J50, J51, J54, J55, J57, J59, J60, J62, J63, J64, J67.

## 12. Sorting of the open decisions (updated 2026-12-12)
Proposed sorting so Jon is asked only what is his. Nothing is removed from decisions-for-jon.md until the coordinator confirms.
- **1 His to decide (intent, authority, risk he accepts, what he sees and is asked) (60):** D-02, D-03, D-04, D-17, D-21, D-23, D-26, D-35, D-40, D-41, D-43, D-44, D-45, D-56, D-57, D-59, D-60, D-61, D-62, D-63, D-64, D-65, D-67, D-69, D-71, D-78, D-88, D-89, D-90, D-91, D-93, D-95, D-96, D-100, D-12, D-15, D-19, D-101, D-102, D-103, D-104, D-105, D-106, D-107, D-108, D-109, D-110, D-111, D-112, D-113, D-114, D-115, D-118, D-119, D-120, D-121, D-122, D-123, D-128, D-133
- **2 Engineering mechanism the agents can decide and report (39):** D-129, D-130, D-134, D-116, D-124, D-125, D-126, D-127, D-05, D-06, D-07, D-08, D-09, D-09b, D-10, D-11, D-13, D-16, D-22, D-25, D-27, D-28, D-29, D-36, D-37, D-42, D-46, D-58, D-66, D-68, D-70, D-74, D-77, D-80, D-83, D-84, D-85, D-92, D-94
- **3 Parked by No pilot yet (10):** D-24, D-48, D-49, D-50, D-51, D-52, D-53, D-54, D-55, D-79
- **4 Moot or replaced (9):** D-20, D-30, D-39, D-47, D-73, D-76, D-81, D-82, D-87
- Why moot: D-20 already agreed as a working assumption; D-30 replaced by D-91; D-39 replaced by D-90; D-47 replaced by D-95; D-73, D-76 and D-87 cannot be met under hooks-only on Jon's account and are replaced by D-100 and the simpler mechanism; D-81 and D-82 deferred by D-96.


**2026-12-14:** Jon answered D-114, D-115, D-118, D-119, D-133 and reconfirmed D-18 (cmsg_01NLY134FkEfRrBkaroxA9bg5Si3hRpBD5ZKRgRtzsVt4z); D-110 is now a research question with options DY-A to DY-D (lean DY-C) in `../open-questions/gap-filling-options-2026-12-13.md` §11. Open decisions 94 (55 sorted as his). Proposed next round, no experiment needed: the simplicity test in that file §10.2 item 1.
