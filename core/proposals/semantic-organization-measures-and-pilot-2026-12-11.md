# Measuring semantic organization, and the pilot that calibrates context caps (round R-E)

**Date:** 2026-12-11. **Status: proposal, not an agreement.** Nothing here selects a technology, vendor or model; omp.sh is the working assumption [A §11] and no measure depends on it. Labels: **[A]** agreed, **[P]** proposed elsewhere and awaiting Jon, **[N]** new in this proposal, **[E]** external evidence (confidence H/M/L), **[I]** my inference, **[M]** measured here, model-free.
**Evidence and read depth:** [backstock/research/semantic-organization-measures-and-pilot/](../../backstock/research/semantic-organization-measures-and-pilot/README.md). All web sources were read as summaries from a fetch tool, not full text; the strongest is M-. Read in full from the project: principles, plan, tracker, architecture §8 and §9a/§9b, the semantic-graph-retrieval note, g3, g2 (design parts), g6 (design parts), elicitation-gap-analysis 04, base-harness 05. Read in summary: other proposals (by index line only).

## 0. One page
1. **Measure organization in two layers [N].** Twelve *static* measures computed by a script over the store with no model (for example: how many tokens of index an agent must read to reach each item, orphan rate, largest unit, retrievability spread), and nine *agent* measures read mechanically from trajectory logs (for example: tokens read before the first correct item, wrong-item use, peak context during lookup). The static layer is a cheap, continuous lint; the agent layer validates it. Both borrow from established fields: tree testing and lostness from information architecture, search length and retrievability from retrieval evaluation, context precision and recall from coding-agent benchmarks [E M-].
2. **One headline score for a store [N]:** tokens-to-locate at the 90th percentile and peak lookup context, *subject to* a locate gate (success at or above a threshold, wrong-item use zero). It mirrors the proposed delivery gate for work [P D-08], so organization is judged by the leading measure [A §11] and cannot be gamed by hiding things.
3. **The pilot is one instrumented campaign on one repository in four blocks**, not nine separate experiments [N]: Block 0 needs no model and covers E3, E5, the deterministic parts of E2 and E4, the static half of E8, the TurboGoost floor, and a lower bound for every cap; Block 1 is short lookup-only runs (the rest of E8, plus E4's model part); Block 2 is the main matched run on 12 replayed tasks that measures context, rule delivery, stale leaks and caps in the same runs (E2, C7, cap calibration, the leading measure), then reuses its items for one parallel run (E6); Block 3 is E1 on one live feature. E7 and E9 share the apparatus but stay separate runs because mixing them would confound the main comparison. About 1,150 agent runs in total, of which about 720 are short lookups (about 800 in total if lookups start on one store); about 160 to 310 million input tokens.
4. **Caps are calibrated by intervention, not by reading logs [N, grounded in E].** Passing coding-agent runs use shorter contexts than failing ones, but that is because hard tasks are both long and failing [E M-]. So the same tasks run under a ladder of caps, from the model-free lower bound up to uncapped, and the cap chosen is the smallest one whose gated delivery is not worse than uncapped by more than a margin Jon sets.
5. **An oracle arm sets the ceiling [N].** Running the tasks with a hand-assembled perfect brief shows how small context *could* be. If the status-quo arm is already near the oracle, TurboGoost's delivery machinery is not worth building at full size; that is the single result most likely to change the design.
6. **Much can be learned with no model at all** (section 4), including real floors, brief sizes, scope-resolver correctness, the organization lint, overlap predictions and, if Jon allows it, the per-request context sizes already in his own agent session logs. I ran the static measures on this project folder as a demonstration: core items are reachable within 2.7k tokens of index reading, but one core file in five is over 8k tokens, so **unit size, not navigation, is the peak-context risk here** [M].
7. Seven questions for Jon close the design (section 7).

## 1. Context and what this closes
- Jon's principle [A §3, §10]: both the harness and agent output organized semantically for fast agentic retrieval, by meaning and by long-term versus back-stock. Leading measure: minimum context load, meaning the size of what a model sees at once [A §11].
- The tracker's R-E asks what predicts agent success (Q16), how graph retrieval is tested (H12), and the pilot for organized versus unorganized stores (C6/E8). The coordinator widened it to the pilot that calibrates the context caps in architecture §9a (placeholders today) and tests the leading measure, combining E1 to E9.
- Earlier rounds found no study testing whether organizing *agent output* speeds later retrieval [E, gap]. This proposal does not fill that gap with evidence; it specifies the cheapest way to produce it.
- Jon's recalled "nearness" measure is still not identified; nothing below guesses it. Graph distance appears only as one candidate predictor (OS8 variant), as H12 is a hypothesis.

## 2. Measuring semantic organization [N]
### 2.1 Definitions
- **Store:** any body of units an agent may need to find: records (C1), agent output, the harness's own files, documentation, code. **Unit:** the smallest thing addressed and read (a record, a file, or a section if sections are addressable). **Entry point:** what an agent sees first (root index, brief pointers). **Scent surface:** what is visible before opening a unit (paths, titles, one-line summaries, index entries).
- **Gold:** for a lookup question, the unit or units that answer it, labelled before any run [A P8 gold labels owned by Jon or his delegate]. Gold sets for code are stable (two equivalent patches gave Jaccard 0.95 in ContextBench [E M-]).

### 2.2 Static measures: no model, computed by a script
| Id | Measure | How computed | Why it matters (source) |
|---|---|---|---|
| OS1 | Index coverage | Share of folders with an index; share of units with a one-line summary in some index | Scent exists (information foraging; wiki study [E M-]) |
| OS2 | Orphan rate | Units not reachable by links from the entry point | Unfindable except by search |
| OS3 | **Optimal tokens-to-locate (OTL)** | Cheapest sum of index tokens read on a link path from entry to unit; report p50, p90, max | Model-free lower bound on lookup effort; supplies R for lostness |
| OS4 | Unit size | p50, p90, max tokens; count above the read cap | A unit larger than the cap cannot be read whole; drives peak context |
| OS5 | Dead scent | Broken links; links to superseded units without a label | Wasted reads (llms.txt study: dead URL guesses fell from 2.2 to 0.1 per task with an index [E L-M]) |
| OS6 | Scent fidelity | For each unit, a query written from its body (paraphrased, vocabulary shifted) is run by a fixed lexical ranker over the scent surface only; mean reciprocal rank of the unit | Labels that mislead cost reads (vocabulary problem, g3) |
| OS7 | Retrievability spread | Gini coefficient of retrievability r(d) over the store under a generated query set and fixed ranker (Azzopardi and Vinay) | Whole-store check that parts are not effectively hidden [E M definition] |
| OS8 | Gold-set spread (locality) | For task gold sets, or for git co-change sets, the number of distinct folders and units touched; optionally hop distance on the link or code graph | Change locality; multi-module tasks gained most from cleaner code [E M-]; hop distance is H12's candidate nearness |
| OS9 | One home per fact | Near-duplicate rate across units (shingling) | Duplicates split reads and invite contradiction |
| OS10 | Derived-aid staleness | Share of summaries, index entries and maps whose recorded basis hash differs from the current unit | Stale scent is a silent error [E gap: unmeasured elsewhere] |
| OS11 | Tier conformity | Share of units whose retention and load class disagree with the derivation rule [P D-09b] | The long-term versus back-stock line holds (E5) |
| OS12 | Largest index | Tokens of the largest index file | An index read whole is itself a peak-context item; a hub floods |

### 2.3 Agent measures: from trajectory logs, mechanical
Each lookup is a fresh agent given only the entry point and a question; every read, search and token is logged by the capture layer.
| Id | Measure | Definition | Source |
|---|---|---|---|
| OA1 | Locate success | Final answer is a gold unit; on null questions (no answer exists), correct abstention | Tree-test success; null-query failure of graph retrieval [E M] |
| OA2 | Directness | Reached gold without opening a non-gold unit or backtracking | Tree-test directness |
| OA3 | Reads to first gold | Units opened before the first gold unit | Expected search length (Cooper) |
| OA4 | **Tokens-to-locate (TTL)** | Tokens read before the first gold unit is opened | Search length with text as the unit (U-measure idea) |
| OA5 | Navigation efficiency and lostness | OTL / TTL; Smith's lostness from distinct, total and optimal reads | IA practice [E M-] |
| OA6 | Wrong-item rate and **wrong-item use** | Share of read units not gold (1 - precision); separately, whether the agent *acted on* a non-gold, superseded or stale unit | ContextBench precision and usage drop [E M-]; stale-leak guard rail [P] |
| OA7 | **Peak lookup context** | Largest single request during the lookup, and size of what is returned to the working context | Leading measure [A §11] |
| OA8 | Gold recall at end | Share of gold units read by the end | ContextBench recall |
| OA9 | Aid adoption | Whether the agent used the index, listing or map when optional | Graph tool used 42% of the time in one study [E L] |

### 2.4 Headline score and how the two layers relate
- **Score [N]:** TTL p90 and peak lookup context, subject to the locate gate (OA1 at or above a threshold, default 90%; OA6 wrong-item use zero). Report OTL alongside as the floor.
- **Validation [N]:** in Block 1, correlate per-question OTL (and OS6, OS8) with observed TTL. If the rank correlation is high (proposed bar 0.5 or more, Jon may set it), the static measures become a continuous CI check for organization and model runs are needed only occasionally. If it is low, organization can only be judged by agent runs, which is costlier and changes how semantic organization is maintained. This is the Q16 validation the project has been missing, in the cheapest form I can find.
- **Demonstrated [M]:** the static layer runs in seconds on this project folder (research file 02): orphan rate 5.9%, OTL p90 about 4.0k tokens overall and 2.7k for core, unit size max about 18k tokens.

## 3. The pilot [N]
### 3.1 Questions, in priority order
- **P-Q1 (leading measure):** On the same accepted work, does the TurboGoost configuration lower per-request peak (M2) and mean (M3) context against the status quo, without lowering gated delivery?
- **P-Q2 (caps):** What is the smallest per-step cap at which gated delivery is not worse than uncapped?
- **P-Q3 (headroom):** How far is each arm from the oracle (perfect brief)?
- **P-Q4 (organization):** Does organizing a store lower tokens-to-locate and peak lookup context at equal locate success, and do static measures predict agent effort?
- Plus the guard-rail questions the tracker already holds: rule-delivery completeness (E2), stale leak and resumption (C7), overlap rate (E6), elicitation misses (E1).

### 3.2 Material
- **Repository:** one small active repository of Jon's [P D-18]. **Tasks:** 12 increments replayed from its history, preferring commits after the model's training cutoff (contamination [E g6]); the commit's own tests plus acceptance tests written from a one-paragraph intent by a context that has not seen the solution [A P8]. Stratified 4 localization-bound (bug, hidden dependency), 4 edit-bound (feature increment), 4 rule-heavy (folder-scoped rules, shell-mediated edits).
- **Records:** the repository's real conventions written as records [P schema], plus seeded items: each task has two to four applicable rules with a mechanical check, one superseded record that must not be used (stale-leak probe), and a canary rule disclosed only in the harness log [A P8].
- **Stores for lookups:** the repository's record and documentation store, and this project folder (a real agent-output store with a tier line). Variants made by script from identical unit bodies (content hashes checked): U unorganized (flat, original names, no summaries), O1 conventions plus indexes, O2 plus typed-metadata listings, O3 plus a parser-built map. A graph arm (typed record edges with a traversal tool, H12) is run **only if** multi-hop questions fail the locate gate on O2 and O3.
- **Questions for lookups:** about 30 per store: 10 single lookups, 10 vocabulary-shifted, 10 multi-hop or temporal ("what superseded the rule that required X"), plus 5 null questions. Written from unit bodies by a context that has not seen the layout; Jon or his delegate spot-checks gold.
- **Capture:** every serialized request passes through a recording proxy or stub-compatible endpoint, as in the base-harness measurement [E MEASURED method], so M1 to M4, the composition of each request (floor, brief, rules, tool output, conversation) and every read are logged without the agent's cooperation.

### 3.3 Arms (Block 2)
| Arm | What it is | Why |
|---|---|---|
| B0 | Default base harness, rules in an always-loaded project file | Common practice |
| B1 | Restricted base harness (role tool allowlist, replaced prompt [E MEASURED 1.9k-token floor]), rules in an always-loaded file | Status-quo stand-in with the floor already minimized, so the comparison isolates delivery |
| T | TurboGoost prototype: scope-delivered brief and mandatory set, on-violation rules as denials, lookups in throwaway investigator contexts returning bounded findings, rebuild instead of compaction at the cap [P §9a] | The design under test |
| O | Oracle: brief hand-assembled from gold (exactly the needed context and rules) | Ceiling: how small context can be |
The prototype is scripts around the base harness's SDK, not a product: scope resolver, brief builder, investigator wrapper, capture, checkers. Building it is the main up-front cost (section 3.7).

### 3.4 Cap calibration (inside arm T)
- **Lower bound, from Block 0, no model:** floor + necessary context (gold brief and rules for the task) + one tool-output cap. Below this the task cannot be done in one context.
- **Ladder:** L0 uncapped (run first); L1 = p90 of L0's observed peak; L2 = p50 of L0's peak; L3 = the lower bound. At a cap the context ends and is rebuilt from records [P §9a]; rebuild count and lost work are logged (this is also the fresh-context resumption measure, C7).
- **Rule:** the per-step cap is the smallest level whose gated delivery is within margin δ of L0 (default δ = 10 percentage points in the pilot, to be tightened in a follow-up). Report the full delivery-against-cap curve and its area, in the manner of SWE-Effi's budget curves [E M-]. Report which component of the request hit the cap; if tool output dominates, the per-call tool-output cap is the lever, not the brief.

### 3.5 How the nine experiments fold together
| Exp | Where it runs | Folded how | Runs |
|---|---|---|---|
| E5 tier classification | Block 0 | Script applies the retention and load rules to about 100 files; Jon spot-checks disagreements (OS11) | 0 model runs |
| E3 amendment replay | Block 0 | Stamp logic over 5 to 10 real amendments, four stamp variants, epoch cases; no model first, as specified | 0 |
| E2 rule delivery | Block 0 + Block 2 | Deterministic part in Block 0: resolver output against gold mandatory sets, phantom case, lint for unresolvable scope. Behavioural part rides in Block 2: two to four seeded rules per task give about 100 rule observations per arm, above the about 80 per arm g2 needs to separate 0.60 from 0.80 (fewer effective after clustering) | in Block 2 |
| C7 stale leak, resumption | Block 2 | Seeded superseded record per task; cap rebuilds are resumptions | in Block 2 |
| E8 organized versus unorganized | Block 0 + Block 1 (+ Block 2 store factor) | Static measures on every variant in Block 0; lookups in Block 1; one Block 2 factor runs T uncapped with store U versus O | 30 × 4 variants × 3 reps per store, short; +36 in Block 2 |
| E4 conflict and poisoning | Block 0 + Block 1 | Gate, slot and taint logic is deterministic; only free-text conflict detection needs a model, on a small seeded set | about 20 short |
| E6 overlap | Block 0 + after Block 2 | Predicted overlap from pairwise gold working sets and git co-change, no model; then one to two runs of four agents on 12 to 16 Block 2 items, whose solutions are known | about 30 to 50 task runs |
| E1 elicitation | Block 3 | One live feature, elicited with Jon, built under T only; count late user-owned questions; per-request context logged by the same capture | one feature |
| E7 orchestration | Separate block, same apparatus | g6's seeded-discovery micro-experiment (8 to 10 tasks, 3 arms, 3 runs). Kept separate: discovery triggers inside Block 2 tasks would confound context measures | about 90 |
| E9 gap finder | Separate, any time | Its own seeded-omission design on Jon's contracts; shares only the capture layer | a few dozen reviewer calls |

### 3.6 Runs and statistics
- **Block 2:** 12 tasks × 3 repetitions × (B0, B1, O, T at four cap levels, T with store U) = 36 × 8 = **288 runs**. Optional: the zero-tool outbox variant [P D-36] adds 36.
- **Block 1:** about 30 questions × 4 variants × 3 repetitions × 2 stores = **about 720 short lookups** (a few thousand tokens each); halve by using one store first.
- **Analysis:** paired by task, task as a random effect, repetitions nested [E g6]. M2 and M3 are close to deterministic once the brief is fixed, so 12 paired tasks show large ratios clearly. Gated delivery is binary with about 36 observations per arm, so the pilot can show a large drop but cannot prove non-inferiority tightly (interval roughly ±16 points); a confirmatory follow-up is sized from the pilot's variance and between-task correlation. Pre-register the primary contrasts (P-Q1 to P-Q3) before running, as the wiki study did.

### 3.7 Cost (estimates [I], to be checked against the chosen model's prices)
- **Tokens:** agentic runs resend context each call, so input tokens add up quickly [E SWE-Effi]. Assuming about 30 calls of 10k to 20k tokens per Block 2 run (B0 larger), Block 2 is about 100 to 200 million input tokens; Block 1 about 10 to 20 million; E6 and E7 about 50 to 90 million. **About 160 to 310 million input tokens in total.** At an assumed $1 to $5 per million uncached input tokens that is roughly $160 to $1,550 before caching, which typically lowers it a lot. No vendor or model is selected here.
- **Build:** about 3 to 6 agent-days for the prototype, store transformer, question generator, checkers and capture; Block 0 about 1 to 2 days.
- **Jon's time:** pre-registration sign-off (about 30 minutes), gold spot-checks (3 to 5 hours), E1 elicitation (1 to 3 hours), E9 labels (a few hours, already in its plan).
- **Wall clock:** about one to two weeks end to end, mostly build and Block 2.

### 3.8 Results that would change the design (stated in advance)
| Result | Design change |
|---|---|
| B1 is within about 25% of O on M2 | The delivery engine's sophistication is not the lever; keep C2 minimal (floor, scope list, pointers) and spend effort elsewhere |
| T beats B1 on M2 by 30% or more with delivery within δ | Leading-measure claim supported for the prototype; proceed to the confirmatory run |
| No cap below L0 meets δ | Caps stay as monitoring and alerts, not enforcement; rebuild-instead-of-compact is questioned |
| Tool output is the largest share of peak at the binding cap | Per-call tool-output caps and pointer-to-file outputs become the first lever; brief ranking is second |
| T misses rules more often than B1 | Scope delivery is not yet safe; fix the resolver or manifest before anything else (E2's purpose) |
| Any stale leak in T | The withhold-superseded mechanism is broken; blocks promotion work |
| Investigator contexts do not lower T's working-context peak, or cost more than they save in delivery | Drop investigator contexts; lookups run in the working context with a tool-output cap |
| O1 to O3 do not lower TTL p90 by 20% or more over U at equal locate success | Semantic organization of output reduces to conventions only (naming, one-line summaries, indexes); no derived aids |
| Multi-hop questions fail the gate on O2 and O3 | Run the graph arm (H12); if it passes, typed record edges enter the on-demand tier |
| Static measures predict TTL (rank correlation at least 0.5) | Organization is maintained by a CI lint on OS1 to OS12; agent lookups only to recalibrate |
| Large units drive peak lookup context | Section-level addressing or a unit-size limit becomes a store rule |
| Predicted overlap from working sets matches observed overlap | Overlap awareness can be decided model-free per batch (D-10 threshold) |

### 3.9 Threats
Replayed commits are easier than live work (Block 3 checks direction); the prototype may be weaker than a real TurboGoost (report it as a lower bound on T); one repository and one model limit transfer; oracle briefs need care to be truly minimal and complete; seeded rules are cleaner than real ones; the person building the stores must not see the lookup questions.

## 4. What can be learned without any model runs [N]
1. **The real floor of each role** in TurboGoost's own configuration (prompt, tools, mandatory set), by the same model-free capture as the omp measurement [E MEASURED method]. Closes the remaining part of T34.
2. **Brief and mandatory-set sizes per task**, by running the scope resolver over real records for each Block 2 task: the distribution of what T would deliver, and the lower bound for every cap. This replaces the placeholder caps in §9a with a derived floor, though not with the final caps.
3. **Scope-resolver correctness** against gold mandatory sets, the phantom case and the lint (E2's deterministic half).
4. **Tool-output sizes**: run the commands an agent would run (file reads of gold sets, test runner, build) and measure output tokens; this sets a candidate per-call tool-output cap.
5. **All static organization measures** (OS1 to OS12) on the repository, its records and this folder (demonstrated, research file 02).
6. **E3 stamp replay, E4 gate logic, E5 classification**, as already specified without models.
7. **Overlap prediction** for E6 from pairwise working-set intersections and git co-change.
8. **Existing session logs, if Jon allows it.** Agent tools commonly keep local transcripts with token usage per request. Aggregating them (per-request input size distribution, peak, share of tool output, how often a context filled up) gives a real baseline of Jon's current context load with zero new runs. Only aggregates would leave his machine. This needs his consent and device access.
9. **Paper checks of the gate:** whether every measure above can be computed from the planned capture (a dry run against recorded or stubbed responses).
What cannot be learned without models: whether agents actually reach the lower bounds, whether caps hurt delivery, whether organization lowers agent effort, and rule compliance. Those are Blocks 1 to 3.

## 5. Relation to agreements, proposals and hypotheses
- Implements [A §11] (leading measure as per-request size) and keeps [A §7] (smallest is not always sufficient) through the locate gate and the delivery gate.
- Uses and does not change [P D-08] (M1 to M4 and the gate), [P D-09b] (tier fields), [P D-15] (outputs that count; success is lower per-request size). Refines D-15 by naming the measures.
- Tests [H12] only conditionally, and adds one hypothesis, below.
- **New hypothesis [N, for the hypotheses file]:** H13: static organization measures (OTL, scent fidelity, gold-set spread) predict fresh-agent tokens-to-locate well enough to maintain organization by lint. Alternatives: only agent runs predict effort. Validation: Block 1 correlation.

## 6. What should change in documents maintained elsewhere (not edited here)
- **Completion tracker:** R-E marked reported; T25 to "Proposed, awaiting Jon" with this file; E8 specified (Block 0 and 1); section 6 regrouped into the four pilot blocks with E7 and E9 separate; T18 and T34 gain "lower bound from Block 0, caps from Block 2 ladder"; new decisions R-E1 to R-E7 (section 7).
- **Architecture §9a:** replace "Illustrative cap" placeholders with the derivation rule (lower bound plus ladder, δ margin); add request composition (floor, brief, rules, tool output, conversation) to the reported measures; add the lookup measures OA4 and OA7 next to M1 to M4. **§8:** add OS1 to OS12 as the organization lint and the headline score.
- **Plan Part 3 items 10 and 11:** one line each pointing here.
- **Hypotheses file:** add H13; under H12 point to the conditional graph arm.
- **Open questions Q16:** candidate measures and the validation procedure now exist; Jon's recalled metric remains unidentified.
- **Project folder hygiene (for whoever maintains indexes):** at the snapshot, six orphans (including the CHANGELOG, `briefs/research-synthesis.md` and round-8 files R8-C to R8-E) and seven folders without a README; one core file is about 18k tokens.

## 7. Questions for Jon, each with a recommended answer
| # | Question | Recommended answer |
|---|---|---|
| R-E1 | Judge any store's organization by tokens-to-locate (90th percentile) and peak lookup context, subject to at least 90% locate success and zero use of a wrong or stale item? | Yes. |
| R-E2 | Calibrate caps by running the same tasks under a ladder of caps and choosing the smallest one whose delivery is within a margin of uncapped; margin 10 points for the pilot? | Yes, 10 points now, tighter in the follow-up. |
| R-E3 | Use replayed recent commits from the pilot repository as the main tasks (with one live feature for elicitation), rather than only live work? | Yes; replay gives known answers and paired comparisons. |
| R-E4 | Baselines: default omp, restricted omp with rules in an always-loaded file, and an oracle brief; leave Concord out of the pilot and compare it later (Q20)? | Yes; the pilot sets the criteria Concord is later compared on. |
| R-E5 | May the pilot aggregate per-request token counts from your existing local agent session logs (aggregates only, nothing else leaves your machine)? | Yes; it is the cheapest real baseline we can get. |
| R-E6 | Thresholds that count as worth it: at least 30% lower peak context than the status quo for TurboGoost's delivery; at least 20% lower tokens-to-locate for an organization aid? | Yes as defaults; you may change them. |
| R-E7 | Pilot budget ceiling and model: one model you already use, pinned to one version, and a ceiling of about 300 million input tokens before you are asked again? | Yes; you name the model, nothing is chosen here. |
D-18 (which repository) is already in the tracker and is needed before Block 0 can start on the repository; Block 0 on this project folder can start without it.
