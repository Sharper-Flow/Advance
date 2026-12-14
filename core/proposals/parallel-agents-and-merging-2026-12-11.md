# Parallel agents and merging: options and proposal (2026-12-11)

**Status update 2026-12-11: approved by Jon (principles section 10).** Original status: PROPOSAL, nothing here is agreed. Written for Jon's question: many agents on different work items that may or may not overlap; when do they merge to main, should they check what other active agents are doing, or does it not matter. Stays theoretical; selects no technology; does not depend on omp.sh.
Labels: **[A]** agreed (principles-and-decisions.md) · **[H]** hypothesis · **[P]** proposal here · **[E-H/M/L]** external evidence with confidence · **[I]** my inference · **[U]** unvalidated.
Evidence and read depth: [backstock/research/parallel-agents-merging/](../../backstock/research/parallel-agents-merging/README.md). Earlier brief: concurrency-and-coordination (backstock/history/ and backstock/research/briefs/topics/). Every evidence item was read in targeted summary, none in full text.

## 0. Short answer (proposals, for Jon to approve or change)
1. **When to merge:** merge each *verified increment* as soon as it passes a serialized, test-gated queue, not at "task done" and not in long batches. Work that is exploratory, unverifiable, or reserved for Jon stays on its branch, parked. [P]
2. **Should agents check on each other:** no. Agents never poll or read a roster of other agents. The harness does the checking and tells an agent something only when an event concerns it. [P]
3. **Does it not matter:** it matters for three narrow kinds of overlap (semantic or contract breakage, duplicated work, shared non-file resources) and not for the rest. How often they happen is unmeasured anywhere, so the proposal is: start with the cheapest layer plus instrumentation, and add awareness only when measured rates justify its context cost. [P]

## 1. What is already agreed and constrains this [A]
- The agent works on the problem; the harness manages what it needs to know (§7). Context is ephemeral, task context delivered just in time, released at boundaries.
- Promotion has stages: task-local proposal, validated candidate, owner-accepted durable; the gate sits outside the proposing agent; reserved classes need Jon; park when the approver is unavailable (§9, P3, P8). Records carry the Intent version they were checked against, so stale results are detected by comparing stamps (P7).
- Tasks declare a working set; the harness checks edits against it; folders are a scope predicate, never an authority (P10). Prohibitions are enforced outside the model (P10, §4).
- Exploratory code: promote findings, not code (P5). Independent verification, not self-attestation (§3). Agents may question rules but not silently override (§4).
- Cost is judged as the cost of correct context per accepted outcome, not raw tokens.
- Open [H]: single writer vs shared writers is H11, still unresolved (FULL-PICTURE).

**Framing [I]:** merging to main *is* a promotion event. So the merge question is mostly already answered by the agreed promotion ladder; what remains is timing, the gate contents, and how concurrent promotions interact.

## 2. Reframing the single-writer vs shared-writers tension [I]
There are three separate places a "writer" decision can sit, and the open tension conflates them:
| Layer | Single | Shared |
|---|---|---|
| Workspace | one tree for everyone | each agent its own isolated worktree or copy |
| Ownership of a path or resource during a task | exactly one owner | many may edit |
| Integration into main | one serialized point | concurrent pushes |
Evidence supports isolated workspaces [E-M/L: soft shared-tree isolation scored below one agent, worktree+test gate above it, one preprint] and a serialized integration point that is *not an agent* [E-L/M: Cursor dropped its integrator agent as a bottleneck; GitHub and Zuul queues serialize mechanically at scale, E-H mechanics]. Ownership is the layer where evidence is thin (hand-declared scopes, small studies). So the realistic framing is **many isolated writers, one deterministic integration point, ownership as an admission hint rather than a lock.** This is a hypothesis to test, not a result: no matched comparison exists.

## 3. Question 1: merge timing and gates

### Options
| Option | What it is | Evidence | Context and token cost | Main risk |
|---|---|---|---|---|
| M1 Per verified increment via gated queue | Small units merge as soon as gate passes | Trunk-based development, E-M (human teams); Crystal: conflicts last days, 20% of unmerged-clean states later conflict, E-M; queue mechanics E-H | Low: each agent's brief is rebuilt from current main at boundaries anyway [I]; rework per conflict stays small | Needs increments that are independently valid; half-finished features reach main unless hidden |
| M2 Accumulate on a feature integration branch, merge once | Feature-level batch | Opposite of TBD guidance; Crystal persistence data argues against delay | Higher: longer divergence means larger conflict repair in fresh contexts | Late, large, expensive conflicts; main stale for others |
| M3 Direct concurrent push to trunk, no queue | Workers rebase and push themselves | One self-report: hundreds of workers, "minimal conflicts" (Cursor, E-L/M, no rate) | Lowest ceremony | No gate against combined breakage; relies on tests per push; unmeasured |
| M4 Stacked or dependent chain | Consumer starts from producer's unmerged branch; tested speculatively on top | Zuul speculative gating E-H mechanics; tradeoff stated: failures force restarts | Medium; failure cascades redo downstream agent work | Wasted agent tokens when a producer is rejected |
M1 with M4 only for declared dependencies is the combination I would test first [P]. Stacked tooling beyond Zuul's analogy was not researched.

### Gate contents (what must pass to enter main) [P unless noted]
Each item is a predicate, so it costs no model context unless it fails:
1. Tested against *current main plus changes queued ahead* (merge-queue semantics, E-H). Textual merge alone is not enough: a third of clean textual merges still broke build or test in Crystal's data [E-M].
2. Deterministic gates: build, tests, protected-path rules, working-set check (P10) [A direction].
3. Intent-version stamp equals current; a stale stamp bounces the change for a re-check, not a rewrite (P7) [A].
4. Independent verification where the Engineering Plan requires it (§3 [A]); reserved-class changes park for Jon (P1, P3) [A].
5. Exploratory-origin code is refused unless it came through the provenance-labelled route (P5) [A].
Failure payload to the losing agent: current main state, the diff since its base, the conflicting or stale items, and a reason. Evidence this helps: one preprint (STORM) [E-L/M, not re-read this round].

### Sync points for agents in flight [I]
A long-running agent drifts from main. Cheapest rule: **sync at boundaries the harness already creates** (fresh-context task builds). The harness trial-merges in the background; the agent learns of drift only if the trial merge fails or tests fail. Cost when nothing conflicts: zero tokens.

### What this does not decide
Increment size, what counts as "independently valid," whether features hide behind flags (not researched), the queue's concurrency window (Zuul adapts it by failure rate, E-H), and whether Jon wants a person in the loop for non-reserved merges (P2 and P3 already say not).

## 4. Question 2: should agents know about other active work

### Options
| Option | Agent sees | Evidence | Cost of correct context | Weakness |
|---|---|---|---|---|
| A0 Nothing; gate catches problems | Only its own task, plus rejection payload | Cursor workers "without coordinating" E-L/M; uncoordinated arm in NP-Bench failed live breaking-contract tests (clean integration 0 live) E-M/L | Zero standing; rework cost on failure | Duplicate work and late semantic breakage; Cursor notes drift and duplication without structure |
| A1 Harness-mediated, event-triggered | Nothing until: (a) admission finds an overlap with a declared working set, (b) a merge changes something in its declared read or write set, (c) a gate rejection | Declared scope + ordering: E-M/L (NP-Bench). Completed-change note recovered 82% in constructed cases (stale), E-M/L, oracle condition | Tokens only on events, ~130-token notes in the one study; zero otherwise | Depends on accurate working sets; notes are an oracle condition, generating them online is untested |
| A2 Harness-managed roster or feed injected into every brief | A summary of what each active agent is doing | No effectiveness evidence found for any tool doing this | Standing cost grows with active agents; staleness | Violates "harness manages what it needs to know" by default; feed content is untrusted-input risk [I] |
| A3 Direct agent-to-agent awareness and negotiation | Mailboxes, claims, broadcasts, free chat | Claude Code teams and MCP Agent Mail provide it; no outcome data; Claude docs themselves advise file ownership over reliance on messaging and warn token use and coordination overhead grow with teammates | Highest and unbounded; each agent spends context reading and replying | Peer negotiation had no evidence of benefit; Cursor moved away from flat self-coordination |

### Test of the "harness-managed awareness" fit
The fit with the north star is real but only partly tested:
- **Supported:** execution-based detection (trial merge, build, test) beats guessing from declared files for textual conflicts, and a replay costs ~0.02 s (MergeGym, E-M/L); 47% of textual conflicts occurred between PRs with disjoint file sets, so declared sets alone would have missed them. Declared scope admission helps with planned contract changes (NP-Bench, E-M/L).
- **Not supported or unknown:** how often semantic overlap occurs between parallel agents. Constructed tasks: 97% interference. Real reviewed PR pairs: 1 in 834. Both authors say the number does not estimate practice; the missing data is agent execution records before review. So whether A1 notes ever fire often enough to pay for themselves is [U].
- **Falsifier:** if instrumented real runs show semantic overlap near zero beyond what the gate already catches, A1's notes are pure overhead and A0 plus gate suffices. If duplicate work or contract breakage is frequent, A1 earns its place. A2 and A3 have no supporting evidence either way.
- **Unmeasured everywhere:** token cost of A1 events versus rework cost of A0 failures.

## 5. Overlap detection and resolution

### Detection layers (cheapest, most exact first) [P ordering; evidence as listed]
| Layer | Catches | Evidence | Cost |
|---|---|---|---|
| D1 Trial merge against other active branches and main | Textual conflicts, exactly | MergeGym: replay median 0.02 s, "verify everything"; Crystal | Machine only |
| D2 Trial build and tests on the trial merge | Build and test breakage a clean merge hides | Crystal: 33% of clean textual merges still broke | Machine only; test time |
| D3 Declared working sets (files, declared interfaces consumed or produced, non-file resources like migrations, ports, environments) | Planned overlap, duplicated intent, shared resources, before any code is written | NP-Bench E-M/L; non-file clashes E-L (practitioner) | A few lines per task; the declaration must be accurate |
| D4 Dependency or symbol analysis | Semantic reach beyond declared sets | Not researched | Unknown; relates to the graph hypothesis (H12) |
| D5 Agent self-report of overlap | What the agent happens to notice | No evidence | Model tokens; must not be the only detector (no self-attestation, §3 [A]) |
A weakness to note: a working set declared by the same agent that will violate it is not independent. Per P10 the harness checks edits against it; per P1 classification uses observable facts, not the proposing agent's say-so [A].

### Resolution options when two active items overlap
| Option | Mechanism | Evidence | Note |
|---|---|---|---|
| R1 Serialize | Second item waits for first to merge, then starts from new main | Claude docs advise sequential work for same-file or dependent tasks; ordering by producer first in NP-Bench | Loses parallelism, zero rework; right when overlap is declared up front |
| R2 Later one rebases in a fresh context | Loser gets the rejection payload and repairs | Cursor: workers resolve their own conflicts; STORM E-L/M | Default for textual conflicts [P] |
| R3 Integrator agent merges both | A dedicated resolver | Cursor removed it as a bottleneck | Not recommended as a standing role; a one-off context may be spawned for a hard conflict [I] |
| R4 Escalate | Conflict touches reserved classes or the two sides' intents genuinely disagree | P1, P3 [A]: park, work not dependent on it continues | Authority-aware conflict rules are in round6 G1; same-scope disagreement is an error to escalate, not to resolve by recency [from FULL-PICTURE D10, proposed] |

### Concurrency cap
Vendor guidance 3 to 5 agents (Claude Code docs); an earlier preprint was read as finding four beat eight (CAID); round-8 check: that is now low evidence (E-L), the headline gains were one model only (about +6 on Sonnet 4.5), and soft isolation without worktrees scored below a single agent. Treat the cap as a measured parameter, not a constant. [P]

## 6. Where Concord comes in
Concord has a role for sequencing across concurrent work (Concord-RTE) and expected-version optimistic concurrency for its own state (K9 in the Concord deep read). I did not find in what the project holds how Concord handles merge timing or overlap between agents; the Go core was not traced. [U]. The Concord thread covers what to keep.

## 7. Cost summary (cost of correct context, per accepted outcome)
- A0 plus gate: no standing context; failure cost is rework in a fresh context plus test compute.
- A1: context cost only at events; gate predicates cost no model tokens unless failing.
- A2/A3: standing context scaling with agent count; no evidence of benefit.
- Rework cost is the number nobody has measured; the instrumentation proposed below is how to get it.

## 8. Proposed minimum, in layers (each added only if the previous is shown insufficient) [P]
1. Isolated workspace per agent; one serialized, test-gated integration queue that is deterministic, not an agent (M1).
2. Instrumentation from day one, recorded by the harness not narrated: conflict, rejection, retry and re-verification counts; cause of each failure (textual, build, test, semantic); tokens spent on repair; duplicated-work incidents. This produces the missing real-world rate [A: instrumentation over narration].
3. Task working-set declaration with non-file resources (already approved direction, P10); admission serializes declared overlaps (R1) and warns the planner of duplicates.
4. Background trial merge and test at fresh-context boundaries; agent notified only on failure.
5. Contract-change notes to agents whose declared sets include the changed interface, only if layer 2 shows semantic breakage frequently enough.
6. Anything like A2 or A3 only on evidence.

## 9. Proposed experiment (cheapest first; needs Jon's go-ahead) [U]
Run 4 agents on 12 to 20 work items drawn from Jon's repositories if he agrees, with a mix of disjoint, overlapping-file and shared-interface items, under A0, A1 and R1 arms, with the layer-2 instrumentation, measuring accepted outcomes, rework tokens, and notes' token cost. Not run; no spike has been done. It would be designed alongside the matched orchestration comparison (round6 G6).

## 10. What only Jon decides
Whether merge-to-main is allowed without Jon for non-reserved changes (follows from P2/P3 as approved, but he has not said it about merges specifically); whether main may ever contain unfinished-but-valid increments; whether any agent-to-agent awareness is acceptable on principle; increment size; whether the repositories are the test bed; whether the above proposals become agreements.

## 11. Residual unknowns
All numbers above are from preprints, vendor documents or small studies read in summary. The CAID gain figure is resolved by round 8: +14.7 and +25.6 were MiniMax 2.5 only, about +6 on Sonnet 4.5 (see `research-gap-proposals-2026-12-11.md`). Awareness research (Palantír and successors) was not read. Real overlap frequency among parallel agents is unmeasured.
