# Minimum record schema, scope inheritance, writer table and Contract testability (round R-A)

**Status: proposal for Jon, not an agreement.** Closes, if approved, completion-tracker parts T08 and T14 (the J3 half) and joins J3 and J18; answers open question Q01 and the "minimum fields" test of hypothesis H05. No technology, storage engine or file syntax is selected: the `key: value` notation below is for reading only (syntax is T32, deferred to implementation). omp.sh is not assumed anywhere in this document.
**Labels:** **[A]** agreed (principles file, section cited), **[P]** proposed elsewhere and awaiting Jon (file cited), **[N]** new proposal in this document, **[H]** hypothesis, **[E-H/M/L]** external evidence and its strength, **[I]** my inference, **[est]** a size estimate at 4 characters per token, not a tokenizer count.
**Evidence:** new precedents in [backstock/research/record-schema-precedents/](../../backstock/research/record-schema-precedents/README.md); earlier rounds in [gap-research/02](../../backstock/research/gap-research/02-schema-promotion-governance.md) and [governance-mechanics/01](../../backstock/research/governance-mechanics/01-schema-inheritance-and-mandatory-set.md). Elements (not practice [A §12]) taken from Charcoal (decision `replaces` chain with a stable key, quoted wording, requirement plus observable check, finding references by id and version that go stale) and Concord (cite by revision, references carry no authority, authority by location plus a reviewed route).

## 0. The answer in one paragraph
Every governing record carries **one small envelope of eleven authored fields and two harness stamps**; everything else the agreements ask for is **derived by plain code** from those fields, never stored and never written by an agent. The five governance dimensions map onto the envelope as follows: authority is `owner`; scope is `scope`; enforcement is read from the kind of `checks` the record links to; durability and change control are computed from kind, status, scope and strength. The retention and load tiers are computed too, and load gains a fourth class, **on-violation**, for automated rules that reach an agent only as a denial message. A model never sees the envelope. It sees a **one-line projection** of about 25 to 50 tokens for each record whose scope matches its task, and a delivery manifest records `id@rev` for each line outside its context. The worked example (section 6) follows one elicited answer from Jon to an accepted Contract clause, then to an independent acceptance check, then into a builder's brief, where it costs about 48 tokens. The stored records behind that line are about ten times as large, and the model never sees them.

## 1. What the schema must carry (all agreed) and the test each field must pass
| Must carry | Source |
|---|---|
| Version stamp, owner, status (proposed, accepted, superseded, rejected), supersedes pointer, provenance; supersede, never edit; work records the Intent version it was checked against | [A §9 P7] |
| Rule strength (advisory, mandatory-waivable, mandatory-fixed), separate from the enforcement mechanism | [A §9 P7] |
| The five independent dimensions: authority, durability, enforcement, scope, change control | [A §4] |
| Promotion stages (task-local proposal, validated candidate, owner-accepted durable); durability derived, not stored; stale withheld by default | [A §9 P8] |
| Folder as a scope predicate and home, never an authority; role ceilings outside the agent's reach; the task declares its working set | [A §9 P10] |
| Mandatory constraints applied deterministically by scope, not by semantic search | [A §6] |
| Minimum per-request context as the leading measure; never compress away exceptions or qualifiers | [A §11, §7] |
| Origin taint that summaries cannot launder; retention and load tiers; clause ids | [P round 8: D-12, D-09b, D-06] |

**Test for each field [N]:** a field stays only if a named mechanism breaks without it and it cannot be computed from other fields. Fields that only describe (title, tags, authors, dates, rationale) are cut, following the line OPA's annotations draw between fields that change behaviour (`scope`, `entrypoint`) and fields that only document [E-M, research 01 §2].

## 2. The envelope [N]
### 2.1 Authored fields (set by the writer, changed only by superseding)
| # | Field | Holds | What breaks without it | Notes |
|---|---|---|---|---|
| 1 | `id` | Stable key, kept across revisions (for example `C-EXP-03`) | Clause-level stamps (D-06), the manifest's set-equality check, citation, supersession | This is the clause id that D-06 asks for |
| 2 | `kind` | One of the kinds in section 4 | Writer checks (who may write what), store routing, which derivations apply | Could be implied by the home folder; kept explicit so that moving a file cannot change what it is |
| 3 | `statement` | The normative text, one or two sentences, quoted binding wording where Jon's words bind | Nothing to deliver or check | Rationale is not here: it lives in the answer record or change metadata [A §5] |
| 4 | `owner` | Who may accept, change or waive it: `jon`, a role (`architect`), `plan` (agent domain), `harness`, `org` | Change control, waivers [A P4], conflict escalation, the ownership lookup for Contract-silent choices [A §11] | Authority dimension. Policy is a record with an owner, not a class [A P6] |
| 5 | `scope` | `at` (a node in harness > project > feature > task) plus `when` selectors: paths, roles, events, decision kinds | The mandatory-set function M(task); the ownership lookup for decisions that touch no path (spend, look and feel) | Explicit even when the home folder implies it, because a moved file must not silently change which tasks it binds [I]; a lint checks home and scope agree |
| 6 | `strength` | advisory, mandatory-waivable, mandatory-fixed | Waiver rules, fail behaviour, precedence (section 3) | Governing kinds only [A P7] |
| 7 | `status` | proposed, candidate, accepted, superseded, rejected | Withholding stale or unaccepted records [A P8]; the promotion gate | **Folds P8's stages into P7's status** by adding `candidate`; set only by the gate (section 4). See question Q2 |
| 8 | `supersedes` | `id@rev` of what this replaces | Rollback and history when a record replaces a *different* id (a merge or split of clauses) | Same-id revisions supersede implicitly (`id@rev-1`), so it is usually empty |
| 9 | `slot` | A key naming what the record decides (for example `export.invoice-status-filter`) | Deterministic conflict detection (same slot, overlapping scope) and nearest-wins overrides; without it conflicts need a model pairwise check (round 8 B3: whole-document detection near chance) [E-M] | Optional. A record with no slot can only add, never override. The slot's owner is the rule's owner (D-12) |
| 10 | `checks` | Links to check records that verify it (OSLC's `validatedBy`) | Contract testability (J3), acceptance compiled from the Contract [A P8], and the enforcement dimension, which is read from it (2.3) | Optional. Empty means judgment-enforced |
| 11 | `basis` | `id@rev` list of what this was derived from or checked against | Stale detection [A P7], clause-level invalidation (D-06), taint derivation, rebuildable synthesis (D-09b), Charcoal's finding-staleness block | PROV's derivation and SLSA's `materials` in one field [E-H format]. Required on derived kinds, optional on authored rules |

### 2.2 Harness stamps (written only by harness code, never by an agent or a model)
| Field | Holds | What breaks without it |
|---|---|---|
| `rev` | Revision number per `id`, incremented on each supersede; the manifest and event log also store a content hash of each `id@rev` | Version stamp [A P7]; "cite by revision, never a moving document" (Concord K2) |
| `seq` | Store-wide sequence number written by the record store on every accepted write, alongside `rev` (added after the piece-contracts round R-C) | Watermarks: a brief, classification or M(task) built "as of W" can be checked for records that started matching its scope after W, which no `id@rev` check sees |
| `origin` | `actor` (Jon through the ask tool, a role and run, a tool or CI job, or an external source), `source` (pointer to the answer, finding or document it came from), `taint` (section 2.4) | Provenance [A P7]; poisoning defence (D-12); the end-of-work report, built from records [A §3] |

The pattern is SLSA's: the builder's identity is set by the platform, not by the build [E-H format, research 01 §4].

### 2.3 Derived, never stored (computed by plain code from the envelope)
| Property | Derivation [N] | Agreed basis |
|---|---|---|
| **Enforcement** (automated, independently verified, judgment) | From the `checks` links: any check run by a gate before the effect (CI, host rule, pre-tool hook) means automated; a check run by the fresh-context verifier means independently verified; none means judgment | [A §4]; OSLC puts verification on links, not attributes [E-H] |
| **Durability** (persistent, current until revised, task-specific) | `scope.at` is a task means task-specific; accepted and mandatory-fixed at harness or project level means persistent; otherwise accepted means current until revised | [A P8: derived] |
| **Change control** | A fixed table, not a field: kinds `clause`, `ownership`, `check` (protected set), or strength mandatory-fixed, are reserved to Jon through propose-amendment [A P1, P8]; `plan`-owned decisions go through an independent agent approval plus a deterministic gate [A P2]; harness or org rules go through their owner's reviewed change, and are non-waivable below their level [A P4]; task-scope advisory records belong to the task | [A §4, P1, P2, P4] |
| **Effect** (constraint or default) | Mandatory means constraint (union along the scope chain; restrictions compose strictest-wins); advisory means default (nearest wins per slot) | governance-mechanics/01 [E-M] |
| **Retention** (long-term or back-stock) | Accepted or candidate governing records are long-term; superseded and rejected are back-stock; answers, findings and research are back-stock; synthesis is long-term only while labelled non-authoritative and its `basis` lists what it derives from | [P D-09b] |
| **Load** (always, task, on-demand, **on-violation**, never) | Section 5 | [P D-09b], plus on-violation [N] |
| **superseded_by**, **stale** | Inverse of `supersedes`; a record is stale when any `basis` entry has a newer accepted rev or is superseded or rejected. An output built from a scope query (a brief, M(task), a classification) is also stale when any record accepted after its watermark `seq` matches that query: the phantom case, which `basis` alone misses. The watermark and query live in the manifest or a sidecar, not in the envelope ([piece-contracts proposal](piece-contracts-and-stamp-consistency-2026-12-11.md) section 7) | [A P7, P8] |

### 2.4 Taint, derived but stamped [N, building on P D-12]
Values in order: `owner` (written or confirmed by the human or role that owns the slot), `harness` (deterministic code over trusted inputs), `agent` (a model over trusted inputs), `external` (anything with outside content in its inputs or basis: web pages, third-party text, untrusted tool output). Taint = the highest value among the record's own inputs and its `basis`, as CaMeL computes over its dependency graph [E-M mechanism, L transfer]. Two rules make it unlaunderable: (1) only harness code writes `origin.taint`; (2) taint falls back to `owner` **only** when the owner authors or confirms a new revision through the gate. That is round 8's "owner re-authors" rule; the basis is kept so that revoking a source still flags the record. The stamp is a cache of the derivation, kept so that delivery never walks the graph.

### 2.5 What was cut and why
| Candidate | Why cut |
|---|---|
| Durability, enforcement mechanism, change control as fields | Derived (2.3). Storing them adds a way for an author to contradict the derivation |
| Stage (separate from status) | Folded into status with `candidate` (Q2) |
| Effect | Read from strength |
| Retention and load as stored fields | Derived. Kiro, Cursor and Agent Skills store a load class that the author sets [E-M]; deriving it removes a way to mis-tier a rule |
| `superseded_by` | Inverse pointer, computed |
| Title, tags, description, keywords | Describe without changing behaviour; the on-demand index derives what it needs |
| Rationale, alternatives, consulted, informed (MADR) | Back-stock through `origin.source` and commit metadata [A §5]; never delivered |
| Created and updated dates | In the event log and version control |
| Priority | Ranking under the brief cap is computed: mandatory before advisory, nearer scope before wider |
| Review trigger (`review_when`), expiry | Kind-specific: `expires` lives only on waivers; `review_when` is an optional extension, not minimum |
| Verification method | The check's own kind (gate, acceptance, judgment) |

## 3. Scope inheritance [N, building on governance-mechanics/01 §3.1]
1. **Chain.** harness > project > feature > task. A task inherits from every ancestor. Paths nest inside a node: a selector `src/Billing/**` is narrower than `src/**`.
2. **Mandatory records compose by union.** A narrower scope may add constraints, never remove them. Removal is a `waiver` record written by the rule's owner, with target `id@rev`, scope, reason and `expires` [A P4]. A harness-level rule marked non-waivable cannot be waived at project level [A P4].
3. **Advisory records resolve nearest-wins per slot.** A record with no slot never overrides anything.
4. **Same slot, overlapping scope, two accepted mandatory records with different statements** is an error routed to the owners. It is never resolved by recency or by an agent [A §4; P class-7 §2]. A narrower mandatory record that reuses a wider record's slot needs the wider owner's acceptance at the gate, because "tightens" versus "loosens" is not decidable by code.
5. **Role** is a `when` selector (for example `roles: [architect]`). Role ceilings themselves are harness-owned rules in an operator location the agent cannot write [A P10].
6. **Folder** gives a record its home and a default path selector, but the scope is written out and linted against the home (2.1, field 5) [A P10: never an authority].
7. **Task working set** is declared on the task (run state, outside the envelope) and checked against what is touched [P D-05]. Touching outside the set recomputes M(task) at the next boundary and blocks if a newly matched mandatory record was not delivered.
8. **Unevaluable predicate** (unknown decision kind, bad glob): a mandatory record is delivered and flagged (fails closed); an advisory record is skipped and logged. Write-time lint rejects most bad predicates first.

M(task) is computed exactly as in governance-mechanics/01 §4.1, with `status = accepted`, not stale, not validly waived, `scope` matched on observable facts only. No model call [A §6].

## 4. Kinds and the writer table (J18) [N]
Records constrain the thing that does not write them (architecture §4). Agents write proposals, findings and evidence claims; the gate and owners write authority; harness code writes stamps and every operational artifact.

| Kind | Drafted by | Accepted (status set) by | Store | Load (derived) |
|---|---|---|---|---|
| `clause` (Intent Contract item, including elicited) | Elicitor from Jon's answers; any agent through propose-amendment | Jon, through the ask tool [A P8] | S1 | task |
| `ownership` (scope and owning domain: user, agent or constraint) | Elicitor in the ownership pass; C3 for an unowned case | Jon | S1 | never (read by C3 predicates only) |
| `answer` (question, recommendation, Jon's verbatim reply, disposition) | Captured by the ask tool itself, verbatim, never retyped by a model | On capture | S1, back-stock retention | never |
| `rule` (policy, gate, role ceiling) | Its owner (harness operator, org, or Jon for project rules) | Owner, through a reviewed change | S2 | always, task or on-violation |
| `decision` (accepted engineering or product decision) | Architect role inside the Contract; owner | C8 with an independent agent approval [A P2], or Jon if reserved [A P1] | S2/S3 | task when scope matches |
| `waiver` | Owner of the target rule | Owner | S2 | consulted by M(task); never delivered |
| `check` (acceptance test, gate, scenario) | Acceptance author in a fresh context that has not seen the implementation [A P8]; the rule owner for gate checks | C8, with the protected-set owner (Jon) [A P8] | protected path | never as text; builders get a pointer |
| `finding` (bounded result of a lookup) | Investigator context | Task-local; durable only when an owner re-authors it [P D-12] | S4 | on-demand |
| `evidence` (test or verification result, bound to commit and `basis`) | C6, CI, tools (harness taint) | Immutable on write | S4 then S6 | never (pointers in rejection payloads) |
| `amendment` (proposed change to an S1 record) | Any agent, through the first-class action [A P8] | Jon | S4 | never |

Operational artifacts (task and working-set record, brief, delivery manifest, event, rejection payload, parked question, end-of-work report) are written only by harness code. They are derived or append-only and do not need the envelope; they reference records by `id@rev`.

**Required fields per kind (minimum).** All kinds: `id`, `kind`, `statement`, `owner`, `status`, plus the stamps. Governing kinds (`clause`, `ownership`, `rule`, `decision`, `waiver`) add `scope` and `strength`. Derived kinds (`check`, `finding`, `evidence`, `answer`) add `basis`. `slot`, `checks` and `supersedes` are optional everywhere. So a governing record is 7 to 10 authored fields plus 2 stamps, which is close to the S1 "working" size in governance-mechanics/01.

## 5. Load classes and what a record costs when delivered [N; tiers from P D-09b]
| Load class | Rule (derived) | Standing cost to a model |
|---|---|---|
| **never** | answers, waivers, ownership, evidence, amendments, superseded or rejected records | 0 |
| **on-violation** | mandatory rules whose check is a gate that runs *before* the effect (pre-tool, host rule, pre-merge) and returns the rule text on denial | 0 until violated; then the denial line (about 30 to 60 tokens [est]) |
| **always** | harness-level mandatory rules enforced by judgment only; kept tiny and capped | each line, every request |
| **task** | accepted mandatory records (and in-budget advisory ones) whose scope matches the task's working set and role, and that are not on-violation | each line, for that task only |
| **on-demand** | findings, out-of-scope decisions, advisory overflow under the brief cap, back-stock | 0 unless pulled through a short index |

Acceptance-checked clauses are **task**, not on-violation, because an acceptance failure arrives after the work is built. Stating the obligation up front is cheaper than a failed loop, and explicit obligations cut hidden-test failures by 47.2% (Onagh and Nayebi, as reported by Charcoal's research) [E-M].

**The projection a model sees.** `[id strength-word] statement` plus, for a clause with checks, the read-only path of its acceptance test. The strength word is `must` for both mandatory strengths (an agent cannot waive either) and `should` for advisory. Owner, scope, rev, basis, origin and slot never appear; the manifest holds `id@rev`. Under the brief cap, advisory lines drop first. Mandatory lines are never dropped or summarized [A §7]: if they do not fit, the task is split or escalated (governance-mechanics/01 §4.4).

## 6. Worked example, end to end: an elicited answer to a check in a brief [N, illustrative]
Setting: a .NET and Angular billing app (the project constraint from [A §4]'s examples). Feature: invoice export. Sizes were counted in characters; tokens are [est].

**Step 1. Ownership pass.** `OWN-billing@1`: scope `feature/invoice-export`, decision kinds `export-content`; owning domain user; owner jon. Agent-proposed with a reason, Jon confirmed (P D-02 shape). This is why the next question is asked at all: the area is in Jon's domain [A §11].

**Step 2. The question, research first.** The elicitor, in a fresh context holding one area, first looks up the code (an investigator finds a `Status` enum with Paid, Voided, Cancelled, CreditNote). It then queues one question from the catalogue item "success and proof" [P elicitation E2], with a recommendation and its consequence [P elicitation §1]. Jon sees it alone (grill-me [A §12]):
> Should exported invoice files include voided invoices? Recommended: no. Consequence: export totals match the ledger.

Jon replies: "No, voided ones should never show up in exports, accountants get confused. But credit notes yes."
The ask tool captures the reply verbatim as `ANS-EXP-004@1` (kind `answer`, owner jon, origin taint `owner`, load never; 486 characters).

**Step 3. Draft clause and ambiguity pass.** The elicitor drafts `C-EXP-03@1` (status proposed) in EARS event-driven form: "When a user exports invoices, the export shall exclude invoices whose status is Voided, and shall include credit notes." Two fresh contexts each translate the draft into a test. One excludes only `Voided`. The other also excludes `Cancelled` and leaves admin bulk exports out of scope. The divergence is a gap signal [P gap-finder: interpretation divergence], so one follow-up question is queued:
> Does "never" also cover Cancelled invoices, and exports run by admins? Recommended: yes to both.

Jon: "Cancelled too. And yes, admins too." The ask tool captures this as `ANS-EXP-009@1`.

**Step 4. Clause, confirmed.** `C-EXP-03@2` supersedes @1 (r1 becomes superseded; it was never accepted). Jon confirms the normalized wording on one card (Confirm or Edit), so his quoted meaning binds and a correction is never read as acceptance (a Charcoal element):
```
id: C-EXP-03            rev: 2 (stamp)        kind: clause
statement: When any user exports invoices, the export shall exclude invoices whose status
           is Voided or Cancelled, and shall include credit notes.
owner: jon              strength: mandatory-waivable           status: accepted (gate, Jon)
scope: {at: feature/invoice-export, when: [paths: src/Billing/Export/**, decision: export-content]}
slot: export.invoice-status-filter                 checks: [T-EXP-03a]
basis: [ANS-EXP-004@1, ANS-EXP-009@1]
origin (stamp): {actor: elicitor run E-12, confirmed by jon; source: ANS-EXP-004; taint: owner}
```
516 characters stored, about 130 tokens [est]. No model ever loads it.
Elicitation does not stop at this clause: it is critical (it changes totals), so the proposed sufficiency condition requires an observable check before Jon can confirm the Contract [P elicitation §1].

**Step 5. The check, authored independently.** An acceptance author in a fresh context sees only the clause records and the project's test conventions, never an implementation [A P8]. It writes `T-EXP-03a@1` (kind `check`, basis `[C-EXP-03@2]`, origin taint `harness`):
> Given invoices Paid A, Voided B, Cancelled C and credit note D in March; when a User and when an Admin export March invoices; then each file lists A and D and neither B nor C.

It also writes the test at a protected path, `tests/acceptance/Billing/ExportExcludesVoidedTests.cs`, read-only to builders. The test's one-line statement goes to Jon in the same grill-me queue for a yes or edit (Q6), then merges through the protected set's owner [A P8]. The clause's enforcement now derives to **independently verified**. If the test is later required in CI on every merge, it derives to **automated**, and no field is edited.

**Step 6. Delivery to a builder.** Task `TK-112` "Add CSV export endpoint" declares the working set `src/Billing/Export/**`, role builder. C2 walks harness > project > feature invoice-export > task and keeps accepted, unwaived, matching mandatory records:
| Record | Load class | In the builder's context |
|---|---|---|
| `C-EXP-03@2` | task | `[C-EXP-03 must] When any user exports invoices, exclude invoices with status Voided or Cancelled; include credit notes. Check: tests/acceptance/Billing/ExportExcludesVoidedTests.cs (read-only).` 193 characters, about 48 tokens [est] |
| Project constraint "Use .NET and Angular only" (owner jon, mandatory-waivable, roles: architect; gate: a CI check rejects new runtimes and frameworks) | on-violation for builders; task for architects | 0 for this builder unless it adds a framework, then a denial line |
| "Changes reach main only through the queue with required checks green" (owner harness, mandatory-fixed, gate: host branch rule) | on-violation | 0 |
| `ANS-EXP-004`, `ANS-EXP-009`, `OWN-billing`, `T-EXP-03a` body | never | 0 |
The delivery manifest logs `C-EXP-03@2` plus the content hash, outside any context, and checks set equality against M(TK-112) [A skeleton D4].
**Cost in context:** about 48 tokens for this obligation, against about 380 tokens [est] for the three records behind it (answer, clause, check), plus the dialogue and research, which also stay out. For scale only [I]: if the elicited Contract grows to 150 clauses of this size, delivering all of it would be about 7,000 tokens per request; scope matching delivers the handful that match.

**Step 7. Verification and merge.** The verifier's context (two-tool floor, about 1.3k [E measured, architecture §9a]) holds the clause line, the check statement (about 130 tokens [est]) and a pointer to the diff, not the builder's reasoning [A P8]. It runs `T-EXP-03a`. The result is an `evidence` record with basis `[C-EXP-03@2, T-EXP-03a@1, <commit>]`. The queue merges it [A §10].

**Step 8. A later amendment.** Jon later says admins should see Cancelled invoices. Through propose-amendment, `C-EXP-03@3` is accepted. By the stale rule (2.3), `T-EXP-03a@1` and the merged increment's evidence become stale, because their basis cites `@2`. The check is re-authored from @3 by a fresh author. The increment is marked needs-verification and re-run [P D-07]; it is not rewritten. Stale records leave default delivery automatically [A P8]. If Jon marks an amendment non-semantic, the amendment record states that @2 and @3 are equivalent, and nothing goes stale (early cutoff, P D-06).

**If Jon had answered "you decide".** No clause is written. `ANS-EXP-004` records disposition `delegated`, and an ownership record for slot `export.invoice-status-filter` names the agent domain. The architect's later choice is an ordinary `decision`, reported at the end [A §3].

## 7. The four standard scenarios on the envelope (Q01's test)
| Scenario | Kind, owner, strength | Scope and slot | Checks, so enforcement | Load | Change control (derived) |
|---|---|---|---|---|---|
| Approved banner design, revisable only with Jon's approval; agents may propose alternatives [A §4] | clause, jon, mandatory-waivable | project, paths `src/app/banner/**` plus the asset; slot `ui.banner.design` | Protected asset path (host rule) plus a snapshot test, so automated | on-violation for edits; the one-line clause is task-level for tasks whose working set includes the banner | Reserved: propose-amendment to Jon. Proposing an alternative needs no exception |
| Library choice, agent-editable within licence, security and compatibility [A §4] | decision, `plan`, mandatory-waivable; basis lists findings | feature or project; slot `lib.dates` | None, so judgment; a licence check gate covers the licence leg | task where the scope matches | Plan route: independent agent approval plus gate [A P2]. Reserved only if observable facts show a licence change [A P1]. A swap writes a new decision with `supersedes`; the old one goes to back-stock |
| CI before merge [A §4] | rule, harness or org, mandatory-fixed | harness; event pre-merge | Host branch rule, so automated | on-violation | Owner's reviewed change; non-waivable below harness [A P4] |
| Required .NET and Angular, user-governed [A §4] | clause, jon, mandatory-waivable | project; roles architect, builder; slot `stack.runtime` | CI framework gate, so automated for builders | task for architects, on-violation for builders | Reserved to Jon; waiver possible by Jon, scoped and expiring |
All four fit the envelope with no extra field. The banner and library cases show the same kind of thing owned by different domains, which is the agreed point that ownership is by responsibility, not type [A §11].

## 8. Evidence strength
| Claim | Strength |
|---|---|
| Field families required | Agreed [A P7, P8, §4] |
| Load classes exist in practice (always, path, description, manual) | E-M (three vendor or spec docs) |
| Verification as links, not attributes | E-H for the standard (OSLC), M for transfer |
| Derivation plus platform-set builder identity as provenance | E-H format (SLSA), M transfer |
| Taint over a dependency graph | E-M mechanism (CaMeL), L for record stores |
| Explicit obligations help (delivering clause lines) | E-M, second-hand through Charcoal |
| Models comprehend a one-line projection better than records | **No evidence either way** [E gap]; to test in experiment E2/E1 |
| Token sizes | [est], 4 characters per token, not tokenizer-counted |

## 9. What should change in documents another thread maintains (report, not edits)
- **Completion tracker:** T08 and J18 move from "needs research" to "proposed, awaiting Jon", pointing here. J3 likewise (the worked example is section 6). T14's "J3 needs a worked example" is done. Add the questions in section 10 as D-25 to D-32, or fold them into D-06 and D-09b. In section 5, R-A is done.
- **Architecture plan, Part 3 item 5:** "Schema fields and inheritance [O Q01]" becomes [P] with a link here.
- **Architecture components and flows, section 4:** the line "Which fields every type needs is [O]" should point here. The record table gains `answer`, `check` and `finding` as kinds. Section 9a's "What is in an agent's context" table gains the on-violation class.
- **D-09b (tier line):** add on-violation as a fourth load value, and make "never" explicit.
- **D-06:** clause ids are the `id` field; the stamp is `id@rev`.
- **Open questions:** Q01 answered by this proposal (pending Jon). Q10 is partly answered by section 6's acceptance route.
- **Hypotheses H05:** the minimum-fields test is specified (section 7 and experiment notes below); promotion conditions stay as P8.
- **Experiments:** add to E2 (rule-delivery completeness) a lint arm that catches records with unresolvable scope, and record per-request size with one-line projections against full-record delivery. Add to E1 a count of how many clauses needed a follow-up from the divergence pass.

## 10. Questions for Jon (one at a time; recommended answer in each)
1. **Q1. The envelope.** Adopt eleven authored fields (id, kind, statement, owner, scope, strength, status, supersedes, slot, checks, basis) and the harness stamps (rev, origin with taint, and the store sequence `seq`), with everything else derived? *Recommended: yes.*
2. **Q2. Stages and status.** Fold P8's three promotion stages into P7's status by adding one value, `candidate` (proposed, candidate, accepted, superseded, rejected)? This edits an agreed list, so it needs you. *Recommended: yes; one field instead of two that can disagree.*
3. **Q3. Enforcement derived.** Read the enforcement dimension from what a record's checks are (gate, independent acceptance, none), instead of storing it? *Recommended: yes.*
4. **Q4. On-violation tier.** Add an on-violation load class, so that automated rules reach an agent only as a denial message and cost nothing in context until broken? *Recommended: yes; this is the largest context lever after the floor.*
5. **Q5. Overrides need a slot.** May only records with a slot key override a wider one (nearest wins for advisory), with same-slot mandatory disagreement escalated to owners? *Recommended: yes.*
6. **Q6. Confirming checks.** For critical clauses, should you see the acceptance check's one-line Given/When/Then in the same one-at-a-time queue (yes or edit) before it joins the protected suite? *Recommended: yes for mandatory clauses only; advisory clauses get checks without asking you.*
7. **Q7. Confirming wording.** Should you confirm each normalized clause (your words turned into a "when ..., shall ..." sentence) as one card, with your verbatim answer kept as non-delivered provenance? This extends D-04. *Recommended: yes.*
8. **Q8. Builders see checks as pointers.** Should a builder receive the clause line plus the read-only path of its acceptance test, rather than the test body or nothing? *Recommended: yes.*
