# 03. Options, context cost, and the shape of a gap-finding service

Labels: see [README](README.md). Options are not selections. No technology, embedding model, store or vendor is named on purpose.

## 1. Options, as layers that can be added one at a time
| Option | Adds | Gap kinds ([02](02-what-vectors-can-and-cannot-reveal.md)) | Needs | Evidence | Main risk |
|---|---|---|---|---|---|
| **V0 Baseline (no vectors)** | Catalogue with a mandatory disposition per item; decision dependency map recomputed after each answer; fresh-context reviewer challenges the draft Contract before confirmation | K1 (short catalogue), K2 (only what the dependency map holds), K5 to K7 by reviewer judgement | Already proposed [P intent-contract-elicitation E2; reserved-class-7 §3] and practised by Charcoal and Concord [R] | Medium for draft-first and explicit obligations; judgement for the catalogue [R-E via Charcoal] | Reviewer load grows with the Contract; reviewer misses are unmeasured; catalogue must stay short to fit in context |
| **V1 Catalogue mapping** | Embed answers and a **large, fine-grained** catalogue; return catalogue items with no near answer, ranked; pre-fill "appears covered by clause X" for the owner to confirm | K1 at scale | A curated catalogue of user-owned concerns, versioned; an embedding step; a threshold tuned on Jon's labels | Indirect: semantic coverage method [E L]; masked-model term recovery [E M] | Near-but-open answers mistaken for coverage; mitigated by "propose, never close" |
| **V2 Implication map** | A small authored graph: concern → implies → concern, and decision → depends on → decision. V1's mapping links answers to nodes; unanswered implied nodes are returned | K2 | Owner-reviewed edges (P8 already requires "requires" links to be authored and reviewed [A §9 P8]) | KAOS and ontology methods [B; E L Kaiya and Saeki]; Concord's dependency map [R] | Authoring effort; edges go stale; wrong edges ask useless questions |
| **V3 Interpretation divergence** | For each clause, generate several independent understandings in fresh, tiny contexts (a restatement, a Given/When/Then example, or an executable check); cluster by meaning; clauses with more than one cluster are returned with the contrasting readings | K5, partly K6 | Small model calls per clause; meaning clustering by entailment rather than raw cosine; executable checks where the clause allows | ClarifyGPT, semantic entropy [E M]; Ambig-SWE shows models rarely notice ambiguity unprompted [R-E via Charcoal] | Total tokens scale with clause count times samples; false splits on harmless paraphrase |
| **V4 Neighbour references** | (a) Past contracts: nearest projects, their clauses with no counterpart here. (b) Repository areas: clusters of modules, interfaces and data stores no clause is near, filtered to user-owned matters | K3, K4 | A corpus of Jon's past contracts (cold start); repository summaries (existing semantic-organization work [P]) | Dumitru-style feature recommendation [E M]; RAG coverage method [E L] | Empty corpus at first; repository coverage pulls toward agent-owned matters unless filtered by ownership |
| **V5 Contradiction candidates** | Embedding neighbours across answers as candidate pairs for a pairwise verifier | K7 | Same index as V1; the round-8 two-stage design | CLASH [E M] | Low precision; compositional conflicts missed [E L-M] |
| **V6 Model critique, long tail** | A model asked "what would a project like this have to decide that is not here?", given only the frontier, never the whole Contract; or several models with voting | K9 partly, K1 to K3 as a cross-check | Model calls | Multi-LLM ensemble above 75% recall on seeded omissions vs 0 to 52% single [E L]; LLM stories higher recall than analysts [E L-M] | Plausible but immaterial questions; costs context |

## 2. Context and token cost [I, estimates to be measured]
Assumptions for scale: a feature's Contract near ReqClarifyBench's reference documents, about 190 atomic requirements and 2,400 tokens [R-E via Charcoal F1]; a fine-grained catalogue of a few hundred items at 20 to 40 tokens each (roughly 6,000 to 12,000 tokens); a project-level Contract several times a feature's.

| Mechanism | What one model sees at once (the leading measure, A §11) | Growth as the Contract grows | Total tokens |
|---|---|---|---|
| Catalogue in the elicitor's context | Catalogue plus frontier questions | Grows with catalogue size, so the catalogue must stay short | Paid every elicitation turn |
| Fresh-context reviewer of the whole Contract | Whole Contract plus catalogue plus instructions | **Grows linearly** with the Contract | One large call per review round |
| V1, V2, V4 as a harness-invoked service | **Only the returned gap list**, for example the top 10 gaps at about 60 tokens each, roughly 600 tokens | **Flat**: the catalogue, graph, past contracts and Contract stay outside the model | Embedding each new or changed record once; no reasoning-model tokens |
| V3 interpretation probes | One clause, its scope, and a short instruction per call, roughly 300 to 1,000 tokens | Flat per call | Clauses times samples per clause; the dominant total-token cost |
| V5 pairwise verifier | Two records plus neighbouring clauses | Flat per call | Candidates times one call |
| V6 critique over the frontier | Frontier plus summary of decided areas | Grows slowly | One call per round |

Conclusion [I]: under the agreed measure, V1, V2 and V4 are nearly free in context because no reasoning model reads the reference set, and the service's output is bounded by a parameter. That holds only if the **harness** calls the service and injects the bounded result. If the service were exposed as an agent tool instead, its schema would sit in standing context and adoption would be uncertain: a graph tool was used only 42% of the time in one study [E L, via semantic-graph-retrieval], and Charcoal measured 23 tools at 11,670 serialized characters before cutting to three [R]. V3 is cheap per request but expensive in total; it can be limited to clauses marked critical, which Charcoal already requires to carry an observable check [R].

## 3. How it plugs into the elicitation loop
Builds on the loop in [P reserved-class-7 §3] and [P intent-contract-elicitation], and on Jon's asking preference in his 2026-12-11 message: "a list of questions being asked through a question/ask tool so they are presented to me one at a time but batched for the agent."
```
 ownership pass (which areas are Jon's)                                [P class-7 step 2]
   -> draft-first Contract with marked gaps                            [R Charcoal; P E1]
   -> GAP SERVICE run 1  (catalogue map, implications, neighbours, ambiguity probes on critical clauses)
        returns <= k ranked gaps, each with kind, evidence ids, why, a question seed
   -> elicitor (fresh context, frontier only) turns gaps into questions:
        fact or decision? facts are investigated, not asked            [R Charcoal; R Concord grill-me]
        each question gets a recommendation and its consequence        [R Charcoal]
        dependency order; independent ones queued together
   -> ASK TOOL: shown to Jon one at a time; answers returned to the agent as a batch
   -> answers written as versioned records (owner, scope, quoted wording) [A §9 P7]
   -> GAP SERVICE incremental run (only changed records re-embedded; implied nodes re-checked)
   -> repeat until the stop conditions hold:
        every catalogue item has a disposition Jon has seen             [R Charcoal]
        gap service returns nothing above threshold for n consecutive rounds (measured saturation, not felt)
        no critical clause still splits into several meanings
        Jon says enough                                                 [P class-7 step 7]
   -> fresh-context challenge as the last backstop (V0 reviewer, given the gap service's residue list, not the whole Contract)
 later: every late user-owned question is a miss [P E5] -> becomes a clause, and a candidate catalogue item or implication edge
```
Note: with no question cap ("No limit on questions in that early stage for users", Jon), the gap service is what keeps the loop from stopping early on model fatigue and also from asking things already answered. It does not decide when to stop; the stop conditions and Jon do.

## 4. Inputs and outputs of the service [N, illustrative fields, not a schema decision]
**Inputs**
- Contract records: id, version, text, quoted user wording, owner domain, scope tags, status (proposed, accepted, superseded), dependencies.
- Reference set, each versioned: concern catalogue (id, definition, applicability hints, owner domain); implication edges; past contracts (opt-in, Jon's own); repository area summaries (brownfield only).
- Optional per run: clause interpretations generated by the probe step.
- Run parameters: top-k, thresholds, which gap kinds to run, the user-owned filter.

**Outputs**, bounded to k items:
- gap id; kind (K1 to K8); the catalogue item, implied node, neighbour clause or interpretation clusters it concerns; evidence ids (record versions it was computed from); a score and the reason in one line; a question seed (never a final question; the elicitor writes questions); a proposed disposition where a near match exists, marked "for confirmation, not closed".
- A residue summary: counts per kind and per catalogue area, so a reviewer can see what was looked at without reading the Contract.
- Every output stamped with the record versions and reference-set versions used, so stale results are detectable by comparing stamps [A §9 P7, P8].

**Rules** [N]: the service never writes Contract records; never closes, suppresses or re-assigns ownership; its results are evidence, not authority [A §6]; it runs outside any model context and is called by plain harness code.

## 5. Which parts could ship as separate cooperating services [I, a view, not a decision]
Jon: "We can ship in pieces as microservices that work together." The working skeleton already separates pieces by responsibility [A §10]. A reasonable test for "separate service" is: a narrow input and output contract, state of its own or none, a different rate of change from the rest, and no need to sit in an agent's context.
| Candidate service | Why separable | Called by |
|---|---|---|
| Intent and record store (authority, versions, supersede chains) | Owns protected state; everything else reads it | Harness, gate |
| **Gap finder** (this note) | Stateless analysis plus its own rebuildable index; changes with catalogue and research, not with the harness | Harness during elicitation |
| Question broker (the ask tool: queue, dependency order, one-at-a-time presentation, batched return) | Owns the conversation with Jon; independent of which agent asked | Elicitor via harness |
| Scope delivery (computes which clauses and rules a task receives) | Deterministic, testable on its own [A §9 P10] | Harness at task start |
| Findings index (evidence by decision kind) | Changes with research, not code [R Charcoal] | Harness at question time |
| Gate and merge queue | Plain code, already approved as serialized and test-gated [A §10] | Harness |
| Instrumentation and end-of-work report | Reads events, writes reports [A §3] | Harness |

Cautions [I]: "service" here means a boundary with a stable contract, not necessarily a separate process or deployment; the deployment unit can be decided at implementation. Every service an agent can call directly adds standing schema to context, so most of these should be invoked by the harness, not exposed as agent tools. Distributed state across services raises consistency and versioning work; the record store should stay the single home of each fact ("one home at a time" [R Charcoal]).
