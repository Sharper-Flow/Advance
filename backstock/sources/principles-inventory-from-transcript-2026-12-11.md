# Principles inventory extracted from the conversation transcript (2026-12-11)

**Status:** source extract, not an agreement. It lists what Jon said in the foundational conversation, quoted from the transcript, and whether each item already appears in [principles-and-decisions.md](../../core/agreements/principles-and-decisions.md). Nothing here changes the agreements. Wording is Jon's speech-to-text as recorded, including fillers.

Transcript: `backstock/history/reconciliation-package-2026-12-10/03-reconciliation-2026-12-10/evidence/conversations/6b180718-01dc-83ea-88fd-75aab0401111/TRANSCRIPT.md` (page JSON files alongside hold the same turns; the transcript's one-line view cuts some messages, the JSON does not). Turn IDs below are user message IDs.

## 1. The "second principle" (Q19): the exact passages
Jon's own words, `page-011.json` (transcript around lines 5073 to 5079), turn c86ae15a-1af7-4ed8-b994-dbb2498b001f:

> "And so two things I really wanna highlight, um, that are are important. Um, Number one, that we, we want to let agents, you know, do the sort of experimentation and everything that we talked about before, but"

The next messages (47da41b5, c248ee23, cdc8da28, a few seconds later, same stream):

> "Um, we want, um, We want agents to develop with a model of um, It's hard because I wanna say simplicity and clean, but what is clean code to a user is different than what is clean code to an agent because an agent most needs uh, things to be organized, semantically. And so, because that's how it finds things. And so everything that an agent does in this, both in terms of how we set everything up within this future harness project, as well as how it is instructed to code, should be, should have that in mind that it should choose, uh, the solution that gets the requirements and acceptance criteria done with, with, with the product that ends in the most Like clean, uh, architecture that's specifically semantically sound for the agent and for future agents, that's really what's important here because we're trying to drive a, um, you know, if a an like, uh, an agent uh, creates clean code for human eyes, um, that's good because agents have been trained on human code, but what we really want is for our code to be written and architected in a way that is really sharp for agents to be able to look through and find things and track things and solve things"

**What the record shows (not an inference about intent):**
- Jon announced "two things". He started "Number one" (let agents experiment, "but ...") and the sentence was cut at "but".
- The following message could be the completion of that "but" clause (agents may experiment, but the result should be chosen for semantic architecture), or a separate item. The record does not settle which. No message ever begins "Number two" or "second".
- Later the assistant said "we explored the first one, architecting for semantic discoverability ... but we never got to the second" and asked what it was. Jon replied (turn 58d8bd6c): "I don't know. We have research, or sorry, we have notes here um in this conversation about the different pillars and major things we were talking through". The assistant then declined to invent it (`TRANSCRIPT.md` lines 5522 to 5558).
- Conclusion: the second principle was **announced and never stated** in this transcript. Two readings are possible (a) Number one = experimentation-with-a-"but"-clause and Number two never stated, (b) Number one = experimentation, Number two = semantic architecture, which is already in principles section 3 last bullet. Jon to say which, or whether something else was meant. Not resolved here.

## 2. The proximity metric (Q16): the exact passage
Turn 93b5c7cf-3638-4b03-84db-742467337aa7 (`page-010.json`; truncated in the transcript at "for instance, I know, a"):

> "Um, for instance, I know, and I'm not sure if we have this in our research, um, but there's a, uh, measurement of, um, like, uh, how near, uh, different definitions of things are. Uh, but yeah, you can you can look that up and pull from our research"

So the recall is "a measurement of how near different definitions of things are". The assistant's answer offered cohesion, coupling, code locality, conceptual distance, change locality and graph-hop distance as candidates and said it did not find a confirmed match. Not identified. "Near definitions" may be about proximity between symbol definitions and their uses (hop distance), semantic similarity between definitions, or something else. Jon to confirm, or accept a survey as the answer.

## 3. Principles Jon stated, with status against principles-and-decisions.md
| Jon's words (turn) | Status |
|---|---|
| Software factories as an anti-pattern: "It's about the journey, not the destination" (b016cdf0) | In section 1 (continuous discovery, no false certainty) |
| Both agent and user "don't know what they don't know" (362adf76); agents should look things up and check docs "sparing no expense" because lookup is cheap, in the first context-gathering steps (ca104792) | Partly. Section 3 has research-before-reinventing and assumption challenge; "cheap lookup, gather context in early steps" is not explicit |
| Agent should challenge its own "I don't need to look that up" (81aaa39 / 89a579f1) | In section 3 (independently verify foundational assumptions) |
| Order work by context and what is cached, not strict roles (b9a9f1f6, 631bacdf) | Partly (section 3 dependency/context locality; "dynamic roles over strict roles" implicit) |
| Do not hand a big finished tech spec to an implementation loop. Architect the first part, implement, then architect the next (12cd5edb, ad793d30) | Partly: section 3 "sufficient agreement scaled to risk"; incremental architecture-then-implementation loop is not explicit |
| Verification agent "raises their hand" and it goes back to the architect (95355a69) | Partly (independent verification, escalation); handback-to-architect not explicit |
| Architect can dynamically call small-model sub-agents to try things (93479a45) | In section 3 (dynamic recruitment) as a candidate |
| Library swap by an agent without user approval, listed in an end-of-work report of everything swapped or decided (194a8ee7, 15b0b55e) | Swap authority yes (section 3, 4). **The end-of-work report of agent-made decisions is not stated explicitly** |
| Traceability should be a harness tool, not context and tokens (55980977) | In section 3 (instrumentation over narration) |
| Git snapshot at plan agreement; git diff shows agent decisions; plan is current truth, not history (e59d2e77, d731aea3, 15493cbb) | In section 5 |
| Two documents split by authority; high-level acceptance criteria and requirements need user approval (e68d4d22, 9693a0b7) | In section 5 |
| Clean for agents means semantically organized, for current and future agents; the solution that meets requirements and acceptance should be chosen for that (47da41b5, c248ee23, cdc8da28) | In section 3 last bullet |
| Do not reinvent the wheel; "we might want to build our own wheel" but take inspiration from existing work; assume the knowledge exists (93b5c7cf) | In section 3 |
| Banner example: user-judgment pillar covers it; agents can propose a change (3b7f59ed) | In section 4 examples |
| Smaller, cheaper or local models made viable by orchestration (research track added at transcript ~3290) | Only as hypothesis (H07, tier) and brief 06. Not a stated principle; **it is a research track, not in principles or open questions as such** |

## 4. Not found
No principle was found in the transcript beyond the items above that is missing from the agreements, except the three flagged: end-of-work report of agent-made decisions, incremental architect-then-implement loops, and cheap-lookup-in-early-steps. They are candidates for Jon to confirm, not additions. Other earlier ChatGPT conversations in the archive are short (under 8 KB) and contain no further principle statements. Historical note versions under `backstock/history/.../01-research-and-history/03-history/` were not re-read line by line for this inventory.

## Update 2026-12-11 (later)
- The share-recovery thread confirmed the same transcript content: the second item is never stated.
- Jon's later clarification of semantic architecture is recorded in principles section 3. It does not settle the Q19 numbering.
- The recovered addendum (backstock/history/share-recovery-2026-12-11/reconstructed/) raises open questions not previously in open-questions.md: which events require an Engineering Plan checkpoint, how approved intent amendments propagate to active branches/agents, how experimentation is bounded and promoted. Researched in round 3B.
