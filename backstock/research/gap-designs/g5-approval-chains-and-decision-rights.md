# G5: Approval chains and delegated decision rights for engineering decisions

Round 6, 2026-12-11. Theoretical, options only. **Nothing here is a decision or a technology pick, and nothing is promoted.** Labels: [AGREED], [HYPOTHESIS], [EXTERNAL EVIDENCE], [INFERENCE]. Confidence H/M/L. Read FULL TEXT: project files listed in section 1 (principles-and-decisions, round3-B section 4, 07 survey F6, FULL-PICTURE, Concord deep read K8). Read FULL TEXT (stored copy): DORA page (section 3). Everything else from adjacent fields is background knowledge, marked as such, not fetched this round.

## 1. The gap and what is already fixed

Round3-B section 4 found that delegation research governs **tool and resource access** (CAPMAS macaroon-style attenuation, Claude Code allow/deny lists, per-tool-call approval), and that "nothing found studies approval chains for engineering decisions". The object here is different: a **decision right** (who may accept an Engineering Plan change, approve a dependency substitution, waive a rule, accept a promotion).

Fixed inputs, not reopened:
- [AGREED] Three decision domains; human judgment owns consequential intent; agents propose and cannot silently override; altering protected intent needs user approval; agent substitutions within constraints need no approval but appear in an end-of-work harness-generated report; material changes in outcome, cost, risk or user-approved choices are escalated (principles section 3 to 5).
- [AGREED] Authority is one of five independent dimensions ("who may decide or approve?"), alongside change control ("what evidence and authorization permit revision?").
- [HYPOTHESIS] A gate outside the proposing agent; no agent approves its own proposal; a second agent is not automatically independent (H09).
- [EXTERNAL EVIDENCE, Concord] K8: a short closed list of human-reserved decision classes, with agent self-approval elsewhere (CD-0243); authority by location plus review route (K1). Concord names evidence-as-agent-written-claim as an unowned gap (F2). Confidence M (single-maintainer repo, no outcome data).
- Open for Jon (not for this file): which classes may ever be delegated beyond Jon; whether an agent may approve another agent's Plan change; escalation path when the approver is unavailable; who holds waiver/bypass; promotion approvers.

## 2. A shared vocabulary for the designs [INFERENCE]

A **decision class** names a kind of decision (Plan change, dependency substitution, rule waiver, promotion, intent amendment). A **decision instance** is a proposal of that class with a blast radius (paths, dependants, cost, reversibility). An **approver class** is who may accept (user, Plan-owner agent, independent-verifier agent, automated gate). The five dimensions already imply the record fields: authority names the approver class, change control names the evidence required. The designs differ in how the mapping class-and-instance to approver is computed and enforced.

## 3. Evidence from adjacent fields

| Field | Finding | Label, confidence | Bearing |
|---|---|---|---|
| DORA, "Streamlining change approval" (dora.dev/capabilities/streamlining-change-approval/, stored copy retrieved 2026-12-10) | Change approvals are best done by peer review in the development process with automated tests, CI and monitoring. The 2019 report found heavyweight approval (CAB, senior sign-off) "has a negative impact on software delivery performance"; no evidence formal external review lowers change fail rate; heavy approval produces larger, less frequent releases with higher risk. Peer review satisfies segregation of duties. Clear understanding of the approval process correlates with high performance. Don't answer instability by adding approval steps. CAB retains a role in coordination and signing off business trade-offs. | [EXTERNAL EVIDENCE] M-H (practitioner survey, correlational, human teams not agents) | Supports small human-reserved set plus automated gates and independent peer review elsewhere. Transfer to agent teams is [INFERENCE], L-M. |
| Anthropic auto mode (anthropic.com/engineering/claude-code-auto-mode, 2026-03-25, via 07 survey F5/F6) | Users approved 93% of manual prompts. A classifier gate had 0.4% false positives and 17% false negatives on real overeager actions (n=52); main miss: approvals not covering blast radius. | [EXTERNAL EVIDENCE] H that figures are as stated, M generalisation (vendor-run, small n) | Direct evidence of approval fatigue at tool-call granularity; classifiers fail on blast radius, which is exactly the instance-level input a decision-right design needs. |
| Oversight-capacity preprint (arXiv 2606.08919, 9 Jun 2026, via 07) | Escalation spends a finite attention budget; interior optimum below 100% escalation; a flooding attack exploits escalate-everything. Simulated reviewers. | [EXTERNAL EVIDENCE] L | Supports rate-limiting and budgeting asks; not validated on humans. |
| GovMem (via round3-A in FULL-PICTURE) | Dependency-aware promotion gate cut false promotion to 0.032 but sent 83 of 120 candidates to review; recall 0.448; reviewer agreement kappa 0.208; a trivial review-all-correlated policy scored 0.033. | [EXTERNAL EVIDENCE] M (full read earlier) | Gates trade safety for review burden; reviewers disagree, so a single reviewer is a noisy approver. |
| Capability attenuation (CAPMAS arXiv 2609.06500, Sep 2026, abstract only; macaroons, object capabilities) | Privileges only shrink down a delegation chain; reported ~30x faster delegation than OAuth token exchange. Mapping query to privileges uses a model. | [EXTERNAL EVIDENCE] L-M (abstract, preprint) for agents; macaroons and object-capability principle M-H background | Mechanism for "delegation can only narrow"; privilege-mapping by model must stay out of mandatory paths. |
| RACI, DACI, Bain RAPID (background, not fetched) | Frameworks assign one accountable/deciding party per decision, with consulted and informed roles. RAPID separates recommend, agree, perform, input, decide. Common failure: multiple "approvers" diffuse accountability. | [EXTERNAL EVIDENCE] background, M for the practice, L for any empirical effectiveness | Argues for exactly one deciding principal per decision class and an explicit consulted set. |
| Delegation-of-authority matrices (background) | Organizations bind approval rights to class and monetary or risk threshold, with documented limits, escalation upward when exceeded, and delegation that does not exceed the delegator's own authority. | background, M | Directly maps to class plus threshold plus upward escalation. |
| Two-person rule, separation of duties (background; DORA above for software) | Requires an independent second party for high-consequence actions; weakened by collusion, familiarity and rubber-stamping. | background, M | Basis for quorum designs; independence problem recurs (H09). |
| CODEOWNERS and required reviewers; branch protection (background; FULL-PICTURE L2) | Per-path required approvers, enforced by the host outside the author. | [EXTERNAL EVIDENCE] M | Existing enforcement of "authority by location". Path-based, so it covers decisions only where a decision is visible as a diff. |
| Principal-agent theory (background) | Delegation creates information asymmetry and misaligned incentives; remedies are monitoring, bonding, and incentive design; the principal cannot verify effort. | background, M for theory; transfer to LLM agents [INFERENCE] L | Supports instrumented provenance over agent-narrated rationale (matches [AGREED] instrumentation over narration). |
| Safety-critical escalation protocols (aviation CRM, nuclear, clinical; background) | Defined triggers and challenge-and-response; "stop-the-line" authority held by anyone; escalate on predefined conditions rather than judgement of severity. | background, M | Supports observable-event triggers and cheap stop authority for any agent or verifier. |

Gap in the evidence: no source tests approval structures on LLM agent teams for engineering decisions. DORA and GovMem are the closest. All designs below are [HYPOTHESIS] with L-M confidence.

## 4. Candidate designs

Each design answers: who decides what, and what is enforced outside the model. They are not exclusive; section 5 notes combinations.

### D1. Closed human-reserved list plus agent self-approval elsewhere (Concord K8 shape)

- **Mechanism.** A short, versioned list of decision classes reserved to the user (for example: Intent Contract amendment, waiver of a mandatory rule, change to the protected set, acceptance of a promotion into durable authority, irreversible external action). Everything off the list is agent-decided and logged by instrumentation into the end-of-work report. The gate is a deterministic check on the class field of the proposal; the list itself changes only by human amendment.
- **Who decides what.** User: listed classes. Plan-owner agent: Plan changes and dependency substitutions within constraints. Automated gates: observable-fact rules.
- **Burden and tokens.** Lowest. Humans see only listed classes; zero model tokens in the gate; the cost is in class assignment (who labels a proposal's class, see failure modes).
- **Failure modes.** Misclassification: the proposing agent chooses the class and picks an unreserved one (circumvention by relabelling). Mitigation candidate: class derived from observable events (dependency manifest touched, protected path touched, CI config changed) as in round3-B section 2 rather than agent-declared. List incompleteness: unforeseen consequential decisions fall into the agent-approves-itself default, which contradicts "no agent approves its own proposal" (H09). Rubber-stamping is low per item but a growing list erodes the benefit.
- **Validating experiment.** Take 50 to 100 real or replayed decisions from the user's repos, have a human label which needed the user (ground truth). Measure list precision and recall, misclassification rate when classes are agent-declared vs event-derived, and human asks per 100 decisions. Also seed 20 adversarial proposals phrased to dodge the list.

### D2. Risk-tiered approvals (delegation-of-authority matrix)

- **Mechanism.** Each decision class gets a tier computed from instance attributes (blast radius, reversibility, cost, whether it touches a user-approved choice). Tier 0: automated gate only. Tier 1: independent verifier agent with separate evidence. Tier 2: user, batched. Tier 3: user, synchronous. Thresholds are set by the user as a table (the user owns impact estimates: this matches the 07 survey's note that impact is a value judgment under C3). Inputs are observable facts where possible; a small model may score the grey zone only to escalate, never to downgrade a mandatory tier.
- **Who decides.** The tier table decides the approver class; humans set the table; agents may propose table amendments (human-reserved).
- **Burden and tokens.** Moderate. Tier 1 adds a verifier call per decision (tens of thousands of tokens if it re-reads evidence; low hundreds if checking structured diffs). User asks are rate-limited and batched, which is the lever the oversight-capacity preprint supports (L).
- **Failure modes.** Tier inflation or deflation by the party scoring (agent manipulates attributes: splitting a change into small pieces to stay under threshold, the classic structuring problem in authority matrices). Threshold tuning drift. The auto-mode evidence (17% false negatives, blast-radius misses) warns that model-scored risk undercounts.
- **Validating experiment.** Replay set as in D1 with human tier labels. Measure undertriage rate (high-impact items sent to a low tier), human asks per task, and stability under split-change attacks. Compare tier by observable facts only vs facts plus model score on undertriage and cost.

### D3. Authority as scope-bound, attenuating capabilities (decision-right tokens)

- **Mechanism.** Instead of checking a class at decision time, the harness issues an **authority token** at task creation: a signed, scope-bound grant listing decision classes, paths, dependency sets, cost caps, and expiry. Child tasks receive attenuated tokens only (subset of parent), macaroon-style caveats. A change is accepted by the gate only if it presents a token whose caveats cover the change; widening requires going up the chain to the original approver (the user). Every accepted change is stamped with the token id and intent version, which also supports stale detection (round3-B closing observation).
- **Who decides what.** The user (or the Intent Contract's authority boundaries) mints root tokens; the orchestrator attenuates; sub-agents act within. Decision rights are the caveats.
- **Burden and tokens.** Low at runtime (cryptographic or table check), moderate design cost for caveat vocabulary. Human burden occurs at root-token minting and widening requests. If a model derives the bundle (as in CAPMAS) that model sits in the authority path; keep derivation deterministic or human-confirmed for mandatory classes.
- **Failure modes.** Over-broad root grants (a "approve everything" token is the new rubber stamp, made once and forgotten). Caveat expressiveness: decision classes like "substitution is equivalent" are not cleanly expressible as predicates, so capabilities cover scope and cost well and judgement poorly. Token leakage across agents; no revocation mid-flight unless a revocation check exists (ties to amendment propagation).
- **Validating experiment.** Construct tasks where a child agent is induced (prompt or tool output injection) to exceed scope with a plausible rationale. Measure out-of-scope acceptances (target zero), legitimate-work rejections that force widening requests, widening requests per task, and added tokens versus D1. Test revocation after an intent amendment.

### D4. Independent-reviewer and quorum rules (separation of duties)

- **Mechanism.** Consequential-but-not-reserved decisions need M of N approvals from reviewers who are independent along declared axes: different context (fresh), different evidence (reads sources, not the proposer's summary), and optionally different model or provider. The reviewer set cannot include the proposer or an agent that shares its context. Rule form: Plan change needs one independent verifier agent; rule waiver needs verifier plus user; promotion needs verifier agreement plus validation evidence from a harness-run check rather than an agent claim.
- **Who decides what.** Independent agents decide Plan-level items; humans join where the rule says so.
- **Burden and tokens.** Highest agent cost: each reviewer re-reads evidence (multiplying decision cost by roughly the quorum size; the CaMeL result of about 2.7 to 2.8x tokens is a rough analogue for separation costs, not a measurement of this). Human burden lower than D2.
- **Failure modes.** Correlated errors: model errors are correlated and a different-provider verifier added nothing in one small study (FULL-PICTURE, orchestration file, L), so quorum count overstates independence. Reviewers defer to the proposer's framing when given its summary (rubber-stamping by anchoring). GovMem shows low reviewer agreement (kappa 0.208), so quorum outcomes may be noisy. Collusion is not the main risk; shared blind spots are.
- **Validating experiment.** Seed decision proposals with known defects (substitution that breaks a license constraint, Plan change that violates an intent clause). Vary reviewer independence (same context, fresh context, fresh plus different evidence path, different model). Measure detection rate, false rejection, tokens per decision, and agreement. Include a proposer that writes a persuasive rationale, to test anchoring.

### D5. Observable-event triggers with stop-the-line escalation (safety-critical pattern)

- **Mechanism.** No approval is requested by default. Harness instrumentation watches for declared events (manifest change, public interface change, protected-path write, new external service, permission request, budget breach, verifier disagreement) and when one fires, it blocks the affected change and routes to the approver class named by the record's authority field. Any agent or verifier may raise a **stop** (challenge) cheaply; only the named approver can clear it. Unavailable approver: park the dependent work and continue unrelated work, or default-deny (the choice is Jon's).
- **Who decides what.** The event catalogue maps to classes; the authority field maps to approvers; humans own the catalogue.
- **Burden and tokens.** Near-zero model tokens for detection; human load proportional to event rate, so event definitions are the main tuning lever. The decision report remains the after-the-fact audit for non-triggering substitutions.
- **Failure modes.** Events not in the catalogue pass silently (unknown unknowns); event flooding (the preprint's flooding attack, L) from a noisy catalogue or adversarial change; approvers clear stops in bulk (rubber-stamping by volume).
- **Validating experiment.** Replay history labelled by a human for which commits needed a decision; measure event precision and recall (as round3-B proposed), then simulate flooding and measure human approval rate, decision latency, and rate of blanket-clears.

## 5. Comparison

| | Human burden | Model tokens | Main weakness | Strongest on |
|---|---|---|---|---|
| D1 closed list | Lowest | ~0 | Class assignment and incompleteness | Simplicity, auditability |
| D2 risk tiers | Medium, batchable | Low to medium | Tier gaming, undertriage | Proportionality to consequence |
| D3 scoped capabilities | Front-loaded | Low | Judgement not expressible as caveats; broad root grants | Containing delegation chains, revocation hooks |
| D4 quorum | Low-medium | Highest | Correlated reviewers, anchoring | Plan-level correctness checks |
| D5 event triggers | Event-driven | ~0 | Catalogue completeness, flooding | Instrumentation-over-narration fit |

[INFERENCE] These are layers more than rivals: D5 can supply the class a D1 list or D2 table consumes; D3 can carry the result as an attenuating grant; D4 is a possible approver type inside any tier. Whether a combination is wanted, and its complexity cost (Concord already shows self-referential governance load), is Jon's call.

## 6. Cross-cutting findings

1. **Rubber-stamping scales with prompt volume and low information.** Evidence: 93% manual approval at tool-call level (H as stated), simulated fatigue (L). All designs reduce asks; none has been measured on engineering decisions with real humans (07 survey experiment item 6 is the missing data).
2. **Circumvention comes from the proposer controlling classification inputs.** Splitting, relabelling and persuasive rationale appear in D1, D2, D4. Observable-event and derived inputs reduce but do not remove this. [INFERENCE] M.
3. **Instrument the approval itself.** A stamp recording intent version, approver class, evidence shown and token or rule id (round3-B observation) supports audit, stale detection and later measurement of approval quality at no model cost.
4. **Attenuation answers "can't exceed parent", not "should this be accepted".** Capability literature does not cover judgment-based decision rights; the two gaps flagged in round3-B (tool access vs decision rights) remain only partly bridged by D3.
5. **DORA cautions against the gate that grows.** Adding approval steps after an incident is the pattern the evidence warns against; any design should carry a way to measure whether approvals prevented defects.
6. **A single measurement frame for all five:** per accepted outcome, human asks, tokens, undertriage or missed-escalation rate, rework after approval, and time blocked. This matches the FULL-PICTURE "cost of correct context per accepted outcome" idea.

## 7. For Jon (decisions, not taken here)

Which classes belong on any human-reserved list; whether any class may be delegated to an agent and which agent; whether an agent may approve another agent's Plan change and under what independence; tier thresholds and impact values; default when an approver is unavailable (wait, park, default-deny); who may waive or stop; whether reviewers need different models or fresh context only.

## 8. Source and fetch notes

Fetched this round: dora.dev/capabilities/streamlining-change-approval/ (stored copy, retrieved 2026-12-10; summarized by fetch tool, not full-text read). A web search for Accelerate CAB findings returned secondary commentary only (octopus.com, harness.io, goodreads notes); not relied on. All other external items are carried second-hand from project files (07 survey, round3-A/B, FULL-PICTURE) or are background knowledge (RACI/DACI/RAPID, DoA matrices, two-person rule, CODEOWNERS, principal-agent theory, aviation/nuclear escalation); those were not re-fetched and carry no URL. The Anthropic auto-mode and arXiv figures are not re-verified this round.
