# 01. Precedents for a minimum record schema (round R-A)

Labels: **[E-H/M/L]** external evidence with confidence, **[I]** my inference, **[A]** agreed (principles file). Read depth for every web source: fetch-tool summary with short quotes, retrieved 2026-12-11 (cached copies dated where the tool said so). None of these is a technology choice.

## 1. Agent rule-loading formats: the load tier already exists in the field
| Source | What it says | Grade |
|---|---|---|
| Kiro steering files ([kiro.dev/docs/steering](https://kiro.dev/docs/steering/)) | YAML front matter with `inclusion`: `always` (default, "loaded into every interaction"), `fileMatch` (loaded only when working with files matching `fileMatchPattern`, a glob or array of globs), `manual` (loaded only when referenced in chat), `auto` (loaded when the request matches `description`; needs `name` and `description`). Older CLI versions auto-load only `always`. | E-M (vendor docs, summary read) |
| Cursor rules (cursor.com/docs/context/rules, which redirected to a docs page that still describes `.cursor/rules`) | Four rule types: "Always Apply", "Apply Intelligently", "Apply to Specific Files", "Apply Manually"; front matter `description`, `globs`, `alwaysApply`. Best practice: "Keep rules under 500 lines"; split large rules into composable ones. | E-M (vendor docs, summary read; the redirect is noted, so treat the page identity as M-) |
| Agent Skills ([agentskills.io/what-are-skills](https://agentskills.io/what-are-skills)) | Progressive disclosure in three stages: at startup only `name` and `description` load; the full `SKILL.md` loads when a task matches; bundled files load as needed. | E-M (spec site) |
| AGENTS.md (read in governance-mechanics/01) | Nearest file wins; no required fields. | E-M |

**What it implies [I].** Three independent products converged on the same four load classes: always, path-triggered, description-matched, manual. That is direct support for the proposed `load` tier (always, task, on-demand) in round 8, Q23. Two differences matter for TurboGoost: (1) "description-matched" loading is a model judgment, which the agreed rule forbids for mandatory rules [A §6: mandatory constraints are applied deterministically by scope, not by semantic search]; it fits only the on-demand tier; (2) none of them has a class for rules delivered *only on violation* (a gate's denial message), which earlier research identified as the cheapest route for automated rules (governance-mechanics/01 section 4.2.3). In all three formats the load class is a **stored** field the author sets; in TurboGoost it can be **derived** from scope, strength and enforcement, which removes one way for authors to mis-tier a rule.

## 2. Policy-as-code metadata: scope as a structural position
| Source | What it says | Grade |
|---|---|---|
| OPA metadata annotations ([openpolicyagent.org/docs/v0.51.0/annotations](https://openpolicyagent.org/docs/v0.51.0/annotations)) | Fields: `scope`, `title`, `description`, `related_resources`, `authors`, `organizations`, `schemas`, `entrypoint`, `custom`. `scope` values: `rule` (default before a rule), `document`, `package` (default before a package), `subpackages` ("applies to all rules in the package and its subpackages, recursively"). | E-M (docs, older version; current docs not re-checked) |
| Sentinel enforcement levels (read in governance-mechanics/01) | advisory, soft-mandatory, hard-mandatory; the policy body does not know its own level. | E-M |

**What it implies [I].** OPA's `scope` is a position in a hierarchy with a default taken from *where the metadata sits*, plus an explicit recursive form. That is the same shape as "folder is a scope predicate and a home for records" [A P10]: a record's home gives a default scope, and the record may narrow it. Only `scope` and `entrypoint` change behaviour; the rest (`title`, `authors`, `related_resources`, `custom`) are documentation. That is a useful cut line for TurboGoost too: fields that change what the harness does versus fields that only describe.

## 3. Requirements traceability: links, not attributes, carry verification
| Source | What it says | Grade |
|---|---|---|
| OSLC Requirements Management 2.1 vocabulary ([OASIS](https://docs.oasis-open.org/oslc-domains/oslc-rm/v2.1/cs01/part2-requirements-management-vocab/oslc-rm-v2.1-cs01-part2-requirements-management-vocab.html)) | A requirement's relationships are zero-or-many reference links: `validatedBy` ("Resource, such as a test case, which validates this requirement"), `implementedBy`, `trackedBy`, `satisfiedBy`, `decomposedBy`, `elaboratedBy`, `specifiedBy`, `constrainedBy`, `affectedBy`. | E-H for what the standard defines (normative vocabulary, summary read) |
| Eclipse S-CORE requirements process ([eclipse-score.github.io](https://eclipse-score.github.io/process_description/main/process_areas/requirements_engineering/guidance/requirements_process_reqs.html)), which cites ISO/IEC/IEEE 29148 | Mandatory attributes: UID, title, description, type, status (valid or invalid), versioning, safety, security; rationale mandatory only for stakeholder requirements. Links: `derived_from`, `satisfies`, `covers`, validity `valid_from`/`valid_until`, source-code and test links. No verification-method attribute on that page. | E-M (one project's process; 29148 itself not read, only previews exist openly) |
| EARS (Mavin et al.; [Wikipedia overview](https://en.wikipedia.org/wiki/Easy_Approach_to_Requirements_Syntax)) | Five patterns: ubiquitous ("The system shall"), event-driven ("When ... the system shall"), state-driven ("While ..."), unwanted behaviour ("If ... then ..."), optional feature ("Where ..."). | E-M (well known; overview only this round) |
| Onagh and Nayebi, via Charcoal's research (charcoal-intent-elicitation/02) | Explicit obligations cut hidden-test failures 47.2% and invariant violations 66.1%. | E-M (Charcoal reports a primary read; not re-read here) |

**What it implies [I].** (1) Verification is modelled as a **link from the requirement to a test resource**, not as an attribute on the requirement. In TurboGoost terms the agreed Enforcement dimension (automated, independently verified, judgment) can be *read off* the kind of check a clause links to: a CI gate means automated, an acceptance test run by the independent verifier means independently verified, no check means judgment. That makes a stored "mechanism" field redundant. (2) A real safety-oriented process keeps the mandatory attribute list short (about eight) and makes rationale conditional, which supports keeping rationale out of the delivered record [A §5: concise rationale in change metadata]. (3) `derived_from` is the traceability link; it is the same thing as PROV's derivation and the staleness stamp (section 4).

## 4. Provenance and taint: derivation and origin as stamps the writer cannot set
| Source | What it says | Grade |
|---|---|---|
| in-toto Statement and SLSA provenance v0.1 ([slsa.dev/provenance/v0.1](https://slsa.dev/provenance/v0.1)) | Statement: `_type`, `subject` (name plus `digest`), `predicateType`, `predicate`. Provenance predicate: `builder.id` ("the entity that executed the recipe"), `recipe` (type, entryPoint, arguments, environment), `materials` (uri plus digest: "the collection of artifacts that influenced the build"), `metadata` (start, finish, completeness, reproducible). | E-H for the format (spec, summary read); v1 not re-read |
| W3C PROV (overview read in gap-research/02) | Entities, activities, agents; derivation and attribution. | E-M |
| CaMeL, Debenedetti et al. ([arXiv 2503.18813](https://arxiv.org/abs/2503.18813)) | "CaMeL tags data with information on data provenance and a set of allowed readers"; the interpreter "tracks the dependencies of each variable (i.e., the information flow)" and policies check a value's whole dependency graph before a tool runs. Abstract: 77% of AgentDojo tasks solved with provable security, against 84% undefended. | E-M (partial PDF read, first 100k characters) for the mechanism; L for transfer to a record store |
| Concord K2 (concord-best-parts) | A promotion "names a file revision, never a moving document", cited by path, commit and SHA-256. | E-M (repository read) |

**What it implies [I].** (1) The provenance pattern that is checkable is: **subject identified by digest; materials listed with digests; builder identity set by the platform, not by the build**. For TurboGoost records that becomes: a record's `basis` lists `id@rev` of what it was derived from or checked against (materials), and `origin` (who or what produced it) is stamped by the harness (builder), never written by the agent. (2) CaMeL shows taint as *derived over the dependency graph*. For records, taint is therefore computable from `origin` plus `basis`; storing it is a cache that only the harness writes, which is how round 8's "origin taint that summaries cannot launder" can hold. (3) Revision citation (Concord, in-toto digest) and the agreed version stamp [A P7] are the same idea; one field serves both.

## 5. What the precedents do not settle
- No source measures how much metadata a model should see; all of them keep metadata out of the model's view or show only a description. This supports delivering a one-line projection, not the record [I].
- No source combines owner, scope, strength, status, enforcement link, derivation and taint on one record. TurboGoost's envelope is an assembly, not a reuse of one standard [I].
- Fail behaviour when a scope predicate cannot be evaluated is unchanged from governance-mechanics/01 (Cedar skips, XACML denies).

## 6. Sources
- [Kiro steering docs](https://kiro.dev/docs/steering/)
- Cursor rules docs (cursor.com/docs/context/rules, redirected; content summarised as fetched)
- [Agent Skills overview](https://agentskills.io/what-are-skills)
- [OPA metadata annotations (v0.51.0)](https://openpolicyagent.org/docs/v0.51.0/annotations)
- [OSLC RM 2.1 vocabulary](https://docs.oasis-open.org/oslc-domains/oslc-rm/v2.1/cs01/part2-requirements-management-vocab/oslc-rm-v2.1-cs01-part2-requirements-management-vocab.html)
- [Eclipse S-CORE requirements process](https://eclipse-score.github.io/process_description/main/process_areas/requirements_engineering/guidance/requirements_process_reqs.html)
- [EARS overview](https://en.wikipedia.org/wiki/Easy_Approach_to_Requirements_Syntax)
- [SLSA provenance v0.1](https://slsa.dev/provenance/v0.1)
- [CaMeL, arXiv 2503.18813](https://arxiv.org/abs/2503.18813)
