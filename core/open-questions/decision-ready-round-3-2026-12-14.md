# Decision-ready round 3 (2026-12-14)

**Asked by Jon:** "keep pushing and going. find gaps we can research and decide on" (cmsg_01NLY134FkEfRrBkaroxA9bgYGz6U5655pWjn11NaxSP1g). Follows rounds [1](decision-ready-round-2026-12-14.md) and [2](decision-ready-round-2-2026-12-14.md). Jon approved both as working proposals (principles §13).
**Outcome 2026-12-14:** Jon approved all leans (R13 to R20) as working proposals ("Approve all", cmsg_01NLY134FkEfRrBkaroxA9bgBhSEsoLpVTuVxoBhLNgUSV; principles §13).

**Status:** our working note. Options and leans; **nothing decided until Jon says so.** Labels: **[A]** agreement, **[P]** proposal, **[E]** external evidence (E22, E23 in [backstock/research/gap-filling/02](../../backstock/research/gap-filling/02-decision-ready-evidence-2026-12-14.md)), **[I]** my inference.

**How I picked these:** two groups. R13 to R15 are moved by new evidence. R16 to R20 follow from what Jon has already said or approved ("we are designing, not yet building"; DY-C; "Simple and fast is best"), so they are mostly bookkeeping. Each still edits a recommended answer, so it is his call.

## Moved by new evidence
### R13. Models never decide in the authority and enforcement path (D-45), and the five-layer decision ladder (D-19)
**Evidence [E23, M]:** model verdicts on code swing with prompt wording. In one study a model's accuracy dropped 15 points under one cue. Judging code against requirements without running it falsely rejected correct code 26 to 88% of the time, depending on the prompt. Checking those rejections by running the code cut false rejection by roughly two thirds.
**Options:** adopt both (models only draft or flag in classification, ownership, merge, promotion and enforcement; the ladder consults records and executable checks before any model call); adopt D-45 only; neither. **Lean: adopt both** [I]. The evidence says exactly what the ladder's order assumes: executable checks first, and a model may raise a concern but never close one.

### R14. How exact the code map must be (D-107)
**Evidence [E22, M, preliminary]:** a language server cost strong models 6 to 118% more tokens when the issue already named the symbol, and agents rarely chose it. It paid off for finding every call site (precision 1.00 against 0.76) and in noisy codebases. For single-file edits and renames, grep did as well or better.
**Options:** name-level first, with exact resolution pluggable and off by default (current lean); exact resolution always; **name-level first, with exact resolution switched on per task kind (find all references, impact of a signature change)**. **Lean: the third**, a refinement of the current lean [I]. omp's built-in language server makes it cheap to switch on when needed (code-map-on-omp proposal).

### R15. Depending on a fast-moving outside tool for the code map (D-108)
No new tool evidence. The base-harness evidence applies: omp shipped five breaking releases in nine days [E7], and graphify's own safety boundary moved between versions [E20].
**Options:** pinned and behind TurboGoost's own verbs, over a thin core of our own (current lean); own the map outright; use the outside tool directly. **Lean: pinned, behind our verbs** (unchanged) [I]. Our verbs are the port, so swapping tools touches only that one layer.

## Follow from what Jon already said or approved
### R16. Turning model steps into code, and self-evolution (D-95)
DY-C keeps self-rewriting harnesses off; saved routes are promoted through the gate (§13). **Lean: yes.** TurboGoost's own editable layer is governed as a project whose Contract Jon owns. Turning a consistent step into code waits until building shows a step that runs often. Switching back to the model never needs approval.

### R17. The deferral list (D-96)
Defer TurboGoost performing external effects (deploys, publishing), the gap finder beyond catalogue and implication map, queue right-of-way tuning and revert chains, the pairwise conflict checker, and parsers for every language. Cut the cheaper-model fallback on budget exhaustion and the residual-gap estimate. **Lean: yes.** It is the "Simple and fast is best" rule (§13), and none of these has measured support.

### R18. Pilot trigger and Concord comparison (D-120, D-121)
Jon: "i do not think we have anything to pilot! we are designing, not yet building. no rush" (§13). **Lean:** the trigger is **the start of building** (the first slice), not a design state. No Concord comparison now; Concord stays a source of elements. Requests Jon makes himself (such as the graphify run) count as allowed one-offs, recorded each time.

### R19. What "the picture is complete" means (D-123)
The project instructions say nothing is selected until Jon says the picture is complete. The plan's current definition (Part 4): "every part agreed, or proposed and answered by Jon, or specified as an experiment with hypothesis and measure, or deferred to implementation with a trigger; no join unaddressed." **Lean: accept it as the definition**, so the remaining open items can be counted against it. He can change any clause.

### R20. Where Jon reads questions and reports (D-122), and the needs checklist (D-128)
**Observed, not assumed:** Jon answers decision cards and typed replies in this project app. **Lean:** design the Human Channel's first target as card-style questions, one at a time, where he already reads, with the terminal as a fallback. Also accept the needs inventory as the checklist for measuring any base harness (D-128). Both are low-stakes and reversible.

## How Jon can answer
One line: "approve the round 3 leans", or name the R numbers (R13 to R20) to change.
