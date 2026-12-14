# R8-C: termination and budgets (B5/J9), result synthesis (B6/J8), verifier-to-architect return path (B7/J7)

Status: research with PROPOSALS, not decisions. Nothing here edits core/. Theoretical; no technology picked. Respects: minimum context load as leading measure (per-request size), omp.sh as assumption only, ownership-by-domain, no Q19. Component ids C1 to C10 and joins J7 to J9 are from [architecture-components-and-flows.md](../../../core/synthesis/architecture-components-and-flows.md) section 2, 4, 10.

Reading honesty. FULL TEXT: none of the new external pages. All new fetches below returned tool summaries (SUMMARY), and two returned nothing useful (GRADE page, Bugzilla page, Gherkin page: they pointed elsewhere). Existing back-stock briefs are our own reads and carry their own caveats ("not re-verified", see their Needs further review tables).

---
## 1. B5/J9 Budgets, stopping, named termination outcomes

### 1.1 What is known
- Back-stock already answers most of this. [brief 12](../briefs/topics/12-budgets-and-stopping.md): hard caps overshoot "by one response plus running subagents" and return no result in the Agent SDK; soft countdown helps (BATS) but can be overshot; stopping needs its own signal; typed terminal states with partial-result handoff; keep about 5% to 15% reserve; mid-run scheduled reallocation did not help (ZEBRA). [gap-research 04, Q13](../gap-research/04-architecture-orchestration-runtime.md) adds: capped runs still return cost, usage and session id so work can be resumed; "Remains for Jon": the outcome set, who may raise a budget, who decides retry vs escalate. [EXTERNAL EVIDENCE M; brief 12 sources were doc summaries, "I have not run any of these systems"]
- [AGREED] P1 already makes "spending beyond a declared budget" a human-reserved decision (principles section 9). So the budget ceiling is Jon's; allocation below the ceiling is not.
- New, SUMMARY reads (2026-12-11):
  - Workflow engines: Temporal lists six closed statuses: Completed, Failed, Cancelled, Terminated, Timed Out, Continued-As-New; cancellation is a request the workflow can handle, termination is forced ([docs.temporal.io/workflow-execution](https://docs.temporal.io/workflow-execution); the cancel-vs-terminate detail page was not read). [EXTERNAL EVIDENCE M] Useful distinction: cooperative stop (agent gets a chance to hand over) vs forced stop (harness kills). Another family, "continue as new", maps to our fresh-context resumption.
  - SRE error budgets: Google's example policy says when the budget is exhausted, "halt all changes and releases other than P0 issues or security fixes until the service is back within its SLO"; the page names no override authority except the CTO adjudicating disputes ([sre.google/workbook/error-budget-policy](https://sre.google/workbook/error-budget-policy/)). [EXTERNAL EVIDENCE M, SUMMARY] Lesson: the exhaustion consequence and the override owner are written down in advance, and the consequence is a state change of what is allowed, not a crash.
  - Anytime algorithms: the literature separates interruptible algorithms (can return a result at any moment) from contract algorithms (given the time up front, no result before) ([search hits only: Zilberstein, IJCAI 1999 "Real-Time Problem-Solving with Contract Algorithms"](https://ijcai.org/proceedings/1999/144); not read). [EXTERNAL EVIDENCE L, not opened] Relevance [INFERENCE]: an agent scope should be built interruptible, meaning intermediate state is always a valid, resumable partial result (committed branch state, findings records), so a forced stop loses at most the current step. That is the structural fix for brief 12 lesson 1.
- Ownership check (the architecture doc suggests C4). [INFERENCE] C4 is the natural owner of allocation, but the doc says C4 is in the mutable orchestration layer and "C6, C7, C8, C9 are outside the editable layer so that changing orchestration cannot authorize its own protected edits". A cap that the orchestrator can edit is not a cap. So ownership splits.

### 1.2 RECOMMENDED ANSWER [PROPOSAL, evidence M]
**Ownership split** (one function, three owners, so no component judges its own limit):
| Function | Owner | Why |
|---|---|---|
| Ceiling for the work item (and any raise) | Jon, via C3 (existing P1 item) | Already agreed reserved |
| Allocation of child budgets under a parent, effort sizing, what to do after a non-success outcome (retry, replan, escalate) | C4 | Parent knows the decomposition; this is orchestration |
| Hard enforcement (kill, deny new spawns), fail-closed, headroom for one response plus running children | C9 | Must be outside the editable layer and model compliance |
| Counting and attribution across the whole tree | C10 | Instrumentation, append-only |
| Issuing the terminal outcome "done_verified" | C6 (acceptance) and C7 (merge) only | An agent's claim never closes work (agreed independent verification) |

**Named termination outcomes** (a closed set, written by harness code from observable facts, never by the stopping agent). Drawing on brief 12 patterns, Temporal and the Q13 sketch:
1. `done_verified` (acceptance passed, increment merged or ready).
2. `budget_exhausted_partial` (cap hit; partial result and resume handle exist).
3. `no_progress` (stuck detector fired: repeated state, no new commits or evidence over N steps).
4. `blocked_on_owner` (parked per P3; independent work continues).
5. `failed_verification` (verifier returned findings; see section 3; carries a finding-record id).
6. `denied` (perimeter refusal, C9).
7. `superseded` (Intent or plan version moved; stale by stamp, P7).
8. `stopped_by_standing` (P4 stop or human abort).
Cooperative vs forced is a flag on the record, not a separate outcome. Every outcome writes one **termination record**: outcome, scope id, partial-work refs (branch, finding and evidence ids), resume handle, budget used/remaining, "left undone" in one bounded line, version stamps. Default consequence table (SRE-style, decided in advance): exhausted means degrade (cheaper model tier, read-only), then stop with record; nothing is silently clipped (Codewhale #7434 lesson in brief 12).
- Retry bound: a scope may return through `failed_verification` at most K times per increment (K set by the owner of the plan, default small), then the outcome escalates (C3) rather than loops. This ties B5 to B7.
- Raise rule: C4 may reallocate inside the declared ceiling on a discovery event only (ZEBRA); raising the ceiling is P1.
- Costs: countdown in the brief is a few tokens; the stop controller and C4 read termination records, not transcripts, so per-request context stays small. A stop controller as a model is [HYPOTHESIS]; start with deterministic stuck/overshoot predicates.

### 1.3 Needs Jon
(a) Approve or edit the eight-outcome list; (b) K and the default degradation ladder, or delegate to the plan owner; (c) whether wall-clock is a budget dimension he cares about (his "declared budget" wording does not say).
### 1.4 Cheapest validation
Seeded run of a capped agent with two subagents on an omp-style harness or stub: measure overshoot and whether the termination record plus branch lets a fresh context resume. Pass criterion: resume loses at most one step, zero silent truncation. About 10 runs. (This is the check brief 12 already says is owed.)

---
## 2. B6/J8 Result synthesis by provenance and its owner

### 2.1 What is known
- [brief 09](../briefs/topics/09-result-synthesis.md) is the in-house answer, all [EXTERNAL EVIDENCE M, single-paper, "nothing rates strong"]: select-and-verify beats free-form blending (0.810 vs 0.179 win rate); count independent sources not statements (forwarded copy counts 0.06 to 0.42 of a fresh reading); text-similarity dedup cannot separate copies from corroboration, dedup by evidence ancestry; same-model replicas share errors (correlation about 0.72); majority vote hides correct minorities; aggregators that can inspect trajectories beat summary aggregation; by-reference artifacts and an explicit conflict log. Brief 09 itself flags the gap: most studies vote on whole answers, not merge partial results of different subtasks, which is our main case.
- Adjacent fields (new, SUMMARY): CIA Tradecraft Primer on Analysis of Competing Hypotheses: matrix of hypotheses vs evidence, evidence consistent with all hypotheses is not diagnostic, rank by what is inconsistent ("disprove rather than prove"), test sensitivity to a few wrong or deceptive items, ask what evidence is missing, report weaker hypotheses too ([cia.gov Tradecraft Primer](https://www.cia.gov/resources/csi/static/Tradecraft-Primer-apr09.pdf)). [EXTERNAL EVIDENCE M for the method; no evidence it transfers to agents, L]. GRADE: certainty graded high/moderate/low/very low across risk of bias, imprecision, inconsistency, indirectness, publication bias (+ upgrades) ([gradeworkinggroup.org](https://www.gradeworkinggroup.org/), summary; downgrade rules not read, they live in the GRADE Book). [EXTERNAL EVIDENCE M for domain list, rules unread].
- [AGREED] concern 09 asks for reconciliation "by provenance". Rule conflicts already go to C8 (authority-aware, not recency), code conflicts to C7. Result conflicts between investigators have no owner (J8).

### 2.2 RECOMMENDED ANSWER [PROPOSAL, evidence M for pattern, L for fit]
**Owner: neither C6 nor C8 alone. C4 owns the reduce step; C6 supplies adjudication; C8 is touched only when a result is to become durable.**
- Why not C8: C8's job is moving records across promotion stages and authority-ordered rule conflicts; an investigator result is a task-local proposal (S4) until promoted. Giving it every intermediate reconciliation widens the gate and loads it with transient work. It correctly owns the later step: a reconciled claim that is promoted goes through C8 as usual.
- Why not C6 alone: C6 is defined as accepting against the Contract; making it the synthesizer breaks its independence (it would grade work it blended). But C6 (a fresh-context verifier without the authors' prior) is the right adjudicator for a specific disputed claim.
- Why C4: it is the parent that asked the questions and holds the decomposition, so it can say which claims matter to the plan (J8 is "partial results from different subtasks", brief 09's open case). C4 is mutable, so the rule set (below) must be fixed outside it.
**Procedure** (deterministic first, models last):
1. Children return **claim records**, not prose: claim, evidence roots (ids/URLs/hashes, `cites-earlier` by id rather than restating), checkable-by (test, lookup, none), author model family. Large artifacts by reference. [brief 09 patterns]
2. Harness code groups claims by subject and flags conflicts and shared roots (dedup by ancestry). Only decision-relevant claims (referenced by the plan or a finding) enter the ledger, to bound size.
3. Resolution order, cheapest first: (a) checkable claim, so run the check (test, doc lookup; early generous lookups are already agreed); (b) differing evidence roots, so an ACH-style compare in one fresh C6 context seeing only the disputed claims plus roots, asked which evidence discriminates, not who is right; (c) still unresolved, so keep both visible with a coarse certainty label (GRADE-like: high/moderate/low from unverified, inconsistent, indirect) and route by ownership domain (agent-owned: plan records the uncertainty and proceeds on the lower-cost-to-reverse branch; user-owned: parked question via C3).
4. Never average or majority-vote as the default; vary model family across parallel investigators when the claim is consequential (brief 09 lesson 4).
5. Output: one **reconciliation record** (claims kept, rejected with reason, still-open, evidence roots). That record, not the transcripts, goes into the architect's brief.
- Cost: ledger entries are small and typed; the adjudication context holds only the disputed pair plus roots. Estimated a few hundred tokens per conflict [INFERENCE, uncalibrated].
### 2.3 Needs Jon
Only the unresolved user-owned cases (already covered by ownership routing) and confirming that C4 plus fresh C6 adjudication is acceptable ownership. No new reserved class.
### 2.4 Cheapest validation
Seeded set: 20 investigator pairs with planted contradictions, some sharing one root, some checkable. Measure: false corroboration rate (shared-root copies counted as two), conflict detection rate, correct resolution vs last-writer and majority baselines, context size per resolution. Small; no experiment dependencies.

---
## 3. B7/J7 Verifier-to-architect return path

### 3.1 What is known
- [AGREED] principles section 3: "a verification agent that finds something wrong can pass it back to the architect (95355a69)"; architecture step 7 says "verification may return findings to the architect". No record type, channel, or bound. The architecture has a **rejection payload** for the C7 to builder loop (a different loop). Merge note: Concord's "stated goal with forward-linked discoveries and independent review" was accepted.
- Analogue evidence. Honest labelling: my fetches of the Bugzilla and Cucumber docs returned no lifecycle or failure-report detail (SUMMARY: customizable workflow, details on another page). The following is **general practice from memory, not verified here** [EXTERNAL EVIDENCE L]: defect trackers hold a finding as a record with status lifecycle (open, confirmed, resolved with a resolution value such as fixed/invalid/duplicate/won't-fix, verified), an assignee and a link to the artifact; code review attaches a comment to a specific location with a blocking vs non-blocking distinction and an author reply; BDD tools report a failure per named scenario and step with expected vs actual. Common structure: a finding is anchored to a precise target, states observed vs expected, carries severity, has an owner who may accept or reject with a reason, and closes through a recorded resolution, not by deletion. Brief 07 adds: verifiers "return evidence, not a score" and deny-and-continue with a reason and escalation threshold (3 consecutive or 20 total in Anthropic's auto mode; [brief 07](../briefs/topics/07-verification-and-escalation.md), M).

### 3.2 RECOMMENDED ANSWER [PROPOSAL, evidence M for structure, L for the field list]
**Channel: a record, not a message.** The verifier writes a finding record into task-carried state (S4/S5); C2 delivers it to the next architect context as one brief item (the architect is a fresh context, so no transcript carries over). This reuses existing machinery and adds no standing context.
**Finding record** (bounded; every field short; target at most about 150 words of text in total):
- `id`, `increment id`, version stamps (Intent version, plan version, implementation hash), `anchor` (acceptance clause id, plan element id, or file range).
- `class`: one of plan-flaw, contract-ambiguity-or-conflict, implementation-defect, environment, unverifiable.
- `expected` vs `observed` (one line each) and `evidence` pointers (failing test id and run ref, diff hash). No prose narrative; no proposed fix required (keeps the verifier independent and the record small).
- `blocking`: yes/no.
- `status`: open, accepted, rejected-with-reason, duplicate, resolved, escalated. Supersede, not edit (P7).
**Routing by class** (deterministic, by the harness, not by the verifier's say-so, consistent with P1):
- implementation-defect goes to the builder through the existing rejection-payload path, not the architect.
- plan-flaw goes to the architect; the architect may accept (revise plan) or reject with a recorded reason. A rejection of a finding anchored in a Contract-derived acceptance clause must be confirmed by an independent context (P2-like), else the architect could override its checker.
- contract-ambiguity-or-conflict goes to an amendment proposal via C3 to Jon (the architect cannot change the Contract, principles section 5), classified by ownership domain.
- unverifiable and environment go to C4 and C10 for retry or `blocked_on_owner`.
**Bounds** (minimum context): cap findings per increment (default small, dedupe by anchor), one brief item per class group; loop bound K returns per increment, then outcome `failed_verification` escalates (links to 1.2). Findings are lazily invalidated by version stamp like any record.
- Tradeoff: the typed schema limits expressiveness, so an odd defect may not fit; the `unverifiable` class and an escalated status are the escape. Risk to watch: classification disagreement between verifier and harness; classify the class from anchor type (clause id vs plan id vs file) where possible.
### 3.3 Needs Jon
(a) Whether the K bound and "architect cannot reject a Contract-anchored finding alone" are acceptable; (b) nothing else; the Contract-ambiguity route reuses the amendment action already agreed.
### 3.4 Cheapest validation
Replay 20 to 30 real failures from Jon's repositories (permitted per section 10): hand-label class and target, check the schema captures each in the bound, and count how many a fresh architect context resolves from the record alone (no transcript). Measure brief size added.

---
## 4. Cross-links and not covered
- All three share one primitive: a small typed record delivered by C2, never a transcript. Termination record, claim/reconciliation record and finding record are candidates for a common minimal schema (Q01); they should not be three bespoke formats [INFERENCE].
- Not read: Temporal cancellation page, GRADE Book rules, Bugzilla workflow definition, any code-review or Gherkin report spec, Zilberstein anytime papers; the brief-12 items still unverified (SDK overshoot, LiteLLM fail-open) remain so. No new Q19; no reopened decisions.
