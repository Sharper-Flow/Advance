# Decision-ready round 2 (2026-12-14)

**Asked by Jon:** "keep pushing and going. find gaps we can research and decide on" (cmsg_01NLY134FkEfRrBkaroxA9bgYGz6U5655pWjn11NaxSP1g). Follows [round 1](decision-ready-round-2026-12-14.md), whose five leans Jon approved as working proposals (principles §13).
**Outcome 2026-12-14:** Jon approved all six leans (R7 to R12) as working proposals (card cmsg_01NLY134FkEfRrBkaroxA9bg3DmpPrvZRNzvhLngwjuDxk; principles §13).

**Status:** our working note. Options and leans; **nothing decided until Jon says so.** Labels: **[A]** agreement, **[P]** proposal, **[E]** external evidence (E19 to E21 in [backstock/research/gap-filling/02](../../backstock/research/gap-filling/02-decision-ready-evidence-2026-12-14.md)), **[I]** my inference.

**How I picked these:** open decisions that round 1's approval now settles in practice, or that new evidence moves. Three of them (R7, R8, R9) mostly follow from the dynamic scope Jon approved (DY-C).

## R7. Fence and route as the frame for orchestration (D-111)
DY-C, approved as a working proposal, assumes it: the route is dynamic, while limits, gates and the merge queue are fixed code the orchestrator cannot edit [A §13 working proposal; P dynamic-orchestration §2]. Evidence: every source that lets models shape orchestration keeps limits outside the orchestrator's reach, and an ungated evolution path kept 40 of 40 injected attacks [E, dynamic-orchestration 01].
**Options:** yes, and revise D14 ("start from the simplest workflow, typed edits only") as the proposal says; yes, but keep D14; no. **Lean: yes, with D14 revised** [I]. DY-C already lets strong models write open-ended routes, which D14's "typed edits only" would forbid.

## R8. Default to a single agent loop when nothing calls for more structure (D-113)
**Evidence [E19]:** vendor guidance is to fold sub-agents back unless the context would bloat, work is truly parallel, or tools conflict. Forcing a specialist sub-agent cost about 55% more in Anthropic's audit.
**Options:** yes; no, always compose a route; decide later. **Lean: yes** [I]. It is the cheapest in context and money, it matches round 1's R3 (fork only for big reads), and it fits "Simple and fast is best".

## R9. The maturity ladder (Concord element 13) in the kept list (D-112)
It is in the kept Concord list as "optional" [A §10, qualified]. Dropping it edits an agreed list, so the call is Jon's. The proposal judged it as product-release staging, workflow-shaped, and already rated weak. P8's promotion stages cover durability, and DY-C's saved-route promotion covers maturing routes [P, A §13 working proposal].
**Options:** drop; keep as optional; decide later. **Lean: drop**, unless TurboGoost comes to model release maturity [I]. That fits Jon's critique of Concord ("too often to make things rigidly workflow-done", §1).

## R10. Should "something like graphify" cover prose, PDFs and images now? (D-105)
**New evidence [E20, L]:** in an independent test, a graph explanation used 83% fewer tokens than opening whole files, but 9% more than careful search with narrow snippets, and it missed one fact. The tester kept it optional and turned document extraction off. No published cost or accuracy figures exist for Graphify's extraction from PDFs, images or Markdown.
**Options:** code plus TurboGoost's own records now, with model-built concept edges deferred until a measured miss; extract prose, PDFs and images now. **Lean: code plus records now** (unchanged; the new evidence strengthens it) [I]. Decisions live in structured records, which covers the "answer is in a decision record" gap without extraction.

## R11. Recommended answers on question cards (D-56)
Current recommendation: every question shows a recommended answer, and critical questions switch to "you choose first" only if a pilot shows many accepted defaults that you later reverse [P]. **Problem:** with no pilot ("we are designing, not yet building" [A words]), that trigger can never fire. **New evidence [E21, M for the pattern]:** people catch surface errors in AI suggestions about 80% of the time, but errors that need task-specific knowledge only 31% of the time. That is the kind of error a recommended default would hide on a critical clause.
| Option | What | Cost to Jon | For | Against |
|---|---|---|---|---|
| RA-A | Recommendation on every question (as now, trigger dropped) | Fewest taps | Fastest | The 31% pattern applies on exactly the questions that matter most |
| RA-B | **Recommendation on every question except critical clauses (D-91's one meaning of critical), where Jon answers first and then sees the recommendation and any disagreement** | One extra step on the few critical questions | Targets the measured weakness only where it matters; a disagreement between Jon and the agent becomes a useful signal | Slower on critical questions; the evidence is about checking figures, not design questions |
| RA-C | No recommendations at all | Most work | No anchoring | Throws away the agent's research on every question |
**Lean RA-B** [I]. The grade is modest, because transfer from figure-checking to design questions is unshown. Jon can reasonably prefer RA-A for speed.

## R12. Intent Contract and rules beside the code (D-102)
Jon's own words already point one way: "Only what we don't want most agents to see should be abstracted and separate from the codebase itself" (§13) [A words]. CAFE(S) placement evidence agrees: the same instruction is noise in a root file and useful beside the code it governs [E M, context-quality 01]. D-86 keeps the hidden tests and gate apart [A].
**Options:** yes, everything except the hidden set (tests, gate, canaries, gold labels) and harness logs and run state lives in the repository, changeable only through protected paths; or a separate store. **Lean: yes** [I]. This is close to restating his words. It is asked only because it moves the Contract's home.

## How Jon can answer
One line: "approve the round 2 leans", or name the R numbers to change.
