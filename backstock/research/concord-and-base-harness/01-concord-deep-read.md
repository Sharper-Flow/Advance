# 01. Concord deep read: what it does, what works, what conflicts, what a replacement must keep or fix

Date: 2026-12-11. Labels: **[AGREED]** = core/agreements/principles-and-decisions.md; **[EXTERNAL]** = read in the Concord repo; **[INFERENCE]** = my reading, flagged; **[UNVERIFIED]** = not read or not run. No recommendation is made about any harness or about redesigning Concord (none is authorized per principles section 1).

## 0. Access and reading depth

The repo `github.com/Sharper-Flow/concord` is **public and reachable** (anonymous shallow clone, 2026-12-11; MIT; no access is needed). The clone is depth 1, so commit history was not inspected. Everything below is from the checked-out tree at HEAD as of 2026-12-11.

What I read in full or substantially: README.md; AGENTS.md; `.concord/docs/workflows.md` (first ~150 lines); `contracts/workflow-step-templates.v1.json` (parsed); `contracts/agent-primary-profiles.v1.json` (parsed); `workflow-engine-contract.md` sections 2, 6, 7; decision records CD-0016, 0026, 0058, 0069, 0071, 0072, 0080 (first half), 0091, 0106, 0243 (D1-D3), 0252; specs TS2 (tool-surface budget), TS9 (measurement) and PM9 (process exhaust); `priorities.md` lines 36-56; the opencode adapter (`concord-plugin.ts`, `agent-switch-hook.ts`) and the adapter README permission section.

Not read: about 100 of 113 decision records, most of the 27 specs, the Go core (781 Go files, about 5.9 MB; I did not trace code paths), the 24 skills, most role prompts. Claims about mechanisms outside the files above are **[UNVERIFIED]**. Nothing was executed.

Scale, for context **[EXTERNAL]**: 113 decision records, 27 specs, 24 skills, 11 agent roles and helpers, 7 always-visible tools. Role and instruction markdown totals about 12,200 words (roles 7,955 + instructions 4,243 by `wc -w`).

## 1. What Concord is and how it works

**One-sentence model** [EXTERNAL]: a local, SQLite-backed, evidence-gated workflow state machine with a thin TypeScript adapter into OpenCode. The Go core owns durable state and transition checks. OpenCode owns agents, delegation (native Task tool), models and tool permissions. Linear owns planning. Git owns law and lessons.

**Four workflow types, closed set** [EXTERNAL, `contracts/workflow-step-templates.v1.json`]. The agent picks one after an intake triage (14 triage checks, 4 outcomes: proceed, already_handled, decline, split_or_merge). Template steps:

| Type | Steps (in order) | Reviewed steps |
|---|---|---|
| change | clarify, plan, implement, review | implement, review |
| fix | diagnose, clarify, plan, implement, review | implement, review |
| research | clarify, frame, investigate, conclude | conclude |
| removal | clarify, list, implement, review | implement, review |

Each step binds a skill, an optional helper agent, a status label, and a closed list of admitted actions (e.g. `record_plan`, `complete_step`, `approve_contract`, `start_execution`, `bind_evidence`, `record_delivery`, `complete`).

**Per-item plan** [EXTERNAL, workflow-engine-contract section 2.2-2.3]. The template's steps are *copied* into a JSON plan stored on the item's row (max 64 steps). The agent may insert optional steps between required ones (an inserted step must be reviewed and is admitted under section 12). One check function runs on every plan write and refuses: schema violations, cycles, removal of a required step, edge changes, completing a step before its predecessors, or altering a completed step. A type switch never removes steps.

**Completion** [EXTERNAL, section 7]. `complete` runs in one SQLite transaction. It requires every plan step completed, the expected version, the recorded premise confirmation and (change/fix/removal) a recorded delivery assertion. **Correction to the README and to the round-2-B first pass:** the README says Concord "refuses completion until required review and verification evidence are recorded". The spec text says the completion gate "does not recheck evidence bindings, scope or mandate satisfaction, verification obligations, criterion proof, verdict health or association, current Review, staleness rules, or evidence-to-candidate commit drift." Review and verification keep their own admission requirements at the step level, so the claim holds only transitively: a reviewed step cannot be completed without a recorded reviewer, result, commit and link. The gate is on *records existing*, and the records are agent-written claims ("a verification report is a claim, not attestation that a test ran"). [INFERENCE] The gate verifies process shape, not truth of the evidence.

**Roles** [EXTERNAL]: User Operator; `Concord` (self-sufficient primary agent that owns an item end to end); optional `Concord-RTE` (sequencing across concurrent work) and `Concord-Planner` (backlog, edits only under `.planning/`); helpers research, design, implement, verify, review, explore, lookup, advisor. CD-0243 says a spawned review subagent counts as independent review. CD-0256 lets step helpers start allowlisted helpers.

**Tool surface** [EXTERNAL, TS2]: at most 8 always-visible tools (currently 7), a static surface, no discovery meta-tool. The manifest `contracts/agent-tool-surface.v1.json` is 21 KB of JSON (about 5k tokens if sent verbatim; the model-visible rendering differs and was **not measured**). Output bounded at 50 KiB per call. TS2 explicitly requires recording tokens/bytes per tool but "sets no absolute token number"; I found no recorded measurement.

**Law, knowledge and promotion** [EXTERNAL]:
- *Law by location* (`law-folder-authority`): a file is law only if it sits under `.concord/law/` on the default branch. AGENTS.md is "host instruction, not law".
- *Knowledge ladder* (CD-0106): observation (unproven; the store is retired and records nothing new) then `lesson` (proven, product-scoped; a markdown file published by a reviewed pull request, CD-0026) then `decision` or `spec` (accepted law; reviewed pull request into `.concord/law/`). Graduation cites the lesson by path, commit and SHA-256. No runtime event is recorded for a graduation.
- *Operator approval classes* (CD-0243 D2): six classes the human owns (product direction, UI/UX, production data, security, increased spending, legal). Everything else is agent-owned, and agents "do not stop to ask for discretionary approval".
- *Maturity promotion ladder* (CD-0091): product maturity (prototype, alpha, beta, production) rises only by citing evidence that meets a stated per-rung bar; "a field set without that evidence is drift".
- *Durable tier is enforced, not advised* (CD-0069): a repository check (`check-durable-tier.py`) in CI. Motivated by an observed failure: a controlled trial where the same rules held in prose led to 49.9 MB of JSON state blobs committed to consuming repositories' git history, "effectively permanent" to remediate. This is the project's own evidence that a prose-only rule drifted, and it matches the [AGREED] direction that stable testable rules migrate to deterministic enforcement.

**Authority and enforcement** [EXTERNAL]:
- CD-0071 states the boundary precisely: the authority system defends against authority asserted in *the model's tool arguments*, not against the agent's *process*. A process that can run the binary can write the database (SQLite file is 0600, same UID, no container/socket/daemon). The authority tables have no integrity triggers. CD-0080 replaces the signed grant token with per-call capability scoping: client policy intersected with git-resolved Product/Project scope on each invocation.
- CD-0072: trunk file-write protection is **deliberately unguarded**: "Concord supplies no filesystem sandbox"; protection is host-owned. The grant-level refusal of a mutating grant on the main checkout remains.
- Role permissions are generated OpenCode agent permission rules. Shell rules match command text and the adapter README says they "are not a sandbox"; the planner's `ask` default "is the human gate". The primary `Concord` agent has `edit`, `write`, `patch`, `bash` and `task` allowed except `sudo *` and `rm -rf / *`.
- Model routing: CD-0058 says Concord does **no** model routing and records no model attestation; the host selects models.

**Context** [EXTERNAL]:
- CD-0016 (2026-08-11): "Agents obtain current work state through explicit Concord reads. Concord injects no automatic per-turn context." Summaries are advisory and lossy, allowed only after a completed durable unit, and "cannot carry authority, approval, law, workflow position, or evidence claims".
- CD-0252 supplies boot-time context for explicitly selected work: a bounded (65,536 byte), versioned `session_boot_packet` containing the resume plan and handoff frontier at one store revision. If it does not fit, deterministic references with digest and byte length replace the content; references carry no authority and go stale on source drift.
- `priorities.md` (the constitution) still states that Concord "must supply the current work context, required files, and approved bounded job when an agent starts or resumes work **and when that context changes**. The agent needs no separate call." **Status of the first-pass inconsistency:** it is partly reconciled (CD-0252 delivers start/resume injection) but the "when that context changes" clause and CD-0016's "no automatic per-turn context" still differ in wording. [UNVERIFIED] whether any record amends the constitution text.
- The only live hook is a `context` hook that appends an "ACTIVE AGENT CHANGED" notice. The adapter registers tools via `tool.transform` and the one hook; it uses nothing else in the host.

**Instrumentation and provenance** [EXTERNAL]: PM9 says Concord keeps **no** process-exhaust store, audit receipt, hash or deletion attestation. CD-0242 D2: "current state and finite snapshots, not history"; no event log, fold or replay. Raw subagent reports, tool logs and retry traces remain producer-owned outside Concord. Concord derives HEAD, base, CI results, versions itself ("zero extra bookkeeping calls"). Evidence is "captured by its producer and bound to its subject" (CD-0242 D8).

**Learning** [EXTERNAL]: lessons and reflections publish through reviewed PRs (CD-0026); `concord-retrospective` and `concord-self-repair` skills exist (**[UNVERIFIED]** content). CD-0106 removed the external `episode` memory (it held 7 rows, all imported, none used).

**Self-measurement already in the repo** [EXTERNAL]: TS9 and the scenario corpus (23 scenarios for the tool surface) assert authoritative state or effects rather than response wording, with negative probes. CD-0065 requires the conformance corpus to run "what production runs". No external effectiveness data exists (single-maintainer repo) and I did not look for any.

## 2. What works (evidence-backed)

Each item is a design choice with a stated rationale in the repo. "Works" here means "has a clear mechanism and a record of why", not "independently shown to improve outcomes" (no such data was found).

1. **Law by location plus reviewed-PR promotion.** Authority comes from where a file sits and how it got there (default branch, reviewed PR, required checks), not from an agent's say-so. This is one of the cleanest realisations of "retrieved material is evidence, not authority because it was found" [AGREED section 6].
2. **A promotion ladder with named rungs and a citation rule** (observation, lesson, decision/spec; graduation cites path, commit, SHA-256). Directly relevant to the current focus on promotion boundaries. CD-0106's evidence for dropping `episode` (7 rows, never used) is a cautionary data point about building memory stores before demand.
3. **Enforce, don't advise** (CD-0069), backed by an observed failure.
4. **Honest enforcement boundary** (CD-0071, CD-0072, adapter README): the repo says exactly what each mechanism does *not* defend against. This is a model of the "established constraints" domain with explicit limits.
5. **Capability scoping per call** (CD-0080): authority is recomputed from policy intersected with resolved scope on every call, so scope cannot drift from a snapshot.
6. **Derive, don't ask** ("zero extra bookkeeping calls"; HEAD, CI, versions derived at the owning boundary). Aligns with "instrumentation over narration" [AGREED section 3].
7. **Bounded, digest-referenced boot context** (CD-0252) with explicit stale-reference refusal. A concrete pattern for deterministic, bounded start-of-work injection.
8. **Summaries never carry authority** (CD-0016).
9. **Operator-reserved decision classes** (CD-0243) as a short closed list rather than a general approval gate. A concrete, small example of "human judgment" scoped narrowly, with agent self-approval elsewhere.
10. **Structural plan checks on every plan write** (cycles, removal of required steps, completion order) in one function under expected-version concurrency.
11. **Scenario-based, state-asserting evaluation** of the agent tool surface, including negative probes.

## 3. Where Concord conflicts with, or differs from, our agreed principles

Comparison only. No redesign is proposed; whether a point is a defect or a deliberate difference is Jon's call.

| # | TurboGoost agreement | Concord as read | Strength of evidence |
|---|---|---|---|
| C1 | No universal production sequence; discovery and engineering interact; adaptive replanning [AGREED section 1, 3] | Four fixed workflow types with a fixed ordered list of required steps. The agent can insert extra steps, switch type, and extend the plan, but cannot drop a required step (checked by the plan-write function). Required steps include Clarify/Plan before Implement for change. [INFERENCE] The tension is real at the level of *required* sequence, but the engine tolerates insertion and type switching, so it is one of degree, not absolute. | High on the facts (template and section 2.3); the "degree" judgment is mine |
| C2 | Independent verification, not self-attestation [AGREED section 3] | Concord records reviewer, result, commit and link as an agent-written claim; it does not run tests or verify reviewer identity ("the coordinator owns the independence claim"). Completion does not recheck evidence (section 7). It gates on records, not on independently established truth. | High (README, spec section 7) |
| C3 | Instrumentation over narration; capture diffs, tool results, provenance automatically [AGREED section 3] | Derives Git/CI facts automatically, but keeps **no history or event log by design** (CD-0242 D2, PM9). Raw tool/subagent output is left to the producer. Replay, diagnosis and cross-task evaluation (concern 13 in section 8) would need an external capture layer. | High |
| C4 | Five dimensions modelled independently (authority, durability, enforcement, scope, change control) [AGREED section 4] | Law files carry `authority.tier` (observed values: "derived") and a home domain; decisions have status/date/approval fields. I did not find the five dimensions as separate typed fields on one record. Enforcement per rule lives elsewhere (CI checks, host config, text conventions). | Medium (front matter of about 6 files only) |
| C5 | Just-in-time ephemeral context; harness manages what the agent needs to know [AGREED section 7] | Boot-time packet (CD-0252) plus explicit reads, no per-turn injection (CD-0016). The agent fetches state through tool calls (`concord_work_trace.resume` etc.). The role prompt is about 1,900 words and instruction files about 4,200 words, against the repo's own goal D that loaded instruction text should shrink. | High on the facts; the "conflict" depends on how strictly JIT is read |
| C6 | Agents may question rules with evidence but must not silently override [AGREED section 4] | AGENTS.md says to surface conflicts with accepted decisions. CD-0243 D3 lets a Concord agent retire or delete Concord's *own* laws and tests within assigned work without per-deletion operator approval, recording why. This is a stated, bounded exception for Concord's own repository; whether TurboGoost wants an analogue is open. | High (CD-0243 D3) |
| C7 | Code as orchestration; self-evolving orchestration [AGREED section 1, direction only] | Templates change "only through the law route" (reviewed PR). A copied plan never changes when a template changes. Orchestration is a state machine over declared templates and does not rewrite itself. | High |
| C8 | Enforcement independent of model compliance [section 8 concern 14] | Boundary is the tool-argument stream, not the process (CD-0071). Trunk write protection explicitly out (CD-0072). Shell rules are command-text, not a sandbox. Law-folder protection relies on branch protection and review outside Concord. | High |
| C9 | Model/harness/cost interaction [section 8 concern 06] | No routing, no model attestation (CD-0058). | High |
| C10 | Minimal context and token cost [project focus] | Not measured. TS2 requires recording tool-schema tokens but "sets no absolute token number" and no measurement was found. | Medium-high |

**Two further observations that are not conflicts** [INFERENCE]:
- Concord's README and its own spec disagree on what the completion gate checks (section 1 above). A replacement that copies the README's claim would inherit an overstatement.
- Concord has substantial *self-referential governance load*: 113 decision records and law about its own mechanisms, plus checks that guard the law (`check-agent-contracts`, `check-json`, `check-durable-tier`). That is evidence of the discipline and also of the cost of it; it bears on "without overengineering" [project focus]. I did not measure the cost.

## 4. What the replacement must keep, and what it must fix

Framed as requirements derived from **[AGREED]** text plus Concord evidence. "Must keep" means the mechanism satisfies an agreement and has repo evidence; it does not mean copy the implementation.

**Keep (mechanism satisfies an agreement)**
- K1. Authority by *location plus review route*, with a dated record of who approved what (law folder + PR). [section 5, 6]
- K2. An explicit promotion ladder with citations by revision and hash, and agent-writable candidate rungs with reviewed publication. [section 6; current focus]
- K3. Deterministic enforcement of stable testable rules, with the failure case (CD-0069) as justification. [section 4]
- K4. Plain statements of what each enforcement does *not* cover. [section 8, concern 14]
- K5. Per-call authority recomputed from policy and resolved scope. [section 8, concern 14]
- K6. Derive facts at their owning boundary instead of asking the agent to transcribe them. [section 3]
- K7. Bounded boot context with digest references and stale-reference refusal, and summaries that carry no authority. [section 7]
- K8. A short closed list of human-reserved decision classes. [section 4]
- K9. Expected-version optimistic concurrency and transactional completion. [section 8, concern 11]
- K10. Scenario/state-asserting evaluation. [section 8, concern 13]

**Fix or revisit (gap against an agreement; not a verdict that Concord is wrong)**
- F1. Fixed required step sequence (C1). The agreed position is no universal sequence; what replaces it (declared outcomes and gates without ordered steps, or something else) is undecided and is Jon's call.
- F2. Evidence as agent-written claim (C2). Independent verification needs a producer that is not the claiming agent; Concord itself names this as an unowned gap.
- F3. No history or event capture (C3). Replay, diagnosis and cross-task improvement need provenance the store deliberately does not keep.
- F4. Five dimensions not first-class (C4), if the information architecture wants them as typed fields.
- F5. Instruction and prompt weight (C5, C10): unmeasured; the repo's own goal says it should shrink.
- F6. Enforcement still depends on the host for file-level protection (C8); the replacement inherits whichever host's limits (see 02).
- F7. Model routing is out of scope in Concord (C9); whether TurboGoost owns routing is an open design question (concern 06), not a fix.

## 5. Concord's dependency on opencode (facts only)

- The adapter uses `@opencode/plugin` (pinned 2.4.1 per the first pass; npm shows `@opencode/plugin` 2.5.1 published), registers tools through `ctx.tool.transform` and one `ctx.session.hook("context", ...)`. It qualifies the host by running `opencode debug agents`.
- Agent roles are generated as OpenCode agent definitions with permission rules (`contracts/agent-primary-profiles.v1.json`). CD-0043 ("host-specific methodology stays host-owned") and CD-0154 keep numbered primary agents host-owned.
- [INFERENCE] Moving to omp would replace: the tool registration layer, the agent/permission generation, the host qualification script, and the Task delegation semantics. The Go core, SQLite store and law folder would be unaffected in principle ([UNVERIFIED]: I did not trace how much of the core assumes OpenCode session identities, e.g. `session_ref`, `agent_ref`).

## 6. Open items for Jon (questions, not findings)

1. Is C1 (required step order) a principle conflict or a matter of degree for TurboGoost? The answer decides whether Concord is a contrast case or a partial ancestor.
2. Which of K1-K10 does Jon regard as settled design inheritance versus Concord-specific implementation?
3. Should the five-dimension model (C4) be typed fields or conventions? (Already on the open-questions list in spirit; not resolved here.)
