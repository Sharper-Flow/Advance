# TurboGoost map at a glance

**Version:** v2 (glance), 2026-12-13. **Visual:** [architecture-map-at-a-glance.html](architecture-map-at-a-glance.html). Full map: [architecture-map.md](architecture-map.md).

One screen per idea. Theoretical only: no technology is selected. Tags: A = you agreed, P = proposal awaiting you, H = hypothesis, O = open, R = under revision. The full map is architecture-map.md (v1.1).

**North star:** The agent works on the problem; the harness manages what the agent needs to know. Leading measure: the smallest context any model sees at once.

## Agreed [A]
- **Two kinds of ownership.** You govern the Intent Contract; agents govern the Engineering Plan. Who decides a thing depends on who owns its domain. _(§5, §11)_
- **Semantic organization is the second principle.** Naming, grouping and hierarchy carry meaning. Your note: they are "EVERYTHING"; only what most agents should not see is kept apart from the code. _(§13, D-01)_
- **Builders see the clause and your confirmed examples, never the tests.** Hidden tests live in a protected place, one hidden case per critical clause. _(§13, D-86)_
- **Agents run on your machine, hooks only.** No separate sandbox. Guarantees are stated for that level. _(§13, D-14)_
- **Only you start work**_(§13, D-72)_
- **The gate and hidden tests run as a scripted CI step on your machine, before a local merge.** Your words: "as ci on the machine (pre local merge) , scripted". _(§13, D-97)_
- **The host enforces branch protection.** So it can be a backstop. _(§13, D-75)_
- **No pilot yet.** Design stays theoretical; experiments are not run. _(§13, D-18)_
- **Simple and fast is best.** Where two designs meet the same agreed guarantee, take the simpler and faster. _(§13, D-99)_
- **Code as orchestration, and it needs to be dynamic.** Your words, 2026-12-12. Not a fixed pipeline. What that means is being worked out in another thread. _(§1)_
- **Concord is not the base.** You said it is too often rigidly workflow-done. Recorded only; omp.sh remains the working assumption. _(§1, §11)_
- **Merges go through one serialized, test-gated queue run by plain code.** Approved earlier with the sixteen-piece skeleton. _(§9, §10)_
- **omp.sh is the assumed base, not a commitment.** Your words: omp.sh is based on pi, so Pi extensions and our own can be used. Route work goes on omp's eval first; a Pi package only if eval cannot carry it. _(§11, §13 D-131)_
- **Outside providers are fine; telemetry off where possible.** Your words: "pretty open" (Voyage AI embeddings named). Which services is engineering, reported. _(§13 D-117)_
- **"Smallest complete change" is the lean rule, and it is advisory.** Delivered where relevant, not part of the always-on load. _(§13 D-132)_

## Layers
- **L1 Governance** [A]: Three decision domains: human judgment, agent judgment, established constraints. Five independent dimensions.
- **L2 Intent Contract and Engineering Plan** [A]: Yours versus the agents'. Agents propose amendments; you approve.
- **L3 Information and stores** [A + P]: Records carry authority, durability, enforcement, scope. Proposed home: in or beside the code, with only the hidden set kept apart.
- **L4 Just-in-time context** [A + P]: The harness builds a small brief per task; the agent works in a fresh context. A code map would be asked first.
- **L5 Orchestration as code** [R]: Direction agreed, and it must be dynamic. Current design is being reviewed for fixed step sequences.
- **L6 Verification and learning** [A + H]: Independent acceptance, evidence, promotion gate, measurement.
- **Cross-cutting: enforcement; budgets and observability** [A + P]: Hooks-only level; a gate account owning hidden tests and main (proposal).

## Proposed, not approved [P]
- **Structure as a design driver, default home beside the code.** Records become well-named files; scope is a folder; a separate store holds only hidden tests, gate, canaries, logs and run state. May cut the area-record store and part of the record envelope. Needs a check: agents can write repo files on your account, so protection rests on the gate refusing protected paths. _(D-101 to D-105)_
- **Code map for agents.** Derived from the repository, rebuilt after each merge, queried by the harness first, returns file-and-line pointers under a size cap. Lean: a thin core of our own with graphify as a pluggable resolver. Not a decision. _(D-101, D-105)_
- **One gate account.** One extra OS user owns the gate script, hidden tests, clean clone, log and main. Cannot protect your own files or credentials; fails if your account has passwordless sudo. _(D-100)_
- **Simplicity cuts.** Cut: three-account scheme, model-call gateway, trusted snapshots, per-run tokens, epoch refs. Merge four duplicate pieces. Defer six items until evidence appears. _(plan Part 4a)_
- **Dynamic orchestration review.** Review of the design against fixed step sequences (separate thread). Marked under revision, not waiting on it. _(new thread)_
- **Needs inventory and omp evidence.** 192 needs and a checklist B1 to B16 to measure any base against. omp states 11 of 16; its hooks see arguments, not shell effects; defaults lean open; Windows is supported. Pi packages stacked add about 60% to omp's starting load. Code map on omp: lean is name-level map from us plus the language server for exact answers. Open: your OS (D-115), the checklist (D-128). _(D-115, D-128 to D-130)_

## Hypotheses and open
- **Hypotheses.** Semantic organization lowers cost to locate things; graph retrieval; verifier independence (fresh context vs different model) are all unproven. Pilot-dependent proof is deferred by "No pilot yet".
- **Open.** About 135 numbered decisions. 60 are yours: intent, authority, risk you accept, what you see. 39 are engineering the agents decide and report. 10 are parked by "No pilot yet". 9 are moot. Details: decisions-for-jon.md, tracker section 12.

## What changed since map v0.9
- Your card answers D-01, D-14, D-18, D-32/D-86, D-72, D-75; typed answers D-97, D-99 and the simple-and-fast preference.
- Hooks-only analysis, the gate account, the simplicity lens (plan Part 4a).
- Your naming, grouping and hierarchy note; placement beside the code; the code-map proposals.
- Second-walkthrough merges and cuts (R-H).
- Your 2026-12-12 statements on Concord and on dynamic orchestration.
- Your answers on outside providers, the advisory lean rule, eval first and prompt size (2026-12-12/13); the needs inventory, omp capability inventory, code map on omp and Pi package audit.
