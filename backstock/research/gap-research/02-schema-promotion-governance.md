# Gap research 02: schema, inheritance, promotion, policy authority, enforcement

Researcher scope: Part A items 1 and 4; Part B G1-G5; Q01, Q03, Q08. Date: 2026-12-11.
Labels: [AGREED] = principles-and-decisions.md; [HYPOTHESIS] = architectural-hypotheses.md (H04, H05, H09); [EXTERNAL EVIDENCE] = fetched sources below. Nothing here is a decision. I did not infer Q19 or Q16.

Method note: pages were fetched with WebFetch this session (retrieval dates 2025-11 to 2026-12 per the tool's stored-copy notes). Where the fetched page was truncated or abstract-only, I say so and rate confidence down. Paper claims are from abstracts only unless noted.

## Cross-cutting observation (applies to all questions)
The mature systems surveyed converge on a small number of separations: (a) who may change a rule is a different thing from where it applies; (b) enforcement runs outside the author of the change; (c) superseded records are kept and linked, not deleted; (d) restrictive settings are monotone (a lower scope may tighten, not loosen). None of them uses a single universal "authority" enum; each carries a handful of orthogonal fields. This is consistent with the [AGREED] five dimensions being modelled separately.

---

## Q1 / G4 / Q01: Minimum information schema, and inheritance across harness / project / feature / task

**(1) Question.** What is the minimum viable schema separating authority, durability, enforcement, scope, status, provenance, change control without overengineering, and how do rules inherit across scopes?

**(2) External evidence.**
- ADRs. Nygard (Cognitect, 2011-11-15, practitioner blog): status is proposed/accepted/deprecated/superseded; a reversed decision "we will keep the old one around, but mark it as superseded"; numbers are sequential and never reused. MADR (adr.github.io/madr, template doc): optional front matter `status`, `date`, `decision-makers`, `consulted`, `informed`; status examples proposed, rejected, accepted, deprecated, "superseded by ADR-NNNN". So the field set in a widely used decision-record format is roughly: id, status, date, who decided, who was consulted/informed, link to superseder. It does not carry scope, enforcement or durability. Fetch note: MADR page does not say whether the old record is edited on supersession.
- Claude Code settings (code.claude.com/docs/en/settings and /managed-settings, vendor docs, current): four scopes (managed, user, shared project, project-local) plus command line. Precedence: managed > command line > local > shared project > user. Scalar keys: highest scope wins. List keys (permissions allow/deny): merged, deduplicated. A "Locks" class applies the strictest value any source sets (e.g. `allowManagedHooksOnly`). A table of "exceptions to managed precedence" lets a lower scope enforce a *stricter* value over managed (e.g. `blockReadsOutsideWorkingDirectories: true` from any scope; `maxEffortLevel` lowest cap wins). Some keys are scope-restricted: `bypassPermissions`/`auto` default modes are ignored from project/local files. Project `allow` rules wait for workspace trust; `deny`/`ask` apply immediately. Invalid managed entries fail closed (grants withheld while the deny list is unreadable). This is the closest direct analogue to the [AGREED] scope dimension.
- GitHub rulesets (docs.github.com, about-rulesets): multiple rulesets and legacy branch protection aggregate; "most restrictive version applies" when the same rule differs; no priority between rulesets; org-level rulesets can layer over repo ones; bypass list grants named roles/teams/apps; enforcement status Active/Disabled.
- OPA/Rego (openpolicyagent.org/docs/policy-language): policy modules are separate from `data` and `input`; incremental rules union; two complete definitions with different values raise a conflict error instead of silently choosing. A useful pattern: conflicts are surfaced, not resolved by order.
- Kubernetes (ValidatingAdmissionPolicy, k8s docs, stable v1.30): policies are declared separately from the policy binding (scope) and parameters. The admission page fetch was truncated, so I did not verify mutating/validating order claims.
- W3C PROV (Working Group Note, 2013-04-30, overview only fetched): provenance = entities, activities, agents involved in producing data. PROV-DM/PROV-O not fetched. Gives vocabulary for the provenance field (who/what generated or derived the record) without prescribing fields to copy.
- RFC 2119 (IETF, 1997): MUST vs SHOULD vs MAY; SHOULD means valid reasons may exist to deviate after weighing implications; terms to be used "with care and sparingly". Offers a compact, well-understood enforcement-strength vocabulary and an in-band notion of "exception with justification".

**(3) Confidence.** Medium-high that these patterns exist and behave as described (primary vendor/standards docs). Medium on transfer: all are designed for humans or configured tools, not for an LLM that reads records as context. None was evaluated for agent comprehension or retrieval completeness.

**(4) Bearing.**
- Supports [AGREED] section 4/6: the five dimensions plus status and provenance are independent in practice (ADRs carry status+decider but not scope; settings carry scope+authority but not rationale). Supports "not every agreement is executable" (RFC 2119 SHOULD; Claude Code `ask` vs `deny`).
- Refines [HYPOTHESIS] H05 "minimum fields": a candidate minimum is {id, statement, scope, status, authority (who may change), enforcement-strength, provenance (source + evidence ref), supersedes/superseded-by}. Durability may be derivable (scope + status) rather than a stored field; this is a thing to test, not an observation from the sources.
- Inheritance: evidence favours (i) mandatory/restrictive rules compose monotonically (union of denials, strictest wins) and (ii) non-restrictive preferences override by nearest scope. Two rules at the same scope with different values: OPA's "conflict error" model is a candidate over silent precedence. This challenges any plain "nearest scope wins for everything" design. Note Claude Code's precedence is *not* purely outer-wins: shared project is above user for ordinary keys, managed above all, and a few keys flip direction.

**(5) For Jon.** Whether durability is a stored field or derived; whether "enforcement" is a three-valued label (automated / independently verified / judgment) or a RFC-2119-style strength; which scope owns tie-breaks for non-restrictive disagreements (task vs feature).

---

## Q4 / Q03: When do proposed facts become durable authority, and rollback

**(1) Question.** At what task, checkpoint or merge stage are proposed facts promoted to durable authority, and how is rollback handled?

**(2) External evidence.**
- Git review gates as a promotion boundary: CODEOWNERS (GitHub docs): a CODEOWNERS file alone only *requests* review; approval becomes mandatory only when "Require review from Code Owners" is enabled in a branch protection rule or ruleset; last matching pattern wins; any one listed owner satisfies; protect the CODEOWNERS file itself by assigning it an owner. Merge is the promotion boundary; revert is the rollback. This matches [AGREED] "Git alone does not enforce approval".
- ADR lifecycle (Nygard, MADR): proposed -> accepted; reversal = new record + old marked superseded, old kept. Rollback is a new record, not deletion.
- Agent memory research (all arXiv; abstracts only fetched):
  - Generative Agents (Park et al., arXiv 2304.03442, 2023): memory stream plus agent-synthesised "reflections" stored back. Abstract does not describe any gating; reflections are self-written. Treat as an example of *ungated* self-promotion, not a recommended pattern.
  - A-MEM (arXiv 2502.12110): new memory triggers updates to attributes of existing memories ("memory evolution"). Abstract states no limitation or handling for a wrong new note. Mem0 (arXiv 2504.19413): extract/consolidate/retrieve; abstract reports LOCOMO gains and 90% token savings vs full context; operation logic not verified from the abstract. Both optimise recall/cost, not authority.
  - MINJA (arXiv 2503.03704) and AgentPoison (arXiv 2407.12784): an attacker with only query access induces the agent's own memory write path to store malicious records; AgentPoison reports >80% attack success at <0.1% poison rate (abstract, three agents). Direct evidence that self-written memory is an attack surface.
  - Survey on long-term memory security (arXiv 2604.16548, v6 2026-11-23): six lifecycle stages including Write and "Forget & Rollback"; recommends provenance, versioning, policy-aware retention. Survey, no stated experiments.
  - "When Not to Write Memory" (GovMem, arXiv 2607.02579, 2026-06-30, cs.SE): repeated observations may not be independent evidence; policy outputs promote / reject / needs-review using dependency-aware support, counterevidence, scope. Reports false promotion 0.597 -> 0.040 on synthetic tests; on 133 external coding-agent candidates, none were safe for automatic promotion. Authors call it a diagnostic design point, not a validated writer; small, project-internal labels.
- Project brief 10 (internal evidence file, not re-verified here) reaches a similar summary: gate cross-run learning; filter/version/contradiction-check on write; provenance on every record.

**(3) Confidence.** High that git review gates + supersession records are the established promotion/rollback pattern in software engineering (primary docs). Medium that agent-written memory is a real attack/pollution risk (two attack papers, abstract-level). Low-medium on GovMem specifics (single recent preprint, authors' own labelled data, not replicated; I read only the abstract). Counter-evidence: A-MEM/Mem0 report benefits from automatic consolidation on conversational benchmarks (LOCOMO), which transfers poorly to authority decisions in software engineering and does not test adversarial or correlated writes.

**(4) Bearing.**
- Supports [AGREED] "promoted only after validation and authorization; retrieved material is evidence, not authority because it was found". Supports [HYPOTHESIS] H05 warning that premature promotion turns discovery into authority.
- Refines H05: the sources suggest three stages rather than one: task-local proposal (carried with task, unchecked), checkpoint candidate (validated, e.g. tests, independent check, dependence on prior evidence recorded), durable authority (accepted by the owner of that scope, via a gate outside the proposing agent). Whether "checkpoint" and "merge" are distinct for TurboGoost is open; in git practice merge/PR-approval is the single enforceable gate.
- A distinction worth testing: promotion of *facts about the code/world* (evidence-backed, reversible) vs promotion of *rules* (change authority). GovMem's correlated-evidence point applies to the former: N agents agreeing is not N confirmations if they share a source.
- Rollback: revert + supersede record, not edit-in-place. Records derived from a rolled-back record need invalidation; no source gives an off-the-shelf dependency-invalidation mechanism (PROV derivation links could carry it; untested).

**(5) For Jon.** Which stage(s) count as promotion points; who is the approver for each scope; whether agent-promotable facts (non-intent) may auto-promote with evidence while intent/constraint changes always require user approval; acceptable review burden.

---

## G1 / Q08: Is policy a distinct authority category or a constraint on every decision?

**(1) Question.** Should established policy be a distinct authority category, or a constraint applied to every decision?

**(2) External evidence.**
- OPA/Rego, Kubernetes admission, GitHub rulesets, Claude Code managed settings all separate the *policy decision point/enforcement* from the *deciders* and apply it to every request, regardless of who is requesting. In none is "policy" one of the roles who decide; it is a layer applied to all decisions, authored by an owner with its own change control (admin access to rulesets; managed settings by org admin; "Active/Disabled" status). Policy authors are an authority; the policy artefact is a constraint.
- Both views co-exist: Claude Code managed settings are authored by an authority (org admin) *and* applied to every session. GitHub: "edit repository rules" is a distinct permission from write access.
- RFC 2119: requirement strength is a property of the rule, orthogonal to its author.

**(3) Confidence.** Medium: consistent across four independent systems, but they are access-control/config systems; software-engineering intent records (banner approval) are unlike them. No source evaluates this exact modelling choice.

**(4) Bearing.** Supports [AGREED] section 4 phrasing "responsibility boundaries, not exclusive work types" and the independence of dimensions. Evidence leans toward modelling policy as a *record with enforcement=automated* whose change authority is a separate field, rather than a fourth authority category. This is a lean from analogy, not a finding. Challenge to the three-domain wording: "established constraints and policies" as a decision *domain* may conflate "rules that bind" (enforcement) with "who may change them" (authority).

**(5) For Jon.** Confirm whether the third domain is a category of authority or a status of constraint; test on the four examples (.NET+Angular, library, CI-before-merge, banner).

---

## G2: Which rules can be deterministically enforced, which need judgment?

**(1) Question.** Which rules can be deterministically enforced, and which need contextual judgment?

**(2) External evidence.**
- Deterministically checkable in practice: path/command permissions, required reviews/status checks (rulesets, CODEOWNERS), schema/field validation (K8s ValidatingAdmissionPolicy uses CEL expressions on the request object), Rego rules over structured input, deny/ask/allow tool rules (Claude Code). Common feature: the rule is a predicate over structured inputs available at decision time.
- Needs judgment: whether a replacement library is "equivalent", whether a design change alters intent, RFC 2119 SHOULD ("valid reasons ... to ignore ... carefully weighed"). Claude Code's `ask` tier is the built-in "route to human" middle between allow and deny.
- Fail-closed design: Claude Code withholds allow rules when the deny list cannot be read; invalid managed entries read as the restrictive value. OPA conflict errors rather than silent choice.
- Prompt-level rules are not enforcement: project brief 14 (internal, summarising Nasr et al. and others; not re-verified here) reports defenses at the prompt/classifier level broken by adaptive attackers; containment belongs in the environment.

**(3) Confidence.** High for the "predicate over structured inputs" criterion (it is how these systems are built); medium for the agent-specific claim (from the project brief, not re-fetched). Poor transfer: most examples enforce on *actions* (write, merge, exec). Rules about *content meaning* (acceptance criteria satisfied, intent preserved) have no deterministic analogue in these systems.

**(4) Bearing.** Supports [AGREED] "stable, objectively testable rules migrate toward deterministic enforcement, but not every agreement is executable". Refines with a test criterion: a rule is deterministically enforceable iff it can be written as a predicate over inputs the enforcement point can see without model interpretation (path, branch, status check, diff-touches-file, schema). Third outcome: "deterministic gate that routes to a person/independent check" (the `ask` pattern), relevant to [HYPOTHESIS] H09 and tiered orchestration.

**(5) For Jon.** Whether TurboGoost needs the explicit middle tier (route to judgment) as an enforcement value; who approves moving a rule from judgment to deterministic.

---

## G3: Representing user-approved-but-revisable choices

**(1) Question.** How should user-approved but revisable choices (banner design, library) be represented and escalated?

**(2) External evidence.**
- ADR status model is the direct precedent: `accepted` is not immutable; change = new proposal that supersedes, old kept with link (Nygard; MADR "superseded by"). Decider fields (`decision-makers`, `consulted`, `informed`) separate who approves from who is told.
- Claude Code: "Yes, don't ask again" writes a local allow rule; an `allow` in local does not outrank `ask` from project/managed. Shows a revisable approval with a defined owner (user) and a defined stronger scope (managed) that wins.
- RFC 2119 SHOULD: a standing rule with a documented deviation path.
- GitHub: CODEOWNERS ties a path to named approvers; changing owned files escalates to those owners.

**(3) Confidence.** Medium: patterns are clear, but no source studies agent behaviour at approved-but-revisable boundaries. Counter-point: ADR practice is known to rot (records unmaintained); I found no empirical measure in this session.

**(4) Bearing.** Supports [AGREED] banner example: record = {status: accepted, authority: user, enforcement: judgment, change control: user approval, agents may propose alternatives via a proposed record linking to it}. Refines: representing "agents may propose, not override" = proposals are separate records with `proposed` status linked to the target, so a proposal never edits the accepted record. Supports [HYPOTHESIS] H04 (authorized amendment, rationale, rollback).

**(5) For Jon.** What triggers escalation (any proposal vs only material change in outcome/cost/risk per [AGREED] section 3); who judges "material".

---

## G5: Conflicts between harness-level and project-level policy; exception ownership

**(1) Question.** How do conflicting harness-level and project-level policies resolve, and who owns exceptions?

**(2) External evidence.**
- Restrictive-wins composition: GitHub rulesets (most restrictive applies), Claude Code deny lists merge, "locks" (strictest value), exception table lets lower scopes tighten but not loosen. Outer-scope authority for loosening: `allowManagedPermissionRulesOnly` removes lower-scope allow rules, so loosening is only possible from the owning (managed) tier; the managed docs advise moving deny/ask rules into managed when this lock is on.
- Exceptions: GitHub bypass lists name who may bypass a ruleset (roles/teams/apps), i.e. exceptions are a first-class, owned, auditable grant at the policy owner's level. RFC 2119 SHOULD gives deviation with reasoning. OPA surfaces conflicts as errors.
- Scope-restricted keys: some settings cannot take effect from a project file at all (project cannot self-grant bypass modes), reflecting that the lower scope cannot authorize itself.

**(3) Confidence.** High that "outer restricts, inner can only tighten; exceptions granted by the policy owner" is the common pattern in these systems (multiple primary docs agree). Medium for transfer: harness vs project in TurboGoost differs from org vs repo because the harness may itself evolve (H10).

**(4) Bearing.** Supports [AGREED] "agents cannot silently override" and [HYPOTHESIS] H02 (changing orchestration must not authorize its own protected edits). Challenges any design where project scope can loosen harness policy by editing a project file. Refines: exceptions need an owner at the level that owns the rule being excepted, an explicit scope and expiry/review, plus a record linking the exception to the rule. Whether a project owner (user) may except a harness rule is not decided by any source.

**(5) For Jon.** Whether Jon, as project user, can waive harness policies, and which harness rules are non-waivable (locks).

---

## Security note: protected-file approval enforced outside the model

**[EXTERNAL EVIDENCE]** Claude Code managed settings are applied by the harness above all user/project values; deny rules and sandbox/credential settings are enforced by the tool layer, not by prompt text. GitHub rulesets/branch protection + CODEOWNERS enforce approval at the server regardless of what the committer's tooling (or an agent) claims; the required-review flag is what makes CODEOWNERS binding, and CODEOWNERS itself must be owned. Brief 14 (internal) reports prompt-level defenses fail under adaptive attack and recommends environment-level enforcement.
Confidence: high on mechanism (primary docs), medium on agent-specific threat claims (from brief). Bearing: supports [AGREED] "Git alone does not enforce approval, so repository or harness protections are needed" and Q07. Counter/limits: a repo admin can bypass or edit rulesets (bypass lists, "edit repository rules" permission); managed settings fail only if a developer has local admin rights (the docs have a "what a developer can change" section I did not read in full). Protected-intent edits made together with plan edits in one change is a test case no source covers.
Remains for Jon: which actor holds the bypass (the user only?), and where the enforcement lives (git host vs harness gateway).

---

## Candidate answers to test (not decisions)
1. Record fields: id, statement, scope, status (proposed/accepted/superseded/rejected), authority (who may change), enforcement (automated / independently-checked / judgment), provenance (source + evidence refs), supersedes/superseded-by. Durability derived, not stored. Test by encoding the four examples plus one conflict.
2. Inheritance: restrictive rules union and strictest wins across harness > project > feature > task; lower scope may tighten, never loosen; non-restrictive preferences nearest-scope wins; same-scope disagreement raises a conflict, not silent precedence.
3. Policy as record with enforcement=automated plus a separate change-authority field, not a fourth authority category.
4. Three promotion stages (task proposal, validated candidate, owner-accepted durable), with the single enforceable gate at merge/approval outside the proposing agent; intent/constraint changes always need user approval; rollback = superseding record + invalidation of dependants.
5. A deterministic-enforceability test: predicate over inputs visible without model interpretation; otherwise route to judgment via an explicit "ask" tier.
6. Exceptions: granted by the owner of the excepted rule, recorded, scoped, with review or expiry; a subset of harness rules marked non-waivable.
7. Protected-intent approval enforced by the git host/harness with the protecting file itself owned; test attacks: same-change edit of plan and intent, owner file edit, bypass use.
Suggested experiments: trace the banner/library/CI/.NET examples through candidates 1-3; seed a correlated-evidence promotion case (GovMem-style) and a poisoned write; attempt a project-level loosening of a harness rule.

## Gaps and limits
Fetches that were truncated/abstract-only: K8s admission pages, PROV (overview only), Generative Agents, Mem0, A-MEM, MINJA, AgentPoison, GovMem, memory-security survey. `.editorconfig` and cascading-config precedents were not researched (time). No source was found evaluating agent comprehension of governance metadata. Claude Code docs describe the current product and may change.

## Sources
- Nygard, Documenting Architecture Decisions, https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions (2011-11-15; practitioner blog)
- MADR, https://adr.github.io/madr/ (project docs)
- Claude Code settings, https://code.claude.com/docs/en/settings ; managed settings, https://code.claude.com/docs/en/managed-settings (vendor docs, fetched 2026-12)
- GitHub rulesets, https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets ; CODEOWNERS, https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners (vendor docs)
- OPA policy language, https://www.openpolicyagent.org/docs/policy-language (project docs)
- Kubernetes ValidatingAdmissionPolicy, https://kubernetes.io/docs/reference/access-authn-authz/validating-admission-policy/ ; admission controllers, https://kubernetes.io/docs/reference/access-authn-authz/admission-controllers/ (truncated)
- W3C PROV Overview, https://www.w3.org/TR/prov-overview/ (WG Note 2013-04-30)
- RFC 2119, https://www.rfc-editor.org/rfc/rfc2119 (1997)
- Generative Agents, https://arxiv.org/abs/2304.03442 ; A-MEM, https://arxiv.org/abs/2502.12110 ; Mem0, https://arxiv.org/abs/2504.19413 ; MINJA, https://arxiv.org/abs/2503.03704 ; AgentPoison, https://arxiv.org/abs/2407.12784 (preprints, abstracts)
- Memory security survey, https://arxiv.org/abs/2604.16548 ; GovMem "When Not to Write Memory", https://arxiv.org/abs/2607.02579 (preprints, 2026)
- Internal: backstock/research/briefs/topics/10-durable-state-and-memory.md, 14-security-and-trust-boundaries.md (not re-verified)
