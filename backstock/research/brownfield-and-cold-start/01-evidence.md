# 01. Evidence: bringing an agent harness up on an existing repository, or an empty one

**Date:** 2026-12-11. Round R-I. External research; nothing here is agreed. **Read depth** is stated for every source. "Summary read" means I read a fetch-tool summary of the page or PDF, not every line myself; numbers from such reads are as the summary reported them and should be re-checked before a claim becomes load-bearing (the transfer screen of round R-G applies).
**Labels:** [E-H/M/L] evidence strength for the use made of it here; [R] project or vendor document; [I] inference.

## 1. Repository instruction files (AGENTS.md, CLAUDE.md, copilot-instructions and similar)
| Finding | Source and read depth | Strength |
|---|---|---|
| Context files are now the most common configuration mechanism in repositories that configure coding agents: 4,854 files in 2,631 of 2,923 such repositories (about 90%); CLAUDE.md 34%, AGENTS.md 32%, copilot-instructions 29% of files; 18% of repositories use AGENTS.md alone; CLAUDE.md often points to AGENTS.md (311 of 518 reference pairs) | Galster, Mohsenimofidi, Lulla, Abubakar, Treude, Baltes, arXiv 2602.14690v3 (AIware 2026). Summary read | E-M for prevalence (open-source GitHub snapshot, presence not use) |
| Content of 332 hand-labelled Claude Code files: testing 75%, implementation details 70%, architecture 68%, development process 63%, build and run 62%, system overview 59%; security 14.5%, performance 14.5%, UI/UX 8.7%, project management 5.4% | Chatlatanagulchai et al., "Agent READMEs: an empirical study of context files for agentic coding", arXiv 2511.12884v1. Summary read (first 100k of 120k characters) | E-M |
| The files change often and mostly by addition: 67% of Claude Code files changed in several commits; median gap between updates about one day; deletions small. The authors flag stale build commands after refactors and propose a linter; no measured staleness rate | Same, summary read | E-M for churn, E-L for staleness (named, not measured) |
| In a 10,000-repository sample only 5% had any context file; of 155 AGENTS.md files half were never changed after creation; sections most often hold conventions, contribution guidelines, architecture and build commands; five writing styles (descriptive, prescriptive, prohibitive, explanatory, conditional) | "Context engineering for AI agents in open-source software", arXiv 2510.21413v4. Summary read | E-M (preliminary, the authors say so) |
| Context files show no significant correctness gain and raise cost by about 20% (LLM-generated) or up to 19% (developer-written); agents do follow them; the authors recommend only non-standard practices | Gloaguen et al., arXiv 2602.11988; read about 100k of 120k characters in an earlier round ([gap-research/round2-a](../gap-research/round2-a-context-and-enforcement-deep-read.md)) plus a second small study (arXiv 2607.27250, full text, 288 runs, no effect, underpowered) | E-M that generic overview context does not help; E-L about project-specific mandatory constraints |

**What this means for ingestion [I].** A typical found instruction file is a mix of four things: facts the harness could derive (build and test commands, layout), conventions (prescriptive and prohibitive lines), restated enforcement (rules CI already checks), and product description. It is rarely about security, performance or UI, which are exactly the user-owned areas elicitation has to cover anyway. It is edited mostly by addition, so it accretes and goes stale silently. The always-loaded file is the status quo TurboGoost has to beat on per-request context.

## 2. Recovering requirements and business rules from existing code
| Finding | Source and read depth | Strength |
|---|---|---|
| Use-case recovery from code (nine Java projects, 232 user-goal and 324 sub-function use cases; GPT-5, GPT-5 mini, DeepSeek-V3.2): user-goal omission rates average 49% to 64%; user-goal name accuracy 35% to 43%; sub-function omission about 34%. Failure modes: wrong granularity (over-generating trivial functions, then merging 19 into one), confusing user and developer actors, misreading domain workflows, weaker on deep multi-module code | UCRBench, arXiv 2512.13360v1. Summary read | E-M (benchmark, one language) |
| Reverse-engineering user stories from small C++ snippets: BERTScore F1 about 0.83 to 0.88 below 100 lines, falling to about 0.75 to 0.78 at 200 to 350 lines; one example in the prompt lets an 8B model match a 70B one | arXiv 2509.19587v1. Summary read | E-L for transfer (competitive-programming snippets, similarity metric not correctness) |
| Enterprise pipeline recovering business rules from 39 repositories: mostly deterministic static analysis (syntax trees, pattern matching, schema diffs) with a model for translation and synthesis; 1,612 rules from 14 services (10 to 187 per service); each rule carries id, source file and line, corroborating tests, confidence, linked journeys and named assumptions; humans set scope and decide only escalated conflicts, budgeted at about one hour per service; independent check: 115 rules matched to rules developers cited in production-defect triage, with no precision or recall reported. Misses runtime-only behaviour (injection, reflection) and rules outside application code (stored procedures, triggers, message routing). Conflicts ranked tests over business rules over journeys | "From code to requirements: agentic reverse engineering of business rules at enterprise scale", arXiv 2609.22719. Summary read | E-L to E-M (industry report, single organization, no precision figures) |

**What this means [I].** Recovered behaviour is useful as a draft and as recommendations, not as an inventory to confirm item by item: omission is high (a third to two thirds), and the volume (dozens to hundreds of rules per service) would swamp an owner asked about each. The enterprise case's shape (deterministic extraction first, model for wording, provenance per rule, human asked only on escalation) is the same shape TurboGoost already proposes for decisions (model-slots ladder).

## 3. Convention mining and learned best practices
| Finding | Source and read depth | Strength |
|---|---|---|
| Naturalize learns a codebase's own naming and formatting conventions statistically and suggests them; accepted suggestions in real projects | Allamanis, Barr, Bird, Sutton, "Learning natural coding conventions", FSE 2014, arXiv 1402.4182. Abstract and known result, not re-read this round | E-M that conventions are minable from the code itself |
| Google's AutoCommenter flags best-practice violations in review, sourced from curated style guides and from reviewer comments that link a best-practice URL (about 800k examples); useful ratio plateaued near 54% (60% in a rater study); 80% of early comments landed on unmodified lines until filtered; the top 85 of 330 practices produce 90% of comments; 66% of the top 50 practices are beyond what linters can check; subjective or context-dependent guidelines and long documents produced unhelpful comments; trivial correct comments had net negative value; suppression by list shipped faster than retraining | Vijayvergiya et al., arXiv 2405.13565v1 (AIware 2024). Summary read | E-M (one large organization) |

**What this means [I].** A found convention can be checked against the code before anyone is asked: a stated rule that the code mostly violates is stale or aspirational, and a rule the code always follows but nobody wrote down is a candidate. Only a minority of useful practices can become deterministic checks; the rest stay advisory lines. Checks must speak only about changed code.

## 4. Codebase mapping and architecture recovery
| Finding | Source and read depth | Strength |
|---|---|---|
| Nine automated architecture-recovery techniques against hand-built ground truths on eight systems: "the overall accuracy is low for all recovery techniques"; best file-level MoJoFM about 41 (Hadoop) to 77 (ArchStudio); symbol dependencies beat include dependencies | Lutellier, Garcia et al., ICSE 2015 / TSE 2017 (core.ac.uk copy). Summary read of 100k of 107k characters | E-M |
| CodeWiki builds a dependency graph from syntax trees, partitions it recursively into a feature-oriented module tree and documents leaves with sub-agents; rubric coverage 68.8% against DeepWiki 64.1% on seven repositories; much weaker on C and C++; rubrics model-generated and not fully human-checked | arXiv 2510.24428v5. Summary read | E-L (model-judged) |

**What this means [I].** An automatically derived area map will disagree with the owner's mental map a third or more of the time. So areas must be cheap to correct, coarse at first, named in the owner's terms, and owned by the Plan (the agent side) for their path predicates, as the walkthrough round's area record already proposes.

## 5. Code ownership signals
| Finding | Source and read depth | Strength |
|---|---|---|
| CODEOWNERS in the 10,000 most-starred repositories: 6.75% adoption; median two rules; coverage bimodal (10% or less, or 90% or more, of files); strict review adherence 19% to 42%; 79% of listed owners are not among the top 100 contributors; about 4% of files had syntax or path errors | Lulla, Kula, Treude, arXiv 2512.05551v1. Summary read | E-M |
| Ownership is measured in the literature from commit shares (Bird et al.: major contributor over 5%); higher ownership correlates with fewer failures, but a replication found ownership metrics add little beyond size, churn and complexity; only 9 of 79 studies shared data | arXiv 2405.15665 (SLR and replication). Summary read of 100k of 120k characters | E-M |

**What this means [I].** Who wrote the code and who is listed as reviewer are signals of maintenance, not of who owns a decision domain in the agreed sense (who is "responsible for and needs to judge", Jon's words, principles section 11). They may inform a recommended owner; they cannot assign one. A path with no CODEOWNERS entry is silently unowned, the hazard the class-7 proposal already names.

## 6. Incremental adoption without a freeze
| Finding | Source and read depth | Strength |
|---|---|---|
| Google's static analysis: results shown in code review only on the code being changed; a check becomes a compile error only after existing instances are fixed; checks are disabled if more than 10% of results are marked not useful; 74% of compile-time findings judged real problems versus 21% of findings on checked-in code; of 9,473 FindBugs warnings in a fix-it, 16% were fixed | Sadowski et al., "Lessons from building static analysis tools at Google", CACM 2018. Summary read | E-H as practice at scale, E-M for transfer |
| Baseline or ratchet files (record existing violations, fail only on new ones) are common lint practice (detekt baselines, ESLint bulk suppressions, betterer) | Known practice, not re-read this round | E-L as cited here |
| Spec Kit's guide for existing projects: initialise without rewriting or inferring specs; write the constitution only from principles already true or agreed, grounded in README, decisions, contribution guide and CI; do not invent standards to fill the template; specify one bounded first change, not the whole system; whole-system inventory only if it is itself the deliverable | github.github.com/spec-kit guide "Adopting Spec Kit in an existing project". Summary read | R (vendor guidance, unmeasured) |
| Kiro generates three "foundation" steering files (product, tech, structure) from a repository and loads files by mode (always, file match, manual, description match); recommends reviewing steering changes like code | kiro.dev/docs/steering. Summary read | R (vendor, unmeasured); E-M that load classes exist in practice (already in record-schema precedents) |
| Characterization tests pin current behaviour before change (Feathers); practitioners now recommend them as the way agents enter legacy code | Wikipedia "Characterization test" and practitioner posts in search results; not read in full | E-L |

**What this means [I].** Every precedent that works adopts per change, not per system: findings on changed code only, gates only after the backlog is cleared or baselined, specs for the next change only. None freezes the repository for an up-front inventory.

## 7. Found instruction text as an attack surface
| Finding | Source and read depth | Strength |
|---|---|---|
| "Rules file backdoor": hidden Unicode and crafted text in agent rule files (Cursor, Copilot) steer generated code without visible trace; the files travel with forks and templates | Pillar Security disclosure, March 2025, as reported by The Hacker News and others. Search-result summaries only, not read in full | E-M that the attack class exists |
| Some harnesses load project context files before or regardless of a project trust gate (Pi: settings and extensions wait for trust, context files load regardless) | Earlier round, [base-harness-field-comparison/02](../base-harness-field-comparison/02-capability-matrix.md) | R |

**What this means [I].** Found instruction files are untrusted input, the same class as ticket text (proposed D-42). They should pass a deterministic screen (invisible characters, instructions that grant capability or authority) before any model reads them, and their statements should reach authority only through an owner.

## 8. What earlier TurboGoost rounds already provide (not new evidence)
- Records, taint and the writer table (R-A); area records between Jon's terms and paths (R-B rank 2); one shared scope resolver and act points (R-C); five-layer decision ladder (R-D); tokens-to-locate and the pilot on replayed commits (R-E, D-51); grill-me rounds, coverage conditions, risk tiers for readiness (R-F, D-58); gap finder with "repository areas filtered to user-owned matters" as a brownfield reference set (gap-finder proposal G2 layer 5).
- Concord: authority by location plus reviewed route, cite by revision and hash, derive facts at their owner, bounded boot packet, CI over prose (CD-0069) ([concord-best-parts](../concord-best-parts/concord-best-parts-ranked.md), approved as elements).

## 9. What no source answers
- No study measures how much of a found instruction file is stale, contradicted by the code, or already enforced elsewhere. (Proposed experiment E12 measures it on Jon's repository.)
- No study compares "adopt per area on first touch" with "inventory first" for agent harnesses.
- No study measures owner time to confirm recovered rules in bulk versus singly.

## Sources
- arXiv 2602.14690v3: https://arxiv.org/html/2602.14690v3
- arXiv 2511.12884v1: https://arxiv.org/html/2511.12884v1
- arXiv 2510.21413v4: https://arxiv.org/html/2510.21413v4
- UCRBench arXiv 2512.13360v1: https://arxiv.org/html/2512.13360v1
- arXiv 2509.19587v1: https://arxiv.org/html/2509.19587v1
- arXiv 2609.22719: https://arxiv.org/pdf/2609.22719
- Naturalize arXiv 1402.4182: https://arxiv.org/pdf/1402.4182
- AutoCommenter arXiv 2405.13565v1: https://arxiv.org/html/2405.13565v1
- Architecture recovery comparison: https://core.ac.uk/download/144148508.pdf
- CodeWiki arXiv 2510.24428v5: https://arxiv.org/html/2510.24428v5
- CODEOWNERS arXiv 2512.05551v1: https://arxiv.org/html/2512.05551v1
- Ownership SLR and replication arXiv 2405.15665: https://arxiv.org/pdf/2405.15665
- Lessons from building static analysis tools at Google (CACM): https://cacm.acm.org/?p=95791
- Spec Kit, existing projects: https://github.github.com/spec-kit/guides/existing-projects.html
- Kiro steering: https://kiro.dev/docs/steering/
- Rules file backdoor: https://pillar.security/blog/new-vulnerability-in-github-copilot-and-cursor-how-hackers-can-weaponize-code-agents and https://thehackernews.com/2025/03/new-rules-file-backdoor-attack-lets.html
- Characterization test: https://en.wikipedia.org/wiki/Characterization_test
