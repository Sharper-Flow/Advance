# Round 3-D: Semantic organization for fast agentic retrieval

Date: 2026-12-11. Theoretical research. No decisions, no technology picks, nothing promoted. Labels: [AGREED] = core/agreements/principles-and-decisions.md; [HYPOTHESIS]; [EXTERNAL EVIDENCE] (confidence H/M/L). Read-depth per source is stated as FULL TEXT, ABSTRACT or SEARCH-ONLY. In this round the fetch tool returned stored page summaries (retrieval dates shown), never raw full text, and the shared fetch budget ran out mid-round, so no source below was verified at FULL TEXT by me.

## 0. Framing
Jon's clarification (this thread): semantic architecture means organizing the structure of BOTH the harness/plugin itself AND the output agents produce, so both are optimally organized for fast agentic retrieval. Two targets, one question each:
- (a) Output: agent-written code, docs, specs. Can a fresh agent find the right thing quickly and cheaply?
- (b) Harness-internal: rules, plans, decision records, skills, memory. Can the harness (and agents) reach the right record without flooding context?

Relevant [AGREED] items: architecture optimized for future agent discoverability, explicit dependencies, cohesion and change locality, with line count, file count or physical proximity alone not guaranteeing comprehension (validate against research; section 3). Retrieval assembles sufficient context without flooding; mandatory constraints are applied deterministically by scope, not by semantic search alone (section 6). Optimize total correctness, retrieval completeness, latency, tokens (section 6). Logically distinct stores before physical ones (section 6). This round therefore treats semantic organization as serving discovery (non-mandatory) context; it does not touch the deterministic-delivery path for mandatory rules.

## 1. What existing work shows

### 1.1 Repository maps and code structure for agents
- Aider repo map. [EXTERNAL EVIDENCE] https://aider.chat/docs/repomap.html (stored copy, retrieved 2026-12-10; vendor documentation, page summary, not full text). A concise map of key classes/functions with signatures, ranked by a graph algorithm over file dependencies (files as nodes, dependency edges), fitted to a token budget (default 1k, dynamic), keeps "most often referenced" identifiers, and the model can request more files. This is documentation of a design, not an evaluation. Confidence in "it exists and works as described": H. Confidence it improves outcomes: not assessed by this source.
- RepoNav, CodeStruct, deterministic anchoring, graph-hop paper: already in 05 Q16 (ABSTRACT or fetched summary per that file). Reported there: RepoNav Function Acc@5 0.484 to 0.557 at about double the trace tokens (62.4k vs 31.7k); CodeStruct tokens down 12-38% on interface change; anchoring gains 1-2 points and halves variance on one benchmark; graph tools help most for 1.7-4B models, little at 32B. [EXTERNAL EVIDENCE] M for "structure helps localization, mostly weaker models"; L for maintenance outcomes. I did not re-fetch these.
- Pattern across all: the benefit is largest at 0-1 hop from lexical clues, and structure is usually bought with extra tokens, so net navigation cost is not uniformly reduced (RepoNav) while interface-level changes can reduce it (CodeStruct).

### 1.2 Semantic search versus grep-first
- "Is Grep All You Need? How Agent Harnesses Reshape Agentic Search", arXiv 2605.15184 (submitted 2026-05-14; ABSTRACT-level page, retrieved 2026-11-20). Compared grep vs vector retrieval on a 116-question LongMemEval sample across one custom harness and three provider CLIs. Grep generally scored higher, and overall scores depended strongly on harness and tool-calling style. No effect sizes on the page. This is conversational-memory QA, not code. [EXTERNAL EVIDENCE] L-M, transfer to code uncertain.
- Practitioner posts surfaced by search only (titles, not read): Augment on why grep beat embeddings in a SWE-bench agent (jxnl.co, 2025-09-11; fetch failed on budget), "Code Retrieval: Grep, RAG, or Both?" (Medium), Schmalbach comparison post. SEARCH-ONLY; weight as anecdote [L].
- Reading: no source I could verify shows a clean win for either; the harness and tool interface mediate the result. The more defensible claim is that semantic organization (good names, structure) makes grep effective, rather than replacing it [HYPOTHESIS].

### 1.3 Chunking by semantic unit versus fixed windows
- cAST, arXiv 2506.15655v2 (EMNLP Findings 2025; ABSTRACT plus tables as summarized, retrieved 2026-10-20). AST-aware recursive split/merge. Versus fixed-size chunking: RepoEval Recall@5 +4.3 points (abstract); e.g. 75.0 vs 70.7 (GIST), 83.9 vs 82.1 (CodeSage); SWE-bench Pass@1 gains smaller (e.g. 16.7 vs 14.0 Claude-3.7-Sonnet with CodeSage; 15.0 vs 14.7 with GIST). Authors note limitation to pure code, static analysis only. Author-reported. [EXTERNAL EVIDENCE] M.
- Controlled study, arXiv 2605.04763 (ABSTRACT-level summary, retrieved 2026-10-05). 864 settings; function-level chunking worst (3.57-5.64 pp behind); declaration, sliding window and cAST within about 2.1 pp, sliding window slightly ahead on Python; ranking stable across retrievers and generators; cross-file context length mattered most (2,048 to 8,192 tokens: up to 4.2 pp); Python mostly, 6-9B generators, EM metric, single greedy runs. [EXTERNAL EVIDENCE] M, and it partly contradicts the strong form of "semantic unit beats window": the semantic unit "function" was worst, a reminder that unit granularity matters more than the label "semantic".
- Implication for (b): chunk granularity is a design variable for harness stores too; one-unit-per-record may be too small to carry context [HYPOTHESIS].

### 1.4 Tool-description organization and tool-selection scaling
- "How Many Tools Should an LLM Agent See? A Chance-Corrected Answer", arXiv 2605.24660 (page summary, retrieved 2026-10-13). Adaptive shortlist depth: BFCL (370 tools) 90.3% coverage at about 7.4 tools vs 90.8% at fixed 50; with Claude Sonnet 4.6, shorter lists (about 2.2 tools) gave 93.1% choice accuracy vs 87.1% with 5, end-to-end roughly equal (71.7% vs 73.3%); scorer quality dominates (weak BM25 expanded to about 80 tools; embedding scorers about 2). Small RL probes, single-seed on MetaTool. [EXTERNAL EVIDENCE] L-M.
- Surfaced by search only: ComplexMCP (arXiv 2605.10787), "Keyword search tied an 8B embedding model at picking agent tools" (towardsdatascience), Scalable LLM Agent Tool Access (arXiv 2607.15593). SEARCH-ONLY.
- Reading: tool/skill catalogs are a retrieval problem with the same structure as code retrieval; the quality of the descriptions and the scorer is the operative variable [HYPOTHESIS].

### 1.5 Memory organization
- A-Mem, arXiv 2502.12110 (NeurIPS 2025; ABSTRACT-level, retrieved 2026-10-07). Each memory becomes a note with contextual description, keywords, tags; notes are linked by similarity (Zettelkasten-inspired); new memories can update attributes of old ones. Abstract claims improvement over baselines on six models, no figures on the page, no limitations stated. Note the "evolution" feature rewrites old records, which is in tension with [AGREED] promotion-after-validation and supersede-don't-edit patterns in FULL-PICTURE L0/L4 (a tension to examine, not a finding). [EXTERNAL EVIDENCE] L-M.
- Hierarchical memory (MemGPT-style tiers), GovMem, memory-poisoning papers: not re-read this round; FULL-PICTURE section 7 already lists them as full-text-owed.

### 1.6 Not fetched this round (fetch budget exhausted); named from background knowledge, unverified
llms.txt (a proposed site-level index file pointing to markdown docs), AGENTS.md hierarchies (nested files by directory scope), Anthropic-style Agent Skills with progressive disclosure (short metadata always loaded, body loaded on trigger, resources on demand), Diataxis (tutorial/how-to/reference/explanation split), frontmatter metadata for retrieval, identifier-naming-and-retrieval studies, and RepoGraph (arXiv 2410.14684, surfaced in 05). Round-2-A (file in this folder, not re-read here) already covers AGENTS.md and context-file studies with mixed results per FULL-PICTURE section 2: no significant success effect, roughly 20% extra cost for LLM-generated files, 20-29% lower runtime in another study. I make no evidence claims about llms.txt, skills, Diataxis or naming. They are open items for the next round.

## 2. Neutral catalogue of "how near related definitions are" measures
Jon's words for his recalled metric: "a measurement of how near different definitions of things are". None of the items below is identified as his, and I do not guess which (if any) matches. The earlier "graph-hop distance" was the assistant's guess, not Jon's. Catalogue only, with what evidence exists:

| Measure family | What "near" means | Evidence relevant to agents |
|---|---|---|
| Embedding similarity of definitions | cosine distance between vectors of definition text/code | Used inside retrieval systems (cAST, 2605.04763 compare retrievers). Retriever choice moved EM by at most 1.11 pp in 2605.04763; scorer quality mattered strongly for tool selection (2605.24660). No source tests it as a measure of code-base organization quality. |
| Call/dependency/import graph distance (hops) | shortest path between definitions | 05 Q16: each extra hop multiplies localization odds by about 0.50-0.67 for small models (mirror abstract, one benchmark). Aider's ranking uses dependency edges. |
| Co-change coupling | how often definitions change together in history | Not found in agent literature this round. Classic software-engineering measure; agent validity untested here. |
| Lexical/identifier overlap | shared tokens or names between definitions or between query and definition | Underlies grep and BM25. 2605.24660: keyword/BM25 scorers perform poorly in some tool settings and tie embeddings in others (search-only title). 05: small models hold "mostly one-hop lexical picture". |
| Structural/containment closeness | same file, directory, class, module | 05: line count/physical locality found no evidence of predicting agent success; [AGREED] says validate. |
| Human-comprehension metrics (coupling/cohesion, cognitive complexity) | complexity/cohesion of units | Validated, if at all, on humans (05). |

Different measures answer different questions (similarity of meaning vs of structure vs of history). Which one corresponds to Jon's idea of "near definitions", or whether it is a fifth thing, is only Jon's to say.

## 3. Evidence on token cost of navigation, and structure vs search
- Structure interfaces can cut tokens (CodeStruct 12-38%, per 05) or add them (RepoNav about 2x trace tokens; dense edges +19% with no gain per anchoring paper). So "structure reduces navigation cost" is not general. [EXTERNAL EVIDENCE] M for mixed.
- Search method is mediated by harness and tool design (2605.15184). So there is no robust, harness-independent ranking of grep vs semantic.
- Cross-file context quantity, not chunk label, was the strongest lever in the one controlled chunking study (2605.04763), with diminishing returns beyond 4,096 tokens. Suggests a budget curve exists: spend tokens on context up to a knee [HYPOTHESIS].
- Shorter, better-scored tool shortlists raised choice accuracy but not end-to-end accuracy (2605.24660): retrieval precision gains may not convert into task gains.
- Model-size dependence: structural aids help small models most (05). A harness serving mixed model tiers cannot assume one organization is optimal for all.
- Absent: any measurement of whether organizing agent-produced output semantically (names, layout, doc hierarchy) speeds later fresh-agent retrieval. All sources above change the tool, index or chunking, not the repository's own organization. This is the central gap relative to Jon's definition (a) and for harness artifacts (b) there is no comparable study at all.

## 4. Candidate hypotheses to test (not decisions)
Each is a [HYPOTHESIS], testable with fresh agents on held tasks, measuring accepted outcome per total cost of correct context [AGREED lens from FULL-PICTURE section 2].
1. Naming/layout: for the same code, a layout whose identifiers and paths carry the domain vocabulary raises first-hit grep success and lowers navigation tokens versus a neutral or generic-name layout, with the effect larger for small models.
2. Index-and-detail: a short index per directory or per record store (what exists, where, when to open) beats both flat file lists and embedding search on tokens-to-correct-record, for harness artifacts.
3. Granularity knee: there is a chunk/record size below which retrieval quality drops (the function-chunk result analog), so records too small to be self-contained cost more than they save.
4. Metadata retrieval: structured fields (scope, status, authority) used as filters before any ranking improve precision for rules/plans/decisions without model involvement; semantic ranking adds value only for the non-mandatory remainder. Consistent with [AGREED] section 6.
5. Cheap-first ordering: lexical lookup then structural graph then embeddings then model reranking, stopping when the first sufficient hit occurs, lowers cost without lowering recall relative to always-embedding.
6. Staleness: derived indexes (maps, tool shortlists) that are rebuilt from the source of truth stay correct; hand-maintained indexes drift. Compare drift rates.
7. Link/evolution risk: A-Mem-style rewriting of existing notes helps retrieval but harms provenance and authority integrity; test against a supersede-only variant.
8. Proximity measures: compare the catalogue measures in section 2 as predictors of fresh-agent localization and safe edit across model sizes; add Jon's measure when supplied (as in 05 Q16).
9. Same structure for two audiences: test whether a layout tuned for agent retrieval harms human review (needed because [AGREED] separates human judgment domains).

## 5. Confidence summary
- Aider repo map description: H (vendor doc), outcome effect unknown.
- Structure helps localization, mostly weaker models: M.
- AST/semantic chunking modestly helps; granularity matters; not decisive: M.
- Grep vs semantic: no general winner; harness-dependent: M for "mixed", L for either side.
- Tool-list size scaling: L-M.
- Memory organization (A-Mem): L-M, abstract only.
- Repository/doc organization itself improving agent retrieval: no direct evidence found.

## 6. Limits
Fetch budget exhausted; several searched sources only seen by title; llms.txt, AGENTS.md hierarchies, skills progressive disclosure, Diataxis and naming studies are unresearched this round. Page summaries came from a small model reading stored pages, so figures are as-reported, not checked against full papers. Many results are Python-only, small-model, single-benchmark.

## 7. What only Jon can supply
- His recalled measure of "how near different definitions of things are" (any form: example, a sentence on what it compared, where he met it).
- Which artifacts count as "output" for (a): code only, or also specs, plans, decision records, test files, reports.
- Which retrieval consumer matters: a fresh agent resuming, a human reviewer, or both.
- The outcome that defines "optimal": time/tokens to first correct artifact, safe-edit success, or total cost per accepted outcome.
- Whether evidence from other repositories is acceptable, or whether tests must run on his own repositories (as 05 Q15 raised).
- Tolerance for structural conventions imposed on agent output versus emerging organically.

## Sources (URL; read depth; date shown)
- https://aider.chat/docs/repomap.html; stored page summary; retrieved 2026-12-10
- https://arxiv.org/abs/2605.15184; ABSTRACT summary; retrieved 2026-11-20 (submitted 2026-05-14)
- https://arxiv.org/html/2506.15655v2; summary of abstract and tables; retrieved 2026-10-20
- https://arxiv.org/pdf/2605.04763; summary; retrieved 2026-10-05
- https://arxiv.org/pdf/2605.24660; summary; retrieved 2026-10-13
- https://arxiv.org/abs/2502.12110; ABSTRACT summary; retrieved 2026-10-07
- Search-only: https://jxnl.co/writing/2025/09/11/why-grep-beat-embeddings-in-our-swe-bench-agent-lessons-from-augment/ (fetch failed), https://arxiv.org/pdf/2605.10787, https://arxiv.org/pdf/2607.15593, https://towardsdatascience.com/keyword-search-tied-an-8b-embedding-model-at-picking-agent-tools/, https://medium.com/@jhanavibehl/code-retrieval-grep-rag-or-both-706cdefd0b70
- Carried from 05 (not re-fetched): arXiv 2609.08355, 2604.05407, 2606.26979, 2610.33958 (mirror), 2410.14684
