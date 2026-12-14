# What graphify is, and the tools and approaches like it

**Date:** 2026-12-11. **Status:** external evidence for the TurboGoost design, not an agreement. Nothing here selects a product, vendor or technology.
**Labels:** **[E-H/M/L]** external evidence and its strength; **[I]** my inference; **[A]** agreed in `core/agreements/principles-and-decisions.md`; **[H]** hypothesis.
**Why this exists:** Jon, 2026-12-11: "We need something like graphify for agents to use."

## 1. Which tool "graphify" is
**Identified with high confidence, but confirmation is Jon's.** The name matches one widely used open-source tool, and I found no other coding tool called graphify:
- **Graphify** (repository `Graphify-Labs/graphify`, earlier `safishamsi/graphify`; the PyPI package is `graphifyy` with a double y; the command is `graphify`). It was first released on 2026-04-04. The latest release I saw is 0.9.129, from 2026-12-09, after 295 releases. It is Apache-2.0 licensed (InfoQ says dual MIT and Apache-2.0). It started as "a Claude Code skill" (`/graphify`) and now installs into more than 20 agent tools. A company, Graphify Labs (YC S26), sells a hosted, always-on version beside the open-source command-line tool. [E-H for these facts: PyPI metadata and README, read in full]
- Its README says it "loads in Oh My Pi: `omp plugin install "$(graphify pi guard path)"`" alongside the Pi coding agent. That matters because omp.sh is TurboGoost's working assumption [A §11]. [E-M: the claim is first-party and I did not test it]
- The GitHub API was not reachable from this session, so I have **not** verified star counts. LinkedIn posts in search results mention figures from 82K to 135K stars, but I did not open them and do not rely on them.

## 2. What it actually does (from the current README, the how-it-works page and the benchmarks page, all read in full)
**Build, in three passes:**
1. **Code, with no model:** tree-sitter parses about 40 languages into nodes (files, classes, functions, imports, and `# NOTE:` and `# WHY:` rationale comments) and edges (`calls`, `imports`, `inherits`, `uses`, `method`). Cross-file references are resolved, and SQL tables and foreign keys are extracted. Everything runs locally.
2. **Video and audio:** transcribed locally.
3. **Docs, PDFs and images, with a model:** subagents, or a configured model, extract concepts and relationships, including `semantically_similar_to` edges. This pass costs tokens and can be turned off (`--code-only`, `GRAPHIFY_BACKEND=none`).

Then **Leiden community detection** groups nodes into "subsystems", each labelled without a model. The highest-degree nodes are reported as "god nodes".

**Outputs:** `graphify-out/graph.json` (NetworkX node-link format, with a schema version), `GRAPH_REPORT.md` (hubs, surprising connections, suggested questions), `graph.html`, and optionally a markdown wiki with an `index.md` plus one article per community, "for agent navigation".

**Edges carry provenance.** Each edge is tagged `EXTRACTED` (explicit in the source, confidence 1.0), `INFERRED` (a score from 0.55 to 0.95) or `AMBIGUOUS`, along with the source file and location. A path query reports its weakest hop.

**Staying current:** a SHA-256 content cache (only changed files are re-extracted), `--update`, a watch mode (code is rebuilt instantly with no model; doc changes only notify), and a git post-commit and checkout hook. The README advises running `graphify update .` after `git pull`.

**How agents use it (the part that matters for TurboGoost):**
- **Narrow query verbs** against the persisted graph, so the agent never loads the graph itself:
  - `query "<question>"` returns a scoped subgraph. The default budget is **2,000 tokens at depth 2**, configurable per project.
  - `path A B` and `explain X`.
  - Terse lookups that return `file:line` "in tens of tokens": `def`, `callers`, `callees`, `chain`, `importers`, `tests`, `outline`.
  - An ambiguous name is **refused, with the candidates listed** (exit code 3). No match gives exit code 4.
- **The same verbs over MCP:** `query_graph`, `affected` (reverse traversal: "what breaks if you change" a node or file), `shortest_path`, `get_node`, `get_neighbors`, `get_community`, `god_nodes`, plus pull-request impact and conflict tools (`prs --conflicts`: pull requests that share graph subsystems, as a merge-order risk).
- **Steering:** where hooks exist, a pre-tool hook nudges the agent toward a graph query before it greps or reads indexed files. A **strict mode** denies one Read or Grep per session until a recent graph query has oriented the agent. Where hooks do not exist, an instruction file (for example `AGENTS.md`) asks for "query-first".
- **Exclusions:** `.gitignore`, `.graphifyignore`, `--exclude`, and `--no-tests` for queries.
- **Privacy:** queries are logged locally by default (the question and the nodes returned).

## 3. What its evidence shows
| Claim | What lies behind it | Strength |
|---|---|---|
| "71.5x fewer tokens per query" | 52 files (Karpathy repositories, papers, images), compared with **reading all the raw files**. About 1x on 6 files, 5.4x on 4 mixed files | **L**: first-party, and the baseline is a straw man. No agent reads everything |
| ERPNext code questions: key-fact coverage 70.8% to 82.0% | **n = 6 questions**, one agent (a grep, read and list floor plus one graphify tool), at most 14 turns, "about 140K tokens per query" | **L**: first-party, tiny n. The token figure is large, and it is not said whether it is a per-request or a total figure |
| Memory benchmarks (LOCOMO recall@10 0.497, LongMemEval-S 76%) | Conversational memory, not code navigation. Its own harness, a single model, and a judge validated against a second judge (kappa 0.81) | M for that task, **not relevant** to code retrieval |
| `INFERRED` cross-file edges are precise | 12 of 12 correct, in one dated manual spot-check on FastAPI | L |
| Independent view | InfoQ news (2026-09): no figures. It reports mixed user experience: grep "can still be faster on mid-sized repositories"; parsing and cross-file resolution "still maturing" | L |

**Reading [I]:** graphify is a well-packaged, deterministic code-structure index with narrow, budgeted query verbs, plus an optional model pass for non-code material. There is no independent, controlled evidence yet that it lowers the context a coding agent needs. Its own code result is six questions, and its headline token figure compares against reading every raw file.

## 4. Comparable tools and approaches
Grouped by mechanism. "Read" says how deeply I read each source this session; earlier rounds are cited by file.

| Tool or approach | Mechanism | Evidence on context and accuracy | Strength | Read |
|---|---|---|---|---|
| **Aider repo map** | tree-sitter definition and reference tags, a file graph, PageRank personalized to the files in play, output cut to a token budget, cache keyed by modification time | Agent Retrieval Bench: the most gold context under an 8k budget (yield 0.379 against BM25's 0.205), and fused with embeddings it beat both | M- | Earlier round (semantic-graph-retrieval) |
| **codebase-memory-mcp** (Vogel et al., arXiv 2603.27277) | tree-sitter for 66 languages, a property graph in one SQLite file, 14 MCP tools. Incremental by file hash, about 1.2 s | 31 repositories (one per language), 12 question types, Claude Opus 4.6. Graph agent against a grep-and-read agent: **about 10x fewer tokens per question (about 1k against 10k), 2.1x fewer tool calls, and lower quality, 0.83 against 0.92**. Grep won on questions needing full source (16 of 31 languages) and exhaustive call sites (10 of 31). Macro-heavy C scored 0.58 against 1.00 | L-M: one model, one repository per language, graded by the first author | Paper summary, plus one critical blog review |
| **code-review-graph** | tree-sitter to SQLite. Blast radius as a breadth-first search over imports, calls, inheritance and tests, at depth 1 to 2 | Author-reported over 13 commits in 6 repositories: 8.2x average fewer tokens in review (49x on one monorepo, **under 1x on Express**). "Perfect recall" on impacted files, with some false positives. Overhead exceeds the savings on small repositories (under about 200 files) | L | Blog summary |
| **Serena** | Language servers (LSP) behind MCP tools: find symbol, file outline, find referencing symbols, symbol-level edits. Compiler-grade resolution, no persisted graph | No controlled study found | mechanism M, effect none | README, by grep only |
| **GitNexus** and similar MCP graph servers | Same family: parser-built graph exposed through MCP | Not assessed | — | Search results only, **not read** |
| **LocAgent, RepoGraph, CodexGraph** | Heterogeneous code graphs with traversal tools | LocAgent: localization falls as hop distance grows, and removing traversal hurts. RepoGraph: 1 hop helps, 2 hops flattened into context hurts. CodexGraph: up to 2x tokens, and loops on bad queries | M- | Earlier round |
| **"How should agents see code?"** (arXiv 2611.07286) | Five representations (AST, call graph, dependencies, docs, hybrid) given as MCP tools | Fault localization fR@10 rose from 0.717 to between 0.757 and 0.829 with **25 to 39% fewer tokens**. Repair mixed (44.3 to 50.6% against 49.0%). Test generation cost more | M- | Earlier round |
| **CodeAnchor** | Static call and inheritance facts written into files as comments, for a grep-first agent | +2.2 points localization (p = 0.041), +9 to 10% tokens. Denser tags cost more for nothing | L-M | Earlier round |
| **Classic symbol indexes** (ctags, LSIF and SCIP, Kythe, Glean) | Definitions and references, precomputed by compilers or parsers | Mature in IDEs and code search. No agent study read | background [I] | Not re-read |
| **Repository context files** (AGENTS.md and similar) | Always-loaded prose about the repository | See file 02: modest speed gains, cost rises, and **they do not shorten the path to relevant files** | M | File 02 |
| **File-level documentation for localization** (RepoRepair, arXiv 2603.01048) | A model writes one summary per file and function, used to pick files | File localization on SWE-bench Multimodal: 309 of 517 with docs against 180 without (falling back to Agentless's path-based selection). Lite: 237 against 225 | M- | Summary |

## 5. What the field shows, taken together
1. **Every working tool is the same core:** a deterministic parse into symbols and edges, kept current by content hash, queried through a few narrow verbs with **bounded output**. The model-built parts (concepts from docs, semantic-similarity edges, community labels) are optional extras. [E-M across tools; I]
2. **The gain is cost on structural questions, not capability.** About 10x fewer tokens and half the tool calls on "who calls, what depends on, where is" questions. Grep and reading still win where full source or exhaustive search is needed, and on small repositories. [E L-M]
3. **Adoption is the weak point.** Agents skip optional graph tools (used 42% of the time in one study). graphify answers with hooks that nudge or deny. TurboGoost's equivalent would be for the **harness**, not the agent, to make the first query when it builds the brief. [E L; I]
4. **Names are the join key.** Every query verb takes a name (a symbol, file or concept). graphify refuses ambiguous names. Grep hits only on names. So a code map amplifies good naming and cannot rescue bad naming. [I, from the mechanisms; see file 02 for naming evidence]
5. **Static graphs miss dynamic structure** (reflection, dependency injection, macros, runtime wiring). Any map needs a stated blind spot and a fallback to reading. [E-M]
6. **Provenance on edges is now standard practice** (EXTRACTED, INFERRED, AMBIGUOUS). This matches the agreed rule that inferred links belong only in the on-demand tier [A §9 P8].

## 6. Read depth for this file
- **In full:** graphify's PyPI long description (the current README, 0.9.129), `BENCHMARKS.md` and `docs/how-it-works.md` (v8 branch), and an older v1 README.
- **In summary, through a summarising fetch tool:** the InfoQ news item, the codebase-memory-mcp paper, a critical blog review of it, and a blog summary of code-review-graph.
- **By grep only:** Serena's README.
- **Not read:** GitNexus, the Kinnett review, the Reddit thread, the LinkedIn posts.
