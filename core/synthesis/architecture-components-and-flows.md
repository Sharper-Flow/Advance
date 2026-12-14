# TurboGoost architecture: components, interfaces, records and lifecycle (v1.0 of this document: bodies reconciled 2026-12-12)

**Date:** 2026-12-12. **Visual:** [architecture-components-and-flows.html](architecture-components-and-flows.html). **Companion:** [architecture-map.md](architecture-map.md) (the layer-and-tag map, v1.0; phone version [architecture-map-at-a-glance.md](architecture-map-at-a-glance.md)) stays the index of where each concept sits and what its status is.
**What this is:** the first assembled architecture on top of the approved working skeleton. It names the components and what each is responsible for, the interfaces between them, the records that flow, the lifecycle of one work item, where enforcement sits, how parallel agents fit, and where cost lands. Then it lists where the pieces do not yet join up.
**What this is not:** a schema or an implementation plan. Mechanisms are provisional, as the approval of the skeleton says. The components are harness-neutral; section 9b makes them concrete against omp.sh, which is Jon's **working assumption, not a commitment** [A §11].

> **Under revision [R], 2026-12-12:** orchestration. Jon said code as orchestration "needs to be dynamic af" (principles §1). This body now states the proposed fence-and-route frame **[P]** (`../proposals/dynamic-code-orchestration-2026-12-12.md`; questions D-110 to D-113 unanswered). Where a section says "route", the fixed ten-step sequence is gone; where it says "fence", the item is unchanged and agreed.

## Design drivers (agreed, 2026-12-11)
1. **Minimum context load is the leading measure of success** **[A §11]**. Jon: "however we build this we keep context to a spectacularly minified amount. The leading measure of success will be how well can we deliver this project with an absolute minimum context load needed!" Every component and step below is read against it; section 9a turns it into a budget view and a proposed way to measure it. This sits beside the agreed caution that the smallest context is not always sufficient and that exceptions, qualifiers and dependencies must not be compressed away **[A §7]**.
2. **omp.sh is the working assumption** **[A §11]**: "Let's assume we will use omp.sh". Section 9b.
3. **The Intent Contract is important** and the silent-decision question was called "a great question" **[A §11]**; see [../proposals/reserved-class-7-contract-silent-decisions.md](../proposals/reserved-class-7-contract-silent-decisions.md) (v2).
4. **Who decides depends on who owns the domain** **[A §11]**. Jon: "whether i decide or the agent decides something depends on who has ownership of that domain". So when the Contract is silent, the first question is *which domain owns this choice*, answered by deterministic lookup of ownership records; then the owner decides. Agent-owned: proceed and report. User-owned: Jon. Established constraints: apply as written.
5. **Extensive up-front elicitation of everything in Jon's ownership domains** **[A §11]**. Jon: "An EXTENSIVE amount -- this is part of the goal -- the agent must elicit as many possible answers from the user about the things that are in user ownership domains as possible UP FRONT." The design consequence is in step 1 of section 5 and the elicitation pattern in section 5a. Jon pointed at Sharper-Flow/Charcoal and its research; those findings are **pending** (a separate thread studies them), and join J24 is the hook.
6. **Context load means the size of what a model sees at once, not total tokens consumed** **[A §11]** (Jon: "correct, the first"). Section 9a is written to that definition.

## Labels
| Tag | Meaning |
|---|---|
| **[A §n]** | Agreed, with the section in `core/agreements/principles-and-decisions.md` (sections 9 and 10 cover P1 to P10, the working skeleton, the merge model, the Concord parts, semantic plus durability-tier organization) |
| **[A skeleton Dn]** | A piece of the approved sixteen-piece working skeleton. Agreed as the shape to develop and test against, open to revision by evidence |
| **[A merge]** | The approved parallel-agents-and-merging proposal |
| **[N]** | **New in this document, a proposal for Jon, not approved.** Mostly names, groupings and join points. Listed in [../proposals/architecture-additions-proposals-2026-12-11.md](../proposals/architecture-additions-proposals-2026-12-11.md) |
| **[H]** | Hypothesis (H01 to H12) |
| **[O]** | Open question or gap (ids from `core/open-questions/`) |
| **[E]** | External evidence, with confidence H/M/L, from `backstock/research/` |
| **[I]** | My inference |

Everything about omp.sh is a working assumption, not a commitment **[A §10]**; no component below depends on it.

---
7. **The design reflects what Jon decided on 2026-12-11 and 2026-12-12** **[A §13, §1]**: semantic organization is the second principle; builders see the clause and confirmed examples, never the tests; agents run on his machine behind hooks only; only he starts work; no pilot yet; the host enforces branch protection; the gate and hidden tests run as a scripted CI step on his machine before a local merge ("as ci on the machine (pre local merge) , scripted"); "Simple and fast is best"; naming, grouping and hierarchy are "EVERYTHING"; Concord is "not a good enough base"; code as orchestration "needs to be dynamic af".
8. **Proposals in this body are tagged [P]** and stay proposals until Jon approves them: information lives in or beside the code with only a hidden set separate; a code map for agents; the one-gate-account mechanism; the fence-and-route frame.

## 1. The architecture in one paragraph
The agent works on the problem inside a small, fresh context. Everything that a predicate over observable facts can decide is taken out of the model and done by plain code: which rules bind a task, whether a decision is reserved for Jon, whether work may merge, whether a record is stale. Durable truth lives in versioned records with explicit authority, outside any agent's context. Authority and prohibitions are enforced by a local gate script and file ownership on Jon's machine (hooks only is the chosen isolation level **[A §13 D-14]**), with the repository host's branch protection as backstop, never by model compliance. The fence is fixed code; the route a task takes is dynamic code chosen per task **[P]**. Models are used for the work itself, for independent verification, and for the grey zone where no predicate decides. Humans decide what only humans may. The harness records what happened as instrumentation, not narration. **[A §7, §3, §4; skeleton D1 to D16]**

## 2. Components and responsibilities
Ten components. They are *responsibility groups over the approved pieces D1 to D16*, not services, processes or a count anyone agreed **[A §2: no final count of layers or roles]**. Grouping and names are **[N]**; the pieces inside are **[A skeleton]**. Several components may be a single program, or code in a repository, or a CI job.

| # | Component | Responsible for | Skeleton pieces | Never responsible for |
|---|---|---|---|---|
| C1 | **Record Store** | **[P]** Default home: well-named files in or beside the code (scope by folder, kind by suffix, rev from Git); a separate hidden store only for hidden tests, gate, canaries, gold labels, event log and run state. Holding versioned records with owner, scope, status, supersedes pointer, provenance, version stamp; strength separate from mechanism; durability derived; organized semantically and by durability tier; indexes and reviewed link graph | D1, D2, D11 | Deciding who is right in a conflict; delivering anything to agents |
| C2 | **Scope and Delivery Engine** | Turning a task's declared working set plus role into the mandatory rule set; building the fresh-context brief; producing the delivery manifest; withholding stale records; serving on-demand retrieval for non-mandatory material | D3, D4, D6, D12 | Selecting mandatory rules by semantic search; compressing away qualifiers |
| C3 | **Authority and Escalation** | Classifying decisions from observable facts against the closed reserved list; routing reserved items to Jon; parking questions; recording waivers, stops, approvals; the first-class "propose amendment" action | D7, D13 (predicate layer) | Letting the proposing agent classify its own change |
| C4 | **Orchestrator (route)** **[R]** | **Fence part [A skeleton]:** admission against working sets, concurrency cap, workspace isolation, limits. **Route part [P, under revision]:** how a task is decomposed, ordered, delegated, retried and revised; chosen per task as dynamic code, default a single agent loop (option O1); incremental architect-then-implement loops remain available | D14 (to be revised, D-111) | Enforcement of protected edits; merging; dictating a universal step sequence |
| C5 | **Agent Runtime** | Running one agent in a fresh context on a brief, using the base harness (as a port, section 6). Does the work; looks things up generously and early | D12 (agent side) | Deciding which old context to keep; self-attesting success |
| C6 | **Verification** | Independent acceptance by a fresh-context author who has not seen the implementation; deterministic gates; state-asserting scenarios; mutation-style checks of rules | D8 | Accepting on the builder's own word |
| C7 | **Integration Queue** | A local script on Jon's machine **[A §13 D-97]**: serialized, test-gated, deterministic merge of verified increments, running the hidden acceptance tests; trial merge against main plus queued changes; version-stamp check; rejection payload | [A merge] | Being an agent; resolving semantic conflicts itself |
| C8 | **Promotion Gate** | Moving records across stages (task-local proposal, validated candidate, owner-accepted durable); supersede and rollback; findings-not-code route; authority-aware conflict pipeline; lazy invalidation by stamp | D9, D10 | Promoting on the proposer's say-so; resolving a challenge to a rule by recency |
| C9 | **Enforcement Perimeter** | Prohibitions outside the model. At the agreed hooks-only level **[A §13 D-14]**: the local gate; plain file ownership (one extra `gate` OS account owns the gate script, hidden tests, clean clone, log and canonical main) **[P, hooks-only proposal §9]**; role and capability ceilings; protected paths; the repository host's branch protection as backstop **[A D-75]**; harness hooks as defense in depth | D5, D16 | Anything that depends on the model complying |
| C10 | **Instrumentation and Reporting** | Capturing diffs, tool results, tests, provenance, approvals, queue events, costs; the end-of-work decision report; measurement of cost of correct context per accepted outcome | D15, X2 | Narrative decision journals **[A §3]** |

Placement notes:
- **Jon** is not a component. Jon acts through C3 (reserved decisions, parked questions), through C8 (owner acceptance of reserved classes), and by owning the protected Intent Contract in C1/C9 **[A §5, §9 P1]**.
- **Policy is a record, not a component** **[A §9 P6]**. Rules live in C1, are delivered by C2 and enforced by C9.
- **Orchestration as code** **[A §1 direction]**: C4 is where inspectable executable coordination lives. Orchestration is the *mutable* layer; C6, C7, C8, C9 are *outside the editable layer* so that changing orchestration cannot authorize its own protected edits **[A skeleton D14, H02]**.
- **Models** appear in C5 (the work), C6 (independent verifiers), and a grey-zone slot in C2/C3 where predicates cannot decide **[A skeleton D13]**. Round R-D (proposal) inventories 58 judgment points and the slot list, with the decision ladder and a fixed strong model per role: [../proposals/model-slots-and-layered-decision-model-2026-12-11.md](../proposals/model-slots-and-layered-decision-model-2026-12-11.md). A dedicated small selector model is **[H07]**, not part of the architecture.

### Stores (logical, not physical) in C1 **[A §6: separate logical stores before physical databases; D3 physical choice deferred]**
| Logical store | Holds | Writer | Durability tier **[N, see 8]** |
|---|---|---|---|
| S1 Protected intent | Intent Contract | Jon (and approved amendments) | Long-term |
| S2 Rules and decisions | Rule/policy records, accepted decisions, waivers | Owner per record, through C8 | Long-term |
| S3 Engineering Plan | Current plan, architecture, dependencies | Agents within the Contract, through C8 | Long-term (current truth only; history in Git) |
| S4 Task-carried | Proposals, discoveries, evidence, task brief inputs | Agents, in a task or branch | Ephemeral until promoted |
| S5 Run state | Work-item state, parked questions, queue state | C4, C3, C7 | Operational |
| S6 Event log | Instrumentation, reports | C10 only | Operational, retained per policy **[O]** |
| S7 Back-stock | Research, sources, history, superseded material | Agents and Jon, through C8 | Back-stock, not loaded by default **[A §10]** |
**Placement proposal [P]** (`../proposals/structure-as-information-2026-12-11.md`, `../proposals/naming-placement-and-code-map-2026-12-11.md`): S1 to S4 and S7 live in the repository (S1 at protected paths the gate refuses to change; whether the Intent Contract is in the repository is D-102); S5 run state and S6 event log sit outside, S6 under the gate account; a hidden store H holds acceptance tests, gate, canaries and gold labels. A code map **[P]** derived from the tree, rebuilt after each merge and queried by the harness first, returns pointers under a size cap.
Whether these are seven stores, fewer, or views over one repository is **[O]**; the agreement only separates logical stores **[A §6]**.

---

## 3. Interfaces between components
Interfaces are named by *what crosses*, not by protocol. All crossings are records or predicates; none carries free narration between agents **[A merge: agents do not check on each other]**.

| From to | What crosses | Rule | Status |
|---|---|---|---|
| C1 to C2 | Records selected by scope; version stamps; status | C2 may only deliver what C1 says is accepted; stale and superseded are withheld by default **[A §9 P8]** | [A], shape [N] |
| C4 to C2 | Task, role, declared working set | Working set is checked, not trusted (see 7) **[A §9 P10]** | [A]; strict vs inferred **[O A5]** |
| C2 to C5 | **Task brief** (intent, constraints, dependencies, accepted decisions) plus **mandatory set** plus **manifest of rule IDs delivered** | Manifest set-equality check against the computed set **[A skeleton D4]**; requires a pre-call point on the serialized prompt **[O D2]** | [A]; hook availability **[O]** |
| C5 to C4 | Increment ready, discovery, amendment proposal, question | Agents emit records; they do not call each other | [A merge, P7] |
| C4 to C3 | Decision or change to classify | Inputs are observable facts: paths touched, dependency or schema diffs, budget **[A §9 P1]**. For a choice the Contract does not cover, the input is its scope and the ownership records for that scope; C3 answers *which domain owns it* before anything else **[A §11]** | [A]; mechanism [N]; see join J2 |
| C3 to Jon | Reserved decision card with options and evidence; parked question | Blocks only dependent work **[A §9 P3]** | [A] |
| C5/C4 to C6 | Increment, evidence, Intent version it was built against | Verifier gets the Intent Contract and acceptance suite, not the implementer's reasoning **[A §9 P8]** | [A] |
| C6 to C7 | Verified increment with evidence bound to commit and Intent version | Evidence is version-bound **[H09]** | [A direction], mechanism [H] |
| C7 to C4/C5 | Pass, or **rejection payload** (current main, diff since base, conflicting or stale items, reason) | Loser repairs in a fresh context **[A merge]** | [A] |
| C7 to C8 | Merged increment | Merging is itself a promotion event **[A merge framing]** | [A] |
| C8 to C1 | Stage change, supersede, rollback | Gate lives outside the proposing agent **[A §9 P8]** | [A] |
| C8 to C3 | Conflict that cannot be resolved by priority, or challenge to a rule | Routed to the owner, never resolved by the agent **[A skeleton D10, §4]** | [A] |
| C9 to all | Denials | Enforcement result returned as feedback; costs no standing tokens **[A skeleton D5]** | [A]; see 6 |
| every C to C10 | Events | Captured by instrumentation, not narrated **[A §3]** | [A]; storage **[O]** |
| C10 to Jon | End-of-work decision report, lists every agent substitution or decision | Produced from harness records **[A §3]** | [A]; format and audience **[O A8]** |

### What the base harness must provide (requirements only, harness-neutral) **[N]**
The architecture needs these capabilities from whatever hosts C5. This is a requirements list drawn from the agreed skeleton and the base-harness evidence, **not** a choice and not omp-specific. Whether a given harness provides each is **[O D1]**.
1. A way to create a fresh session or subagent with only the brief **[A §7]**.
2. A pre-call point on the serialized prompt, to verify the manifest **[O D2]**.
3. A blocking pre-tool-call hook that fails closed, as defense in depth **[E M]**.
4. Operator-level configuration the agent and project cannot overwrite **[E L-M, O S-items]**.
5. An event stream sufficient for C10.
6. Per-agent tool and context narrowing, so baseline overhead can be held small **[E M, MEASURED for two harnesses]**.
7. Agent-writable durable stores (memory, skill-minting) off or routed through C8, otherwise they are promotion bypasses **[E]**.

---

## 4. Records: what they are, who writes them, where they flow
Record types named and grouped here are **[N]**; every field family below is **[A §6, §9 P7]**: authority/owner, scope, strength, status (proposed, accepted, superseded, rejected), supersedes pointer, provenance, version stamp; durability derived. Which fields every type needs is now a proposal **[P]**: [../proposals/minimum-record-schema-and-contract-testability-2026-12-11.md](../proposals/minimum-record-schema-and-contract-testability-2026-12-11.md) (eleven authored fields plus two harness-set stamps; `answer`, `check` and `finding` as kinds; a fourth, on-violation load class that costs no context until a rule is broken; needs Jon, D-25 to D-32 in the tracker).

| Record | Writer | Store | Delivered to | Mutable? | Status of the concept |
|---|---|---|---|---|---|
| **Intent Contract** | Jon; amendments approved by Jon | S1 | Every task brief, in part | Supersede only; protected | [A §5] |
| **Engineering Plan** (increment-wise) | Agents within the Contract | S3 | Briefs; verifiers | Supersede; revised by evidence | [A §5, §3 incremental loops] |
| **Ownership record** (scope or area, owner: Jon, agent or constraint; reason; set by Jon, or proposed by the agent and confirmed by Jon) | Jon; agent proposes, Jon confirms | S1 | C3 lookup; deterministic, not delivered by default | Supersede; protected like the Contract | [A §11 ownership principle]; record type [N] |
| **Elicited clause** (typed answer: scope, strength, owner Jon, version, short verbatim provenance kept out of delivery) | Elicitor from Jon's answers; Jon confirms | S1 | By scope, like any rule | Supersede; protected | Up-front elicitation [A §11]; shape [N] |
| **Coverage report** (areas, questions asked and answered, defaults accepted, areas Jon declared enough) | Elicitor, C10 | S5 then S6 | Jon | Per work item | [N]; Jon declares sufficiency |
| **Rule / policy record** (strength, owner, scope) | Owner of the scope | S2 | By scope, deterministically | Supersede | [A §6, §9 P6, P7] |
| **Decision record** (accepted decision with rationale) | Owner, via C8 | S2 | Briefs where scope matches | Supersede | [A §5] |
| **Working-set declaration** | Task proposer; checked by harness | S5 | C2, C4 admission, C9 edit check | Per task | [A §9 P10]; strict vs inferred [O A5] |
| **Task brief** | C2, built | not stored as truth; rebuilt | One agent | Ephemeral | [A §7, skeleton D6] |
| **Delivery manifest** | C2 | S6 | C10, verification of delivery | Immutable once logged | [A skeleton D4] |
| **Discovery / proposal** | Agent | S4 (task or branch) | Verifier, C8 | Until promoted or discarded | [A §6] |
| **Evidence / verification result** | C6, tools, CI | S4 then S6 | C7, C8 | Immutable, version-bound | [A §3, H09] |
| **Merge candidate (increment)** | Agent | branch | C6, C7 | Per increment | [A merge] |
| **Rejection payload** | C7 | S5 | The losing agent | Ephemeral | [A merge] |
| **Promotion record** | C8 | S2 or S7 | Briefs by scope | Supersede | [A §9 P8] |
| **Waiver / stop record** (scope, reason, expiry, evidence) | Owner / any with standing | S2 | C3, C2 | Expires | [A §9 P4] |
| **Parked question** | C3 | S5 | Jon | Until answered | [A §9 P3] |
| **Amendment proposal** | Agent via the first-class action | S4 | C3 then Jon | Until decided | [A §9 P8] |
| **Event** (instrumentation) | C10 | S6 | Reporting, measurement | Append-only | [A §3] |
| **End-of-work decision report** | C10 from events | S6, delivered to Jon | Jon | Generated | [A §3]; format [O A8] |
| **Research / source / history** | Agents, Jon | S7 | On demand only | Move, never delete | [A §10, README rules] |

Two properties worth stating once **[I]**:
- Almost no record is written *by the thing it constrains*. Agents write proposals, discoveries and evidence claims; harness code writes manifests, events, rejection payloads and reports; owners and gates write authority.
- Briefs and manifests are *derived* artifacts; losing them loses nothing, because they are rebuilt from S1 to S3 and S5.

---

## 5. Lifecycle of one work item
**Under revision [R].** The table below lists the *acts* that may occur for a work item and the preconditions the fence puts on each (act points). It is **not a sequence**: the route (which acts happen, in what order, with which agents) is chosen per task as dynamic code **[P, D-110 to D-113]**; a task with no reason to add structure is one agent loop (O1). Iteration, branching, abandonment, recombination and return to earlier questions remain allowed **[A §3]**. The fence items (admission, verification, local gate, promotion rules) are agreed **[A]**; the numbering is for reference only.

```
 (reference numbering only; any order the route chooses, within the fence)
 1 Intent, 2 Investigate, 3 Architect, 4 Admit, 5 Build context, 6 Execute
                                                                              |
 10 Report <- 9 Promote <- 8 Merge (queue) <- 7 Verify <----------------------+

 Loops (examples, not required): 7 finds a plan flaw ........ back to 3   (verifier to architect)
         8 rejects increment ........ back to 6   (fresh context, rejection payload)
         9 done, more to build ...... back to 3   (next increment)
         any step: reserved decision -> parked (C3), independent work continues
         any step: amendment proposal -> Jon (C3)
```

| Step | Component | What happens | Cost and where it lands | Status |
|---|---|---|---|---|
| 1 Intent | C3, C1, C5 (elicitor) | **(a) Ownership and boundaries pass:** the agent proposes which areas are Jon's, which are the agent's, which are constraints; Jon confirms; ownership records written. **(b) Extensive up-front elicitation** of every user-owned area, in short fresh single-area contexts that write typed clauses, not transcripts; Jon declares when it is enough from a coverage report. Protected Intent Contract and ownership records updated. Later gaps are asked at increment boundaries. See section 5a | Human attention (deliberately large, by Jon's goal); model tokens in short contexts; no standing context | [A §5, §11 elicitation and ownership]; mechanism [N]; question generation and stopping rule **[O]**, Charcoal findings **[pending, J24]**; testability **[O B1]** |
| 2 Investigate | C5, C2 | Agents look up documentation and existing work early and generously, expose assumptions, seek contrary evidence; exploratory code on a branch, parked, **findings not code** | Model tokens, deliberately not minimized for lookups **[A §3 cheap lookups]** | [A §3, §9 P5] |
| 3 Architect (increment) | C5, C4, C1 | Architect the first part that should be built; revise Engineering Plan within the Contract; do not hand over a large finished spec | Model tokens | [A §3 incremental loops] |
| 4 Admit | C4, C3, C2 | Task declares working set; harness classifies decisions from observable facts; for a choice the Contract does not cover, **C3 resolves the owning domain first** (constraints, then the most specific ownership record, strictest wins): agent-owned proceeds and is reported, user-owned and covered applies, user-owned and uncovered parks (reversible: branch, tentative; irreversible: denied), unclear ownership asks Jon one ownership question; overlap with active work checked; concurrency cap applied | Predicates; no tokens | [A §9 P1, P3, P10, §11 ownership; merge]; ownership-first procedure [N] |
| 5 Context build | C2 | Fresh context: brief plus mandatory set computed from scope; manifest logged; stale and superseded withheld | Brief tokens, bounded; manifest negligible | [A skeleton D4, D6] |
| 6 Execute | C5, C9 | Agent works in an isolated workspace; denials return as feedback; decisions and substitutions are captured by C10 | Model tokens; zero standing for enforcement | [A] |
| 7 Verify | C6 | Fresh-context author, without the implementation, runs acceptance authored from the Contract; deterministic gates; verification may return findings to the architect | One review pass | [A §9 P2, P8, §3] |
| 8 Merge | C7 (local gate script) | Verified increment enters the queue; the local gate runs base and hidden acceptance tests in a clean clone against main plus queued changes (D-97), then merges locally; host branch protection is the backstop; Intent-version stamp checked; reserved or unverifiable work stays parked | Machine time; model tokens only for a repair after rejection | [A merge] |
| 9 Promote | C8, C1 | Findings, decisions and evidence move through stages; owner acceptance for reserved classes; supersede for rollback; invalidation lazy by stamp | Review pass only for promoted items | [A §9 P8] |
| 10 Report | C10 | End-of-work report of every substitution and decision, from harness records | No model tokens | [A §3]; format **[O A8]** |

### 5a. Up-front elicitation as a pattern **[N proposal; Jon's goal is [A §11], the mechanism is not agreed]**
Jon wants an extensive elicitation, and also minimum context. They do not conflict if answers live in records and the asking happens in short contexts **[I]**:
- **Ownership first.** A coarse pass over areas (product behaviour, interfaces, data, security and risk, cost, naming and style, process, and so on). The agent proposes an owner with a reason; \"you decide\" from Jon becomes an agent-owned record. This is what later tells C3 who decides.
- **One area per fresh context.** An elicitor agent sees one area, the ownership records and the existing clauses for it, and nothing else. Its output is clauses and a coverage entry. Nothing accumulates in a standing context.
- **Research before asking.** Lookups (code, docs, prior art) happen first, in throwaway investigator contexts, so questions are specific and skip what can be found **[A §3 cheap lookups]**.
- **Question generation is structured, not free.** Per area: goal, inputs, constraints, context, then probing of vague answers and an ambiguity pass; evidence for this comes from clarification and elicitation studies and is background, not decided **[E]**. Charcoal's method is expected to replace or sharpen this **[pending J24]**.
- **Grill-me format [A §12]: batched for the agent, one at a time for Jon.** The elicitor prepares a list per area through a question/ask tool; Jon sees one question at a time, each with a recommended answer where one exists. Order is dependency first, impact second, so a question whose answer reshapes the next is released only after it is answered. **No limit on questions in this early stage [A §12]**; the stated aim is to close as many gaps as possible before implementation starts. Question volume costs Jon's time, not model context, because each batch is built in a short fresh context.
- **Gap finder (Jon's inclination toward vector analysis; research reported, proposal [P]).** A separate service called by the harness, not by agents, checks answers against reference sets (concern catalogue, implication map, past contracts, repository areas, divergence among several readings of one answer) and returns at most k ranked gaps. It may raise a gap or pre-fill a disposition, never close an item or write a record. Vectors alone cannot find an absence; they map answers to reference sets. See [../proposals/elicitation-gap-finder-proposal-2026-12-11.md](../proposals/elicitation-gap-finder-proposal-2026-12-11.md), J24 and section 10b.
- **Answers are typed, scope-tagged records,** delivered by scope like any rule; short verbatim provenance is kept but not delivered.
- **Jon declares enough,** from the coverage report plus a saturation signal (new questions stop yielding new clauses). The stopping rule is now a proposal **[P]**: eight code-checked coverage conditions plus Jon's declaration, waivable by him with a reason, never ended by a count ([../proposals/grill-me-flow-sufficiency-and-reports-2026-12-11.md](../proposals/grill-me-flow-sufficiency-and-reports-2026-12-11.md)).
- **Elicitation counts under the same measure** (size seen at once): each context is short and fresh, so deep elicitation raises human time and total tokens, not peak context.

Exits and loops: rejection returns to step 6 in a fresh context; a verifier finding a plan flaw returns to step 3 **[A §3 verifier to architect]** (channel undefined, **[O B7]**); a reserved decision parks the dependent work and independent work continues **[A §9 P3]**; abandonment and return to step 2 are always allowed **[A §3]**.

---

## 6. Where enforcement sits (outside the model)
**Chosen level [A §13 D-14, D-97, D-75]:** agents run on Jon's own machine behind hooks only, so layer E2 (OS isolation of agents) is absent. The preventive layers are the local gate (C7), plain file ownership under a separate `gate` account **[P, hooks-only proposal §9]**, and the host's branch protection as backstop **[A D-75]**. What this cannot protect: Jon's own files and credentials from an agent on his account (his risk acceptance is D-100, unanswered). The table below describes layers in general; read E1 as "host branch protection (backstop) plus the local gate" and E2 as "not applied at this level".

Prohibitions are enforced outside the harness **[A §9 P10]**; model compliance is never relied on **[A §8 #14]**. Layers from most to least authoritative **[A skeleton D5, D16]**:

| Layer | Examples (descriptive, not selected) | What it can stop | What it cannot see | Status |
|---|---|---|---|---|
| E1 Repository host and CI | Branch protection, required review, owned CODEOWNERS, required checks | Merge of anything unreviewed or failing; edits to the protected set at merge | Effects that never reach the repository | [A §9 P8, §4]; mechanism **[O]** |
| E2 Operating-system and environment permissions | File, network and credential scoping for the agent process | Direct access outside the working set | Nothing, if actually applied; but no OS-level sandbox found in several candidate harnesses | [A skeleton D5]; **gap: who supplies isolation [O]** |
| E3 Operator-level harness configuration | Role ceilings, capability ceilings, restricted folders, policies the repo cannot override | Tool use outside a role's ceiling | A tampering agent with write access to that config, untested | [A §9 P10]; tamper resistance **[O D1/S6]** |
| E4 Harness hooks | Blocking pre-tool-call hooks, failing closed | Calls whose arguments violate a rule | Shell-mediated effects; command text is not a sandbox; failure semantics differ by harness (some fail open) | Defense in depth only **[A skeleton D5]**; **[E M]** |
| E5 Delivery and denial feedback | Mandatory set delivery, manifest, denial messages | Nothing by itself; informs the agent | Anything the agent ignores | [A]; compliance is bounded by gates, not injection **[E M/I]** |
| (not relied on) E6 Model compliance | Rules in prose | n/a | n/a | [A §8 #14] |

Placement of each class of constraint **[N]** (a proposal, derived from the agreed rule that stable testable rules migrate toward deterministic enforcement **[A §4]**):
| Constraint class | Carried by |
|---|---|
| Protected Intent Contract, acceptance suite, law-like rules | Gate refusing changes to protected paths and gate-owned hidden tests (file ownership), host branch protection as backstop, with E3 role ceilings; amendment only through the first-class action |
| Merge preconditions (tests, stamps, working set) | C7 local gate script (D-97), host branch protection as backstop |
| Prohibited actions (production, deletion, publishing, money) | E1 and E2; classified as reserved by C3 from observable facts |
| Advisory and judgment-based rules | Delivered by C2 as advisory; no enforcement claimed |
| Role and tool permissions | E3, with folders only requesting, never granting **[A §9 P10]** |

Concord's lesson holds here: in Concord a prose-only rule drifted until it was moved into CI (49.9 MB of state blobs committed), and its tool-argument boundary did not see the agent's process **[E M, source read; A §10 keeps the CI-enforcement part]**.

---

## 7. How parallel agents fit
Approved as written **[A §10, A merge]**; restated as architecture:
- **Isolation per agent** (own workspace). Agents never poll or read a roster of other agents.
- **C4 admission** checks a task's declared working set, including non-file resources, against active work. Declared overlaps serialize (the later item starts from new main) or run with a dependency order.
- **C7 is the single integration point** and is plain code, not an agent. A verified increment merges as soon as it passes the gate, tested against main plus queued changes. Exploratory, unverifiable or reserved work stays parked on its branch.
- **Awareness is event-driven and harness-mediated**: an agent hears only on admission overlap, on a merge that touches its declared read or write set, or on a rejection. Standing awareness (roster, feed, peer messaging) is not part of the architecture until measured overlap justifies its context cost **[A §10]**.
- **Instrumentation from day one** (C10): conflicts, rejections, retries, cause of each failure, repair tokens, duplicated work. This is how real overlap frequency, currently unmeasured anywhere, is obtained **[E; A merge]**.
- **Concurrency cap** is a measured parameter, not a constant (vendor guidance 3 to 5; a CAID figure that four beat eight is now low evidence after round-8 corrections) **[E L]**.
- Single-writer versus shared-writers (H11) is *answered in shape* for this architecture as isolated writers and one deterministic integration point; ownership is an admission hint rather than a lock **[A merge]**. Whether it beats alternatives is **[U]**.
Still open: increment size and whether main may hold unfinished-but-valid increments **[O A4 remainder]**.

---

## 8. Semantic organization, graph retrieval and the durability tier
- **Semantic organization** is agreed for both the harness's own structure and agent output **[A §3 clarification, §10]**: stable paths, one-line summaries and index files, typed metadata, parser-built structural map. What it buys in the evidence is cost, not capability **[E M-/L]**.
- **Durability tier** is agreed as a preference: organized by meaning *and* by what should be kept long term versus back-stock research **[A §10]**. The repository restructure into `core/` and `backstock/` is an instance of it **[A, project layout]**.
- **Graph retrieval (H12)** stays a hypothesis. This architecture places it in one spot only: C2's on-demand tier, over **reviewed** links; scope chains, supersession and requires-closure are deterministic over a small typed graph and may serve the mandatory tier only if owners author and review the links **[A §9 P8]**. A graph database is not required by current evidence **[E, I]**; physical store choice is deferred **[O D3]**.
- **How the tier line is drawn (Q23)** is open **[O]**. **Round-8 proposal [N], supersedes the next one:** two derived fields, retention class and load class (section 10a). **Earlier [N] proposal (N6), kept for the record:** let the tier be *derived* from state the architecture already has, as durability itself is derived **[A §9 P8]**. Concretely: records at "owner-accepted durable" status in S1 to S3 are the long-term tier (the always-loaded `core/`); records that are task-local, superseded, or research/source/history are back-stock (reached through indexes, never loaded by default); the promotion stages are what move a record across the line. This would make the tier line a view, not a separate decision. The gap list names this as the cheapest close **[O Q23]**; it is untested and needs Jon's read of whether "long term" means "accepted authoritative" or something wider (for example, distilled synthesis that is not itself an agreement).

---

## 9. Where cost lands
Judged as **cost of correct context per accepted outcome**, not raw tokens **[A §7]**. No figure below is measured for TurboGoost; evidence is from adjacent systems **[E]**.

| Where | Standing context cost | Per-event cost | Notes |
|---|---|---|---|
| C1 Record Store | None | None | Cost is review and governance volume, not context |
| C2 Delivery Engine | Mandatory set plus brief, kept small by derived durability, withheld stale, advisory rules loaded only when relevant | Manifest build: negligible; on-demand retrieval: paid per use | Always-on set small and non-obvious **[H]**; rule count harm is synthetic-only evidence **[E L]** |
| C3 Authority and Escalation | None | One approval card per reserved event; zero tokens to classify from diffs | Human attention is the scarcest cost **[A skeleton cost note]** |
| C4 Orchestrator | None for in-run coordination code; model tokens when an agent plans | Repair after rejection | Only in-run coordination code has good token evidence **[E M]**; self-rewriting orchestration has weak regression evidence **[E L]** |
| C5 Agent Runtime | Base-harness floor (system prompt plus tool schemas): omp default about 31.5k chars (7.9k tokens), omp with four tools and a replaced prompt about 7.6k chars (1.9k tokens), Pi default about 5.0k, all model-free first-request measures **[E MEASURED]**; see section 9a | The work itself; lookups are deliberately cheap and generous **[A §3]** | Baseline for the chosen harness not measured with TurboGoost's settings **[O C1]** |
| C6 Verification | None | One fresh-context review pass per increment; deterministic gates cost machine time | Fresh-context advantage seen in one small study **[E L-M]** |
| C7 Integration Queue | None | Machine time; model tokens only on repair | Awareness notes about 130 tokens in one constructed study, otherwise unmeasured **[E L-M]** |
| C8 Promotion Gate | None | Review pass only for promoted items; eager invalidation about 2.3x tokens in one study, so lazy by stamp **[A §9 P8, E L]** | |
| C9 Enforcement Perimeter | None | Denial feedback only on violation | Maintenance cost of CI checks and rules |
| C10 Instrumentation | None in agent context | Storage and report generation, no model tokens | Report audience and format open **[O A8]** |

---

## 9a. Context budget: the leading measure as a design driver **[A §11 driver; breakdown [N]]**
Context load is the size of what a model sees at once **[A §11]**; reported as M1 floor, M2 peak, M3 mean, with total tokens secondary (M4) and a delivery gate **[N]**. The measured omp floor is about 7.9k tokens default and about 1.9k with four tools and a replaced prompt **[E measured]**. Per-step caps are placeholders to calibrate in a pilot; the semantic-organization proposal adds a derivation rule (smallest cap within a margin of uncapped delivery) and says M2 and M3 should count every request including investigators **[N]**. Full text: [architecture-context-budget-and-omp.md](architecture-context-budget-and-omp.md) (sections 9a and 9b).

## 9b. Concrete against omp.sh (working assumption, not a commitment) **[A §11]**
Restricted tool allowlist per role, a fixed replaced prompt, extension discovery off, enforcement outside the model, approval mode overridden, external isolation; known gaps: no OS sandbox, no project-trust gate, unverified manifest hook. Full text: [architecture-context-budget-and-omp.md](architecture-context-budget-and-omp.md).

---

## 10. Where the pieces do not yet join up
Sixty-seven joins J1 to J67 mark places where two agreed pieces meet and the specification is missing or untested; the tracker holds each join's state and what closes it ([completion-tracker.md](completion-tracker.md) section 4). Full join table: [architecture-joins-and-proposals.md](architecture-joins-and-proposals.md).

## 10a. Proposals that now fill joins (all [N], none approved)
Charcoal, round-8, schema, piece-contract, walkthrough, model-slot and organization proposals each fill some joins; round-8 evidence corrections are listed with them. See [architecture-joins-and-proposals.md](architecture-joins-and-proposals.md).

## 10b. Cutting the components into separately shippable pieces **[N proposal; direction is Jon's, A §12]**
Thirteen pieces plus a shared scope resolver, records the only coupling, no interface enlarging an agent's context, about three deployable units, first slice Records, Human Channel and Elicitation ([piece-contracts proposal](../proposals/piece-contracts-and-stamp-consistency-2026-12-11.md)). Full text and the earlier eleven-piece table: [architecture-joins-and-proposals.md](architecture-joins-and-proposals.md).

---

## 11. Status summary
**Agreed (as skeleton or approvals):** the shape in section 1; the sixteen pieces; the merge model; Concord parts (as elements and evidence, not as practices to copy [A §12]); P1 to P10; semantic plus durability-tier organization as a preference; the lifecycle's loops and gates as listed.
**Agreed since v0.1 [A §11]:** minimum context load as the leading measure; omp.sh as working assumption; who decides depends on ownership of the domain; extensive up-front elicitation of user-owned domains is part of the goal; context load means the size of what a model sees at once.
**New in this document, proposals for Jon (not approved):** the ten-component grouping and names (N1); the interface list and the harness-neutral requirements list (N2); the record-type catalogue (N3); the act-point lifecycle naming (N4, under revision [R]); the enforcement placement table by constraint class (N5); the tier-derivation proposal for Q23 (N6); the join list as a working gap view (N7); the context budget view, the proposed measure and the lookups-in-investigator-contexts pattern (N8); the omp.sh mapping and configuration (N9); the ownership-first answer for reserved class 7 (N10, in its own proposal, v2); the elicitor pattern, ownership and clause records (N11). See [../proposals/architecture-additions-proposals-2026-12-11.md](../proposals/architecture-additions-proposals-2026-12-11.md).
**Hypotheses:** H01 to H15 (H13 to H15 proposed 2026-12-12), none promoted; in particular graph retrieval (H12), a dedicated small selector (H07), orchestration regeneration (H01).
**Round-8 and Charcoal proposals (all [N], section 10a):** elicitation catalogue and sufficiency conditions (J24), clause-level invalidation, amendments in flight, verifier return path, result synthesis, termination outcomes, conflict detection, poisoning defence, host-owned isolation, retention-and-load fields for the tier. Also corrections to earlier evidence.
**Full plan and tracker:** [turbogoost-architecture-plan.md](turbogoost-architecture-plan.md), [completion-tracker.md](completion-tracker.md).
**Agreed 2026-12-11 [A §12]:** elements from Concord and Charcoal, not their practice; grill-me question format; no limit on early questions; vector analysis is a strong inclination, not a decision; pieces that ship together as separately delivered parts is his direction. **Open:** Q19; whether Jon accepts the elicitation catalogue with dispositions and the Contract-only scope, and the Charcoal design-step split (J24); the proposed cut in section 10b; the vector-analysis research; the size of the ownership residue; the base harness final choice (omp.sh is a working assumption **[A §11]**, not a commitment); Q23; folder manifests and strict vs inferred working set; the joins in section 10.

## 12. Update protocol
When a finding or approval lands: update the status tag at its row, add or close a join in section 10 with its gap id, keep [N] items marked until Jon approves them into the agreements. Do not recreate the old `our-work/`, `external-research/` or `archive/` directories; evidence lives in `backstock/research/`.

**Change log**
- v0.17 2026-12-11: D-97 answered by Jon in his own words: the gate and hidden tests run as a scripted CI step on his machine before a local merge. Integration (C7) is therefore a local script; its guarantees depend on D-99 (hooks-only proposal, section 8). Not yet rewritten into sections 3 and 6.
- v0.18 2026-12-11: Jon's note on naming, grouping and hierarchy recorded (principles §13). Proposal: default home for information is in or beside the code; separate store only for the hidden set and run state (`proposals/structure-as-information-2026-12-11.md`). Stores table not yet rewritten (integration round).
- v0.19 2026-12-11: naming, placement and code-map proposal folded in (joins J68, J69 in the tracker); stores table not yet rewritten.
- v1.1 2026-12-13: base-harness facts now live in `../../backstock/research/omp-capability-inventory/` (omp 19.5.1: eleven of B1 to B16 stated; hooks see arguments, not shell effects; open defaults; Windows supported) and the needs inventory `needs-inventory.md`; section 9b below was measured on 19.4.11 and must be re-measured per profile. Jon: Pi extensions can be used and our own made; route work goes on omp eval first (D-131). Nothing else changed.
- v1.0 2026-12-12: bodies reconciled with Jon's answers and the 2026-12-12 proposals: header, drivers 7 and 8, section 1, C1, C4 (fence and route), C7 (local gate), C9, stores placement, section 5 (act points, not a sequence), section 6 (chosen level), status. Audit findings to follow.
- v0.20 2026-12-12: banner added: lifecycle, 9a wording and C4 under revision (dynamic orchestration proposal, joins J70 in tracker); code-map proposals noted (J69); Jon on Concord recorded in principles. Body unchanged.
- v0.16 2026-12-11: D-14 decided (agents on Jon's machine, hooks only; principles §13). The isolation layer E2 is absent at that level; the repository host and CI are the preventive layer; section 6 and the trusted-zone statements elsewhere assume a separate environment and are to be restated per isolation level in the integration round ([../proposals/hooks-only-on-the-dev-machine-2026-12-11.md](../proposals/hooks-only-on-the-dev-machine-2026-12-11.md)).
- v0.15 2026-12-11: second-pass findings (R-H) noted: joins J48 to J67; section 4 is to be replaced by its consolidated record catalogue (appendix A of that file); A9 resume act point and the snapshotter added to the integration list. Not yet applied.
- v0.14 2026-12-11: crash-recovery proposal (R-K) folded in: joins J43 to J47; S5 gains lease, effect intents and receipts; the interrupted outcome and resume rule belong in sections 4 and 5 (integration round).
- v0.13 2026-12-11: threat-model proposal (R-J) folded in: joins J38 to J42 (in the joins file); the trusted domain is the layer beneath E1 to E4 that section 6 should state (not yet rewritten; integration round).
- v0.12 2026-12-11: brownfield proposal (R-I) noted: a bring-up stage S0 to S6 before intent, once per repository and per area on first touch; intake manifest as a harness artifact; `repository` origin actor; base-harness context-file loading off for TurboGoost runs. Detailed edits to sections 3, 4 and 9a are part of the integration round.
- v0.11 2026-12-11: grill-me flow proposal (R-F) pointed to from 5a (stopping conditions). Edits the R-D, R-E and R-F proposals ask for elsewhere (records table question record and readiness declaration, step 3 readiness tier, 9a cap derivation rule and request composition) are not yet applied; they belong to the integration round in the tracker section 10.
- v0.10 2026-12-11: model-slots proposal (R-D) pointed to from section 2 and J19; its remaining edits (section 9 SOPBench citation, section 9a compliance reason) are not yet applied.
- v0.9 2026-12-11: walkthrough findings (R-B) folded in: joins J30 to J37; M2 and M3 should count every model request including investigators (proposal, section 9a not yet rewritten); a step 0 for intake with external-taint triggers is proposed; overlaps between R-A, R-B and R-C reconciled in the tracker section 9.
- v0.8 2026-12-11: piece-contracts proposal (R-C) folded in: revised cut, joins J25 to J29, pointer in section 10b.
- v0.7 2026-12-11: minimum record schema proposal (R-A) pointed to from section 4; on-violation load class noted.
- v0.6 2026-12-11: gap-finder proposal folded in (J24 hook filled); plan and completion tracker created next to this document.
- v0.5 2026-12-11: recorded principles §12 (elements not practice; grill-me; no question limit; vector analysis hook; pieces that ship together); elicitation pattern updated; new section 10b cuts the components into separately shippable pieces (proposal).
- v0.4 2026-12-11: folded in the Charcoal elicitation proposal (fills J24) and the round-8 gap proposals as section 10a, all [N]; Q23 tier proposal replaced by two derived fields; round-8 evidence corrections applied (CAID, fresh-context verifier now hypothesis, rule-count decay, four-versus-eight, METR).
- v0.3 2026-12-11: rebuilt around Jon's ownership statement, extensive up-front elicitation and the context-load definition: drivers 4 to 6, ownership and clause and coverage records, step 1 and step 4 rewritten, new 5a elicitation pattern, section 9a measure marked agreed, J2 rewritten, J24 added (Charcoal hook, findings pending).
- v0.2 2026-12-11: added design drivers (principles section 11), section 9a context budget as the leading measure (definition, measured omp floor, in-context vs outside, per-step caps, avoidable spend), section 9b concrete mapping against omp.sh with gaps, joins J21 to J23, and the pointer to the reserved-class-7 proposal.
- v0.1 2026-12-11: first assembled architecture (components, interfaces, records, lifecycle, enforcement, parallel agents, cost, joins) built on the approved skeleton.
