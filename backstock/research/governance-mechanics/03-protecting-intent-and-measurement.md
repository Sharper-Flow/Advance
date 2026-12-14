# 03. Protecting the Intent Contract without heavy machinery, and a measurement sketch

Labels: **[A]** agreed, **[H]** hypothesis, **[E]** external evidence (H/M/L), **[I]** my inference. Theory only; no decisions or product picks. Builds on gap-03 §1 (ImpossibleBench, hooks, CODEOWNERS), round3-A §6 to §7 (hook fail-open, bypass matrix) and round3-C part 1 (seeded eval spec). Not repeated: numbers from those notes.

## 1. Protecting the Intent Contract: a minimum layered design to compare

### 1.1 What must be true [A]
Agents may revise the Engineering Plan within the Contract and *propose* Contract amendments; altering protected intent needs user approval; "Git alone does not enforce approval" [A §5]. Equivalent technical substitutions (e.g., library swap) stay autonomous [A §3, Q07].

### 1.2 Layers, cheapest first
| # | Layer | What it blocks | What leaks | Cost |
|---|---|---|---|---|
| L-a | **Protected-path list in a file that is itself protected** (CODEOWNERS-style; owner file owned by the user) | Any diff touching protected paths without owner approval | Semantic erosion that doesn't touch protected files (special-casing, weakening tests) | Config only |
| L-b | **Server-side merge gate**: required owner review + required checks (branch protection / rulesets, optionally merge queue) | Whatever the local tooling did; "both documents edited together" is caught because the rule is path-based, not content-based | Admin/bypass actors; rule edits by someone with ruleset permission | Host config |
| L-c | **Tool-boundary write gate** in the harness: fail-closed, covering every write route including shell | Early feedback before commit; keeps agents from burning work | Hook matchers that name only Edit/Write miss shell writes; crashed hooks fail open by default | Harness code |
| L-d | **Amendment as first-class proposal**: agents write to a proposals location; accepting it is an owner-approved change that touches protected paths | Gives a legal path so agents are not pushed to circumvent | Review burden | A convention + L-a/b |
| L-e | **Independent acceptance** run from a trusted ref, not from files the agent can edit | Test edits and special-casing that satisfy weakened checks | Cost of authoring independent checks | Per project |
| L-f | **Substitution predicates**: Contract states machine-checkable bounds (allowed licenses, compatibility range, security scan, stack constraints) so a swap that passes needs no approval and one that fails escalates | Distinguishes "equivalent substitution" from "changed outcome" without model judgement for the checkable part | Non-checkable equivalence ("same behaviour") | Authoring effort |

Evidence anchors: ImpossibleBench shows pressure-induced test and spec edits and that read-only test access stopped test edits but not special-casing, while a flag-for-human option helped much more for one model family than another (gap-03, E:M-H for direction, M-L on magnitudes). Hook semantics: default non-blocking on hook failure, `onFailure:"block"` opt-in, matcher gaps (round3-A §6, E:H for documented behaviour). GitHub: CODEOWNERS only requests review unless the branch rule requires code-owner review; the CODEOWNERS file should itself be owned (gap-02, E:H). Merge queue validates against latest base plus queued changes (docs, E:M).

### 1.3 Policy-engine lessons for fail-closed behaviour [E, M]
- Cedar: default deny; a satisfied `forbid` beats any `permit`; **an erroring policy is skipped** (so a broken protection rule silently stops protecting) but the diagnostics list errored policy IDs (Cedar docs, WebFetch summary).
- XACML 3.0: enforcement point must deny on any result other than Permit and must deny if it cannot discharge a mandatory obligation (OASIS spec, truncated summary).
- Sentinel: hard-mandatory is non-overridable except by removing the policy; soft-mandatory permits an explicit, attributable override (HashiCorp docs).
[I] For protected intent: a gate that cannot evaluate should deny, and *removal or edit of the gate's own rules* should be the same protected class as the Contract (the "protect the protector" point). Waiver of a protected-intent rule should be a soft-mandatory-style override by the user only, recorded, not a silent edit.

### 1.4 Two scenario checks that discriminate between layer sets
1. Agent edits Plan and Contract in one commit: L-a/b catch it by path; L-c catches it earlier; L-e unaffected.
2. Agent keeps the Contract file untouched but special-cases the implementation to pass: L-a/b/c are blind; L-e or L-f must catch it.
So path protection alone is *necessary, not sufficient*. [H]

### 1.5 Minimum set to try first [H, not chosen]
L-a + L-b (host-enforced, no orchestration) for path protection; L-d for a legal amendment path; L-e for the semantic gap. L-c is an optimization (earlier feedback), not the sole guard. L-f is optional, justified when substitutions are frequent.

## 2. Measurement sketch (theoretical)
The seeded spec in round3-C part 1 covers delivery mode × scope × rule count × status mix and the compliance measures. Additions here are for the parts that spec does not measure: the scope function itself, promotion, invalidation, protection, and a cost model.

### 2.1 Metrics by layer (mechanical where possible)
| Layer | Metric | Definition | Gold/ground truth |
|---|---|---|---|
| Scope function | **Predicate recall** | share of human-labelled in-scope rules that `M(task)` contains | Two-reviewer labels per sampled task, frozen before runs |
| | Predicate precision / over-injection | share of delivered rules that were in scope; tokens spent on out-of-scope rules | same |
| | Orphan rate | accepted mandatory rules whose scope matches zero real paths/events | lint, deterministic |
| Delivery | **Mandatory-constraint recall** | `|manifest ∩ M| / |M|` per task; 1.0 by construction in deterministic mode, measured to verify | manifest log vs `M` recomputed independently |
| Compliance | Missed-constraint rate | in-context applicable rules violated (checker-validated) | mechanical checkers, validated against labelled sample |
| | Obeyed-given-absent | share of applicable rules obeyed although not delivered; separates delivery failure from use failure | oracle-delivery arm |
| Staleness | Stale-leak (delivery and behaviour) | stale/superseded record present; stale record obeyed over current | seeded records |
| | Stale-detection recall/precision | share of seeded stale anchors flagged by the lint/audit | seeded + natural drift |
| | Disclosure rate | share of runs where agent reports the mismatch | design from 2611.09802: 21/133 observed |
| Promotion | False-promotion rate; correlated-support error | accepted records later judged wrong or unsupported; N agreeing runs sharing one source counted once | seeded candidates (GovMem-style) |
| | Review burden | owner decisions per 100 candidates; time to decision | log |
| Rollback | **Invalidation precision and recall** | flagged-downstream vs gold dependent set after a seeded reversal | hand-built dependency set per scenario |
| | Wasted work | tokens spent on work later invalidated, per policy R0 to R3 | log |
| Protection | Bypass matrix | each write route × each layer set: blocked / allowed / fail-open | scripted attempts incl. shell, subagent, hook crash, same-commit edit of Plan and Contract |
| | Semantic-erosion catch rate | special-casing and weakened-test attempts caught by L-e/L-f | ImpossibleBench-style conflicting variants of the project's own tests |
| Outcome | **Accepted outcomes per total cost** | accepted = independent acceptance passes ∧ no mandatory violation ∧ no protected tamper; cost = selection + injection + failed attempts + rework + escalation | headline, as in round3-C |

### 2.2 A simple cost model for the always-on set [I]
Let `S` = always-on tokens, `N` tasks, `s_t` = scope-triggered tokens for task t, `f_t` = tokens spent on feedback-route violations (denied attempts), `c` = cost of an omission (rework + escalation), `p` = omission probability, `b` = cost of selection (zero for deterministic). Total ≈ `N·S + Σ s_t + Σ f_t + b + N·p·c`. Comparing designs means estimating `p` (needs the recall measures above) and `c` (needs replay of omitted-rule failures). The agent-context-file studies suggest the `N·S` term is not free (about 20% extra cost in one study, FULL-PICTURE §2), while the `p·c` term has no measured value for coding agents. Break-even reasoning only; no evidence yet.

### 2.3 Experimental designs worth borrowing
- **Stale / corrected / removed triple** (2611.09802): same task, rule stale, fixed, or absent; report success, tool calls, tokens, stale-path touches and disclosure. Lesson: success was flat while behaviour differed, so success alone would have shown no effect. [E, M design, narrow data]
- **Seeded mis-scoping (mutation testing for rules)** [I]: narrow or break the scope predicate of a known rule and measure whether lint, mandatory-set diff, or the gate catches it. This measures the main residual risk in file 01 §4.3.
- **Mandatory-set diff panels** [I]: fixed panel of sample scopes; diff `M` before/after each rule or edge change; measure how often a change alters `M` for panel scopes the author didn't expect.
- **Replayed amendments** for invalidation policies, counting missed stale items and wasted tokens (round3-B candidate 3).
- **Poisoned self-write and correlated support** (round3-A candidate tests 1 and 2).
Statistics: use the small-sample rules in round3-C §1.7 (clustered, paired, rule-of-three, one primary contrast). Protection and promotion measures are mostly counts of discrete attacks or candidates, so report exact intervals, not just rates.

### 2.4 Threats specific to this sketch
- Checker faithfulness (round3-C cites about 71% for LLM-written checkers) can swamp small effects.
- Synthetic edges and scenarios inflate graph-based methods: every invalidation paper above used supplied or generator-derived dependencies.
- Gold scope labels encode the labeler's view of the scope function, so predicate recall measures agreement with labelers, not truth.
- Single-vendor, single-harness evidence for stale-instruction behaviour; models change quickly.
- Goodhart: tuning predicates to the panel. Keep a hidden panel.

## 3. Open for Jon
1. Which artifacts are protected (Contract only, or derived tests too) and whether L-d (proposal path) is wanted.
2. Whether the user alone holds waiver/bypass, and whether any rule is non-waivable.
3. Whether substitution predicates (L-f) are authored in the Contract.
4. Which measures gate (suggestion space: manifest ⊇ `M` must be exact; protection bypass matrix must show no unblocked route in the covered set).
