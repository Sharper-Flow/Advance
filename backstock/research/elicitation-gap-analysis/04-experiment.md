# 04. A cheap experiment: does a gap finder catch what a checklist plus a fresh reviewer misses?

Labels: see [README](README.md). Cleared to run on Jon's repositories [A §10]. Design only; nothing has been run.

## Question
On real Contracts with known omissions, does adding a vector-based gap finder (V1 to V4, optionally V3) find omissions that the baseline (V0: catalogue dispositions, dependency map, fresh-context reviewer) misses, at an acceptable cost in false questions and with lower per-request context?

## Material
- 3 to 5 finished specifications or contracts from Jon's repositories, Concord's or Charcoal's clarify and decision records, or feature write-ups Jon considers complete. Greenfield and brownfield both if possible.
- Jon (or a delegate he names) labels gold: which clauses are user-owned [A §9 P8 gold labels].
- A starter catalogue (Charcoal's seven or eight concerns plus TurboGoost's proposed E2 domains, expanded to a few hundred fine-grained items) and a small implication map (tens of edges), both written before the run and frozen.

## Procedure
1. **Seed omissions.** From each contract, remove 10 to 20% of user-owned clauses, stratified by the kind they would be found as: K1 catalogue-covered, K2 implied by another clause, K3 common in similar contracts (only if several contracts exist), K9 project-specific with no reference. Separately, rewrite 5 to 10 clauses into plausibly ambiguous forms (K5). Keep the key sealed from the people and agents running the arms.
2. **Arm A (baseline).** Catalogue disposition pass plus a fresh-context reviewer given the reduced Contract and the catalogue: "list user-owned decisions that are missing or ambiguous."
3. **Arm B.** Arm A plus the gap finder's ranked list, top-k fixed in advance.
4. **Arm C (substitution check).** Gap finder plus catalogue disposition, no reviewer, to see whether the reviewer is still needed.
5. Run each arm two or three times; models vary run to run.

## Measures
- Recall of seeded omissions, per kind; recall of injected ambiguities.
- **Unique finds of B over A**: seeded items B found that A did not, in any run. This is the number the question turns on.
- Precision: share of raised gaps that Jon or the gold labels consider material. Each false gap is a question Jon would have answered for nothing.
- Peak per-request context of the eliciting or reviewing model (the leading measure [A §11]); total tokens reported separately.
- Wall-clock and Jon minutes to triage the raised gaps.

## Expectations to test, stated in advance [I]
- B's unique finds will come mostly from K1 with a large catalogue and K2 implied concerns; little or nothing in K9.
- Arm A's reviewer will do well on short Contracts and lose recall as Contract size grows; B's context stays flat.
- V3 will find ambiguities the reviewer accepts as clear, but will also split harmless paraphrases.

## Decision rule (proposed defaults for Jon to set)
- **Worth building beyond a script** if B adds unique finds on at least one in ten seeded omissions over A, with precision no worse than A's, and lower peak context.
- **Keep as an optional reviewer aid** if unique finds are real but precision is low.
- **Drop vectors** (keep catalogue, implication map and reviewer) if unique finds are near zero. The implication map can be judged separately: it needs no vectors.

## Cost
One to two days of agent time with a script, an embedding step and the catalogue; a few hours of Jon's time for gold labels and triage. No persistent infrastructure.

## Live follow-up
On one real feature, run the full loop with the gap finder; then count elicitation misses during implementation (late user-owned questions) [P E5], compared with a feature elicited without it. Small n; directional only.

## Threats
Seeded omissions are easier than real ones (the same weakness as Luitel et al. and the multi-LLM ensemble study [E]); the catalogue author may unconsciously cover the seeded items, so freeze the catalogue before seeding or have a different person seed; few contracts; Jon's gold labels are the ground truth and his time is the scarce cost.
