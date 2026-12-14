# Walk 2. A new feature that needs extensive up-front elicitation

**Stresses:** step 1 (ownership pass, catalogue, grill-me, gap finder, sufficiency, challenge) [A §11, §12; P elicitation, P gap-finder]; turning clauses into acceptance (J3); scope tagging of clauses and delivery by working set (J1); the hand-off from elicitation to the first increment.

## Scenario and starting state
Jon asks for "customer data export: let account admins export their organisation's records." The repository exists, the project Contract exists, and ownership records cover the older areas. Data export touches areas Jon owns (personal data, retention, who may export, formats offered to customers, cost) and areas the agent owns (implementation, library choice, job scheduling).

## Step table
| # | Step | Component | Who decides | Reads | Writes | What a model sees, peak | Enforcement |
|---|---|---|---|---|---|---|---|
| 1a | Ownership pass | C3 code, elicitor | Agent proposes owner per area; **Jon confirms** [P class-7 Q3] | Catalogue, existing ownership records | Ownership records (proposed, then accepted) | Elicitor: 1.3k + 12 areas × 1 line + repository index 1k: **~3k** | S1 protected; only Jon's confirmation promotes |
| 1b | Research before asking | Investigators | Agent | Code, docs | Finding records (e.g. "an audit log exists; PII columns tagged in schema") | Each ~6k to 12k (throwaway) | read-only role |
| 1c | Draft-first Contract | Elicitor | Agent drafts; Jon owns | Findings, catalogue items for this feature | Draft clauses with marked gaps | 1.3k + one area's catalogue items 0.5k + findings 1k + draft 1k: **~4k** per area | none |
| 1d | Gap finder | Service (harness-called) | Plain code plus models inside the service; **may raise gaps, never close** [P G3] | Draft clauses, catalogue, implication map | Gap list (≤k) | Eliciting model sees only the list: +0.3k; divergence readings inside the service ~2k each | none |
| 1e | Grill-me | Question broker, Jon | **Jon** answers, one at a time | Batched questions with recommended answer and consequence | Clauses (owner Jon, scope tags, strength, verbatim provenance not delivered) | Elicitor per batch ~4k | S1 write only through the ask channel |
| 1f | Sufficiency and challenge | C3 code, challenger | Plain code checks the conditions; challenger model raises; **Jon declares enough** | Coverage report, draft Contract | Challenge findings; coverage report | Challenger: **the whole feature draft**, ~1.3k + 3k to 8k | none |
| 1g | Acceptance authoring | C6 verifier (author role) | Agent within the clause | Critical clauses with observable checks | Acceptance suite (protected) | 1.3k + clauses 1k + **public interface: does not exist yet** | E1 protected path |
| 2 to 3 | Investigate, architect increment 1 | Architect | Agent | Clauses in scope, Plan | Plan increment 1 ("export job skeleton, no PII columns") | ~1.9k + clauses 1k + plan 1k: **~4k** | none |
| 4 to 10 | As walk 1 | | | | | builder ~15k to 25k | |

## Findings
| Id | Type | Finding | Bears on |
|---|---|---|---|
| W2-1 | X, R | **Clauses are scoped by concern; delivery is scoped by path.** An elicited clause such as "exports exclude columns tagged personal unless the admin opts in" is tagged with areas (personal data, export). C2 computes the mandatory set from the *working set*, which is paths and resources [A §9 P10]. Nothing maps an area to paths or facts. Without that map the clause reaches no task (silent miss) or every task (context bloat). The intent-elicitation proposal names the risk ("untagged or wrongly tagged clauses reach no one or everyone") but no record carries the mapping. | **new**; J1, J2; schema-dependent |
| W2-2 | U | **Contract granularity.** Is there one Contract per project with feature clauses added, or a Contract per feature? The catalogue's dispositions ("not applicable") make sense per feature, but ownership records and project constraints are project-wide. Undefined; affects versioning (W2-3) and coverage reports. | **new**; T06; Jon |
| W2-3 | X | **Every answer is a Contract change.** Each grill-me answer writes a clause into S1. P1 reserves "changes to the Intent Contract" to Jon, which is fine (Jon gave the answer), but with whole-version stamps [A §9 P7] every answer bumps the Contract version and makes *all* in-flight work on other features stale. Clause-level stamps [P round 8, D-06] are therefore not an optimisation; they are required as soon as elicitation and work overlap in time. | J4; D-06 (strengthens) |
| W2-4 | U | **Dependency frontier has no owner.** "Dependency first, impact second" ordering [P elicitation] needs someone to hold the cross-area dependency graph while each elicitor context sees one area. That is harness code over clause dependency edges, but no record holds clause-to-clause dependencies (the implication map in the gap-finder proposal is concern-to-concern). | **new**; J24 |
| W2-5 | X | **Acceptance before an interface exists.** The stopping condition says each critical clause needs an observable check [P elicitation]; the P8 author writes acceptance without seeing the implementation [A §9 P8]. But a runnable test needs an interface (endpoint, command, function). At step 1g there is none. Either acceptance is written as interface-free examples (Given/When/Then) and *bound* to an interface later, or the author waits for the Plan increment's declared interface. Nothing says which; the binding step has no owner. | J3, T14; **new aspect** |
| W2-6 | C | **The challenger sees the whole draft.** An independent fresh-context challenge of the full draft [P elicitation] is the one step whose context grows with the Contract (3k to 8k here, more for larger features). The gap-finder proposal already says the reviewer should get the service's residue, not the whole Contract; the elicitation proposal does not. | J24; reconcile the two proposals |
| W2-7 | U | **Two human channels.** Elicitation questions arrive through the ask tool; ownership confirmations, parked questions, reserved decisions and amendment approvals arrive through C3. With extensive elicitation running while earlier features execute, Jon gets interleaved questions from two sources with no shared ordering by what blocks work. | **new**; R-F |
| W2-8 | U | **Hand-off: which clauses go to the architect.** The architect's brief is "intent excerpt, current plan increment, relevant decisions" [P N8]. The excerpt is chosen by scope, but at architect time the working set for increment 1 is not yet declared (the architect is deciding it). The selection key for the architect's brief is undefined. | J1; **new aspect** |
| W2-9 | C | **Ownership pass size.** For a large project the ownership pass lists every area; fine at ~12 areas, but if areas are fine-grained (paths) it grows. Proposed: ownership pass over the catalogue's coarse areas only; path-level ownership is derived through the area map (W2-1). | J2 |

## What worked
- The extensive pass never raised any single context much above ~8k: each elicitor context is one area, the gap finder keeps the catalogue out of context, and answers become records. Jon's extensive-and-minimal pair [A §11] holds on paper, at the cost of Jon's time and total tokens, which is the agreed trade.
- Draft-first plus recommendation-and-consequence keeps each question small.
- Contract-only scope (design choices split by owner) [P E1] kept implementation questions out of Jon's queue.

## Proposed fixes ([N])
- An **area record** (W2-1): area id, owner via ownership record, path predicates and fact predicates (dependency added, schema column tagged, network egress, spend), authored by the area's owner and reviewed like any rule. Clauses are tagged with areas; C2 maps working set to areas to clauses deterministically. Folder manifests [A §9 P10] are where path predicates naturally live.
- **Acceptance in two parts** (W2-5): interface-free examples authored at elicitation from clauses; bound to the interface the Plan increment declares, by the verifier, before the builder starts.
- **Architect brief keyed by the work item's areas** (W2-8), not by a working set that does not exist yet.
- **One question broker** for all human asks (W2-7), ordered by what is blocked, then by dependency, then by impact.
