# 01. Existing measures of findability, retrieval effort and context size: external evidence

Date: 2026-12-11. Round R-E. Research input only; nothing here is agreed or selected.
Labels: **[E]** external evidence with confidence H/M/L, **[I]** my inference, **[A]** agreed (core/agreements/principles-and-decisions.md).
**Read depth, stated once:** every web source below was read through a summarising fetch tool (a small model returns a summary of the page, sometimes of a stored copy), never as raw full text. ContextBench was read for the first 100k of 120k characters (its appendix with process-metric definitions was cut off). Sources marked "background, not read" are from my own knowledge and are unverified this round. Earlier project files are cited, not re-read.

## 1. What each field already measures, and what transfers

### 1.1 Repository-context retrieval for coding agents
| Source | Measures it defines | Findings that bear on TurboGoost | Confidence |
|---|---|---|---|
| ContextBench (arXiv 2602.05892, 1,136 tasks, 66 repos, 8 languages; five agents with GPT-5, four LLMs in mini-SWE-agent) | Context **recall** and **precision** of what the agent retrieved against a gold context, at file, block (tree-sitter definition) and line granularity; process measures (efficiency, redundancy, "usage drop": retrieved but not used in the patch) | Agents favour recall over precision; block F1 under 0.45 and line F1 under 0.35 for all four LLMs; usage drop 0.18 to 0.44 (much retrieved context is never used); retrieval styles differ widely (GPT-5 5.9 steps of 119 lines each, Devstral 22 steps of 12 lines); complex scaffolds did not reliably beat the simple one; gold contexts from two equivalent patches overlap at Jaccard 0.95, so gold labels are stable | M-: large, multi-language; one fetch summary, a table copy error noted by the reader |
| Agent Retrieval Bench (arXiv 2607.24882; in project files) | Recall@k; **budgeted context yield** (gold context obtained within a fixed 8k budget); post-seed read tokens | Under a fixed budget a structural ranker yields the most gold context; agents never touch a gold file on 27 to 35% of samples | M- (carried, not re-read) |
| Code cleanliness pairs (arXiv 2605.20049; in project files) | Input tokens, file revisits, files read, pass rate | Organization changes cost and revisits (input -7%, revisits -34%), not pass rate | M- (carried) |
| Progressive disclosure wiki (arXiv 2607.04576; in project files) | Cost per answered question; quality non-inferiority; preregistered | One-line summaries plus a keyword tool cut cost 30 to 58% | M- (carried) |

**Transfer [I]:** precision and recall of read context against a gold set are directly computable from an agent's tool log for any store, not just code. "Usage drop" is the agent-side version of a wrong-item rate. Budgeted yield is the right shape for TurboGoost because the leading measure is a cap on what is seen at once [A §11].

### 1.2 Cost and resource curves for coding agents
| Source | What it measures | Findings | Confidence |
|---|---|---|---|
| SWE-Effi (arXiv 2509.09853, 50 SWE-bench Verified issues, 5 scaffolds by 3 models) | Normalized **area under the resolve-rate curve as a resource budget grows** (tokens capped at 2M, dollars at $1, CPU and inference time at 30 min) | "Token snowball": each call resends the conversation, so input grows roughly linearly with calls (one configuration averaged 181 calls and about 8.1M input tokens per issue). **Failures cost more** than successes (8.8M versus 1.8M tokens in one configuration). Token and time effectiveness rank systems differently | M-: small subset; authors disclaim ranking |
| The Limits of Long-Context Reasoning in Automated Bug Fixing (arXiv 2602.16069, ICLR 2026 listing; 100-sample SWE-bench Verified subsets) | Resolve rate agentic versus single-shot with perfect retrieval at 64k and 128k | Agentic trajectories stayed under about 20k tokens of conversation; **passing runs averaged about 8.5k to 8.9k tokens, failing runs 15.6k to 17.6k** (two models). Single-shot with all gold files at 64k: 0 to 7% resolved. Authors: agentic success comes from splitting work into short-context steps | M-: small models, small subsets; the pass/fail length gap is correlational (harder tasks are both longer and fail more) |
| Context Rot (Chroma technical report, Hong, Troynikov, Huber, 2025-07-14; 18 models, about 194k calls) | Accuracy as input length grows on simple tasks, with distractors, with coherent versus shuffled haystacks | Performance fell with input length **in every experiment, even on simple tasks**; one distractor hurt and four compounded; focused (~300 tokens) beat full (~113k) inputs on LongMemEval for all models | M-: vendor report with a selling interest in retrieval, but wide and released with code; not coding tasks |

**Transfer [I]:** (1) The SWE-Effi curve is the right instrument for calibrating caps: plot gated delivery against the context cap and read off where it flattens. (2) The pass/fail length gap shows why caps **cannot be calibrated from observational logs**: long contexts and failure share a cause (task difficulty). Only an intervention (the same task under different caps) separates them. (3) Context rot supports small caps in direction but gives no threshold for coding agents, so the cap must be measured, not borrowed.

### 1.3 Information retrieval evaluation
- **Retrievability** (Azzopardi and Vinay, CIKM 2008; formula confirmed in arXiv 2311.10348, fetch summary). For a store D and a query set Q: r(d) = sum over q of o_q · f(k_dq, c), where k_dq is d's rank for q, c a rank cutoff and f = 1 if d is in the top c. The **Gini coefficient** of r over all documents summarizes how unequally findable the store is (0 = all equally findable). Queries are generated mechanically from the collection's own terms. **[E, M for the definition; original paper not read.]** Transfer [I]: a model-free, whole-store score of whether parts of a store are effectively unreachable by search. A Gini rising after a reorganization is a warning.
- **Expected search length** (Cooper, 1968) counts non-relevant items examined before the wanted number of relevant ones; **U-measure** (Sakai and Dou, 2013) discounts by the amount of text read rather than by rank. **[Background, not read; titles found by search.]** Transfer [I]: "tokens read before the first correct item" is expected search length with text length as the unit, which is exactly the leading-measure view of lookup.

### 1.4 Information architecture and navigation
- **Tree testing** (NN/g, fetched): per task, **success** (final answer correct), **directness** (reached it without backtracking), **first click** (often predicts success), **time**. Benchmarks from 98 tree tests (Albert and Tullis): median success 62%; poor under 40%, good 61 to 80%, excellent over 90%; comparisons of two or more trees need about 50 participants per tree for narrow intervals. **[E, M for practice; human subjects.]**
- **Lostness** (Smith, 1996): L = sqrt((N/S − 1)² + (R/N − 1)²), with N distinct nodes visited, S total nodes visited including revisits, R the minimum needed. Variables confirmed from a UX tool's help page (fetched); the formula and the commonly cited reading (under about 0.4 not lost, over about 0.5 lost) are background, not read in the original. **[E, M- definition; thresholds L.]** Transfer [I]: R can be computed from the store's link graph without any model; N and S come from the agent's read log.
- **Index files for agents** (Mintlify llms.txt benchmark, vendor blog, 2,400 runs on 20 documentation sites, two agents, replicated on three more models): a link to a site map cut dead-URL guesses from about 2.2 to 0.1 per task while accuracy stayed in the mid to high 90s; inlining the whole map cost more tokens than linking it. **[E, L-M: vendor with an interest; code said to be public; exact token figures not in text.]** Transfer [I]: an index changes efficiency, not correctness, the same pattern as the code-cleanliness and wiki studies; a linked index beats an inlined one for context size.
- Information foraging and scent, vocabulary mismatch, faceted classification: already in [../gap-designs/g3-organizing-agent-output-for-retrieval.md](../gap-designs/g3-organizing-agent-output-for-retrieval.md); not re-read.

## 2. Cross-field pattern [I]
1. Every field separates **whether** the item is found (success, recall) from **how much effort** it took (search length, directness, lostness, tokens). TurboGoost's gate-plus-minimum structure [A §11, proposed D-08] is the same split.
2. Effort has a **model-free lower bound** in every field (optimal path R in lostness, retrievability over generated queries, gold context size). The gap between the bound and observed agent effort is a cheap diagnostic.
3. Organization aids buy **efficiency, not correctness**, in all four agent-era studies (cleanliness, wiki, llms.txt, structural maps). Expect the same for TurboGoost's stores; that makes the leading measure (context size) the right yardstick for them, provided the gate holds correctness.
4. No source validates a static organization measure as a **predictor** of agent effort across stores. That validation is the cheapest new evidence TurboGoost could produce (proposal, section 2).

## 3. What was not found
- No study measuring retrieval effort over an agent's own **output store** (decisions, plans, reports) rather than code or documentation; still the gap g3 named.
- No published per-request context cap for coding agents derived from a dose-response test; caps in products are set by window size or compaction thresholds, not calibrated against delivery.
- No study of lookups in short-lived investigator contexts versus in the working context, measured by peak context.

## Sources
- https://arxiv.org/html/2602.05892 (ContextBench; fetch summary, stored copy 2026-11-05; first 100k of 120k characters)
- https://arxiv.org/html/2509.09853v2 (SWE-Effi; fetch summary, stored copy 2026-11-07)
- https://arxiv.org/html/2602.16069v1 (Limits of long-context reasoning in bug fixing; fetch summary, stored copy 2026-10-07)
- https://trychroma.com/research/context-rot (Context Rot; fetch summary, stored copy 2026-12-10)
- https://arxiv.org/pdf/2311.10348 (retrievability formula and Gini as restated there; fetch summary)
- https://en.wikipedia.org/wiki/Retrievability (citation for Azzopardi and Vinay 2008; fetch summary)
- https://nngroup.com/articles/interpreting-tree-test-results/ (tree testing metrics; fetch summary)
- https://www.uxtweak.com/help/?p=2513 (lostness variables; fetch summary)
- https://mintlify.com/blog/llms-txt-agent-benchmark (vendor benchmark; fetch summary, stored copy 2026-12-11)
- Background, not read: Cooper 1968 (expected search length), Sakai and Dou 2013 (U-measure), Smith 1996 (lostness original), Azzopardi and Vinay 2008 (original paper).
- Carried from project files, not re-read: arXiv 2607.24882, 2605.20049, 2607.04576, and the semantic-graph-retrieval and g3 notes.
