# How to fill every remaining gap: options, evidence and leans (2026-12-13)

**Asked by Jon:** "Research how to best fill in all gaps" (cmsg_01NLY134FkEfRrBkaroxA9bgMArYc9SQrSv4YXYAe99jVe).
**Update 2026-12-14:** Jon answered the seven questions (cmsg_01NLY134FkEfRrBkaroxA9bg5Si3hRpBD5ZKRgRtzsVt4z; recorded verbatim in principles §13). Sections 10 and 11 are new: a challenge of my own assumptions and leans (he asked for it), and the investigation of how far "dynamic" should go. Section 2 rows are marked where answered.

**Status:** our working note. Options and leans only; **nothing decided, nothing selected, no agreement changed.** Labels: **[A]** agreement, **[P]** existing proposal, **[H]** hypothesis, **[E]** external evidence (grade in brackets, detail in [backstock/research/gap-filling/01](../../backstock/research/gap-filling/01-external-evidence-2026-12-13.md) as E1 to E12), **[I]** my inference. Cost is judged as the cost of correct context (per-request size first, principles §11), with money added where E10 shows the two diverge.

## 0. The short version
1. **Most gaps are no longer research gaps.** After rounds R-A to R-T, the 99 open decisions, gap-list groups A to D and most open questions already carry a proposal with a recommended answer. They close by Jon answering, by a pilot, or at implementation. More research would not move them.
2. **About a dozen facts only Jon knows block the rest** (section 2). The biggest new finding is that one of them, how he pays for models (D-118), is now partly a terms question: Anthropic does not allow a Claude subscription login in third-party harnesses such as omp, and since 2026-06-15 programmatic use draws on a separate credit pool [E1, H]. If Jon means to run Claude models through omp, it has to be an API key or a cloud provider.
3. **Nine uncovered needs can be filled by proposal now** (section 3). Existing practice covers each of them, and most fit mechanisms TurboGoost already has: clause plus check, branch per work item, gate account, promotion path. My leans add almost nothing to what an agent sees.
4. **The CAFE(S) gaps have cheap fills** (section 5). A model-free existence check on records catches the staleness class that was measured [E8, M]. Planned fresh starts reuse the crash-resume path [E9, M; transfer to coding unshown]. "Done when" is already met for builders through D-86 and missing only for briefs that come from no clause.
5. **The decision list can shrink to about 12 real answers** if Jon approves one reclassification: the 39 engineering items become agent-owned and are reported, and the remaining preferences are bulk-approved with "approve all except" (section 7).
6. **No experiment ran.** The coordinator's brief and the live project instructions say experiments are cleared, but that line is the stale text. Jon's later card D-18 ("No pilot yet") supersedes it (principles §13), and a replacement line was drafted on 2026-12-12 and never applied. Section 8 lists the cheapest experiments that would settle gaps once Jon lifts D-18. **This conflict is itself a question for Jon (Q-J0).**

## 1. Every gap source, and the route that closes it
| Source (current file) | Open items | Route that closes them | Research left? |
|---|---|---|---|
| Decision list (`decisions-for-jon.md`) | 99 open: 60 sorted as Jon's, 39 engineering; 10 parked; 9 moot | Jon answers; or the engineering ones are reclassified as agent-owned (section 7) | No, except D-118 (now has E1) |
| Gap list group A | A2 closed; A3, A4, A5, A8, A9 are now D-15, D-10, D-05, D-59, D-19 (tracker §7) | Jon answers | No |
| Gap list group B | B1 to B10 have proposals; B9 and the R-G full-text reads (AgentPoison, MINJA, CaMeL, the five invalidation papers, SMT policy analysis) are unread; B11 only if the harness choice reopens | Proposals await Jon. D-126 proposes relabeling R-G as deferred until a claim becomes decision-critical | **Only R-G reads**, and only when a decision needs them |
| Gap list group C, tracker E1 to E15 | All experiments | A pilot; parked by D-18 | No; section 8 orders them |
| Gap list group D | Base harness final choice, manifest hook, physical store, schema syntax, Concord adapter, cross-task evolution | Implementation (agreed: omp assumed, not committed) | No; B15 and B16 updated in section 4 |
| Open questions Q01 to Q23 | Mapped to tracker parts (tracker §7); Q21 (files expected in the zip) was answered by the share recovery but the result was never shown to Jon | Proposals await Jon; **Q21 needs a one-line report to Jon** | No |
| Needs inventory §19 (14 uncovered needs) | Items 1 to 5 are Jon's facts (item 2 answered by D-117); items 6 to 14 have no proposal | Section 3 below fills 6 to 14 with options | Done this round (E2 to E6, E10, E11) |
| omp checklist B1 to B16 | B1, B4, B7 partly met; B15 not stated; B16 stale | Section 4 | Done this round (E6, E7) |
| CAFE(S) gaps (full-picture §19) | Definition of "correct", no "done when" or "why" line, no record re-check, planned resets | Section 5; the definition is Jon's call | Done this round (E8, E9, E12) |
| Things Jon said are still unanswered | OS and cross-platform, whether TurboGoost is only for him, how far "dynamic" goes, editing alongside agents, what follows the "but" | Section 2 | None possible; only Jon knows |

## 2. Questions only Jon can settle (ranked by how much of the design waits on them)
None of these is answered here. Where research adds something, it is noted.
| # | Question | What hangs on it | What research adds |
|---|---|---|---|
| Q-J0 | **Answered 2026-12-14: "yes" (D-18 stands).** **Does "No pilot yet" (D-18) still stand?** The live project instructions still say experiments are cleared, and that is the text the replacement lines of 2026-12-12 would remove. | Whether any of section 8 may run, including model-free checks on this folder | None |
| Q-J1 | **Answered: "we already established this."** **D-114: what follows the "but" in your first principle**, and how far may agents experiment before it needs you? | Nothing can be judged against principle #1 | None; I will not complete the sentence |
| Q-J2 | **Answered: "several, and it shouldnt matter."** **D-118: how do you pay for models, and which providers?** | Whether omp + Claude is an allowed pairing; what a run costs; whether budgets are in tokens or in a monthly credit | **E1 [H]: a Claude subscription login is not permitted in third-party harnesses; programmatic use since 2026-06-15 uses a separate credit, then API rates or a stop.** Other providers' terms not checked |
| Q-J3 | **Answered: "Assume linux and no".** **D-115: which OS do agents and the gate run on, and must TurboGoost be cross-platform?** | The gate-account mechanism (POSIX file ownership) and B13 | omp 19.5.1 supports Windows (inventory file 03); turtle is your candidate, not an answer |
| Q-J4 | **Answered: "not usually but it shouldnt matter".** **D-133: do you edit the same repository while agents work?** If yes, on main, on their branches, or both? | Whether section 3.6 is needed at all | E2: isolation by worktree is the common answer; lost updates are real in shipped tools |
| Q-J5 | **Answered: "for now, but it shouldnt matter".** **D-119: is TurboGoost for you alone, a product later, or both?** | Ownership records, question channel, trust zones, and whether terms like E1 apply to others' accounts | E1: offering it to others would require each user to bring their own API key or provider credential |
| Q-J6 | **Answered: "Investigate what is most beneficial" (section 11).** **D-110: how far does "dynamic" go: per task, mid-run, across tasks?** | The orchestration rewrite (under revision) | Planned resets (section 5.4) are one mid-run case |
| Q-J7 | **D-122: where do you read cards, reports and the away digest?** | The Human Channel's shape | None needed until answered |
| Q-J8 | **CAFE(S) Q1: should its five properties define "correct" in "cost of correct context"?** | How the leading measure is read | context-quality research 03 §5 |
| Q-J9 | **CAFE(S) Q3: may records you own get a periodic "still true?" pass, and how often?** | Fidelity beyond version stamps (section 5.3) | E8: stale guidance is followed; agents do not repair it |
| Q-J10 | **2026-12-14, Jon, verbatim: "i do not think we have anything to pilot! we are designing, not yet building. no rush".** **D-120: what would make you want a pilot?** (a trigger, not a date) | Every "designed but unproven" part | None |
| Q-J11 | **D-128: is the needs inventory the checklist, and is anything missing?** Section 3 adds nothing new to it, but fills items 6 to 14 | Base-harness measurement | None |
| Q-J12 | **D-121: Concord comparison still wanted, and do requests you make yourself count as exceptions to "No pilot yet"?** | Whether one-off runs like graphify are allowed | None |

## 3. Uncovered needs: options, evidence, tradeoffs (needs inventory §19, items 6 to 14)
Each option is judged by what it adds to an agent's context (per-request), then by money. "Lean" means the evidence favours it; it is not a selection.

### 3.1 Non-functional acceptance: performance, accessibility, UI (need 9.11)
Context: Jon said UI usually lives in a separate repository and is a per-repository concern (gap list 2026-12-13) [A words]. **E5 [M]:** agents' performance fixes are rarely measured, and about a third of merged ones did not deliver.
| Option | What | Context cost | For | Against |
|---|---|---|---|---|
| NF0 | No special handling; non-functional clauses are critical only if Jon marks them | 0 | Simplest | E5 says unmeasured claims get merged |
| NF1 | A non-functional clause names its metric and threshold; the gate runs the measurement (repeats or instruction counts for noise) and the builder sees only the clause and the threshold | One clause line when in scope; the measurement runs in the gate, outside model context | Reuses clause + check (D-25, D-86); handles noise at the gate, not in the model | Benchmarks per repository are engineering work; flaky numbers need the D-94-style rule |
| NF2 | NF1 plus an "expected metric" rule: any work item claiming a performance or accessibility gain must name the metric it moves, or the claim is listed as unverified in the report | As NF1, plus one report line | Directly answers E5's failure | A rule more to deliver (advisory, scope-delivered) |
**Lean NF1, with NF2's report line** [I]. Accessibility and visual checks (for example axe-style scanners or screenshot diffs) are per-repository gate steps under NF1, not core guarantees.

### 3.2 Product secrets and environment configuration (need 11.14)
Constraint: under D-14 and D-100 an agent on Jon's account can read anything that account can [A, P]. **E3 [L]:** the known patterns (references, exec-time injection, vaults, redact proxies) all assume the agent's process cannot read the store.
| Option | What | Context cost | For | Against |
|---|---|---|---|---|
| S0 | Secrets in `.env` files on Jon's account, protected by advice | 0 | Nothing to build | Readable by any agent shell; can leak into transcripts and model calls |
| S1 | **Builders never need real secrets**: test doubles or throwaway credentials for build and verify; real secrets exist only for the gate account's processes (the D-99 mechanism) or Jon's own deploy | 0 to the model | Works under hooks-only without new machinery; fits D-96 (TurboGoost performs no external effects in v1) | Integration tests against real services must run in the gate, not the builder |
| S2 | S1 plus exec-time injection (a vault CLI) for the gate's steps | 0 | No secrets on disk at all | One more dependency; on Jon's account it is detective, not preventive |
| S3 | A redact-and-rehydrate proxy on model traffic | 0 visible | Catches accidental leaks into prompts | Fragile [E3]; a proxy on every call; still does not stop a shell reading a file |
| S4 | Secret scanning at the gate and on records before promotion (no secret in a record, transcript kept long term, or commit) | 0 | Cheap and model-free; fits D-44 redaction | Detective only |
**Lean S1 + S4** [I], with S2 as an optional hardening once D-99's gate account exists. S1 removes the need rather than guarding it.

### 3.3 Dependency and vulnerability updates as work (need 16.9)
**E4 [M]:** GitHub and GitLab both now route bump failures and alerts to agents; a research system was cheaper but less accurate than a general agent.
| Option | What | Context cost | For | Against |
|---|---|---|---|---|
| DU0 | Out of scope; Jon handles updates | 0 | Nothing to build | Updates pile up; security alerts wait |
| DU1 | **An existing bot (Renovate or Dependabot) opens bumps; a failing bump becomes a TurboGoost work item** with the bump as a structured event (package, from, to, failing check) | Event fields plus the failing log excerpt; changelog read by an investigator, returned as a bounded finding | Reuses mature tools; the event is structured, so D-42 holds (outside prose never sets scope); fits "research before inventing" | The changelog is outside text and must go through an investigator |
| DU2 | TurboGoost schedules its own update sweeps | Higher (an agent decides what to bump) | Self-contained | Rebuilds what bots already do; more model time |
**Lean DU1** [I]. Major-version bumps that change a public interface fall under D-92 (consequential), so they reach Jon by the existing risk tiers.

### 3.4 Work across repositories (need 10.12; D-127 proposes deferral)
**E11 [M]:** joint changes across repositories score 6 to 9 points lower than one-sided ones; cross-repository inconsistency is the leading failure.
| Option | What | For | Against |
|---|---|---|---|
| CR0 | Defer with the first such work item as trigger (D-127) | No cost now | When it comes, it is the harder case |
| CR1 | When it comes: the interface between the two repositories is a clause with a check run in both gates; work items are split per repository and merged in dependency order | Reuses clauses, gates and queue | Needs a cross-repository record scope |
| CR2 | A multi-repository workspace where one agent edits both | Fewer handoffs | E11's measured failure mode is exactly this setup |
**Lean CR0 now, CR1 as the design to reach for** [I]. No context cost until it triggers.

### 3.5 Installing, configuring, upgrading and regression-testing TurboGoost itself (needs 16.7, 16.8; D-134 proposes deferral)
**E6 [M]:** Pi packages pin by version or tag, and pinned packages skip updates; **a project-scoped package entry wins over the user one**. **E7 [M]:** omp shipped five breaking releases in nine days.
| Option | What | Context cost | For | Against |
|---|---|---|---|---|
| I0 | Defer until the first change to TurboGoost itself (D-134) | 0 | Nothing to build now | Upgrading omp without a regression suite is how a fence silently breaks (D-78 makes base upgrades Jon's call) |
| I1 | **Install as pinned operator-level packages and a pinned omp version**, with project package discovery off (B5), so a project cannot override TurboGoost's own packages | 0 | Closes the "project wins" hole in E6; matches the B4 finding about overlays | Pinning means upgrades are manual |
| I2 | I1 plus **a small regression suite run on every omp or package upgrade**: model-free fence checks (canaries E13, rule delivery with no model, floor re-measure B16) plus a few behavioral evals that assert on tool calls, judged as pass-rate trends, with per-run cost and steps recorded | 0 in production; test runs only on upgrade | Google's practice [E6]; E8 says success-only evals hide cost; reuses E13 and the floor script that already exist | Needs D-18 lifted to run; a few evals cost model tokens on each upgrade |
**Lean I1 now as part of the design, I2 as the upgrade gate** [I]. Under E7's cadence, D-78 (base upgrades need Jon) without I2 would mean asking Jon to approve upgrades blind.

### 3.6 Jon editing alongside agents (need 16.10; depends on Q-J4)
**E2 [L]:** isolation per writer is the common answer; worktrees do not isolate runtime state; lost updates and agents running destructive git commands happen in shipped tools.
| Option | What | Context cost | For | Against |
|---|---|---|---|---|
| E0 | Jon does not edit while agents run (take turns) | 0 | Simplest | Jon may not work that way |
| E1 | **Jon works in his own clone or worktree like any other writer; his merges go through the same queue** (or land on main and agents rebase at their next boundary) | 0 | TurboGoost already gives each work item its own branch and clone; Jon becomes one more writer | Jon may dislike the queue for small edits |
| E2 | Jon edits main directly; the queue treats each of his commits as a new base and re-verifies affected in-flight work through the existing invalidation stamps | A resume brief for affected work items only | No ceremony for Jon | Re-verification cost when Jon touches shared areas |
| E3 | Shared buffer with a CRDT | n/a | No conflicts | Editor-level, not harness-level; far beyond "simple and fast" |
**Lean E1, with E2 allowed for Jon's own direct commits** [I]. Runtime collisions on one machine (ports, databases) go into D-125's per-agent environment pinning. Agents' commands that rewrite the working tree (`git restore`, `reset --hard`) on a branch other than their own are a natural pre-tool-call denial (B3).

### 3.7 Smaller, cheaper or local models (need 7.18)
Agreed constraint: no learned routing until labels exist (D-46 [P]); models stay out of deciding roles (D-45 [P]). **E10 [M]:** a timeout cascade (small first, restart on the large model on failure) kept the resolve rate at about 16% lower cost, and wall-clock rose sharply. Routing after a few cheap turns beats routing on the issue text.
| Option | What | For | Against |
|---|---|---|---|
| CM0 | Strong model everywhere (D-46 default) | Simplest; fewest failure modes | Highest spend |
| CM1 | **Timeout cascade for asynchronous builder work**: cheap model first under a budget, restart fresh on the strong model on timeout, empty diff or failing gate | Needs no learned router; the gate is the signal TurboGoost already has; fits D-46 (a slot drops a tier only after a labelled test) | Longer wall-clock; doubles cost on hard tasks |
| CM2 | Small models only in non-deciding slots (investigator summaries, divergence readers) | Low risk | Small savings |
**Lean CM0 now, CM1 as the first candidate once there are labels** [I]. A stated need for local models is Jon's to make (it ties to D-118 and D-117); research does not show one is required.

### 3.8 Cost per accepted outcome beside per-request context (need 1.13)
**E10 [M]:** cutting visible tokens raised the bill because cache reads and writes are about 80% of cost; the recommended measure is total billed cost divided by successful runs.
| Option | What | For | Against |
|---|---|---|---|
| CO0 | Keep M1 to M4 only (D-08) | Agreed leading measure stays simple | Can reward changes that cost more money |
| CO1 | **Add M5, cost per accepted outcome (billed cost including failed runs, divided by accepted work items), as a secondary measure, plus cache-prefix stability as a reported number** | Two independent sources; protects against size wins that lose money; supports the agreed choice of fresh contexts over in-place pruning | Needs billing data per run (the B8 event stream) |
**Lean CO1** [I]. It does not change the leading measure (§11 [A]); it guards it.

## 4. Base-harness gaps (checklist B1 to B16; omp assumed, not committed)
| # | Gap | Options | Lean | Evidence |
|---|---|---|---|---|
| B15 | No stable extension API; five breaking releases in nine days | (a) pin and upgrade rarely behind I2; (b) keep TurboGoost behind a thin port of its own verbs so only the port changes; (c) treat it as a reason to reopen the base choice | (a) + (b); (c) only if I2 fails often | E7 [M]; inventory 02 |
| B16 | Floor measured on 19.4.11 only | Re-measure on the pinned version as part of I2 (model-free script exists) | Re-measure when D-18 lifts | base-harness 05 [H for 19.4.11] |
| B1 | A task child still receives skills, rules and memory by default | Spawn brief-only children through the SDK or a separate process | SDK or process route | inventory 02 [M] |
| B4 | Projects may loosen approval settings; Pi project packages win over user ones | Operator overlay plus project discovery off (B5); pin packages at operator level (I1) | Overlay + I1 | inventory 02, 06; E6 [M] |
| B7 | Memory writes cannot be routed through review | Keep memory off (default) and let records be the only durable store | Off | inventory 02 [M] |
| B13 | OS | Waits on Q-J3 | none | inventory 03 |
| New | **Provider terms**: a Claude subscription login is not allowed in omp | API key or cloud provider for Claude in any third-party base; check other providers' terms before relying on them | Treat as a constraint once Jon answers Q-J2 | E1 [H] |

## 5. CAFE(S) gaps
### 5.1 Definition of "correct" context
Jon's call (Q-J8). Options C0 to C4 are in context-quality research 03 §4. No new evidence this round. Lean there: C0 + C1 (vocabulary plus model-free brief checks), which adds nothing to what a model sees.

### 5.2 "Done when" and "why" lines in the brief
| Option | What | Context cost | Lean |
|---|---|---|---|
| DW0 | Nothing new; builders already get clause + confirmed examples (D-86) | 0 | Covers builders |
| DW1 | **A brief that comes from no clause (investigator, engineering-only work) must carry one "done when" line and may carry the deciding record's basis as its "why"**; checked model-free (present or not) | about 1 to 3 lines per brief | **Lean**: E12 [L] shows an acceptance list blocking a "nothing to do" shortcut |
| DW2 | A "why" line for every clause in every brief | One line per clause in scope | Against: CAFE(S) warns against overspecification; the basis field already exists for lookup |

### 5.3 Nothing re-checks records over time
**E8 [M]:** stale instructions are followed, cost extra steps, and are never repaired by the agent.
| Option | What | Cost | Lean |
|---|---|---|---|
| RV0 | Version stamps only (current) | 0 | Misses drift with no triggering change |
| RV1 | **Model-free existence check on every merge**: any path, command, symbol or record id named in a record or brief must still exist; a failure marks the record suspect and withholds it from delivery until its owner re-confirms | No model tokens; small code | **Lean**: catches the class E8 measured; fits the "contradicted" check in the brownfield proposal |
| RV2 | Periodic owner review ("still true?") on a cadence, scaled by reuse (always-loaded records more often) | Jon's attention for his records; agent time for theirs | Only if Jon accepts (Q-J9) |
| RV3 | Retirement: records unused for N deliveries or repeatedly in conflict are proposed for retirement through the promotion path | Tiny | Pairs with RV1; answers the "strategic forgetting" caution |

### 5.4 Planned fresh starts inside a task
Options R0 to R3 are in context-quality research 03 §3. **E9 [M]** (read this round): clearing the chat while keeping the workspace improved long, scored tasks; fixed schedules fired more reliably than plateau triggers. Lean, as before: **R1 (planned reset by trigger, same path as crash resume)**, first only for long tasks with an objective score; thresholds are pilot parameters. Transfer to bug fixing is unshown [I].

## 6. What stays open after this round, and why that is fine
- **R-G full-text reads** (AgentPoison, MINJA, CaMeL, the five invalidation papers, SMT policy analysis): read only when a decision depends on them (D-126). No decision is waiting on them today.
- **B11** (OpenHands, Open Interpreter, Kilo unread): only if the base choice reopens; B15's lean (c) is the trigger.
- **Q21**: the share recovery found that some expected files never existed in the sandbox; Jon has not been told. One line to Jon closes it.
- **Everything only a pilot can show** (E1 to E15): parked by D-18.

## 7. A path to shrink the decision list
Today: 99 open, 60 sorted as Jon's, 39 engineering (tracker §12). Proposed sequence (each step is Jon's choice):
1. **Facts first:** the twelve questions in section 2. Most are one line each.
2. **One reclassification card:** "May the 39 engineering items (tracker §12 group 2) be decided by the agents and reported, not asked?" That is one decision instead of 39, and it matches how D-98 and D-99 were already handled (agent-owned mechanism, reported).
3. **"Approve all except" on the remaining preferences**, with the recommended answers as they stand.
After that, what remains are items Jon wants to discuss, the parked pilot items and whatever section 3 turns into new proposals.

## 8. Experiments that would settle gaps once Jon lifts D-18 (cheapest first)
| Experiment | Settles | Model cost | Notes |
|---|---|---|---|
| RV1 dry run on this project folder: count records whose named paths or ids no longer exist | 5.3 | None | Minutes |
| E5 classification of about 100 files into retention and load classes | Q23 / D-09b | None | About an hour |
| Floor re-measure on the current omp version (existing script) | B16 | None | Minutes |
| E3 amendment replay without models | Invalidation (B2) | None | Cheap |
| E13 canaries on the pinned base | Hooks-only guarantees; I2's core | None or near none | Becomes the upgrade gate |
| E2 rule delivery (144 runs) | The central JIT claim | Moderate | The single most informative experiment (tracker) |

## 9. Edits this note suggests elsewhere (not made; they need Jon or the integration round)
- Needs inventory §19: items 6 to 14 would move from **M** to **P** if Jon accepts that section 3 counts as proposals.
- D-118's note should carry E1. D-134's recommended answer would change from "defer" to "I1 now, I2 as the upgrade gate".
- Project instructions: apply the 2026-12-12 replacement lines so the stale experiments line stops misleading new threads (Q-J0).

## 10. Challenging my own assumptions and preferences (Jon, 2026-12-14: "Challenge your assumptions and preferences")
Three of his answers say "it shouldnt matter". I read that as a design requirement: the design must hold whatever the answer is. Several of my leans above fail that test, and some project-wide assumptions deserve the same treatment. Agents may question rules with evidence but not override them (§4), so where an agreement is involved this section only raises the question.

### 10.1 Where my leans in this note were wrong or too strong
| Item | What I assumed | Challenge | Revised lean [I] |
|---|---|---|---|
| Q-J2 / E1 (payment) | I wrote that payment "decides" the design | Jon: several providers, "it shouldnt matter". The terms finding is real, but it belongs at the provider port: each provider's permitted sign-in route is configuration | Provider-neutral port; budgets counted in tokens and money, never in one provider's quota or credit pool; E1 kept as an engineering constraint |
| 3.6 (hand edits) | I said Q-J4 decides whether the section is needed, and leaned to Jon using the queue (E1) | The design must tolerate hand edits without asking anything of Jon. E1 asks him to change how he works | **E2 is the baseline**: any commit on main that did not come through the queue is a new base; affected in-flight work re-checks through the existing stamps. E1 stays optional |
| 3.3 (dependency updates) | A host bot opens bumps | Merges happen locally (D-97) and the host is a mirror. A host pull request would bypass the local gate unless pulled through it | A bump on the host becomes a work item that goes through the local gate like any other, or the bot runs locally; DU1's structured-event idea stands |
| 3.5 I2 (regression suite) | Leaned on it as the upgrade gate | It needs model runs, which D-18 does not allow now. A gate that cannot run is not a gate | Keep I1 (pin, operator scope) as design; I2 is the first pilot-time item. Until then an omp upgrade means re-running only the model-free checks |
| 3.7 CM1 (timeout cascade) | Cheap model first | Wall-clock roughly doubles [E10]. If "fast" in "Simple and fast is best" means elapsed time, CM1 works against it | CM0 stands. CM1 only for work Jon marks as not time-sensitive |
| 3.8 CO1 (a fifth measure) | Add M5 | More measures is more machinery; the agreed leading measure is size (§11) | Report billed cost per accepted outcome in the end-of-work report; do not add a gate on it |
| 5.3 RV1 (stale records) | Withhold suspect records | Withholding a **mandatory** rule because a path moved is worse than delivering it with a warning | Advisory suspect records are withheld; mandatory ones are delivered marked "suspect" and flagged to their owner |
| 3.2 S1 (secrets) | Builders never need real secrets | Some work verifies against a real outside service | That verification runs in the gate, which already holds what builders must not see; S1 stands with this exception named |
| Section 7 (bulk approval path) | Jon wants to answer in bulk | He answered in short typed lines and pushed questions back ("it shouldnt matter") | Fewer questions, not faster answers: before asking, test each one against "should the design depend on this?" If not, it is engineering |

### 10.2 Project assumptions worth questioning (raised, not overridden)
1. **The weight of mechanism against principle #1.** Jon says #1 is already established: agents experiment within constraints, and material changes escalate (§3, P5). The design now carries eight coverage conditions, four risk tiers, nine termination outcomes, an eleven-field envelope, thirteen pieces and 94 open decisions. The forgotten-items audit noted that nothing had been judged against #1. **Proposed test:** every mechanism keeps its place only if it cites an agreement or evidence of grade M or better. Otherwise it becomes "add when a measured failure appears". This is the same rule D-96 already applies to five items. It is the next useful round, and it needs no experiment.
2. **"Minimum per-request size" as the leading measure (§11, agreed).** Two independent sources say that size alone can move cost the wrong way [E10], and CAFE(S) says efficiency means signal-to-noise, not the fewest tokens. The agreement stands. The evidence argues for reporting cost per accepted outcome beside it (10.1), which is what Jon's "cost of correct context" wording already points at.
3. **The design assumes one owner.** D-72 and D-119 say only Jon, and he now says "it shouldnt matter". Ownership records should name owners generally. The earlier lean already said "at no cost", and that should become a requirement, not an option.
4. **Delivered records are trusted.** E15 shows agents follow memory without checking whether it still applies, and E8 shows the same for stale instructions. Scope predicates and RV1 address this. Any design step that assumes "promoted means safe to deliver" should add an applicability check.
5. **omp as the base.** It is still only assumed. With five breaking releases in nine days [E7], the thin port of TurboGoost's own verbs (B15 b) carries more weight than the current documents give it.
6. **Confirmed rather than challenged:** with Linux assumed (D-115), the POSIX gate-account mechanism (D-99) holds, and the Windows and turtle work is no longer needed.

## 11. How far should "dynamic" go? (D-110; Jon: "Investigate what is most beneficial")
**Evidence:** `../../backstock/research/dynamic-orchestration/01` (F0 to F5, 2026-12-12) plus E13 to E16 (new). **Agreed constraints:** code as orchestration, "dynamic af" (§1, Jon's words); limits stay outside what the orchestrator can edit (fence and route, a proposal).

### 11.1 Scopes, what each buys and costs
| Scope | What changes | Benefit shown | Harm shown | Context cost | Grade |
|---|---|---|---|---|---|
| **D1 Per task**: the route is chosen for each task | Structure (single loop, fan-out, verify-adversarially and so on) | Choosing per task beat any fixed topology by 12 to 23%; per-query workflows beat fixed ones on mixed task sets | Models chose a mode no better than a task-blind default; per-query generation cost 2 to 10 times more and failed on small models | One small route-choice step; fresh child contexts | M (mixed tasks), L for software specifically |
| **D2 Mid-run**: the route, tools or context change during a task | Replan on evidence; planned fresh starts; tools written on the fly | Replanning on contradiction, stall or a failed milestone works, while reflection without new evidence gains nothing; tool creation +3 to 5 points on SWE-bench for strong models [E13]; fresh starts help long scored tasks [E9] | Weak models lose badly with tool creation (44% to 14%) [E13]; declared plans are not held unless code executes them | Generated tool schemas add to every later request; resets lower the peak | M |
| **D3 Across iterations in one project**: verified evidence carries forward | The plan and the evidence state (verified behavior, open gaps), not the harness | +52% average relative gain; beat repeated plain runs on fewer tokens; each mechanism worth 6 to 8 points [E14] | Regressions reopened 17 of 81 issues; more total tokens per task | Compact evidence records; matches records plus acceptance as already designed | M |
| **D4 Across tasks via memory** | Free-form memory of past trajectories | Hard tasks +up to 8 points [E15] | Harms already-solved tasks; agents follow memory unchecked [E15] | Every recalled item enters context | M |
| **D5 Across tasks via saved routes** (crystallization) | A small library of routes that worked, promoted through the gate | Few-shot examples of good structures helped (+0.16, mid-size models, not software); one production system, uncontrolled | Unshown on software | One pointer per relevant route | L |
| **D6 Self-evolving harness** | The harness or orchestrator rewrites itself | Big early gains in games [E16]; benchmark gains (DGM, ADAS) | Thousands of dollars per run; regressions after early iterations; ungated evolution kept 40 of 40 injected attacks | Unbounded | M on benchmarks, L for coding |

### 11.2 Options
| Option | Scopes | For | Against |
|---|---|---|---|
| DY-A | D1 only | Simplest dynamic reading | Ignores the best-supported gains (D2 replanning, D3 evidence) |
| DY-B | D1 + D2 + D3, with D5 through the promotion gate (the 2026-12-12 recommendation plus D3 named) | Every included scope has M-grade support; D3 is what TurboGoost's records and acceptance already do; D5 reuses promotion | Needs code to hold mid-run revisions (versioned plan); tool creation must stay inside the fence |
| DY-C | DY-B **with the degree set by model strength**: strong models may write open-ended routes (F3) and create tools; weaker models compose from a closed set of primitives (F2) and may not create tools | Matches the one consistent pattern in the evidence (benefit rises with model strength, and weak models are harmed); fits Jon's "several" providers | Needs a tier label per model slot; D-46 already proposes fixed tiers |
| DY-D | Everything, including D4 and D6 | The widest reading of "dynamic af" | D4 and D6 are where measured harm sits; D6 conflicts with D-78 (changes to trusted pieces need Jon) |

**Lean DY-C** [I]. Of the options, it is the most beneficial on the evidence. It is as dynamic as the model can carry: per task, mid-run on evidence, and across iterations through verified evidence. Saved routes are promoted, not free memory. Harness self-evolution stays off until a regression suite exists (I2). The fence never becomes dynamic. Context cost is lowest where it matters: D3's evidence records are compact, D2's resets cut the peak, and tool creation is limited to models that profit from it. **Not decided.** The thresholds (when to replan, when to reset, which tier a model belongs to) are pilot parameters under D-18.

### 11.3 What no source shows yet
Peak per-request context for any scope; a matched comparison on professional brownfield work (H01 / E7); how often agent-written routes contain coordination bugs; whether a saved-route library helps frontier models on software.
