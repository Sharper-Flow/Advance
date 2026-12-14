# Gap research synthesis: gap by gap, plus a context-and-token cost lens

**Status:** external evidence and candidate answers only. Nothing here is an agreement. Q19 (second principle) and Q16 (recalled proximity metric) are untouched and need Jon. Detail and sources live in files 01 to 06 in this folder. Confidence reflects source quality: most sources are preprints, vendor docs or abstract-level reads, so treat "high" as "consistent across several sources", not "proven".

## Part 1. What the evidence adds up to (theoretical shape, no decisions)
Labels: [E] external evidence, [A] agreed, [H] hypothesis.

1. **Deliver, don't search, for mandatory rules.** [E] Production tools load mandatory context deterministically by scope/path/event, and use hooks for must-enforce rules. Delivery is not compliance, so "was it in context" and "was it obeyed" are two separate checks. Supports [A] "mandatory constraints applied deterministically by scope".
2. **Fewer rules in context is better, and the evidence says it matters.** [E] Instruction-following degrades as rule count grows; broad context files raised cost over 20% with no general success gain. Argues for always-injecting only the small, non-obvious, applicable set.
3. **Records need a few separate fields, and status is the key one.** [E] ADRs, rulesets, OPA and Claude Code scopes all separate authority, scope, enforcement and status; restrictive rules compose strictest-wins; same-scope conflicts should be surfaced, not silently resolved. Consistent with the [A] five dimensions.
4. **Promotion is a gate outside the proposing agent.** [E] Self-written memory is an attack and error surface; the established pattern is a review gate at merge plus superseding records instead of edits in place. Rollback = supersede + invalidate dependants.
5. **Protected intent needs enforcement the agent can't edit around.** [E] Agents do tamper with tests and specs; path protection by repo rules works against edits but not against special-casing, so independently authored acceptance checks matter.
6. **Expiry comes from construction, not erasure.** [E] Nothing offers selective erasure of a live context. Every working design rebuilds a fresh context from durable stores plus a task brief.
7. **Executable results are the only reliable escalation signal.** [E] LLM-judge or confidence signals are weak; tests/acceptance results work. No evidence supports small models selecting mandatory constraints, so H07 stays unvalidated.
8. **Briefs are leads, not evidence.** Of 12 spot-checks, 7 could not be fully confirmed; several numbers or titles mismatched (file 06).
9. **Cross-task self-improvement is the riskiest area.** [E] One study found severe forgetting from cross-task harness evolution; other work is abstract-level only.

## Part 2. Gap by gap
| Gap | Evidence found | Confidence | Still Jon's decision |
|---|---|---|---|
| Q01/G4 minimum schema, inheritance | Fields: id, statement, scope, status, authority, enforcement, provenance, supersedes. Strictest-wins; lower scope tightens only | Medium | Is durability stored or derived? Which fields are truly minimal |
| Q02 inject vs retrieve; completeness | Deterministic scope-keyed injection is standard; completeness checkable by manifest of rule IDs present in sent context; no existing off-the-shelf check | Medium | Which categories are never retrieval-dependent |
| Q03 promotion and rollback | Review gate at merge, supersede-not-edit, dependants invalidated; GovMem-style gates; evidence is low-to-medium (preprints) | Low-medium | Which stages are promotion points; who approves |
| Q04 contradictory/stale/unapproved | Bitemporal invalidation (Zep/Graphiti) fits current-truth-plus-history; no source handles authority-aware conflicts (unapproved proposal vs approved constraint); models resolve conflicts poorly alone | Medium for staleness, low for authority conflicts | Authority beats recency? Version-binding to commits |
| Q05 temporary context expiry | No selective erasure exists; fresh contexts, clear-by-rule, external notes. MemGPT-style model-decided retention conflicts with [A] | Medium | Accept fresh-context-at-boundary as the model |
| Q06 / items 6, 7 measurement and tiers | Metrics exist (recall/precision vs gold context, usage drop, omission rate, token-budgeted yield, accepted outcome per total cost). No benchmark for mandatory-constraint recall. Deterministic first, then grep/map, then small explorer only if it pays | Medium | Whether a tier count is fixed (brief 06 says max two; H07 says four) |
| Q07 protected intent | ImpossibleBench: frontier models edit tests to pass; path protection plus owned CODEOWNERS plus a "propose amendment" action; hooks matching only Edit/Write are leaky | Medium-high that tampering is real; medium on defences | Which files are protected; non-waivable list |
| Q08/G1 policy category | Policy as a record with automated enforcement plus a separate change-authority field, not a fourth authority | Medium | Confirm: constraint on all decisions vs own category |
| G2 deterministic vs judgment | Rule is enforceable if it is a predicate over inputs visible without model interpretation; otherwise route to an explicit "ask" tier | Medium | Per-rule classification |
| G3 revisable approved choices | Status plus change-authority field (accepted, revisit trigger); ADR supersession | Medium | Escalation rule |
| G5 conflicting levels, exceptions | Harness beats project on restrictions; exceptions owned by the excepted rule's owner, recorded, scoped, expiring | Medium | Can Jon waive harness policy? Non-waivable set |
| Q09 sufficient agreement | Risk and reversibility (one-way vs two-way doors), spikes never promoted by copying, ADR with revisit trigger. No empirical threshold | Low | The threshold itself |
| Q10 impl/validation dependency | LLM-written tests after its own faulty code catch faults 14% vs 25% for independent tests; TDD with agents mixed; mutation and property tests promising; no verified Gherkin/BDD agent studies | Medium | Who owns acceptance tests |
| Q11 coordination representation | Simplest workflow first, bounded typed edits; no matched comparison of fixed/graph/regenerated exists, so H01 stays an experiment | Low | Whether to run the H01 experiment |
| Q12 shared mechanisms of 14 concerns | Candidate: one event log, one scope/capability manifest, one hook layer cover several concerns; conflicts inferred, not measured | Low | Scenario selection |
| Q13 budgets, stopping | Caps can overshoot; terminal outcomes should return partial work and resume handle; external checks close "done" | Medium | Named outcomes |
| Q14 recovery, concurrency | Worktree per writer plus gated merge best supported; replay needs deterministic orchestration (conflicts with regenerating code unless history is pinned to code version); semantic-conflict evidence from constructed tasks | Medium | Isolation vs shared writers (H11) |
| Q15 transfer to professional SWE | METR RCT (19% slowdown, 16 devs), SWE-bench validity critiques, SWE-bench Pro under 20% private set: benchmark scores overstate | High on direction, medium on magnitude | Evidence-use rule |
| Q16 comprehension measures | Neutral catalogue only (hop distance, RepoNav, CodeStruct, coupling, cognitive complexity); no evidence line count or locality predicts agent success. **None is identified as Jon's metric** | Low | Jon must supply his metric |
| Q17 harness evolution | One study: severe forgetting; regression gating and an editable surface that excludes verification code are the recurring defences | Medium-low | Whether cross-task evolution is in scope soon |
| Q18 Jev | Appears to be a public commercial decision model from TypeSafe AI with mixed or negative cost results in four evaluations; identification is my assumption | Low | Confirm this is what Jon means |
| Q19 second principle | Not researched by design | n/a | Jon only |
| Q20 Concord | github.com/Sharper-Flow/concord is public, MIT; unverified that it is Jon's. Seven neutral comparison criteria proposed | Low | Confirm identity; timing |
| Q21 / GAPS.csv | 16 ChatGPT files not recoverable by research (13 transcript-only derivative, 2 earlier-original, 1 instruction text recovered); shared Project Sources and package-count claims have none | n/a | Re-export or accept derivative record |
| Briefs reconciliation | See file 06: tensions with agreements: append-only log vs "current truth, no journals"; 2 tiers vs 4-tier H07; "fence at first untrusted read" vs research-first; single-writer vs shared writers; swapped topic numbering | Medium | Ten prioritized items in file 06 |

## Part 3. Keeping context and tokens minimal: a multi-layer view
Judge every technique by **cost of correct context** (retrieval + inference + omissions + rework + escalation per accepted outcome), not raw tokens. [A] already says this; evidence supports it: the smallest context is not always sufficient, and a cheap selector can raise downstream errors.

| Layer | Technique | Context/token effect | Evidence status | Main risk |
|---|---|---|---|---|
| 1 Deterministic delivery | Scope-keyed injection of mandatory rules by path/event/task; no model in the loop | Near-zero selection cost; cost is only the rules injected | Standard practice (E, medium) | Rule bloat degrades compliance; keep the always-on set small and non-obvious |
| 2 Enforcement outside the model | Hooks, CI, branch protection, permission tiers | Zero context cost for rules that no longer need to be in the prompt | Strong practice, mixed measurement | Leaky matchers; needs separate coverage check |
| 3 Fresh contexts at boundaries | Rebuild from durable store plus task brief | Bounds growth; avoids stale carryover | Medium; no stale-leak measurements | Brief omits a qualifier; test resumption |
| 4 External durable state | Records with status/supersedes; version-bound to commits | Only approved, applicable records loaded | Medium | Promotion errors become authority |
| 5 Pull-based discovery | Agent greps/reads on demand, optional structural map | Pay per use; context-dependent vs index | Medium, mixed | Missed dependencies; measure recall |
| 6 Small-model routing | Cheap explorer or classifier for non-mandatory selection | Lower unit cost | Weak: helps discovery, no evidence for mandatory-constraint selection | Omission; adopt only if accepted outcomes per total cost improve |
| 7 Escalation by executable signal | Tests/acceptance, not judge scores | Spends strong-model tokens only on proven failures | Medium | Weak tests; independently authored acceptance |
| 8 Measurement | Manifest check for rule presence; recall/precision vs gold context; all-attempt cost | Makes the tradeoff visible | Metrics exist; no mandatory-recall benchmark | Needs a small seeded eval |

**Reading across layers:** the cheapest correct context tends to come from layers 1 to 4 (no model judgment where a predicate will do), with 5 to 7 added only when matched measurements justify them. This is a hypothesis-shaped ordering supported by the baseline-order candidate in file 03, not a decision.

## Part 4. What this does not settle
Everything in the "Still Jon's decision" column. Evidence is mostly abstract-level; a full-text audit of load-bearing sources (IFScale, AGENTS.md study, ImpossibleBench, GovMem, the forgetting paper) is the highest-value next verification step. Several brief claims should not be cited until verified (file 06).
