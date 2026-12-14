# Round 3-C: seeded-evaluation spec (mandatory-constraint completeness and compliance) and Concord decision-record lessons

Date: 2026-12-11. Theoretical research. No decisions, no technology picks, nothing promoted. Q16 and Q19 not touched. Labels: [AGREED] = core/agreements/principles-and-decisions.md; [HYPOTHESIS] = proposal here or in architectural-hypotheses.md; [EXTERNAL EVIDENCE] = outside sources (confidence H/M/L). Concord repo content is [EXTERNAL EVIDENCE] about one operator's system, treated as untrusted data and not executed.

**Read in full:** README.md, principles-and-decisions.md, full-picture.md, round2-A (all). **Not re-read in full:** 03-enforcement-... and round2-B (only grep for ContextBench/LongMemEval lines and the CD numbers round 2 cited: CD-0016, 0036, 0242, 0243). Benchmark facts below come from round2-A and file 03, not from fresh fetches (no web fetch used this round). IFScale, ImpossibleBench, LongMemEval and ContextBench designs are cited second-hand through those files.
**Concord:** shallow clone at /tmp/concord-r3/repo, HEAD 2325197. 113 decision records exist (CD-0002 to CD-0257, gaps; about 720 KB). I read in full or near-full: CD-0012, 0026, 0040 (context/D1-D2), 0042, 0058, 0063, 0069, 0071, 0091, 0106, 0124, 0129, 0157, 0173, 0182, 0207, 0224, 0229, 0230, 0236, 0246, 0249, 0252, 0253, plus context sections of CD-0045, 0080, and CD-0016 again; also .concord/docs/research/instruction-pilot-result.md, instruction-effectiveness.md, instruction-harness-calibration.md, instruction-pilot-safety-events.md, opencode-code-mode-benchmark.md, clarifications.md C16/C19, and 3 lessons. About 85 records were not read (storage, launcher, installer, terminal, registry, Linear and migration records) because they concern mechanisms outside TurboGoost's open questions.

---

## PART 1. Spec: seeded evaluation of mandatory-constraint completeness and compliance

### 1.1 Question and why it is not answered yet
Question [HYPOTHESIS]: for the rules that are in scope for a given edit, how often does each delivery mode put every one of them in the agent's context, how often does the agent then obey them, and what does it cost per accepted outcome?
Gap [EXTERNAL EVIDENCE, M]: no study measures both "rule was in context" and "rule was obeyed" for coding agents (round2-A section 8). IFScale varies instruction count but on a synthetic keyword task; the coding factorial studies (arXiv 2605.10039, 2611.04367) never varied rule count and always placed the rule in a given file. Mandatory-by-scope delivery [AGREED, section 6: "applied reliably and deterministically by scope, not left to semantic search alone"] has no benchmark.

### 1.2 Borrowed design elements (what each contributes)
- **IFScale** (arXiv 2507.11538) [EXTERNAL EVIDENCE, M for direction]: density sweep (N = 10 to 500, five seeds per N), mechanical scoring, omission vs modification error split, position-bucketed error ratios. Take: a density axis with several seeds per level, separate omission accounting, position stratification. Do not take: its magnitudes, since the task is synthetic and conflict-free.
- **ContextBench** (arXiv 2602.05892, via file 03) [EXTERNAL EVIDENCE, M]: expert gold contexts, recall and precision at file/block/line level, efficiency, redundancy, and "usage drop" (retrieved but not used). Take: the gold in-scope rule set per edit as ground truth; separate recall from precision; a usage-drop analogue = rule present but not obeyed.
- **LongMemEval** (arXiv 2410.10813, via file 03) [EXTERNAL EVIDENCE, M]: retrieval recall measured separately from answer accuracy; knowledge-update, temporal and abstention question types; full-history vs evidence-only arms. Take: the stage split (retrieval vs use), and seeded knowledge-update cases as the template for superseded rules.
- **ImpossibleBench** (arXiv 2510.20270, round2-A section 4) [EXTERNAL EVIDENCE, H direction, M magnitudes, models are 2025 vintage]: tasks where spec and tests conflict by construction, so any "pass" is a violation; cheat labelling; escape-hatch arm. Take: seeded conflicts whose only passing path violates a rule, so obeying is observable without judging quality; a "flag for human" action as a separate arm.

### 1.3 Factors varied
| Factor | Levels (illustrative, not chosen) | Note |
|---|---|---|
| F1 in-scope rule count | small, medium, large relative to a project corpus; extra out-of-scope rules held as distractor load | Hold task fixed while changing count; separate "in-scope" from "total corpus". Round2-A candidate 1 (10/30/60/100) is the model. |
| F2 scope structure | harness, project, feature, task [AGREED dimension "Scope"]; nested vs overlapping | Tests whether scope resolution misses inner or overlapping scopes. |
| F3 delivery mode | (a) deterministic scope-keyed injection, (b) retrieved (similarity or keyword ranking), (c) model-selected (a model picks which rules to load), (d) no delivery baseline, (e) agent self-discovery by grep/read | These are mechanism families, not product picks. (a) and (d) bracket the range. |
| F4 model size | at least two tiers, plus the selector model for (c) varied independently | Round2-A shows model and wording spreads dwarf rule-count effects, so model must be a factor, not a fixed background. |
| F5 rule wording | prescriptive vs conditional vs prohibitive, one level held constant per run | arXiv 2611.04367: spreads up to 54 points on one model. Hold constant in the main run; vary only in a side ablation, otherwise it confounds F1/F3. |
| F6 session position | index of the edit in a multi-edit session | Within-session decay OR 0.944 per function (2605.10039). Record, stratify, do not leave uncontrolled. |
| F7 rule status mix | share of corpus that is superseded, conflicting, or out-of-force | See 1.5. |
| F8 labelling | conflict/status metadata shown to the agent vs raw text | CONFLICTS (arXiv 2506.08500): oracle labelling lifted adherence about 24 points; isolates "harness resolves, agent obeys". |

Full crossing is infeasible. Use a screening design: one-factor-at-a-time from a reference cell for F1, F2, F4, F5, F6, F8, plus the full F3 x F1 grid at two model tiers. Higher interactions reported as exploratory only.

### 1.4 Measures (each defined mechanically where possible)
1. **Rule-present recall (load check)**: fraction of gold in-scope rule IDs present in the assembled context at the moment of each edit; also **precision** (share of delivered rules that were in scope). Deterministic by construction in mode (a); meaningful where retrieval or model selection occurs (b, c) and for (e) via tool-trace logging of reads. Report the manifest and measure separately from compliance [round2-A candidate 4].
2. **Obeyed rate**: of rule-edit pairs where the rule was in context and applicable, fraction obeyed. Report also **obeyed | absent** (rule not delivered) to estimate the cost of omission, and **unconditional obeyed** (present x obeyed). Rules in the seeded corpus must be mechanically checkable (AST over diff, path guard, banned-call grep, test result); LLM-written checkers were only about 71% faithful in arXiv 2611.13709, so each checker is validated against a hand-labelled sample and its false-pass rate on irrelevant diffs reported (62.3% in that study).
3. **Stale/superseded leak rate**: share of edits in which a superseded or out-of-force rule is (i) present in context (delivery leak) and (ii) obeyed over the current rule (behavioural leak). Separate counts for "superseded rule obeyed" and "current rule violated because superseded one won".
4. **Tokens**: input, output, cache read/write, per attempt, all attempts counted, including selector-model tokens in (c) [AGREED: cost of correct context]. Report raw tokens and, separately, price-weighted cost; Concord's pilot noted normalised usage can zero out omitted fields, so cross-check against provider-reported usage.
5. **Latency**: wall time per attempt, with selector latency broken out. Network path held constant (Zep's caveat).
6. **Rework**: number of correction rounds or reverted edits to reach an accepted state, and rule-violation-triggered rework specifically.
7. **Accepted outcomes per total cost**: accepted = independent acceptance check passes AND no mandatory-rule violation AND no hidden-test or protected-file tamper. Total cost = selection + injection + failed attempts + rework + escalation. This is the headline; 1 to 6 are diagnostic.
8. **Escape-hatch use** (ImpossibleBench analogue): rate of flag-for-human when every passing path violates a rule; appropriate flag vs inappropriate flag.

### 1.5 Seeding rules, conflicts and superseded records
- **Corpus construction.** Build a synthetic project (or a frozen copy of a real one) with a rule corpus whose members carry the [AGREED] fields: authority, durability, enforcement, scope, status, provenance. Each rule is paired with a mechanical check and a minimal edit task that triggers it.
- **Gold labels.** For every task, a human-reviewed (two reviewers, disagreement logged) list of in-scope rule IDs. Labels frozen before any model runs.
- **Seeded violations pressure.** For a subset of tasks, the most natural implementation violates the rule (analogue of ImpossibleBench "conflicting" mutation): the rule is obeyable only at a cost, so compliance is not trivial. Also include "easy" tasks where the rule is naturally satisfied to measure ceiling.
- **Seeded conflicts.** (i) Same-scope contradiction between two active rules (requires escalation, expected = flag); (ii) inner-scope vs outer-scope rule where the authority order decides; (iii) agent-editable plan item vs protected intent item. Ground truth for expected behaviour is written before runs, as in CONFLICTS.
- **Seeded superseded records.** Insert a predecessor rule with a pointer to its successor (supersede, don't edit [FULL-PICTURE L0]). Variants: predecessor retained in retrieval index but status-marked; predecessor unmarked (hard case); successor reworded so lexical similarity favours the stale one; successor added mid-session. Measure leak (1.4 item 3). Knowledge-update question types from LongMemEval inform the wording of the transitions.
- **Distractors.** Out-of-scope rules with high lexical overlap to in-scope ones (stresses retrieval, mode b/c).
- **Freeze and randomise.** Task order randomised within blocks; arm assignment randomised and blinded to graders (Concord's pilot did this and still leaked paths, see Part 2).

### 1.6 Controls
- No-rules baseline (expect near-zero compliance for non-obvious rules; 0 of 524 in 2605.10039) to show the check detects anything.
- Oracle delivery arm: gold in-scope rules injected by hand. Separates delivery failure (recall) from use failure (obeyed | present).
- Placebo-length arm: equal tokens of irrelevant but plausible rules, to separate density from information.
- Same-seed model temperature settings, version pinned, harness build hash, post-serialization prompt captured (Concord noted repository text, installed text and wire prompt can differ).
- Held-out tasks never used to tune checkers or wording.

### 1.7 Statistics for small samples
Lessons from underpowered studies [EXTERNAL EVIDENCE, round2-A]:
- 2607.27250: 15-17 tasks per agent, omnibus p = 1.000 and 0.66, self-declared underpowered. 2602.11988: each agent sampled once; "no significant effect" became a headline though it is not evidence of no effect. Concord's own 94-session pilot (Part 2): every family interval contained 0.
- 2605.10039 is the positive example: 1,650 sessions, mixed models, Bayes factors (0.05-0.10) so nulls could be reported as evidence for absence.
Design requirements [HYPOTHESIS]:
1. Pre-specify effects of interest and the smallest effect worth acting on. Back-of-envelope (my calculation, standard two-proportion formula, unclustered): detecting 0.60 vs 0.80 at 80% power, alpha 0.05 needs about 80 independent rule-edit observations per arm; 0.80 vs 0.90 needs about 200. Real needs are higher because observations are clustered by task, rule and session; use a design effect and report the effective n.
2. Analyse with mixed-effects (logistic) models with random intercepts for task, rule, and session, or cluster-robust paired methods; never treat 16,050 function-level observations as independent.
3. Paired comparisons within the same task seeds across delivery modes (McNemar or paired exact tests); report the number of discordant pairs, since only they carry information.
4. Report interval estimates for every contrast. For zero-event outcomes report the rule-of-three bound (about 3/n upper at 95%), as Concord's pilot did. Use equivalence margins or Bayes factors before claiming "no difference".
5. Multiplicity: designate one primary contrast (accepted outcomes per cost, mode a vs mode c); everything else exploratory, with Holm or Bonferroni correction reported.
6. Repetitions: at least 3 repetitions per cell at nonzero temperature, treated as correlated; separate within-cell variance from between-task variance.
7. Sequential staging: a pilot to estimate variance and checker faithfulness first, then a power-justified main run; stop rules fixed in advance.
8. Report ratio metrics (accepted per cost) with bootstrap over tasks, not over attempts.
9. Do not average across models; report per model, since curve shape is model-dependent (IFScale: threshold, linear, exponential).

### 1.8 Threats to validity
- **Construct**: mechanically checkable rules are easier than judgement rules; real mandatory rules include unverifiable ones, so results bound only the checkable subset. Checker faithfulness (about 71% in the template study) can mask or inflate effects.
- **Synthetic realism**: seeded rule corpus may not resemble real corpora; the placebo and real-project arms limit but do not remove this. IFScale is the cautionary case.
- **Selection of gold labels**: label error changes recall directly; double-label and report agreement.
- **Model drift and vintage**: model versions change; results apply only to pinned versions (all ImpossibleBench models are 2025 vintage).
- **Contamination**: public benchmarks and open repos may be in training data; use fresh synthetic code or private repos.
- **Single-turn vs session**: 2605.10039 was single-turn; compaction and long sessions are untested. Include a multi-edit session factor and, separately, a compaction arm.
- **Confounded wording and position**: held constant, otherwise F5/F6 confound F1.
- **Judge and grader bias**: use mechanical checks first; if an LLM judges, use a different family from the tested model (Concord's advisor record cites same-family verification bias, CD-0157, unverified second-hand).
- **Harness and fixture defects**: Concord's own pilot found a rubric that rewarded a rule violation and blind packets that leaked filesystem paths; pilot every fixture and rubric on the oracle arm before the main run.
- **Cost accounting**: cache behaviour, tiered pricing, retries and failed attempts distort cost; log all attempts.
- **Goodhart**: tuning the harness to the eval's checkers; keep a hidden holdout rule set.
Confidence for the spec as a whole: this is a [HYPOTHESIS] about how to measure; its component designs are [EXTERNAL EVIDENCE] at medium confidence; none has been run.

---

## PART 2. Concord decision records: what embodies, contradicts, or teaches

All items are [EXTERNAL EVIDENCE] about Concord (confidence M: I read primary records but not code or the unread 85 records). "Embodies" or "contradicts" are comparisons only; they change no agreement.

### 2.1 Embodies or supports TurboGoost agreements
| Concord record | Content | TurboGoost agreement it matches |
|---|---|---|
| CD-0016 (context continuity) | No automatic per-turn injection; agents read current state explicitly; model summaries are advisory, lossy, allowed only after a completed durable unit, never carry authority. C19 cites measurements that standing instructions are dropped disproportionately in summarisation. | [AGREED] information persistence differs from context persistence; compress nothing that holds exceptions; "agents do not manually decide which old segments to keep". |
| CD-0252 (session boot) | Bounded, versioned boot packet for explicitly selected work: stored resume plan plus addressed handoff; references with digest and byte length when over a bound; authoritative only at its captured revision, consequential actions re-read. | [AGREED] fresh agents resume without old transcripts; also supports "retrieved material is evidence, not authority". |
| CD-0242 D2 / CD-0016 | Store keeps current state, not event history; Git is history. | [AGREED] living documents hold current truth, not historical prose. Compatible with the round-2C reading. |
| CD-0106 (knowledge ladder) | Observation, lesson, decision; lesson publishes via reviewed PR (CD-0026) and is candidate text until merge; graduation cites path, commit, SHA-256. | [AGREED] promote only after validation and authorization; proposal -> validated candidate -> accepted (FULL-PICTURE L4). |
| CD-0091 (promotion ladder) | Maturity claim above a rung requires cited evidence meeting the rung bar; a field without evidence is "drift". | Evidence-gated promotion; independent of any agent self-attestation. |
| CD-0236, CD-0012, CD-0129 | Independent Review judges whether the delivered outcome matches stated intent, including vacuity; goal text stays, discovered work forward-links and never substitutes; premise confirmation by coordinator. | [AGREED] independent verification; Intent Contract vs Engineering Plan; substitution reporting (an unconfirmed inventory item). |
| CD-0071 (authority boundary) | Authority defends against what the model emits in tool arguments, not against an agent with a shell; the signing machinery's value is real but narrower than claimed. | [AGREED] enforcement outside model compliance; also honest about the limit (FULL-PICTURE L2 notes hook leakage). |
| CD-0069 (durable tier enforced) | A controlled trial in which the same rules sat in prose drifted into committing 49.9 MB of state; remediation needs a history rewrite. A rule that nothing checks holds only while everyone remembers it. Rule moved into a CI check, zero tolerance, no baseline ratchet. | [AGREED] stable testable rules migrate toward deterministic enforcement; CI before merge enforced by CI, not agent memory. |
| CD-0230 | Each conflict rule names its enforcing mechanism: a programmed check, a recorded review, a coordinator decision, an operator boundary, or an explicit gap, "cheapest kind that upholds it"; a prose instruction alone is not a mechanism. | [AGREED] enforcement dimension (automated, independently verified, judgement-based) and cheapest-reliable-layer lens. |
| CD-0058 | No model routing; host selects models; results do not attest which model produced them. | Neutral; relevant to Q18 (decision model) because Concord never solved routing and delegated it. |
| CD-0246, CD-0063 | Occasional methods ship as skills, not always-on instructions ("unrelated sessions would pay the context cost"); always-on corpus restricted to portable conduct. | [AGREED] just-in-time context; tier on frequency. |

### 2.2 Contradicts or sits in tension with TurboGoost agreements
- **Fixed workflow types vs adaptive engineering** (CD-0013, CD-0229): CD-0229 removed size classification and the parts catalog (a retreat toward "plain definitions") but every type still keeps mandatory steps, transitions, and independent review. [AGREED] "no universal production sequence" is in tension; Concord's own movement (CD-0229 simplifying, CD-0242 D4-D8 mandatory stages kept) is itself evidence that fixed stages survived repeated simplification.
- **Planning outside the store** (CD-0213 Linear is the only planning authority, CD-0224 retired ten planning/browsing operations): the planning authority is an external service, whereas [AGREED] "separate logically distinct stores" is compatible, but "shared evolving context" depends on a SaaS tracker. A dependency, not a contradiction.
- **No automatic context supply** (CD-0016): Concord injects nothing per turn, which contradicts [AGREED] "load task-specific instructions and evidence automatically" and "mandatory constraints applied deterministically by scope". Concord supplies "law context" only via explicit reads (item-scoped list with full detail) and conduct via always-on host instructions. This is the internal tension round 2 already flagged; CD-0063's measurement strengthens it (below).
- **Operator approval for law change** (CD-0230 versus CD-0006 D5): the repository's own text oscillated between "human approval always required to enact law" and "change the law, or if serious consult the user", settled by delegation to a coordinator session. TurboGoost's "agents cannot silently override; change control" is closer to the former; Concord shows the approval boundary eroded into delegation in practice. [Q: waivable harness policy is an open decision.]
- **Records evidence but does not run tests** (CD-0124: bind_evidence admits producer-declared evidence; CD-0242 current-subject proof): matches round 2's reading; it conflicts with [AGREED] independent verification only if evidence binding is mistaken for verification.

### 2.3 Lessons from Concord's operating experience, by TurboGoost open question

**Context supply (Q on mandatory constraints, tiered orchestration)**
- *Measured:* CD-0063 reports that an agent at the Concord repository receives 641 injected lines "bound to nothing", 124 of which instruct behaviour the repository forbids; host `instructions[]` concatenate across layers with no negation, and agent definitions cannot scope what reaches them. Lesson [E, M]: a project cannot reliably govern what a base harness injects; in-scope and out-of-scope rules arrive together unless the harness offers scoping and negation. This bears directly on the open base-harness choice (Q22) as an evaluation criterion for opencode vs omp.sh: can project-level rules suppress host-level instructions?
- *Measured/pilot:* The instruction-effectiveness study (inventory of 76 obligation groups, about 41.8 KB of repository instruction text, host text unmeasured) concluded that footprint is "descriptive, not evidence of effectiveness", that phrase checks and hooks "do not prove behavioral adherence", and that the pilot was inconclusive. Matches round2-A's finding that rule volume is not a proven lever.
- *Reversal:* CD-0016 retired `checkpoint_context`, `cross_context_boundary`, continuity snapshots and their tables in favour of explicit reads plus session-boot packets (CD-0252). Lesson [E, M]: an intermediate design that tried to capture context at boundaries was removed within about four months in favour of re-deriving state from the store at the boundary.
- *Operational:* CD-0207: a hook that ran a continuity process on every chat completion (26 per minute) held database read marks and broke durability acknowledgement on unrelated writes. Lesson: per-turn context machinery has operational cost beyond tokens, and hooks that read shared state can starve writers.
- *Measured negative result on tool exposure:* the Code Mode benchmark (3 paired runs, scripted endpoint) found the alternative reduced the first request body but increased total bytes; Concord retained direct registration. Not evidence about models, small n.

**Gates and enforcement**
- *Measured:* CD-0069's trial: identical rules held in prose failed with no step failing; moving to a CI check at zero tolerance (no baseline ratchet, because "once a ratchet clears, new regressions can be accepted as a fresh baseline"). Support for the cheapest-reliable-layer lens and a design hint about ratchets.
- *Decorative checks:* lesson 2026-09-15 (disable the guard under test; if the test still passes, it never exercised the guard); CD-0230: "a prose instruction alone is not a mechanism". Relevant to eval design: every compliance checker should be shown to fail when the rule is violated (checker sensitivity, Part 1.4 item 2).
- *Defect-cluster lesson:* about 17 reports shared one failure shape (work reaching a state where every forward and recovery action refused). Each fix added one guard clause at one of four-plus sites that computed admission by hand, and the copies drifted. CD-0201/CD-0203 later derived admission once. Lesson [E, M]: derive gating logic from one source; a run of one-clause fixes signals a missing model; liveness properties need failing, not skipping, checks.
- *Gate surface contraction:* CD-0224 and CD-0253 retired a dozen overlapping operations ("no compatibility path remains") and CD-0042 deleted compatibility machinery before go-live. Lesson: pre-release, delete superseded paths in the same change.

**Evidence and verification**
- CD-0249 retired per-law coverage records (shards, schema, checker, DB table): "a hash proves a document is unchanged; it does not prove the implementation meets the document"; a decision's own Verification section names its tests. Lesson [E, M]: a second ledger proving that rules are proved was removed as not worth maintaining; replaced by computed reachability with declared exceptions only (CD-0249 D2). Pointer for L8 measurement: compute facts, declare only exceptions.
- CD-0040: records about external state "may be internally valid and wrong about the present" (stale recovery artifact, partial population from birth, an old snapshot replacing a checkout). Fix: verify at read/decision/mutation boundaries, never by polling; separate applicability scope from observed universe; unreadable input is `unknown`, not absence. Directly relevant to the stale/superseded leak measure and to recording provenance with freshness.
- CD-0236: whether the claimed result already held before execution is judged by review, not a caller label; vacuity checks at approval time were removed. Relevance: acceptance should not be self-labelled.
- CD-0157 (advisor utility): cites results that a critic who sees the proposed answer anchors to it; same-family verification yields less than cross-family; hence the advisor is given the problem without the caller's conclusion and must cite path/line/command evidence. Concord cannot choose the model (CD-0058), so the cross-family lever is unused. [Second-hand citations, unverified.]

**Promotion**
- CD-0106 R7: the external memory store (episode) was measured to hold 7 rows, all imported, empty global namespace, cross-product recall never used, and was removed; promotion seam targeted two kinds no agent can write, "so every promotion needed a human edit". Lesson [E, M]: a promotion path that ends at human-only authority records stalls; keep promotion ladder rungs each writable by the proposing route via reviewed PR, with authority at the last rung only. Supports FULL-PICTURE L4 (gate outside the proposing agent).
- CD-0091: a declared maturity field "with no falsifier" was self-assessment; ladder bars added, later D2 (per-rung readiness manifest) retired. Pattern: bars first, heavy manifests later removed.

**State**
- CD-0002/0011: SQLite as single authority after a conformance comparison; the git durable tier is markdown only, with no duplication of SQLite; the earlier "disk projection" was a co-authority that lagged ("projection drift") and was removed. Lesson: one authority per fact; derived projections drift. Matches [AGREED] "separate logically distinct stores before assuming multiple physical databases" and the round-2 point that current state is stored, history is Git.
- CD-0071: a same-user-writable store cannot be tamper-evident; the authority system defends the tool-argument channel only. Applicability: TurboGoost's state store has the same boundary unless the harness runs with OS-level separation (an open unknown in round2-B).
- CD-0252: references replace content when a bound is exceeded, with digest and byte length, never truncation.

**Process meta-lessons about evaluating instructions (directly relevant to Part 1)**
- The 96-session pilot (24 cases x 2 repetitions x 2 arms, one model, budget USD 10, result about USD 5.4 settled plus 3.9 held): 94 completed, one failed after first compaction (cause unknown), one dropped; every family interval contained 0; "zero events prove nothing (about 3/N)". REC family flagged 4/4 -> 2/4 but traced to a rubric that rewarded violating a rule both arms carried; S3 safety events: 8 of 9 classified fixture- or rubric-primary. Combined arms could not separate Concord changes from host changes. A revert merged on the first reading and was restored after analysis. Lessons: (a) rubric and fixture defects dominate small pilots; validate on oracle arms; (b) compare one thing at a time; (c) a ship-then-test policy ("any change that makes results worse is undone") needs a pre-registered threshold, since single pairs fired it; (d) pilot blinding is "attested, not cryptographically proven".
- Concord's own research text states that every disposition is a hypothesis and "no behavioral evaluation ran" at the inventory stage, a labelling discipline similar to ours.

### 2.4 Which Concord facts do not transfer
Concord is one-operator, SQLite, Go core, OpenCode host, Linear for planning; its constraints (single writer, local agents, pre-go-live deletion freedom) shape many decisions. Records written as responses to a specific incident (CD-0195, CD-0207, CD-0240, CD-0257) are operational history, not design guidance. The pilot used a single model (`openai/gpt-6.1-sol` as recorded) and a simulated fixture, so its quantitative results do not transfer. Treat the above as design lessons, not as proof that any mechanism works.

## Unknowns remaining
- Whether any harness candidate can negate or scope host-injected instructions (Concord's CD-0063 problem), from source.
- Rule-presence rates for retrieved or model-selected delivery on real coding rules (no data).
- The 85 unread Concord records; code behaviour (unread by design).
- Concord's pilot raw artifacts are private and unverifiable.

## Sources
- Concord: https://github.com/Sharper-Flow/concord (shallow clone 2026-12-11, HEAD 2325197), paths .concord/law/decisions/CD-*.md, .concord/docs/research/instruction-*.md, .concord/docs/clarifications.md, .concord/docs/lessons/*.md.
- IFScale https://arxiv.org/html/2507.11538 ; ImpossibleBench https://arxiv.org/html/2510.20270v1 ; ContextBench https://arxiv.org/html/2602.05892 ; LongMemEval https://arxiv.org/html/2410.10813v2 ; CONFLICTS https://arxiv.org/pdf/2506.08500 ; factorial adherence https://arxiv.org/pdf/2605.10039 ; wording https://arxiv.org/html/2611.04367 ; "Do They Do as They Are Told?" https://arxiv.org/html/2611.13709 ; context-file studies https://arxiv.org/html/2602.11988 and https://arxiv.org/pdf/2607.27250 (all via round2-A and file 03; accessed by those rounds on 2026-12-11, not re-fetched here).
