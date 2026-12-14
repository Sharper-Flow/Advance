# Elicitation gap analysis: can vectors find what the user has not been asked? (research, 2026-12-11)

**Why this exists.** Jon, 2026-12-11 (thread "Find elicitation gaps with vector analysis"): "I'm REALLY thinking some type of vector analysis might be crucial here, something that can map understandings and answers to find gaps. Might need to be a separate tool that's a part of this. We can ship in pieces as microservices that work together." Context, same message: "No limit on questions in that early stage for users. We need to figure out a way to make sure we close as many gaps as possible before implementation starts", and "Take elements from concord and charcoal and their research, not necessarily their practice."
**Status.** Research input. Jon's idea is treated as a **hypothesis**, not a decision. No technology, model, vendor or store is selected. The proposal drawn from this folder is [core/proposals/elicitation-gap-finder-proposal-2026-12-11.md](../../../core/proposals/elicitation-gap-finder-proposal-2026-12-11.md), not approved.

## Labels used in every file
| Tag | Meaning |
|---|---|
| [A §n] | Agreed, section n of `core/agreements/principles-and-decisions.md` |
| [P] | Existing TurboGoost proposal (not approved), file named |
| [R] | Read directly in Charcoal or Concord source (path and commit given) |
| [R-E] | External evidence as Charcoal's research reports it, not re-read by me (see ../charcoal-intent-elicitation/02) |
| [E H/M/L] | External evidence with my confidence. **Read depth is stated per source**: "summary" means read through a summarising fetch tool, not the paper line by line; "abstract" means abstract or landing page only |
| [B] | Background from the requirements-engineering literature, known from training, **not re-read for this note**; treat as pointers, not citations |
| [I] | My inference |
| [N] | New proposal |

## What was read, and how deeply
- **Read in full (project files):** README.md, core/README.md, principles-and-decisions.md, intent-contract-elicitation-proposal-2026-12-11.md, reserved-class-7-contract-silent-decisions.md (sections 1 to 5), charcoal-intent-elicitation README, 02 and 03, semantic-graph-retrieval main file, R8-B conflict-detection lines on CLASH, ContraDoc and NLI (grep-located, read in context). architecture-components-and-flows.md was only searched for elicitation and service terms, not read.
- **Read in full (source repos):** Charcoal `.concord/docs/research/concern-and-evidence-linkage.md` at commit `1a17b17e` (2026-12-03); Concord `skills/concord-grill-me/SKILL.md` at commit `f2ff9899` (2026-12-11). Both repos were searched for embedding, vector, cosine and semantic similarity: **neither uses vector analysis for elicitation or coverage**; Charcoal's research mentions semantic search only as an agent tool that small models under-use.
- **External, summary or abstract level only:** every paper in [01-external-evidence.md](01-external-evidence.md). Numbers are as the fetch tool returned them; several are 2026 preprints I could not cross-check.

## Files
| File | Question it answers |
|---|---|
| [01-external-evidence.md](01-external-evidence.md) | What exists: requirements completeness and gap detection, vector coverage analysis, catalogue and ontology mapping, ambiguity by divergence, contradiction detection, embedding limits |
| [02-what-vectors-can-and-cannot-reveal.md](02-what-vectors-can-and-cannot-reveal.md) | The central difficulty: similarity measures what exists, so what can reveal an absence. Gap kinds, and which mechanism finds each |
| [03-options-costs-and-service-shape.md](03-options-costs-and-service-shape.md) | Options with evidence and context cost; how a gap finder plugs into the elicitation loop; inputs and outputs; which parts of the system could ship as separate services |
| [04-experiment.md](04-experiment.md) | A cheap seeded-omission experiment: does the gap finder find gaps that a checklist plus a fresh-context reviewer misses? |

## Headline [I]
1. **Vectors cannot see an absence by themselves.** They can only say how far something present is from something else present. A gap becomes visible only against a **reference set**: a concern catalogue, an implication map between concerns, similar past contracts, the repository's own areas, or several independent interpretations of the same answer. The reference set does the finding; vectors make a large reference set cheap to consult outside any model's context.
2. Jon's phrase "map understandings and answers" fits one mechanism well that the brief did not foreground: **compare several agent understandings of the same answer**. Where independent restatements, plans or tests derived from one clause split into different meanings, the clause is ambiguous and needs a question. This measures disagreement among things that exist, which is exactly what vectors and clustering are good at. ClarifyGPT (divergence of sampled programs) and semantic entropy (clustering sampled answers by meaning) are the existing work [E M].
3. Evidence that vector or language-model methods find **missing** requirements exists but is modest and mostly on simulated omissions: masked-language-model prediction recovered about 40% of withheld terms at about 12% precision [E M, summary]; a three-model ensemble reached more than 75% recall on seeded omissions where single models reached 0 to 52% [E L, abstract]; an embedding-based word-similarity ambiguity tool did **worse** than manual review in a controlled student experiment (recall 0.25 against 0.37) [E M, summary]. No study tests vectors against a checklist plus independent reviewer, which is the comparison that matters here.
4. Known failure modes bound the role: bi-encoder embeddings score **below random** on negation pairs (NevIR) [E M], so "we will retain data" and "we will not retain data" look alike; similarity thresholds do not abstain reliably; cosine scores can be arbitrary for learned embeddings [E M]. Consequence: a vector match may **raise** a gap or **propose** a disposition, never close one.
5. The context case is strong if the service is invoked by the harness and returns only a short ranked gap list: the catalogue, past contracts and the Contract itself never enter the eliciting model's context, so per-request load stays flat as the Contract grows, while a fresh-context reviewer's load grows with the Contract [I, follows from the agreed measure A §11].
6. Recommendation, as a proposal: a separate, harness-invoked gap-finding service whose core is the reference set (catalogue floor plus authored implication rules), with vectors as the mapping and candidate layer, interpretation divergence for ambiguity, and model critique as the long-tail backstop. Run the seeded-omission experiment before building beyond a script.
