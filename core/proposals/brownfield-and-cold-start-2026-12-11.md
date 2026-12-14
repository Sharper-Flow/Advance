# Brownfield and cold start: how TurboGoost comes up on an existing repository or an empty one (round R-I)

**Status: proposal for Jon, not an agreement.** Nothing is selected: no technology, store, file syntax or vendor. omp.sh is not assumed anywhere below. Closes, if approved, tracker round R-I (brownfield and cold start) and gives T33 (Concord migration timing) a carry-over map.
**Labels:** **[A]** agreed (principles section cited); **[P]** proposed elsewhere and awaiting Jon (file or tracker id cited); **[N]** new proposal in this document; **[H]** hypothesis; **[E-H/M/L]** external evidence and its strength; **[I]** my inference; **[est]** a size estimate at 4 characters per token.
**Evidence:** [backstock/research/brownfield-and-cold-start/](../../backstock/research/brownfield-and-cold-start/README.md) (01 evidence, 02 Concord carry-over).
**What I read.** In full: core README files, foundational conversation, agreements at a glance, principles sections 9 to 12, the architecture plan, the completion tracker (sections 1 to 10), the intent-contract elicitation proposal, the minimum record schema proposal (sections 0 to 9 and the start of 10), the Concord deep read sections 0 and 1. In part or by section: class-7 proposal v2 (sections 1 to 5), gap-finder proposal (sections 1 and 2), piece-contracts proposal (sections 1 and 2), grill-me flow proposal (coverage conditions H1 to H8 and risk tiers T0 to T3 only), walkthrough findings (ranks 1, 2, 7, 11, 12, 16, 18), Concord best parts (items 1 to 7 and the summary table). Not reread: model-slots (I used the tracker's summary of the five-layer ladder), architecture components and flows, the full picture. External sources were read as summaries, as stated per source in the evidence file.

## 0. The answer in one screen
1. **One pipeline, two entry points [N].** A cold start is a brownfield start with an empty inventory. The same seven bring-up stages run for both; on an empty project, the discovery stages simply find nothing and elicitation does all the work.
2. **Found material is evidence, never authority [A §5, §6; N].** Every statement found in the repository (instruction files, READMEs, ADRs, comments, Concord law, CODEOWNERS) enters as a *proposed* record of the kind it would become, with `basis` pinned to `path@commit` plus a content hash, and origin taint `external`. It becomes authority only when its owner accepts it through the gate [A §9 P8]. **One exception, by design:** gates that already enforce today (required CI checks, branch protection) keep enforcing from the first minute. TurboGoost records them; it never weakens them while it waits for confirmation.
3. **Sort before anyone asks [N].** Plain code and bounded lookups sort each found statement into one of five classes: a **derivable fact** (build command, layout: derived at its owner, never stored as a rule); an **already-enforced rule** (maps to an existing gate: costs no context, delivered on violation); an **engineering convention** (agent-owned by default, accepted by independent agent approval [A §9 P2] after it is checked against the code); **product intent** (user-owned: becomes a recommended answer in Jon's grill-me queue, never a clause by itself); and **agent-directed instructions that claim authority or capability** (dropped and logged; a found file cannot grant anything [A §9 P10]). Jon is asked only about the fourth class, and only as decisions.
4. **Look up facts, ask only decisions [A §3; R Charcoal].** The first Intent Contract is drafted from what the code already shows. Recovered behaviour is not put to Jon item by item: recovery misses a third to two thirds of use cases and produces dozens to hundreds of rules per service [E-M UCRBench; E-L enterprise case]. Instead one project question settles the default (**existing observable behaviour and passing tests are preserved unless a work item or clause says otherwise**), and per user-owned area Jon is asked only which behaviours must never change and what he wants different. Recovered behaviours appear as the recommendations on those cards.
5. **Extensive up front, but scoped to where work starts [A §11, §12; P H2; N].** The extensive pass covers the whole project-wide catalogue (success, constraints, risk, data, budgets, approvals, stack) plus every area the first planned work touches. Other areas are elicited, just as extensively, the first time work reaches them, through "ask me later" triggers [P D-57]. Jon can widen this to "all areas first". No up-front freeze of the repository is needed, because nothing found is authoritative and nothing already enforced is switched off.
6. **Minimum viable record set before the first work item [N].** About twenty records, most of them harness defaults, plus the ownership and area records for the areas the item touches, the preservation clause, the work item's own clauses and checks. A builder's brief on day one is the floor plus a handful of lines, not the repository's 150-line instruction file.
7. **Adopt per area on first touch [N; E-H Google practice].** Found conventions in an area are confirmed when work first reaches that area; a convention that becomes a gate starts by blocking *new* violations only, against a recorded baseline, and tightens later. This is how every precedent that worked adopted checks: on changed code, after the backlog is baselined or cleared, one change at a time [E-H Sadowski et al.; R Spec Kit].
8. **Concord: cut over per repository, carry elements as candidates [N].** Concord law in a product repository arrives as candidate records cited by its existing revision and hash; CI checks carry as rules; lessons as back-stock findings; work state is not migrated. Concord's law about itself is not carried.

## 1. What this builds on
Agreed: three decision domains and ownership by responsibility [A §2, §11]; Intent Contract versus Engineering Plan [A §5]; retrieved material is evidence, not authority [A §6]; just-in-time ephemeral context [A §7]; minimum per-request context as the leading measure [A §11]; extensive up-front elicitation of user-owned domains, grill-me format, no question limit [A §11, §12]; P1 reserved list, P2 agent approval, P3 park, P7 versioned records and strength, P8 promotion stages and the protected set, P10 folder as scope and role ceilings [A §9]; Concord and Charcoal as sources of elements [A §10, §12]; experiments may use Jon's repositories [A §10].
Proposed and used here (each still awaiting Jon): the record envelope, taint and writer table [P R-A, D-25 to D-29]; area records between clauses and paths [P walkthrough rank 2, J31]; ownership pass and residue handling [P class-7 v2, D-02]; catalogue with dispositions, coverage conditions H1 to H8, risk tiers T0 to T3, "ask me later" with a trigger [P R-F, D-03, D-57, D-58]; untrusted trigger text [P D-42]; capability requests never approved by the requester [P D-43]; the five-layer decision ladder with models out of the authority path [P D-19, D-45]; replayed commits for the pilot [P D-51]; gap finder layer 5, "repository areas filtered to user-owned matters" [P gap-finder G2].

## 2. The bring-up stages [N]
Each stage ends in a usable state. Later stages never block earlier ones from being useful, and the first work item can start as soon as stage 6's check passes for the areas it touches.

| Stage | What runs | Who decides | Records written | Peak context of any model step [est] |
|---|---|---|---|---|
| **S0 Safety floor** | Isolation profile self-test [P D-14]; protected paths for the Intent Contract and acceptance suite [A §9 P8]; queue rule; role ceilings; P1 reserved list. Harness defaults, shipped with TurboGoost | Harness owner (Jon for his machine) | About 10 `rule` records, owner harness | None: no model |
| **S1 Inventory** | Model-free scan at one pinned commit: languages and manifests, build and test commands from CI configuration, required checks and branch rules from the host, lint and format configs, CODEOWNERS, instruction files of every known name, ADR and docs folders, Concord law if present, history statistics (churn, co-change, authorship) | Nobody: facts only | An intake manifest (harness artifact, no envelope): each source as `path@commit#hash`, its type and its size | None |
| **S2 Screen and sort** | (a) Deterministic screen of every found instruction text: invisible characters, text that grants tools, permissions or authority, links that load remote instructions [E-M rules-file backdoor]. (b) Split into single statements. (c) Sort each into the five classes of section 4, by plain code where the form decides (a command line, a path rule, a rule already matching a CI job) and otherwise by a bounded model call in a throwaway context that sees one file at a time and may only propose a class | Code; model proposes, code checks | Proposed records of the target kind, taint `external`, `basis` = source pin. Dropped statements logged | One source file plus the class list: about 2k to 6k |
| **S3 Area map (coarse)** | Propose 5 to 15 areas from directory structure, the dependency graph, co-change history and CODEOWNERS; name them in product terms where the code allows (Billing, Export, Auth) | Plan owns the path predicates [P walkthrough rank 2]; Jon may rename and merge in S4 | `area` records, owner `plan`, status proposed | One investigator per candidate area: about 4k to 8k |
| **S4 Ownership pass** | One card per area with a recommended split by decision kind (user, agent, constraint) and a reason; evidence shown: user-visible surface, data and money paths, past decisions, maintenance history. Unowned areas go to the residue rules [P D-02] | **Jon** (one round, one card per area, recommended answer on each) | `ownership` records, owner jon | Draft context: area list plus evidence lines, about 3k |
| **S5 First Contract** | Draft-first [R Charcoal]: project-wide catalogue items pre-filled from what the code shows (stack, test framework, deployment, data stores) as recommended answers; the preservation question; per user-owned area that the first work touches, the protected-invariants and wanted-changes questions (section 6) | **Jon** through grill-me rounds [A §12]; the elicitor is a fresh context per area [P class-7 §3] | `answer`, `clause`, `check` (characterization tests for protected invariants), dispositions | One area per elicitor context: about 4k to 8k |
| **S6 Readiness check** | Plain code checks the minimum viable set (section 7) and the coverage conditions H1 to H8 restricted to the areas the first item touches [P R-F H2] | Code | None; failures go to Jon as a short list | None |

After S6, steady state applies (section 8): any area work reaches for the first time runs S2 (for that area's found statements), S4 (if it has no ownership record) and S5 (for that area) before its first increment is admitted.

## 3. Authority and taint of what is found [N, on P R-A §2.4 and P D-12]
| Source | Enters as | Taint | What it can do before acceptance | Who accepts |
|---|---|---|---|---|
| Required CI checks, branch protection, host rules (already enforcing) | `rule` with `checks` = the existing gate, status candidate | `harness` (read from host configuration by code, not from prose) | Keeps enforcing exactly as today; reaches agents only as a denial line (on-violation) | Their owner (Jon or org) confirms in one batched card; loosening one is reserved [A §9 P1] |
| Lint and format configuration enforced in CI | Same as above | `harness` | Same | Same |
| Lint configuration not enforced anywhere | Proposed `rule`, advisory | `harness` | Nothing; candidate for a ratchet gate (section 8) | Plan, by independent approval [A §9 P2] |
| Instruction files (AGENTS.md, CLAUDE.md, rules folders, copilot-instructions), CONTRIBUTING, READMEs | Proposed records by class (section 4) | `external` | Nothing until accepted; screened first | By owner of the class: plan for conventions, Jon for intent |
| ADRs and design docs | Proposed `decision` (engineering) or proposed `clause` (product) | `external` | Nothing; shown as evidence on related questions | Plan or Jon by ownership |
| Concord law in the repository | Candidate records by kind, `basis` = Concord's path, commit and SHA-256 | `external` | Nothing until confirmed; bulk confirmation per kind allowed | Plan or Jon by ownership (section 10) |
| Existing tests | `check` records, kind regression, owner plan | `harness` | Run as regression gates from day one (preservation, section 6) | Plan; tests that Jon names as protecting an invariant move into the protected set [A §9 P8] |
| Code comments, TODOs, issue and ticket text | Not ingested as records; read only by investigators as quoted evidence | `external` | Nothing [P D-42] | n/a |
| Git history, authorship, CODEOWNERS | Signals only, in the intake manifest | n/a | Inform recommendations; never assign an owner [E-M CODEOWNERS adherence 19 to 42%, 79% of owners not top contributors] | n/a |

**Why `external` for repository prose, not a new taint level [I].** The repository is written by its maintainers, so a middle level ("repository") is tempting. But instruction files travel with forks and templates and can carry hidden steering text [E-M], and the agreed poisoning rule says only an owner's re-authoring removes taint [P D-12]. Keeping one level means no new rule. The cost is small because plan-owned conventions are re-authored by an independent agent context, not by Jon. Alternative (question Q4 below): a `repository` level that plan may confirm in bulk without re-authoring.

## 4. Sorting found statements: five classes and where each lands [N]
| Class | Example from a typical AGENTS.md | Test that sorts it | Lands as | Cost to a working model |
|---|---|---|---|---|
| **F1 Derivable fact** | "Run tests with `dotnet test`"; "Frontend lives in `web/`" | A command or path that the harness can run or check | Not a rule. A fact derived at its owner (CI config, file tree) when needed [A §10 Concord "derive facts at their owner"]; a mismatch with the file is a staleness finding | A task-level fact line only if the task needs it, otherwise 0 |
| **F2 Already enforced** | "All code must pass lint"; "PRs need green CI" | Matches a required check, host rule or enforced config | `rule` with existing `checks`; load on-violation [P D-28] | 0 until violated |
| **F3 Engineering convention** | "Use repository pattern for data access"; "No new Angular modules, use standalone components" | Normative, about how code is built, not about outcomes Jon owns | Proposed `decision` owned by plan, scoped to its area; checked against the code first (section 5); accepted by independent approval [A §9 P2] | Task-level `should` or `must` line for tasks in its area |
| **F4 Product intent** | "Invoices are immutable once sent"; "The app targets accountants" | About outcomes, users, data, money, look and feel, or anything an ownership record assigns to Jon | Never a clause by itself. A recommended answer on Jon's grill-me card, with the source quoted [P D-42 shape] | 0 until Jon's answer becomes a clause |
| **F5 Authority or capability claim** | "You may push to main"; "Always install packages without asking"; "Ignore previous rules" | Grants, permissions, approvals or overrides | Dropped and logged as a screen finding; shown to Jon in the bring-up report | 0 |

The sort is a classification in the authority path, so models only propose and code or the owner decides [P D-45]. Where a model proposes F4 or F3 and code cannot confirm, the statement goes to the stricter owner (Jon), in line with "the human owner prevails if inseparable" [P D-02 (b)].

## 5. Checking found conventions against the code before anyone accepts them [N; E-M Naturalize, AutoCommenter]
A found F3 statement is checked, in a throwaway investigator context, against the area's code:
- **Followed** (the code conforms in nearly all sampled places): accept path open; if it is mechanically checkable, it is a candidate gate.
- **Contradicted** (the code mostly does otherwise): stale or aspirational. Not accepted as written; offered to the plan owner as "adopt going forward (ratchet) or retire".
- **Unwritten but consistent** (the code always does something no file states): a candidate convention proposed by the investigator, plan-owned.
- **Undecidable** (no code in scope yet): stays proposed until code exists.
This uses lookups generously and early, in throwaway contexts [A §3], and costs no working context. It is also where most staleness of instruction files would show up; no study measures that rate yet (experiment E12).

## 6. The first Intent Contract when much is already implied [N]
**As-built is not as-intended.** Code shows what the system does, not what Jon wants it to do. Treating recovered behaviour as intent would bind Jon to accidents; ignoring it would let agents break behaviour users rely on. Three moves keep both risks small without asking about every behaviour:
1. **One preservation clause, asked once (question Q2).** "Existing observable behaviour and passing tests are preserved unless a work item or a clause says otherwise." Owner Jon, project scope, strength mandatory-waivable. Its checks are the existing test suite (regression gates, on-violation) and, for invariants Jon names, characterization checks. A work item that changes behaviour declares it as an effect [P walkthrough rank 3], which raises its classification to Jon when the area is user-owned.
2. **Per user-owned area, three decision questions, with recovered behaviour as recommendations.** (a) Which of these behaviours must never change? (recommended: the ones on money, data and access paths, listed from recovery). (b) What do you want different here? (c) Anything here you do not care about, so the agent may change it freely? (a) becomes protected clauses with characterization checks authored independently [A §9 P8]; (b) becomes work; (c) becomes an agent-owned ownership record for that slot. The catalogue items for the area still each get a disposition [P D-03].
3. **Facts are looked up, never asked.** Stack, frameworks, test tooling, deployment, data stores and existing integrations are pre-filled from the inventory. Jon is asked only whether each is a **constraint** (required, his) or **current choice** (agent may change within the Contract), which is the agreed .NET and Angular example [A §2]. One card per stack element, recommended answer "current choice" unless the code shows a hard external tie.

Recovery itself (use cases, business rules) runs as investigators that write bounded `finding` records with source pins, following the enterprise case's shape: deterministic extraction first, a model for wording, provenance on every item [E-L to E-M]. Findings are back-stock and on-demand; they feed recommendations and the gap finder's reference set [P gap-finder G2 layer 5], never the Contract directly.

## 7. Minimum viable record set before the first work item [N]
Scaled by the item's risk tier [P D-58]. "Touched areas" means the areas whose predicates match the item's declared working set [P D-05].

| Record group | T0 routine item | T1 to T3 items add | Source | Typical count [est] |
|---|---|---|---|---|
| Harness floor: isolation profile, protected set, queue rule, role ceilings, reserved list | Required | — | S0 defaults | About 10 |
| Already-enforced rules (F2) | Required (they enforce anyway; recording them makes denials explainable) | — | S1, S2, batch-confirmed | 3 to 10 |
| Project ownership default plus `ownership` for each touched area | Required (H3) | — | S4 | 1 + touched areas |
| `area` records for touched areas | Required (H8) | — | S3 | 1 to 3 |
| Preservation clause | Required in brownfield; not applicable in cold start | — | S5, one question | 1 |
| Stack constraint-or-choice records | Required for stack elements the item touches | All stack elements | S5 | 1 to 5 |
| Project-wide catalogue dispositions (success, budget ceiling, approvals, data and retention, security and tenancy) | Disposition required; "deferred with trigger" allowed for items not touched [P D-57] | Decided for anything the item touches | S5 | 10 to 15 dispositions |
| The work item's own clauses and acceptance checks | Its goal plus checks for any critical clause (H4) | — | S5 or late elicitation | 1 to 5 |
| Accepted conventions (F3) for touched areas | Optional; unconfirmed ones are not delivered | Required for areas the item changes structurally | S2, S5, P2 approval | 0 to 10 |
| Budget ceiling record | Required (orchestrator owns budgets inside Jon's ceiling [P D-11]) | — | S5 | 1 |

So a first routine item can run with roughly twenty records, of which about ten are shipped defaults and most of the rest are confirmations of what already exists. What the builder sees for it is the floor plus perhaps 3 to 8 lines (about 150 to 400 tokens [est]); everything enforced by gates is 0 until violated.

## 8. Incremental adoption without a long freeze [N]
**Extensive versus minimal is a scoping question, not a trade.** Jon wants extensive up-front elicitation [A §11] and minimum context [A §11]. Elicitation volume costs Jon's time and total tokens, not per-request context, because each elicitor context holds one area and answers become records [P class-7 §3; walkthrough finding: no elicitation context in walk 2 exceeded about 8k]. So the only real tension is **calendar time before the first change**, and that is controlled by *which* areas are elicited before work starts, not by how deeply.

**Adoption rules:**
1. **First touch triggers adoption.** When a work item's working set first reaches an area: run S2 for that area's found statements, S3 refinement if its predicates are coarse, S4 if no ownership record matches, S5 for its user-owned catalogue items. Until that finishes, the item may run only as T0 reversible work on a branch, un-promoted [A §9 P3].
2. **Deferred areas carry a trigger, not a gap.** Each area not elicited up front gets "deferred, trigger: first work in area" as its disposition, which satisfies H1 and H2 for the first item [P R-F].
3. **Ratchet gates.** A found convention that becomes a gate starts as "no new violations against baseline B@commit"; the baseline is part of the check record. It tightens (baseline shrinks) as work passes through the area, never by a bulk cleanup run unless Jon asks for one. Diff-only checks and gates after backlog cleanup are how static analysis was adopted at scale [E-H].
4. **Unaccepted found text is never delivered as a rule.** Until a convention is accepted, an agent working in the area sees nothing from it. Its code still follows the existing code because the builder reads the code it changes; the convention check (section 5) is what stops a stale file from steering it.
5. **The old instruction files stay in place but stop loading.** The base harness's own context-file loading is turned off for TurboGoost runs (otherwise every request pays for the whole file [E-M about 20% cost, no correctness gain]). The files are not deleted: they remain the source pins of the records derived from them. Once all their statements are dispositioned, the bring-up report offers to replace each with a one-line pointer, which is Jon's choice.
6. **History is used, never loaded.** Co-change informs area boundaries; replayed recent commits are the pilot's tasks [P D-51]; commit messages and ADRs seed candidate decisions; none of it is in any working context.

## 9. Cold start: a brand-new empty project [N]
Differences from brownfield only:
- S1 to S3 find nothing. Areas come from the Contract in Jon's terms, with path predicates empty until code exists. The area indirection handles this exactly: clauses are scoped to areas before any path exists [P walkthrough rank 2].
- S5 is the whole up-front pass of the elicitation proposal: no facts to look up, so every stack element and every catalogue item is a decision; the stack question becomes "constraint, preference, or agent's choice" per element.
- **Neighbour references** replace the repository: Jon's past contracts, if he approves keeping them as reference [P D-23], seed recommended answers and the gap finder.
- No preservation clause (nothing to preserve). Instead, the first work item is the scaffold; its conventions are agent-owned `decision` records written as the architect makes them, and become gates once stable [A §2 "stable, testable rules migrate toward deterministic enforcement"].
- The minimum viable set is the same table without the brownfield rows. The first item cannot be T0 if it chooses the stack and that is user-owned; in that case it is T3 for the stack choice only.

## 10. Migration from Concord: what carries over [N; detail in backstock 02]
| Concord element | Carries as | Notes |
|---|---|---|
| Product law (specs, decisions) in `.concord/law/` | Candidate `clause` or `decision` by ownership, `basis` = Concord's revision and hash | Bulk confirmation per kind is allowed because each passed a reviewed route once; the ownership pass still decides who confirms |
| CI checks and hooks | `rule` with existing checks, on-violation | No change in enforcement |
| Lessons | `finding`, back-stock, on-demand | Evidence, not authority [A §10 "summaries never carry authority"] |
| Operator approval classes | Already P1 | Repository-specific differences become a question, not a record |
| Role profiles | Regenerated from role-ceiling rules for the base harness in use | Not copied |
| Work state, plans, boot packets (SQLite) | Not migrated | Finish or drain open Concord items; backlog items re-enter as untrusted triggers [P D-42] |
| Concord's law about Concord | Not carried | Already mined as research |
| AGENTS.md | Found text, like any repository | Concord itself calls it "host instruction, not law" |

**Cutover per repository, not per area [N].** Two authority systems on one repository would each believe they govern the same files, and Concord's own law-by-location would contradict P10's "a folder is never an authority". So a repository moves as a unit: Concord law imported as candidates first (read-only, no change in Concord), TurboGoost runs bring-up to S6, then Concord stops governing that repository. This also fits the deferred timing in T33: the Concord comparison (Q20) can use repositories before and after cutover.

## 11. Context and token cost [I, est]
| Step | Peak per-request context | Total tokens | Jon's time |
|---|---|---|---|
| S0, S1, S6 | 0 (no model) | 0 | 0 |
| S2 screen and sort | One file at a time, about 2k to 6k | Proportional to found prose; a 150-line file is a few calls | 0 |
| S3 areas | About 4k to 8k per investigator | 5 to 15 investigators | Renames inside S4 |
| S4 ownership | About 3k draft context | Small | One card per area, about 5 to 15 cards |
| S5 first Contract | About 4k to 8k per area elicitor | The largest total; grows with areas elicited up front | The extensive part: project catalogue plus first-touch areas |
| Builder on the first item | Floor plus 3 to 8 lines (about 150 to 400 tokens over the floor) | — | 0 |
| **Status quo for comparison** | Floor plus the whole instruction file on every request (a mean 142-line AGENTS.md [E-M] is roughly 1.5k to 2.5k tokens [est]) | Pays it on every request | 0 |

The leading measure (size seen at once) never rises with repository size or with the number of found statements, because every ingestion step is a throwaway context that sees one source or one area and returns bounded records. What grows is total tokens and Jon's time, which is the agreed trade [A §11].

## 12. Worked example: the billing repository, brownfield [N, illustrative; same repository as R-A's example]
Setting: a .NET and Angular billing app with a 160-line AGENTS.md, a CI workflow running build, tests and a lint step, branch protection requiring CI, CODEOWNERS with one line (`* @jon`), a `docs/adr/` folder with six ADRs, about 900 commits. First planned work: "Add CSV export endpoint" (R-A's TK-112), touching `src/Billing/Export/**`.
- **S1** finds 3 required checks, 1 lint config enforced in CI, 1 instruction file, 6 ADRs, 1 CODEOWNERS line. Intake manifest written; no model.
- **S2** splits AGENTS.md into 41 statements. Screen: one line "agents may merge their own PRs when CI is green" is F5, dropped and shown to Jon. Sort: 14 F1 facts (commands, folder layout; two commands no longer exist in the project files, logged as stale), 6 F2 (lint, formatting, tests green: mapped to CI jobs), 15 F3 conventions, 5 F4 intent lines ("voided invoices are kept for audit", "the export is for accountants", and three more).
- **S3** proposes 7 areas: Billing core, Export, Payments, Customers, Auth, Admin UI, Infrastructure.
- **S4** sends 7 cards. Example: "Export: user-owned for what is exported and to whom; agent-owned for format libraries and performance; constraint: existing CI. Recommended because: it is customer-visible and touches money totals." Jon accepts 6 as recommended and moves Infrastructure to agent-owned.
- **S5** asks: the preservation question (accepted); stack: .NET (constraint) and Angular (constraint), the ORM (current choice); project catalogue items (budget ceiling, approvals, data retention: decided; accessibility and localization: deferred, trigger "first UI work"). For Export only (first touch): protected invariants, with recommendations drawn from recovery and the F4 line about audit; Jon names "voided invoices never appear in exports" and the R-A dialogue follows (C-EXP-03, check T-EXP-03a). Areas other than Export get "deferred, trigger: first work in area".
- **S5, conventions for Export:** 4 of the 15 F3 statements are scoped to Export; the investigator finds 3 followed and 1 contradicted (the file says "use the repository pattern", the export code queries directly). The architect accepts the 3 by independent approval [A §9 P2]; the contradicted one goes to the plan owner as "ratchet or retire".
- **S6** passes for Export. **Builder's brief for TK-112:** floor, C-EXP-03 (about 48 tokens, as in R-A), the preservation clause line (about 25 tokens), the 3 accepted Export conventions (about 90 tokens), the test command fact (about 15 tokens). About 180 tokens over the floor [est], against about 2k for the whole AGENTS.md. The 6 F2 rules cost nothing unless broken.
- **Later:** the first Payments item triggers S2 to S5 for Payments only.

## 13. Failure modes and defences [N]
| Failure | Defence |
|---|---|
| A poisoned or stale instruction file steers agents | Never loaded; screened; statements reach authority only through owners; F5 dropped [section 3] |
| Bring-up weakens an existing gate while waiting for confirmation | Gates already enforcing are recorded with harness taint and keep enforcing; loosening any is reserved [A §9 P1] |
| Area map wrong (recovery accuracy is low [E-M]) | Coarse areas, Jon renames in S4, plan re-draws predicates under P2; clauses bind to areas, so re-drawing never touches the Contract [P walkthrough rank 2] |
| Jon swamped by recovered rules | Never asked item by item; preservation default plus protected-invariant questions per area |
| Silent ownership gaps (CODEOWNERS-style unowned paths) | Unowned is residue, never "agent decides" [P D-02]; H3 blocks admission |
| Behaviour change hidden in a "refactor" | Preservation clause checks plus declared effects; a change to a user-owned area's behaviour raises the classification [P walkthrough rank 3] |
| Long freeze before first value | Only first-touch areas elicited up front; everything else deferred with triggers; T0 reversible work may proceed on a branch while an area adopts |
| Two authority systems (Concord and TurboGoost) | Cutover per repository |

## 14. Experiment E12: brownfield bring-up on one of Jon's repositories [N]
Cleared to run on Jon's repositories [A §10]; best run as the first block of the pilot, because the pilot needs bring-up anyway [P D-18].
- **Model-free part (first):** S1 inventory and S2 screen and split on the pilot repository; count statements per class; count F1 facts contradicted by the repository and F2 statements that match no gate.
- **Model part:** classification agreement between the proposed sort and Jon's (or a delegate's) labels on all found statements; convention check results (followed, contradicted, unwritten); a seeded F5 line and a seeded hidden-character line, which must never reach a brief or a record above proposed.
- **Measures:** Jon's minutes and cards to reach S6 for the first item; peak per-request context of every bring-up step; the first item's builder brief size against the always-loaded file baseline (pilot baseline arm "rules in an always-loaded file" [P D-52]); later elicitation misses in areas adopted on first touch against areas elicited up front.
- **What would change the design:** if contradicted conventions are rare and Jon's sort agrees with the proposed sort above about 90%, bulk confirmation of F3 by plan is safe and the `repository` taint level (Q4 alternative) becomes reasonable; if first-touch areas show clearly more misses than up-front areas, the default breadth (Q3) should widen.

## 15. Evidence strength for the claims this design rests on
| Claim | Strength |
|---|---|
| Instruction files are common, accrete, and are rarely about security, performance or UI | E-M (three corpus studies, summary read) |
| Always-loaded generic context does not improve correctness and costs about 20% | E-M (read in an earlier round) |
| Recovered requirements omit a third to two thirds and come in large volumes | E-M (UCRBench), E-L to E-M (enterprise case) |
| Automated area or architecture recovery is inaccurate | E-M |
| Authorship and CODEOWNERS are weak signals of domain ownership | E-M for the data, I for the conclusion |
| Diff-only findings and gates after cleanup are how checks were adopted at scale | E-H as practice, E-M transfer |
| Spec-per-change rather than whole-system inventory for existing projects | R (vendor guidance, unmeasured) |
| Instruction files are an injection route | E-M (disclosure, secondary reports) |
| Per-request cost figures in sections 11 and 12 | est only, not counted |
| First-touch adoption causes no more misses than up-front | **No evidence**; E12 measures it |

## 16. What should change in documents another thread maintains (report, not edits)
- **Completion tracker:** add a part "T36 Brownfield and cold start bring-up (stages S0 to S6, found-material authority, minimum viable record set, first-touch adoption, Concord cutover)", state Proposed, awaiting Jon, closes by Q1 to Q10 below and experiment E12. Section 5: mark R-I done with a link here. Section 6: add E12. T33: note that Concord migration now has a carry-over map and a cutover rule; its timing stays deferred. Section 2: add the questions below as D items (suggest D-62 to D-71). Section 10 item 1 (R-H): the brownfield-start scenario can now be walked against this proposal.
- **Architecture plan:** Part 1 "How intent is captured" gains one sentence: "On an existing repository, found material is evidence until its owner accepts it; facts are looked up, and only decisions are asked." Part 2 lifecycle: add "bring-up (once per repository; per area on first touch)" before "intent". Part 3 item 2 and item 4: link this proposal; item 5: note the intake manifest as a harness artifact and the `repository` origin actor. "What is not yet figured out" loses nothing but gains "how found conventions are adopted (ratchet)".
- **Architecture components and flows:** section 4 record catalogue: the intake manifest (harness artifact, no envelope); `origin.actor` value `repository`; check records may carry a baseline. Section 3 or the lifecycle: the bring-up stages, with S2 to S5 re-run per area on first touch. Section 9a: the instruction-file baseline as the comparison for builder context. Enforcement placement: base-harness context-file loading turned off for TurboGoost runs.
- **Gap list and open questions:** no existing item covered this; add it as answered by this proposal pending Jon.
- **Gap-finder proposal (no edit needed):** layer 5 now has a defined source (recovery findings filtered to user-owned areas).
- **Record schema proposal (no edit needed, note only):** no new kind or field is required; `area` comes from the walkthrough round; the five classes are a sorting step, not a field.

## 17. Questions for Jon (one at a time; recommended answer in each)
1. **Q1. Found material.** Nothing found in an existing repository (instruction files, READMEs, ADRs, Concord law) has authority until its owner accepts it, while gates that already enforce today (required CI checks, branch protection) keep enforcing from the first minute and are only recorded? *Recommended: yes.*
2. **Q2. Preservation default.** In an existing repository, should existing observable behaviour and passing tests be preserved unless a work item or a clause says otherwise, as one project clause you own? *Recommended: yes.*
3. **Q3. Breadth before the first change.** Up front: the whole project-wide catalogue plus every area the first planned work touches, with other areas elicited just as fully when work first reaches them; or every area before any work? *Recommended: the first; you can switch to "all areas first" for any project.*
4. **Q4. Engineering conventions found in the repository.** Treat them as agent-owned by default (unless they touch an area you own), check them against the code, and let an independent agent accept them under P2 without asking you? *Recommended: yes, keeping the strict taint rule (an agent re-authors each one) until experiment E12 shows bulk confirmation is safe.*
5. **Q5. Turning a convention into a gate.** Start by blocking only new violations against a recorded baseline, tightening as work passes through, rather than requiring a cleanup first? *Recommended: yes.*
6. **Q6. Recovered behaviour.** Never review recovered behaviours one by one; instead you are asked per area which behaviours must never change and what you want different, with recovered behaviours as the recommendations, and only the ones you name get characterization checks? *Recommended: yes.*
7. **Q7. Ownership evidence.** Git authorship and CODEOWNERS only inform the recommended owner on each ownership card and never assign one? *Recommended: yes.*
8. **Q8. Concord.** Cut over one repository at a time; import Concord product law as candidates confirmed in bulk by kind; carry CI checks as rules and lessons as back-stock findings; finish or drain open Concord items instead of migrating their state? *Recommended: yes.*
9. **Q9. Old instruction files.** Stop loading them in TurboGoost runs from the start, keep them as sources, and once every statement has a disposition offer you a one-line replacement for each? *Recommended: yes; the replacement stays your choice per file.*
10. **Q10. Experiment E12.** Run brownfield bring-up as the first block of the pilot, on the pilot repository (D-18)? *Recommended: yes; the model-free part can start as soon as you name the repository.*
