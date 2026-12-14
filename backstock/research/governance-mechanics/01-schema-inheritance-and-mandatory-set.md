# 01. Minimum schema, scope inheritance, and a small always-on set with a completeness argument

Labels: **[A]** agreed (core/agreements/principles-and-decisions.md), **[H]** hypothesis, **[E]** external evidence with confidence (H/M/L), **[I]** my inference, not sourced. Nothing here is a decision or a technology pick. Extends `gap-research/02` (schema, G1 to G5) and `01` (JIT context); it does not repeat their findings. Read depth for each source is in `README.md`.

## 1. What is still thin after earlier rounds
Earlier notes proposed a candidate field list and "restrictive rules union, nearest scope wins for preferences". Three things were not worked out: (a) how enforcement *strength* differs from enforcement *mechanism*, and who can waive; (b) what a deterministic function that computes the mandatory set actually needs as inputs, and what "complete" can honestly mean; (c) whether graph edges belong in that computation (question from the architecture-map thread, section 5 below).

## 2. Minimum viable schema: three sizes, not one
There is no source that tests how an agent comprehends governance metadata [E, gap]. So offer sizes to compare, not a pick.

| Size | Fields | Use |
|---|---|---|
| **S0 core (5)** | `id`, `statement`, `scope`, `status`, `owner` (who may change it) | Enough to compute "what applies" and "who approves a change". |
| **S1 working (8)** | S0 + `strength`, `provenance` (source + evidence refs), `supersedes` | Adds waiver semantics, traceability, supersession. This is the size the earlier candidate (gap-02 section 143) pointed at. |
| **S2 extended (opt-in per record)** | S1 + `applies_when` (predicate), `built_against` (version stamp), `review_when` (revisit trigger), `waivers[]`, `requires[]` | Only for records that need them; absent fields mean "none". |

Durability is not a stored field in any size: it is derivable from `scope` + `status` + an optional `review_when` [H, untested]. Rationale text is not a field: it lives in change metadata [A §5]; `provenance` points at it.

### 2.1 Strength is not mechanism (a candidate split)
[E, M] Terraform Sentinel defines three enforcement levels: *advisory* (may fail, warning logged), *soft mandatory* (must pass unless explicitly overridden, which gives non-repudiation because the actor knowingly overrode a failed policy), and *hard mandatory* (must pass; the only way around is removing the policy). The page says levels are set per application at deployment and the policy body does not know its own level (HashiCorp docs, WebFetch summary). It does not say who may override soft-mandatory policies.
[E, M] RFC 2119 MUST/SHOULD/MAY (read earlier) carries the same idea in prose. GitHub rulesets carry it as "bypass list" (earlier note).

[I] The agreed Enforcement dimension (automated / independently verified / judgment-based) answers *how a rule is checked*. Sentinel's levels answer *what happens on failure and who may override*. These can vary independently: an automated check may be advisory; a judgment-based rule may be non-waivable.
- **Option A. One field**, three-valued mechanism only; waivability lives in `owner` + a waiver record. Fewer fields; waiver status is implicit.
- **Option B. Two small fields**: `mechanism` ∈ {automated, independent-check, judgment} and `strength` ∈ {advisory, mandatory-waivable, mandatory-fixed}. Matches the Sentinel/RFC pattern; one extra field.
- **Option C. Strength lives on a separate "binding" record** (rule text separate from where/how strongly it is applied), as Sentinel and Kubernetes (policy vs binding, gap-02) do. Lets one rule be advisory in a task scope and mandatory in a project scope; adds a join and a second record type.
Tradeoff: B is the smallest change that makes G3 ("user-approved but revisable") and G5 ("who owns exceptions") representable without a fourth authority category. Whether this adds a sixth dimension to [A §4] is Jon's call; I flag it as a refinement candidate, not a change.

### 2.2 Why `owner` and `scope` stay separate
[E, M] Every precedent separates "who may change it" from "where it applies" (ADR fields lack scope; Claude Code settings lack rationale; GitHub CODEOWNERS ties a path to approvers). Keep as agreed.

## 3. Inheritance across harness, project, feature, task
Evidence on how existing systems combine layered rules:

| System | Combination behaviour | Source/confidence |
|---|---|---|
| AGENTS.md | "The closest AGENTS.md to the edited file wins; explicit user chat prompts override everything." Nested files per package; no required fields; no size guidance. | agents.md, WebFetch [E, M]; spec site, not an experiment |
| ESLint flat config | Multiple matching config objects merge, later overriding earlier on conflict; lookup walks up from the file's directory. Page does **not** say whether a child config merges with or replaces an ancestor's. | eslint.org, WebFetch [E, M] |
| Cedar | Default deny; any satisfied `forbid` overrides any satisfied `permit`. **A policy whose evaluation errors is skipped** and reported in diagnostics. Order independence is not stated on the page I read. | docs.cedarpolicy.com, WebFetch [E, M] |
| XACML 3.0 | Named combining algorithms: deny-overrides, permit-overrides, first-applicable, only-one-applicable (more than one applicable policy gives Indeterminate). A conforming enforcement point must deny on anything other than Permit, and must deny if it cannot discharge a mandatory "obligation". Appendix C itself was not in the text I received. | OASIS spec, WebFetch (truncated) [E, M for what was seen] |
| Claude Code settings, GitHub rulesets, OPA | Restrictive-wins and locks; conflicts as errors (gap-02, not re-read) | [E, M-H] |

Observations [I, built on the table]:
1. **There is no single precedence rule across these systems; the choice is made per rule *effect type*.** Restrictions (must / must-not) compose by strictest-wins (Cedar forbid, rulesets, deny-overrides). Defaults and style preferences resolve by nearest scope (AGENTS.md, ESLint). TurboGoost's records need an `effect` notion at least implicitly: *constraint* vs *default*. Not in the agreed dimensions; test whether `strength` (2.1) can carry it instead (advisory = default-like).
2. **Error semantics decide whether a "mandatory" rule is really mandatory.** Cedar skips an erroring policy, so an erroring `forbid` silently stops forbidding; XACML's PEP denies on Indeterminate; Claude Code withholds grants when the deny list is unreadable (gap-02). A scope predicate that fails to evaluate (bad glob, missing field) must have a defined result. Options: fail-closed (treat the rule as applying), fail-wide (apply at the parent scope), or fail-loud (block the task and report). Cost of fail-closed: false positives injected; benefit: no silent omission, consistent with [A §7] "must not silently omit".
3. **Same-scope disagreement**: three families exist: nearest/last wins (AGENTS.md, ESLint), strictest wins (Cedar, rulesets), and error (OPA, XACML only-one-applicable). For *authoritative* records a silent order-based winner conflicts with [A §4] "cannot silently override"; error-and-escalate matches it. For *defaults* order-based resolution is probably fine. [H]
4. **Loosening requires the owner of the stricter rule.** Sentinel soft-mandatory override (explicit actor, recorded) and GitHub bypass lists are the patterns; project-level files that loosen a harness rule are the anti-pattern (gap-02 G5).

### 3.1 A compact inheritance algebra to test (not adopted)
- Scope forms an ordered chain: harness > project > feature > task. A task inherits records from every ancestor [A §4 scope dimension; chain structure is I].
- Constraints: effective = union of in-force constraints along the chain; a lower scope may add, not remove. Removal = a waiver record owned by the rule's owner, scoped, with expiry or review trigger.
- Defaults: nearest scope wins, deterministic.
- Same-scope, same-subject conflict between accepted constraints: error, escalate to owner; do not pick by recency.
- Unknown or erroring scope predicate: one of the three results in point 2, chosen per strength class (e.g., fixed-mandatory fails closed).

## 4. Mandatory set: a function, a small always-on core, and a completeness argument

### 4.1 Define the mandatory set as a function
`M(task) = { r ∈ Records : r.status = accepted ∧ r.strength ≥ mandatory ∧ scope_match(r, task) ∧ not superseded(r) ∧ not validly waived(r, task) } ∪ closure over requires[]`
where `scope_match` uses only observable task facts: the scope chain position, paths in the task's declared or touched set, event type (session start, pre-edit, pre-merge), task type. No model call. [I; consistent with Claude Code's path/event-keyed loading, gap-01, E:H for mechanism existence]

### 4.2 Three delivery routes, in order of cost
1. **Always-on core.** Tiny set injected every time: harness-level invariants and the pointer to how to ask for more. [H] Size is a budget to measure; evidence on how much is too much is mixed:
   - [E, M] IFScale (synthetic keyword task): accuracy falls with instruction count; best 68.9% at 500; mostly omission, primacy bias (gap-03/round2-A; not re-read).
   - [E, L-M] Context files: no significant success effect and about 20% extra cost in one study; lower runtime in another (FULL-PICTURE §2). Treat "keep it small and non-obvious" as a design heuristic, not a measured law.
   - [E, L, n=1] One six-week autoethnography found an always-loaded AGENTS.md grew from 916 to 3,543 words in 14 days until a lint cap was added (arXiv 2610.32578; WebFetch summary; single author who also designed the fixes). Evidence that unconstrained growth happens without a cap, not that a particular cap is right.
2. **Scope-triggered injection.** Rules enter when a deterministic trigger fires (path touched, event). Known failure shape: path-scoped rules lapse after compaction until re-triggered (gap-01, E:H). Option: re-evaluate `M` at each boundary (task start, post-compaction, pre-merge) rather than only on first touch.
3. **Delivery by enforcement feedback.** For rules that are predicates over observable inputs, no pre-injection is needed: the gate blocks the action and returns the rule text as the denial reason (Claude Code PreToolUse deny feeds the reason back, gap-01). The rule reaches the agent at the moment of need, costs zero tokens unless violated, and cannot be forgotten. Costs: one wasted attempt per violation; only works for enforceable rules (G2 test); a weaker model obeyed hook-enforced rules and ignored prose-only ones in one small self-published report (Rebuild Dossier, inherited from gap-03, E:L). [H] Consider a rule's delivery route a *derived* property of its mechanism: automated rules may be delivered by feedback, judgment rules must be injected.

### 4.3 What "complete" can honestly mean
Separate three claims; only the first can be a guarantee.
1. **Delivery completeness (guaranteeable):** every record in `M(task)` is present in the assembled context. True by construction if the injector is deterministic and fails wide/closed on error; verifiable by a per-task manifest (set equality of rule IDs delivered vs `M`). Gap: no tool asserts this before a model turn; Claude Code's `InstructionsLoaded` is asynchronous and non-blocking (round3-A, E:H).
2. **Scope correctness (not guaranteeable, testable):** `M` is complete only *relative to the scope predicates*. A rule scoped too narrowly is never delivered where it matters, and no manifest reveals this. This is the real residual risk. Controls to compare: (a) lint that every accepted mandatory rule has at least one resolvable scope target and that targets exist (catches orphaned rules; analogous to Flyway "missing" detection); (b) a panel of sample tasks with human-labelled gold sets, and a *mandatory-set diff* shown to the approver whenever a rule, scope or edge changes (policy-test style; I did not fetch OPA/Cedar test tooling, so mark the analogy [I]); (c) mutation checks: seed a narrowed scope and see whether (a) or (b) flags it.
3. **Compliance (not guaranteeable by injection):** presence is advisory (docs say instruction files are "context, not enforced configuration", gap-01). Only gates and independent checks bound compliance. Keep claims 1 and 3 in separate metrics (see file 03).

### 4.4 When the set will not fit
If `|M|` exceeds the budget: options are (a) split the task so scopes narrow; (b) deliver the excess by feedback route (4.2.3) where enforceable; (c) escalate to a person; (d) summarize. [A §7] says do not compress away exceptions and qualifiers, so (d) is the weakest; silent truncation is excluded by [A §6]. Note the documented caveat that over-limit nested instruction files are truncated and later text is absent until the model chooses to read on (gap-01), which is a silent omission path to avoid.

## 5. Question from the architecture-map thread: can graph edges compute the mandatory set deterministically?

**Short answer [I]:** yes, in principle, and the line in the map is better drawn by *how the edges are produced and whether traversal is deterministic and checkable*, not by "graph versus not graph". Whether a graph *database* is needed is a separate question, and the evidence I found does not show it is.

### 5.1 Three separable questions
1. **Is the data a graph?** Scope inheritance is a chain (a tree at most). `supersedes` is a forest. `requires[]` and `exception-of` are small extra edge types. So the *logical* structure is a small typed graph. [I]
2. **Is the traversal deterministic?** Walking a parent chain, filtering by status, following `supersedes`, and computing a closure over `requires[]` are deterministic, terminate if cycles are rejected at write time, and are cheap at project scale. No model is involved. [I]
3. **Does it need a graph engine?** Only if the record count and multi-hop query needs outgrow files plus code. Evidence: every production precedent in the tables above (Claude Code, AGENTS.md, ESLint, rulesets) resolves layered rules from a file hierarchy and path matching, none with a graph database. In the dependency-invalidation paper, the graph lookup "showed no speed advantage over flat dependency scans" (arXiv 2611.19859, WebFetch summary, synthetic workflows) [E, L]. This is absence of evidence of need, not evidence against.

### 5.2 Options
| Option | What it is | Pros | Cons / risks |
|---|---|---|---|
| **G0. No graph structure** | Scope chain as parent pointers; predicates as path/event matchers; supersession as a field | Smallest; matches precedents; easy to lint | `requires` and impact analysis become ad hoc code |
| **G1. Declared typed edges, any store** | Edges (`scope-inherits`, `supersedes`, `requires`, `exception-of`) are records with owners, change-controlled like rules; deterministic closure in code | Gives the closure and impact-set computation (also needed for downstream invalidation, map L-4 row); store-agnostic; rebuildable from git | Edge completeness becomes the new failure point; edges need change control |
| **G2. Graph database as derived index** | Git/files stay source of truth; a graph store is rebuilt from them for traversal and ad hoc queries | Fast multi-hop and exploration; fits on-demand retrieval tier | Second store to keep in sync; stale or unavailable index must fail closed for mandatory use; [A §6] prefers logical separation before physical stores |
| **G3. Graph database as source of truth** | Records live in the graph store | One store | Weakest fit with [A §5] git baseline, review gates and protected-file enforcement; harder to put branch protection on |
| **G4. Graph for on-demand tier only** (current map line) | Mandatory by G0/G1; graph/semantic retrieval for everything else | Keeps the compute-the-mandatory-set path free of probabilistic inputs | Two mechanisms; any edge useful to both must have a declared and an inferred form |

### 5.3 The condition that actually matters: edge provenance
[E, L-M] Dependency-aware invalidation work shows how fragile graphs are to missing edges. In 2611.19859 (120 synthetic workflows, two models), review-from-graph matched full-context accuracy when edges came from reference annotations (oracle 98 to 100%), fell to 73 to 88% with extracted edges, and **removing 30% of edges dropped accuracy to 0% for both models**; direct-only (no transitive) review reached about 9%. PACMI (arXiv 2610.05732) reports 0.99 vs 0.90 accuracy using supplied annotated edges, and says edge induction was not shown.
[I] Consequence for the mandatory set: edges used to compute `M` must be **declared and owner-approved** (same authority as the rule they connect), never inferred from similarity or from agent read traces. Inferred or semantic edges can feed the on-demand tier. If an inferred edge could change `M`, then `M` is no longer deterministic in the sense [A §6] requires.
Second consequence: **a single edge change can alter the mandatory set of unrelated tasks** (a new `requires` edge). Hence the mandatory-set diff in 4.3.2(b) applies to edges as well as rules.

### 5.4 Tradeoff summary for the map
- Deterministic and graph-based are compatible. What is incompatible with the agreed rule is *probabilistic or unreviewed edges* in the mandatory path.
- Smallest sufficient answer on current evidence is G1 with G0 as the starting point; G2 becomes interesting only when a measured need appears (record volume, multi-hop impact queries). That is a hypothesis to test, not a recommendation to adopt.
- The same edge set serves downstream invalidation (file 02), so the edge schema should be designed once.
- Open for Jon: whether `requires` edges between rules are wanted at all (they add coupling and review burden), and who approves an edge.
