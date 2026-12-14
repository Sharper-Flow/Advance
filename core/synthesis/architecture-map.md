# TurboGoost architecture map (theoretical, living)

**Version:** v1.1, 2026-12-13 (body rewritten; the previous body is archived at `backstock/history/superseded-drafts-2026-12-11/architecture-map-v0.10-body-2026-12-12.md`). **Phone version:** [architecture-map-at-a-glance.md](architecture-map-at-a-glance.md) / [html](architecture-map-at-a-glance.html). **Visual:** [architecture-map.html](architecture-map.html).
**What this is:** a map of where concepts sit and how they relate. It is not a design, selects no technology and decides nothing. Nothing here promotes a hypothesis or a proposal.

> **Under revision [R]:** orchestration (layer L5). Jon, 2026-12-12: "code as orchestration, and it needs to be dynamic af" (principles §1). The proposed frame is a fixed fence and a dynamic route (`../proposals/dynamic-code-orchestration-2026-12-12.md`); questions D-110 to D-113 are unanswered.

## Labels
| Tag | Meaning | Source of truth |
|---|---|---|
| **[A]** Agreed | Confirmed by Jon | `../agreements/principles-and-decisions.md` (section given); index: `../agreements/agreements-at-a-glance.md` |
| **[P]** Proposal | Recommended, not approved | `../proposals/` and `../open-questions/decisions-for-jon.md` (D-id) |
| **[H]** Hypothesis | Unvalidated mechanism | `../hypotheses/architectural-hypotheses.md` (H01 to H16) |
| **[O]** Open | No answer yet | `../open-questions/open-questions.md`, `gap-list-2026-12-11.md` |
| **[R]** Under revision | Being reviewed | named in the notice above |
| **[E]** External evidence | Research | `../../backstock/research/` |
| **[I]** Inference | Reasoning, not a finding | marked where used |

Hard rule: a proposal stays a proposal until Jon approves it **[A §9 and later]**. Jon's words are quoted only in the principles file.

## 1. North star and drivers
- North star **[A §7]**: the agent works on the problem; the harness manages what the agent needs to know.
- Leading measure **[A §11]**: the smallest context any model sees at once (M1 floor, M2 peak, M3 mean; M4 total is secondary).
- Who decides depends on who owns the domain **[A §11]**; the Intent Contract is Jon's, the Engineering Plan is the agents' **[A §5]**.
- Second principle **[A §13 D-01]**: semantic organization. Jon, 2026-12-11/12: naming, grouping and hierarchy are "EVERYTHING"; only what most agents should not see is kept apart from the codebase **[A §13]**.
- "Simple and fast is best" **[A §13 D-99]**: where two designs meet the same agreed guarantee, prefer the simpler and faster.
- omp.sh is a working assumption, not a commitment **[A §11]**. Jon: "omp.sh is based on pi so we can use pi extensions/plugins and make our own" **[A §11]**; route work goes on omp’s eval first, a Pi package only if eval cannot carry it **[A §13 D-131]**. What omp has and lacks: `../../backstock/research/omp-capability-inventory/` **[E]**. Outside providers are allowed, telemetry off where possible **[A §13 D-117]**. The "smallest complete change" rule is advisory **[A §13 D-132]**. Concord is not the base ("not a good enough base", principles §1); its elements remain sources **[A §12]**.

## 2. Layers
```
 L1 GOVERNANCE        three decision domains; five independent dimensions            [A]
 L2 CONTRACT / PLAN   Intent Contract (Jon) | Engineering Plan (agents)              [A]
 L3 INFORMATION       records with authority, durability, enforcement, scope;
                      home in or beside the code, hidden set apart                   [A + P]
 L4 JIT CONTEXT       small fresh brief per task; code map asked first               [A + P]
 L5 ORCHESTRATION     fence (fixed code) + route (dynamic code)                      [A + P, R]
 L6 VERIFICATION      independent acceptance, local gate, promotion, measurement     [A + H]
 X1 ENFORCEMENT       hooks-only level; local gate; file ownership; host backstop    [A + P]
 X2 BUDGETS, OBSERVABILITY  limits, stopping, event log, reports                     [A + O]
```
Layers are responsibility groups, not services or a count anyone agreed **[A §2]**. The assembled components (C1 to C10) and records are in `architecture-components-and-flows.md` (v1.0).

| Layer | What is agreed | What is proposed or open |
|---|---|---|
| L1 | Three domains; authority, durability, enforcement, scope and change control independent **[A §2]**; approvals P1 to P10 **[A §9]**; only Jon starts work **[A D-72]** | Ownership resolution details (D-02); decision ladder and model slots **[P]** |
| L2 | Contract/plan split **[A §5]**; extensive up-front elicitation, grill-me format, no question limit **[A §11, §12]**; builders see clause and confirmed examples, never tests **[A D-86]** | Elicitation catalogue, sufficiency, gap finder (vector analysis is an inclination, not a decision) **[P]**; whether the Contract lives in the repository (D-102) |
| L3 | Separate logical stores before physical **[A §6]**; semantic plus durability-tier organization **[A]** | Default home beside the code; naming conventions N1 to N12; minimum record schema; area = folder **[P, D-101 to D-105]**; graph retrieval **[H12, H14]** |
| L4 | Mandatory-by-scope delivery by deterministic lookup, retrieval on demand, fresh contexts **[A]** | Code map (derived, rebuilt after each merge, pointers under a size cap, queried by the harness first); lean: a thin core of our own, graphify as a pluggable resolver; on omp the language server already supplies exact answers (lean P2, `../proposals/code-map-on-omp-2026-12-12.md`); no technology selected **[P, D-106 to D-109]** |
| L5 | Direction: code as orchestration, self-evolving within limits **[A §1]**; dynamic **[A §1]**; no universal sequence **[A §1, §3]**; serialized test-gated merge queue run by plain code **[A §10]** | Fence and route; options O1 to O6, default a single agent loop; five fixed step sequences to loosen; two Concord elements to cut or reshape **[P, R, D-110 to D-113]** |
| L6 | Independent verification **[A §9]**; promotion stages **[A §9 P8]**; gate and hidden tests as a scripted CI step on Jon's machine before a local merge **[A D-97]** | Gate account mechanism **[P]**; measurement and pilot parked **[A D-18: no pilot yet]**; verifier independence **[H]** |
| X1 | Hooks-only on Jon's machine **[A D-14]**; host branch protection enforced **[A D-75]**; enforcement outside the model **[A §9 P10]** | One `gate` OS account owning gate, hidden tests, clean clone, log, canonical main **[P]**; what cannot be protected on his own account is his risk acceptance (D-100) |
| X2 | Instrumentation over narration **[A §3]** | Budget tiers, stopping, report format **[O]**; recovery and ninth outcome `interrupted` **[P]** |

## 3. Primary flow: intent to promotion (acts, not a sequence) **[R]**
Acts a work item may involve: Intent (ownership pass, up-front elicitation) → investigate → architect an increment → admit (working set, decision classification, ownership lookup) → build context (brief plus mandatory set) → execute → verify → local gate and merge → promote → report. Loops: verifier to architect; gate rejection to a fresh context; next increment. Any act: a reserved decision parks (independent work continues); an amendment proposal goes to Jon. **Proposed [P]:** this is the *fence*: preconditions on each act. The *route* (which acts, in what order, with which agents) is chosen per task as dynamic code; the default is one agent loop. Promotion boundary (current focus): task-local proposal → validated candidate → owner-accepted durable, with supersede for rollback and findings-not-code **[A §9 P5, P8]**.

## 4. Where the fourteen concerns land
Concerns are design questions, not fourteen services **[A §8]**.
| # | Concern | Layer | Status |
|---|---|---|---|
| 01 | Recursive decomposition | L5 | **[R]**; bounded depth and stopping **[O]**; H03 |
| 02 | Context isolation | L4 | **[A]** principle; H06, H07 |
| 03 | Adaptive orchestration | L5 | **[A]** direction; **[R]** dynamic route **[P]** |
| 04 | Dynamic delegation | L5 | **[H]** H03; within authority **[O]** |
| 05 | Evidence-driven replanning | L2, L5 | **[A]** shape; invalidation by stamp **[P]** |
| 06 | Harness-model interaction | L4, L5 | **[H]** H07; omp.sh working assumption **[A]** |
| 07 | Verification and escalation | L6 | **[A]** independent verification; **[H]** H09 |
| 08 | Intent preservation | L2 | **[A]** split; enforcement by gate and protected paths **[P]** |
| 09 | Result synthesis | L6 | **[P]** one return record; thin |
| 10 | Durable state and memory | L3 | **[A]** lifecycle; home beside the code **[P]** |
| 11 | Concurrency | L5 | **[A]** serialized queue and isolation; **[H]** H11 |
| 12 | Budgets and stopping | X2 | **[O]** |
| 13 | Observability | X2 | **[A]** instrumentation; measures parked (no pilot) |
| 14 | Security and trust | X1 | **[A]** hooks-only level; threat model **[P]** |

## 5. Dependencies (what must be settled before what)
- Mandatory-set computation needs the minimum schema and scope semantics; with area = folder **[P]** the schema shrinks.
- Promotion depends on authority (who accepts) and status fields.
- Orchestration may evolve only inside the fence; it must not authorize its own protected edits **[H02]**. Under the proposed frame the fence is fixed code the agent cannot edit.
- Graph and code-map retrieval depend on the naming conventions and records that exist; conventions first.
- Sufficient agreement before production (Q09) is a property of the L2 to L5 handoff; elicitation comes first.
- The local gate's guarantees depend on file ownership on Jon's machine (D-99 closed as agent-owned engineering) and his risk acceptance (D-100).

## 6. Missing, unvalidated and decided-not-to-run
- **Not run, by Jon's choice [A D-18 "No pilot yet"]:** all experiments E1 to E15, the semantic-organization pilot, model-free code-map measurements (needs D-109), and any measurement of naming conventions.
- **Evidence limits [E]:** verifier independence by fresh context versus different model is a hypothesis; rule-count decay is model-dependent; no independent controlled study shows a code-graph tool lowers cost of correct context; dynamic-orchestration evidence is indirect and not professional software work.
- **Context quality research 2026-12-13 [E, I]:** CAFE(S) supplies a definition of correct assembled context for L4 and the measures; context-inertia evidence points to planned fresh contexts inside long tasks (same mechanism as the resume brief); placement-as-quality supports L4 load classes and naming. Not folded into any layer; see full-picture §19 and `backstock/research/context-quality-and-context-engineering/`.
- **Still open:** authority-aware conflict resolution (recency must not beat authority); invalidation mechanism details; poisoning defence; measurable "semantic nearness" (H12, H14); format of the end-of-work report; retention windows.
- **Decisions waiting on Jon:** `../open-questions/decisions-for-jon.md` (94 open and 18 answered as of 2026-12-14; 10 parked; 9 moot or replaced). Sorting in `completion-tracker.md` section 12 (its his/engineering split predates the 2026-12-14 answers).

## 6a. Base harness (omp.sh), kept apart from the design **[E, P]**
The needs inventory (`needs-inventory.md`, 192 needs, checklist B1 to B16) is the yardstick **[P, D-128]**. Against it omp states eleven of sixteen, three partly (a brief-only child, an operator lock, memory routing) and one not at all (a stable API); its hooks see arguments, not shell effects; defaults lean open; Windows is supported; the Pi package audit found stacking packages adds about 60% to omp’s starting load. Answered 2026-12-14: D-115 ("Assume linux and no"). Open: D-129 (who writes the system prompt; Jon: "keep the size small as possible"), D-130 (where TurboGoost’s configuration lives).

## 7. Proposals folded in (none approved)
Minimum record schema; piece contracts; model slots and decision ladder; semantic organization and pilot; grill-me flow; brownfield bring-up; threat model; crash recovery; second-pass walkthrough merges and cuts; hooks-only analysis and gate account; simplicity lens (plan Part 4a); structure as information; naming, placement and code map; code map build, wrap or adopt; dynamic code orchestration; needs inventory; omp capability inventory; code map on omp; Pi package audit. Index: `../proposals/README.md`.

## 8. Relationship to other material
`principles-and-decisions.md` (agreed) → `agreements-at-a-glance.md` (derived index) → `decisions-for-jon.md` → `turbogoost-architecture-plan.md` (the converging plan) → `completion-tracker.md` → `architecture-components-and-flows.md` (components, records, lifecycle) → `full-picture.md` → this map. External research is in `backstock/research/`, kept apart from our notes.

## 9. Update protocol
- Add a finding under its layer with its tag and file; change a tag only when Jon approves **[H]/[P] to [A]** in the principles file.
- Keep tags in step with `open-questions.md`; mark, never delete, a disappeared id.
- Bump the version and add one line below. Regenerate the glance version.

**Change log**
- v1.1 2026-12-13: omp facts and Jon’s answers on egress, advisory lean rule, eval first and prompt size added (sections 1, 6a, 7); counts updated.
- v1.0 2026-12-12: body rewritten for everything agreed through 2026-12-12 (card answers D-01, D-14, D-18, D-32/D-86, D-72, D-75; typed D-97 and D-99; "Simple and fast is best"; naming, grouping and hierarchy; Concord "not a good enough base"; dynamic orchestration) and proposals through R-P. L5 under revision. Older change-log lines (v0.1 to v0.10) are in the archived body.
