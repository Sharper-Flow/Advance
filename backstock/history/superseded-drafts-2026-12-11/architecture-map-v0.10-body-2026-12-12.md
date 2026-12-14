# TurboGoost architecture map (theoretical, living)

**Version:** v0.10, 2026-12-12 (see change log). **Phone version:** [architecture-map-at-a-glance.md](architecture-map-at-a-glance.md) / [html](architecture-map-at-a-glance.html), current as of this version.

> **v0.10 notice [R]:** layer L5 (orchestration as code) is **under revision**: Jon said it "needs to be dynamic" (2026-12-12) and another thread is reviewing the design for fixed step sequences. This file's body is otherwise not yet rewritten for the later answers and proposals listed in the change log (integration round R-L); the glance version is current. **Visual:** [architecture-map.html](architecture-map.html) (same content, one page).
**What this is:** a map of where concepts sit and how they relate. It is not a design, selects no technology and decides nothing. Nothing here promotes a hypothesis.

## How to read the labels
| Tag | Meaning | Source of truth |
|---|---|---|
| **[A] Agreed** | Confirmed by Jon | `principles-and-decisions.md` (section number given) |
| **[P] Proposal** | Recommended but **not approved**. Items P1 to P10 in `proposals-for-jon-2026-12-11.md` were approved by Jon on 2026-12-11 ("Approve all") and are now **[A §9]**, matching section 9 of the principles file. The consolidated sixteen-piece design `recommended-design-proposal-v0.1.md` was approved as the working skeleton on 2026-12-11 (principles §10), as were the parallel-agents and merging proposal and the Concord ranking; these are now **[A §10]**, mechanisms provisional | `recommended-design-proposal-v0.1.md` |
| **[H] Hypothesis** | Proposed mechanism, unvalidated | `architectural-hypotheses.md` (H01 to H12) and the layer table in `full-picture.md` |
| **[O] Open** | Question with no answer yet | `open-questions.md` (Q/G ids) |
| **[I] Jon's idea** | Stated by Jon as an idea; not in the agreements file; treated as hypothesis until he promotes it. Graph retrieval is now recorded as **H12** and is tagged [H] with an [I] origin | `architectural-hypotheses.md` H12; `open-questions.md` Q16 |
| **[E] Evidence** | External research with confidence H/M/L; informs, never decides | `backstock/research/` |
| **[GAP]** | Missing, unvalidated, or no evidence found | this map |

[P] sits between [H] and [A]: more specific than a hypothesis and still unapproved. **[A §9 Pn]** means approved by Jon on 2026-12-11 and recorded in section 9 of the principles file; mechanisms stay provisional and no technology is selected. An element's tag is the strongest status it has, and the *shape* (that the thing exists as a concern) is often agreed while the *mechanism* is not. Both are shown where they differ.

---

## 1. Layer overview

North star **[A §7]**: the agent works on the problem; the harness manages what the agent needs to know.

The map has six layers plus two cross-cutting concerns. Layers are responsibility groupings, **not** services, components or a count anyone has agreed to **[A §2: no final count of layers]**.

```
 ┌──────────────────────────────────────────────────────────────────────────┐
 │ L1 GOVERNANCE & DECISION DOMAINS  human judgment | agent judgment |      │
 │    established constraints; 5 independent dimensions            [A]      │
 ├──────────────────────────────────────────────────────────────────────────┤
 │ L2 INTENT CONTRACT (user-governed)  ◄─amend proposals─  ENGINEERING PLAN │
 │                                                          (agent-governed)│
 │                                                                  [A]     │
 ├──────────────────────────────────────────────────────────────────────────┤
 │ L3 INFORMATION ARCHITECTURE & STORES  logically separate stores;         │
 │    records carry authority/durability/enforcement/scope/provenance/      │
 │    status/change-control                                        [A]      │
 │    ├ semantic organization [A direction / H mechanism]                   │
 │    ├ folder as scope predicate / record home [A §9 P10]                 │
 │    └ graph-based retrieval [H12]                                         │
 ├──────────────────────────────────────────────────────────────────────────┤
 │ L4 JUST-IN-TIME CONTEXT DELIVERY  mandatory by scope (deterministic) +   │
 │    retrieved on demand; ephemeral; fresh contexts at boundaries [A/H]    │
 ├──────────────────────────────────────────────────────────────────────────┤
 │ L5 ORCHESTRATION AS CODE  decomposition, delegation, dependencies,       │
 │    control flow, recovery; self-evolving within a task  [A direction/H]  │
 ├──────────────────────────────────────────────────────────────────────────┤
 │ L6 VERIFICATION & LEARNING  independent acceptance, evidence, promotion  │
 │    gate, measurement, harness improvement                    [A/H]       │
 └──────────────────────────────────────────────────────────────────────────┘
   Cross-cutting: X1 Enforcement, trust boundaries & role ceilings (outside
                     model compliance; role ceilings [A §9 P10])
                  X2 Budgets, stopping & observability
```

### Mapping to the three agreed pillars **[A §2, label is a reconstruction]**
- Intent & Governance → L1, L2 (and the authority side of L3)
- Adaptive Engineering → L4, L5 (and Engineering Plan in L2)
- Verification & Learning → L6, plus X1/X2 evidence

The relation of FULL-PICTURE's L0 to L9 table to these layers is only partial overlap, not a one-to-one match; see section 7.

---

## 2. Layer detail

### L1 Governance and decision domains
| Element | Status |
|---|---|
| Three domains: human judgment, agent judgment, established constraints/policies; responsibility boundaries, not exclusive work types | **[A §4]** |
| Five independent dimensions: authority, durability, enforcement, scope, change control | **[A §4]** |
| Agents may question rules with evidence and propose changes; may not silently override | **[A §4]** |
| Stable testable rules migrate toward deterministic enforcement; not every agreement is executable | **[A §4]** |
| Is established policy its own authority category or a constraint on every decision? | **[O] G1/Q08**. **[A §9 P6]** no; policy is a record with an owner and an enforcement mechanism, not a fourth owner class (strength mandatory-fixed or mandatory-waivable) |
| Closed list of human-reserved decision classes (Intent Contract changes, mandatory-fixed rule changes, authority rules, budget overruns, irreversible/external actions, legal, silent-contract outcome-changing choices), classified by the harness from observable facts, not by the proposing agent | **[A §9 P1]**. Agreed base: three domains **[A §4]**; Concord's short closed list is supporting evidence **[E] M** |
| One agent approving another agent's Plan change, only if independent in context and authorship and a deterministic gate passes; never for reserved items or waivers | **[A §9 P2]**; independence evidence one small study **[E] L-M** |
| Jon unavailable: park, don't guess; block only dependent work; irreversible defaults to deny; reversible reserved items may proceed un-promoted behind a flag | **[A §9 P3]** |
| Waiver and stop rights: rule owner may waive (recorded, with scope and expiry); anyone with standing may stop; only the owner may resume over objection | **[A §9 P4]** |
| Which rules are deterministically enforceable vs judgment? | **[O] G2** |
| **Role ceilings:** the role sets an authority and capability ceiling in a place the agent cannot write; folders may request tools but never grant themselves privileges | **[A §9 P10]** (raised by Jon as the folder-versus-agent question; approved as: roles set authority and capability ceilings in a place the agent cannot write; prohibitions enforced outside the harness). Role-only pays a fresh context and prompt on each spawn **[E]/[I]** |
| User-approved but revisable choices (e.g. approved banner design) | **[O] G3** |
| Harness vs project policy conflicts, exception ownership | **[O] G5** |
| Which decision model(s) decide what, where | **[O] Q18**; layered "rules for facts, models for grey zone, humans for intent" is **[H]** (FULL-PICTURE L9, thin evidence) |
| User's second major principle | **[O] Q19, intentionally unstated. Not inferred here.** |

### L2 Intent Contract and Engineering Plan
| Element | Status |
|---|---|
| Intent Contract (user-governed): goals, requirements, acceptance criteria, nonnegotiable constraints, authority boundaries | **[A §5]** |
| Engineering Plan (agent-governed): architecture, dependencies, implementation and validation approach; revised within the Contract | **[A §5]** |
| Agents may propose amendments to intent; altering protected intent needs user approval | **[A §5]** |
| Git baseline at agreement; commits and diffs preserve evolution; concise rationale on material change | **[A §5]** |
| Git does not itself enforce approval, so protections are needed | **[A §5]**; mechanism **[O] Q07** (also tested: both documents edited together). **[A §9 P8]** protect Intent Contract files and the acceptance suite by host rules plus owned CODEOWNERS, with a first-class "propose amendment" action; keep independent acceptance as well (flag-for-human reduced cheating strongly in one model, barely in another) **[E] M** |
| Versioned records: version stamp, owner, status (proposed, accepted, superseded, rejected), supersedes pointer; promoted work records the Intent version it was checked against | **[A §9 P7]** |
| Lean accountability via protected intent + current plan + version history | **[H] H04** |
| Sufficient architectural agreement before consequential production work | **[O] Q09** (exploration vs production distinction is **[A §3]**) |
| End-of-work report of agent substitutions and decisions; no approval needed, produced by harness instrumentation, not agent narration | **[A §3]** (confirmed 2026-12-11); report format and where it is stored **[GAP]** |
| Incremental architect-then-implement loops: architect the first part, implement, then the next; don't hand a big finished spec to implementation; a verifier may pass findings back to the architect | **[A §3]** (confirmed 2026-12-11); how it interacts with Q09 and the Engineering Plan **[O]** |

### L3 Information architecture and stores
| Element | Status |
|---|---|
| Every record carries authority, durability, enforcement, scope, provenance, status, change-control as appropriate | **[A §6]** |
| Logically separate stores before assuming multiple physical databases | **[A §6]** |
| Lifecycle: discoveries, proposals, decisions, evidence travel with task/change state; promoted at checkpoints after validation and authorization | **[A §6]** |
| Retrieved material is evidence to assess, never authority because it was found | **[A §6]** |
| Minimum schema and inheritance across harness/project/feature/task scopes | **[O] Q01/G4**. Candidate shapes: five core fields plus three (scope, status, provenance, supersession), durability derivable **[E] M / [H]**. Candidate refinement: separate enforcement *mechanism* from *strength* (advisory, mandatory-waivable, mandatory-fixed); whether that is a new dimension is Jon's call **[O]**. Composition: restrictions strictest-wins, defaults nearest-wins, same-scope disagreement on authoritative rules is an error **[E] M** |
| Conflicting, stale, superseded, unapproved records | **[O] Q04**. **[A §9 P8]** stale records withheld from default delivery, shown only when asked and labelled (stale rules were followed 78/80 times with no success penalty) **[E] M narrow** |
| Authority-aware conflict resolution candidate designs (standing filter then priority, no timestamp, error on ties; challenges routed to the owner, not resolved by the agent) | **[H]** (gap designs G1; adjacent-field practice, untested on coding agents) |
| Whether durability is stored or derived | **[O]** (FULL-PICTURE section 6) |
| Supersede-don't-edit records with status fields | **[E] M** (ADR/ruleset convergence); not agreed |
| **Rule strength** as its own field: advisory, mandatory-waivable, mandatory-fixed, separate from the enforcement mechanism (automated, independently verified, judgment) | **[A §9 P7]** (separate from enforcement mechanism). The five agreed dimensions **[A §4]** are unchanged; whether strength counts as a sixth dimension or a field is not stated in section 9 **[O]** |
| Durability derived from status, scope and expiry rather than stored | **[A §9 P8]** |
| **Folder as scope:** a folder is a *value of scope* and a home for records (path-scoped rules, the folder's laws, its documentation); never an authority **[A §9 P10]**; that it adds no sixth dimension is my reading **[I]**. Agreed scope values are harness, project, feature, task **[A §4]**, which cut across folders | **[A §9 P10]** (scope predicate and record home). Open sub-questions: who owns folder manifests, strict versus inferred working-set declaration **[O]**. Practice for folder-scoped *instructions* is well established (closest-file-wins, nested and path-scoped rules) **[E] M**; folder-granted tools are barely practised and risky **[E] M**. Strains: authority and change control, cross-cutting tasks, shell access bypassing path triggers, lazy rules lost after compaction, silent truncation of over-limit nested files |
| Record classes: not every record gets the same promotion gate | **[H]** (governance-mechanics 02); classes and auto-promotion limits **[O]** |
| Stale records: labelled-stale vs withheld; stale harm invisible to success metrics, so detected mechanically | **[E] L-M** (one controlled study, 3 cases); policy **[O]** |
| Version-binding facts about code to a commit/hash rather than recency | **[E]/[H]**, FULL-PICTURE reasoning is an inference, not sourced |

**Logical stores** (names are descriptive handles, not agreed components; whether these are separate stores is itself **[O]**): (a) protected intent, (b) current engineering plan and project constraints, (c) task/change-carried proposals and evidence, (d) durable promoted knowledge, (e) execution/run state for resumption, (f) code and code-derived structure.

#### Where Jon's two ideas fit (updated)
| Idea | Where it lands | Agreed | Hypothesis / open | Evidence |
|---|---|---|---|---|
| **Semantic organization** | (1) The **structure of the harness/plugin itself and of what agents produce**, organized for fast agentic retrieval (L3, and the shape of L5 outputs). (2) Semantic routing/relevance in context selection (L4) | **[A §3]** Jon's clarification, 2026-12-11: structure of both plugin and agent output is organized semantically for fast retrieval; plus agreed discoverability, explicit dependencies, cohesion, change locality; proximity or size alone is insufficient. Semantic search must not carry mandatory constraints alone **[A §6]** | Whether it is Jon's "second principle" or part of the first is **[O] Q19, still open; nothing here fills Q19**. Semantic selection by a model is **[H] H07/H08, unvalidated** | **[E] M-/L:** code cleanliness changed cost, not capability (pass rate about -0.9 pp, input tokens -7.1%, file revisits -33.8%); progressive-disclosure summaries cut cost 30 to 58% in one wiki study. Effect of organizing *harness output stores* is untested beyond one wiki study **[GAP]** |
| **Graph-based retrieval / "nearness"** | A **retrieval and traversal path over L3 relationships** (dependencies, supersedes, derived-from, requires, scope inheritance, code structure) | Nothing beyond the agreed need for explicit relationships. Jon clarified that "how near" meant graph databasing as a potential approach **[A as a statement of what he meant]**, recorded as a candidate, not a decision | **[H] H12**: graph representation with graph distance as a nearness measure. Alternatives: plain files with index/metadata, embeddings, grep-first. Failure modes: maintenance burden, stale edges, cost over benefit. No physical database selected; logical stores first **[A §6]**. Nodes, edges, store-vs-view **[O]** | **[E]:** graph helps hidden multi-hop dependencies and localization more than editing; no retrieval family dominates, fixed fusion beat routing; cheapest graph is a tag/index in plain text; graph database justified only by deep or frequent traversals **[E] M-/L**. Bitemporal graph memory (Graphiti) **[E]** H as data model, L for coding benefit; "newest wins" conflicts with the no-silent-override rule |

**Placement rule (inferred-links-on-demand and owner-authored requires links are [A §9 P8]; the rest is evidence-backed [H]):** deterministic traversal over **declared, owner-approved ("reviewed") edges** (scope chains, supersession, requires-closure) is compatible with the mandatory tier, because it is deterministic over a small typed graph. **Inferred or unreviewed edges stay in the on-demand tier.** One synthetic study found that missing 30% of edges collapsed accuracy, which is why inferred edges cannot carry mandatory delivery **[E] L**. This resolves the v0.1 open question about graph edges and the mandatory set in principle; owners author and review declared links **[A §9 P8]**; any finer approval detail is **[O]**. A graph database is not required by current evidence for the mandatory path **[E]/[I]**.

Options catalogue from the semantic-retrieval thread (O1 organization-only through O5 typed record graph) is available in `backstock/research/semantic-graph-retrieval/`; it is a menu, not a choice.

### L4 Just-in-time context delivery
| Element | Status |
|---|---|
| Ephemeral context by default; durable info external; deliver task context just in time; release irrelevant context at boundaries; keep applicable mandatory constraints | **[A §7]** |
| Information persistence differs from context persistence; fresh agents resume without old transcripts | **[A §7]** |
| Selective erasure of live context is not assumed; fresh contexts/task boundaries may be needed | **[A §7]** |
| Smallest context isn't always sufficient; do not compress away exceptions or dependencies; agents don't hand-pick transcript segments | **[A §7]** |
| Mandatory constraints applied deterministically by scope | **[A §6]** |
| Tiered selection: deterministic, then small model, then stronger model, then human | **[H] H07** (Part A hypothesis; small-model usefulness unvalidated) |
| Harness-owned JIT delivery improves continuity and cost | **[H] H06** |
| Which facts are unconditional vs retrieved; completeness guarantee | **[O] Q02** |
| Reliable expiry of temporary context | **[O] Q05** |
| Folder-scoped delivery: the task declares a working set, the harness computes mandatory rules from it and checks them at edit time; nothing loads outside touched areas | **[A §9 P10]** (task declares its working set; harness computes the mandatory rules and checks edits); strict versus inferred declaration **[O]**; risks listed under L3 |
| Cheap lookups and early context gathering: the agent should check documentation and look things up generously, especially at the first step, rather than rely on memory | **[A §3]** (confirmed 2026-12-11); interplay with minimal-context goals **[O]** |
| Only *delivery* completeness is guaranteeable, and only relative to scope predicates; wrongly narrow scope is the residual risk; compliance is bounded by gates, not injection | **[E] M / [I]** (governance-mechanics 01); lint, mandatory-set diffs, mutation-style checks proposed **[H]** |
| Enforceable rules can be delivered by denial feedback at zero standing token cost | **[H]**, from governance-mechanics 01 |
| Rule-count harms adherence | **[E]** downgraded: synthetic only (IFScale), and model-dependent (round 8); keep always-on set small is **[H]** |
| Evidence that a rule *in context* was *obeyed* in coding agents | **[GAP]** none found; no mandatory-recall benchmark |

**Internal split of L4 (shape from [A §6/§7], mechanisms [H]):**
1. *Mandatory set*: computed from scope and event, deterministic, with a manifest of rule IDs delivered (the manifest is **[H]**).
2. *Task brief*: a handoff of intent, constraints, dependencies and accepted decisions for this task **[A §7, §8 #02/#08]**.
3. *On-demand tier*: what the agent pulls or the harness offers (grep/read, semantic, graph) **[H]**.

### L5 Orchestration as code
| Element | Status |
|---|---|
| Direction: inspectable executable coordination may change decomposition, delegation, dependencies, control flow when evidence warrants | **[A §1]** as a research direction only; no language, graph or architecture selected |
| Product learning, within-task orchestration change, and reusable harness improvement are separate concerns | **[A §1]** |
| Decomposition is distinct from coordination; order by dependencies, locality, learning value, overhead, reversibility; no fixed tiers | **[A §3]** |
| Coordination representation: fixed flow vs typed graph edits vs generated scripts vs hybrid | **[O] Q11 / [H] H01** |
| Nested loops and dynamic recruitment help some problem shapes | **[H] H03** |
| Separate mutable orchestration from trusted enforcement and persistent intent/evidence | **[H] H02** |
| Two evidence bases are often conflated: code as the *medium* of coordination inside a run (good token evidence) vs code as the *object* a search process rewrites (benchmark gains, weak regression and authority evidence). The agreed direction covers both; the evidence differs | **[E] M / L-M** (orchestration-verification file) |
| Concurrency mechanism depends on interference and ownership | **[H] H11**; single vs shared writers **[O]** |
| Budgets, stopping, named termination outcomes | **[O] Q13** |
| Exploratory code: "promote findings, not code"; production re-implemented in a fresh context; copying only through a provenance-labelled route that passes the full production gate | **[A §9 P5]**. Agreed base: exploratory code may inform agreement, production needs sufficient agreement **[A §3]**. No agent-specific leakage evidence **[GAP]**; costs about one extra implementation pass |
| Comparison with Concord | **[A §1]** Concord is a later reference; no redesign authorized; timing **[O] Q20**. Evidence read (public repo, MIT, partial): **keep** candidates: authority by location plus review route, explicit promotion ladder with cited revision/hash, deterministic enforcement of stable rules, bounded boot context with stale-reference refusal, optimistic-version concurrency **[E] M**; **fix/revisit** candidates: fixed required step sequence (conflicts with no-universal-sequence **[A §1,§3]**), evidence stored as agent-written claim, no event history, five dimensions not first-class fields, prompt weight unmeasured, enforcement dependent on host **[E] M**. Each is evidence for Jon, not a decision; about 100 of 113 decision records and the Go core were unread **[GAP]**. Concord's README overstates its completion gate: spec says completion does not recheck evidence |
| Base harness | **[O] Q22**, not agreed. Jon leans toward omp.sh; that is a stated preference, not a decision **[A: undecided, principles §1]**. Field comparison (opencode, omp, Pi, CodeWhale, Goose, Cline; source and docs read, nothing run against a model; no ranking) is in `base-harness-field-comparison/` **[E]**. Findings: only CodeWhale ships an OS sandbox; all six block before tool calls but failure behavior differs (Goose hook failure defaults to allow; omp and Pi fail closed; CodeWhale hooks don't reach sub-agent calls); project-code trust differs (Pi asks by default, omp treats it as always trusted, opencode and Goose auto-load with a warning); measured baseline of system prompt plus default tool schemas: Pi about 5.0k chars, omp about 31.5k (about 6x), others only partly measured **[E] M (MEASURED, no model call; default configuration is a floor, omp tools can be narrowed)**. Jon's two stated reasons for omp tested: extensive tools is supported by source, but omp's broad built-ins include agent-writable stores (learn, skills, memory, checkpoint) that are potential promotion paths bypassing review unless switched off; "Pi core extensibility" favors the Pi family, since omp is a fork and compatibility is only partly verified **[E]/[I]** |

### L6 Verification and learning
| Element | Status |
|---|---|
| Independent verification, not agent self-attestation | **[A §3]** |
| Instrumentation over narration: diffs, tool results, tests, provenance captured automatically | **[A §3]** |
| Promotion of discoveries to durable authority only after validation and authorization | **[A §6]** |
| Promotion stages, approvers, rollback | **[O] Q03**. **[A §9 P8]** three stages (task-local proposal, validated candidate, owner-accepted durable); gate outside the proposing agent; reserved classes need Jon, others need an independent verifier plus deterministic checks; gate-outside-the-proposer is **[E] L-M, [H]** |
| Version-bound evidence and independent acceptance reduce self-confirmation | **[H] H09**; headline numbers unconfirmed **[E]** |
| Independence comes from fresh context and separate authorship more than from a different model; a fresh-context verifier found more seeded faults than the builder's tests, a different-provider verifier added nothing; model errors are correlated | **[H]** after round 8: the different-model comparison was capability-confounded, so model independence versus context independence is untested as stated |
| Formal escalation guarantee via conformal prediction needs exchangeable calibration data | **[E] L-M**, applicability **[O]** |
| Promotion mechanics: migration-style checksummed immutable history, validate, roll forward; merge-queue validation against head plus queued changes | **[E] L-M** analogues, not agreed |
| Invalidating downstream work after a revision: lean candidate is lazy version-stamp checks plus gate re-verification; declared dependency sets only where an impact set is needed before approval | **[H]**, unsolved in the literature. **[A §9 P8]** lazy by default, eager impact sets only for reserved changes (eager cost about 2.3x tokens in one study **[E] L**); `requires` links authored and reviewed by owners, inferred links on-demand only |
| Protection of intent: path protection necessary not sufficient; keep the amendment path first-class so agents are not pushed to circumvent | **[H]** |
| Test ownership and requirement validation (TDD, Gherkin, properties, independent) | **[O] Q10**. **[A §9 P8]** acceptance suite authored from the Intent Contract by a context that has not seen the implementation; implementer may add tests but not edit acceptance |
| Measurement of cost of correct context per accepted outcome | **[A §7]** as the criterion; instrumentation **[H]** |
| Cross-task harness evolution with regression gates | **[H] H10 / [O] Q17** |
| Seeded mandatory-constraint recall eval | **[GAP]** theoretical spec only, owed |
| Separate metrics: scope-function recall, delivery recall, compliance, stale leak, promotion error, review burden, invalidation precision/recall, protection bypass, accepted outcomes per total cost | **[H]** (governance-mechanics 03) |

### X1 Enforcement and trust boundaries (cross-cutting)
| Element | Status |
|---|---|
| Deterministic enforcement preferred for stable testable rules; CI before merge enforced by CI/branch protection, not agent memory | **[A §4]** (illustrative examples) |
| Capabilities and boundaries enforced independently of model compliance | **[A §8 #14]** as a required question |
| Fail-closed hooks, protected paths, repo rules | **[E] M**; hooks that match only some tools leak; harness-candidate hook behavior unverified **[GAP]** |
| Untrusted-input handling (e.g. fence on untrusted read vs research-first) | **[E]/[O]**, combinations allowed unresolved |
| Folder or skill manifests that request tools: a folder cannot grant itself privileges; who may edit a folder's tool-request manifest is open, because anyone with project write access could otherwise escalate (repo skills can grant themselves broad tool access in current harnesses) | **[A §9 P10]** (folders may request, not grant) **/ [E] M**; **[O]** who owns folder manifests |
| Prohibitions that path triggers cannot see (shell-mediated access) | needs enforcement outside the harness **[E]/[I]**; **[O]** |
| Provenance/memory poisoning of promoted knowledge | **[GAP]** papers owed full-text read |

**Base-harness extension points as constraints on X1** (facts from `concord-and-base-harness/02`; reads of source and docs, nothing executed; Q22 stays open; Jon's lean toward omp.sh is not an agreement). The agreed requirement is enforcement independent of model compliance **[A §8 #14]**; whatever base harness is eventually attached sets the ceiling on it:
| Open item | What the evidence says | Status |
|---|---|---|
| Can a pre-execution hook reject a call? | opencode: only `tool.execute.before` can reject (source-confirmed); other hooks, e.g. shell-create, cannot. omp: `tool_call` can block, errors and timeouts fail closed (docs). | **[E] M**; nested/code-mode and MCP calls **[GAP]** (U2, U3) |
| OS-level sandbox | Neither harness has one in source; both match shell rules by command text, which is "not a sandbox". Enforcement of file-level protection falls to the host or to repo/CI protections. | **[E] M**; **[O]** whether TurboGoost must supply isolation itself |
| Trust of project-provided extension code | Both auto-load project extensions with no trust gate found (omp documents trust as always true). An agent with project write access could alter a rule that lives only in project-level extension code. Operator-level config/policy layers are the documented mitigations, untested against a tampering agent. | **[E] L-M**; tamper resistance **[GAP]** (U6) |
| Fail behavior, sandbox and project trust differ across the six harnesses surveyed (see L5 base-harness row); the agreed need for enforcement outside the model **[A §8 #14, §9 P10]** is met by none alone, which is consistent with P10's rule that prohibitions are enforced outside the harness | **[E] M**; choice **[O]** |
| Agent-writable durable stores in a base harness (learn, skills, memory, checkpoint) as promotion bypasses | **[E]** (source), configuration-dependent; must be off or wrapped to honor reviewed promotion **[A §6, §9 P8]** |
| Promotion gate as harness feature | Whether an extension can add a reviewed-write route to protected paths that bash cannot bypass | **[GAP]** (U5) |
| Subagent inheritance | opencode child gets the prompt only; omp child re-binds parent extensions. What a fresh context leaks or inherits is unmeasured | **[GAP]** (U4) |
| API stability, distribution of opencode 2.x | V1 to V2 break; npm `latest` was 1.x | **[O]**, **[GAP]** (U7, U9) |
Consequence for the map (a reading, not a decision): rules of the mandatory tier and protected intent should not depend on a single enforcement point that the agent can modify; that is a design question for X1 and L2 (Q07), not a choice of harness.

### X2 Budgets, stopping, observability (cross-cutting)
**[A §8 #12, #13]** as required questions; mechanisms **[O] Q13/Q14**. Includes all-attempt cost reporting **[H]**.

---

## 3. Primary flow: intent to promotion

```
 Intent Contract ──► Investigation ──► Evidence ──► Replanning ──► Execution ──► Verification ──► Promotion
     [A §5]          [A §3]            [A §3,§6]    [A §8 #05]     [H L5]        [A §3 indep.]    [A §6 gated]
        ▲                 │                │             │                           │               │
        │                 └── JIT context (L4) feeds every stage; fresh context at boundaries ───────┘│
        └──────────── amendment proposals (agent→user, approval required) [A §5] ◄──────────────────────┘
```

| Stage | What happens (shape) | Status of the stage | Missing or unvalidated |
|---|---|---|---|
| 1 Intent | User states goals/constraints/acceptance; authority boundaries set | **[A]** | How intent is elicited and made testable **[GAP]**; second principle **[O] Q19** |
| 2 Investigation | Agents research existing work, expose assumptions, seek contrary evidence; cheap and generous lookups, especially at the first step; exploratory code allowed | **[A §3]** | Depth threshold scaled to risk **[O] Q09** |
| 3 Evidence | Diffs, tool results, tests, provenance captured by instrumentation; carried with task state | **[A §3, §6]** | Evidence format and version binding **[H]/[GAP]** |
| 4 Replanning | Evidence revises the Engineering Plan and invalidates affected downstream work; may propose intent amendments | **[A]** shape (#05); **[O]** invalidation mechanism | How downstream invalidation is computed (dependency relationships, possibly graph) **[GAP]** |
| 5 Execution | Orchestration runs tasks, with delegation and concurrency within authority; **work proceeds in incremental architect-then-implement loops**, not from one big finished spec | **[A §3]** loop shape; **[A]** direction; **[H]** mechanisms | Q11, H11; verifier-to-architect return path format **[GAP]** |
| 6 Verification | Independent acceptance against the Intent Contract, not only the plan | **[A]** principle; **[H] H09** mechanisms | Independence criteria; false-acceptance rate **[GAP]** |
| 7 Promotion | Validated and authorized outcomes reconcile into durable stores (**[A §9]** P8 stages; P5 findings not code; P3 park when Jon is away); harness-generated end-of-work decision report lists substitutions **[A §3]** | **[A §6]** rule; **[O] Q03** boundary | Stages, approvers, rollback, conflict handling **[O]** (current focus) |

Loops that exist by agreement **[A §3]**: incremental architect/implement loops, iteration, branching, abandonment, recombination, return to earlier questions. There is no mandatory production sequence; the arrow chain above is a map of dependencies in information, not a required workflow.

### Promotion boundary view (current project focus)
```
 task-local (ephemeral)      candidate (validated)         authoritative (durable)
 discoveries, proposals ───► passes verification  ───────► owner/authority accepted
 evidence, draft decisions   and is version-bound          reconciled into L3 stores
        │                          │                              │
        └─ discarded at the task boundary unless promoted ◄─ rollback / supersede (never silent)
```
Boundaries and the three stages are **[H]** (FULL-PICTURE L4: proposal, validated candidate, owner-accepted); the agreed part is only that promotion needs validation and authorization **[A §6]**. Who accepts at each scope, and at what checkpoint, is **[O] Q03**.

---

## 4. Where the fourteen concerns land

Concerns are design questions, not fourteen services **[A §8]**. Primary layer is where the question mostly lives; secondary is where it constrains or depends. Q12 (which concerns share mechanisms) is open and this table is a first guess at it **[H]**.

| # | Concern | Primary | Secondary | Status of the answer |
|---|---|---|---|---|
| 01 | Recursive decomposition | L5 | L2 (plan), X2 (bounds) | **[O]** bounded depth/fan-out/stopping unanswered; H03 |
| 02 | Context isolation | L4 | L3, X1 | **[A]** principle; **[H]** H06/H07 mechanisms; Q02, Q05 |
| 03 | Adaptive orchestration | L5 | X1, L3 (state) | **[A]** direction; **[H]** H01/H02; Q11 |
| 04 | Dynamic delegation | L5 | L1 (authority), X1 | **[H]** H03; capability recruitment within authority is **[O]** |
| 05 | Evidence-driven replanning | L2 (plan revision), L5 | L3, L6 | **[A]** shape; **[GAP]** invalidation mechanism |
| 06 | Harness-model interaction | L4, L5 | X2 (cost) | **[H]** H07; Q06; Q22 |
| 07 | Verification and escalation | L6 | L1 (escalation to human), X2 | **[A]** independent verification; **[H]** H09; Q10 |
| 08 | Intent preservation | L2 | L3, L4 (handoff briefs), L6 | **[A]** contract/plan split; **[O]** Q07 enforcement |
| 09 | Result synthesis | L6 | L3 (provenance), L5 | **[O]** contradiction reconciliation by provenance; Q04 |
| 10 | Durable state and memory | L3 | L4, L6 (promotion) | **[A]** lifecycle; **[O]** Q01, Q03, Q05 |
| 11 | Concurrency and coordination | L5 | L3, X1 | **[H]** H11; single vs shared writers **[O]** |
| 12 | Budgets and stopping | X2 | L5, L6 | **[O]** Q13 |
| 13 | Observability and evaluation | X2 | L6, L5 | **[A]** instrumentation over narration; **[O]** replay, comparison, measurement design |
| 14 | Security and trust boundaries | X1 | L1, L3, L5 | **[A]** independent of model compliance; **[E]** M practices; **[GAP]** poisoning |

Observation (a reading, not a finding): L4 and L3 carry the most concerns (02, 08, 10 plus parts of 05, 09); L5 carries 01, 03, 04, 11; every concern has at least one open or gap element. Concern 09 (result synthesis) and 12 (budgets) have the thinnest agreed content.

---

## 5. Dependencies between layers (what must be settled before what)
- L4 mandatory-set computation depends on L3 scope/inheritance semantics (Q01) and L1 dimensions. Without a minimum schema, "mandatory by scope" has no definition.
- L6 promotion depends on L1 authority (who accepts) and L3 status fields.
- L5 self-evolution depends on X1 (orchestration must not be able to authorize its own protected edits, **[H] H02**) and on L6 measurement.
- Graph and semantic retrieval depend on what L3 records and relationships exist; defining them first would be backwards.
- Q09 (sufficient agreement) is a property of the L2 to L5 handoff.

---

## 6. Missing or unvalidated, consolidated
**Not yet covered by any note or research:**
1. Authority-aware conflict resolution (recency must not beat authority); no source addresses it.
2. Replanning invalidation: how affected downstream work is identified.
3. Result synthesis by provenance (#09) beyond principle.
4. Eliciting and testing the Intent Contract itself.
5. Poisoning and provenance integrity of promoted knowledge.
6. A measurable "semantic nearness". Q16 now points at graph distance (H12), but no matched comparison against plain files, embeddings or grep exists, and none has been run.
7. Format and storage of the end-of-work decision report and the verifier-to-architect return path.
8. Effect of semantically organizing harness *output* on later retrieval, beyond one wiki study.

**Evidence absent:**
- Any study of "in context" versus "obeyed" for coding agents; no mandatory-recall benchmark.
- Whether a small selector model helps at all (H07).
- Whether graph or semantic retrieval beats plain agent search for coding maintenance (H08/H12; evidence mixed, graph helps localization and multi-hop more than editing).
- Measured error rate of stale-rule use for coding agents (one controlled study: 78/80 runs followed stale commands, success unchanged, 0/732 edited the instruction).
- Stale-leak measurements for fresh-context handoffs.
- Matched comparison of fixed workflow vs graph edits vs regenerated scripts (H01).
- Concord decision records (about 100 of 113) and Go core unread; live baseline token cost of either candidate harness unmeasured; hook, permission and subagent behavior read in source/docs, never run.

**Still not agreed (as of v0.5):** the base harness (omp.sh is only a lean, Q22); Q19 and its numbering; which agent output counts for semantic organization; the folder sub-questions (who owns folder manifests, strict versus inferred working-set declaration); finer record classes beyond the P8 stages; gating metrics; whether rule strength is a sixth dimension or a field. Settled by section 9 (no longer open): reserved list, agent approvals, unavailable approver, waiver and stop, findings-not-code, policy as record, strength and versioned records, stale withheld, lazy invalidation, owner-reviewed requires links, protected set, durability derived, canonical layer index, evidence rubric.
(Resolved since v0.1 (as agreed): the three inventory items are now agreed **[A §3]**; Q16 clarified as graph databasing, recorded as H12.)

---

### Approved proposals tracker (approved by Jon 2026-12-11, principles section 9)
| P | Proposal in one line | Layer(s) |
|---|---|---|
| P1 | Closed human-reserved list, classified from observable facts | L1, X1 |
| P2 | Independent agent may approve non-reserved Plan changes | L1, L6 |
| P3 | Jon unavailable: park, deny irreversible by default | L1, L6 |
| P4 | Owner waives; anyone with standing stops; only owner resumes | L1, X1 |
| P5 | Promote findings, not code; labelled copy route | L5, L6 |
| P6 | Policy is a record with owner and enforcement, not an owner class | L1, L3 |
| P7 | Rule strength field; versioned records (both favored by Jon) | L2, L3 |
| P8 | Stages, durability derived, withheld stale, lazy invalidation, reviewed links, protected set, acceptance authorship, canonical layer numbering, evidence rubric, gold labels, canary disclosure | L2, L3, L4, L6 |
| P10 | Hybrid: folder as scope predicate and record home; role sets ceilings; task declares working set | L3, L4, X1 |
(P9 was a pointer to P10. Approval does not cover the consolidated design as a whole, any base harness, Q19, or which agent output counts for semantic organization.)

## 7. Relationship to other material
- **full-picture.md** (sections 9 to 12: sibling, Concord/base-harness, gap-design and proposal rounds; section 9.1 holds the crosswalk). That this map's layers are the canonical layer index is **[A §9 P8]**; the FULL-PICTURE table is a mechanism cut.
- **`recommended-design-proposal-v0.1.md`** consolidates sixteen pieces (D1 to D16). It is **[P]**, not agreed as a whole, and this map does not adopt it; pieces restating P1 to P10 are agreed through section 9.
- **full-picture.md** (section 9.1) contains the crosswalk from its L0 to L14 mechanism-family rows to this map. Summary: L1 ← decision model and parts of L0; L2 ← L0, L11; L3 ← promotion (store side), semantic organization; L4 ← L1, L3, L5, L6; L5 ← L12, L13, L14 (base harness); L6 ← promotion gate, L7, L8; X1 ← L2; X2 ← measurement and parts of L12. Overlap is partial. Canonical numbering is Jon's call; until then this map's layers index new findings (its own statement, not an agreement).
- **Sibling research folders** and where they land: `semantic-graph-retrieval/` → L3, L4; `governance-mechanics/` → L1, L3, L4, L6, X1; `orchestration-verification/` → L5, L6, L1 (decision models); `concord-and-base-harness/` → L5, X1, Q22, Q20.

## 8. Update protocol
- When a sibling finding lands: add it under the relevant layer row with its tag, cite the file, and change a tag only per this rule: **[H] to [A] only when Jon approves it into `principles-and-decisions.md`**; **[E]** never becomes [A] by itself.
- Keep tags in sync with `open-questions.md` ids; if an id disappears, mark its row, don't delete.
- Bump the version at the top and add one line below.

**Change log**
- v0.1 2026-12-11: initial map from README, principles, hypotheses, open questions, FULL-PICTURE.
- v0.2 2026-12-11: Tags refreshed for Jon's confirmations (three inventory principles now [A §3]; semantic-architecture clarification [A §3]; Q16 clarified as graph databasing, H12). Folded in semantic-graph-retrieval, governance-mechanics and orchestration-verification findings and the FULL-PICTURE section 9 crosswalk. Graph-edge question resolved in principle as a candidate rule ([H], reviewed edges only in the mandatory path). Q19 stays open. Concord and base-harness findings folded in as open items (X1 table, L5 rows); no harness chosen.
- v0.3 2026-12-11: Added tag [P] Proposal. Reflected proposals P1 to P10 as proposals (nothing approved): reserved list, approvals, unavailable approver, waiver/stop, findings-not-code, policy as record, rule strength and versioned records (favored), promotion stages and related items, folder scope and role ceilings. Updated the X1 section for folder-manifest privilege escalation. Rule strength moved from candidate [H]/[O] to [P]. Fixed stale items: overview diagram, FULL-PICTURE section pointers, decisions-waiting list. Note: backstock/history/superseded-drafts-2026-12-11/our-work-readme-before-restructure.md links to architecture/architecture-map.md; the file is at core/synthesis/architecture-map.md.
- v0.4 2026-12-11: Jon approved P1 to P10 (principles section 9, "Approve all"); re-tagged them [A §9 Pn] to match that file; [P] now applies only to the consolidated sixteen-piece design. Remaining open: base harness (omp.sh is only a lean), Q19, which agent output counts for semantic organization, folder sub-questions (manifest ownership, strict vs inferred working set). Added base-harness field comparison as external evidence (sandbox, hook failure behavior, project trust, measured baseline, tests of Jon's two omp reasons). Rule strength dimension-vs-field left open.
- v0.5 2026-12-11: Jon's second "approve all" (principles §10): sixteen-piece design approved as working skeleton, merge proposal (serialized test-gated queue, harness-watched overlap, no agent polling) approved, Concord ranking approved as written, experiments cleared. Re-tagged [P] items to [A §10]; still open: Q19, which output is semantically organized, base harness final choice, unfinished-but-valid increments on main, increment size.
- v0.5 note 2026-12-11: Jon answered the semantic-organization scope question: organize by meaning and also by a durability tier (long-term vs back-stock research); mechanics of the line (Q23) and mapping to promotion stages open.
- v0.6 2026-12-11: Jon's statements of 2026-12-11 (principles §11) noted: minimum context as leading measure (context load = size seen at once), omp.sh working assumption, ownership decides who decides, extensive up-front elicitation of user-owned domains. Where they land (ownership records, elicitor pattern, J2 and J24) is in [architecture-components-and-flows.md](architecture-components-and-flows.md) v0.3; this map is not otherwise restructured. Charcoal findings pending.
- v0.7 2026-12-11: folded in the Charcoal elicitation proposal and round-8 gap proposals as proposals only (see architecture-components-and-flows.md section 10a and full-picture.md section 16); evidence corrections applied (fresh-context verifier now [H], rule-count decay model-dependent). No layer restructured.
- v0.8 2026-12-11: principles §12 noted (elements not practice from Concord and Charcoal; grill-me; no limit on early questions; vector analysis as an inclination; delivery as pieces that work together). Where they land: architecture-components-and-flows.md v0.5 sections 5a and 10b. Wherever this map says Concord parts are kept, read: taken as elements and evidence, not as practice to copy.
- v0.9 2026-12-11: round R-A and R-C proposals noted (proposals only): a Human Channel (the question tool) and a Model Runtime Port appear as shared pieces beside the layers; records get a minimum envelope. See architecture-components-and-flows.md v0.8 sections 4 and 10b.
- v0.10 2026-12-12: not rewritten; glance version added. Records Jon's answers D-01, D-14, D-18, D-32/D-86, D-72, D-75, D-97, D-99, "Simple and fast is best", his naming/grouping/hierarchy note, his 2026-12-12 statements on Concord and dynamic orchestration (principles §1, §13). Proposals folded as proposals only: hooks-only and gate account, simplicity lens, structure-as-information, naming-placement-and-code-map, code-map build/wrap/adopt, second-pass walkthrough merges and cuts. L5 marked under revision. Full body rewrite waits for R-L.
