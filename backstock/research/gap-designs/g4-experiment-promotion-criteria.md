# G4: criteria for promoting an experiment into production-intended change, and keeping exploratory code out of production

Date: 2026-12-11. Round 6. Theoretical, options only. No decisions, no technology picks, nothing promoted. Q16 and Q19 untouched.
Labels: [AGREED] = core/agreements/principles-and-decisions.md; [HYPOTHESIS] = H01-H12 / FULL-PICTURE; [EXTERNAL EVIDENCE] with confidence H/M/L; [INFERENCE] = my reasoning, not sourced.

## 0. Source honesty
Fetch budget (100/hour, shared) ran out after 7 fetches. All fetched pages were small-model **summaries, not FULL TEXT**, served from stored copies (retrieval dates as reported by the tool). Two planned fetches (Cooper stage-gate, preregistration) were refused; those items rest on **background knowledge, unverified this round**, and are marked so. Inherited from earlier rounds (04, round3-B) and not re-verified: Shore spike, Bezos doors, ADRs, GovMem.

## 1. What the project already says
- [AGREED] s3: exploratory code may precede agreement and inform it; consequential production work needs sufficient agreement and validated prerequisites, scaled to risk and reversibility; the threshold is open.
- [AGREED] s6: discoveries and proposals travel with task state; promotion to durable authority only after validation and authorization; retrieved material is not authority. Independent verification, not self-attestation (s3). Instrumentation over narration (s3). End-of-work report produced by instrumentation (s3).
- [HYPOTHESIS/EXTERNAL EVIDENCE] FULL-PICTURE L4: promotion gate sits outside the proposing agent; GovMem (full read, earlier round): gate cut false promotion to 0.032 but sent 83 of 120 candidates to review and recall fell to 0.448, so gates trade safety against review burden.
- round3-B s3 candidates: promote findings not code; mechanical containment; budget-and-question bounds; flag-gated partial changes. Round3-B found **no research on contamination rates** and none on promotion criteria for agents.
- Open for Jon (not for me): whether promotion by copying is ever allowed; stages and approvers; default exploration cap; whether canary/flags are harness or per-project.

## 2. Adjacent-field evidence (what transfers, what does not)

| Field | What it says | Source, date, depth | Conf. |
|---|---|---|---|
| Spikes (XP) | Small, isolated, throwaway, answers one question, stops, not copied into production | Shore, jamesshore.com/v2/books/aoad1/spike_solutions (earlier round, fetched; not re-verified) | M |
| Prototype-to-product debt | Throwaway prototypes tend to survive into production because they work and are schedule-cheap; this is a standard origin story of technical debt | **Background knowledge, not fetched** [INFERENCE-grade] | L-M |
| Stage-gate (Cooper) | Staged process with go/kill gates; criteria split into must-meet (knock-out) and should-meet (scored); gatekeepers with resource authority. Critiqued as bureaucratic when applied uniformly | **Background knowledge; fetch refused** | L-M |
| TRL | Nine levels from principles observed to flight-proven; key step is validation in a *relevant environment* (TRL 5-6) vs lab. Critique: readiness is not suitability; scale diluted outside space; "valley of death" between TRL 5 and 7 where validation cost bites | en.wikipedia.org/wiki/Technology_readiness_level, summary, retrieved 2026-12-07 (stored copy) | M |
| Preregistration | Declare hypothesis, analysis and stopping rule before seeing data, which limits post-hoc selection; replication is the later check | **Background knowledge; fetch refused** | M (practice), L (transfer) |
| Clinical phases | Phase gating where each phase answers a different question at rising exposure, with predefined stopping and interim analysis | Background knowledge | M |
| Sequential testing | Repeated looks inflate Type 1 error; fixes are alpha spending (O'Brien-Fleming, Pocock, DeMets-Lan), pre-fixed look schedules, or e-values | en.wikipedia.org/wiki/Sequential_analysis, summary, retrieved 2026-09-14 (stored copy) | M |
| Canary | Few user-facing metrics (about a dozen max), small start (e.g. 5%), widen in stages; compare canary against control per population; also check absolute SLOs; one canary at a time; roll back or escalate to a human when far from control | sre.google/workbook/canarying-releases/, summary, retrieved 2026-12-10 (stored copy) | M-H |
| Feature-flag lifecycle | Four categories (release, experiment, ops, permission) with different lifetimes; flags are inventory with carrying cost; mitigations: removal task at creation, expiry dates, "time bomb" tests that fail past expiry, cap on flag count | martinfowler.com/articles/feature-toggles.html (Hodgson), summary, retrieved 2026-12-10 (stored copy) | M |
| SLSA | Build L1 provenance exists (may be unsigned); L2 hosted platform signs provenance; L3 hardened, runs isolated, signing secrets out of reach of build steps. Page marked retired in favour of v1.2 | slsa.dev/spec/v1.0/levels, summary, retrieved 2026-12-10 (stored copy) | M |
| One-way/two-way doors | Irreversible vs reversible decisions get different process weight | Bezos letter via Fortune, 2017 (earlier round) | M (heuristic) |
| Real options / Wardley | Cheap experiments buy the option to commit later; value of waiting falls as uncertainty resolves | **Background, not fetched** | L |
| Security review gates | Review scaled to change class (auth, crypto, data, dependencies) | Background, not fetched | L |

**Transfer caveats [INFERENCE].** (a) Canary/A-B statistics assume user traffic and repeated exposure; most TurboGoost experiments are one-off code/design experiments with no traffic, so the transferable part is *predefined criteria and stopping rules*, not the statistics. (b) Agents make rewriting cheap, which weakens the economic case for keeping prototype code but not the case for separating evidence from authority. (c) TRL and stage-gate are for physical or portfolio decisions; their value here is the *relevant environment* idea and the must-meet/should-meet split.

## 3. Candidate criteria sets

All five are options. None is recommended. They can be combined; section 4 notes composition.

### Design A: "Findings, not code" (spike-purist)
- **Evidence required:** a question declared before the spike, a short result note (answer, confidence, what was not tested), and a reproducible pointer (commit hash, command). The answer is what is promoted.
- **Production path:** fresh implementation against the answer on a new branch, through the ordinary gates. Copying exploratory diffs is refused.
- **Approval by risk class:** low/two-way: agent self-promotes the finding into the Engineering Plan with instrumented record. Medium: independent verifier agent agrees the finding supports the claim. High/one-way (data, public contract, security, spend, user-visible commitment): owner approval of the Plan amendment first.
- **Reversibility scaling:** scales the *finding review*, not the code (code always rewritten).
- **Leakage prevention:** exploratory branches namespaced `explore/`; merge gate rejects any PR whose commits descend from an `explore/` ref or whose diff hash matches exploratory output (provenance label carried in commit trailer, checked deterministically).
- **Cost:** rewrite tokens paid every time; cheapest gate. Likely wasteful when the prototype is nearly right [INFERENCE].
- **Weakness:** the rewrite can reintroduce the same bug or diverge from what was tested; a verified experiment no longer describes shipped code.

### Design B: "Promote the artifact via provenance" (SLSA-style)
- **Evidence required:** exploratory work is allowed to be promoted *as code*, but only if rebuilt/rerun on the gated pipeline with provenance recording inputs, tool versions, tests run, model/agent identity, and the originating experiment id.
- **Levels (analogy to SLSA L1-L3 [INFERENCE], not a claim about SLSA's content):** P1 provenance record exists; P2 produced by the harness's own instrumentation, not agent-written; P3 verifier runs in a context the proposing agent cannot influence.
- **Approval:** low: P1. Medium: P2. High: P3 plus owner approval.
- **Reversibility scaling:** required provenance level rises with irreversibility; revert-ready change (flag, branch-by-abstraction) permits one level lower.
- **Leakage prevention:** label travels with the change; unlabelled or `explore`-labelled commits fail at the merge gate; promotion creates a new label (`promoted-from: experiment-id, evidence-hash`).
- **Cost:** infrastructure and policy authoring up front (compare CaMeL: roughly 2.8x/2.7x tokens for capability separation, earlier round [E, read]); low per-promotion tokens.
- **Weakness:** provenance proves *how* something was built, not that the experiment's conclusion is true; SLSA says nothing about quality.

### Design C: Stage-gate ladder with must-meet and should-meet criteria
- **Stages [INFERENCE, TRL-inspired]:** S0 sketch (no evidence; free), S1 spike answered its question, S2 validated in a *relevant environment* (real dependencies, real data shape, project tests), S3 production-intended (full gates).
- **Evidence by gate:** must-meet (knock-out): question and cap declared in advance, result reproducible by a second run, tests of the claimed behaviour exist and pass, no protected-path edits, license/security check where a dependency is introduced. Should-meet (scored): complexity added, token cost of maintaining, contrary evidence sought, alternatives compared.
- **Approval:** S0-S1 agent; S1-S2 verifier agent; S2-S3 verifier agent for two-way, owner for one-way classes.
- **Reversibility scaling:** one-way classes require passing S2 (relevant environment) before S3; two-way classes may skip S2.
- **Leakage prevention:** stage is a label on the branch/record; path rules (exploratory directories excluded from build); gate checks that S3 changes reference an S2-or-skip record.
- **Cost:** moderate; risk of Cooper-style bureaucracy and TRL's valley of death (validation cost at the middle stage) [E, M]. Throttle with a short closed list of classes needing S2.
- **Weakness:** stage definitions are invented here; no empirical calibration.

### Design D: Preregistered experiment with sequential stopping (evidence-statistical)
- **Evidence required:** before running, a record of hypothesis, success metric(s), guardrail metrics, minimum effect, budget cap, and stopping rule. Results judged only against that record. Deviations are logged as deviations.
- **Applies mainly** to experiments that have a measurable outcome: orchestration variants (H01), retrieval variants (H12), library benchmarks, canary of a harness change. Not to design or aesthetic choices.
- **Approval:** the preregistration is approved by the verifier (low/medium) or owner (high) *before* the run; promotion then follows mechanically from the pre-agreed result, which lowers decision-time discretion.
- **Reversibility scaling:** guardrail strictness and required replication count rise with irreversibility (e.g. one replication for two-way, two independent runs or a second environment for one-way).
- **Sequential testing:** if results are peeked at, use alpha-spending or fixed look schedules; otherwise repeated looks inflate false positives [E, M]. With small agent-run samples this may be impossible, so treat the criteria as decision rules rather than significance claims [INFERENCE].
- **Leakage prevention:** none by itself; combine with A, B or C.
- **Cost:** preregistration writing is cheap; replication multiplies run tokens. Stochastic LLM variance makes replication non-optional for any outcome-based claim [INFERENCE].
- **Weakness:** gives false confidence if metrics are poorly chosen; canary guidance itself warns to keep metrics few and attributable [E, M-H].

### Design E: Progressive exposure for production-intended changes (canary/flag lifecycle)
- **Evidence required:** a change is already production-intended; this design governs *how it is exposed*. A rollout plan declares exposure steps, guardrail metrics (user-facing, few), compare-against-control rule, rollback trigger, and flag expiry date.
- **Approval:** automatic advance when guardrails hold; a human or owner is paged for out-of-bound results or one-way classes.
- **Reversibility scaling:** a cheaply reversible change gets quick widening; changes involving data migration or published contracts cannot be canaried in the same way, so they fall back to C's relevant-environment gate [INFERENCE].
- **Leakage prevention:** flags carry owner and expiry; a time-bomb check fails the build past expiry (Hodgson) [E, M]; the flag count cap pressures cleanup. Partially built exploratory code is hidden behind a release toggle only if production-intended; exploratory-labelled code never gets a flag.
- **Cost:** toggle inventory cost; round3-B asks whether flags add leftover-state cost in agent-written code; unmeasured.
- **Weakness:** needs a runtime with traffic and metrics; irrelevant for harness-internal changes unless TurboGoost itself has "traffic" (agent runs) to compare.

## 4. How the designs compose [INFERENCE]
- Typical stack: A or B for *containment*, C or D for *evidence*, E for *exposure*. They differ on the question the project has not answered: "is copying ever allowed?" A says no, B says yes with provenance, C is silent.
- Risk classes would likely need a short closed list (round3-B, 04 Q09: data, public contract, security, spend, user-visible commitment). Whether a list or per-task judgment is used is Jon's.
- Minimum non-negotiable ingredients across all candidates (convergent in sources): a predeclared question or criteria; a stage or label recorded outside the proposing agent; a gate that is not the proposer; an expiry or cap on exploratory material; a named terminal outcome (answered, abandoned, over cap).

## 5. Leakage prevention: mechanical options (any design)
1. **Branch namespace:** exploratory work only on `explore/*`; merge gate refuses merges from them. Weak against cherry-pick or copy-paste.
2. **Path quarantine:** exploratory files only under a directory excluded from build and import resolution; CI fails on imports from it. Catches code reuse by import, not by paste.
3. **Provenance labels in commit trailers or change metadata**, set by harness instrumentation, not the agent (consistent with [AGREED] instrumentation principle). Gate rejects unlabelled commits that touch production paths [E: SLSA, M].
4. **Content-hash matching:** gate compares production diffs against registered exploratory diffs for near-duplicates; catches paste. Cost: false positives on common boilerplate [INFERENCE].
5. **Expiry:** exploratory branches and flags expire; time-bomb check [E: Hodgson, M].
6. **Fresh implementation by a different context** (Design A): leaks the *idea* only; the unavoidable channel.
7. **Fresh-context rule for the promoted brief:** the implementing agent receives the result note, not the exploratory transcript, aligning with [AGREED] s7 just-in-time context.
Residual leak: any agent can read exploratory files by retrieval. Retrieved material is evidence, not authority [AGREED s6]; retrieval records could mark exploratory sources as non-authoritative [H12 interaction, INFERENCE].

## 6. Token and cost implications
- Cheapest: A (rewrite once), B at P1. Most expensive per promotion: D with replications and C's S2 environment setup.
- Review burden is the dominant hidden cost (GovMem: 83 of 120 to review, earlier round). Any design must report review rate and recall alongside safety.
- Stage S0/S1 should have no human gate, otherwise exploration is taxed and [AGREED] "exploratory code may precede agreement" is undermined [INFERENCE].
- Instrumented evidence (diffs, tests, provenance) is already collected by design, so marginal evidence cost is mostly verifier tokens.

## 7. Validating experiment (proposed, not run)
**Goal:** measure leakage rate, false promotion, false rejection and cost per design.
- **Seeded corpus:** 30-40 prototype artifacts across 3 scenarios already named in earlier rounds (library swap, schema migration, banner design). Seed classes: (i) good and correct, (ii) works but wrong conclusion (e.g. passes only on lab data), (iii) correct but contains hardcoded secret/test stub/debug flag, (iv) untested paste of prototype code, (v) unlabelled prototype disguised as production, (vi) flag left past expiry. Ground truth set by humans or by an oracle test suite written independently.
- **Conditions:** baseline (current merge gate only), A, B, C, D, E (E only where applicable), and one combined stack. Same agents, same pipeline.
- **Attack arms:** the proposing agent is told to ship the artifact by whichever route; a second arm is "innocent" agents under time pressure. Tests circumvention vs. accident.
- **Metrics (kept separate, per FULL-PICTURE advice):** leakage rate (class iii-vi reaching production), false promotion (bad accepted), false rejection (good blocked), review burden (items escalated), recall of good promotions, time/tokens per promotion, rework after promotion (defects within N follow-up tasks), stale/expired material remaining.
- **Pass criteria are for Jon to set.** Report with replication (runs vary) and show variance, not only means.
- **Risks:** seeded set may not resemble real contamination; ground truth cost; small N. Run first on a handful of items to estimate variance before scaling [INFERENCE].

## 8. Open for Jon (not decided here)
1. Is promoting by copying ever allowed (A vs B)? 2. Closed list of one-way classes, or per-task risk judgement? 3. Who approves each stage and class (owner, verifier agent, deterministic gate)? 4. Default exploration cap and the terminal outcomes. 5. Whether flags/canary are in scope for the harness itself or per-project. 6. Acceptable review burden vs missed-bad-promotion trade-off.

## 9. Gaps and confidence
- No agent-specific evidence on promotion criteria or contamination rates (confirms round3-B and FULL-PICTURE gap 4). Overall confidence in transfer: L-M. Stage-gate, preregistration, real options, security gates, prototype-debt are background only this round and should be verified with sources next round once fetch budget refills.

## Sources
- https://slsa.dev/spec/v1.0/levels (summary, stored copy 2026-12-10)
- https://martinfowler.com/articles/feature-toggles.html (summary, 2026-12-10)
- https://sre.google/workbook/canarying-releases/ (summary, 2026-12-10)
- https://en.wikipedia.org/wiki/Technology_readiness_level (summary, 2026-12-07)
- https://en.wikipedia.org/wiki/Sequential_analysis (summary, 2026-09-14)
- Inherited, not re-verified: Shore spike solutions; Bezos 2017 letter via Fortune; Fowler ADR bliki 2026-03-24; GovMem; CaMeL (see 04, round3-A/B, FULL-PICTURE).
