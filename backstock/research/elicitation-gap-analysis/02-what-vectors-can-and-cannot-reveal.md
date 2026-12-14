# 02. What vectors can and cannot reveal

Labels: see [README](README.md). This file is mostly inference [I], built on the evidence in [01](01-external-evidence.md).

## The difficulty, stated plainly
An embedding places a piece of text in a space. Distances compare texts that exist. A gap is something that does **not** exist in the answers. So a vector method can show a gap only when some other text exists that the answers should be near and are not. The question for each mechanism is therefore: **what is the reference, and where does it come from?** If there is no reference, there is no detectable gap, however good the embedding.

A second limit: being near is not being covered. "We have not decided how long logs are kept" is close to the catalogue item "log retention", yet it is an open question. Embeddings also handle negation badly (NevIR, below random [E M]). So a near match can at most **propose** that an item is covered.

## Gap kinds and what can find each
| # | Gap kind | Example | Reference that makes it visible | Can vectors help? | Better or complementary mechanism |
|---|---|---|---|---|---|
| K1 | Known concern never discussed | No answer about data retention in a feature that stores customer records | A concern catalogue (Charcoal's eight, TurboGoost's proposed domain catalogue E2, ISO 25010, security verification lists) | **Yes, as the mapping layer**: match each answer to catalogue items; items with no near answer are candidate gaps. Value grows with catalogue size: a catalogue of hundreds of fine-grained items cannot sit in a model's context, but can be matched outside it | Mandatory disposition per catalogue item (deterministic floor) [R Charcoal]; a model reading a short catalogue |
| K2 | Implied concern never discussed | User said "multi-tenant" but nothing about tenant isolation, per-tenant limits, data separation | An **implication map**: concern A, once present, implies B, C, D (KAOS-style refinement and obstacles [B]; Concord's decision dependency map [R]) | Partly: vectors map a free-text answer to node A (entity linking). The edges, not the vectors, reveal B to D | Small authored graph of implications; reviewed by owners as P8 requires for "requires" links [A §9 P8] |
| K3 | Concern common in similar projects | Past contracts for web apps with payments all settled refunds; this one did not | A corpus of **past contracts** (Jon's own, growing over time) | **Yes, the natural fit**: nearest-neighbour contracts, then clauses in neighbours with no counterpart here (Dumitru-style [E M]). Cold start: empty until several contracts exist | Ask the model "what do projects like this usually decide?" (uses the model's prior as the reference; costs context) |
| K4 | Part of the system no answer touches (brownfield) | The repo has a billing module and a public API; no answer mentions billing behaviour or API compatibility | The **repository itself**: module summaries, public interfaces, data stores | Yes: cluster repo areas, find clusters no clause is near (the RAG semantic-coverage method [E L]). Must filter to user-owned matters; most repo areas are agent-owned [A §11] | Parser-built structure map; ownership records decide relevance |
| K5 | Ambiguous answer | "Fast enough for normal use" | **Several independent agent understandings** of the same clause: restatements, acceptance tests, or small plans generated in fresh contexts | **Yes, the strongest fit for "map understandings and answers"**: embed the understandings, cluster by meaning; more than one meaning cluster means the clause admits several readings; the cluster contrast becomes the question (ClarifyGPT, semantic entropy [E M]) | Executable divergence where possible (tests that disagree), which is sharper than text similarity; meaning clustering by entailment, not raw cosine |
| K6 | Misunderstanding between user and agent | The agent's restatement drifts from the user's words | User's verbatim answer against the agent's restatement | Weak: low similarity can flag drift, but negation and scope errors can sit at high similarity | Show the restatement to the user for confirmation (Charcoal's quoted-wording rule [R]); a pairwise verifier |
| K7 | Contradiction between answers | "Keep everything forever" and "delete on request within 30 days" | Other answers | Candidate generation only: high recall, low precision (CLASH [E M]) | Pairwise verifier with local context; deterministic slot keys first [P research-gap-proposals R8-B] |
| K8 | Missing term or vocabulary split | Two names for one thing, or a term used in one role's stories but not others | The answers themselves, by role or area | Yes for candidates (masked-model term prediction 40% at 12% precision [E M]; viewpoint Venn [E M, unevaluated for incompleteness]) | Glossary question to the user |
| K9 | Genuinely novel, project-specific concern | Something no catalogue, past project, repo area or model prior suggests | **None** | **No.** Nothing to be distant from | Only the user and domain experts; the backstop is the post-hoc miss count (E5 [P intent-contract-elicitation]) feeding new catalogue items |

## What this means for Jon's hypothesis [I]
- "Map understandings and answers to find gaps" is sound for K5 (ambiguity) and useful for K1, K3, K4 (coverage against a reference). It is weak for K6 and K7 on its own, and cannot address K9.
- The part doing the finding is the **reference set**: catalogue, implication edges, past contracts, repository areas, generated interpretations. Vectors are the cheap way to compare a growing set of answers against a large reference without loading either into a model.
- The asymmetry rule follows directly: vectors may **raise** a gap or **pre-fill a proposed disposition** for the owner to confirm; they may never close an item, suppress a question, or decide a domain's owner. This mirrors the class-7 rule that a model judge "may only add a flag, never lower a reservation" [P reserved-class-7].
- Jon's earlier recollection of a measure of "how near definitions are" [Q16, open] has a concrete reading here: the distance between an answer and the definition of a catalogue concern. I do not claim this is the measure he meant.

## Is a graph or a vector the better carrier?
| Need | Vector | Graph | Checklist | Model critique |
|---|---|---|---|---|
| Map free text to concepts | Good (fuzzy) | Needs linking step | Manual | Good, costs context |
| Reveal implied concerns | No | **Good** (edges) | Only if written as a list | Medium, inconsistent |
| Reveal common-in-domain concerns | **Good** with a past corpus | Only if authored | If listed | Medium (model prior) |
| Ambiguity of one answer | **Good** over generated interpretations | No | No | Medium (self-judgement unreliable: Ambig-SWE [E M]) |
| Contradiction | Candidates only | Good for keyed slots | No | Good as pairwise verifier |
| Deterministic, auditable | Partly (scores drift with model version) | Yes | Yes | No |
| Context cost to the eliciting model | Near zero if run outside | Near zero if run outside | Size of list | Size of what it reads |

The evidence and this table point to a combination, not a choice: the checklist is the floor, a small graph carries implications, vectors map and rank, a model verifies and covers the long tail. The semantic-graph research reached a parallel conclusion for retrieval ("no single family wins; fusion beats routing" [E M]).
