# 02 Inventory of every judgment point in the current design, sorted by who can decide it

**Round R-D, 2026-12-11.** Inference over our own design files, not external evidence, except where tagged **[E]**. Nothing here is agreed.
**What I read for this inventory.** In full: `core/agreements/principles-and-decisions.md`, `core/synthesis/turbogoost-architecture-plan.md` (v0.3 as read; a v0.4 landed while this round ran and I did not re-read it), `core/synthesis/completion-tracker.md`, `core/synthesis/architecture-components-and-flows.md` sections 1 to 10b (v0.8 as read), `core/hypotheses/architectural-hypotheses.md`, `core/proposals/research-gap-proposals-2026-12-11.md`, `core/proposals/elicitation-gap-finder-proposal-2026-12-11.md`, `backstock/research/orchestration-verification/orchestration-verification-decision-models.md`, `backstock/research/gap-research/07-decision-model-options-survey.md`, `backstock/research/gap-designs/g6-matched-orchestration-comparison-design.md`. In part: end-to-end walkthrough findings (sections 1 to 4), class-7 proposal (sections 2 to 4), intent-contract elicitation proposal (sections 1 to 3), piece contracts (sections 2.3 to 4), minimum record schema (sections 4 and 5), gap-research 04 (Q11 and runtime sections by search). Not read this round: the walkthrough files themselves, the R8 files, the briefs.

## How each slot is sorted
- **C, plain code over records:** a pure function of records, stamps and observable facts (paths, diffs, counts, test results). Includes running an executable oracle (tests, gates), which is code judging an artifact.
- **M, needs a model:** the input is natural language or a design whose meaning matters, and no predicate over existing fields decides it.
- **H, needs the human:** the decision is in a user-owned domain or on the reserved list **[A §9 P1, §11]**, or it sets a value judgment (a ceiling, a threshold, what is critical).
- **U, unclear:** it could be code if a field or vocabulary exists that the design has not yet agreed; otherwise it falls to a model.
- Many slots are **compound**: a model drafts, code checks, the owner decides. The table names each part. The rule that decides the sort is **ownership first** **[A §11]**: in a user-owned domain a model may draft or flag but never decide; in an agent-owned domain a model may decide within gates; established constraints are applied by code.

## The inventory (58 slots)
Ids are S01 to S58. "Where" names the component (C1 to C10) or piece and the act point (A1 to A8) from the piece-contracts proposal. "Source" points to the proposal or agreement that creates the slot.

### Intent and elicitation (lifecycle step 1)
| Id | Judgment | Where | Source | Sort | Notes |
|---|---|---|---|---|---|
| S01 | Propose which domain owns each area (user, agent, constraint) with a reason | Elicitation | class-7 §3.2; [A §11] | **M drafts, H decides** | Ownership of a user domain is Jon's call by definition |
| S02 | Is this question a fact the repository can settle, or a decision only Jon can make? | Elicitation, investigator | elicitation proposal §1 (Charcoal "fact or decision") | **M** | Agent-owned triage; error direction is benign if it errs toward asking |
| S03 | Generate the questions for one area, with recommendation and consequence | Elicitation | class-7 §3.4; elicitation §1 | **M** | Generative; one-area context |
| S04 | Order questions: dependency first, impact second | Human Channel | [A §12]; elicitation §1 | **C** over owner-reviewed clause dependency edges; **U** where edges do not exist yet | Walkthrough rank 18 proposes harness-held frontier over edges |
| S05 | Group questions that share one decision into one card | Human Channel | walkthrough rank 9 | **C** if every question carries the decision or clause id it serves; else **U** (model clustering) | Recommend the id, so this stays code |
| S06 | Turn Jon's verbatim answer into a normalized clause (statement, strength word) | Elicitation | schema §4; D-31 | **M drafts, H confirms** | Verbatim stays as non-delivered provenance [P D-04] |
| S07 | Tag the clause to areas (scope) | Elicitation | schema §3; walkthrough rank 2 | **M drafts, H confirms** | Wrong tags silently drop or flood rules; tag coverage should be a checked property (elicitation §3) |
| S08 | Decide whether a clause is critical (mandatory) or advisory | Elicitation | [A §9 P7]; elicitation §1 | **H** | Strength is the owner's call |
| S09 | Every catalogue item has a disposition; every critical clause has an observable check; unknowns are named | Elicitation | elicitation §1 (sufficiency conditions) | **C** | Field-presence checks |
| S10 | "No unresolved decision could materially change scope or behaviour" | Elicitation | elicitation §1 | **M** (fresh-context challenge over the residue) then **H** | The one sufficiency condition that is semantic |
| S11 | Saturation signal (new questions stop yielding new clauses) | Elicitation, Instrumentation | class-7 §3.7; gap finder G4 | **C** | A count; input to Jon's "enough", never a stop |
| S12 | Declare elicitation enough | Human Channel | class-7 §3.7; D-03 | **H** | [A §11, §12] |
| S13 | Gap finder: catalogue and implication-map coverage | Gap Finder | gap finder G2 layers 1 and 2 | **C** | Deterministic floor |
| S14 | Gap finder: map answers to catalogue nodes | Gap Finder | G2 layer 3 | **M (encoder)**, add-only | An embedding model is a small model; may only raise a gap [P G3] |
| S15 | Interpretation divergence: do independent readings of a clause split? | Gap Finder; also S36 | G2 layer 4; schema §6 step 3; walkthrough rank 4 | **M (k fresh readings) + C (compare)** | Used in three places; see file 03 |
| S16 | Contradiction candidates among clauses | Gap Finder | G2 layer 6 | **M (encoder) proposes, M verifier checks, H confirms** | Shared with S47 |
| S17 | Author the acceptance check for a clause (Given/When/Then, then executable test) | Verification (authoring) | [A §9 P8]; schema §6 | **M** (fresh, has not seen the implementation); **H** sees the one-line Given/When/Then for mandatory clauses (D-30) | |
| S18 | Is this amendment proposal well-formed and routed? | Authority | [A §9 P8] | **C** (typed action); content **H** | |

### Admission and classification (step 4, act point A1)
| Id | Judgment | Where | Source | Sort | Notes |
|---|---|---|---|---|---|
| S19 | Is a decision on the reserved list (Contract change, mandatory-fixed rule, authority rule, spend over budget, irreversible or external action, licence)? | Authority | [A §9 P1] | **C** from observable facts | Agreed to be code; never the proposer |
| S20 | Materiality: does a Contract-silent choice change outcome, cost or risk? | Authority | class-7 §2 step 0; walkthrough rank 3 | **C over declared effects** (dependency, service, interface, schema, data, external effect, spend, customer-visible change); **U** for "customer-visible behaviour" | Declarations may only raise a class; merge checks diff against declaration. Riskiest runner-up (file 03) |
| S21 | Declare the effects of a plan increment | Architect (C5) | walkthrough rank 3 | **M** (agent writes the declaration) checked by **C** at merge | Under-declaration of non-diff effects is the residual risk |
| S22 | Which domain owns this choice? | Authority | class-7 §2 step 2; [A §11] | **C** (scope resolver over ownership records; constraints, then most specific, strictest wins) | The architecture's main win: no model |
| S23 | Ownership match uncertain (tags missing or ambiguous) | Authority | class-7 §4 | **M flag, add-only, two runs; H** on disagreement | A model may raise a reservation, never lower one |
| S24 | Split a straddling choice into domain-pure parts | Architect, Authority | class-7 §4 | **M proposes split; C** keeps the user-owned part reserved; **H** if inseparable (human owner prevails) | A wrong split could hide a user-owned part; the add-only rule applies |
| S25 | Same-scope ownership records disagree | Authority | class-7 §4 | **C** detects; **H** (record owner) resolves | Never by recency or by the agent |
| S26 | Declare the task's working set | Run | [A §9 P10]; D-05 | **M** declares, **C** checks against what is touched | Strict declaration recommended (D-05) |
| S27 | Compute the mandatory rule set | Delivery | [A skeleton D4] | **C** | Never by semantic search [A §6] |
| S28 | Overlap with active work at admission | Run | [A §10] | **C** | |
| S29 | Which steps a small item may skip (proportionality) | Run (fixed table outside the editable layer) | walkthrough rank 16 | **C** (table plus size predicate); **H** sets the table | Verification and the gate are never skipped |

### Context build and brief (steps 2, 3, 5)
| Id | Judgment | Where | Source | Sort | Notes |
|---|---|---|---|---|---|
| S30 | Rank advisory lines under the brief cap | Delivery | schema §5 | **C** (strength, then scope specificity, then recency); **U** whether relevance ranking by a model would help | The only place a dedicated small selector (H07) would live. Mandatory lines are never ranked away [A §7] |
| S31 | What an investigator looks up and what its bounded finding says | Investigator | [A §3 cheap lookups]; J22 | **M** | Agent-owned; output is a typed, tainted finding |
| S32 | Key the architect's brief to the work item's areas with a "reserved here" list | Delivery | walkthrough rank 17 | **C** | |

### Orchestration (steps 3, 6; C4)
| Id | Judgment | Where | Source | Sort | Notes |
|---|---|---|---|---|---|
| S33 | Decompose: what increment to architect and build next | Architect | [A §3 incremental loops] | **M** | Agent-owned; the core of the work |
| S34 | Approve another agent's plan change (P2) | Independent agent plus gate | [A §9 P2] | **M** (fresh, not the author) **+ C** gate | Approval recorded |
| S35 | Retry, replan or escalate after a failure | Run | D-11; walkthrough rank 13 | **C** by failure class and count (K returns, N rejections in an area, repeated denials end the run as `denied`); the *content* of a replan is **M** | The choice of branch can be a table; recommend it is |
| S36 | Budget allocation within Jon's ceiling | Run | D-11 | **C** (default split by step); **H** owns the ceiling | A model allocator has no evidence of benefit [I] |
| S37 | Which termination outcome applies (eight named outcomes) | Run, Enforcement | D-11; walkthrough rank 13 | **C** from events (caps, gates, denials, parks, verified) | "Left undone" derived from unmet checkable sub-items; any agent note is a labelled claim |
| S38 | Reduce step: deduplicate parallel results | Run | D-11; J8 | **C** by evidence root (origin) | |
| S39 | Reduce step: check checkable claims | Run, Verification | J8 | **C** (run the check) | |
| S40 | Reduce step: adjudicate a dispute that no check settles | Verification (fresh context) | J8 | **M** | Bounded findings only |
| S41 | Admit a within-task orchestration edit (data flow, delegation, budgets or gates, protected intent) | Run, Authority | orchestration-verification §1.4; G6 | **C** validates against an edit vocabulary and classes the edit by what it touches; classes (iii) budgets/gates and (iv) intent are **H** | |
| S42 | Which model tier runs each role | Model Runtime Port | D6 in survey 07 | **U**; recommend **C** (a fixed role-to-tier table) until slot tests exist | See file 03 on routing evidence |

### Verification and return (step 7, act point A5)
| Id | Judgment | Where | Source | Sort | Notes |
|---|---|---|---|---|---|
| S43 | Do the deterministic gates and the acceptance suite pass? | Verification | [A §9 P8] | **C** (executable oracle, run from the protected store at the clause revision) | F9 "oracle first" ordering |
| S44 | Residual review where no executable oracle covers a clause | Verification | [A §3 independent verification] | **M** (fresh context, contract plus artifact, not the builder's reasoning) | |
| S45 | Which class a finding is (implementation defect, plan flaw, Contract ambiguity) | Verification | D-13; walkthrough rank 4 | **M** labels; **M+C** divergence check (S15) on any defect citing a Jon-owned clause; ambiguity goes to **H** | **Riskiest slot** (file 03): a model's reading can silently become the Contract |
| S46 | Re-verify after a repair? | Run | walkthrough rank 11 | **C** (does the repair diff touch the suite's scope?) | |

### Merge, promotion and records (steps 8, 9; act points A6, A7)
| Id | Judgment | Where | Source | Sort | Notes |
|---|---|---|---|---|---|
| S47 | Unkeyed rule conflict at promotion | Promotion | D-12; round 8 B3 | **M** (pairwise verifier, fresh) proposes; **H** (owner) confirms | Keyed conflicts are code (S48). Walkthrough rank 20 proposes a lint forcing slots on mandatory records, shrinking this slot |
| S48 | Same-slot overlapping-scope conflict | Promotion | D-12 | **C** | |
| S49 | Merge gate, stamp check, rejection class and routing | Integration | [A §10]; walkthrough rank 11 | **C** | |
| S50 | Is an amendment mechanical (no rework) or semantic? | Records, Authority | D-06, D-38 | **C** (fixed deterministic diff class) or **H** (owner tags non-semantic when approving); a model may only *suggest* | D-38 recommends exactly this |
| S51 | Poisoning defences: taint, two independent origins, verbatim-span check | Promotion | D-12 | **C** | Content screening by a model is weak [E] and not relied on |
| S52 | Promote a validated candidate to owner-accepted durable | Promotion | [A §9 P8] | **H** for reserved classes; **M** (independent agent, P2) **+ C** otherwise | |
| S53 | What a challenger does while its challenge to a rule waits | Authority | D-41 | **C** over the typed challenge (cites security, data loss or irreversible harm from an untainted or checked origin); **M** writes the challenge; **H** decides | |
| S54 | Approve a capability request from a folder | Enforcement | D-43 | **H** | |
| S55 | Stale, retention and load class of a record | Records, Delivery | [A §9 P8]; D-09b | **C** (derived) | |
| S56 | A record restates another's content without a basis | Records (lint) | walkthrough rank 8 | **C** | |

### Security and reporting
| Id | Judgment | Where | Source | Sort | Notes |
|---|---|---|---|---|---|
| S57 | Untrusted text (tickets, web, tool output) | Delivery, Records | D-42; J11 | **C** (structural: quoted, `external` taint, can never set scope or basis); an **M** content screen is optional and weak [E M-H: adaptive attacks bypass detectors] | |
| S58 | End-of-work report content, including substitutions | Instrumentation | [A §3] | **C** (generated from records and events) | Any prose summary would be **M**, labelled as derived |

Action permission for tool calls (survey type D3) is covered by S19, S26 and the enforcement perimeter: **C** first, fail closed; a model classifier in the grey zone is an optional layer with a measured 17% miss rate on real overeager actions **[E H for the figure, M generalization; inherited]**.

## Counts
| Sort | Slots | Share |
|---|---|---|
| **C** alone or as the deciding part | S04*, S05*, S09, S11, S13, S19, S20*, S22, S25 (detect), S27, S28, S29, S30, S32, S35, S36, S37, S38, S39, S41 (validation), S43, S46, S48, S49, S50, S51, S53 (rule), S55, S56, S57, S58 | 31 of 58 (asterisk: code only if a proposed field or vocabulary is adopted) |
| **M** decides, in an agent-owned domain | S02, S03, S31, S33, S34, S40, S44 | 7 |
| **M** drafts or flags, **H** or **C** decides | S01, S06, S07, S10, S14, S15, S16, S17, S21, S23, S24, S26, S45, S47, S52 | 15 |
| **H** decides with no model | S08, S12, S18 (content), S54 | 4 |
| **U** unclear | S42 (and the residue of S04, S05, S20, S30) | 1 plus 4 residues |

**What the counts say [I].** (1) The authority and enforcement path (S19, S22, S25, S27, S43, S48 to S51, S55) is entirely code; this confirms the walkthroughs' "deterministic spine held". (2) Every model slot either sits in an agent-owned domain or only drafts and flags for an owner or a code check. No model makes a decision in a user-owned domain. (3) The model slots cluster where *meaning crosses into a field*: clause normalization and tagging, effect declaration, finding classification, divergence, conflicts without keys. Each proposed field (declared effects, area records, slot keys, decision ids on questions, failure classes) moves a slot from M or U to C. That is the walkthroughs' finding restated as a cost lever: **every new typed field the agents fill once saves a model judgment at every later act point.**

## The model slots, with smallest sufficient context
Estimates are **[I]**, built from the measured omp floor (about 1.3k tokens for a read-and-run role, about 1.9k with four tools and a replaced prompt; base-harness research, MEASURED) and the schema proposal's 48-token clause line. They are targets for the pilot, not measurements.

| Slot | Smallest sufficient context (what the model sees at once) | Est. peak | Output | Error direction and guard | Cheaper model plausible? |
|---|---|---|---|---|---|
| S01 ownership draft | Floor, area list (one line each), decision-rights catalogue entries, repository structure map summary | 3k to 5k | proposed owner and reason per area | Jon confirms every one | Not worth it: low volume, one-off, Jon reads every output |
| S02 fact or decision | Floor, one draft question, investigator finding if any | 2k to 3k | label plus the finding id | Errs toward asking: benign | Plausible later (closed label, short input); no evidence yet |
| S03 question generation | Floor, one area, its catalogue items, existing clauses for the area, findings | 5k to 8k (walk 2 stayed under 8k) | questions with recommendation and consequence | Misses show up as elicitation misses (E5 measure) | No: generative and quality-critical |
| S06/S07 clause and tags | Floor, Jon's verbatim answer, the question, the area list | 2k to 3k | clause line, strength word proposal, area tags | Jon confirms; tag coverage lint | No: Jon sees every one anyway; quality is cheaper than a second card |
| S10 challenge | Floor, the gap finder's residue (not the whole Contract), the catalogue items without disposition | 4k to 8k | challenges as questions | Add-only | No evidence either way |
| S14, S16 encoders | No generative context; texts embedded one at a time | n/a | similarity scores | Add-only | Yes by construction: an embedding model is small; still advisory only |
| S15 divergence | Floor, one clause line, its area, probe questions; **one reading per fresh context**, k contexts | 1.5k to 2.5k each | an interpretation plus answers to fixed probes | Splits go to Jon; the danger is a *missed* split | **The best test case for a cheaper tier** (file 03) |
| S17 acceptance authoring | Floor, one clause, its area's declared interface, existing protected checks index | 3k to 6k | Given/When/Then plus test | Jon sees Given/When/Then for mandatory clauses (D-30); mutation checks | No: independence and test quality matter most; weak tests are the known failure [E M] |
| S21 declared effects | Inside the architect's own context; the vocabulary is about 10 lines | +0.3k | effect list | Merge checks diff against declaration; declarations only raise | Not separate: part of S33 |
| S23 ownership flag | Floor, the decision's observable facts, candidate ownership records (one line each) | 1.5k to 2.5k | flag or no flag, twice | Add-only; disagreement escalates | Plausible: closed label, add-only, and labelled cases accumulate in the pilot |
| S24 straddle split | Inside the architect's context | +0.5k | split proposal | User-owned part stays reserved | Part of S33 |
| S31 investigator | Floor, question, pulled documents | 9k to 12k (walks) | one bounded finding | Taint; findings never authority | Possibly for plain retrieval and summarization; untested for software questions |
| S33 architect, and the builder in step 6 (the work itself, not a judgment slot) | Floor, brief, mandatory set, tool output as it works | builder about 11k in walk 1 (7k of it tool I/O) | plan increment, code | Gates, verification, queue | No: this is the work |
| S34 plan approval | Floor, the plan diff, Contract lines in scope, the gate result | 3k to 5k | approve or object with reason | Gate first; reserved items never here | Unknown; no evidence |
| S40 dispute adjudication | Floor, the two bounded findings, their evidence pointers | 2k to 4k | which holds, or escalate | Escalate on doubt | Judging code correctness wants a strong model [E M, CodeJudgeBench] |
| S44 residual review, S45 classification | Floor (read and run tools), Intent excerpt, acceptance suite index, the diff or pointer; **not** builder reasoning | 4k to 8k | bounded finding record with class | Divergence check on clause-citing defects; K returns cap | No for the review; classification is where the risk sits (file 03) |
| S47 pairwise conflict | Floor, two record lines with scopes | 1k to 2k | conflict or not, with reason | Owner confirms; recall matters more than precision | Plausible after labels exist (CLASH-style pairwise verification reached F1 .84 to .92 with candidate retrieval [E M, inherited]) |

**Total model slots that decide anything:** seven, all in agent-owned work (S02, S03, S31, S33, S34, S40, S44). Everything else that uses a model is a drafter or a flag with a code or owner check behind it.
