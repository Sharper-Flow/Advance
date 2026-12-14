# Charcoal and Intent Contract elicitation (research, 2026-12-11)

**What this is:** a read of `Sharper-Flow/Charcoal` and the research it ships, done because Jon pointed to it as the reference for how a TurboGoost agent should elicit intent up front. Jon, 2026-12-11: "An EXTENSIVE amount -- this is part of the goal -- the agent must elicit as many possible answers from the user about the things that are in user ownership domains as possible UP FRONT. see Sharper-Flow/Charcoal and the research in that repo" (recorded in [principles section 11](../../../core/agreements/principles-and-decisions.md)).
**What this is not:** an agreement or a technology choice. Nothing here selects Charcoal, MCP, a store or a host. Proposals drawn from it are in [core/proposals/intent-contract-elicitation-proposal-2026-12-11.md](../../../core/proposals/intent-contract-elicitation-proposal-2026-12-11.md), not approved.

**Source read:** `https://github.com/Sharper-Flow/charcoal`, public, shallow clone of `main` at commit `1a17b17e48da8c4f422e56ad4eac9e4a67fc4905` (committed 2026-12-03). Read in full: README, product vision, command specification, elicitation-engine specification, decisions CHD-0003 to CHD-0009, both skills (`coal`, `sear`), research index and chapters 02, 03, 04, 07, 08, 11, 16, 17, the concern-and-evidence-linkage and tool-surface notes, and the parts of `server/src/engine.ts` and `findings.ts` that define the record model. Skimmed: chapters 12 and 14, the sources register, the test traceability table. Not read: chapters 01, 05, 06, 09, 10, 13, 15, 18, the remaining server and test code, brand files.

## Labels used in every file
| Tag | Meaning |
|---|---|
| **[R]** | Read directly in the Charcoal repo (path given) |
| **[R-E x]** | External evidence as Charcoal's research reports it, with Charcoal's own strength label x (Measured, Observational, Vendor, Practitioner, Judgment) and its check status (primary text read, or reviewer-reported). **Not re-read by me** |
| **[A §n]** | TurboGoost agreement, section n of `core/agreements/principles-and-decisions.md` |
| **[I]** | My inference |
| **[N]** | New proposal for Jon, not approved |

## Files
| File | Question it answers |
|---|---|
| [01-what-charcoal-is.md](01-what-charcoal-is.md) | What Charcoal is, what it does, its status, and the operator's own words on principles |
| [02-research-findings-and-evidence.md](02-research-findings-and-evidence.md) | What its research says about elicitation: methods, findings, evidence strength, gaps |
| [03-how-charcoal-elicits.md](03-how-charcoal-elicits.md) | The mechanics: question generation, ordering, batching, coverage, stopping, storage, testability |
| [04-fit-to-turbogoost.md](04-fit-to-turbogoost.md) | What carries over as is, what needs reshaping, what conflicts with agreements, and the extensive-elicitation versus minimum-context tension |

## Headline [I]
1. Charcoal is the closest existing design to what Jon asked for. Its problem statement is Jon's: "Agents often miss questions that should be asked or clarified during planning and instead have to ask questions during implementation" [R, vision]. It is a working, tested engine for `/coal` and `/sear` (OpenCode verified, Claude Code not yet run) [R].
2. Its research does **not** say "ask few questions". It says *ask only what evidence cannot settle, but leave nothing material unsettled*: investigate facts, ask every decision that could change the result, record each answer as a decision, cover a catalogue of concerns the user did not raise, and stop on sufficiency criteria, not on a count. That reads "extensive" as **coverage**, which is compatible with Jon's wording.
3. Its strongest transferable pieces for TurboGoost: the fact-versus-decision split, a recommendation and consequence with every question, dependency-ordered asking with batching only of independent questions, a concern catalogue where every item needs an explicit disposition, decisions (with the user's quoted binding wording) instead of transcripts, observable acceptance checks for every critical requirement, a sufficiency stopping rule, and a findings index delivered by decision kind.
4. Its research chapter 07 already contains a list of **decisions the user and team own** and a decision record with "Decided by the user/team / Agent may decide; report rationale / Ask before deciding" fields. That is close to the decision-rights map TurboGoost needs for "who decides depends on who owns the domain" [A §11].
5. The main reshaping: Charcoal elicits requirements **and design** as one specification, in a fixed phase order, before any implementation. TurboGoost agrees the Engineering Plan is agent-governed and that architecture proceeds in incremental architect-then-implement loops [A §3, §5]. So the extensive up-front pass should cover the user-owned Intent Contract only, and Charcoal's design phase splits between the Contract and the Plan.
6. Extensive elicitation and minimum context do not collide if answers live as small scoped records and executable checks outside any working context, and each agent receives only the clauses whose scope matches its task. Charcoal's own vision goal I ("Lean always-loaded context") and its compaction research point the same way.
