# Elicitation gap finder: where vector analysis fits (proposal, not an agreement)

**Status:** proposal for Jon; nothing here is approved, and no technology, model, store or vendor is selected. Mechanisms are provisional.
**Source:** Jon, 2026-12-11: "I'm REALLY thinking some type of vector analysis might be crucial here, something that can map understandings and answers to find gaps. Might need to be a separate tool that's a part of this. We can ship in pieces as microservices that work together." Same message: "No limit on questions in that early stage for users. We need to figure out a way to make sure we close as many gaps as possible before implementation starts."
**Builds on:** extensive up-front elicitation of user-owned domains and ownership deciding who decides [A §11]; minimum per-request context as the leading measure [A §11]; versioned records and promotion [A §9 P7, P8]; retrieved material is evidence, not authority [A §6]; [reserved-class-7-contract-silent-decisions.md](reserved-class-7-contract-silent-decisions.md) and [intent-contract-elicitation-proposal-2026-12-11.md](intent-contract-elicitation-proposal-2026-12-11.md) (both proposals).
**Evidence:** [backstock/research/elicitation-gap-analysis/](../../backstock/research/elicitation-gap-analysis/README.md). Labels: [A] agreed, [P] existing proposal, [R] read in Charcoal or Concord, [E H/M/L] external evidence at summary or abstract depth, [I] inference, [N] new proposal.

## 1. What the research says, in short
- **Vectors alone cannot find an absence** [I]. They compare texts that exist. A gap shows up only against a reference set: a concern catalogue, an implication map between concerns, similar past contracts, the repository's areas, or several generated understandings of one answer. Classical requirements engineering reached the same point: completeness is only definable relative to a domain model or goals [B].
- **Where vectors do well:** matching a growing set of answers against a large reference outside any model's context; finding ambiguity by clustering several independent understandings of one answer (ClarifyGPT: pass@1 70.96% to 80.80% with real users on ambiguous tasks [E M]; semantic entropy [E M]); proposing candidate contradictions for a verifier (CLASH: high recall, low precision [E M]).
- **Where they fail:** negation (bi-encoders below random on NevIR [E M]); "near" is not "decided"; thresholds do not abstain reliably [E M-]; the one controlled human test of an embedding-similarity requirements tool favoured manual review (recall 0.25 against 0.37) [E M]. Nothing finds a concern no reference contains.
- **Direct evidence for finding missing requirements is modest and simulated:** about 40% of withheld terms recovered at about 12% precision [E M]; a three-model ensemble above 75% recall on seeded omissions where single models reached 0 to 52% [E L].
- **Charcoal and Concord do not use vectors for this** [R]. Charcoal's research advises targeted lookup over whole-corpus search and warns that "No match means no curated finding matched, not no risk" [R].
- No study compares vector gap finding with a checklist plus an independent reviewer. That is the open empirical question.

## 2. Proposals [N]
**G1. A separate gap-finding service, called by the harness, not by agents.** It reads Contract records and versioned reference sets and returns at most k ranked gaps (kind, evidence ids, one-line reason, question seed, version stamps). The eliciting model sees only that list. Why: under the agreed measure, the catalogue, past contracts and the Contract never enter a model's context, so per-request load stays flat as the Contract grows, while a whole-Contract reviewer's load grows with it [I]. Exposing it as an agent tool would add standing schema and risk non-use [E L; R Charcoal tool-surface note].

**G2. The reference set is the core; vectors are the mapping layer.** Layers, in the order to try them:
1. catalogue of user-owned concerns with a mandatory disposition per item (deterministic floor, already proposed as E2);
2. a small owner-reviewed implication map (concern implies concern; decision depends on decision), which reveals implied gaps without any vectors;
3. vector mapping of answers to catalogue and implication nodes, so the catalogue can be large and fine-grained without sitting in context;
4. interpretation divergence on critical clauses: several fresh-context understandings, clustered by meaning; a split clause becomes a question showing the competing readings. This is the most direct form of "map understandings and answers";
5. neighbour references when available: Jon's past contracts (cold start) and, in brownfield work, repository areas filtered to user-owned matters;
6. contradiction candidates for a pairwise verifier (shared with the round-8 design);
7. model critique over the frontier as the long-tail backstop, and the fresh-context reviewer last, handed the service's residue rather than the whole Contract.

**G3. Asymmetric trust.** The service may raise a gap or pre-fill a proposed disposition ("appears covered by clause X, confirm?"); it may never close an item, suppress a question, assign ownership, or write a record. Same rule as the class-7 judge, which may only add a flag [P].

**G4. Plug-in point.** Between draft-first Contract and question generation, re-run incrementally after each batch of answers. Its "nothing above threshold for n rounds" signal is a measured saturation input to the stop conditions; it does not decide when to stop. Questions it seeds still go through fact-or-decision, recommendation-and-consequence, dependency order, and Jon's ask-tool format (one at a time to him, batched for the agent).

**G5. Misses feed the reference set.** Every late user-owned question (E5 miss) becomes a clause and a candidate catalogue item or implication edge, through the normal promotion gate [A §9 P8]. Over time the reference set, not the embedding model, is what improves.

**G6. Test before building.** Run the seeded-omission experiment in [04-experiment.md](../../backstock/research/elicitation-gap-analysis/04-experiment.md) on Jon's contracts: baseline (catalogue plus dependency map plus fresh reviewer) against baseline plus gap finder. Build beyond a script only if it adds unique finds on at least one in ten seeded omissions without worse precision and with lower peak context (defaults for Jon to set). Cost: one to two days of agent time and a few hours of Jon's time for labels.

## 3. On shipping in pieces
A gap finder is a good candidate for a separate service: narrow input and output, its own rebuildable index, a rate of change set by the catalogue and research, and no need to sit in context. Other candidates by the same test: the record store, the question broker (the ask tool), scope delivery, the findings index, the gate and merge queue, and instrumentation [I]. Two cautions: a service boundary does not have to be a separate deployment, and each service exposed directly to agents costs standing context, so most should be harness-called. Details in [03](../../backstock/research/elicitation-gap-analysis/03-options-costs-and-service-shape.md) section 5.

## 4. Questions for Jon
1. Does "map understandings and answers" mean mainly comparing **your answers against a reference of what should be covered** (coverage), or **the agent's understanding against your answers** (ambiguity and misunderstanding), or both? The research supports both, by different mechanisms.
2. Would you supply or approve a seed catalogue and a first set of implication rules for your domains, or should the agent draft them for you to review?
3. May past contracts from your repositories be kept as a reference corpus for later projects?
4. Are the decision-rule defaults in G6 (one in ten unique finds, no worse precision) the right bar, or would you set it differently?
