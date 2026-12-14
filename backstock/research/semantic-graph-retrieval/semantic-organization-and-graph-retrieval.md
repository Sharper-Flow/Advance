# Semantic organization and graph retrieval: external evidence

Date: 2026-12-11. Status: theoretical research input. No technology selected, nothing promoted into agreements.
Labels: **[A]** agreed (core/agreements/principles-and-decisions.md), **[H]** hypothesis (architectural-hypotheses.md), **[E]** external evidence with confidence H/M/L.
Method caveat: pages were read through a summarising fetch tool (same as the sibling gap-research files). Figures are as returned; I did not open original PDFs line by line. Many sources are 2026 preprints I could not cross-check; treat single-study numbers as M or L.

## 0. What Jon described (restated, not decided)
- **Semantic architecture** [Jon, 2026-12-11, thread input; not yet in agreements]: both the plugin/harness structure and the agents' own outputs are organized semantically so they are optimal for fast agentic retrieval. Closest existing items: [A] "agent-native information architecture" and "architecture optimized for future agent discoverability"; [H08] semantic discoverability and explicit relationships.
- **"How near definitions are"** [Jon: referred to graph databasing as a potential approach]. Open question Q16 says the exact metric is unrecalled. This file offers *candidate measures* only. It does not identify which one Jon meant.

## 1. Headline findings (evidence-first)
1. **Structure of the code itself measurably changes agent cost, little changes correctness.** Matched clean vs messy repos: pass rate about unchanged (-0.9 pp), input tokens -7.1%, file revisits -33.8% (one model, one harness) [E, M-]. So "organize for retrieval" mostly buys *cost of correct context*, not capability.
2. **No single retrieval family wins.** Lexical (grep/BM25), dense embeddings, and structural/graph signals are complementary and task-dependent; fixed fusion beats routing [E, M].
3. **Graph/structure helps most where lexical search cannot reach**: hidden or multi-hop dependencies, and localization-bound tasks. It helps little or adds cost on simple lookups and on edit-bound tasks [E, M-].
4. **Graph value is sensitive to whether the agent actually uses it and to who writes the queries.** Tool adoption was the bottleneck in one study; LLM-written graph queries loop and inflate tokens in another [E, L-M].
5. **GraphRAG over prose is not a free win.** Plain vector RAG matches or beats it on simple questions, graph helps on multi-hop and temporal ones, and LLM-built graph indexing is far more expensive [E, M]. Code is different from prose: its edges can be extracted deterministically by parsers, which removes the LLM construction cost [inference, mine].
6. **The cheapest "graph" is a tag or index in plain text.** Writing static call/inheritance facts into files as comments and letting a grep-first agent see them gave small, reproducible gains for +9 to +10% tokens [E, L-M, one agent, Python only].
7. **Staleness is the main upkeep risk and is under-measured.** Content-hash or mtime caching is standard; I found no measured staleness-induced error rates for coding agents [E, gap].

## 2. Organization and agent navigation: evidence

| Source | Finding | Confidence |
|---|---|---|
| Does Code Cleanliness Affect Coding Agents? (arXiv 2605.20049) | 6 matched repo pairs (3 Java, 3 Python), 33 tasks, 660 trials, Claude Code + Sonnet 4.6. Cleaner side: pass -0.9 pp, input tokens -7.1%, output tokens -8.5%, file revisits -33.8%. Multi-module tasks: input -10.7%, revisits -50.8%. Hotspot tasks: files read +11.2%. Per-task token deltas -47% to +44%; run-to-run spread ~2.5x. Comment volume was a confound. | M-: controlled but one model/harness, author-chosen tasks, short horizon |
| Progressive disclosure for an LLM-maintained wiki (arXiv 2607.04576), 709 pages, 960 runs, preregistered | Adding one-line page summaries plus a keyword retrieval tool cut cost 30% (enforced), 34% (free), 58% (forced preload); answer quality non-inferior overall. Savings came from more targeted access, not from avoiding index load (a capable agent rarely loaded the index anyway). Human-judge agreement failed the preregistered threshold (kappa 0.23). | M-: preregistered but one corpus/model, rater reliability failed |
| Is Progressive Disclosure All You Need? (arXiv 2607.17598), book QA as agent env | Flat one-level routing matched or beat raw navigation, and helps as corpus grows (K=20 books: raw 0.257 vs flat 0.462, Codex En.QA). A second routing level never beat flat and sometimes collapsed. Strong agents already grep named entities. "Buys context, not intelligence." | L-M: not code; memorization confound; many cells within 1 SE |
| Navigation Paradox (arXiv 2602.20048) | One FastAPI repo, 30 tasks, Claude Sonnet 4.5. Hidden-dependency tasks: vanilla 76.2% vs graph tool 99.4% file coverage; on semantic tasks BM25 prepend won (100%). Graph tool adopted only 42% of the time; ACS 99.5% when used vs 80.2% when skipped. Prompt was revised mid-study, figures internally inconsistent. | L: independent preprint, confounded |
| Anthropic context engineering (existing 01 file) | Claude Code: always-loaded CLAUDE.md plus just-in-time grep/glob with lightweight identifiers. | M (vendor description, no benchmark) |
| Augment/jxnl write-up | Qualitative: "grep and find were sufficient" on SWE-bench Verified; embeddings not the bottleneck. No numbers. | L (anecdote) |

Reading for TurboGoost: organization affects *how many tokens and revisits* correct context costs far more than whether the task is solvable. Of the three structural interventions tested (clean modular code, summary index, graph tool), each is cost-and-localization-bound, with a documented failure when a tool is not used. This is relevant to [H08], which currently has no matched evidence of its own.

## 3. Retrieval families compared

### 3.1 Lexical vs dense vs structural (code)
- **Embeddings vs Grep** (Ant Group, arXiv 2611.20455, REPOPREMIUM, 1,265 queries, 10 Python repos + lockbox 539 queries). Dense premium over untuned chunked BM25 is +0.12 to +0.19 nDCG@10, shrinking to +0.03 to +0.13 against tuned whole-file BM25. LLM-written identifiers plus BM25 ("generate-then-grep") matched or beat dense in every Python pool (e.g. 0.613 vs 0.532). Fixed fusion beat dense (0.609 vs 0.550 dev; 0.551 vs 0.533 lockbox). A per-query router gained +0.005 against an oracle +0.077; predictors scored AUROC 0.47 to 0.54. In 96 agent tasks, swapping the search tool moved exact-match by about 0.04; swapping the LLM moved it 0.03 to 0.30. Grep-vs-dense head-to-head numbers are not given. No token counts. [E, M: preregistered lockbox, but localization only, 10 Python repos]
- **Agent Retrieval Bench** (arXiv 2607.24882, 427 samples, 25 repos). No family dominates. Embedding (Qwen3-8B) R@20 0.703, RepoMap (Aider-style structural ranker) 0.633, lexical 0.494, BM25 0.445. Under an 8k budget RepoMap yields the most gold context (BCY 0.379 vs 0.373 vs BM25 0.205). Fusion of dense + RepoMap beat both (R@20 0.733). Retrieval seeds cut later reading (post-seed read tokens 1,857 with fused seeds vs 2,137 with none, but seed tokens cost about 3,300). Agents never touch a gold file on 27 to 35% of samples. Raw score thresholds do not abstain well. Pilot single-run, no CIs. [E, M-]
- **Aider repo map** (docs via DeepWiki summary): tree-sitter def/ref tags build a file graph; PageRank with personalization toward files in chat or mentioned identifiers; output trimmed to a token budget; mtime-keyed disk cache. A deterministic, no-LLM structural summary. Primary source not re-read. [E, M for mechanism]

### 3.2 Code graphs for agents
- **How Should Agents See Code?** (York, arXiv 2611.07286). Claude Code + Haiku 4.5, five representations (AST, call graph, deps, docs, hybrid) via MCP vs raw tools, k=1 runs. Fault localization (152): fR@10 0.717 -> 0.757 to 0.829, tokens -25 to -39%, wall time higher. Repair (SWE-bench Pro, 253): resolved 49.0% -> 44.3 to 50.6%, tokens -17 to -26%. Test generation: hybrid 47.8% vs 44.7%, all token costs higher. Security patching: callgraph 34.3% vs 28.9%. Authors: "most useful as token-saving tools when localization is the bottleneck"; forced map-first hook confounds; map construction cost excluded. [E, M-]
- **Deterministic anchoring / CodeAnchor** (Beihang, ISSTA 2026, arXiv 2606.26979). Static call/inheritance links written as comments; grep-first Codex agent; SWE-bench Lite/Verified. Func@5 +2.2 pp (p=0.041) on Lite, +1.2 pp Verified, rounds -1.5 to -1.6, input tokens +9 to +10%. Denser tags (config, dataflow) cost +14 to +30% tokens for no Lite gain. Inverse-only links hurt on Lite. Hub-heavy repos flood search with forward links. Run variance roughly halved on Lite. Localization only. [E, L-M]
- **LocAgent** (arXiv 2503.09089, ACL 2025). Heterogeneous graph (directory/file/class/function; contain/import/invoke/inherit), indexed "in seconds"; multi-hop traversal tool. SWE-Bench-Lite file Acc@5 92.7 (Qwen2.5-32B fine-tuned) vs OpenHands 90.2. Ablation: Hops=1 lowers function Acc@10 71.5 -> 66.8; removing the traversal tool 66.1. Cost about $0.09/example fine-tuned 32B vs $1.2 Claude-3.5 version. Difficulty measured as shortest-path hop distance between issue-mentioned and patched functions: every method degrades as hop distance grows, agent methods less so. Python only, bug repair only. [E, M-: peer-reviewed; model-specific numbers]
- **RepoGraph** (arXiv 2410.14684). tree-sitter line-level def/ref graph, k-hop ego-graph around a key term; plug-in to four frameworks, reports 32.8% average relative resolve-rate gain (e.g. Agentless 27.3 to 29.7). 2-hop flattened context hurt (26.0%); k>=3 avoided as noisy. Agent frameworks incur higher cost from repeated search calls. Truncated read. [E, L-M]
- **CodexGraph** (arXiv 2408.03910). Neo4j graph; LLM writes NL query then a translator writes Cypher; GPT-4o SWE-bench Lite 36.02 vs 28.78 (AutoCodeRover). Weaker model (Qwen2-72b) worse than no-RAG on some benchmarks. Token use up to about 2x baselines (22.2k vs 10.7k on CrossCodeEval). Authors report looping on unexecutable graph queries; 43 Sympy samples dropped for out-of-memory indexing. [E, M-: older models]

### 3.3 GraphRAG-style over text and knowledge
- **RAG vs GraphRAG** (arXiv 2502.11371). RAG better on single-hop and detail (NQ F1 64.8 vs 63.0); graph better on multi-hop, strongly on temporal queries (30.7 vs 50.6); Community-Global badly fails null queries (19.3 vs RAG 96.0). Construction time on MultiHop-RAG: RAG 135 vs KG-GraphRAG 7,702 (units not shown). KG covers only about 65% of answer entities. Hybrid integration best (77.6 on 70B) but runs both pipelines. [E, M]
- **GraphRAG-Bench / When to use graphs** (arXiv 2506.05690). Basic RAG comparable or better on simple retrieval; graphs help complex reasoning and summarisation. Tokens per query: vanilla RAG 879, HippoRAG2 1,008, Fast-GraphRAG 4,204, LightRAG ~100,832, MS-GraphRAG global 331,375. [E, M]
- **UnWeaver** (arXiv 2603.29875, claim by authors). Entity-enriched vector index reaches most of graph benefit: MS-GraphRAG indexing ~25.9M prompt tokens vs ~1.47M; MS-GraphRAG last on all four datasets; HippoRAG2 best on two. Single judge, small differences. [E, L-M]
- **Temporal knowledge graph** (Zep/Graphiti, in 01 file): bitemporal invalidate-not-delete edges; vendor benchmarks, LLM-judged contradictions. [E, L-M, already recorded]

Reading: graph gains over text come where the *question needs relationships* (multi-hop, temporal). LLM-extracted graphs pay heavy index cost and miss entities. For code, parsers provide sound-ish edges cheaply, so the trade is different [inference].

## 4. Graph distance and locality measures (candidate list, not Jon's metric)
Q16 asks which semantic or structural measures predict agent comprehension. Candidates found in the literature and agent studies. None is validated as a predictor of agent comprehension or maintenance success; that is the open gap.

| Measure family | Examples | What evidence exists | Fit for "how near definitions are" |
|---|---|---|---|
| Hop distance on a structural graph | shortest path on call/import/containment graph (LocAgent difficulty metric); k-hop ego-graph (RepoGraph) | LocAgent: localization accuracy falls with hop distance; RepoGraph: k=1 good, k>=2 noisy | Strongest direct evidence of relevance to agents; M- |
| Weighted reachability / centrality | PageRank over reference graph (Aider repo map, Agent Retrieval Bench's RepoMap) | Competitive R@20 and best budgeted yield at 8k; complementary to embeddings | Ranking rather than distance; M- |
| Hub/degree structure | out-degree, hub percentage | CodeAnchor: forward links flood on hubs; proposes degree thresholds | Distance is misleading around hubs; L-M |
| Lexical proximity | shared identifiers, BM25 | Tuned whole-file BM25 nearly closes the dense gap; identifier-bearing queries favour lexical | Cheap baseline; M |
| Embedding (semantic) similarity | cosine of code/text embeddings | Helps queries lacking rare identifiers; recall at 10 | Closest to the word "semantic"; M |
| Change coupling / co-change | logical coupling from version-control history; time-based coupling from IDE sessions | Robbes et al. (WCRE 2008): time-based coupling had highest recall and converged from fewer sessions (0.79 to 0.83 vs 0.14 to 0.34), two small systems, IDE data. No agent study. | Not graph-structural; captures hidden coupling that static graphs miss (inference); L for agents |
| Definition-level semantic closeness (what the definition says, not where it sits) | docstring/spec embedding, terminology/glossary linkage | Docs-only representation helped test generation slightly (47.2% vs 44.7%); no direct test of definition proximity | If "definitions" means domain/term definitions, this is the nearest family; unvalidated |

Not found: any study that validates a distance measure by predicting fresh-agent localization/edit success across repos (the validation H08 and Q16 propose). Combination of structural distance plus lexical plus change coupling is plausible but untested.

## 5. Costs, by approach (judge: cost of correct context [A])
| Approach | Selection cost | Index/build cost | Upkeep / staleness | Evidence on correctness |
|---|---|---|---|---|
| File tree + grep/read (agent-driven) | Tokens spent by agent exploring; extra rounds | None | None (always live) | Strong baseline; failure when no distinctive identifiers (27 to 35% of samples never touched gold file in one benchmark) |
| Folder/naming/summary convention (semantic organization) | Low; one-line summaries and stable paths | Authoring (humans or agent) | Summaries drift unless maintained; wiki study kept summaries in sync by LLM maintainer | Cost -30 to -58% at ~equal quality, one wiki; code-clean pairs -7% input |
| Structural map (repo map / tags) | Fixed token budget, deterministic | Seconds to minutes, parser only | Per-file mtime or hash invalidation; cheap to rebuild | Token-saving on localization-bound tasks; neutral or negative on edit-bound |
| Code graph tool (AST/call/import in DB) | Tool calls and traversal output | Parser pass; one memory failure reported | Needs incremental updates; cross-file edges change when any file changes | Gains on hidden/multi-hop; adoption and query errors are failure modes |
| Dense embedding index | Query + top-k | Encoding pass (minutes per repo); GPU or API | Chunks go stale; mirror lag, orphaned embeddings, silent partial index (reasoned, unmeasured) | Modest premium over tuned lexical; fusion helps |
| LLM-built knowledge graph / GraphRAG | Large token per query for some variants (up to ~331k) | 10x to 20x indexing tokens in cited comparisons | Re-extraction on change; LLM-judged contradiction | Helps multi-hop/temporal prose; not code-specific evidence |
| Text-embedded static facts (CodeAnchor-style) | Few extra tokens in grep output (+9 to +10% input) | Parser pass; regenerate on change | Tags in files are staleable like comments | Small localization gain |

Staleness evidence is thin: one practitioner article lists failure modes (mirror lag, orphaned embeddings, silent partial indexing) and mitigations (pin index to commit SHA, include SHA in responses, re-index tool, direct read before quoting symbols), but reports no measurements [E, L]. Aider's cache keys by file mtime; git commit hashes are a natural version binding [inference; fits [A] "version-bound evidence" in Q14].

## 6. Options for the semantic-architecture and graph question (no selection)
These are design options, each stating what it would need validating. They are not hypotheses already agreed.

**O1. Organization only, no index.** Semantic naming, stable paths, one-line summaries at folder/record level, explicit relationship fields in records; agents use grep/read. Cheapest, no staleness class beyond doc drift. Validate: matched fresh-agent tasks on organized vs unorganized variants of the same harness output store (cost per accepted outcome).
**O2. Organization + deterministic structural map.** Add a parser-generated map or tags, rebuilt per commit, under a fixed token budget. Validate on localization-bound vs edit-bound tasks separately (evidence shows opposite signs).
**O3. O2 + graph query tool for non-lexical links.** Graph traversal for hidden dependencies. Validate: adoption (does the agent call it, or must the harness call it), query-error loops, token cost net of reading displacement, hub effects.
**O4. Add dense or fused retrieval for non-code knowledge (decisions, briefs, outputs).** Evidence favours fixed fusion over routing. Validate on a gold-context recall eval.
**O5. Typed relationship graph over *harness records* (decisions, constraints, evidence, tasks), not code.** Edges such as supersedes, applies-to-scope, derived-from, contradicts. Evidence is indirect: bitemporal invalidation from Graphiti, GraphRAG's multi-hop and temporal strength. For TurboGoost the record graph is small and authored with governance fields, so LLM graph-building cost does not apply [inference]. Mandatory constraints still need deterministic scope delivery, not graph or semantic retrieval alone [A].
Also possible: these are layered, not exclusive.

## 7. Tie to agreements and hypotheses
- Supports [A] "retrieval assembles sufficient context without flooding" and "optimize total correctness, completeness, latency, tokens": every study that reports tokens shows the cost lever is selection and re-reading, not capability.
- Consistent with [A] "mandatory constraints not left to semantic search alone": no retrieval family has high enough recall to be sole carrier (gold file untouched on 27 to 35% of samples; routers cannot predict success; abstention poor). This extends but does not change the agreement.
- [A] "retrieved material is evidence, not authority": graph or embedding results are candidates with provenance; record edges could carry authority fields, but nothing external tests this.
- [H08] "semantic discoverability and explicit relationships help": partly supported (cleanliness pair, progressive-disclosure wiki, anchoring) but effects are modest: 7% tokens, +2 pp localization, 30 to 58% cost on one wiki. Physical locality and file count as proxies remain untested here.
- [H05] semantic indexes are one of several candidate stores: this file adds that index staleness and version binding must be handled.
- Q16: candidate measures in section 4. Jon's recalled metric is **not** identified.
- Challenges: any assumption that a graph database is needed because relationships exist. Evidence shows plain-text tags and parser-built in-memory maps deliver most of the measured gains; DB use is justified mainly when traversals are deep or frequent [inference, unvalidated].

## 8. Confidence summary and what to validate
- High confidence: mechanisms of grep, repo map, AST-graph construction exist and are cheap to build; GraphRAG over LLM-extracted text graphs costs far more to index.
- Medium: no single retrieval family dominates; fusion beats routing; structure helps localization more than editing.
- Low: that semantic organization lowers cost in a harness-output store (only wiki evidence); that any distance measure predicts agent success; that staleness harm is large (unmeasured).
- Not read or partly read: the tail of RAG-vs-GraphRAG and GraphRAG-Bench appendices, RepoGraph appendix E, original PDFs; Zep/Mem0 full text; Claude Code "no RAG" claims came only from secondary posts (not cited).
- Validation set to design (theory only): (1) same task set with organized vs unorganized output store, measuring cost per accepted outcome; (2) localization-bound vs edit-bound split; (3) forced vs optional graph-tool call; (4) staleness injection (index N commits behind) and rule/record-recall check; (5) candidate distance measures scored by correlation with fresh-agent localization effort; (6) multi-hop vs single-hop record queries over harness-record graph.

## 9. Source list
arXiv: 2611.20455 (Embeddings vs Grep), 2607.24882 (Agent Retrieval Bench), 2611.07286 (How Should Agents See Code), 2606.26979 (Deterministic Anchoring), 2503.09089 (LocAgent), 2410.14684 (RepoGraph), 2408.03910 (CodexGraph), 2602.20048 (Navigation Paradox), 2605.20049 (Code Cleanliness), 2607.04576 (Progressive Disclosure wiki), 2607.17598 (Progressive Disclosure long-context agents), 2502.11371 (RAG vs GraphRAG), 2506.05690 (GraphRAG-Bench), 2603.29875 (UnWeaver). Other: Aider repo map (deepwiki.com/Aider-AI/aider/4.1-repository-mapping), Robbes et al. WCRE 2008 coupling, tianpan.co index staleness article (opinion), jxnl.co Augment write-up (anecdote). Note: several of these are 2026 preprints retrieved from a cache; arXiv ids and dates should be rechecked before citing publicly.
