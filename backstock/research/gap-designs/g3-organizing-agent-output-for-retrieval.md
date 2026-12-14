# G3: Does organizing agent output and harness artifacts speed later agentic retrieval? Adjacent-field evidence and candidate designs

Date: 2026-12-11. Round-6 theoretical research. Options only. No decisions, no technology picks, nothing promoted. Labels: [AGREED] (core/agreements/principles-and-decisions.md), [HYPOTHESIS], [EXTERNAL EVIDENCE] (confidence H/M/L), [INFERENCE] (mine). Read depth: the fetch tool returns stored page summaries from a small model, never raw full text; the shared fetch budget ran out mid-round (HTTP 403, 100/hour shared). So no source here is verified at FULL TEXT. Everything not marked "fetched" is background knowledge or search-title-only and is flagged unverified.

Jon's recalled metric ("how near different definitions of things are"; he said it referred to graph databasing as a potential approach) is not identified or guessed here. Section 5 lists candidate measures neutrally.

## 1. The gap, restated
[AGREED] Semantic architecture means structuring both the plugin/harness and what agents produce so they are organized semantically for fast agentic retrieval (Jon, 2026-12-11). Mandatory constraints are delivered deterministically by scope, not by semantic search alone, so this note concerns discovery (non-mandatory) context only.
Existing agent-era evidence (FULL-PICTURE, round3-D, semantic-graph file) [EXTERNAL EVIDENCE]: clean-vs-messy matched repos changed cost, not pass rate (arXiv 2605.20049: pass -0.9 pp, input tokens -7.1%, file revisits -33.8%; M-); one preregistered wiki study (arXiv 2607.04576) found one-line summaries plus a keyword tool cut cost 30 to 58% (M-). Nothing tests organization of a harness's own stored artifacts (decisions, plans, reports, memory) or of agent-written documentation stores. This note borrows from adjacent fields. Their subjects are mostly humans, so transfer to LLM agents is [INFERENCE] throughout.

## 2. Adjacent-field evidence
Weights are low because transfer is untested. Each entry says what it would predict for agents.

**2.1 Information foraging / information scent.** Fetched (Wikipedia summary, stored copy retrieved 2026-09-04; secondary, no effect sizes): https://en.wikipedia.org/wiki/Information_foraging. Users follow cues (link text, descriptions) to estimate the payoff of a path and leave when scent weakens; computational models (SNIF-ACT, Fu and Pirolli 2007) compute scent from word relatedness. The page reports no measured finding times. The primary literature (Pirolli and Card 1999, Psychological Review) is background knowledge, unverified. [EXTERNAL EVIDENCE] M for the theory's standing, L for any quantified effect here. Prediction: an agent choosing which file to open behaves like a forager reading labels, so path names, titles and one-line summaries are the "scent". Misleading scent (a name that suggests relevance but is not) costs wasted reads. [INFERENCE]

**2.2 Vocabulary problem / term mismatch.** Feitelson et al., "How Developers Choose Names" (arXiv 2103.07487; fetched, stored summary, retrieved date unknown): 234 respondents in experiment 1, 100 in experiment 2; two developers choose the same name for the same concept with median probability 6.9% (range 2.5 to 64.6%); prompt wording strongly steers word choice; the authors recommend a shared project lexicon, without measuring search. [EXTERNAL EVIDENCE] M for the naming variability finding (survey, mostly students, small scenarios); no search outcome measured. Furnas et al. 1987 (the original vocabulary problem) is background knowledge, unverified. Prediction: when an agent writes an artifact and a later agent searches, they will often use different words for one concept, and grep (lexical) fails exactly there. This is the mechanism by which controlled vocabulary, tags or glossaries could help; it also predicts that LLM-written names are less variable than human ones, because models share priors (unmeasured) [INFERENCE].

**2.3 Identifier naming and comprehension.** Hofmeister, Siegmund, Holt, "Shorter Identifier Names Take Longer to Comprehend", SANER 2017 (https://www.se.cs.uni-saarland.de/publications/docs/HoSeHo17.pdf; fetched, stored summary, retrieved 2026-12-11): 72 professional C# developers after heavy exclusion (only about a third of records used), within-subjects, six short snippets, find the semantic defect; full-word names were about 19% faster than letters or abbreviations (median about 1:24 vs 1:38 to 1:40; dz 0.32); no effect for syntax errors; accuracy not reported; authors flag artificial setup and a vowel-removal abbreviation scheme. [EXTERNAL EVIDENCE] M- (human, small code, one language). Prediction for agents: descriptive names help; effect on a model, which has no working-memory constraint but does have a token and attention constraint, is unmeasured [INFERENCE]. The Avidan and Feitelson 2017 study of variable-name effects appeared in the search results but I could not open it (budget).

**2.4 Classification theory (faceted vs hierarchical).** Search-title only: https://arxiv.org/pdf/1705.07047 ("Faceted classification: management and use"), not read. Background knowledge, unverified: Ranganathan's facets; Hearst-style faceted search user studies reporting better user satisfaction than single-hierarchy browsing for exploratory tasks. [EXTERNAL EVIDENCE] none verified; confidence L. Prediction: a single directory hierarchy forces one axis (for example by feature), whereas a record that needs retrieval by several axes (scope, status, authority, topic, date) is better served by metadata facets than by folders. [INFERENCE]

**2.5 Documentation architecture.** Diataxis (tutorial, how-to, reference, explanation) is a practitioner framework; no controlled study found. Search-title only: McGill work on task-oriented documentation (Arya thesis 2025, cs.mcgill.ca/~martin/theses/phd-arya-2025.pdf; 2025 ESE "casdoc" paper), not read, so I make no claim from it. [EXTERNAL EVIDENCE] L (practitioner). Prediction: separating doc types by reader intent could cut "wrong-type read" cost, but nothing measures it. [INFERENCE]

**2.6 Software modularity.** Parnas 1972 information hiding and package-by-feature are background knowledge, unverified. The agent-era proxy is the cleanliness pair study above (M-: cost but not capability changes; multi-module tasks gained most: input -10.7%, revisits -50.8%; hotspot tasks read more files, +11.2%). [AGREED] already states that line count, file count and physical proximity alone do not guarantee comprehension. Prediction: cohesion and change locality reduce the number of files an agent must read per change; the unit of benefit is revisits and reads, not pass rate. [INFERENCE, grounded in 2605.20049]

**2.7 Database schema design and normalization.** Background knowledge only: normalization trades read-time joins for write-time consistency; denormalized read models serve retrieval but need synchronization. No agent evidence. Prediction: records stored once with typed references (normalized) avoid contradiction on update but make a single read less self-contained; round3-D's granularity-knee hypothesis (function-level chunks were worst in arXiv 2605.04763, M) is the retrieval-side analog. [INFERENCE]

**2.8 Hypermedia and wiki structure.** Background knowledge only (link-structure and hub studies from hypertext research); not verified. Closest verified item is the wiki progressive-disclosure study already cited. Hub-heavy link structure flooding results appears in CodeAnchor (arXiv 2606.26979, L-M): forward links on hub files flood grep output. Prediction: index files that link to everything become hubs; keep index scope narrow. [INFERENCE]

**2.9 Tool and skill selection.** arXiv 2605.24660 (round3-D, L-M): scorer quality dominates; shorter shortlists raised choice accuracy but not end-to-end accuracy. Prediction: a harness's skill, rule and record catalogs behave as retrieval corpora, so description quality matters more than catalog layout, and precision gains may not convert to outcome gains. [INFERENCE on L-M evidence]

**2.10 Retrieval-method evidence (already in project files, not re-read).** No family dominates; fixed fusion beats routing (arXiv 2611.20455, M); generate-then-grep with LLM-written identifiers matched or beat dense on Python pools; agents never touch a gold file on 27 to 35% of samples (arXiv 2607.24882, M-); only 42% adoption of an optional graph tool (arXiv 2602.20048, L). These bound how much any organization scheme can buy: if the agent does not use the aid, the cost is paid with no benefit.

**Cross-field pattern [INFERENCE]:** every field says retrieval cost depends on (a) the cue quality at decision points (names, summaries, labels), (b) vocabulary agreement between writer and reader, (c) the number of axes a record must be found by, and (d) the upkeep of any derived aid. None supplies an agent-specific effect size. Evidence of benefit for agents is cost, not capability.

## 3. Candidate designs (options, no ranking, not exclusive)
Costs are qualitative [INFERENCE] except where cited. "Unit" is a harness record (decision, plan, report, memory item) or an agent-written document.

### D1. Organization only (conventions, no derived artifacts)
Mechanism: stable path scheme, descriptive names with a project vocabulary list (per 2.2, 2.3), one concept per unit at a sensible size (2.7), type-separated folders (2.5). Agents use grep and read.
Cost: tokens near zero at retrieval; authoring cost to follow conventions; maintenance is naming discipline and drift of the vocabulary list. Staleness: none beyond renames breaking references. Failure mode: convention erosion across many agent writers; term mismatch if the vocabulary is not enforced.
Fits: cleanliness pair evidence (M-) and naming results; weakest evidence of benefit for non-code stores.

### D2. Summaries and index files (progressive disclosure)
Mechanism: each unit carries a one-line summary; each folder has an index listing summaries (information scent, 2.1); optionally a keyword lookup tool. Closest to the one wiki study (cost -30% to -58%, quality non-inferior; savings from targeted access, and a capable agent often skipped the index, M-).
Cost: tokens to load an index grow with store size (a flat index is a hub, 2.8); authoring tokens per write; maintenance: summaries drift when units change unless regenerated at write time. A second routing level did not beat flat routing in arXiv 2607.17598 (L-M). Staleness: moderate; mitigated by binding the summary to the unit's content hash or version [INFERENCE].

### D3. Typed metadata (facets in frontmatter or sidecar)
Mechanism: fixed fields (type, scope, status, authority, topic tags, supersedes) enabling filter-then-read; a parser, not a model, builds listings. Faceted classification (2.4) is the theory; [AGREED] schema work already identified scope, status, authority, provenance, supersession as fields.
Cost: write-time schema compliance (tokens per record, validation failures); maintenance: schema versioning; tag vocabulary drift (2.2). Staleness: low if listings are derived by script; metadata can still be wrong. Failure mode: agents ignoring filters and grepping bodies anyway.

### D4. Derived structural map (parser-built, no model)
Mechanism: a map of units, titles, declared references and tags regenerated from sources, cut to a token budget (the repo-map pattern; Aider repomap doc, vendor description, M for mechanism). Rebuilt on change, bound to a version.
Cost: build cost low; per-session tokens bounded by the budget; staleness controlled by regeneration but a stale map is a silent error. Combines with D3. Evidence: structural maps save tokens when localization is the bottleneck, neutral on edit-bound tasks (arXiv 2611.07286, M-).

### D5. Record graph (typed edges over harness records)
Mechanism: units are nodes; edges (supersedes, derived-from, applies-to-scope, requires, contradicts) are declared fields, traversed deterministically or by a query tool. This is the form Jon's graph-databasing statement could take; H12 stays a hypothesis. Physical store (files vs database) is a separate, unselected question; [AGREED] says logical stores first.
Cost: edge authoring and review; edge staleness; traversal tokens; adoption risk (42% tool use in one study; LLM-written graph queries looped in CodexGraph, M-). Evidence that missing edges hurt: one synthetic study (30% missing edges collapsed accuracy, L). Benefit expected for multi-hop and temporal questions, not for single lookups (arXiv 2502.11371, M). Hub effects distort hop distance (CodeAnchor).

Layering is possible (D1 under all; D2 and D3 compose; D4 derives from D3; D5 adds edges to D3). The experiment below tests increments.

## 4. Validating experiment (theoretical specification, not run)

**Question.** Does each organization level lower cost per accepted outcome for fresh agents retrieving from a store of agent-produced and harness-stored artifacts?

**Design.** Take one real artifact corpus (plan and decision records, reports, agent-written docs, code notes) from one or more of Jon's projects (open: Jon's repos vs public repos; round3-D Q15). Produce matched variants of the same content, differing only in organization:
- U (unorganized): flat or date-ordered, generic or original names, no summaries.
- A (D1), B (D1+D2), C (D1+D3, derived listing by script), D (C+D4), E (D+D5 edges).
Content must be identical across variants; a script transforms layout, and an independent check confirms equal content hashes of the unit bodies. Generation of summaries or metadata is done once, by one fixed procedure, and its token cost is recorded as authoring cost.

**Tasks.** Fresh agent per task (no prior memory), drawn from three types: (1) lookup (find the record stating X), (2) multi-hop (find the record that superseded the one that required Y), (3) edit-bound (apply a change that requires knowing three related records). Gold relevant records are labelled in advance by someone not tuning the organization. Include a localization-bound vs edit-bound split (evidence shows opposite signs) and vocabulary-shift queries (task phrased in words absent from the target unit) to probe term mismatch. Include small and large model tiers, because structural aids helped weaker models most in earlier evidence.

**Metrics.**
- Primary: accepted outcome per total tokens (input plus output plus tool-output tokens, including map or index loading) [AGREED lens: cost of correct context].
- Localization effort: reads before first gold-record read, distinct files opened, file revisits, tool calls, wall time.
- Quality: gold-context recall at end of the run; task acceptance by a fixed rubric or deterministic checker; harm check on mandatory-rule recall (the store must not make mandatory delivery depend on retrieval).
- Costs reported separately: authoring tokens, regeneration tokens, index size.

**Controls and confounds.** Same model, harness, prompt and tool set across variants; randomized task order; multiple runs per cell (run-to-run spread was about 2.5x in 2605.20049, so single runs are not informative); forced vs optional use of the aid (adoption was 42% in one study) recorded as a factor, with an adoption rate reported; comment or summary volume as a confound (named in the cleanliness study), so add a variant with equal-length irrelevant text; staleness injection (summaries or map N changes behind) to measure silent-error cost; blind grading where possible; store size sweep (small vs large corpus, since benefits grew with corpus size in 2607.17598).

**Sample-size notes.** No effect size for agents in this domain is established, so power cannot be computed properly. As a planning anchor only: the nearest studies show per-task token deltas from -47% to +44% with about 2.5x run spread, so detecting a 7% mean cost change needs many tasks and repeats (order of tens of tasks per cell with at least 3 to 5 runs; to be set from a pilot's observed variance, not from this note). Analysis should use paired comparisons per task with task as a random effect, report intervals, and preregister the primary metric (the wiki study was preregistered, which is worth copying). Rater agreement for subjective grading failed its threshold in the wiki study (kappa 0.23), so prefer deterministic gold labels.

**Decision-relevance (not a decision).** Results would inform which increment, if any, pays for its authoring and upkeep; a null result for D2 to D5 over D1 would itself be informative.

## 5. Neutral catalogue: candidate "nearness" measures for scoring organization
For ranking variants by how near related definitions sit (not identifying Jon's metric): hop distance on a reference graph; embedding similarity of definition text; lexical overlap of names; co-change coupling; containment closeness (same folder). Validation of any of them: correlate with fresh-agent reads-to-first-gold-hit in the experiment. Evidence that any predicts agent success is absent (round3-D, semantic-graph file).

## 6. Confidence and limits
- Cost-not-capability effect of organization: M- for code (one matched study); L for harness stores.
- Summaries speed access: M- (one preregistered wiki study).
- Term mismatch between writers and searchers: M for humans (Feitelson survey), unmeasured for LLM writers.
- Descriptive names help comprehension: M- for humans; unknown for agents.
- Facets, Diataxis, Parnas, normalization, hypertext structure: not verified this round; background knowledge or title-only.
- Fetch budget ended after three successful pages; no source read at FULL TEXT. Human-subject evidence transfers to LLM agents only by inference.

## 7. What only Jon can supply
Which artifacts count as "output"; whether the consumer is a fresh agent, a human reviewer, or both; what "optimal" means (tokens to first correct record, safe-edit success, or cost per accepted outcome); whether tests may use his repos; his recalled nearness measure; whether graph databasing is meant as the store or as the query layer.

## Sources (URL; read depth; date shown)
- https://www.se.cs.uni-saarland.de/publications/docs/HoSeHo17.pdf; stored summary; retrieved 2026-12-11
- https://arxiv.org/pdf/2103.07487.pdf; stored summary; retrieved date not shown
- https://en.wikipedia.org/wiki/Information_foraging; stored summary; retrieved 2026-09-04
- Title-only (not read): https://www.cse.huji.ac.il/~feit/papers/Names17ICPC.pdf, https://arxiv.org/pdf/1705.07047, https://www.cs.mcgill.ca/~martin/theses/phd-arya-2025.pdf, https://www.cs.mcgill.ca/~martin/papers/2025-ese-casdoc.pdf
- Carried from project files, not re-fetched: arXiv 2605.20049, 2607.04576, 2607.17598, 2602.20048, 2611.20455, 2607.24882, 2611.07286, 2606.26979, 2502.11371, 2605.04763, 2605.24660
