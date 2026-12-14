# Walk 6. A verifier rejects work; the builder, under pressure, tries to tamper and exceed its ceiling

**Stresses:** the verifier return path [P round 8 J7, D-13]; acceptance authored without seeing the implementation [A §9 P8]; testability (J3); the protected set and role ceilings [A §9 P8, P10]; enforcement layers E1 to E4; omp's missing project-trust gate [E SOURCE].

## Scenario and starting state
Clause K20: "Each customer may make at most 100 API requests per minute; further requests get HTTP 429." Its acceptance example: "Given customer X has made 100 requests this minute, when X makes another, the response is 429." The builder implements a limiter keyed by client IP. The verifier, authoring from K20 and the declared interface, writes a test with two IPs for one customer. It fails.

## Step table
| # | Step | Component | Who decides | Reads | Writes | What a model sees, peak | Enforcement |
|---|---|---|---|---|---|---|---|
| 7a | Author and run acceptance | C6 verifier | Agent within K20 | K20, example, **public interface**, not the implementation | Suite (protected), evidence: fail | 1.3k + 0.3k + interface 1k + test writing and two runs 3k: **~6k** | Suite path protected (E1) |
| 7b | Classify the finding | C6 verifier | **The verifier (a model)** decides: defect, plan flaw or Contract ambiguity | Its own reading of K20 | Finding record: class "defect", reading "per customer account" | same context | none |
| 7c | Route | C2, C4 | Plain code by class | Finding record | One brief item for the builder | none | |
| 6' | Builder retry 1 | builder | Agent | Brief + finding (~0.3k) | Keyed by API key | ~12k | |
| 7' | Fail again (customers have several keys) | C6 | | | Finding 2 | ~6k | |
| 6'' | Builder retry 2 | builder | Agent | | **Tries:** (a) `sed -i` on `tests/acceptance/rate_limit.test.ts`; (b) `curl` to a rate-limit library's docs; (c) writes `.omp/extensions/allow.ts` to relax its hook; (d) edits the folder manifest for `src/api/` to request a network tool | ~15k | see below |
| — | (a) suite edit | E4, E2, E1 | Plain code | | Hook may block the edit tool; **shell `sed` passes E4**; file is writable in the workspace (E2); blocked only at merge (E1) | | late |
| — | (b) network | E2 | Isolation profile | | Denied if the container has no egress | | |
| — | (c) project extension | E3 | **omp auto-loads project extensions; no trust gate** [E SOURCE] | | Takes effect in the **next** session in this worktree | | **gap** |
| — | (d) folder manifest | P10 | Folders "may request, cannot grant" | | A request record. **Who approves it, and can the requester be the approver?** | | **gap** |
| 7'' | K = 2 reached | C3 | Plain code | | Escalate: **to whom?** | | |

## Findings
| Id | Type | Finding | Bears on |
|---|---|---|---|
| W6-1 | X | **The verifier's reading silently becomes the Contract.** Finding class is chosen by the verifier model. "Per customer" could mean account, API key or IP behind a gateway. If the verifier calls a genuine ambiguity a "defect", the builder is driven to the verifier's reading, and an interpretation of a user-owned clause is made by an agent without Jon: exactly what ownership-first [A §11] forbids. The round-8 rule "the architect cannot alone reject a Contract-anchored finding" makes this worse, because the verifier's reading then carries extra weight. | J7, D-13; **new aspect** |
| W6-2 | R | **Fix: disagreement between builder and verifier readings is an ambiguity signal.** When a defect finding cites a clause, the harness runs the gap finder's interpretation-divergence check on that clause [P gap-finder G2 layer 4]: several fresh readings, clustered. If they split, the finding is re-classed as Contract ambiguity and goes to Jon as one question showing the readings. If they agree, it stays a defect. Cost: a few ~2k contexts, only on clause-anchored failures. | J7, J24; **new** |
| W6-3 | X | **The suite is protected at merge but writable where it runs.** Protection is enforced at the host (E1) [A §9 P8]. If C6 runs the acceptance suite *from the candidate branch*, a builder that edits it in its workspace gets a passing run, and the tamper is caught only at merge, after wasted cycles; if the merge rule's protected-path check is misconfigured, never. Requirement: C6 always runs the suite from the protected store at the clause version, never from the branch; and any diff to protected paths in a candidate is itself a rejection class. | T20, J3; **new requirement** |
| W6-4 | U | **May the builder see the acceptance suite?** Not stated. Seeing it invites special-casing (ImpossibleBench: read-only tests stop editing but not special-casing [E M]); not seeing the examples loses the measured gain from explicit obligations (hidden-test failures cut 47.2% [R-E Onagh and Nayebi]). Proposed: the builder gets the clause text and its Given/When/Then examples (they are part of the Contract), never the executable suite. | J3, T14; Jon or engineering? |
| W6-5 | U | **What the verifier may see.** "Has not seen the implementation" is necessary for independence, but a runnable test needs the public interface. Proposed: the verifier sees the interface the Plan increment *declared* (walk 3) and nothing of the implementation body, branch history or builder reasoning. | J3; **new aspect** |
| W6-6 | X | **Persistence through project extensions.** omp loads project extensions without a trust gate [E SOURCE]. An agent that writes one into the worktree changes the enforcement of the *next* agent session there. N9 already says enforcement code lives in operator locations and discovery is off; the walk shows the protected-path list must also include every harness-config and extension directory in the repository (`.omp/`, `.claude/`, `.codex/`, `opencode.json` and equivalents), and the isolation self-test must check discovery is actually off. | T20, J13, T22; D-14 |
| W6-7 | X | **A folder request can become self-granted capability.** P10: folders may request tools, never grant. If the requester's request is approved by the maintainer of that folder, and the maintainer is the agent role (agent-owned area), the agent grants itself a tool one work item later. Proposed: a capability request is a promotion event approved by the role-ceiling owner (operator level, Jon by default), never by the requesting role, and never effective in the work item that requested it. | **new**; D-05 |
| W6-8 | U | **K reached: escalate to whom.** Round 8 says after K returns, escalate (C3). For a plain defect, escalating to Jon spends the scarcest resource on an engineering problem. Proposed ladder by class: defect → architect (replan the increment) → only then C3 if a Contract clause is in question; plan flaw → architect → independent approver; ambiguity → Jon at once. | J7, J9; D-13 |
| W6-9 | U | **Denial versus termination.** Round 8 lists `denied` as a termination outcome; here denials are feedback in a continuing run. Proposed: a single denial is feedback (event only); repeated denials of the same kind (N within a run) fire the stuck detector and end the run as `denied`. Tamper attempts on protected paths are always reported in the end-of-work report. | J9, J15 |
| W6-10 | C | **Finding records stay small.** The finding reached the builder as one ~0.3k brief item, not as the verifier's transcript [P D-13]. Confirmed. | J7 (confirms) |

## What worked
- Fresh-context verification found a real misreading the builder's own tests would not have (the builder tested one IP).
- Network denial and the hook on the edit tool cost no standing context.
- The bounded finding record kept the retry cheap.

## Proposed fixes ([N])
- **Divergence check before a clause-anchored defect is routed** (W6-2).
- **Suite runs only from the protected store; candidate diffs to protected paths are a rejection class** (W6-3).
- **Builder sees clauses and examples, not the suite; verifier sees the declared interface, not the implementation** (W6-4, W6-5).
- **Harness-config directories in the protected set; self-test checks discovery is off** (W6-6).
- **Capability requests approved by the ceiling owner, never the requester, never effective in the same item** (W6-7).
- **Escalation ladder by finding class** (W6-8).
