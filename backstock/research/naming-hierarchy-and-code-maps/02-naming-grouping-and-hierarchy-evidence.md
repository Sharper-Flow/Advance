# Naming, grouping and hierarchy for agent navigation: what the evidence says

**Date:** 2026-12-11. **Status:** external evidence, not an agreement.
**Labels:** **[E-H/M/L]** external evidence and its strength; **[I]** my inference; **[A]** agreed.
**Why this exists:** Jon, 2026-12-11: "naming schemas, grouping, and hierarchy is EVERYTHING."

## 1. Findings, strongest first
| # | Finding | Source | Strength |
|---|---|---|---|
| F1 | **Names carry much of what models understand about code, and misleading names are worse than no names.** With semantics-preserving renames, class-level summarization accuracy fell by 11 to 29 points (for example GPT-4o, from 87.3 to 58.7), and execution prediction also fell. Short competitive-programming code with no meaningful names barely changed | "When Names Disappear" (arXiv 2510.03178): four models, ClassEval and LiveCodeBench | M |
| F2 | Under "confusing" names (names taken from unrelated code), code completion pass@1 fell 17 to 34% for every model, code search MRR fell up to 60% (CodeBERT), and a two-way document-matching choice fell to near chance (92.8% to 52.4%). **Anonymous names usually hurt less than misleading ones.** Prompting and fine-tuning narrowed the gap but did not close it | Face/Off (Shen et al., arXiv 2609.26388) | M |
| F3 | **Prose overviews do not shorten the path to the right file.** Repository context files raised cost by up to 19 to 23% and steps by about 3. Model-written files slightly *lowered* success (by 0.5 to 2%). Developer-written files raised it by about 4%, except with Claude Code. "Not effective as repository overviews": agents needed about as many steps to reach relevant files. The authors recommend "only minimal requirements", such as specific tooling | Gloaguen et al., ETH Zurich (arXiv 2602.11988): 4 agents, 138 + 300 tasks | M |
| F4 | A root AGENTS.md cut median wall time by 28.6% and output tokens by 16.6%. **Median input tokens did not change.** Correctness was not measured | Lulla et al. (arXiv 2601.20404): 10 repositories, 124 small PRs, one agent | M- |
| F5 | **Cleaner, modular code mostly saves reading, not correctness:** input tokens fell 7.1% and file revisits 33.8%. On multi-module tasks, input fell 10.7% and revisits **50.8%** | Code Cleanliness (arXiv 2605.20049): 6 matched pairs, 660 trials | M- (earlier round) |
| F6 | **One flat routing level beats deeper ones.** One-line summaries plus a keyword tool cut cost by 30 to 58% at equal quality on a 709-page wiki. A second routing level never beat a flat one and sometimes collapsed | Progressive disclosure (arXiv 2607.04576, 2607.17598) | M- / L-M (earlier round) |
| F7 | **A short summary per file is strong scent.** Per-file documentation lifted file localization from 180 to 309 of 517 on SWE-bench Multimodal, against path-based selection | RepoRepair (arXiv 2603.01048) | M- |
| F8 | **An index stops guessed paths.** Dead URL guesses fell from 2.2 to 0.1 per task when an llms.txt-style index was present | llms.txt study (earlier round) | L-M |
| F9 | **Identifier-bearing queries favour lexical search.** "Generate likely identifiers, then grep" matched or beat dense embeddings on 10 Python repositories. So when names are predictable, grep is enough | Embeddings vs Grep (arXiv 2611.20455) | M (earlier round) |
| F10 | **Localization gets harder as structural distance grows** (hop distance between the code an issue mentions and the code that is patched) | LocAgent (ACL 2025) | M- (earlier round) |
| F11 | Practitioners recommend organizing by feature (vertical slices) rather than by layer, keeping tests next to their code, and avoiding catch-all modules, so an agent can stay inside one narrow directory. **No measurements given** | dev.to and blog posts | L (opinion) |

## 2. What this means for conventions [I, built on the findings above]
- **Names are the retrieval key for every method.** Grep matches names. A code map resolves names to nodes (graphify refuses ambiguous names). The model reasons from names (F1, F2). Good names make the cheap tool (grep) sufficient (F9). Bad names are worse than none (F2). This is the strongest evidence-backed reading of Jon's "naming is everything".
- **Grouping should follow change.** The savings show up on multi-module work (F5) and with hop distance (F10). If things that change together sit together, a typical task touches fewer folders and fewer hops. Grouping by area or feature is the usual way to get that (F11, opinion only). Git co-change history can measure it without any model run.
- **Keep hierarchy shallow and give every level scent.** One routing level with one-line summaries is enough (F6, F7). More levels add reads without adding precision.
- **Prose overviews are not navigation** (F3). A per-folder index line, or a per-file summary, is navigation (F7, F8). An always-loaded overview mostly adds cost.
- **Predictable paths remove the lookup altogether.** If a test, doc or decision for a unit X always sits at a path derivable from X's own path, the agent (or the harness) can name it without searching. The evidence does not measure this directly. It follows from F8 and F9.

## 3. What is not known
- No study compares folder-by-area with folder-by-layer for coding agents under control. F11 is opinion.
- No study measures naming conventions for non-code material (decisions, rules, records) for agent retrieval. The wiki studies (F6) come closest.
- No study measures co-located tests and docs against separate trees for agents.
- Whether a model can be trusted to *write* summaries: F3 says model-written context files hurt, while F7 says model-written per-file docs helped localization. The difference may be overview prose against per-unit scent [I].

## 4. Read depth
- **In summary, through a summarising fetch tool:** F1, F2, F3, F4, F7 and the F11 posts.
- **From the earlier round's file** (`../semantic-graph-retrieval/`): F5, F6, F8, F9, F10.
- **Not read:** the original PDFs, line by line.
