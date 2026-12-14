# Decisions for Jon (the decision list)

**Updated:** 2026-12-14. **What this is:** every question that is waiting on you, in one place. 74 open, 38 answered, 10 parked and 9 moot or replaced (all listed at the end). Every recommended answer is only my proposal; nothing is approved until you say so, and your answers get recorded with your message id in `core/agreements/principles-and-decisions.md`. Ids are stable (a few were merged into others; gaps in the numbering are those merges). The tracker, plan and proposals cite these ids. State of the whole plan: [../synthesis/completion-tracker.md](../synthesis/completion-tracker.md).

**How to answer:** reply with "approve all except ..." and name the ids you want to change or discuss. The first group needs a real answer from you, not just an approval.

## 1. Needs a real answer from you first
| # | Question | My recommended answer | Note |
|---|---|---|---|

## 2. Who decides and how your intent is captured
| # | Question | Recommended answer |
|---|---|---|
| D-02 | When ownership is unclear (no record matches, a choice straddles your and the agent's domains, or the agent proposes the owner): (a) ask you one ownership question, reversible work continues tentatively on a branch, irreversible work waits; (b) the human owner prevails if the choice cannot be split; (c) the agent proposes an owner with a reason and you confirm or change? | Yes to all three. |
| D-03 | Elicitation shape: coverage of a catalogue of your domains where every item ends decided, delegated, declined or not applicable (with a reason you can reinstate); the up-front stage ends only when eight code-checked coverage conditions hold and you declare enough (you may waive a named condition with a reason; neither the agent nor a question count ever ends it); an independent fresh-context challenge runs before confirmation? | Yes. |
| D-04 | Store your verbatim answer as non-delivered provenance on each clause; only critical clauses get their own confirmation card, other clauses shown as a one-line "recorded as" echo on your next card that you can edit; and name any areas you want to answer first? | Yes (critical clauses only get a card; this changes the earlier proposal of a card for every clause). |
| D-17 | Charcoal's design step: only your own design choices go into the Contract; the rest go to the agent's Engineering Plan? | Yes. |
| D-40 | Clauses without an observable check (non-critical ones): merge on the deterministic gates and list them as unverified in the end-of-work report instead of parking the work; critical clauses still need a check? | Yes. |
| D-57 | "Ask me later" always needs a trigger (when work reaches the area, before a named milestone, or a date)? | Yes. |
| D-35 | Questions for you: the agent hands over a whole round (every question whose prerequisites are settled) and the tool shows them one at a time, with a question that blocks running work allowed to cut in between questions, labelled; several from one choice arrive as one grouped card; a question whose basis changed while queued is withdrawn and regenerated; if you change a clause yourself after answering, one "does your earlier answer still hold?" check, never a silent re-map? | Yes to all. |

## 3. Finding gaps in your answers (the vector-analysis idea)
| # | Question | Recommended answer |
|---|---|---|
| D-21 | What does "map understandings and answers" mean mainly: your answers against a reference of what should be covered, the agent's understanding against your answers (ambiguity), or both? | Both: coverage against a catalogue, and interpretation divergence on critical clauses. |
| D-22 | Who seeds the catalogue of user-owned concerns and the first implication rules? | The agent drafts them from Charcoal's and Concord's research and the project; you review. |
| D-23 | May past contracts from your repositories be kept as a reference corpus for later projects? | Yes, as back-stock reference only, never as authority. |

## 4. Starting on an existing repository
| # | Question | Recommended answer |
|---|---|---|
| D-62 | Nothing found in an existing repository (instruction files, READMEs, ADRs, Concord law) has authority until its owner accepts it, while gates that already enforce (required CI checks, branch protection) keep enforcing from the first minute and are only recorded? [Changed by D-14 and D-97: under D-97 merges happen locally, so the local gate must run every required host check (D-116) or those checks silently stop running.] | Yes. |
| D-63 | In an existing repository, existing observable behaviour and passing tests are preserved unless a work item or clause says otherwise, as one project clause you own? | Yes. |
| D-64 | Up front: the whole project-wide catalogue plus every area the first planned work touches, with other areas elicited just as fully when work first reaches them; you can switch to all areas first for any project? | The first. |
| D-65 | Engineering conventions found in the repository are agent-owned by default (unless they touch an area you own), checked against the code, and accepted by an independent agent under P2 without asking you, keeping the strict taint rule (an agent re-authors each) until E12 shows bulk confirmation is safe? | Yes. |
| D-66 | Turning a convention into a gate: block only new violations against a recorded baseline, tightening as work passes through, rather than requiring a cleanup first? | Yes. |
| D-67 | Recovered behaviour is never reviewed one by one: you are asked per area which behaviours must never change and what you want different, with recovered behaviours as the recommendations, and only the ones you name get characterization checks? | Yes. |
| D-68 | Git authorship and CODEOWNERS only inform the recommended owner on each ownership card and never assign one? | Yes. |
| D-69 | Concord: cut over one repository at a time; import Concord product law as candidates confirmed in bulk by kind; carry CI checks as rules and lessons as back-stock findings; finish or drain open Concord items instead of migrating their state? [Changed by D-14 and D-97: same as D-62: required CI checks must still run (D-116).] | Yes. |
| D-70 | Old instruction files stop loading in TurboGoost runs from the start, are kept as sources, and once every statement has a disposition you are offered a one-line replacement for each (your choice per file)? | Yes. |

## 5. Records, scope and what changes when you amend something
| # | Question | Recommended answer |
|---|---|---|
| D-05 | Working set: must a task declare its working set, with the harness checking the declaration against what is actually touched (strict), rather than inferring it; and the owner of a folder manifest is the maintainer of that area? | Strict, declared and checked; maintainer owns the manifest. |
| D-06 | Give every Intent Contract item a clause id (the record id, stamp id@rev); invalidate work by re-running its scope queries against the watermark so new and re-scoped clauses count, not only cited ones; a change is mechanical (no rework) only through a fixed deterministic diff class or when the owner tags it non-semantic while approving? | Yes to all. |
| D-07 | Approved amendment: affected work parks at its next boundary (after the current tool call, with a checkpoint commit) and resumes fresh from the clause diff; accepted work is marked suspect; merged work the change affects may stay on main marked needs-re-verification, with releases and deployments in that area blocked until re-verified? | Yes to all. |
| D-25 | Envelope: eleven authored fields (id, kind, statement, owner, scope, strength, status, supersedes, slot, checks, basis) plus two harness stamps (rev, origin with taint), everything else derived? | Yes. |
| D-26 | Fold P8's three promotion stages into status by adding the value candidate (proposed, candidate, accepted, superseded, rejected)? This edits an agreed list. | Yes; one field instead of two that can disagree. |
| D-27 | Read the enforcement dimension from a record's checks (gate, independent acceptance, none) instead of storing it? | Yes. |
| D-28 | Add an on-violation load class: automated rules reach an agent only as a denial message and cost no context until broken? | Yes; the largest context lever after the floor. |
| D-29 | Only records with a slot key may override a wider record (nearest wins for advisory); same-slot mandatory disagreement escalates to owners? | Yes. |
| D-09b | Tier line: two derived fields, retention (long-term or back-stock) and load (always, task, on-demand); labelled non-authoritative synthesis counts as long term while it lists the versions it derives from and can be rebuilt? | Yes. |
| D-12 | Conflict and poisoning: the rule's owner owns its slot key; the harness sets origin taint that summaries cannot launder; tainted findings reach durable status only when an owner re-authors them; two independent origins for any promotion from lookups? | Yes to all. |
| D-41 | While an agent's challenge to one of your rules waits for you, it keeps complying, unless it shows a security, data-loss or irreversible harm confirmed by a trusted source or check, in which case dependent work parks? | Yes. |

## 6. How work runs, merges and recovers
| # | Question | Recommended answer |
|---|---|---|
| D-13 | Verifier findings return as one bounded record routed by class (defect to builder, plan flaw to architect, Contract ambiguity to an amendment for you), capped at two returns then escalate; the architect cannot alone reject a Contract-anchored finding; and when verifier and builder read your clause differently and independent re-readings also split, the question comes to you rather than the verifier's reading winning? | Yes; K = 2; if re-readings agree the finding stands without asking you. |
| D-10 | Merging: main never holds unfinished increments (only complete, verified ones); an increment is as small as one reviewable change; awareness stays event-only, with an overlap-failure threshold of about 1 in 10 before adding a one-line awareness event; merge to main without you is allowed for non-reserved changes? | Yes to all. |
| D-11 | Orchestrator owns budgets inside your ceiling, retry versus replan versus escalate, and the reduce step for parallel results; enforcement and counting sit elsewhere; only verification and the queue may issue done-verified; nine named termination outcomes (the ninth, interrupted, for runs ending by crash or lost host, resumed automatically by rule); wall-clock as a soft limit? | Yes to all. |
| D-44 | Raw traces, and partial work from interrupted or parked runs, kept until the work item's outcome is accepted plus 30 days (never cleaned up while the item is parked), secrets and personal data redacted before anything longer; approvals, waivers and other authority records stay long term? | Yes; you may change the window. |
| D-58 | Readiness of each increment scaled by four tiers computed from what it touches, with the irreversible tier coming to you (this answers Q09)? | Yes. |
| D-80 | The harness may commit the workspace after every tool call that changed files, on the work item's own branch, so a crash loses at most one tool call; the commits are squashed at merge and never count as evidence? [Changed by D-14 and D-97: trusted snapshots run under your own account unless D-99(b) is adopted; planted Git code is mitigated by a clean clone and disabled hooks, not removed.] | Yes. |
| D-83 | When a merged increment breaks main or fails a later check, the harness reverts it first without asking you, as long as nothing was released or deployed; a deployed change's rollback is your call? | Yes. |
| D-84 | While the queue or CI is down, each work item may stack up to two verified, unmerged increments before it parks? | Yes; you may change the number. |
| D-85 | A failing test at the queue gets one automatic re-run on the same commit; a test that then passes is flagged as flaky to its owner, and a flaky test in the acceptance suite is only quarantined by you? | Yes. |

## 7. Safety: isolation, credentials, outside text
| # | Question | Recommended answer |
|---|---|---|
| D-71 | Threat posture: defend against agents taking shortcuts and against untrusted content and project-supplied configuration, and treat deliberately hostile code from outside parties as out of scope until you accept outside contributions? [Changed by D-14 and D-97: under hooks-only a deliberately hostile agent is detected, not prevented, on your machine.] | Yes. |
| D-74 | Protected set: add everything that decides how checks run, every harness and agent configuration or instruction file, and Git internals? [Changed by D-14 and D-97: local protection is advisory; the protected set is enforced at the host and at merge (see D-98).] | Yes. |
| D-77 | A "this check looks wrong" action for builders, costing one enum value in an existing action, measured in the pilot? | Yes. |
| D-78 | Changes to the trusted pieces or enforcement configuration (base-harness upgrades and anything crystallized from orchestration included) count as changing authority or approval rules and need you; crystallized steps never enter the trusted pieces? | Yes. |
| D-42 | Text from outside sources (issue trackers, tickets, web pages) never decides what work does: it reaches agents only as quoted, untrusted evidence and cannot set scope or a work item's basis? | Yes. |
| D-43 | Requests from a folder for extra tools are approved by you (or a delegate), never by the role that asked, and never take effect in the work item that asked? | Yes, you as default approver. |

## 8. Context measure, vocabulary, models and the pilot
| # | Question | Recommended answer |
|---|---|---|
| D-08 | Adopt the context measure breakdown (M1 floor, M2 peak, M3 mean, M4 total as secondary), the delivery gate that stops it being gamed, harness-enforced caps as pilot parameters, and lookups in throwaway investigator contexts that return bounded finding records? | Yes; caps are calibrated in the pilot, not now. |
| D-09 | Adopt the ten-component grouping as working vocabulary (not a service count), the record catalogue, the lifecycle names and the enforcement placement table? | Yes as working vocabulary. |
| D-15 | Semantic organization: the outputs that count are the records and the code-derived structure map; success is a fresh agent finding the right context at lower per-request size; the nearness measure stays open until you recall it? [Changed by D-14 and D-97: the measure you recalled (how near definitions are) is not yet confirmed to mean graph distance in the code map; say so if it does.] | Yes. |
| D-16 | Delivery as separately shippable pieces, cut as in piece-contracts (thirteen pieces plus a shared scope resolver, records the only coupling, no interface enlarges an agent's context), deployed as about three trust zones with contracts per piece, first slice Records, Human Channel and Elicitation with the no-model rule-delivery check beside it? [Changed by D-14 and D-97: under hooks-only the trusted zone is the repository host with CI and your machine is not trusted for enforcement; a separate local user is a third zone only if D-99 adopts it.] | Yes as a working cut. |
| D-36 | Agent-facing surface limited to two optional actions (lookup, emit), compared in the pilot with a zero-tool outbox variant, keeping whichever has less standing context? | Yes. |
| D-37 | When a policy record changes during active runs: block new runs until enforcement is redeployed and re-check running work at the queue; a tightened prohibition you mark urgent halts active runs? | Yes. |
| D-46 | Each role runs on a fixed model tier, strong by default; a cheaper tier for a slot only after it passes a test on labelled cases; no learned routing until the pilot has labels? | Yes. |

## 9. Reports and what you see
| # | Question | Recommended answer |
|---|---|---|
| D-59 | End-of-work report: layout A (action first) as the report, with the ledger (layout B) as its detail? | Yes. |
| D-60 | Show the away digest the first time you return after something was parked, otherwise nothing? | Yes. |
| D-61 | After a long run of quickly accepted defaults, the tool offers a pause, never stopping on its own? | Yes. |

## 10. Because of your machine, hooks only (D-14)
| # | Question | Recommended answer |
|---|---|---|
| D-100 | Do you accept that an agent on your own account can read and write whatever your account can (your files and credentials, its own clone and hooks), while the gate, the hidden tests and main are protected by file ownership and the host's branch protection, so a misbehaving agent is caught at the gate and the host and not stopped on your machine? | Yes. |

## 11. Naming, grouping and where information lives (your side note)
| # | Question | Recommended answer |
|---|---|---|
| D-101 | Is the tool you meant by "graphify" the open-source Graphify-Labs tool (the /graphify skill, graphifyy on PyPI)? If it is another tool, name it. (From the naming and code-map proposal, N-1.) | Yes. |
| D-103 | Are the top-level area names and glossary terms yours to approve once per area during elicitation, with every name below them owned by agents? (N-3.) | Yes. Your words become folder and type names, so they should be your words. |
| D-104 | On existing repositories, is the naming and grouping convention applied per area on first touch and never as a bulk restructure, unless you ask for one? (N-4.) | Yes. It follows the ratchet already proposed for existing repositories. |

## 12. Dynamic orchestration and the code map (2026-12-12)
| # | Question | Recommended answer |
|---|---|---|
| D-109 | May a model-free measurement of code-map options run on Concord and one other repository of yours, despite "No pilot yet"? It needs no agent and no model cost. (C-4.) [Changed by D-14 and D-97: one model-free run (graphify on Concord) already happened on 2026-12-12 at your request; D-121 asks whether such requests count as exceptions.] | Yes, because it runs no agent; your "No pilot yet" can stand for everything else. |

## 13. Found by the check for forgotten items (2026-12-12)
| # | Question | Recommended answer |
|---|---|---|
| D-116 | Local merges skip the checks your repository host runs today. Should the local gate run every required host check, or should the host re-run them as a required backstop? (D-62 and D-69 assume the host checks keep running.) | The local gate runs every required host check; the host re-run stays optional. Agents decide the mechanism and report; I list it here only because it changes what stops a bad merge. |
| D-124 | Per-tool-call checkpoint commits in an agent-writable clone run planted Git hooks under your account. Engineering fix: the gate account commits from a clean clone with hooks disabled, or the per-call commits are dropped. (Replaces the moot trusted-snapshot item D-87.) | Gate account from a clean clone, hooks disabled. Agents decide and report. |
| D-125 | One machine carries the parallel agents and the gate: pin the gate's toolchain, cap concurrent agents by machine budget, and keep the gate environment reproducible? | Yes. Agents decide and report. |
| D-126 | Evidence hardening (R-G) is not running: relabel it as deferred until a load-bearing claim becomes decision-critical? | Yes. |
| D-127 | Work that spans repositories (a library and its consumer): defer, with the first such work item as the trigger? | Yes. |

## 14. Building on omp (2026-12-13)
| # | Question | Recommended answer |
|---|---|---|
| D-130 | Where does TurboGoost's own configuration on omp live (omp's six options in the capability inventory, file 06 B1), and which settings are locked against agents and projects? | The agents choose the smallest option that keeps operator settings out of agent reach and report it. |
| D-134 | TurboGoost's own install, upgrade and regression test suite (needs 16.7, 16.8): defer, with the first change to TurboGoost itself as the trigger? | Yes. |

## 15. Second-pass refinements (each refines an earlier item; if you already answered the earlier one, tell me whether the refinement changes your answer)
| # | Question | Recommended answer |
|---|---|---|
| D-88 | When code contradicts its own visible labels or your accepted docs in an area you own, the agent may correct the code without asking; you are asked once per area at bring-up as the recommended answer on that area's card? (Refines D-63.) | Yes. |
| D-89 | If a later change you make to the Contract shows merged work is now wrong, it is fixed forward by a priority work item rather than reverted automatically; automatic revert stays for work that fails the same intent it passed? (Refines D-07 and D-83.) | Yes. |
| D-90 | Your clauses are scoped to areas of the product, with features used only as labels for grouping and reports; still one Contract per project? (Refines D-39.) | Yes. |
| D-91 | "Critical" has one meaning (success and proof, data and security, money, irreversibility, or anything you mark critical); critical clauses get one confirmation card showing wording and example together? (Refines D-04, D-30, D-40.) | Yes. |
| D-92 | Adding a public interface counts as standard risk (T1) until released, changing or removing one as consequential (T2), and risk is judged separately for each part of a split decision? (Refines D-58.) | Yes. |
| D-93 | Any new recurring cost (a monthly service, for example) is yours to approve even when it fits inside the budget ceiling? (Refines D-11.) | Yes, because a recurring cost outlives the work item. |
| D-94 | A test that fails then passes on an automatic re-run counts as a pass only if the same test has failed intermittently on main before? (Refines D-85.) | Yes. |

## Answered (recorded in principles section 13)
| # | Answer | Tap record |
|---|---|---|
| D-114 | First principle: you wrote "we already established this." Read as: the meaning is the agreed section 3 wording (agents experiment within constraints; material changes escalate) with P5. No completion of your cut-off sentence is written for you. | cmsg_01NLY134FkEfRrBkaroxA9bg5Si3hRpBD5ZKRgRtzsVt4z (your typed message) |
| D-115 | OS: "Assume linux and no". Linux; cross-platform is not a requirement. | cmsg_01NLY134FkEfRrBkaroxA9bg5Si3hRpBD5ZKRgRtzsVt4z |
| D-118 | Paying for models: "several, and it shouldnt matter." Several providers; the design must not depend on the payment model. Each provider's permitted sign-in route (for example an API key for Claude in a third-party harness) is engineering. | cmsg_01NLY134FkEfRrBkaroxA9bg5Si3hRpBD5ZKRgRtzsVt4z |
| D-119 | Who it is for: "for now, but it shouldnt matter". Personal for now; the design must not depend on it. | cmsg_01NLY134FkEfRrBkaroxA9bg5Si3hRpBD5ZKRgRtzsVt4z |
| D-133 | Editing alongside agents: "not usually but it shouldnt matter". The design tolerates hand edits without depending on them. | cmsg_01NLY134FkEfRrBkaroxA9bg5Si3hRpBD5ZKRgRtzsVt4z |
| D-129 | System prompt: approved as a working proposal (decision-ready R1): TurboGoost is the only writer of a short prompt; package text suppressed; no generic behavioural rules. | cmsg_01NLY134FkEfRrBkaroxA9bgUsMoCbi9sxtk5ypemoQFFv (decision card) |
| D-106 | Search by meaning: approved as a working proposal (R2): behind the lookup verb, on for large repositories or after a failed locate. | cmsg_01NLY134FkEfRrBkaroxA9bgUsMoCbi9sxtk5ypemoQFFv |
| D-110 | How far "dynamic" goes: approved as a working proposal (R4, DY-C). | cmsg_01NLY134FkEfRrBkaroxA9bgUsMoCbi9sxtk5ypemoQFFv |
| D-111 | Approved as a working proposal: Fence and route frame orchestration, D14 revised (R7). | cmsg_01NLY134FkEfRrBkaroxA9bg3DmpPrvZRNzvhLngwjuDxk (decision card) |
| D-113 | Approved as a working proposal: Single agent loop by default (R8). | cmsg_01NLY134FkEfRrBkaroxA9bg3DmpPrvZRNzvhLngwjuDxk (decision card) |
| D-112 | Approved as a working proposal: Maturity ladder dropped from the kept Concord list (R9). | cmsg_01NLY134FkEfRrBkaroxA9bg3DmpPrvZRNzvhLngwjuDxk (decision card) |
| D-105 | Approved as a working proposal: Code plus records now; concept edges from prose, PDFs, images deferred (R10). | cmsg_01NLY134FkEfRrBkaroxA9bg3DmpPrvZRNzvhLngwjuDxk (decision card) |
| D-56 | Approved as a working proposal: Recommendation on every question except critical clauses, where you answer first (R11). | cmsg_01NLY134FkEfRrBkaroxA9bg3DmpPrvZRNzvhLngwjuDxk (decision card) |
| D-102 | Approved as a working proposal: Contract and rules beside the code; only the hidden set apart (R12). | cmsg_01NLY134FkEfRrBkaroxA9bg3DmpPrvZRNzvhLngwjuDxk (decision card) |
| D-45 | Approved as a working proposal: models only draft or flag in authority and enforcement paths (round 3). | cmsg_01NLY134FkEfRrBkaroxA9bgBhSEsoLpVTuVxoBhLNgUSV (your typed message) |
| D-19 | Approved as a working proposal: five-layer ladder, checks before model calls (round 3). | cmsg_01NLY134FkEfRrBkaroxA9bgBhSEsoLpVTuVxoBhLNgUSV (your typed message) |
| D-107 | Approved as a working proposal: name-level first, exact resolution per task kind (round 3). | cmsg_01NLY134FkEfRrBkaroxA9bgBhSEsoLpVTuVxoBhLNgUSV (your typed message) |
| D-108 | Approved as a working proposal: pinned behind our verbs over a thin core (round 3). | cmsg_01NLY134FkEfRrBkaroxA9bgBhSEsoLpVTuVxoBhLNgUSV (your typed message) |
| D-95 | Approved as a working proposal: own layer governed as a project; code-ification only when building shows a frequent step (round 3). | cmsg_01NLY134FkEfRrBkaroxA9bgBhSEsoLpVTuVxoBhLNgUSV (your typed message) |
| D-96 | Approved as a working proposal: deferral and cut list adopted (round 3). | cmsg_01NLY134FkEfRrBkaroxA9bgBhSEsoLpVTuVxoBhLNgUSV (your typed message) |
| D-120 | Approved as a working proposal: trigger is the start of building (round 3). | cmsg_01NLY134FkEfRrBkaroxA9bgBhSEsoLpVTuVxoBhLNgUSV (your typed message) |
| D-121 | Approved as a working proposal: no Concord comparison now; your own requests are recorded one-offs (round 3). | cmsg_01NLY134FkEfRrBkaroxA9bgBhSEsoLpVTuVxoBhLNgUSV (your typed message) |
| D-123 | Approved as a working proposal: plan Part 4 definition accepted (round 3). | cmsg_01NLY134FkEfRrBkaroxA9bgBhSEsoLpVTuVxoBhLNgUSV (your typed message) |
| D-122 | Approved as a working proposal: card-style questions where you already read, terminal fallback (round 3). | cmsg_01NLY134FkEfRrBkaroxA9bgBhSEsoLpVTuVxoBhLNgUSV (your typed message) |
| D-128 | Approved as a working proposal: needs inventory is the checklist (round 3). | cmsg_01NLY134FkEfRrBkaroxA9bgBhSEsoLpVTuVxoBhLNgUSV (your typed message) |
| D-01 | Q19, second major principle: you selected "Semantic organization was #2" (number one is free agent experimentation, number two is semantic organization; the principles are complete). Q19 closed. | cmsg_01NLY134FkEfRrBkaroxA9bg3Lbr12DtSkmmFptYrp14Xo |
| D-117 | What may leave your machine: answered in substance, in your words (cmsg_01NLY134FkEfRrBkaroxA9bg2oqqbUgtFF9Qauhbi6Ztv2): "we want to disable telemetry where we can and it's not needed, but we definitely will be using external providers for things like voyage ai for embedding models or providers etc. pretty open". Outside services are allowed; telemetry off where possible. Which services is engineering, reported. | cmsg_01NLY134FkEfRrBkaroxA9bg2oqqbUgtFF9Qauhbi6Ztv2 (your typed message) |
| D-131 | Where the route library and journaled resume are built on omp: you wrote "We should extend Eval if possible otherwise add or create pi package". So: omp's eval first; a ported or new Pi package only if eval cannot carry it. Recorded in your words; nothing is selected beyond that order. | cmsg_01NLY134FkEfRrBkaroxA9bg2oqqbUgtFF9Qauhbi6Ztv2 (your typed message) |
| D-132 | Is the "smallest complete change" rule what you meant by "Simple and fast is best", advisory or mandatory: you answered "Yes!" and then "Advisory" (cmsg_01NLY134FkEfRrBkaroxA9bgGvHB5Bag4BwUQnUyzdAXB2). So it is an advisory rule, delivered by scope where relevant, not part of the always-on load. | cmsg_01NLY134FkEfRrBkaroxA9bg2oqqbUgtFF9Qauhbi6Ztv2 and cmsg_01NLY134FkEfRrBkaroxA9bgGvHB5Bag4BwUQnUyzdAXB2 (your typed messages) |
| D-14 | Where agents run: you selected "Your machine, hooks only" (agents run directly on your dev machine behind harness hooks; simplest, but a shell command can get around path controls). Not the recommended disposable container or VM per run. | cmsg_01NLY134FkEfRrBkaroxA9bgEDrH34UFtNeX2XL6zLG5ef (decision card) |
| D-18 | Pilot: you selected "No pilot yet" (the design stays theoretical; the parts only a pilot can close remain designed but unproven). Not the recommended model-free first block. No experiments are to be run for now, including the model-free block; your earlier clearance to run experiments is superseded until you say otherwise. | cmsg_01NLY134FkEfRrBkaroxA9bg9JtMJhUqMUA4DqXwrN4b8Y (decision card) |
| D-32 | Replaced by D-86 and closed with it. | see D-86 |
| D-72 | Who can trigger work: you selected "No, only me" (only you start work; outside text can still appear in fetched pages, but nobody else can aim it at an agent). | cmsg_01NLY134FkEfRrBkaroxA9bgGVJMHLXKimKZmVQRbj5amQ (decision card) |
| D-75 | Repository host: you selected "Yes, it's enforced" (branch protection is enforced on your private repositories), so the host can be the trusted layer. | cmsg_01NLY134FkEfRrBkaroxA9bg1eBWmX4QximxG9XGQ4GMSP (decision card) |
| D-86 | Builder visibility of the acceptance test: you selected "Clause and examples only" (builder sees the clause and the examples you confirmed; tests in a protected store outside the repo; a hidden case per critical clause). Closes D-86 and D-32. | cmsg_01NLY134FkEfRrBkaroxA9bgTAyF9XpxD6HvqP66NPwnYy |
| D-97 | Where the hidden acceptance tests and the merge gate run: you typed your own answer (not an offered option): "as ci on the machine (pre local merge) , scripted". So the gate and acceptance tests run as a scripted CI step on your own machine before a local merge, not on the repository host. | cmsg_01NLY134FkEfRrBkaroxA9bgMcFbSrMBxLAkEEqPuZqiBj (your typed message) |
| D-98 | Where authority records live: re-read as engineering after D-97 and D-99, so decided by the agents and reported, not asked: the canonical main is the gate-owned local repository; the host is its mirror and backstop (hooks-only proposal section 9). | agent-owned (no tap) |
| D-99 | What protects the local gate and its hidden tests: you did not pick an option and wrote "Lots of simple and fast ways to do this on machine that don't require a ton of abstraction. Simple and fast is best". Recorded in your words and as your general design preference. The mechanism is an agent-owned engineering choice reported in the hooks-only proposal section 9 (plain file ownership and permissions: one extra account owning the gate, the hidden tests and main). | cmsg_01NLY134FkEfRrBkaroxA9bg92ctE2emEbMkRMxcaX8Lf3 (your typed message) |

## Parked until a pilot is wanted (Jon chose "No pilot yet", D-18)
Not answered; asked again only if a pilot is wanted.
| # | Question | Recommended answer |
|---|---|---|
| D-24 | Bar for building the gap finder beyond a script: unique finds on at least one in ten seeded omissions, no worse precision, lower peak context? | Yes, as the default; you may change it. |
| D-48 | Run E10 (divergence slot test) and E11 (materiality replay) before E7, using your labels or a delegate's, on one of your repositories (or this project's agreements if no contracts exist yet)? | Yes; you name the repository and the labeller. |
| D-49 | Judge any store's organization by tokens-to-locate (90th percentile) and peak lookup context, subject to at least 90% locate success and zero use of a wrong or stale item? | Yes. |
| D-50 | Calibrate caps by running the same tasks under a ladder of caps and choosing the smallest within a margin of uncapped delivery; margin 10 points for the pilot? | Yes; tighter in the follow-up. |
| D-51 | Use replayed recent commits from the pilot repository as the main tasks, with one live feature for elicitation, rather than only live work? | Yes. |
| D-52 | Pilot baselines: default omp, restricted omp with rules in an always-loaded file, and an oracle brief; Concord left out of the pilot and compared later (Q20)? | Yes. |
| D-53 | May the pilot aggregate per-request token counts from your existing local agent session logs (aggregates only; nothing else leaves your machine)? | Yes. |
| D-54 | Thresholds that count as worth it: at least 30% lower peak context than the status quo for TurboGoost's delivery, at least 20% lower tokens-to-locate for an organization aid? | Yes as defaults; you may change them. |
| D-55 | Pilot budget: one model you already use, pinned to one version, ceiling about 300 million input tokens before you are asked again? | Yes; you name the model. |
| D-79 | Security canaries (E13) run in the pilot and on every base-harness or enforcement change? [Changed by D-14 and D-97: canaries also test every guarantee that is only detective under hooks-only.] | Yes. |

## Moot or replaced (kept so the ids stay stable; say so if you want one back)
| # | Question | Why |
|---|---|---|
| D-20 | Keep omp.sh as working assumption until the implementation spikes (no change)? | Already an agreed working assumption (omp.sh, principles section 11). |
| D-30 | For critical (mandatory) clauses, you see the acceptance check's one-line Given/When/Then in the one-at-a-time queue before it joins the protected suite? | Replaced by D-91. |
| D-39 | One Intent Contract per project, with each feature's answers added as clauses under a feature scope node, rather than a Contract per feature? | Replaced by D-90. |
| D-47 | Treat self-evolving orchestration first as crystallization: steps that prove consistent may be proposed for replacement by code (or a cheaper tier) through the promotion gate with a demotion trigger, anything in the authority path needing your approval; model-driven rewriting stays a later hypothesis (H01, H10)? | Replaced by D-95. |
| D-73 | Credentials: agents never hold long-lived credentials; each run gets a token that can push only its own branch and dies when the run is superseded; only the merge queue writes main; the model key stays outside agent environments? [Changed by D-14 and D-97: on your own account an agent's shell can read whatever the account holds, so this becomes: no long-lived or broad credentials in reach, scoped short-lived tokens only, the rest removed from the account or moved to another user (see D-99).] | Cannot be met on your own account under hooks-only (D-14); replaced by D-100 and the file-ownership mechanism. |
| D-76 | Network per role: builders and verifiers have no network except a read-only package source; investigators get the web but no workspace and no write tools? [Changed by D-14 and D-97: hooks cannot block network from a shell, so this holds only if D-99(d) is adopted, otherwise advisory.] | Same as D-73. |
| D-81 | If a crash leaves an external action (deploy, publish, send, payment) with an unknown outcome, it is never retried automatically and waits for you? | Deferred by D-96. |
| D-82 | After two losses at the queue caused by other work, an increment gets the right of way in its area; one more loss sends it back to the architect, not to you, unless it needs more budget? | Deferred by D-96. |
| D-87 | Agents hold no credentials at all: the harness snapshots their work and pushes it to their branch, and model calls go through a gateway outside the agents' environment that also counts budget and measures context size? (Refines D-73 and D-80.) [Changed by D-14 and D-97: agents holding no credentials cannot be met on your own account as it stands; it depends on D-99.] | Same as D-73. |

## Research notes bearing on open decisions (2026-12-13; no decision changed or added)
From `backstock/research/context-quality-and-context-engineering/` (CAFE(S), ACM Queue 2026; Breunig's talk and its HN thread). Evidence and inference only.
- **D-08 (context measures):** CAFE(S) could define what "correct" means beside the size measures; a model-free brief check (actionability, fidelity, security, efficiency) would add no model tokens. Whether the definition is adopted is a new question for you, raised in the research file, not yet given an id.
- **D-42 (outside text):** CAFE(S) frames the risk as whether attacker-controlled text is in the context at all; supports routing outside text to investigators and giving builders findings only.
- **D-102 (information beside the code):** CAFE(S)'s placement principle (quality depends on where context lives) supports it.
- **D-110 (how far dynamic):** context-inertia evidence suggests the route may need planned fresh contexts inside a long task, not only at boundaries.
- **D-129 (who writes the system prompt) and D-36 (small agent surface):** repetition in a prompt signals fighting the model's training; familiar tool shapes cost less.
- **D-95 (self-improvement):** reports of self-written skills drifting over months support the cautious line and a retirement path for durable records.

## Where the details are
Each question is traced to its source proposal in [../proposals/README.md](../proposals/README.md); ask for any id and I will quote the reasoning and evidence. Proposals: [../proposals/README.md](../proposals/README.md).

- **D-118 (paying for models), research 2026-12-13:** Anthropic's terms do not allow a Claude subscription login in third-party harnesses (omp included); API key or cloud provider is the permitted route; since 2026-06-15 programmatic use draws on a separate monthly credit, then API rates or a stop (`backstock/research/gap-filling/01` E1). No decision changed. **D-134:** the gap-filling note leans to pinned operator-level install now and a regression suite as the upgrade gate (`gap-filling-options-2026-12-13.md` §3.5); the recommended answer above is unchanged until Jon says otherwise.

- **2026-12-14:** Jon answered D-114, D-115, D-118, D-119 and D-133 and reconfirmed D-18 (cmsg_01NLY134FkEfRrBkaroxA9bg5Si3hRpBD5ZKRgRtzsVt4z); D-110 became a research question. Counts updated: 94 open, 18 answered.

- **2026-12-14, decision-ready round 1** (`decision-ready-round-2026-12-14.md`): new evidence and leans for D-129 (lean: TurboGoost is the only writer of a short system prompt; no generic behavioural rules), D-106 (lean: search by meaning behind the one lookup verb, on for large repositories or after a miss), D-08 (lean: fork an investigator only for large reads or untrusted text), D-110 (lean DY-C) and the meaning of "correct" context. No recommended answer above changed until Jon says so.

- **2026-12-14:** Jon approved all five leans of decision-ready round 1 as working proposals (cmsg_01NLY134FkEfRrBkaroxA9bgUsMoCbi9sxtk5ypemoQFFv): D-129, D-106 and D-110 moved to Answered; the D-08 refinement (investigators only for large reads or untrusted text) and the CAFE(S) definition of correct context recorded in principles §13. Counts: 91 open, 21 answered.

- **2026-12-14, decision-ready round 2** (`decision-ready-round-2-2026-12-14.md`): leans for D-111 (yes, D14 revised), D-113 (yes), D-112 (drop), D-105 (code plus records now), D-56 (recommendation except on critical clauses, where Jon answers first), D-102 (yes). No recommended answer above changed until Jon says so.

- **2026-12-14:** Jon approved all six leans of decision-ready round 2 (cmsg_01NLY134FkEfRrBkaroxA9bg3DmpPrvZRNzvhLngwjuDxk); D-111, D-113, D-112, D-105, D-56, D-102 moved to Answered. Counts: 85 open, 27 answered.

- **2026-12-14, decision-ready round 3** (`decision-ready-round-3-2026-12-14.md`): leans for D-45 and D-19 (adopt both), D-107 (exact resolution on per task kind), D-108 (pinned behind our verbs), D-95, D-96 (yes), D-120 (trigger: start of building), D-121 (no comparison; Jon's own requests are allowed one-offs), D-123 (accept plan Part 4's definition), D-122 (card-style questions where Jon already reads), D-128 (yes). No recommended answer above changed until Jon says so.

- **2026-12-14:** Jon approved all round 3 leans ("Approve all", cmsg_01NLY134FkEfRrBkaroxA9bgBhSEsoLpVTuVxoBhLNgUSV); eleven decisions moved to Answered. Counts: 74 open, 38 answered.
