# Code map: wrap graphify, build our own, or another kind of solution

**Date:** 2026-12-12. **Status:** proposal, not an agreement. No technology is selected. A lean is given at the end because Jon asked for a comparison; it is not a decision.
**Labels:** **[A]** agreed; **[P]** this proposal; **[E]** external evidence; **[X]** our own measurement; **[I]** inference.
**Builds on:** [naming-placement-and-code-map-2026-12-11.md](naming-placement-and-code-map-2026-12-11.md) section 4 (layers M0 to M5, eight verbs, harness-first, one map per visibility class) and 4.7. **Evidence:** [backstock/research/naming-hierarchy-and-code-maps/03-graphify-run-and-solution-types-2026-12-12.md](../../backstock/research/naming-hierarchy-and-code-maps/03-graphify-run-and-solution-types-2026-12-12.md).
**Jon's words that bound this:** "naming schemas, grouping, and hierarchy is EVERYTHING. Only what we don't want most agents to see should be abstracted and separate from the codebase itself. We need something like graphify for agents to use." "Simple and fast is best." [A §13]

## 1. What this round changed
1. **The map is two problems, not one [X, I].** Paths, labels, glossary, symbols, outlines and name-level uses (M0, M1, name-level M2) took a 54-line prototype: 2.2 s cold, 0.02 s per changed file, 45 ms per query, capped output. **Resolved** cross-file edges across many languages (which `Open` this call means, imports, inheritance, tests, `affected`) are most of graphify's 122K lines. Owning the first is cheap; owning the second is not.
2. **graphify works as documented on narrow lookups, but not "as is" for TurboGoost [X].** On Concord: uncapped `callers` and `affected` (about 29K and 24K tokens for one hub function), call sites missed by the graph and recovered only by its own grep cross-check, Go imports answered at package level, a 12 s rebuild after any edit, and community labels that are hub names, not areas.
3. **Health is strong, churn is real [E-H].** 3,143 commits, 468 authors, 159K stars; also 295 releases, graph schema version 66, and about 1,000 open pull requests.
4. **GitNexus's own evaluation showed higher cost and no accuracy gain [E-L, n = 4],** and it is PolyForm Noncommercial.
5. **lgrep already is a home for M1 plus search by meaning [E-H].** It has no structural edges or blast radius.
6. **There is still no independent, controlled evidence** that any graph tool lowers the cost of correct context for a coding agent. [E-L]

## 2. Testing the earlier inference
The earlier inference was: graphify probably needs no modification; the gaps can be filled around it; the real choice is wrapping graphify against a thin indexer of our own; churn is a dependency risk.

| Part | Holds? | Why |
|---|---|---|
| No change to graphify's code needed | **Mostly yes** | Every gap found can be handled outside it |
| Gaps can be filled around it | **Yes, with more wrapping than assumed** | Besides governance edges, labels, glossary and visibility classes, a wrapper must also cap `callers` and `affected`, map Go package answers to files, treat graph call lists as incomplete (keep the grep cross-check), and do branch overlays itself because a rebuild takes 12 s |
| Hidden tests kept out | **Yes** | The hidden store already sits outside the repository [A, D-86]; `.graphifyignore` adds a second guard |
| Wrap against build is the real choice | **Refined** | It is really: who owns the cheap layers (M0, M1, M3), and who supplies resolved M2. These can be answered separately |
| Churn is a risk | **Yes, and it is manageable** | Pin a version, call only CLI or MCP verbs, never read `graph.json` |

## 3. The options [P]
"Cost of correct context" here means the tokens an agent spends before it holds the right pointers, plus what wrong or missing pointers cost later.

| Option | What it is | Cost of correct context | Build and upkeep | Main risks |
|---|---|---|---|---|
| **O1. Grep plus naming, no index** | M0 only: folder and file index lines, glossary, conventions; agents use rg | Good on small and well-named areas; grows with repo size on structural questions | Near zero | Relies wholly on naming discipline; no blast radius for the harness brief |
| **O2. Wrap graphify** | graphify, pinned, behind our verbs; we add M0 and M3 alongside | Good on narrow lookups and `affected` once capped; noisy on hub symbols if uncapped | Low code, ongoing pin and upgrade work | Churn, 12 s rebuild, resolution gaps, 44 MB graph, review bottleneck upstream |
| **O3. Thin indexer of our own** | M0, M1, name-level M2 and M3 in one small index; verbs and caps ours | Good where names are unique (which the naming convention aims for); ambiguous names refused, not guessed | Low for a few languages; grows with each language and with any wish for resolution | Name-level edges overcount on common names; no compiler-grade answers |
| **O4. Hybrid: thin core plus a pluggable resolver** | O3 owns M0, M1, M3, verbs and caps; resolved M2 comes, only when asked, from a backend (graphify, a language server, or none) | As O3 by default; better on ambiguous or cross-language questions when the backend is on | O3 plus one adapter per backend | Two sources to keep consistent; adapter churn |
| **O5. Language-server bridge** | `where` and `uses` from gopls, pyright and similar, Serena-style | Exact definitions and references | One server per language; slow first start | No persisted graph, no `affected` beyond references; no measured agent results |
| **O6. Extend lgrep** | Jon's tool gains structural edges, `affected` and M3 | Adds search by meaning to O3 or O4 | Reuses a tested daemon; it is a heavier runtime (LanceDB, about 700 to 800 MiB idle) | Its semantic engine sends code chunks to an external API; daemon complexity against "simple and fast" |
| **O7. Adopt another graph product** | GitNexus, codebase-memory-mcp, code-review-graph | Similar to O2 | Similar to O2 | GitNexus licence; same lack of independent evidence |

In every option, the parts specific to TurboGoost stay ours: the verbs and caps, harness-first queries when the brief is built, governance edges (rule governs path, check verifies clause), one map per visibility class, and the freshness stamp. None of the products provides them. [I]

## 4. What decides between them [I]
1. **How unique names are in practice.** If the naming convention keeps most names unique within an area, name-level edges (O3) answer most questions correctly, and resolution (O2, O4, O5) buys little. Concord's `newFailure` and `VerifyBackup` were unique and gave the same files as grep; `Open` was not.
2. **Which languages the repositories use.** One or two languages make O3 and O5 cheap. Many languages favour a resolver someone else maintains.
3. **Whether `affected` must be exact.** For the brief, pointers that are slightly too many are cheap; for merge-conflict prediction, missed edges are worse than extra ones.
4. **Whether Jon wants search by meaning at all.** If yes, lgrep already has it and O6 or O4 with lgrep becomes natural.

## 5. Lean (not a decision) [I]
**O4: a thin core of our own, with resolution pluggable and off by default.** Reasons: it keeps grouping and naming, which Jon calls everything, in authored files rather than inferred communities; it is the simplest thing that answers the eight verbs with capped output; it measured fast; and it defers the expensive, churning part until a measured miss justifies it. graphify pinned behind the adapter is the first candidate resolver, given its health and coverage; a language server is the alternative for exactness. lgrep is a candidate home for the thin core if Jon wants search by meaning, at the cost of a heavier runtime.

This lean would change if: a measurement showed name-level edges miss often on his repositories; the repositories turned out to be many-language; or Jon prefers adopting a maintained tool over owning a few hundred lines.

## 6. What would settle it cheaply [P]
D-18 says no pilot yet, so this is described, not scheduled. A model-free measurement on Concord and one other repository of Jon's: 30 questions across the eight verbs; arms grep only, the thin core, graphify wrapped and capped, lgrep symbol engine; ground truth from a language server and rg; scored by recall, pointer precision, output tokens and latency. No agent and no model cost. It answers decision factors 1 to 3 directly.

## 7. Questions for Jon
- **C-1.** Do you want search by meaning (when the agent does not know a name), or are names plus the map enough? This decides whether lgrep's semantic engine is in scope.
- **C-2.** Should the code map stay deliberately name-level, leaning on the naming convention, or must call answers be compiler-exact?
- **C-3.** Is depending on a fast-moving external tool acceptable if it is pinned and behind our verbs, or do you prefer owning the map outright?
- **C-4.** May the model-free measurement in section 6 run on Concord and one other repository, despite "no pilot yet"? It needs no agent.
