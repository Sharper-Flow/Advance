# The code map on omp: what omp already supplies, how each option attaches, and what it costs

**Date:** 2026-12-12. **Status:** proposal, not an agreement. No technology is selected; omp stays a working assumption, not a commitment [A §11]. A lean is given; it is not a decision.
**Labels:** **[A]** agreed; **[P]** proposal; **[E]** external evidence; **[X]** our measurement; **[DOCS]** stated in omp's documentation; **[I]** inference.
**Asked for by Jon, 2026-12-12:** "Make sure we have graphiphy or another similar tech or better figured out for that purpose. make sure we are thinking about optimizations and our research."
**Builds on:** [code-map-build-wrap-or-adopt-2026-12-12.md](code-map-build-wrap-or-adopt-2026-12-12.md) (options O1 to O7), [naming-placement-and-code-map-2026-12-11.md](naming-placement-and-code-map-2026-12-11.md) §4 (layers M0 to M5, eight verbs), [../synthesis/needs-inventory.md](../synthesis/needs-inventory.md) §5 and §6. **Evidence:** [omp capability inventory](../../backstock/research/omp-capability-inventory/01-omp-capability-inventory.md) (omp 19.5.1), [code-map research file 03](../../backstock/research/naming-hierarchy-and-code-maps/03-graphify-run-and-solution-types-2026-12-12.md) (now with a language-server pass), [semantic-graph-retrieval](../../backstock/research/semantic-graph-retrieval/semantic-organization-and-graph-retrieval.md), [omp floor measurement](../../backstock/research/base-harness-field-comparison/05-omp-restricted-tool-set-measurement.md). The omp configuration question as a whole is with the thread "Inventory what omp.sh already provides"; this file covers only the code map.

## 1. Bottom line
1. **omp already ships most of a code map, but not the map itself** [DOCS]. It has compiler-grade navigation (`lsp`: about 55 servers, definition, references, implementation, symbols), structural search (`ast_grep`, off by default), fast grep and glob, file outlines on `read`, and paid search by meaning (`find`, through a judge model). It has **no repository map, code graph or blast-radius query** [SILENT, inventory §13].
2. **What is missing is the TurboGoost-specific part, and no product supplies it:** M0 scent (folder and file index lines, glossary), M3 governance edges (rule governs path, check verifies clause), `affected` as one capped answer, harness-first pointers in the brief, one map per visibility class, and a freshness stamp. [I]
3. **New measurement:** on Concord, a language server (gopls) and our 54-line name-level prototype gave **identical** reference counts where names are unique (817 of 817; 34 in 24 files). Where four functions share a name, gopls was exact (134), name-level overcounted (313), and graphify refused the name. graphify's call graph missed real call sites. [X, three symbols, one repository]
4. **So on omp the picture shifts from the earlier lean.** Exact resolution, the expensive part, is already present through omp's `lsp` tool. graphify's main remaining contribution would be resolved `affected` and import edges across many languages. [I]

## 2. What omp supplies toward each map layer [DOCS unless marked]
| Layer or verb | omp today | Gap |
|---|---|---|
| M0 paths and scent | `glob`; `read` on a folder (2 levels, 12 entries each) | No index lines or glossary; that is a naming convention plus a small file, ours [P] |
| M1 symbols, outline | `read` gives a structural summary for code files of 100+ lines; `lsp symbols` (file or workspace, truncated to a fixed limit) | Fine as is. Summary token cost not measured |
| `where` | `lsp definition`, `lsp symbols "*"` | Needs a file and line or a workspace query; no name-only lookup with ambiguity refusal |
| `uses` | `lsp references` (exact; first N with context, the rest as locations) | A total cap is not stated; 817 references would be returned whole [I] |
| M2 imports, inherits | `lsp implementation`, `type_definition` | No import graph, no reverse closure |
| `affected` | None | Ours or a graph tool |
| `path a b` | None | Ours or a graph tool; rarely needed [I] |
| `find <words>` | `grep`; `find` = semantic search through a judge model, with per-call cost reported | `find` spends model tokens per query; on only if a native judge is configured |
| M3 governance edges, `rules <path>` | None. Rules and TTSR scope by path, which is a related mechanism | Ours: from record fields [P, naming proposal §4.1] |
| M4 co-change from git | None | Ours, optional |
| Freshness | `lsp` reconciles open files from disk before each request | Our map needs its own commit stamp |

## 3. How each candidate would attach to omp
omp gives four attachment routes [DOCS]: a **custom tool or extension** (in-process TypeScript, can be `loadMode: discoverable` so it is mounted as a bash command with a one-line listing instead of a full schema); an **MCP server** (descriptions shown by first line until looked up); a **plain CLI** the agent runs through `bash`; and **harness code** that calls the map itself in the `before_agent_start` or `context` events and injects pointers. Output can be trimmed by the `tool_result` event; reads and greps can be steered by `tool_call` or `toolInterceptor`.

| Candidate | Route on omp | Always-loaded cost | Per-query cost | Notes |
|---|---|---|---|---|
| **A. omp built-ins only** (`lsp`, `grep`, `read` summaries) | Already there | Nothing added; `lsp` is already discoverable | Low on unique names; LSP reference lists uncapped unless a `tool_result` hook trims them | Language servers must be installed per language; cold start about 10 s on Concord [X], warm reuse through omp's mux |
| **B. Thin core of our own** (M0, M3, name-level M2, `affected`, caps) | One discoverable custom tool or CLI (`map where/uses/affected/rules/area ...`), and harness-first injection | About one line in the tool listing [DOCS on mounting; size not measured] | Under 1 KB capped answers, about 45 ms [X] | Delegates exactness to `lsp` when a name is ambiguous. Needs a parser per language we use |
| **C. graphify** | Its CLI through `bash`, or its MCP server; plus its omp guard extension (a 190-line extension that steers `read`, `grep` and `glob` toward a graph query, fails open, 2 s timeout) [E-H, source read] | MCP: one line per tool until looked up. CLI: none | `def` is tiny; `callers` and `affected` uncapped (about 24K to 29K tokens on a hub) [X] | Its guard nudges the agent; harness-first would make it unnecessary. 12 s rebuild per change [X] |
| **D. lgrep** | MCP server (14 to 19 tools) | Up to 19 tool lines | Bounded results with truncation reasons [E-H] | Adds search by meaning from an index; overlaps `lsp` on symbols. Semantic engine sends code chunks to an external API; a daemon at about 700 to 800 MiB idle |
| **E. Serena** | MCP server (34 tools on by default) | 34 tool lines | Output cap 150,000 characters by default | Largely duplicates omp's `lsp` [I] |
| **F. GitNexus** | MCP or CLI | Several tools | Not measured | Its own test: cost up 22% to 46%, no accuracy gain [E-L]; licence bars commercial use; `analyze` writes hooks and context files by default |
| **G. omp `find`** (search by meaning) | Built in when a native judge is configured | One top-level tool | Model tokens per query, reported in its footer | No index to maintain; cost lands on every search instead [DOCS] |

## 4. Judged by cost of correct context [I, from project research]
- **The harness should make the first query, not the agent.** Agents used an optional graph tool 42% of the time in the one study we have [E-L, semantic-graph-retrieval]. On omp, harness code in `before_agent_start` can run `affected` and `uses` on the declared working set and put pointers in the brief. That turns the map from an optional tool into delivered context, and makes graphify's guard and Serena's steering unnecessary. This is the largest single lever.
- **Tool listing cost is per request, forever.** The default omp floor is about 7.9K tokens for prompt plus 11 tools, about 1.9K with four tools and a replaced prompt [X, earlier measurement]. Each MCP server adds tool lines to every request. The needs inventory proposes at most two optional agent actions, lookup and emit [P, needs 5.13]. One discoverable `map` command fits that; a 19-tool or 34-tool server does not.
- **Caps matter more than the engine.** The worst case measured this round was an uncapped answer (29K tokens) from a good engine. Whatever backs the verbs, a cap with a count and a cursor ("817 call sites in 76 files, top 20 files") is what keeps the cost of correct context low. [X]
- **Wrong pointers cost more than missing ones** where they look authoritative [E M, naming research: misleading names do more harm than none]. Name-level answers must therefore say "name-level" and refuse ambiguity, and hand over to `lsp` for exactness, rather than overcount silently.
- **Upkeep is a token cost too.** A map that must be rebuilt by a model costs tokens per change; everything above builds with no model. graphify's 12 s rebuild and lgrep's background indexing cost time, not tokens.

## 5. Options for the code map on omp [P]
| Option | Composition | For | Against |
|---|---|---|---|
| **P1. Built-ins plus conventions** | omp `lsp`, `grep`, `read`; naming conventions and index lines; a `tool_result` cap on long LSP answers | Nothing to build or maintain; exact | No `affected`, no governance edges, no harness-first pointers; per-language servers to install |
| **P2. Thin core plus omp `lsp` for exactness** | Our discoverable `map` command for M0, M3, name-level uses and `affected`, with caps; ambiguity hands over to `lsp`; harness-first injection | Smallest always-loaded cost; uses what omp ships; fast; keeps grouping authored | We maintain a few hundred lines and a parser per language; `affected` is name-level |
| **P3. P2 with graphify as the resolved-edge backend** | P2, but `affected` and imports come from graphify, pinned, called by the core | Resolved `affected` across about 40 languages | graphify's churn, 12 s rebuild, missed edges; another runtime (Python) beside omp (Bun) |
| **P4. P2 with lgrep for search by meaning** | P2 plus lgrep's semantic engine (or omp's `find`) for "I don't know the name" | Covers the one question names cannot answer | External embedding API or per-query judge tokens; only worth it if a measured miss shows names are not enough [P, needs 6.5, D-106] |
| **P5. graphify or GitNexus as the map** | Adopt as is, through MCP or CLI | Least to write | Uncapped verbs, no governance edges, adoption problem, steering by hooks instead of harness-first; GitNexus licence |

## 6. Lean (not a decision) [I]
**P2.** On omp, the language server is already the "better" tech for exact answers, and it costs nothing to add. What TurboGoost needs on top is small and specific to it: index lines and glossary, governance edges, a capped `affected`, and the harness making the first query. graphify stays the leading candidate if resolved `affected` across many languages turns out to matter (P3); lgrep or omp `find` only if search by meaning earns its place (P4).
This lean changes if: Jon's repositories are many-language with servers that are hard to install; name-level `affected` proves noisy; or Jon prefers adopting a maintained tool to owning a few hundred lines.

## 7. Optimizations worth carrying regardless of option [P]
1. Harness-first pointers in the brief, capped (naming proposal §4.4).
2. One discoverable `map` command instead of an MCP server of many tools.
3. A `tool_result` hook that caps any long navigation answer (LSP references, grep) to a count plus top files plus a cursor.
4. Turn on `lsp` read-only in builder sessions (omp has an `lspReadOnly` session option [DOCS, docs/tools/lsp.md]); rename and code actions only where the task allows.
5. Keep `ast_grep` off and `find` off unless measured useful: both add tool lines; `find` adds model tokens per query.
6. Build the map with no model; rebuild on merge from the integration queue; stamp each answer with the commit.
7. Builders' map never indexes the hidden store [A, D-86].

## 8. Still unsettled
- **Measured, not yet:** the token size of omp's `read` summaries and of a discoverable tool's listing line; warm `lsp` latency inside omp; whether a `tool_result` cap on `lsp` holds for subagents (hooks re-bind in children [DOCS]).
- **Questions for Jon, restated from the earlier file (still unanswered):**
  - **C-1.** Do you want search by meaning when the agent does not know a name, or are names plus the map enough? (Decides P4.)
    *Note 2026-12-12:* Jon has since said outside providers are fine, naming Voyage AI embeddings (cmsg_01NLY134FkEfRrBkaroxA9bg2oqqbUgtFF9Qauhbi6Ztv2, principles §13). That removes the "code leaves the machine" objection to P4 and lgrep's Voyage engine; per-query cost, index upkeep and the daemon's memory remain, and C-1 itself is still open.
  - **C-2.** May the code map stay name-level by default and hand ambiguous names to the language server, or must every answer be compiler-exact? (Decides P2 against P3.)
  - **C-3.** Is depending on a fast-moving external tool acceptable if pinned behind our verbs, or do you prefer owning the map? (Decides P3 and P5.)
  - **C-4.** May the model-free measurement (30 questions on Concord and one other repository, gopls as ground truth, no agent) run despite "no pilot yet"?
