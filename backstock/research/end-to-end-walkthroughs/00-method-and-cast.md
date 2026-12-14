# 00. Method, cast and the context yardstick

**Round:** R-B from the [completion tracker](../../../core/synthesis/completion-tracker.md) section 5. **Date:** 2026-12-11. **Kind:** reasoning only. No code, no experiments, no technology selected. omp.sh appears only as the working assumption for the measured floor figures [A §11].
**Labels:** [A §n] agreed (principles file section), [P name] an existing proposal not yet approved, [N] new in this round (a proposal, not approved), [E] external evidence with grade, [I] inference made here, [O] open. Every finding below is a finding about the *design on paper*; none has been tested.

## What was walked
The design as it stands on 2026-12-11: the ten components C1 to C10 and the ten lifecycle steps in [architecture-components-and-flows.md](../../../core/synthesis/architecture-components-and-flows.md) v0.6, the agreements in [principles-and-decisions.md](../../../core/agreements/principles-and-decisions.md) sections 1 to 12, and every proposal in `core/proposals/`, *assumed approved where it fills a join* (so the walk tests whether the proposals, taken together, actually close the joins). Where a proposal and an agreement disagree, the agreement wins and the disagreement is a finding.

## How each walk is recorded
Each walk file has the same parts:
1. **Scenario and starting state** (which records already exist).
2. **Step table:** lifecycle step, component, who decides (domain: Jon, agent, constraint, or plain code), records read, records written, what a model sees at that moment and roughly how large it is, and where enforcement acts.
3. **Findings**, each typed:
   - **U** undefined: the design does not say what happens.
   - **X** contradictory: two parts say different things.
   - **R** missing record or interface: the step needs something the record catalogue or interface list does not have.
   - **C** excess context: the step makes a model see more than it should.
   Each finding names the join (J1 to J24) or tracker part (T01 to T34) it bears on, or is marked **new**.
4. **What worked:** joins the walk crossed cleanly, so the consolidation does not reopen them.

## The cast
| Role | What it is | Context floor used in the estimates |
|---|---|---|
| Jon | Owner of the Intent Contract and user-owned domains; not a component [A §5] | n/a |
| Elicitor | A model in a short fresh context, one area at a time [P class-7 §3] | ~1.3k (read plus ask tool; estimate by analogy) |
| Investigator | Throwaway lookup context that returns one bounded finding record [P N8, J22] | ~1.3k (read plus bash) [E MEASURED for this tool set] |
| Architect | Model that revises the Engineering Plan one increment at a time [A §3] | ~1.9k (estimate; read, write, bash, edit) |
| Builder | Model executing an increment in an isolated workspace | ~1.9k [E MEASURED: four tools, replaced 1,200-character prompt] |
| Verifier | Fresh-context author of acceptance from the Contract [A §9 P8] | ~1.3k [E MEASURED: two tools] |
| Challenger, adjudicator, judge | Other fresh contexts named in proposals | ~1.3k |
| Harness code | C2, C3, C4 (code part), C7, C8, C9, C10 | no model context |

## The context yardstick (estimates, [I] unless tagged)
Jon's measure is the size of what a model sees at once [A §11]. The walks estimate the **peak** (M2) of each model context with these working figures:
| Item | Figure | Basis |
|---|---|---|
| Floor | as above | [E MEASURED] for builder and two-tool roles; omp default is 7.9k |
| Task brief | target ~1.5k | [P N8] placeholder |
| Mandatory set | ~0.5k (about ten one-line rules) | [P N8] placeholder |
| One source file read | 1k to 4k | [I] typical 100 to 400 lines |
| One test run's output | 0.3k to 3k | [I] |
| Rejection payload with pointers | ~0.5k | [P N8] payload cap placeholder |
| Finding record (bounded) | ~0.2k to 0.4k | [P J22]; Charcoal's 400-character summary cap [R] |

A builder that starts at ~3.9k (floor, brief, mandatory set) typically peaks at **12k to 25k** after reading a handful of files and running tests twice. That observation recurs in every walk and is finding X-1 in the consolidation: the brief is a small share of the peak; the peak is set by accumulated tool input and output, so the lever is the per-increment context-length cap and paged reads (J21), not trimming the brief.

## Limits of this method
- Paper walks find joins that are missing or contradictory. They cannot show that a filled join works; the experiments E1 to E9 do that.
- Size figures are estimates to compare designs, not predictions of TurboGoost's real numbers (no TurboGoost figure exists, [O C1]).
- The minimum record schema is being defined in parallel (round R-A). Where a finding depends on a field or record type that round may add, it is marked **schema-dependent**.
