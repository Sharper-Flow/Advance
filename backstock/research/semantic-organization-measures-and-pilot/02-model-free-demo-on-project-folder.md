# 02. Model-free demonstration: static organization measures on this project folder

Date: 2026-12-11. **[E MEASURED, model-free]** for the numbers; everything interpretive is **[I]**. Purpose: show that the proposed static measures (OS1 to OS12 in the proposal) are cheap to compute and say something real, using the one agent-output store we already have, this project folder. It is a demonstration, not the pilot.

## Method
Script: [measurement/orgmeasure.py](measurement/orgmeasure.py), plain Python standard library, no model, no network. Raw output: [measurement/project-folder-2026-12-11.json](measurement/project-folder-2026-12-11.json). Units are the markdown files outside `uploads/` and `backstock/history/` (history is excluded as units but still used to resolve links). The entry point is the root `README.md`. Links are relative markdown links; a link to a folder resolves to its README. **Optimal tokens-to-locate (OTL)** for a unit is the cheapest sum of tokens of the index files an agent must read, following links from the entry point, before it reaches the unit (Dijkstra; the unit's own body is not counted). Tokens are characters divided by 4 (rough). Snapshot taken while other threads were writing, so counts move.

## Results (snapshot 2026-12-11, about 18:30 UTC)
| Measure | All (135 units) | core/ (30) | backstock/ (103) |
|---|---:|---:|---:|
| OS2 orphan rate (not reachable by links from the entry point) | 5.9% (8 units) | 0% | 6.8% |
| OS3 OTL, median / p90 / max tokens | 2,663 / 4,015 / 7,541 | 1,751 / 2,663 / 2,663 | 2,934 / 4,015 / 7,541 |
| Hops from entry, median / max | 3 / 5 | 2 / 3 | 3 / 5 |
| OS4 unit size, median / p90 / max tokens | 2,868 / 9,308 / 18,294 | 2,594 / 11,196 / 18,294 | 2,904 / 9,308 / 14,909 |
| OS4 units over 8k tokens | 20 | 6 | 14 |
| OS1 folders with an index README | 80% (28 of 35) | | |
| OS5 broken links | 0 | | |
| OS12 largest index | about 2,050 tokens (`backstock/research/governance-mechanics/README.md`) | | |

Orphans include `CHANGELOG.md`, `backstock/research/briefs/research-synthesis.md` and `source-index.md`, and three round-8 files (R8-C, R8-D, R8-E), whose folder has no README and whose parent index links only R8-A. Folders without a README at the snapshot: `gap-closure-round8`, `briefs/archive`, `briefs/rendered`, `briefs/topics`, `measurement/omp-restricted`, and two folders other threads were creating at the time.

## What it shows [I]
1. **The tier line works for findability.** Every core unit is reachable within 3 hops and at most about 2.7k tokens of index reading; back-stock costs about 1.5x more to locate at the median and up to 7.5k at worst. That is the intended shape of "long term versus back-stock" [A §10].
2. **Unit size, not navigation, is the peak-context risk.** Locating anything costs at most 7.5k tokens of indexes, but reading the found unit can cost up to 18k (the architecture document) and one core unit in five is over 8k. If a reader must open such a unit whole, it alone exceeds every proposed working-context target in architecture §9a. Section-level addressing (read one heading) or splitting would lower peak context more than better indexes would.
3. **Orphans are real and mechanical to find.** Six percent of units cannot be found by following indexes, only by search. A one-line CI check would catch them.
4. These are lower bounds of effort. Whether agents come near them (navigation efficiency OA5) needs the model runs in Block 1 of the pilot.

## Limits
Characters/4 is a rough token estimate. Links inside HTML and PDF are not parsed. Optimal paths assume the agent reads whole index files. One store, one moment. Retrievability (OS7) and scent fidelity (OS6) were not computed here; they need a query set, specified in the proposal.
