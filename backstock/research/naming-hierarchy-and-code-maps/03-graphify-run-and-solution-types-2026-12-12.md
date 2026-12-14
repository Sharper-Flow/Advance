# graphify run on Concord, project health, and other kinds of code-map solution

**Date:** 2026-12-12. **Status:** external evidence plus our own small measurements. Not an agreement, and nothing here selects a product or technology.
**Labels:** **[E-H/M/L]** external evidence and its strength; **[X]** measured by us in this round (one repository, one run, no agent in the loop); **[I]** my inference; **[A]** agreed in `core/agreements/principles-and-decisions.md`.
**Why this exists:** Jon, 2026-12-12: "further investigate graphiphy and maaking our own solution vs other types of solutions". It closes gaps left by [01-graphify-and-comparable-tools.md](01-graphify-and-comparable-tools.md): project health not verified, GitNexus not read, lgrep not read, nothing run. It does not repeat file 01.

## 1. graphify project health (verified this round)
| Fact | Value | Source |
|---|---|---|
| Commits | 3,143, from 2026-05-04 to 2026-12-09 | git history, read by clone [E-H] |
| Authors | 468 distinct names; the founder's two identities hold 1,085 commits (about 35%) | git history [E-H] |
| Releases | 295 on PyPI: 89 in April, 54 in May, then 20 to 28 a month | PyPI JSON [E-H] |
| Graph schema version | 66 at 0.9.129 | release commit message [E-H] |
| Code size | about 122,000 lines of Python in the package, about 199,000 in tests. The largest files are `extract.py` (15.6K lines) and `extractors/engine.py` (16.1K) | clone [E-H] |
| Core dependencies | networkx, numpy, rapidfuzz, pyyaml, tree-sitter 0.25 with about 27 pinned grammars. Everything else (MCP, Neo4j, model clients, video) is optional | PyPI metadata [E-H] |
| Stars, forks | 159.3K stars, 15.4K forks, 897 open issues, about 1,000 open pull requests | GitHub page, stored copy dated 2026-12-10 [E-M] |
| License | Apache-2.0 and MIT files both present | clone [E-H] |

**Reading [I]:** very active and widely used, with a real contributor base rather than one author. Two risks follow from the same facts. First, the on-disk format has changed 66 times, so anything that reads `graph.json` directly inherits that churn; calling only the CLI or MCP verbs, at a pinned version, avoids most of it. Second, about 1,000 open pull requests against 897 issues suggests review bandwidth is the bottleneck, so a fix TurboGoost needs may wait.

## 2. graphify run on Concord [X]
Concord at commit of 2026-12-11 (`Sharper-Flow/concord`): 1,311 files, of which 781 Go, 114 Python and 53 TypeScript. graphify 0.9.129, code-only (`graphify update .`), no model and no API key. Each CLI call loads the graph from disk; the MCP server would keep it warm, which I did not measure.

| Step | Result |
|---|---|
| Cold build | 13.6 s, 0 tokens. 13,153 nodes, 124,476 edges (92% extracted, 8% inferred, average inferred confidence 0.85), 456 communities. `graph.json` is 44 MB |
| Rebuild after a one-line edit | 12.1 s. Extraction is cached, but the whole graph and clustering are rebuilt. Not milliseconds |
| Coverage gaps | 27 code files gave no symbols, including `adapter/opencode/index.ts` and several TypeScript tests |
| `def newFailure` | Exact `file:line` and signature, about 60 bytes, 0.45 s |
| Ambiguous name (`Open`, 4 definitions) | `def` lists all four; `callers Open` refuses and lists the candidates. Unknown name exits 4. Works as documented |
| `callers newFailure` (a hub with 822 call sites) | **822 lines, 116 KB (about 29K tokens, est.)**. The terse verbs have no output cap. `rg -c` gives the same answer as 77 files in 3 KB |
| `affected newFailure` (depth 2) | **1,134 lines, 98 KB (about 24K tokens, est.)**, uncapped, 1.1 s |
| `query "how does backup restore verify the schema version"` | Capped at the 2,000-token budget with a clear truncation notice (63 of 759 nodes). Keyword seeding pulled unrelated nodes (`version()` in a TypeScript test, `.verify()` in a Python eval script), though `backup.go` nodes dominated |
| Call resolution, `callers VerifyBackup` and `callers RestoreBackup` | The graph missed real call sites (for example `atomic_operation_test.go:74` and `:86`, `catalog_retirement_oracle_test.go:59`). graphify's own output appends an rg cross-check that lists them as "graph-miss" |
| `importers internal/store/errors.go` | 207 files: everything that imports Go package `store`. For Go, file-level import questions get package-level answers |
| Community labels without a model | Hub symbol names (`context.Context`, `Open`, `testing.T`, `json`), not area names |

**Reading [I]:**
1. The narrow lookups (`def`, `outline`, ambiguity refusal) behave as claimed and are cheap.
2. The "tens of tokens" claim holds only for narrow symbols. On a hub symbol the uncapped verbs return more than a grep count would. A wrapper must cap them; graphify does not by default.
3. graphify does not trust its own call graph for exhaustive callers; it backs it with grep. That matches codebase-memory-mcp's finding that grep wins on exhaustive call sites (file 01, section 4).
4. A 12 s rebuild fits the agreed "main map rebuilt by the integration queue after each merge" [proposal 4.2], but not the "branch overlay re-parsed at query time" idea, unless the overlay is done outside graphify.
5. Automatic communities do not express authored grouping. For a design where "naming schemas, grouping, and hierarchy is EVERYTHING" [Jon, principles §13], the authored folder tree and index lines remain the grouping; graphify's communities would add little.

## 3. A thin indexer of our own: a 54-line prototype [X]
To see what "build our own" costs at the bottom end, I wrote a throwaway prototype ([experiments/thinmap-prototype.py](experiments/thinmap-prototype.py)): tree-sitter Go grammar, SQLite, content-hash skip, three verbs (`where`, `uses`, `outline`) with a 20-line cap and a count. Go only; call edges are matched by name, not resolved.

| Measure | Prototype | graphify (same repo) |
|---|---|---|
| Cold build (781 Go files) | 2.2 s | 13.6 s (all 1,251 code files, plus clustering) |
| Rebuild after one edit | 0.02 s | 12.1 s |
| Query latency | about 45 ms | about 450 ms (CLI, cold load) |
| `uses newFailure` | 896 bytes: "817 call sites in 76 files", top 20 files with counts, cursor for more | 116 KB uncapped |
| `uses VerifyBackup`, file recall against rg | 24 of 24 files | All files, but some call sites only via its rg cross-check |
| `where Open` | Lists 4 and says "ambiguous" | Refuses with candidates |
| Index size | 6 MB SQLite | 44 MB JSON |

**What it does not do:** resolve which `Open` a call means, cover other languages, build import, inheritance or test edges, or compute `affected`. Those are exactly the parts that make up most of graphify's 122K lines.
**Reading [I]:** paths, symbols, outlines, name-level uses and capped output (M0, M1 and a name-level M2) are cheap to own: a few hundred lines across a handful of languages. Resolved cross-file edges across many languages are the expensive part to build and maintain. That splits "build or adopt" into two different questions.

## 3a. Language server as ground truth (added 2026-12-12, second pass) [X]
gopls v0.18.1 run from the command line on the same Concord checkout (each call starts gopls cold; inside omp the `lsp` tool keeps servers warm through a shared mux, which I did not measure).

| Question | gopls (exact) | Prototype (name-level) | rg (text) | graphify |
|---|---|---|---|---|
| References to `VerifyBackup` | 34 in 24 files | 34 in 24 files | 24 files | Missed some; recovered by its rg cross-check |
| References to `newFailure` | 817 | 817 | 822 lines | 822 lines (uncapped) |
| References to `store.Open` (four functions share the name) | 134 | 313 (overcounts 2.3x) | 367 lines | Refuses as ambiguous |
| Latency | 10.4 s first call, 1.1 s second (CLI, cold process) | about 45 ms | about 10 ms | about 450 ms |

**Reading [I]:** where a name is unique, name-level edges gave exactly the compiler's answer on these three cases; where it is not, the language server is the only one of the four that answers correctly rather than refusing or overcounting. This is three symbols in one Go repository, not a sample.

## 4. GitNexus (read this round)
Source: the repository README, `eval/README.md` and `eval/workflow_bench/measurement-2026-10-24.md`, read in full by clone.
- **What:** a TypeScript CLI and MCP server (`npx gitnexus analyze`) that indexes symbols, calls, dependencies and "execution flows" into an embedded graph store (LadybugDB, with full-text and vector extensions). Tools: `query`, `context` (callers and dependencies), `impact` (blast radius), `trace`, `detect_changes` (impact of a git diff), `rename`. A web graph explorer. 18 languages with registered providers, with per-language coverage inventories. [E-H]
- **Side effects by default:** `analyze` installs agent skills, registers Claude Code hooks and writes `AGENTS.md` and `CLAUDE.md`; `--index-only` avoids that. [E-H]
- **License: PolyForm Noncommercial 1.0.0.** Commercial use needs a licence from the vendor (Akon Labs). [E-H]
- **Health:** 2,665 commits since 2026-01-03, 324 authors; 48.0K stars, 234 open issues, 58 open pull requests (stored page copy, 2026-10-21). [E-H for git, E-M for the page]
- **Its own agent evaluation (2026-10-24), the most candid first-party number in this field:** four tasks, three repetitions per arm, one model. Accuracy unchanged (12 of 12 in every arm). **Cost rose 21.6% and 45.7%** with GitNexus over MCP; agent time fell 3.6% to 5.1%. The authors state the MCP arm could read compiled code with later fixes, so it cannot isolate the tool's effect, and that it does not show a gain. A separate tool-accuracy corpus passes 32 of 32. [E-M for honesty, E-L for strength: n = 4]
- A community plugin for pi exists (`pi-gitnexus`). [E-M, first-party README]

## 5. lgrep (Jon's tool, read this round)
Source: `Sharper-Flow/lgrep` README, read in full by clone (last commit 2026-11-29). Anonymous read worked; it is public.
- **What:** an MCP server with two engines. **Semantic:** AST-aware chunks embedded with Voyage Code 4 (an external API), stored in LanceDB, hybrid vector plus full-text search merged by reciprocal rank fusion, with a staleness check before each search. **Symbol:** tree-sitter for 165+ languages into a compact JSON index per repository, fully local. [E-H]
- **Tools:** `search_semantic`, `get_file_tree`, `get_file_outline`, `get_repo_outline`, `search_symbols` (case-insensitive substring), `search_text` (reports truncation honestly), `search_references` (bounded candidate usages, "not compiler-exhaustive"), `get_symbols` (source by deterministic id `file:kind:name`), plus index jobs and maintenance. Limits and truncation reasons on every search. [E-H]
- **Engineering record:** a shared daemon for many sessions, with measured fixes in its README (cold symbol build 81.6 s to 15.1 s on 500 files; idle memory held at about 700 to 800 MiB; semantic cache 9.3 GiB to 1.7 GiB). [E-H as first-party measurements]
- **How it relates to graphify [I]:** they overlap on the symbol layer (outline, symbol lookup, candidate references). lgrep adds **search by meaning** when the agent does not know a name, which graphify does not do for code (its `query` is keyword-seeded traversal). graphify adds **structural edges** (calls, imports, inheritance, tests), `affected`, `path` and communities, which lgrep does not have. lgrep's semantic engine sends query text and code chunks to an external API; its symbol engine does not.

## 6. Other kinds of solution, by mechanism
| Kind | Example | Strong at | Weak at | Evidence |
|---|---|---|---|---|
| Plain grep plus naming, no index | rg, find, folder index lines | Exhaustive search, full source, small repos; zero build or staleness cost | Cost on "who calls, what depends" in large repos; useless if names are poor | codebase-memory-mcp: grep agent higher quality (0.92 vs 0.83), about 10x more tokens [E L-M, file 01] |
| Ranked repo map | Aider | A budgeted orientation summary | Not a query surface | Agent Retrieval Bench yield 0.379 vs BM25 0.205 [E M-, file 01] |
| Language-server bridge | Serena (MIT, 44 tool classes, 34 default) | Compiler-grade definitions and references; symbol-level edits | One server per language, slow first traversal, no persisted graph or blast radius; its output cap is 150,000 characters by default, not a token budget | **No measured results** found by a third-party analysis [E-M for the absence] |
| Parsed graph, CLI or MCP | graphify, GitNexus, codebase-memory-mcp, code-review-graph | `affected`, path, structural questions at low cost | Resolution gaps (dynamic code, Go package granularity), rebuild cost, adoption, churn | First-party only; GitNexus's own run showed higher cost and no accuracy gain [E-L] |
| Semantic or embedding search | lgrep semantic engine, many others | Finding code when the name is unknown | Ranking noise; external API or local model cost; index upkeep | Embeddings fused with a repo map beat either alone (file 01) [E M-] |
| Classic symbol index | ctags, SCIP, LSIF, Kythe | Mature, fast, deterministic definitions and references | Mostly no agent-facing verbs; SCIP needs per-language indexers | No agent study found; a 2026 research sweep (model-written, vendor-weighted) reached the same conclusion [E-L] |

## 7. Independent evidence, checked again
A fresh search found no controlled, independent comparison of these kinds for coding agents. The one quantitative result every survey cites is still the codebase-memory-mcp paper. Blog comparisons in search results are mostly written by vendors of competing tools and were not relied on. [E-L]

## 8. Read depth
- **In full, by clone:** graphify repository metadata and history; GitNexus README and eval documents; lgrep README.
- **Run:** graphify 0.9.129 and the prototype, on Concord, by me. One repository, no agent, no repetition.
- **Through a summarising fetch tool:** GitHub pages for star counts (stored copies), a third-party Serena analysis, a 2026 research sweep.
- **Not read:** GitNexus source code, Serena source, any lgrep source beyond the README.
