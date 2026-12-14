# Walk 3. A choice the Contract is silent on, ownership unclear, Jon away

**Stresses:** the ownership-first procedure [A §11 principle; P class-7 procedure], classification "from observable facts" [A §9 P1] at a step where no diff exists yet, straddling domains, park-don't-guess with Jon unavailable [A §9 P3], tentative branch work.

## Scenario and starting state
While architecting increment 3 of the export feature (walk 2), the architect finds that large exports time out. Options: (a) stream the export synchronously; (b) add a job queue backed by a new managed service, which costs money each month and makes exports arrive by email up to 15 minutes later. Ownership records: "implementation and libraries: agent"; "customer-visible behaviour of export: Jon"; "budget: Jon (ceiling declared)". No record covers "new hosted infrastructure". Jon is away for 14 hours.

## Step table
| # | Step | Component | Who decides | Reads | Writes | What a model sees, peak | Enforcement |
|---|---|---|---|---|---|---|---|
| 3 | Architect | Architect | Agent drafts options | Clauses for export, Plan, finding record on timeouts | Plan increment draft choosing (b) | ~1.9k + 2.5k + finding 0.4k: **~5k** | none |
| 4a | Classify | C3 code | Plain code, **but on what facts?** | The draft plan increment | **No diff exists.** Classification needs declared effects (new dependency, new hosted service, behaviour change, spend) | none | none |
| 4b | Ownership lookup | C3 code | Plain code | Ownership records, area records | Result: library part agent-owned; delivery delay user-owned (customer behaviour); hosted cost possibly over budget (P1 class 4); hosted infrastructure *unowned* | none | none |
| 4c | Split | C3 code or architect? | **Undefined** who splits a straddling decision | Draft | Two or three decision items | Architect again ~5k if a model splits | none |
| 4d | Park and ask | C3, broker | **Jon** (away) | | Parked question (delay acceptable?), ownership question (who owns new infrastructure?), possibly budget decision | none | dependent work blocked |
| 4e | Tentative work | C4 | Plain code admits a branch | Parked records | Branch work on (b) tagged tentative | Builder ~20k | P3: reversible only; deploy denied |
| — | Jon returns, answers: "no delay over 2 minutes; streaming please; infrastructure is mine" | C3, C1 | Jon | | Clause, ownership record | none | |
| — | Tentative branch discarded or kept | C4 | **Undefined** | | termination `superseded`? | none | |

## Findings
| Id | Type | Finding | Bears on |
|---|---|---|---|
| W3-1 | X | **Classification before a diff exists.** P1 classifies "from observable facts (paths touched, dependency or schema diffs, budget), never the proposing agent". Most consequential choices are made at architect time, before any diff. The only facts then are what the architect *declares* the plan will do. So either the proposer's declaration is the input (contradicts P1's spirit) or classification waits for the diff (the work is already built when it parks, wasting it). | J2, T04; **new aspect**; D-02 |
| W3-2 | R | **No declared-effects field on a plan increment** to classify from, and **no declared-versus-actual check** at the queue that would catch an increment whose real diff has effects it did not declare (new dependency, new network egress, schema change). With that check, the proposer's declaration can be used early *because* it is verified later by plain code, which keeps P1 intact. | **new**; J2, J6; schema-dependent |
| W3-3 | U | **"Material" is not observable.** Step 0 of the class-7 procedure skips non-material choices "by observable facts (outcome, cost, risk)". Monthly hosting cost and a 15-minute delay are material, but neither is visible in a diff. Materiality needs the same declared-effects field, plus fact predicates in area records (W2-1). | J2 |
| W3-4 | U | **Who splits a straddling decision.** The class-7 proposal says "split into domain-pure parts if separable". Splitting is semantic, so a model does it; a model splitting a decision can also bury the user-owned part. Proposed rule: the split may only *add* user-owned items, never remove the original reservation (same asymmetry as the class-7 judge). | J2; D-02(b) |
| W3-5 | U | **Tentative work has no budget or depth limit.** P3 lets reversible reserved work proceed on a branch until Jon answers. With Jon away 14 hours, the orchestrator could build a lot on the wrong option. No cap on tentative work exists, and its cost is unreported. | J9; D-11 |
| W3-6 | C | **The architect plans blind to ownership.** Ownership and decision-rights records are "read by the harness, never loaded by an agent" [P elicitation E4]. So the architect proposes (b) without knowing that infrastructure and delivery time are not its call, and learns only from the park. A one-line "not yours here: customer-visible timing, spend, new hosted services" in the architect's brief (~50 tokens) would let it plan around reserved items and offer options instead. The cost is small; the saving is a wasted plan cycle and a parked branch. | **new**; J2, C2 |
| W3-7 | U | **Three questions for one choice.** Jon gets an ownership question, a behaviour question and possibly a budget decision for one architectural choice. The broker (W2-7) should group questions that share a decision into one card with the options laid out, still one question at a time [A §12]. | **new**; R-F |
| W3-8 | U | **What happens to the tentative branch** when Jon picks the other option: discarded, kept as a finding, or reported? The round-8 termination outcome `superseded` fits the record, but the end-of-work report must show the tentative work and its cost. | J9, J15 |

## What worked
- The ownership-first lookup handled the clear parts with no model call.
- P3's park blocked only dependent work: increments 4 and 5 (UI, permissions) continued.
- The unowned-area rule (ask one ownership question; answer becomes a record) means the same question never recurs [P class-7 §4].

## Proposed fixes ([N])
- **Declared effects on every plan increment** (W3-2): new dependencies, new services or resources, interfaces changed, schema or data changes, external effects, spend, customer-visible behaviour. C3 classifies from them early; C7 checks the actual diff against them (dependency manifest, schema files, network policy) and bounces an undeclared effect back to classification. The proposer declares; plain code classifies and verifies.
- **Architect sees a one-line "reserved here" list** for the areas of the work item (W3-6). Contents only, no clause text.
- **Tentative-work cap** (W3-5): a budget line on the work item for tentative branches, reported at the end.
