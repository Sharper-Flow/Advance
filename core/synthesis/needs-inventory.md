# TurboGoost needs inventory (base-harness-neutral)

**Version:** v0.1, 2026-12-12. **What this is:** one list of everything TurboGoost needs (components, features, requirements, constraints, qualities), stated as *what* is needed, independent of omp.sh or any other base. It is meant to be the checklist a base harness (omp.sh, opencode or another) is measured against later. Jon asked for it "before we start designing around omp.sh" (message cmsg_01NLY134FkEfRrBkaroxA9bg7L3pUPwag4cVXj1CHbtX5N): "lets list all of the solutions we need. ie all the components, features, requirements, etc".

**Status note, 2026-12-14:** Jon answered D-114, D-115, D-118, D-119 and D-133 (cmsg_01NLY134FkEfRrBkaroxA9bg5Si3hRpBD5ZKRgRtzsVt4z; his words are in `../open-questions/decisions-for-jon.md`, Answered). Rows below that still cite those ids as open (for example 1.5, 3.16, 16.2, 16.3, 16.5, 16.6 and B13) predate the answers; sections 19 and 20 carry the answers. The rows' labels are left for the next inventory revision so no need is relabelled without review.

**What this is not:** not a design, not a selection of mechanisms or technologies, not an agreement. It adds no need of its own except those marked **M** (missing), which are flags for Jon, not additions. Where a mechanism is proposed elsewhere it is named only as the source, so the need can be judged apart from it.

**Derived file.** Where it differs from [principles-and-decisions.md](../agreements/principles-and-decisions.md), the principles file wins and this page is stale.

## Status labels
| Label | Meaning |
|---|---|
| **A** | Agreed: Jon approved it, or his own words are recorded in the principles file (section cited). "A-words" means only his statement is agreed; how it is met is open |
| **P** | Proposal awaiting Jon (file or decision id cited) |
| **H** | Hypothesis (H01 to H16) |
| **E** | External evidence only (research, measurements); not a decision |
| **I** | Inference in this inventory |
| **R** | Under revision (orchestration, pending D-110 to D-113) |
| **O** | Open decision; the id says where (D-nn in [decisions-for-jon.md](../open-questions/decisions-for-jon.md), Q-nn in [open-questions.md](../open-questions/open-questions.md)) |
| **M** | Missing: nothing in the documents covers this need yet |

Sources are abbreviated: **§n** = principles section; **Skel Dn** = skeleton piece Dn of the [recommended design](../proposals/recommended-design-proposal-v0.1.md) (approved as working skeleton, mechanisms provisional); **Cn** = component group in [architecture-components-and-flows.md](architecture-components-and-flows.md); **audit #n** = [forgotten-items-audit](../../backstock/history/superseded-drafts-2026-12-11/forgotten-items-audit-2026-12-12.md) finding.

## 0. The inventory in one screen
- **17 areas, 192 needs.** Each is tagged with its status and source. Roughly two in five rest on agreements or Jon's own words, two in five are proposals, and the rest are mixed, hypotheses, evidence only or missing.
- **The shape the needs imply** (not a design): a small fixed *fence* (authority, gates, merge queue, mandatory-rule delivery, limits, enforcement) that agents cannot edit; a dynamic *route* (how work is split, ordered, delegated, retried) chosen per task **[A-words §1; P fence and route, R]**; versioned records as the only coupling; fresh small contexts built per task; a human channel for Jon; and instrumentation for everything.
- **What a base harness must supply** is pulled out in section 18, so omp.sh or an alternative can be checked line by line.
- **Uncovered needs (M):** 14, listed in section 19. The largest: Jon's machine OS and the cross-platform requirement, what data may leave the machine, how models are paid for and changed, who TurboGoost is for, where Jon sees questions and reports, non-functional acceptance, product secrets, dependency updates, Jon editing alongside agents, and how TurboGoost itself is installed, upgraded and tested.
- **Context and token cost** is judged per area (one line each, "Cost" rows) against the agreed leading measure: the size of what a model sees at once **[A §11]**, with the cost of *correct* context as the frame **[A §7]**.
- **Questions only Jon can answer:** section 20.

---

## 1. Purpose, principles and measures of success
| # | Need | Status | Source | Open |
|---|---|---|---|---|
| 1.1 | Be the next-generation replacement for Concord as a professional agentic software-engineering harness | A | §1 | |
| 1.2 | North star: the agent works on the problem; the harness manages what the agent needs to know | A | §7, foundation §6 | |
| 1.3 | Leading measure: deliver the project with an absolute minimum context load, meaning the size of what a model sees at once; total tokens secondary | A | §11 | Threshold for "delivered" and the reported measures: D-08 (P) |
| 1.4 | Judge every part by the cost of correct context, never by raw tokens; the smallest context is not always sufficient; never compress away exceptions, qualifiers or dependencies | A | §7, foundation §7 | |
| 1.5 | Principle #1, "free agent experimentation" (card wording) | A (numbering), meaning **O** | §13 D-01 | **D-114**: his sentence stopped at "but"; nothing is judged against it yet (audit #1) |
| 1.6 | Principle #2, semantic organization of both the harness and agent output, by meaning and by a durability tier | A | §3, §10, §13 | |
| 1.7 | "Simple and fast is best": where two designs meet the same guarantee, prefer the simpler, faster one | A-words | §13 | |
| 1.8 | Not "rigidly workflow-done" (Jon on Concord): no imposed universal production sequence | A-words, A | §1 | How far to loosen existing items: D-111, D-112 |
| 1.9 | Cover the fourteen solution concerns (decomposition, context isolation, adaptive orchestration, delegation, replanning, harness-model interaction, verification and escalation, intent preservation, result synthesis, durable state, concurrency, budgets and stopping, observability, security) with defensible answers, not fourteen services | A | §8 | |
| 1.10 | Research existing work before inventing; cheap, generous lookups, especially early | A | §3, foundation §4 | |
| 1.11 | Model-agnostic and provider-neutral | A (as hypothesis constraint) | foundation §7, §7 | Model and provider lifecycle: **M**, D-118 |
| 1.12 | A definition of "the picture is complete" that ends the theoretical phase | P | plan Part 4, tracker §1 | **D-123** (audit #16) |
| 1.13 | A cost-per-accepted-outcome measure beside per-request context | E, earlier framing | backstock 2026-12-09 checklist; recommended design §4 | Dropped from core (audit #7); **M** as an agreed measure |

**Cost:** these are measures, not machinery; they cost nothing in context. 1.3 and 1.4 are what every other area is judged by.

## 2. Intent capture and elicitation
| # | Need | Status | Source | Open |
|---|---|---|---|---|
| 2.1 | A user-governed **Intent Contract**: goals, high-level requirements, acceptance criteria, nonnegotiable constraints, authority boundaries | A | §5 | Lives in the repository or not: **D-102** |
| 2.2 | Extensive up-front elicitation of everything in Jon's ownership domains, with no question limit, closing as many gaps as possible before implementation | A | §11, §12 | |
| 2.3 | Grill-me format: Jon gets one question at a time; the agent holds the batch | A | §12 | |
| 2.4 | An ownership pass first: sort each concern into Jon's, the agent's or established | P | elicitation proposal; D-03 | D-03 |
| 2.5 | A catalogue of user-owned concerns in which every item ends decided, delegated, declined or not applicable | P | elicitation proposal; D-03, D-22 | D-03, D-22 |
| 2.6 | A stopping rule for the up-front stage that is not a count: code-checked coverage conditions plus Jon declaring enough | P | grill-me proposal H1 to H8; D-03 | D-03 |
| 2.7 | A gap finder that maps understandings and answers to find gaps ("some type of vector analysis") | A-words (strong inclination, not a decision), mechanism P | §12; gap-finder proposal | D-21, D-24 (parked) |
| 2.8 | A recommended answer on every question, with the consequence of each option | P | D-56 | D-56 |
| 2.9 | "Ask me later" with a trigger (when work reaches the area, a milestone, a date) | P | D-57 | D-57 |
| 2.10 | Answers become scoped records (clauses with ids), not standing context; Jon's verbatim answer kept as provenance | P | D-04, D-06 | D-04 |
| 2.11 | One meaning of "critical" and one confirmation card for critical clauses (wording plus example) | P | D-91 | D-91 |
| 2.12 | Testability: each clause carries an observable check, or is listed as unverified in the report | P | record-schema proposal; D-40 | D-40 |
| 2.13 | Amendments to intent through a first-class "propose amendment" action; Jon approves | A | §5, §9 P8 | |
| 2.14 | Only Jon's own design choices enter the Contract; the rest go to the agent's plan | P | D-17 | D-17 |
| 2.15 | Elements from Charcoal and Concord research, not their practice | A | §12 | |
| 2.16 | Area names and glossary terms in Jon's words, approved once per area | P | D-103 | D-103 |

**Cost:** elicitation adds no standing context if no model holds the interview: a fresh context drafts each round and plain code presents it **[P grill-me]**. The cost is Jon's attention, the scarcest resource; the proposals spend it on decisions only, with facts looked up **[P]**. Unmeasured: abandonment under one-at-a-time questions (grill-me proposal names it as the real cost).

## 3. Decision governance and authority
| # | Need | Status | Source | Open |
|---|---|---|---|---|
| 3.1 | Three decision domains: human judgment, agent judgment, established constraints; responsibility boundaries, not work types | A | §4 | |
| 3.2 | Five independent dimensions per decision or rule: authority, durability, enforcement, scope, change control | A | §4 | |
| 3.3 | Who decides follows who owns the domain; no global default | A | §11 | Unclear or straddling ownership: **D-02** |
| 3.4 | An agent-governed **Engineering Plan** the agent revises within the Contract | A | §5 | |
| 3.5 | A short closed list of decisions reserved for Jon | A | §9 P1 | |
| 3.6 | Classification of a decision by the harness from observable facts (paths, dependency or schema diffs, budget), never by the proposing agent | A | §9 P1 | |
| 3.7 | Agent approval of another agent's plan change when independent and a deterministic gate passes, with a record | A | §9 P2 | |
| 3.8 | Park, don't guess: a reserved question blocks only dependent work; irreversible defaults to deny | A | §9 P3 | |
| 3.9 | Waive (owner only, with record, scope, reason, expiry) and stop (anyone with standing) | A | §9 P4 | |
| 3.10 | Policy is a record with an owner and a strength, not its own authority class | A | §9 P6 | |
| 3.11 | Agents may challenge a rule with evidence; the challenge goes to the owner; no silent override | A | §4, Skel D10 | Behaviour while waiting: D-41 |
| 3.12 | Escalate material changes in outcome, cost, risk or user-approved choices | A | §3 | |
| 3.13 | Readiness of an increment scaled by risk tier computed from what it touches | P | D-58, D-92 | D-58 |
| 3.14 | Any new recurring cost goes to Jon | P | D-93 | D-93 |
| 3.15 | Changes to trusted pieces, enforcement config or the base harness count as changing authority rules and need Jon | P | D-78 | D-78 |
| 3.16 | Ownership records able to name more than one owner | P | D-119 recommendation | **D-119** (audience) |

**Cost:** zero model context when a predicate decides (31 of 58 judgment points are plain code **[P model slots]**); one card per reserved event for Jon. Risk: a growing reserved list turns into an interruption cost **[E L-M, DORA]**.

## 4. Records, knowledge and promotion
| # | Need | Status | Source | Open |
|---|---|---|---|---|
| 4.1 | Versioned records with owner, scope, status, supersedes pointer, provenance, version stamp; supersede, never edit | A | §9 P7 | |
| 4.2 | Rule strength separate from enforcement mechanism: advisory, mandatory-waivable, mandatory-fixed | A | §9 P7 | |
| 4.3 | Work records the Intent version it was checked against, so stale results are found by comparing stamps | A | §9 P7 | |
| 4.4 | Promotion in three stages (task-local proposal, validated candidate, owner-accepted durable), gate outside the proposer | A | §9 P8 | Fold into status: D-26 |
| 4.5 | Durability derived, not stored; stale records withheld by default and shown only on request, labelled | A | §9 P8 | |
| 4.6 | Lazy invalidation by version stamp; impact sets only for reserved changes | A | §9 P8 | Clause-level detail: D-06, D-07 |
| 4.7 | Dependency ("requires") links authored by owners; inferred links only in the on-demand tier | A | §9 P8 | |
| 4.8 | Retrieved material is evidence to assess, not authority | A | §6 | |
| 4.9 | Separate logical stores before assuming physical databases | A | §6 | Physical store: deferred (T32) |
| 4.10 | A minimum envelope (eleven authored fields plus two harness stamps) | P | D-25 | D-25 |
| 4.11 | Scope inheritance and precedence: restrictions strictest-wins, defaults nearest-wins, same-scope disagreement escalates | P | Skel D3; D-29 | D-29 |
| 4.12 | Long-term versus back-stock tier line, and load classes (always, task, on-demand, on-violation) | A (the tier), P (the line) | §10; D-09b, D-28 | D-09b, D-28 |
| 4.13 | Conflict detection for free-text rules (slot keys, same-slot check) | P | research-gap proposals; D-12 | D-12 |
| 4.14 | Poisoning defence: harness-set origin taint that summaries cannot launder; owners re-author tainted findings | P | D-12 | D-12 |
| 4.15 | Findings, not code, promote from exploration; copying code only through a labelled route that passes the full gate | A | §9 P5 | |
| 4.16 | Default home for information in or beside the code; only what most agents must not see is kept apart | A-words, P | §13 naming note; structure-as-information | **D-102** |
| 4.17 | Retention of traces and partial work; redaction of secrets and personal data | P | D-44 | D-44 |
| 4.18 | Graph representation of definitions, rules and records with nearness | H | H12; Q16 | Jon's recalled metric unconfirmed (Q16) |

**Cost:** records cost almost nothing per record **[P]**; the gain is that only mandatory rules are always delivered, and automated rules can cost no context until broken (on-violation) **[P D-28, "largest context lever after the floor"]**. Building cost is high: about twenty-five record types **[P second-pass findings]**; the simplicity cuts address it **[P plan 4a]**.

*Research note 2026-12-13 [E, I]:* CAFE(S) ties fidelity to a mechanism that keeps context true (owners, freshness checks, periodic review); stamps (4.3, 4.6) catch change-driven staleness but not drift in non-record text or rules no longer true, and there is no retirement path for unused or conflicting durable records. Review effort proportional to reuse could scale the promotion gate by load class. See `backstock/research/context-quality-and-context-engineering/03-implications-for-turbogoost.md` §2. No need added.

## 5. Just-in-time context and delivery
| # | Need | Status | Source | Open |
|---|---|---|---|---|
| 5.1 | Context ephemeral by default; durable information stored outside any context | A | §7 | |
| 5.2 | Fresh contexts at task boundaries; no reliance on selective erasure of a live context | A | §7 | |
| 5.3 | Fresh agents resume from records without old transcripts | A | §7 | |
| 5.4 | A brief per task: intent, constraints, dependencies, accepted decisions, mandatory set | A | Skel D6 | |
| 5.5 | Mandatory rules computed deterministically from scope, never by semantic search alone | A | §6 | |
| 5.6 | A delivery manifest of rule ids actually sent, checked by set equality | A | Skel D4 | Needs a pre-call point on the serialized prompt (section 18) |
| 5.7 | The task declares its working set; the harness computes the rules and checks edits against it | A | §9 P10 | Strict or inferred: D-05 |
| 5.8 | Agents never decide which old transcript segments to keep | A | §7 | |
| 5.9 | Lookups in throwaway investigator contexts that return bounded findings | P | D-08 | D-08 |
| 5.10 | Harness-enforced context caps, calibrated as the smallest within a margin of uncapped delivery | P | D-08, D-50 (parked) | needs a pilot (D-18) |
| 5.11 | Context measures M1 floor, M2 peak, M3 mean, M4 total, with a delivery gate and rule-miss and stale-leak guards | P | D-08 | D-08 |
| 5.12 | Discovery on demand: grep and read first, an optional structural map, semantic retrieval only for non-mandatory material | A (lookups), P (rest) | §3; Skel D12 | |
| 5.13 | Agent-facing surface kept to at most two optional actions (lookup, emit) | P | D-36 | D-36 |
| 5.14 | A small always-loaded floor (prompt plus tool definitions) | E | measured omp floor, architecture 9a | Base-dependent (section 18) |

**Cost:** this area *is* the leading measure. Evidence: in fourteen walk-throughs no model saw more than about 12k tokens at once, and peaks came from tool input and output, not from delivery **[P second-pass]**. The floor is the base harness's prompt and tool set, measured for one candidate only **[E]**. Unmeasured: stale-leak and resumption rates, mandatory recall.

*Research note 2026-12-13 [E, I]:* CAFE(S) offers a definition of "correct" context (clarity, actionability, fidelity, efficiency as signal-to-noise, security) for the measures in 5.11; brief (5.4) may lack an explicit "done when" and "why" line; context-inertia evidence suggests planned fresh contexts inside long tasks, reusing the crash-recovery resume brief (options R0 to R3). See `backstock/research/context-quality-and-context-engineering/03-implications-for-turbogoost.md` §2 to §4. No need added.

## 6. Structure, naming and navigation
| # | Need | Status | Source | Open |
|---|---|---|---|---|
| 6.1 | Naming schemas, grouping and hierarchy treated as "EVERYTHING" | A-words | §13 | |
| 6.2 | "Something like graphify for agents to use": a navigation tool over the code and records | A-words (a kind of tool) | §13 | Which tool he meant: D-101 |
| 6.3 | Naming and placement conventions (area names, grouping by what changes together, shallow hierarchy, one-line indexes, predictable paths, unique exported names) | P | naming proposal N1 to N12; H14 | |
| 6.4 | A derived, rebuildable code map, queried first, returning pointers under a size cap | P | naming and code-map proposals | D-105 to D-108 |
| 6.5 | Search by meaning only when a measured miss shows names plus the map are not enough | P | D-106 | D-106 |
| 6.6 | Conventions applied per area on first touch, never as a bulk restructure | P | D-104 | D-104 |
| 6.7 | The harness's own files organized by the same rules (semantic organization of the harness itself) | A | §3 | |
| 6.8 | Model-free organization checks (name uniqueness, drift, path predictability, map freshness, leak checks) | P | naming proposal §6; semantic-organization proposal | Not run (D-18) |

**Cost:** organization buys cost, not capability: cleaner repositories cut input tokens about 7% and revisits about a third with pass rate unchanged **[E M-]**; misleading names do more harm than none **[E M]**. A map that returns pointers, not bodies, adds little per request **[P]**; prose overviews raise cost **[E M]**.

## 7. Orchestration (route) and decomposition **[R: under revision pending D-110 to D-113]**
| # | Need | Status | Source | Open |
|---|---|---|---|---|
| 7.1 | Code as orchestration, and "it needs to be dynamic af" | A-words, A (direction) | §1 | How far "dynamic" goes: **D-110** |
| 7.2 | Orchestration not a fixed pipeline; nested loops and dynamic recruitment as candidates, no fixed tiers | A | §1, §3 | |
| 7.3 | Fence (outcome constraints) fixed code the agent cannot edit; route (split, order, delegate, retry) dynamic code chosen per task | P | dynamic-orchestration proposal | **D-111** |
| 7.4 | A default with no orchestration program: a single agent loop | P | D-113 | D-113 |
| 7.5 | A small coordination vocabulary (spawn fresh context, look up, fan out and gather, verify, loop until check passes, park, ask) | P | option O2 | |
| 7.6 | Revision of the route mid-run on evidence (stall, contradiction, failed check), within a replan budget | A (replanning concern), P (triggers) | §8 #05; option O4 | |
| 7.7 | Saved routes offered as examples | P | option O5 | |
| 7.8 | Incremental architect-then-implement loops; a verifier can pass work back to the architect | A | §3 | Expressed as outcome constraints, not steps (P) |
| 7.9 | Bounded depth, fan-out and stopping for decomposition | A (concern), P (limits) | §8 #01; D-11 | D-11 |
| 7.10 | Budgets: Jon owns the ceiling; the route spends inside it | A (ceiling is reserved), P | §9 P1; D-11 | D-11 |
| 7.11 | Named termination outcomes, each with a record, resume handle and partial work | P | D-11 | D-11 |
| 7.12 | Result synthesis by provenance; disputes adjudicated by a fresh context | P | research-gap B6 | D-11 |
| 7.13 | Replanning that invalidates affected downstream work | A (concern), P | §8 #05; D-06, D-07 | D-06, D-07 |
| 7.14 | Delegation to sub-agents within bounded authority (a sub-agent never widens authority) | A (concern), P | §8 #04; dynamic-orchestration §3 | |
| 7.15 | A decision model: rules, executable checks, bounded model call, disagreement checks, owner; ownership sets the highest automatic layer | P | D-19 | D-19 |
| 7.16 | Models never decide in the authority and enforcement path; they draft or flag | P | D-45 | D-45 |
| 7.17 | A model tier per role | P | D-46 | D-46; tension with dynamic routing and cheaper models (audit #13) |
| 7.18 | Smaller, cheaper or local models made viable by orchestration | Research track, not agreed | principles inventory (transcript) | **M** as a stated need (audit #13) |
| 7.19 | Order work by context locality and what is cached, not by strict roles | Transcript idea, not agreed | principles inventory | Passed to dynamic orchestration |
| 7.20 | In-flight work pinned to the fence version it started under | P | dynamic-orchestration R8 | |

**Cost:** the route adds little to any one request if the orchestrator holds only briefs and bounded returns, never transcripts **[I]**, but adds total tokens; generated workflows cost 2 to 10 times more and need a strong model **[E L-M]**. Holding a structure in code rather than prose raised adherence sharply **[E L-M, SOPBench E M]**. No source measures peak per-request context for fixed versus dynamic routes.

## 8. Agent runtime and the base-harness port
| # | Need | Status | Source | Open |
|---|---|---|---|---|
| 8.1 | Run one agent in a fresh context on a brief, through a thin port, so the design is not coupled to one base | A (avoid coupling), P (port) | §1, §11; C5 | |
| 8.2 | The base harness is a working assumption (omp.sh), not a commitment | A | §11 | **Q22** |
| 8.3 | Everything in section 18 (base-harness checklist) | mixed | | |
| 8.4 | Agent-writable memory and skill-minting off or routed through the promotion gate | P (from E) | C5 requirement 7 | |
| 8.5 | A hardening profile checked at every start (pinned version, project discovery off, fixed prompt and tools) | P | threat model TM-5 | |

**Cost:** the base sets the floor every request pays (section 5.14). Restricting tools and replacing the prompt cut the measured floor from about 7.9k to about 1.9k tokens for one candidate **[E measured]**.

## 9. Verification and acceptance
| # | Need | Status | Source | Open |
|---|---|---|---|---|
| 9.1 | Independent verification, never self-attestation | A | §3 | |
| 9.2 | Acceptance authored from the Contract by a context that has not seen the implementation | A | §9 P8 | Context versus model independence: H09 |
| 9.3 | A builder sees the clause and Jon's confirmed examples, never the tests | A | §13 D-86 | |
| 9.4 | Hidden tests in a protected store outside the product repository, one hidden case per critical clause | A | §13 D-86 | |
| 9.5 | Deterministic gates; escalation on executable results, not model confidence or judge scores | A (gates), P | Skel D8, D13 | |
| 9.6 | State-asserting scenarios and mutation-style checks of rules | A (kept Concord element) | §10 | |
| 9.7 | A bounded return record for verifier findings, routed by class, capped then escalated | P | D-13 | D-13 |
| 9.8 | A "this check looks wrong" action for builders | P | D-77 | D-77 |
| 9.9 | Flaky-test handling (one re-run; quarantine only by Jon) | P | D-85, D-94 | |
| 9.10 | Non-critical clauses without a check merge and are listed as unverified | P | D-40 | |
| 9.11 | Non-functional acceptance (performance, UI or visual, accessibility) | **M** | audit C | |

**Cost:** one review pass per verified increment **[P]**; the hidden suite costs no builder context by design **[A D-86]**.

## 10. Integration, parallel work and merging
| # | Need | Status | Source | Open |
|---|---|---|---|---|
| 10.1 | Isolation per agent; agents do not check on each other | A | §10 | |
| 10.2 | Each verified increment merges through a serialized, test-gated queue run by plain code | A | §10 | |
| 10.3 | The gate and hidden tests run as a scripted CI step on Jon's machine before a local merge | A-words | §13 D-97 | |
| 10.4 | Protection of the gate and tests by simple, fast on-machine means that keep D-86 true | A-words; mechanism agent-owned | §13 D-99 | Mechanism: hooks-only §9 (P) |
| 10.5 | The repository host's branch protection as backstop | A | §13 D-75 | |
| 10.6 | Event-only awareness: the harness tells an agent only about events that concern it | A | §10 | Threshold for more: D-10 |
| 10.7 | Exploratory, unverifiable or reserved work stays parked on its branch | A | §10 | |
| 10.8 | Main holds only complete, verified increments; increment size | P | D-10 | D-10 |
| 10.9 | Revert first when a merged increment breaks main (unless released) | P | D-83 | |
| 10.10 | The local gate runs every check the host enforces today, or the host re-runs them | P | D-116 | **D-116** |
| 10.11 | One machine carries the agents and the gate: resource caps, a reproducible gate toolchain | P | D-125 | D-125 |
| 10.12 | Work that spans repositories (library and consumer) | **M** (deferred) | D-127 | D-127 |

**Cost:** the queue is plain code and costs no model context **[A]**; awareness is added only if measured overlap justifies its context cost **[A §10]**. Overlap rates are unmeasured anywhere **[E]**.

## 11. Enforcement, security and trust
| # | Need | Status | Source | Open |
|---|---|---|---|---|
| 11.1 | Prohibitions and capabilities enforced independently of model compliance | A | §8 #14, §9 P10 | |
| 11.2 | Agents run on Jon's dev machine behind harness hooks; no container or VM per run | A | §13 D-14 | |
| 11.3 | Every guarantee labelled with the isolation level it needs; hooks are containment for accident, not a barrier | P | hooks-only proposal | |
| 11.4 | Only Jon starts work | A | §13 D-72 | |
| 11.5 | Roles set authority and capability ceilings in a place the agent cannot write | A | §9 P10 | |
| 11.6 | Folders may request tools but never grant them; requests approved by Jon, effective after the requesting work item | A, P | §9 P10; D-43 | D-43 |
| 11.7 | A protected set: Contract files and clause-level acceptance statements (host rules, CODEOWNERS), plus everything that decides how checks run, harness and agent config, Git internals | A (core), P (extension) | §9 P8, §13 note; D-74 | D-74 |
| 11.8 | Outside text (pages, tickets, dependencies) only ever reaches agents as quoted, untrusted evidence | P | D-42 | D-42 |
| 11.9 | The main adversary is the building agent gaming its own checks; also untrusted content and project-supplied config | P | threat model | |
| 11.10 | Git and tests never run with gate rights inside an agent-writable clone (checkpoint commits vs planted Git hooks) | P | D-124 | D-124 |
| 11.11 | Jon's acceptance that an agent on his account can reach what his account can | P | D-100 | **D-100** |
| 11.12 | Security canaries for every guarantee that is only detective | P (parked) | D-79 | parked (D-18) |
| 11.13 | What may leave the machine (code or context to services other than the model provider) | **A-words** (Jon, 2026-12-12: outside providers such as Voyage AI embeddings allowed, "pretty open"; telemetry off where possible) | audit #8; principles §13 | D-117 answered in substance |
| 11.14 | Product secrets and environment configuration for the code being built, as distinct from agent credentials | **M** | audit C | |

**Cost:** every control sits outside the model and adds nothing to what a model sees, except a one-line denial message **[P threat model]**. The cost is build and operating complexity, which "Simple and fast is best" bounds **[A §13]**.

## 12. Recovery and run durability
| # | Need | Status | Source | Open |
|---|---|---|---|---|
| 12.1 | Execution can resume; what persists and who controls it is defined | A (concern) | §8 #10 | |
| 12.2 | Recovery rebuilds from records and never replays a transcript; a small resume brief | P | crash-recovery proposal | |
| 12.3 | A crash loses at most a bounded amount of work (checkpoints) | P | D-80 | D-80, D-124 |
| 12.4 | Dead runs detected and fenced so they cannot write after being replaced | P | crash-recovery proposal (epoch parts cut by plan 4a) | |
| 12.5 | External effects (deploy, publish, send, pay) recorded as intent then receipt; never auto-retried when the outcome is unknown | P (deferred) | D-81, D-96 | D-96 |
| 12.6 | An "interrupted" termination outcome | P | crash-recovery proposal | |
| 12.7 | Automatic recovery actions reversible; nothing irreversible, reserved or budget-raising happens in recovery | A (P1, P3), P | §9; crash-recovery §0.9 | |

**Cost:** about 1k tokens per resume brief, no transcript ever re-enters a context **[P]**.

## 13. Human interface and reporting
| # | Need | Status | Source | Open |
|---|---|---|---|---|
| 13.1 | A question tool that shows Jon one question at a time from a batch | A | §12 | |
| 13.2 | A Human Channel with no model in it: admits, orders and presents questions, captures answers verbatim | P | grill-me proposal; piece contracts | |
| 13.3 | An end-of-work report of everything the agent decided, switched or substituted, produced by instrumentation, not narration | A | §3 | Layout: D-59 |
| 13.4 | An away digest when Jon returns after something was parked | P | D-60 | |
| 13.5 | A coverage report for elicitation | P | grill-me proposal | |
| 13.6 | Approval and amendment cards; a pause offer after many quickly accepted defaults | P | D-61 | |
| 13.7 | Where Jon sees cards, reports and the digest (terminal, web, phone, notifications) | **M** | audit #17 | **D-122** |
| 13.8 | A way for Jon to stop work (single change or all active runs) | A (stop), P (urgent halt) | §9 P4; D-37 | |

**Cost:** plain code; no model context. Cost is Jon's attention and where the surface lives.

## 14. Instrumentation, measurement and evaluation
| # | Need | Status | Source | Open |
|---|---|---|---|---|
| 14.1 | Instrumentation over narration: diffs, tool results, tests, provenance, approvals captured automatically | A | §3 | |
| 14.2 | An event log the agents cannot write | P | C10, S6 | |
| 14.3 | Evidence for diagnosis, comparison, replay and improvement | A (concern) | §8 #13 | |
| 14.4 | Measures of retrieval recall, missed constraints, downstream correctness, latency and tokens | A (open question) | foundation §8 | Q6 |
| 14.5 | Canary rules disclosed in the harness log, never in the agent's context | A | §9 P8 | |
| 14.6 | Gold labels owned by Jon or a named delegate | A | §9 P8 | |
| 14.7 | A common evidence rubric; a claim is citable only with read depth and confidence | A | §9 P8 | |
| 14.8 | Experiments that turn the theory into evidence | A (allowed earlier), now deferred | §13 D-18 | **D-120** (pilot trigger); Jon 2026-12-14: "we are designing, not yet building" |
| 14.9 | Budget counting kept out of any fail-open piece | P | piece contracts | |

**Cost:** zero model tokens for capture **[A]**. Without a pilot trigger the leading measure cannot be checked (audit #7).

## 15. Bring-up, existing repositories and migration
| # | Need | Status | Source | Open |
|---|---|---|---|---|
| 15.1 | Start on an empty or an existing repository through one process | P | brownfield proposal | |
| 15.2 | Found material (instruction files, READMEs, ADRs, Concord law) is evidence until its owner accepts it; gates that already enforce keep enforcing | P | D-62 | D-62, D-116 |
| 15.3 | Existing behaviour and passing tests preserved unless a clause says otherwise | P | D-63, D-88 | |
| 15.4 | Look up facts, ask Jon only decisions | P | brownfield §0; §3 lookups (A) | |
| 15.5 | Adopt conventions per area on first touch; new gates block only new violations | P | D-65, D-66 | |
| 15.6 | Concord cut over one repository at a time; elements as candidates, not practice | A (elements), P (cut-over) | §12; D-69 | D-69, D-121 |
| 15.7 | Old instruction files stop loading and become sources | P | D-70 | |

**Cost:** day-one brief is the floor plus a handful of lines rather than a repository's long instruction file **[P]**.

## 16. Platform, packaging and operations
| # | Need | Status | Source | Open |
|---|---|---|---|---|
| 16.1 | Ship as pieces that work together; records the only coupling | A-words (direction), P (cut) | §12; D-16 | D-16 |
| 16.2 | Cross-platform support, with charmbracelet/turtle as one candidate kind of tool ("for cross platform") | A-words (idea, candidate only); requirement **O** | §13; H16 | **D-115** (his OS); which platforms are in scope is **M** |
| 16.3 | Portable gate and harness file work if the machine is not POSIX | I | hooks-only §10 | D-115 |
| 16.4 | Base-harness upgrades and model changes governed as changes to trusted pieces | P | D-78 | D-78, D-118 |
| 16.5 | Model and provider lifecycle: versions, deprecation, outages, rate limits, subscription quotas | **M** | audit #9 | **D-118** |
| 16.6 | Who TurboGoost is for: Jon alone, a product later, or both | **M** | audit #10 | **D-119** |
| 16.7 | Installing, configuring, upgrading and uninstalling TurboGoost itself | **M** | I (not found in core) | |
| 16.8 | TurboGoost's own regression tests and the governance of its editable layer | P (governance), **M** (own test suite) | D-95; H10 | |
| 16.9 | Dependency and vulnerability updates as work (only Jon starts work rules out automatic triggers) | **M** | audit C | |
| 16.10 | Jon editing the same repository by hand while agents work | **M** | I (not found in core) | |

**Cost:** deployment shape costs no model context if no interface enlarges an agent's context **[P D-16]**; separate services cost more than one process except at trust boundaries **[E M]**.

## 17. Harness self-improvement
| # | Need | Status | Source | Open |
|---|---|---|---|---|
| 17.1 | Self-evolving orchestration as a research direction | A | §1 | |
| 17.2 | Product learning, in-task orchestration change and reusable harness improvement kept separate | A | §1 | |
| 17.3 | Cross-task improvement only behind regression gates, rollback and held-out outcomes | H, P | H10, Q17; D-95 | |
| 17.4 | Crystallization: steps that prove consistent may become code through the promotion gate, never entering trusted pieces | P (deferred) | D-47, D-95 | ratchet risk toward rigidity (dynamic-orchestration review) |

**Cost:** crystallized steps move cost toward zero for repeated decisions **[P]**; evidence for model-rewritten orchestration is weak and showed forgetting **[E L]**.

*Research note 2026-12-13 [E L]:* a practitioner reports self-written agent skills accumulating conflicting fixes over six months and calls strategic forgetting unsolved; supports 17.3 and 17.4 and the case for retiring durable records. See `backstock/research/context-quality-and-context-engineering/02-breunig-talk-and-hn-discussion.md`.

---

## 18. What a base harness must supply (the checklist for omp.sh or any alternative)
Drawn from the needs above, stated without reference to any product. Source: architecture C5 requirements (P), threat model TM-5 (P), and the needs cited. "Must" lines are implied by agreements; "should" lines by proposals.
| # | Capability | Strength | From need |
|---|---|---|---|
| B1 | Start a fresh session or sub-agent with only a given brief | Must | 5.2, 5.4 |
| B2 | A point before each model call where the serialized prompt can be checked (manifest) | Must for a guaranteed manifest, else audit-only | 5.6 |
| B3 | A blocking pre-tool-call hook that fails closed | Must (defence in depth under D-14) | 11.2 |
| B4 | Operator-level configuration that agents and project files cannot overwrite | Must | 11.5, 11.7 |
| B5 | Project discovery (extensions, context files, skills, MCP) can be turned off | Must | 11.9, 8.5 |
| B6 | Per-role tool allowlist and a replaceable system prompt, so the floor stays small | Must | 1.3, 5.14 |
| B7 | Agent-writable memory and skill stores off or routable through the promotion gate | Must | 4.4, 8.4 |
| B8 | An event stream sufficient for instrumentation | Must | 14.1 |
| B9 | Programmatic, scriptable control so the route can be code and the fence can sit outside | Must | 7.1, 7.3 |
| B10 | Provider-neutral model access, with per-role model choice | Should | 1.11, 7.17 |
| B11 | Sub-agents inherit hooks and restrictions | Must | 7.14, 11.5 |
| B12 | A question tool, or a way to hand questions to one outside the harness | Should | 13.1 |
| B13 | Runs on Jon's operating system(s); cross-platform if that becomes a requirement | Must once D-115 is answered | 16.2 |
| B14 | Shell command visibility, or the option to route commands through an in-process interpreter | Should (H16) | 11.3 |
| B15 | A pinned version and stable extension API | Should | 8.5, 16.4 |
| B16 | A measured floor (tokens per request) at the restricted configuration | Must be measured | 1.3 |

**Match against omp.sh (external evidence, not a selection):** `backstock/research/omp-capability-inventory/` 02 matches omp 19.5.1 row by row against B1 to B16 (as reported by that thread: 11 stated, B1, B4 and B7 partly, B15 not stated, B16 only from the earlier measurement). Other bases can be matched the same way.

What the base does **not** need to supply, because the needs place it outside the harness: the merge gate and hidden tests (10.3), branch protection (10.5), file ownership for the gate (10.4), records and promotion (4.x), the Human Channel if it is plain code (13.2).

## 19. Needs nothing in the documents covers yet (M)
1. Jon's operating system and whether cross-platform is a requirement, and for which platforms (16.2; D-115).
2. What data may leave the machine (11.13; D-117).
3. Model and provider lifecycle and how models are paid for (16.5; D-118).
4. Who TurboGoost is for (16.6; D-119).
5. Where Jon sees questions, reports and digests (13.7; D-122).
6. Non-functional acceptance: performance, UI, accessibility (9.11).
7. Product secrets and environment configuration (11.14).
8. Dependency and vulnerability updates as work (16.9).
9. Work that spans repositories (10.12; deferred by D-127 proposal).
10. Installing, configuring and upgrading TurboGoost itself (16.7).
11. TurboGoost's own regression test suite (16.8).
12. Jon editing alongside agents in the same repository (16.10).
13. Smaller, cheaper or local models as a stated need (7.18).
14. A cost-per-accepted-outcome measure beside per-request context (1.13).

Items 10 to 12 are new in this inventory **[I]**; the rest come from the forgotten-items audit.

**2026-12-14 (cmsg_01NLY134FkEfRrBkaroxA9bg5Si3hRpBD5ZKRgRtzsVt4z):** item 1 answered ("Assume linux and no": Linux, not cross-platform); item 3 answered ("several, and it shouldnt matter": design stays provider- and payment-neutral); item 4 answered ("for now, but it shouldnt matter"); item 12 answered ("not usually but it shouldnt matter": tolerate, do not depend on). Options for items 6 to 14 are in `../open-questions/gap-filling-options-2026-12-13.md` §3 and §10 (proposals awaiting Jon; the M labels stay until he accepts them).

## 20. Questions only Jon can answer
Most are already on the decision list; the inventory only gathers the ones it depends on.
1. ~~What does "free agent experimentation" mean to you, and what came after the "but"?~~ Answered 2026-12-14 (cmsg_01NLY134FkEfRrBkaroxA9bg5Si3hRpBD5ZKRgRtzsVt4z; decisions-for-jon.md, Answered): "we already established this" (D-114).
2. ~~Which operating system do agents and the gate run on, and should TurboGoost be cross-platform?~~ Answered 2026-12-14 (cmsg_01NLY134FkEfRrBkaroxA9bg5Si3hRpBD5ZKRgRtzsVt4z; decisions-for-jon.md, Answered): "Assume linux and no" (D-115).
3. ~~Is TurboGoost for you alone, a product later, or both?~~ Answered 2026-12-14 (cmsg_01NLY134FkEfRrBkaroxA9bg5Si3hRpBD5ZKRgRtzsVt4z; decisions-for-jon.md, Answered): "for now, but it shouldnt matter" (D-119).
4. ~~May code or context go to services other than the model provider?~~ Answered 2026-12-12: yes, "pretty open"; telemetry off where possible (D-117, principles §13).
5. ~~How do you pay for models, and does a model or provider change need your approval?~~ Answered 2026-12-14 (cmsg_01NLY134FkEfRrBkaroxA9bg5Si3hRpBD5ZKRgRtzsVt4z; decisions-for-jon.md, Answered): "several, and it shouldnt matter" (D-118). Whether a model or provider change needs his approval is not covered by that answer.
6. **Where do you want to see questions, reports and the away digest?** (D-122.)
7. **How far does "dynamic" go: per task, mid-run, across tasks?** (D-110.) 2026-12-14: Jon answered "Investigate what is most beneficial"; now a research question, options in `../open-questions/gap-filling-options-2026-12-13.md` §11.
8. **Should the Intent Contract live in the repository beside the code?** (D-102.)
9. **What would make you want a pilot?** (D-120.) Without one, no need in this list can be shown to be met. 2026-12-14, Jon, verbatim (cmsg_01NLY134FkEfRrBkaroxA9bg9NtvZFqfgVsasCFPaNy582): "i do not think we have anything to pilot! we are designing, not yet building. no rush".
10. **Is this inventory the checklist you want a base harness measured against, and is anything missing from it?** (New.)
11. **Should CAFE(S)'s five properties define "correct" in "cost of correct context"?** (Research 2026-12-13; not yet on the decision list.)

## Change log
- v0.1 2026-12-12: first inventory, built from core/ (agreements through §13, the skeleton, hypotheses H01 to H16, open questions, gap list, decisions D-01 to D-127, plan v0.13, components v1.0, the 2026-12-11 and 2026-12-12 proposals, the forgotten-items audit) and, by index, backstock base-harness spikes S1 to S12 and the principles inventory. No decision made, no technology selected.
