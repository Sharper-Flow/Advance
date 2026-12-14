# TurboGoost full picture (living document)

**Status:** theoretical synthesis of external evidence and candidate answers. No decisions, no technology picks. Updated each research round. Round 2 completed 2026-12-11.
Labels: [A] agreed (principles-and-decisions.md), [H] hypothesis, [E] external evidence with confidence (H/M/L). Detail: files 00 to 07 and round2-A/B/C in this folder.

## 1. Shape of the solution (theory)
North star [A]: the agent works on the problem; the harness manages what it needs to know. The evidence points to a layered system in which the cheapest reliable mechanism handles each decision, and models are used only where a predicate over observable facts cannot decide:

| Layer | Job | Mechanism family (candidate) | Evidence status |
|---|---|---|---|
| L0 Intent and authority | User-governed Intent Contract; agent-governed Engineering Plan [A] | Versioned records with authority/status/scope fields; supersede, don't edit | [E] M: ADR/ruleset/OPA patterns converge |
| L1 Deterministic delivery | Mandatory rules reach the agent by scope, path or event | Scope-keyed injection; manifest of rule IDs present | [E] M for practice; no completeness benchmark exists |
| L2 Enforcement outside the model | Protected files, permissions, merge gates | Hooks, repo rules, CODEOWNERS, CI; fail-closed | [E] M; hooks matching only Edit/Write leak; crashed hooks fail open unless set to block |
| L3 Fresh contexts and external state | Expiry by construction, resumption without old transcripts [A] | Task brief plus durable store; fresh agent per boundary | [E] M; no stale-leak measurements |
| L4 Promotion gate | Discoveries become durable authority only after validation and authorization [A] | Proposal, validated candidate, owner-accepted; gate outside proposing agent | [E] L-M (preprints) |
| L5 Discovery on demand | Non-mandatory context | Agent grep/read, optional structural map | [E] M, mixed |
| L6 Model-assisted selection and judgment | Ranking, routing, grey-zone calls | Small model or stronger model, escalated by executable signals | [E] L-M; no evidence for selecting mandatory constraints |
| L7 Independent verification | Acceptance not self-attested [A] | Separately authored acceptance, mutation/property checks | [E] M; direction holds, headline numbers unconfirmed |
| L8 Measurement | Cost of correct context per accepted outcome | Rule-presence manifest, gold-context recall/precision, all-attempt cost | [E] M; no mandatory-recall benchmark |
| L9 Decision model | Which layer decides what | Layered: rules for observable facts, models for the grey zone, humans for intent (07) | [H]; thin evidence |

## 2. Context and token cost lens
Judge by cost of correct context (selection + injection + omissions + rework + escalation per accepted outcome) [A]. Cheapest layers first: L1 to L3 spend no model judgment; add L5 to L6 only if matched measurements improve accepted outcomes per total cost.
Round 2 correction [E]: "more rules reduce adherence" is established only on a synthetic task (IFScale: best 68.9% at 500 instructions, one model; round2-A). A Claude Code study found no effect of file size or rule position on adherence. Context-file studies are mixed: no significant success effect, about 20% extra cost for LLM-generated files, but 20 to 29% lower runtime in another study. So: keep the always-on set small and non-obvious [H], but do not cite rule count as a proven coding result. Round 8: IFScale decay and primacy effects are model-dependent, and the 'others 7 to 53%' figure should read 7 to 63%.

## 3. Evidence strength changes in round 2
- Downgraded: rule-count-hurts-adherence (synthetic only); the AGENTS.md cost/no-gain claim (underpowered, generated files only); round-1 "Claude over 79%" on ImpossibleBench (unverified).
- Upgraded or clarified: file-06 spot-check mismatches (STORM, CAID, ATM, SAIGE, Scaling Agent Systems) were scoping errors, not bad numbers. Scaling Agent Systems' own regression found error amplification not significant (p=0.658), so don't cite it as cause.
- Still absent: any study measuring both "rule was in context" and "rule was obeyed" for coding agents.

## 4. Tensions between briefs and agreements (round2-C): compatible readings, nothing changed
| Tension | Reconciled reading (evidence-backed, not adopted) | Residual |
|---|---|---|
| Append-only log vs "current truth, no journals" | Git history and commit metadata are the log | Dead ends that never reach a commit |
| Two model tiers vs four-tier H07 | Largely counting convention (H07 counts non-model tiers; RouteLLM binary) | Whether a small selector helps at all |
| Fence at first untrusted read vs research-first | Meta's Rule of Two restricts property combinations; read-only research sessions are compatible | Which combinations are allowed |
| Single writer vs shared writers | CAID's winner is multi-writer with one merge gate; round 8: its headline gains were one model only (about +6 on Sonnet 4.5) and soft isolation without worktrees scored below a single agent; no matched comparison exists | Open (H11) |
| Scope-owner authority vs protected intent | Compatible by layer (Plan vs Contract) | Loose reading of brief 08 |
| Inconsistent evidence grades across briefs | Apply one rubric | Needs Jon's rule on evidence use |

## 5. Concord and candidate base harnesses (round2-B, comparison only)
- Concord [E, M]: evidence-gated state machine (SQLite, Linear planning, OpenCode host, four fixed workflow types). Matches several agreements; fixed templates cut against adaptive, no-fixed-sequence stance; records evidence but does not run tests or attest reviewers; internal tension on automatic context supply. About 110 decision records and the Go code were not read.
- omp.sh = oh-my-pi (can1357/oh-my-pi, fork of pi-mono, MIT); opencode v2.5.1 at anomalyco/opencode (V2 plugin/permission API breaks V1). Compared on injection, hooks, permissions, protected paths, subagents, sessions, tools, plugins, config scoping, SDK. Evidence is docs only. Unknowns: whether opencode's pre-execute hook can block a call; OS-level sandboxing in either; what a subagent's fresh context leaks; baseline token overhead; upgrade stability.

## 6. Open decisions for Jon (unchanged, theory only)
Q19 second principle (see principles inventory: announced, never stated). Q16 metric ("how near different definitions of things are"). Evidence-use rule. Isolation vs shared writers. Promotion stages and approvers. Durability stored or derived. Waivable harness policy. Base harness (Q22). Decision model (Q18). Three unconfirmed inventory items (end-of-work substitution report, incremental architect/implement loops, cheap early lookups).

## 7. Round 3 findings (added)
- **Promotion gates (round3-A) [E]:** GovMem (full read): dependency-aware promotion gate cuts false promotion to 0.032 on real traces but sends 83 of 120 candidates to review and recall drops to 0.448; a trivial review-all-correlated policy scores 0.033. Gates trade safety for human review burden; reviewer agreement was low (kappa 0.208). Memory-poisoning (MINJA 98.2% injection success on GPT-4/4o agents; AgentPoison partly read) supports gating self-written memory. CaMeL: 77% of AgentDojo tasks vs 84% undefended, attacks to 0, about 2.8x input / 2.7x output tokens: capability separation costs tokens and policy authoring.
- **Enforcement (round3-A) [E]:** ImpossibleBench: strictest prompt cut GPT-5 cheating 92% to 1%; flag-for-human cut GPT-5 54% to 9% but barely moved Opus 4.1. Claude Code `InstructionsLoaded` hook exists but is non-blocking and observability-only; hooks fail open by default unless configured to block; Edit/Write matchers don't cover Bash.
- **Amendments, checkpoints, experiments, delegation (round3-B) [E, L-M]:** Spec-driven tooling names flow-back, flow-forward and living-spec conventions and warns of silent divergence. Checkpoint triggers: observable-event triggers fit instrumentation-over-narration. Spike practice (promote findings, not code) is the closest match for experiment promotion; no research on promotion criteria. Delegation research governs tool access, not decision rights; no source found on approval chains for engineering decisions.
- **Eval spec and Concord lessons (round3-C):** Theoretical seeded eval for mandatory-rule recall and compliance (8 factors, 8 measures). Concord operating experience: prose rules drifted until moved into CI checks (CD-0069); external memory store held 7 imported rows and was removed (CD-0106); host-injected lines couldn't be scoped or negated (CD-0063), a criterion for base-harness choice; its 94-session instruction pilot found wide intervals and a rubric that rewarded rule violation. About 85 of 113 decision records unread.
- **Semantic organization and graph (round3-D) [E, L-M]:** evidence covers retrieval tools, not how output organization affects later retrieval, which is the central gap against Jon's definition. Structure helps small models most; token cost mixed (RepoNav about doubles trace tokens; CodeStruct cuts 12 to 38%); no harness-independent winner for grep vs semantic search. Function-level chunks were worst in one study. Jon clarified Q16: "how near" meant graph databasing; recorded as hypothesis H12. Graph-specific evidence (code and knowledge graphs, cost vs simpler structures) is still to research by the sibling thread.
- **Jon's confirmations recorded in principles:** semantic architecture applies to the harness's own structure and agent output; three added principles (end-of-work decision report, incremental architect-implement loops, cheap early lookups).

## 8. Needs analysis: what TurboGoost needs to be theoretically complete
Legend: Est. = established [A] or well supported [E]; Gap = missing or unvalidated; Dep. = depends on; Jon = only Jon can supply.

| Layer | Required capabilities | Established | Missing or unvalidated | Dep. | Jon |
|---|---|---|---|---|---|
| L0 Intent and authority | Two governed documents; baseline; protected-change approval; amendment propagation; exception ownership | Two-document split, git baseline, approval for intent changes [A] | Propagation of an approved amendment to branches and in-flight agents (round3-B: candidates only); delegated authority in multi-agent settings; minimal record schema | L2 for enforcement | Waivable harness policy; who approves; durability stored or derived |
| L1 Deterministic delivery | Scope applicability, inheritance, completeness check, conflict surfacing | Deterministic by scope [A]; practice [E] | No benchmark or tool verifies completeness; rule volume effect only shown on synthetic tasks | L0 records | Which rules are always-on |
| L2 Enforcement outside model | Protected paths, permissions, CI/merge gates, fail-closed | Principle [A]; mechanisms [E] | Coverage of shell writes; fail-open defaults; whether candidate base harnesses can block (unknown) | Base harness (Q22) | Protected file list; non-waivable set |
| L3 Fresh contexts and external state | Task brief, resume without transcripts, expiry by construction | Principle [A] | No stale-leak or resumption measurements; brief fidelity | L0, L1 | None known |
| L4 Promotion and rollback | Stages, validation, authorization, supersede, dependants invalidation | Principle [A]; gate pattern [E] | Stage definitions; review burden vs recall (GovMem); authority-aware conflict handling (no source) | L0, L2 | Promotion points; approvers |
| L5 Discovery on demand | Cheap lookup early and throughout [A, newly confirmed] | [E] M | Structure vs search winner is harness-dependent | L8 | None |
| L6 Model-assisted selection | Ranking, routing, grey zone | Hypothesis only [H07] | No evidence for mandatory-constraint selection; tier count unresolved | L1, L9 | Tier policy |
| L7 Independent verification | Acceptance independent of implementer; verifier hands back to architect [A] | Principle [A]; independent tests catch more faults [E, direction] | Test ownership model; validation of the requirement itself; BDD/requirement-validation evidence absent | L0 | Who owns acceptance |
| L8 Measurement | Cost of correct context per accepted outcome | Concept [A] | The seeded eval is only a spec (round3-C); no mandatory-recall benchmark | L1 to L6 | Test bed (own repos?) |
| L9 Decision model | Which layer decides what | Taxonomy [H] (file 07) | Thin evidence; Jev second-hand | All | Preference, if any |
| L10 Semantic organization | Harness structure and agent output organized for fast retrieval [A, clarified] | Retrieval tools [E] | Whether organizing output speeds later retrieval is untested; graph vs simpler structure [H12]; Q16 measure | L1, L5, L8 | Which artifacts count as output; what defines optimal |
| L11 Decision reporting and traceability | End-of-work report of agent decisions via instrumentation [A] | Instrumentation principle [A] | Event set that triggers a plan checkpoint (round3-B candidates) | L0 | Report format and audience |
| L12 Orchestration and runtime | Coordination representation, concurrency, budgets, stop outcomes, recovery | Direction [A] | No matched comparison of fixed vs graph vs regenerated; replay conflicts with regenerating code; isolation vs shared writers open | L2, L7 | H01 experiment go-ahead |
| L13 Self-improvement | Cross-task harness evolution with regression gates | Direction only [A] | One study found severe forgetting; verification code must sit outside the editable surface | L7, L8 | Priority and scope |
| L14 Base harness and migration | Fit with Concord replacement | Candidates identified | Hook blocking, sandboxing, subagent leak, token baseline, upgrade stability; Concord ~85 records unread | L2 | Base harness choice (Q22); what to carry over from Concord |

### Dependency reading
L0 and L2 are roots: nothing else is trustworthy until records have authority fields and the approval gate lives outside the model. L1, L3, L4 sit on L0. L8 gates every adoption decision for L5, L6, L9, L10, L12, L13. Q22 (base harness) constrains how L2 is possible, so it should be judged against L2 and L1 requirements rather than the reverse.

### What only Jon can supply
Q19 numbering; Q18 preference; Q22 choice; who approves promotions; waivable policy; protected files; which agent output counts for semantic organization and what "optimal" means; whether his repos are the test bed; report format; evidence-use rule; H11 isolation vs shared writers.

### Biggest theoretical gaps (no external answer found)
1) authority-aware conflict resolution; 2) mandatory-constraint completeness verification; 3) effect of organizing outputs on later retrieval; 4) experiment promotion criteria; 5) approval chains for engineering decisions; 6) matched orchestration comparison.

## 9. Sibling findings stitched in (round 4)
Sources: core/synthesis/architecture-map.md (v0.1), backstock/research/semantic-graph-retrieval/, orchestration-verification/, governance-mechanics/ (3 files; thread still running), Concord/base-harness thread (pending). All are summarizing-fetch reads; single-study numbers are M or L.

### 9.1 Crosswalk: this document's L0 to L14 vs the architecture map's L1 to L6, X1, X2
The map is the structural axis; the table in section 1 and 8 is a mechanism-family cut. Neither is agreed. Crosswalk (partial overlap, not one-to-one):
| Map layer | This document's rows |
|---|---|
| L1 Governance and decision domains | L9 decision model; parts of L0 |
| L2 Intent Contract and Engineering Plan | L0, L11 |
| L3 Information architecture and stores | L4 promotion (store side), L10 semantic organization |
| L4 JIT context delivery | L1, L3, L5, L6 |
| L5 Orchestration as code | L12, L13 (self-improvement), L14 (base harness) |
| L6 Verification and learning | L4 promotion gate, L7, L8 |
| X1 Enforcement | L2 |
| X2 Budgets, stopping, observability | L8 measurement, parts of L12 |
Which numbering becomes canonical is Jon's call; until then the map's layers are the better index for new findings.

### 9.2 What the sibling threads add (by layer)
- **Schema and inheritance (governance 01) [E M, H]:** five core fields plus three more cover authority, scope, status, provenance, supersession; durability can be derived. Candidate refinement: separate enforcement mechanism from enforcement strength (advisory, mandatory-waivable, mandatory-fixed), which makes revisable choices (G3) and exceptions (G5) representable. Whether this is a new dimension is Jon's call. Restrictions compose strictest-wins; defaults nearest-wins; same-scope disagreement on authoritative rules is best an error. Error semantics decide whether a mandatory rule is truly mandatory (Cedar skips an erroring policy; XACML denies).
- **Completeness (governance 01) [E/I]:** only delivery completeness is guaranteeable, and only relative to the scope predicates; wrongly narrow scope is the residual risk. Compliance is bounded by gates, not injection. Enforceable rules can be delivered by denial feedback at zero standing token cost.
- **Promotion and rollback (governance 02) [E L-M]:** database-migration practice (checksummed immutable history, validate, roll forward) and merge queues are close analogues. Invalidating downstream work is unsolved; lean candidate is lazy version-stamp checks plus gate re-verification. First controlled stale-instruction study: agents followed stale commands in 78/80 runs, success unchanged, 0/732 runs edited the instruction, so stale-rule damage is invisible to success metrics and must be detected mechanically.
- **Protection and measurement (governance 03):** path protection necessary, not sufficient; make the amendment path first-class so agents aren't pushed to circumvent; separate metrics for scope recall, delivery recall, compliance, stale leak, promotion error, review burden.
- **Semantic organization and graph (semantic file) [E M-/L]:** code cleanliness changed cost, not capability (pass rate -0.9 pp, input tokens -7.1%, file revisits -33.8%); progressive-disclosure summaries cut cost 30 to 58% on one wiki; no retrieval family dominates and fixed fusion beats routing; graph helps hidden multi-hop dependencies and localization more than editing; adoption and staleness are the risks; the cheapest graph is a tag or index in plain text. Options O1 to O5 range from organization-only to a typed record graph. No evidence yet that organizing harness output speeds later retrieval beyond one wiki study.
- **Orchestration, verification, decision models (orchestration file) [E M/L-M]:** two evidence bases are often conflated: code as the medium for coordination inside a run (good token evidence) vs code as the object a search process rewrites (benchmark gains, weak regression and authority evidence); a fresh-context verifier found more seeded faults than the builder's tests while a different-provider verifier added nothing (one small study); model errors are correlated; conformal prediction offers a formal escalation guarantee but needs exchangeable calibration data.

### 9.3 Disagreements and tensions reconciled
| Item | Reading | Residual |
|---|---|---|
| Does graph retrieval need a graph database? | Governance: scope chains, supersession and requires-closure are deterministic over a small typed graph. Semantic: plain-text tags and parser-built maps deliver most measured gains. Compatible: no database needed on current evidence | Graph database stays a hypothesis (H12) justified only by deep or frequent traversals |
| Can graph edges help compute the mandatory set (map open item)? | Yes if edges are authored and reviewed; inferred or unreviewed edges break determinism (a missing 30% of edges collapsed accuracy in one synthetic study) | Rule: reviewed edges in the mandatory path, inferred edges only in the on-demand tier [H] |
| Independence of verification | Round 1 (14% vs 25%), orchestration file (fresh context beats different model), and round 2 caution (second agent not automatically independent) were read as agreeing that context and authorship independence matter more than model identity. Round 8: the different-model case was a capability-confounded replacement, so this is now a **hypothesis**, not a finding | Untested as stated |
| What semantic organization buys | Cost of correct context, not capability (semantic file) | Effect on harness output stores untested |
| Staleness harm | Invisible to success metrics (governance 02) | Must be detected mechanically; no measured error rate for coding agents |
| Code as orchestration | Only in-run coordination code reduces context cost today (orchestration file); self-rewriting orchestration has weak regression evidence | Agreed direction [A] covers both; evidence differs |

### 9.4 Architecture map status
Map v0.3 has already picked up the confirmed principles and the Q16 clarification; nothing further is stale here. H12 is now a row in the hypotheses table.

### 9.5 Needs-analysis deltas
- L0/L4: add schema candidate "mechanism vs strength" and "amendment path first-class"; promotion needs record classes (not all records get the same gate).
- L1: delivery completeness is the achievable guarantee; scope-predicate lint and mandatory-set diffs are the missing validation.
- L10: options O1 to O5 defined; validation set defined (organized vs unorganized output store, localization-bound vs edit-bound, forced vs optional graph tool, staleness injection).
- L7: evidence favors fresh-context, separately authored verification; test-ownership decision remains Jon's.
- L12/L13: separate in-run orchestration code from self-rewriting orchestration when scoping evidence.
- New open decisions for Jon: strength/mechanism split; record classes and auto-promotion limits; who approves declared requires edges; labelled-stale vs withheld records; eager vs lazy invalidation; who holds waiver/bypass; protected set and amendment path; gating metrics; canonical layer numbering.

## 10. Concord and base-harness findings stitched in (round 5)
Sources: backstock/research/concord-and-base-harness/ (01 Concord deep read, 02 capability vs requirement). Read from source and docs at stated commits; nothing was run against a model. No harness is recommended or ranked.

### 10.1 Harness capabilities against the two root layers
Root layer A = authority-bearing records [A]. Root layer B = enforcement outside the model [A] (this document's L0 and L2).
| Question | opencode 2.5.1 | omp 19.4.11 | Reading |
|---|---|---|---|
| Can a harness block a tool call before it runs? | Yes, only `tool.execute.before` (source-confirmed); other hooks cannot reject | Yes, `tool_call` handler; errors and timeouts fail closed; `session_stop` and `before_subagent_spawn` can also block | Shape of enforcement B exists in both, with different breadth |
| Does a tool-call hook cover shell side effects? | No: block hooks see tool arguments, not what a process does after launch | Same | Both: protected-path rules on edit don't cover a bash redirect. OS-level protection must come from outside the harness (Concord reached the same conclusion) |
| OS sandbox | None found in source | None found; docs say approval is not a sandbox | Same |
| Default permissive or restrictive | Unmatched action asks; a policy layer outranks project config | Default mode is yolo; restricted-folder list is main protected-path primitive | Differ |
| Can a repo or agent loosen its own governance? | Policy precedence stops repo re-enabling what a higher level denied; project plugins auto-load, no trust gate found | Project extensions auto-load, `isProjectTrusted` is always true; operator-level config partly protected | Tamper resistance against an agent that can write project and user config is unverified in both |
| Authority-bearing records / promotion boundary support (A, R8) | No built-in concept; building blocks only (reject hook, permission rules, git) | Closest built-ins: stop gate, plan review events; also optional agent-written memory and skill-minting (off by default) that write durable state without a reviewed-promotion step | One ships none and leaves it to plugins; the other ships agent-writable stores that must be switched off or governed |
| Context by scope (L1) | Nested AGENTS.md on read, instruction entries, context hook | Scoped rules with globs, mid-stream rule injection, context rewrite; whether path rules fire on reads is unverified | Both have usable mechanisms; completeness verification exists in neither |
| Subagent isolation (L3) | Child session gets only the prompt text; project instructions likely still loaded for the child | Child re-binds parent extensions, tools/MCP/skills/memory scoped per agent | Both partial; what leaks is unverified |
| Instrumentation (L8, L11) | Durable typed event stream | JSONL session, OTLP export, edit journaling; bash file changes not journaled | Both strong; bash gap in omp |
| Stability | V1 to V2 API break; npm tags unclear | Daily commits, no stability policy | Both a risk |
| Baseline tokens | Not measured; varies by model and Code Mode | Not measured; larger system prompt template | Unknown; measurement needs a stub-endpoint capture |
Unverified items that gate any harness judgment: U1 baseline tokens, U2/U3 nested-call blocking, U4 subagent inheritance, U5 a harness-enforced promotion gate, U6 tamper resistance, U7 API stability, U8 how deeply Concord assumes opencode identities, U9 how opencode 2.x is distributed.
Concord's existing coupling is to opencode; re-hosting would mean rewriting its adapter. That is a cost fact, not a preference.

**Jon, 2026-12-12 (cmsg_01NLY134FkEfRrBkaroxA9bgFVZdf2Srkwh4nDNLNpMxPs):** "I just dont think concord is a good enough base, it seems too often to make things rigidly workflow-done". Recorded only; nothing here is dropped on its strength. Whether the keep list should be reviewed for workflow rigidity is unanswered.

**Jon, 2026-12-12 (cmsg_01NLY134FkEfRrBkaroxA9bg1RmvoeTc3ue36sPjxSAK8w), minutes later, in reply to the offer of that review:** "code as orchestration, and it needs to be dynamic af". Recorded only. Reading (not his words): orchestration stays in code, but is composed or generated for the situation rather than fixed. The review and the options are a proposal: [../proposals/dynamic-code-orchestration-2026-12-12.md](../proposals/dynamic-code-orchestration-2026-12-12.md).

**Jon, 2026-12-12 (cmsg_01NLY134FkEfRrBkaroxA9bg5Rtn9HvaLBWCkHxPkjYJiA):** "keep in mind that omp.sh is based on pi so we can use pi extensions/plugins and make our own". Recorded only. Evidence (external, not decisions): omp loads Pi extension packages through an import and manifest compatibility layer, except extensions importing `pi-tui`; Pi-only events and APIs added since the fork are not in omp's docs; omp documents authoring, packaging and publishing its own extensions. See [backstock/research/omp-capability-inventory/05](../../backstock/research/omp-capability-inventory/05-pi-extensions-and-building-our-own.md).

### 10.2 Concord: keep and fix lists (inheritance candidates, not decisions)
Concord is an evidence-gated state machine (details in 01). Whether each item is settled inheritance or Concord-specific implementation is Jon's call.
**Keep candidates:** K1 authority by location plus review route with dated approval record; K2 explicit promotion ladder with revision/hash citations and reviewed publication; K3 deterministic enforcement of stable testable rules (CD-0069); K4 plain statements of what each enforcement does not cover; K5 per-call authority recomputed from policy and scope; K6 derive facts at the owning boundary rather than asking the agent to transcribe them; K7 bounded boot context with digest references and stale-reference refusal, summaries carrying no authority; K8 a short closed list of human-reserved decision classes; K9 expected-version optimistic concurrency and transactional completion; K10 scenario/state-asserting evaluation.
**Fix candidates:** F1 fixed required step sequence (conflicts with no universal sequence [A]); F2 evidence as an agent-written claim (independent verification needs a producer that isn't the claimant; Concord names this as an unowned gap; its README overstates the completion gate); F3 no history or event capture (replay and diagnosis need provenance); F4 five dimensions not first-class typed fields; F5 instruction and prompt weight unmeasured; F6 file-level protection depends on host limits; F7 model routing out of scope (whether TurboGoost owns routing is open).
Mapping to needs analysis: K1/K2/K3/K5/K8 reinforce L0, L2, L4; K7 reinforces L1 and L3; K9 relevant to L12; K10 to L8; F2 and F3 directly add to L7 and L11 gaps; F1 to L12.

### 10.3 Harness consequences for the root layers (no recommendation)
- Enforcement B can be built on tool-argument hooks in either harness, but file-level protection against process behavior needs something outside both; candidates already named: host repo rules/CODEOWNERS, CI, OS permissions.
- Records A and the promotion gate are not supplied by either harness; they sit in TurboGoost whichever base is used. The harness choice therefore mainly affects delivery (L1, L3), enforcement coverage (L2) and cost (baseline tokens, unmeasured).
- Because both auto-load project extension code without a trust gate, any rule that lives only in project-level plugin code is editable by an agent with project write access; protected rules need to sit at a level the agent cannot write.

### 10.4 Consolidated open decisions for Jon (theory only)
Identity and principles: Q19 numbering and content. Q16 acceptance of graph databasing as a hypothesis only (H12) and which artifacts count as "output" for semantic organization and what "optimal" means.
Records and governance: whether enforcement mechanism and strength are separated (advisory, mandatory-waivable, mandatory-fixed); durability stored or derived; record classes and auto-promotion limits; promotion points and approvers; who approves declared dependency links; labelled-stale vs withheld records; eager vs lazy invalidation; waiver and bypass holders; protected set and amendment path; waivable harness policy.
Verification and orchestration: test and acceptance ownership; evidence-use rule; isolation vs shared writers (H11); whether to run the H01 experiment; scope and priority of cross-task self-improvement.
Platform: base harness (Q22) judged against requirements R1 to R10; which Concord items K1 to K10 are settled inheritance; fixed step sequence replacement (F1); who owns model routing; decision model preference (Q18); canonical layer numbering; whether his own repos are the test bed; end-of-work report format.
Evidence still owed before any of these can be decided well: baseline token measurement (U1 to U9), seeded mandatory-constraint recall eval, graph-vs-simpler-structure comparison, organized-vs-unorganized output store test, matched orchestration comparison.

## 11. Candidate designs for the six no-answer gaps (round 6)
Files: backstock/research/gap-designs/G1 to G6. These are first-principles and adjacent-field options, mostly [INFERENCE] and [HYPOTHESIS]; no source tests any of them on LLM coding agents. Designs layer rather than compete unless noted. Nothing is decided. The shared fetch quota ran out repeatedly, so adjacent-field sources are mostly summaries or background recall labelled as such.

| Gap | Candidate designs (options, unranked) | Cheapest discriminating experiment | Key finding |
|---|---|---|---|
| G1 Authority-aware conflict resolution | D1 standing gate plus lexicographic priority with no timestamp, error on ties; D2 argumentation-style typed challenges with owner standing as preference; D3 binding base plus overlay of proposals/challenges carrying support pointers; D4 named combining policy per subject key, fail closed; D5 detect and halt, winner only via explicit supersession edge | Seeded conflicts across five cases (authority gap, scope layering, temporal, peer, evidence vs rule), baselines last-writer-wins and recency | Adjacent fields all use a pipeline: filter by standing, detect, compare on explicit priority, escalate when silent; recency only as last tie-breaker. An evidence-backed challenge to a rule is routed, not resolved by the agent. Depends on G1/Q08 (is policy its own owner class) |
| G2 Verifying mandatory delivery and compliance | D1 wire-level delivery manifest with set-equality assertion; D2 scope-predicate lint, mutation scoring vs gold task panel, mandatory-set diff; D3 compliance split into gate-checked, trace-checked and judgment-only rules; D4 bidirectional rule traceability matrix; D5 seeded canary rules | Seeded faults and violations vs no-rules, oracle-delivery, placebo-length and prose-file baselines; McNemar, mixed models, rule-of-three bounds | Structural coverage alone is weak for policy tests (XACML mutation study: mutant-kill 51.8% falling to 42.1% in reduced sets). D1 needs a pre-call hook on the serialized prompt, which depends on the base harness (Q22); otherwise it is an audit after the fact |
| G3 Organizing output for retrieval | D1 organization only; D2 summaries and index files; D3 typed metadata; D4 derived structural map; D5 typed record graph | Matched variants with identical content (unorganized, then each increment), fresh-agent tasks (lookup, multi-hop, edit-bound, vocabulary-shift), accepted outcome per total token | Adjacent-field evidence is thin and human-based: full-word identifiers about 19% faster than abbreviations; two developers pick the same name only about 7% of the time (vocabulary mismatch risk). No agent effect size exists, so pilot first |
| G4 Promoting experiments | A findings-not-code; B provenance-labelled artifact promotion; C stage-gate ladder; D preregistered experiment with sequential stopping; E canary/flag-lifecycle exposure; plus 7 mechanical leakage controls (branch namespace, path quarantine, harness-set provenance trailers, content-hash matching, expiry, fresh-context implementation, non-authoritative retrieval marking) | Seeded bad prototypes in 6 classes, with an attack arm; measure leakage, false promotion, false rejection, review burden, cost | No agent-specific evidence on promotion criteria or leakage. Questions for Jon: copy-allowed or not, one-way class list, approvers, exploration cap |
| G5 Approval chains and decision rights | D1 closed human-reserved list; D2 risk-tiered approvals; D3 scope-bound attenuating capability tokens; D4 independent-reviewer quorum; D5 observable-event triggers with stop-the-line | Seeded decisions of varied class and risk, measuring rubber-stamping, circumvention, burden | Circumvention comes from the proposer controlling classification (splitting, relabelling, persuasive rationale). Quorum overstates independence (correlated errors). Attenuation limits scope, not whether to accept. DORA: heavyweight approval boards hurt delivery; peer review plus automation preferred. Recording the approval costs no model tokens |
| G6 Matched orchestration comparison | Arms: A0 fixed, A1 bounded typed edit (at most K operations), A2 regenerated program, A1r random-edit placebo; pilot (12 to 16 tasks), mid, full designs | Seeded-discovery micro-test: 8 to 10 tasks, 3 arms, 1 model, 3 runs each, about 90 runs; can refute or support the H01 constraint-loss failure mode but cannot show benefit | Stratify by dependency topology and baseline solvability; cost of all attempts including zero-acceptance; paired mixed-effects statistics; power figures are rough inference |

### 11.1 Cross-gap observations
- **Recurring pattern:** every gap's most economical design records a decision or delivery as a typed, version-stamped record at the harness level, which costs no model tokens, and reserves model judgment and human attention for cases the records cannot decide. This is consistent with the layered view in section 1.
- **Shared dependency on base-harness capabilities:** G2-D1 (pre-call prompt hook), G5-D3 (capability tokens) and G4 leakage controls (path quarantine) all need hooks the candidate harnesses provide only partly (section 10).
- **Shared open decision on Q08/G1:** whether established policy is its own owner class changes the ranking in G1 and the tier structure in G5.
- **Shared risk:** classification by the proposer (G5) is the same weakness as agent-written evidence (Concord F2) and model-selected constraints (H07).

### 11.2 New decisions for Jon (theory only)
Whether policy is its own owner class (G1/Q08); who owns gold labels for rule-delivery testing and may waive a surviving mutant; whether canary rules may be disclosed in the end-of-work report; copy-allowed vs findings-only promotion of exploratory code; one-way class list and exploration cap; whether an agent may approve another agent's Plan change and under what independence; tier thresholds; unavailable-approver behavior (wait, park, default-deny); who may waive or stop a change.

### 11.3 Still owed
Full-text reads of: legal-canon and deontic-logic sources, SMT policy analysis papers, Cooper stage-gate, preregistration and sequential-testing sources, METR full report, SWE-bench-variant papers, STORM/CAID variance appendices, plus those listed in section 7. The shared fetch budget was exhausted this round.

## 12. Proposals and folder-driven responsibility (round 7)
Sources: core/proposals/proposals-for-jon-2026-12-11.md (all items were PROPOSALS when written; approved 2026-12-11, see principles section 9) and backstock/research/folder-vs-agent-responsibility/folder-vs-agent-responsibility.md.
- **Favored directions (Jon responded positively; since approved with P1 to P10, 2026-12-11):** a rule-strength field separate from enforcement mechanism (advisory, mandatory-waivable, mandatory-fixed); versioned records (version stamp, owner, status, supersedes; lazy stale detection by comparing stamps).
- **Proposals P1 to P10 (approved by Jon 2026-12-11; principles section 9):** closed human-reserved list classified from observable facts, not by the proposer (P1); agent approval of another agent's plan change only when independent in context and authorship and backed by deterministic gates, never for reserved items or waivers (P2); park-don't-guess when Jon is unavailable, deny irreversible by default (P3); owner waives, anyone with standing may stop, only the owner resumes (P4); promote findings, not code, with a provenance-labelled copy route (P5); policy is a record with an owner and enforcement mechanism, not a fourth owner class (P6); plus items for promotion stages, durability derived, stale records withheld, lazy invalidation, reviewed dependency links, protected set with a first-class amendment path, independent acceptance authorship (P8).
- **Folder vs agent responsibility [E M for practice, I for fit]:** folder-scoped delivery of instructions is well established (AGENTS.md closest-file-wins, nested CLAUDE.md and path-scoped rules, Copilot `applyTo`, omp globs, opencode nested AGENTS.md); folder-granted tools and MCP are barely practised and carry privilege-escalation risk (repo skills can grant themselves broad tool access in current harnesses). A folder fits the agreed model as a *value of scope and a home for records*, not a new dimension and not an authority. It strains on authority and change control, cross-cutting work, shell-mediated access (path triggers don't see scripts), lazy rules lost after compaction, and silent truncation of over-limit nested files. Proposed hybrid: folders hold path-predicated records and may only *request* tools; roles set authority and capability ceilings in a location the agent cannot write; the task declares its working set; the harness computes the mandatory set and checks edits against it; prohibitions are enforced outside the harness. Fallback: folders for delivery only plus role ceilings. Experiment: 3-area repo, 8 rules, 12 seeded tasks, 4 arms (about 144 runs) including a self-escalation probe.
- **Architecture-map note (for its owner):** folder scope should appear as a scope-predicate in L3/L4 and the role ceiling in X1; (the confirmed principles and Q16 clarification are already in map v0.3).

## 13. Consolidated recommended picture (proposal v0.1; approved as working skeleton, principles section 10)
See [core/proposals/recommended-design-proposal-v0.1.md](../proposals/recommended-design-proposal-v0.1.md): sixteen design pieces (versioned records, rule strength, scope predicates, delivery manifest, enforcement outside the model, fresh-context builds, reserved decisions, independent verification, promotion ladder, conflict pipeline, semantic organization, on-demand discovery, layered decision model, orchestration guardrails, instrumentation and decision report, authority outside the agent's write reach), with evidence, token cost and what is unvalidated, plus a cheapest-first validation order. All PROPOSAL, awaiting Jon. Jon's lean toward omp.sh is a preference only and is assessed there against the two root layers without recommending a harness.

## 14. Approval status (2026-12-11)
Jon replied "Approve all" to proposals P1 to P10; they are recorded as agreements in principles-and-decisions.md section 9 (reserved list, agent approval conditions, park-don't-guess, waive/stop asymmetry, findings-not-code, policy as record not owner class, rule strength and versioned records, promotion stages and related items, folder as scope predicate with role ceilings). Not approved: the consolidated design v0.1 as a whole, any base harness (omp.sh is a lean only), Q19, and which agent output counts for semantic organization. Sections above that call these items proposals reflect the state before approval.

### 14.1 Base harness status
Jon: omp.sh is the working assumption but not a commitment until implementation has to be figured out. Consequence for the design: pieces D4, D5, D16 should be specified by requirement (pre-call prompt hook, fail-closed blocking, protected authority outside agent write reach) so they can be met by omp.sh or another base; omp-specific features (agent-writable memory, skill-minting, extension auto-loading) stay uncoupled or off. The recommended design v0.1 needs no change.

### 14.2 Second approval batch (principles section 10)
Approved: sixteen-piece design as working skeleton; parallel-agents and merging proposal; Concord ranking as written (recommended parts kept, five not-recommended items not adopted); validation experiments may run on Jon's repositories. Answered later: semantic organization applies by meaning plus a long-term vs back-stock tier (Jon, principles section 10); new open Q23 on how the tier line is drawn. Open: Q19; final base harness.

### 14.4 Later the same day (principles section 12)
Jon: take elements from Concord and Charcoal and their research, not necessarily their practice (so "Concord parts kept" in 14.2 and the Charcoal carry-overs in section 16 are sources of ideas and evidence); ask him one question at a time but batch for the agent through a question/ask tool (grill-me); no limit on early questions, to close as many gaps as possible before implementation; vector analysis to map answers and find gaps is a strong inclination, possibly a separate tool (research running); the system can ship in pieces that work together. Proposed cut: architecture document section 10b.

### 14.3 Jon's statements of 2026-12-11 (principles section 11)
Agreed: minimum context load is the leading measure of success, and context load means the size of what a model sees at once, not total tokens; omp.sh is the working assumption (Q22 stays formally open); the Intent Contract is important; who decides depends on who owns the domain; the agent must elicit as much as possible from Jon about user-owned domains up front, extensively, and Jon pointed to Sharper-Flow/Charcoal (findings pending, not yet read here). Consequences, all proposals: the architecture document v0.3 adds ownership records, elicited clauses and a coverage report, an ownership-first answer to reserved class 7, an elicitor pattern that keeps answers in records and out of standing context, and join J24 as the Charcoal hook. See [architecture-components-and-flows.md](architecture-components-and-flows.md), [../proposals/reserved-class-7-contract-silent-decisions.md](../proposals/reserved-class-7-contract-silent-decisions.md) (v2) and N8 to N11 in [../proposals/architecture-additions-proposals-2026-12-11.md](../proposals/architecture-additions-proposals-2026-12-11.md).

## 15. Next round (proposed)
Full-text reads still owed: AGENTS.md study, CaMeL, Fowler ADR, tail of Scaling Agent Systems, GovMem and memory-poisoning papers, ImpossibleBench; verify `InstructionsLoaded` hook; harness-candidate hook semantics from source; read remaining Concord decision records; design a small seeded mandatory-constraint recall eval (theoretical spec only).

## 16. Round 8 gap closure and Charcoal (proposals, none approved)
Folded in 2026-12-11. Charcoal intent-elicitation findings (`backstock/research/charcoal-intent-elicitation/`, proposal [../proposals/intent-contract-elicitation-proposal-2026-12-11.md](../proposals/intent-contract-elicitation-proposal-2026-12-11.md)): draft-first elicitation, a user-domain catalogue with mandatory dispositions, dependency-first ordering, sufficiency conditions, decision-rights entries per domain; Charcoal's own loop is a synthesis, not a validated protocol. Gap closure (`backstock/research/gap-closure-round8/`, proposal [../proposals/research-gap-proposals-2026-12-11.md](../proposals/research-gap-proposals-2026-12-11.md)): clause-level invalidation, amendments in flight, conflict detection at the promotion gate, poisoning defence by origin taint and quarantine, termination outcomes and owners, result synthesis, verifier return path, isolation as the host's job, and the tier line as retention and load fields. Corrections to earlier evidence: CAID gains, fresh-context versus different-model verifier (now a hypothesis), rule-count decay, four versus eight agents, METR. Mapping to joins: [architecture-components-and-flows.md](architecture-components-and-flows.md) section 10a. Read-depth caveat: external fetches were small-model summaries.

## 17. Updates of 2026-12-12 (proposals unless tagged)
- **Agreed since section 16** (principles §13, §1): semantic organization as the second principle (D-01); builders see the clause and confirmed examples only (D-86); agents on Jon's machine, hooks only (D-14); only Jon starts work (D-72); no pilot yet (D-18); host enforces branch protection (D-75); gate and hidden tests as a scripted CI step on his machine before a local merge (D-97); "Simple and fast is best" (D-99); naming, grouping and hierarchy are "EVERYTHING" and a graphify-like tool for agents; Concord "not a good enough base"; "code as orchestration, and it needs to be dynamic af".
- **Proposals:** hooks-only gate account; simplicity lens (plan Part 4a); structure as information; naming, placement and code map; code map build, wrap or adopt; dynamic code orchestration. Orchestration is **under revision**.
- **Decisions:** `../open-questions/decisions-for-jon.md` sorts every item as answered, open (his), parked by "No pilot yet", or moot.

## 18. Updates of 2026-12-13 (building on omp; agreements and proposals kept apart)
**Agreed, in Jon's words (principles §11, §13):**
- "omp.sh is based on pi so we can use pi extensions/plugins and make our own" (a statement of what the base makes possible; omp stays an assumed, uncommitted base).
- Outside providers are fine ("pretty open", Voyage AI embeddings named); telemetry off where possible and not needed. Which services is engineering, reported (D-117, answered in substance).
- The "smallest complete change" rule is what he meant by "Simple and fast is best", and it is **advisory** (delivered by scope, not always on).
- Orchestration route work: "We should extend Eval if possible otherwise add or create pi package" (D-131).
- His repositories have web front ends "at times but not always"; the UI is usually a separate repository.
- Whether TurboGoost is the only writer of the system prompt: "Idk yet. We need to keep the size small as possible" (undecided, D-129).

**Proposals / evidence (none approved):**
- `needs-inventory.md` (v0.1): 192 needs in 17 areas, base checklist B1 to B16, 14 uncovered needs. D-128 asks whether it is the checklist he wants.
- `backstock/research/omp-capability-inventory/` (omp 19.5.1) **[E]**: eleven of B1 to B16 stated by omp's docs, three partly, one not stated (a stable API: omp had 282 releases in six months with no deprecation policy), B16 has no documented figure; hooks see arguments, not shell effects; Windows is supported through prebuilt natives and omp's own bash engine; defaults lean open (approval mode yolo, project inputs trusted, no OS sandbox).
- `core/proposals/code-map-on-omp-2026-12-12.md` [P]: omp already supplies a language server and search; options P1 to P5, lean P2 (name-level map from us, language server for exact answers); no technology selected.
- `backstock/research/pi-package-audit/` **[E, recommendations]**: none of twelve packages fits as shipped; half did not load on omp; stacked, the loadable ones add about 60% to omp's starting load; ideas worth building: a harness-called code map, a tool-result compactor, a route library on eval, a lean-change rule record.
- Open for Jon: D-128; the rest is engineering (D-129, D-130, D-134). D-115 ("Assume linux and no") and D-133 ("not usually but it shouldnt matter") were answered 2026-12-14 (decisions-for-jon.md, Answered).

## 19. Context quality research of 2026-12-13 (external evidence and inference; nothing agreed)
Sources: CAFE(S), ACM Queue 2026 (Jon: "very important"), and Breunig's "State of Context Engineering" talk with its HN thread. Files: `backstock/research/context-quality-and-context-engineering/` (01, 02; implications and options in 03).
- **A definition of "correct" context [E H as a taxonomy, I for fit]:** CAFE(S) judges the assembled context by clarity, actionability, fidelity, efficiency (signal-to-noise, not fewest tokens) and security. TurboGoost measures size (D-08) but has no stated meaning for "correct" in "cost of correct context". Whether to adopt one is Jon's call (03 §5 Q1).
- **Same seam [I]:** CAFE(S) covers Intent → Context, which is the Intent Contract → brief step (skeleton D6). Most properties are already met by construction; possible gaps: no explicit "done when" or "why" line in the brief, and no periodic review for fidelity beyond version stamps (03 §2).
- **Placement is quality [E M]:** the same instruction is noise in an always-loaded root file and good beside the code it describes. Supports Jon's naming note (§13), load classes (D-28) and D-102. Meta's short, opt-in "compass" files (~1k tokens, pointers, revalidated) reconcile with naming research F3: pointers on demand help, always-loaded prose does not [E L, six tasks].
- **Resets inside a task [E L to M, cited not read]:** context inertia in long runs is relieved by clearing the context and keeping the environment. TurboGoost's crash-recovery resume brief is the same mechanism; options R0 to R3 in 03 §3, thresholds are pilot parameters.
- **Assembly into code [E, practitioner]:** Breunig frames the whole field as moving context assembly from model calls into deterministic code, which restates the north star and "code as orchestration".
- **Cautions [E]:** overspecification and rigid templates are named failures (fits Jon's Concord critique); prompt repetition signals fighting the model's training (bears on D-129 and D-36); pruning a middle turn breaks the prompt cache (supports fresh contexts over in-place pruning, §7); self-written skills drift over months (supports the cautious self-improvement line and suggests a retirement path for durable records).
- **Ways to use CAFE(S), none chosen:** C0 vocabulary, C1 model-free brief checks, C2 divergence readers for clarity, C3 promotion review scaled by reuse, C4 smell tags in reports (03 §4).

