# Gap research 05: transfer, structure measures, harness evolution, Jev, Concord, recoverability

Date: 2026-12-11. Scope: Q15, Q16, Q17, Q18, Q20, Q21. Labels: [AGREED] = principles-and-decisions.md; [HYPOTHESIS] = architectural-hypotheses.md; [EXTERNAL EVIDENCE] = sources below. Nothing here is promoted to an agreement. Access note: page text was read through the fetch tool (some returned stored copies, retrieval dates given by the tool, 2026-10 to 2026-12). Several fetches covered only abstracts; this is flagged per item. Full-text audit is still owed (see research-synthesis "validation agenda").

## Q15. Which research claims transfer to professional software engineering?

**Evidence**
- METR RCT (arXiv 2507.09089, July 2025, primary/preprint; fetched). 16 experienced open-source developers, 246 real issues on mature repositories they knew, mainly Cursor Pro with Claude 3.5/3.7 Sonnet. Result: AI-allowed tasks took about 19% longer, although developers forecast a 24% speedup and afterwards believed about 20%. Authors list 5 of 21 factors as contributing (over-optimism, repo familiarity, large complex codebases, low AI reliability with under 44% of generations accepted, missing implicit context) and say results do not show AI fails generally. [EXTERNAL EVIDENCE]
- SWE-bench validity. "SWE-bench+" (arXiv 2410.06992; abstract only): 32.67% of one agent's successful patches involved solution leakage in the issue text and 31.08% were suspect due to weak tests; filtering dropped resolve rate 12.47% to 3.97%. "Are Solved Issues Really Solved Correctly?" (arXiv 2503.15223; fetched summary): on SWE-bench Verified, running all developer tests flags 7.8% of plausible patches as incorrect; differential testing flags 29.6% as behaving differently from the oracle, about 11% estimated incorrect, inflating resolve rate by roughly 6 points. Authors' caveats: small manual sample, mostly one annotator, one test-generating model, 66% of sampled suspicious patches had uncertain correctness because issues were under-specified.
- SWE-bench Pro (arXiv 2509.16941v2; fetched): 1,865 tasks, 41 repos; public (731), commercial/private (276), held-out (858). Contamination mitigation: copyleft repos plus private commercial codebases. Top models about 43.6% public but under 20% (best 17.8%) on commercial vs over 70% on Verified. Caveats: uneven language coverage, fail2pass/pass2pass tests can reject valid alternatives. Author-reported; independent replication not checked.
- MAST (arXiv 2503.13657; abstract page fetched): taxonomy of 14 failure modes in 3 groups (system design, inter-agent misalignment, task verification), built from 150 traces, inter-annotator kappa 0.88, dataset 1600+ annotated traces, 7 frameworks; versions Mar/Apr/Oct 2025. LLM-judge annotator reported high agreement; I did not read the figures. Failure percentages and per-framework results not verified.
- OpenAI "Why we no longer evaluate SWE-bench Verified": surfaced by search; fetch failed, so NOT verified and not relied on.
- Jev-in-agents cost studies (see Q18) are further professional-transfer cautions: 21 mostly easy held-out tasks.

**Confidence.** High that benchmark pass rates overstate professional capability and need contamination/test-strength controls (several independent papers, consistent direction). Medium on the METR magnitude: one small RCT, early-2025 models and tools, experts on their own repos; the authors themselves disclaim generality. Low on MAST percentages (not read). Counter-evidence/poor transfer: METR population (experienced maintainers) is unlike teams on unfamiliar code; later models may differ; benchmarks are Python-heavy; maintainer-written issues differ from vague professional requests.

**Bearing.** Supports [AGREED] "research relevance, maturity and effectiveness are different judgments" and the synthesis rule to log accepted outcomes and cost of all attempts. Supports [HYPOTHESIS] H09 (tests can be weak; second agent not independent) and H03 (extra agents add failure surface, MAST). Nothing contradicts agreements.

**Decision for Jon.** Which transfer-screen (e.g. checklist below) the project applies before any external claim influences a decision; whether to run in-house evaluations on his own repositories instead.

## Q16. Neutral catalogue of structure / semantic-distance measures vs agent navigation

**Statement of limits.** None of the items below is identified as Jon's recalled "proximity metric". I make no guess. The archived transcript shows an earlier assistant also found no confirmed definition (TRANSCRIPT.md around line 5160). This is a catalogue only.

**Candidate measures and evidence**
- Graph-hop distance (arXiv 2610.33958v1, abstract via mirror; fetched): shortest code-graph path from issue-mentioned code to gold-patch code. On SWE-bench Verified with ten small open-weight models (about 79k episodes), each extra hop multiplies localization odds by roughly 0.50-0.67. Graph tools help mostly at hop 0-1 and most for 1.7-4B models (17-21 points), little at 32B (4-5 points); agents chain expansions in 12-14% of episodes. Small models hold a mostly one-hop lexical picture. Single benchmark, small models.
- RepoNav (arXiv 2609.08355; fetched): file-centred scaffold (symbols, anchors). Function Acc@5 0.484 to 0.557 on LocBench (560 Python instances), more trace tokens (62.4k vs 31.7k). Localization/QA only, Python only.
- CodeStruct (arXiv 2604.05407, ACL 2026; abstract): AST-entity read/edit actions; SWE-bench Verified pass@1 +1.2-5.0%, tokens down 12-38% for most models; GPT-5-nano +20.8%. These are interface changes, not structure measures of the code.
- Deterministic anchoring (arXiv 2606.26979; fetched): injected call/inheritance comments raise Func@5 by 2.2 points (Lite) and 1.2 (Verified), halve run variance on Lite; dense data/config edges add tokens (+19%) with no gain. One agent, Python, 1-2 hop faults.
- Classical human-oriented measures, named without fresh verification of results: coupling/cohesion (CK-style), cyclomatic complexity, cognitive complexity (empirical validation vs human comprehension: arXiv 2007.12520, surfaced by search, not read), module/dependency-graph centrality, repo-map/PageRank-style maps (e.g. RepoGraph arXiv 2410.14684, surfaced only). These were validated, if at all, on human comprehension; agent validity is largely untested.
- Line count / physical locality: no source found that shows they predict agent success; the evidence found points to symbol/graph structure and tool interface as the operative variables.

**Confidence.** Medium that retrieval/navigation structure measurably helps localization, especially for smaller models; low that any single measure predicts maintenance success (localization is not safe change; results are on SWE-bench-style Python; 32B models gain little).

**Bearing.** Consistent with [AGREED] that line count, file count or proximity alone do not guarantee comprehension (validate claims). Supports [HYPOTHESIS] H08 partly (explicit relationships help localization) while not testing "future maintenance". Model-size dependence cautions against a measure fixed for all models.

**Decision for Jon.** Whether to supply his recalled measure before any test; which fresh-agent tasks (localization vs safe edit) count as the outcome.

## Q17. Cross-task harness evolution without forgetting

**Evidence**
- Can Coding Agents Sustain Continual Evolution without Forgetting? (arXiv 2611.03219; abstract-level, fetched): sequential evolution on SWE-Bench Verified then SWT-Bench or FeatureBench; Meta-Harness fell from 94.0% to 32.0% on SWE-Bench after FeatureBench evolution; 87.1% of pass-to-fail cases were verification conflicts. Small samples (30-50 tasks), one model, own reimplementation. Directly relevant: verification logic is the thing that regresses.
- EvoHarnessBench (arXiv 2609.04280; partial read): harness expansion alone causes forgetting (backward-transfer drops up to 46.4%); retention and adaptation can trade off.
- Self-Evolving Agent Harness (arXiv 2610.18813; mostly theory, fetched): admission rule using fresh independent validation data, retention bounded by per-round regression budgets, evaluator kept outside the editable surface; reports no held-out regression experiment of its own and says search-time checks lack the assumed independence.
- Darwin Godel Machine (arXiv 2505.22954; abstract only): archive-based open-ended self-modification; SWE-bench 20.0 to 50.0%, Polyglot 14.2 to 30.7%; sandboxing and human oversight. Abstract says nothing on forgetting, cost, or reward hacking; not read beyond abstract.
- ADAS (arXiv 2408.08435; abstract only): meta-agent programs agents into an archive; authors claim transfer across domains and models.
- Voyager (arXiv 2305.16291; abstract only): growing executable skill library; authors claim it "alleviates catastrophic forgetting", but the abstract gives no supporting data; Minecraft, not software.
- ACE (arXiv 2510.04618, ICLR 2026; abstract): incremental delta-updates to a context playbook to avoid brevity bias and collapse; +10.6% agents, +8.6% finance; limitations not stated on page. This is context evolution, not harness-code evolution.

**Confidence.** Medium that cross-task regression is real and that verification/acceptance components are the vulnerable part (two independent-ish benchmark papers agree; both small or novel). Low on any specific mitigation: archives and skill libraries (DGM, Voyager) are claimed, not shown, to preserve prior capability in software engineering. Transfer caveat: benchmarks, not professional pipelines.

**Bearing.** Supports [HYPOTHESIS] H10 (separate promotion process; optimization can regress or target the evaluator) and [AGREED] protection of acceptance/security controls from agent self-modification. Cautions on H01 (adaptation within a task is a different regime from cross-task).

**Decision for Jon.** Whether acceptance/verification components are immutable to harness evolution; regression-set composition and rollback authority.

## Q18. What is "Jev"?

**Identified: a public, commercial thing.** Jev is a "System One" typed decision model from TypeSafe AI (per arXiv 2609.37647, fetched): it does not generate text; it answers typed questions via Choice (up to 255 options), Score, or Noul (probability for a yes/no statement). Size, architecture and training data are not public; evaluated version jev-1.13.0, priced at US$0.042 per million input tokens. I assume this is what Jon means, but cannot confirm that; the user must confirm. Independent-looking evaluations (all arXiv, some by apparent third parties; vendor relationship not checked):
- Benchmark (2609.37647): strong on short classification (e.g. IMDB 96.5%), calibrated Choice probabilities (ECE 0.028), weak on sequential tasks (ALFWorld 35.1% vs Qwen 54.5%).
- Good Judgment, Bad Advice (2610.24649): as controller for a Claude agent on 21 Terminal-Bench tasks (315 trials), Jev raised cost per attempt 19% with identical 73.0% pass rate; ranked finish requests (AUROC 0.78) but miscalibrated; never chose to abandon.
- When Jev Helps and Hurts (2611.39088): delegating bounded decisions narrows gaps for some hosts (ALFWorld 79.85% to 97.01% with combination) but reverses for others (SpreadsheetBench 87.86% to 81.07% on a stronger host); gains often come from workflow changes.
- Fast Models, Slow Evidence (2610.02267): Jev beats an open-weight System-1 model on 9 of 11 decision points; recommended for tool selection, injection screening of tool outputs, groundedness; not for routing or as only safety gate; first version of the paper had self-found errors.
Other "decision model/policy framework" surveys: not pursued (not clearly related).

**Confidence.** High that Jev exists and is a vendor model; medium that agent-harness benefits are unproven (small, one-model studies; mixed or negative cost results); low on generalization to software engineering.

**Bearing.** Relevant to [AGREED] separate research track and [HYPOTHESIS] H07 (cheap selector may increase downstream errors; evidence is consistent with that caution, and shows it may add cost with no success gain). Matches the open-question condition "specific bounded decision and measured benefit".

**Decision for Jon.** Confirm Jev is the intended referent; whether a closed, hosted model is acceptable in a harness (model-agnostic principle); which bounded decision to test first.

## Q20. Concord

**Identified candidate (needs confirmation).** The archived conversation reports an assistant inspecting github.com/Sharper-Flow/concord and treating it as "your Concord repo" (TRANSCRIPT.md lines 152-184). I fetched it: public, MIT, 1,898 commits on main (2 stars, 0 forks), "local coordination engine for AI coding agents": typed durable workflow, intake into Change/Fix/Research/Removal types, a work contract recording agreed scope, required review/verification evidence before completion, OpenCode hosts agents, Linear for planning, trust boundary is the local workstation; it records but does not run tests or verify reviewer identity. It is a single maintained repository, not a published study, so no independent evidence of effectiveness exists. Whether this is the Concord Jon means: unverified.

**Neutral comparison criteria (sourced from this research, not Jon's)**
1. Accepted-change outcomes: acceptance rate, escaped defects, rework (professional-transfer lens, Q15; validity of tests per SWE-bench critiques).
2. All-attempt cost per accepted change, including zero-acceptance runs (synthesis agenda).
3. Failure taxonomy coverage: which MAST categories (design, misalignment, verification) each system detects.
4. Verification independence: who runs tests, who attests (Concord records evidence only).
5. Adaptation under discovery: replan within a task vs fixed workflow type.
6. Regression behaviour of any workflow/harness change (Q17).
7. Trust boundary and enforcement locus (H02).
Compare against matched baselines (single agent, fixed workflow). [AGREED] says evaluate after operating model and criteria exist; no redesign authorized.

**Confidence.** Medium on repository facts (one fetch, no date visible); low on effectiveness.

**Decision for Jon.** Confirm identity; when comparison starts; which criteria are in.

## Q21. Recoverability (GAPS.csv, 18 entries)

Research cannot recover the 16 unavailable original ChatGPT-sandbox files (zips and md/csv under sandbox:/mnt/data/...) or the live Project Sources. Entries with derivative material in the archive:
- Visible discussion retained in the conversation transcript, derivatives only (not replacements): canonical-knowledge zip, complete-conversation zip, resume-checklist, foundational-addendum, organized-package zip, organized-with-handoff zip, project-sources-ready zip, living-notes-updated, research-notes-2026-12-08-updated, deep-research-round, evidence-ledger csv, fourteen-criterion-expansion, open-questions-2026-12-08.
- Earlier originals recovered but latest claimed revision unavailable: agentic-engineering-living-notes.md, agentic-engineering-research-notes-2026-12-08.md (under 01-research-and-history/01-current-project-sources/).
- Instruction text recovered, original file unavailable: TurboGoost-project-instructions.md (recovered-text/project-instructions-from-conversation.md).
- No recoverable material: shared ChatGPT Project Sources (not accessible); the assistant-claimed 37 entries and 22/40/41/46-file packages (counts only).
Only Jon, by re-exporting from ChatGPT, can supply originals.

## Candidate answers to test (not decisions)
- Q15: apply a transfer screen (population, task realism, test strength, contamination control, replication, model vintage) before citing; prefer private/held-out and in-house tasks.
- Q16: test several measures (hop distance, coupling, symbol discoverability, line count) against fresh-agent localization and safe-edit success across model sizes; include Jon's metric when supplied.
- Q17: gate any harness change on a frozen cross-task regression set with fresh validation, keep acceptance/verification code outside the editable surface, require rollback.
- Q18: test Jev only on one bounded decision (e.g. tool-output injection screening) with a deterministic and a small-LLM baseline, reporting total cost per accepted outcome.
- Q20: run the seven criteria against Concord and a plain single-agent baseline on matched tasks.
- Q21: ask Jon to re-export the 16 files, or accept the derivative record.

## Sources (URL; type; date as shown)
- https://arxiv.org/pdf/2507.09089 METR RCT; preprint; 2025-07
- https://arxiv.org/pdf/2410.06992v1 SWE-bench+; preprint (abstract); 2024-10
- https://arxiv.org/html/2503.15223v2 solved-issues study; preprint; 2025
- https://arxiv.org/html/2509.16941v2 SWE-bench Pro; preprint; 2025-09
- https://arxiv.org/abs/2503.13657 MAST; preprint; v3 2025-10
- https://arxiv.org/pdf/2609.08355 RepoNav; preprint
- https://arxiv.org/abs/2604.05407 CodeStruct; ACL 2026 (abstract)
- https://arxiv.org/pdf/2606.26979 deterministic anchoring; preprint
- https://deeplearn.org/arxiv/856072/how-do-small-coding-agents-use-code-graphs-and-embeddings (mirror of arXiv 2610.33958)
- https://arxiv.org/pdf/2611.03219 continual evolution; preprint
- https://arxiv.org/pdf/2609.04280 EvoHarnessBench; preprint
- https://arxiv.org/pdf/2610.18813 Self-Evolving Agent Harness; preprint
- https://arxiv.org/abs/2505.22954 DGM; ICLR 2026
- https://arxiv.org/abs/2408.08435 ADAS; preprint
- https://arxiv.org/abs/2305.16291 Voyager; preprint
- https://arxiv.org/abs/2510.04618 ACE; ICLR 2026
- https://arxiv.org/pdf/2609.37647, 2610.24649, 2611.39088, 2610.02267 Jev papers; preprints
- https://github.com/Sharper-Flow/concord repository; 2026
- Surfaced by search, not read: https://arxiv.org/abs/2007.12520 (cognitive complexity validation), https://arxiv.org/pdf/2410.14684 (RepoGraph), OpenAI SWE-bench Verified retirement page (fetch failed).
