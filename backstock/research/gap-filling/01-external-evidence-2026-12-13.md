# 01. External evidence for the uncovered gaps (2026-12-13)

**Status: external evidence [E] with confidence grades, plus my inference [I] where marked.** Nothing here is an agreement, a proposal or a selection. Read for the gap-filling round asked by Jon ("Research how to best fill in all gaps", cmsg_01NLY134FkEfRrBkaroxA9bgMArYc9SQrSv4YXYAe99jVe). The options built on this evidence are in [core/open-questions/gap-filling-options-2026-12-13.md](../../../core/open-questions/gap-filling-options-2026-12-13.md).

Grades: **H** primary source or replicated; **M** one solid study or official documentation; **L** single small study, vendor or practitioner post. "Read" means the page was fetched and summarized this round; "cited" means only seen through another source.

## E1. Model payment and provider terms (bears on D-118, needs 16.5)
- **Anthropic does not allow Claude subscription sign-in (Free, Pro, Max, Ultra) in third-party harnesses.** Claude Code's legal page: OAuth is "designed to support ordinary use of Claude Code and other native Anthropic applications"; developers building on Claude, including with the Agent SDK, "should use API key authentication"; Anthropic does not permit routing requests "through Free, Pro, Max, or Ultra plan credentials". It also reserves enforcement "without prior notice". [E H, read: code.claude.com/docs/en/legal-and-compliance]
- Reported enforcement history: the ban was clarified and enforced from February 2026 against third-party harnesses (OpenClaw and others). [E M, press, cited: The Register 2026-02-20, VentureBeat]
- **From 2026-06-15, programmatic use (Agent SDK, headless `claude -p`, third-party tools) draws on a separate monthly credit equal to the subscription fee, then API rates if "extra usage" is on, otherwise it stops; unused credit does not roll over.** Interactive Claude Code stays on the subscription. [E M, read: The Register 2026-05-14]
- **Inference [I]:** omp is a third-party harness. Driving Claude models from omp with a Claude subscription login is outside Anthropic's terms; an Anthropic API key (pay per token) or a cloud provider is the permitted route. Other providers' terms (for example OpenAI subscription use in third-party tools) were **not checked** this round. This makes D-118 more than a preference: it decides whether omp + Claude is even an allowed pairing for Jon, and what a run costs.

## E2. Jon editing alongside agents (needs 16.10, D-133)
- Three families of concurrency control for a human and an agent on one working tree: take turns (lock), isolate (one git worktree per writer, conflicts surface at merge), or shared tree with continuous merge (rare for code, because clean text merges can still fail to build). Worktrees isolate code state, not runtime state (ports, local databases, caches), which can produce false verification. [E L, practitioner, read: tianpan.co "Two Writers, One Working Tree", 2026-07]
- The lost-update problem is real in shipped tools: autosave races and full-file replace overwrite the other writer; open issues in VS Code, Zed and Antigravity. A CRDT shared by agent and human is the proposed fix; it is editor-level, not harness-level. [E L, read: monperrus.net]
- Cited inside the above: an agent ran `git restore` despite instructions and wiped uncommitted human edits (Codex extension issue); in a study of 20,574 agent sessions, violating explicit developer constraints was the most common misalignment (38%). [E L, cited, not read]
- **Inference [I]:** TurboGoost already gives each work item its own branch and clone (crash-recovery and hooks-only proposals), so isolation is mostly free. What is uncovered is Jon's own edits on main or on an agent's branch while a run is live, and runtime-state collisions on one machine (D-125).

## E3. Product secrets (needs 11.14)
- Three patterns keep a secret out of the model: references swapped in by a tool after approval; injection at execution time into the process (1Password `op run`, Bitwarden agent access); token vaults or proxies that hold and inject credentials. In every pattern the receiving process must not echo the value back. [E L, read: flaviocopes.com "How AI agents can log in without seeing your passwords"]
- A redact-and-rehydrate proxy between agent and model API replaces secrets with placeholders; fragile because it relies on the model reproducing placeholders verbatim, and breaks on streaming and modified secrets. [E L, read: dev.to "Your coding agent doesn't need your secrets"]
- 1Password with OpenAI (Codex) and NVIDIA (OpenShell) ship exec-time injection for agents. [E L, vendor, cited]
- **Inference [I]:** under D-14 (hooks only, Jon's account) and D-100, an agent's shell can read anything the account can. So exec-time injection on Jon's account is detective at best. What actually keeps product secrets from builders is that builders never need them: test doubles or throwaway credentials for builders, real secrets only inside the gate account's processes (D-99 mechanism) or Jon's own deploy step.

## E4. Dependency and vulnerability updates as work (needs 16.9)
- GitHub: Dependabot alerts can be assigned to AI agents for remediation (2026-04). [E M, cited: GitHub changelog]
- GitLab "agentic breaking change resolution": triggered when a pipeline fails on a dependency-bump merge request; the agent reads logs, changelogs and usage, commits fixes, re-runs the pipeline; human review before merge; warns that push rules can silently block a commit while the flow reports success. [E M, read: docs.gitlab.com]
- LADU (Java dependency upgrades, three synthetic repositories): far cheaper than OpenHands (about $1.18 vs $8.87 total, 147k vs 2.9M tokens) but **less accurate** (exact file matches 13/23 vs 18/23); passing tests did not cover config files. [E L, read: arXiv 2510.03480]
- **Inference [I]:** an existing bot (Renovate or Dependabot) as the *source* of work items and TurboGoost as the fixer fits the agreed rule that outside text never sets scope (D-42): the bump is a structured event, not prose.

## E5. Non-functional acceptance (needs 9.11)
- **"Merged, Not Measured":** of coding-agent performance fixes, only 15 to 20% carry any measurement and 11% a benchmark; of 30 merged fixes re-run, 18 met their claim, 9 showed no gain or regressed, 14 changed behavior on untested inputs. "A merge does not show that the fix delivers what it claims." [E M, read: arXiv 2609.37985]
- Practice: require the metric the optimization should move (expected-metric gate); CI benchmarks need noise control (instruction counting or repeated runs). [E L, cited: agentpatterns.ai, CodSpeed]
- **Inference [I]:** non-functional properties fit the existing clause-with-check model: a clause names the metric and the threshold, the check is a gate step. The gap is mostly that no clause kind or report line exists for them, and that noise must be handled by the gate (D-94-style repeat rule), not by the builder.

## E6. TurboGoost's own install, upgrade and regression tests (needs 16.7, 16.8, D-134)
- Pi packages install from npm, git or a local path, pin by version (`npm:@scope/pkg@1.2.3`) or tag/commit; pinned packages are skipped by updates; `-l` writes project settings (`.pi/settings.json`), installed on startup once the project is trusted; **when a package appears in both scopes the project entry wins**. [E M, read: Pi 0.83.0 docs/packages.md]
- **Inference [I] on the last point:** "project wins" for packages is a B4 concern (operator configuration that projects cannot override). It matches the earlier omp finding that overlays and runtime flags outrank project files; TurboGoost would need its own packages pinned at operator level and project package discovery off (B5).
- Harness regression practice: small behavioral evals asserting on intermediate steps (tool calls, file changes), batch runs and pass-rate trends rather than single-run gates because runs are noisy; treat the harness like ordinary software with unit and integration tests. [E M, read: Google Developers Blog "The Anatomy of Harness Engineering"]
- Instruction-file staleness evidence (E8) shows success-only evaluation hides cost; a harness regression suite should track per-run cost and steps, not only pass/fail. [I from E8]

## E7. Base-harness stability (B15) and floor (B16)
- omp release cadence: v19.6.0 on 2026-12-13; of the last ten releases (2026-12-05 to 12-13), five are labelled breaking, several touching SDK and stream options (`relocateDemotedReasoning` added then removed within two releases; `cfgDisabledExtensions` made read-only). [E M, read: gradually.ai omp changelog mirror]
- The measured floor (B16) is from 19.4.11 (1.9k tokens with four tools and a replaced prompt; base-harness-field-comparison 05); two minor versions have shipped since. Not re-measured (D-18). [E H for 19.4.11 only]

## E8. Record fidelity over time (CAFE(S) gap: nothing re-checks records)
- **"When Instruction Files Go Stale"**: three real stale instructions (test command, code location, procedure) across 22 tasks, 732 trajectories, two models. Agents followed stale guidance when relevant, sometimes even when correct information was available; a stale test command cost about two extra tool calls per run (about a third more); agents recovered but **none repaired the instruction file**; no detectable difference in the other two cases. [E M, read via summary page: arXiv 2611.09802]
- Practitioner tools turn staleness into a failing check: lint that referenced paths, commands and symbols still exist (agents-lint and similar). [E L, cited]
- **Inference [I]:** the cheap, model-free half of periodic review is mechanical: every record that names a path, command or symbol is checked for existence on each merge. That catches the class the study measured. Rules that are present but no longer *true* still need an owner's look.

## E9. Fresh starts inside a task (CAFE(S) gap: planned resets)
- **Fork-and-Flush** (Microsoft, 2026): clear the chat, keep the workspace, fork four branches at 33% and 66% of budget; normalized score 0.78 vs 0.47 single run and 0.54 best-of-4 across 13 tasks at equal compute; flushing alone 0.55, forking alone 0.57, both 0.71. Plateau-triggered resets rarely fired, so a fixed schedule was used. Tasks are scored optimization problems, **not** general software engineering. [E M, read: arXiv 2610.07447]
- **Inference [I]:** supports R1 (planned reset by trigger, same path as crash resume) over R2 (stall-triggered) as the first variant to try, and only for long tasks with an objective score. Transfer to bug fixing is unshown.

## E10. Cheaper or local models (needs 7.18) and cost per accepted outcome (needs 1.13)
- **Timeout cascade** (SWE-bench Verified, 466 tasks, simulated from traces): small model first under a time limit, restart on the large model on timeout, empty patch or failing tests; about 16% lower cost overall, 33% on easy tasks, resolve rate preserved; wall-clock up (41.6 to 65 to 85 minutes); single runs, one model pair. Recommended for asynchronous work. [E M, read: arXiv 2611.24324]
- **SWE-Router**: decide after a few cheap-model turns rather than from the issue text; gains on SWE-bench Verified, not on SWE-Smith for one pair. [E M, read: arXiv 2607.00053]
- **"Token Reduction Is Not Cost Reduction"** (712 runs per arm, Claude Code): cutting tool-output tokens 38% *raised* billed cost 6.8%; cache reads and writes are about 80% of the bill; recommends **success-adjusted cost: total billed cost divided by successful runs**. [E M, read: arXiv 2607.12161]
- Decision-compliance proof of concept: a spec with explicit acceptance criteria plus retrieved product decisions took compliance from 46% to 95% and cost per merge-ready task from $2.07 to $0.66 while raw cost rose 28%; 8 tasks, confounded. [E L, read: arXiv 2605.08112]
- **Inference [I]:** two sources independently say per-request size alone can mislead on money; cost per accepted outcome belongs beside M1 to M4 as a secondary measure, and cache-prefix stability is part of cost of correct context.

## E11. Cross-repository work (needs 10.12, D-127)
- **CrossSWE**: 171 instances needing joint changes in two to five repositories; best Pass@1 58%; single-side versions of the same tasks score 6 to 9 points higher; the top failure is cross-repository inconsistency (29 to 44%). [E M, read: arXiv 2611.01484]
- **Inference [I]:** joint changes are measurably harder; supports deferring with a trigger (D-127) and, when it comes, treating the interface between repositories as a clause with a check on both sides.

## E12. "Done when" in the brief (CAFE(S) gap)
- The decision-compliance study above shows an explicit acceptance list blocking a "nothing to do" shortcut (TASK-003). [E L]
- Practitioner guidance converges on objective, constraints, definition of done and "when to come back". [E L, cited]
- **Inference [I]:** for builders, D-86 already supplies the clause plus Jon's confirmed examples; the gap is only for briefs that do not come from a clause (investigators, engineering-only work).

## E13 to E16. How far "dynamic" should go (added 2026-12-14 for D-110; Jon: "Investigate what is most beneficial")
Builds on `../dynamic-orchestration/01` (families F0 to F5, read 2026-12-12); only new sources are summarized here.
- **E13. Mid-run self-change of tools: Live-SWE-agent** (UIUC; arXiv 2511.13646v3). Starts from a ~100-line bash-only agent; the agent writes its own tools during a task, prompted by a reflection step; tools are discarded after each task. SWE-bench Verified single attempt: Claude 4.5 Sonnet 75.4% vs 70.6% for the same scaffold without it, at $0.68 vs $0.56; Gemini 3 Pro 77.4% vs 74.2%. SWE-bench Pro 45.8%. Ablation (50 problems): no tool creation 62%, full 76%. **Weak models lose:** GPT-5-Nano 44% to 14%, GPT-5-Mini 60% to 58%. [E M, read]
- **E14. Carrying an evidence state across iterations within one project: Harness-of-Harness** (arXiv 2609.01481). A fixed harness and model wrapped in planner, developer and QA loops; the planner picks one bounded objective per loop from evidence and cannot edit code; QA judges a frozen candidate; verified behavior becomes a preservation requirement. Gains across three harness and model pairs (one of them Pi): for example FrontierSWE reward 0.31 to 0.54 and 0.26 to 0.55, ProgramBench 35.8% to 52.7% for Pi; at equal passes it beat repeated plain runs on fewer tokens (5.67M vs 6.33M). Ablations: removing plan updates, evidence feedback or warm start cost 6 to 8 points. In a 70-loop case 17 of 81 issues reopened after regressions. Model, harness, roles and policy stay fixed; only the plan and the evidence move. [E M, read; single runs per condition in the long case]
- **E15. Cross-task memory in coding agents: MemDev-Bench** (arXiv 2610.27524). 344 SWE-bench Verified tasks with real repository histories. Memory lifted hard-task resolution from about 35% to at most 42.6%, but harmed 4.8 to 9.9% of tasks while rescuing 9.9 to 13.2%; on tasks the agent already solved (about 94%), average harm exceeded rescue under noisy or whole-repository history. Agents follow memory without checking it against the current task; misapplied transfer was the top failure. [E M, read]
- **E16. Self-evolving harnesses across tasks: Hierarchical Self-Improvement** (arXiv 2608.08466; game environments, not coding). Large gains, mostly in the first iteration, a regression at iteration five on one suite, no gain where the backbone was too weak; cost not reported. [E L-M for coding, read] Inherited: DGM-style search costs thousands of dollars per run; an ungated evolution path persisted 40 of 40 injected attacks (`../dynamic-orchestration/01` §3).
- **Inference [I]:** the benefit of dynamism rises with model strength (E13, and OOPMAS and per-query generation failing on small models in `../dynamic-orchestration/01`), falls when changes are not checked against current evidence (E15), and is largest when what carries forward is verified evidence rather than free memory or a rewritten harness (E14 vs E15, E16).

Sources (2026-12-14): https://arxiv.org/html/2511.13646v3 · https://arxiv.org/pdf/2609.01481 · https://arxiv.org/pdf/2610.27524 · https://arxiv.org/pdf/2608.08466

## Sources (read this round)
- https://code.claude.com/docs/en/legal-and-compliance
- https://www.theregister.com/ai-ml/2026/05/14/anthropic-tosses-agents-into-the-api-billing-pool/5240748
- https://www.theregister.com/2026/02/20/anthropic_clarifies_ban_third_party_claude_access (cited)
- https://tianpan.co/blog/2026-07-02-two-writers-one-working-tree
- https://www.monperrus.net/martin/lost-update-problem-humans-ai-agents
- https://flaviocopes.com/ai-agent-passwords.md
- https://dev.to/joshjhall/your-coding-agent-doesnt-need-your-secrets-1jfi
- https://github.blog/changelog/2026-04-07-dependabot-alerts-are-now-assignable-to-ai-agents-for-remediation (cited)
- https://docs.gitlab.com/user/application_security/dependency_scanning/agentic-breaking-change-resolution/
- https://arxiv.org/html/2510.03480v2
- https://arxiv.org/pdf/2609.37985
- https://unpkg.com/@earendil-works/pi-coding-agent@0.83.0/docs/packages.md
- https://developers.googleblog.com/the-anatomy-of-harness-engineering-how-to-evaluate-iterate-and-guard-ai-coding-agents/
- https://www.gradually.ai/en/changelogs/omp/
- https://www.opentrain.ai/papers/when-instruction-files-go-stale-documentation-debt-and-hidden-cost-in-coding-age--arxiv-2611.09802/
- https://arxiv.org/pdf/2610.07447
- https://arxiv.org/pdf/2611.24324
- https://arxiv.org/pdf/2607.00053
- https://arxiv.org/pdf/2607.12161
- https://arxiv.org/html/2605.08112v1
- https://arxiv.org/pdf/2611.01484
