# Decision-ready round 1 (2026-12-14)

**Asked by Jon:** "keep pushing and going. find gaps we can research and decide on" (cmsg_01NLY134FkEfRrBkaroxA9bgYGz6U5655pWjn11NaxSP1g).
**Outcome 2026-12-14:** Jon approved all five leans (R1 to R5) as working proposals (card cmsg_01NLY134FkEfRrBkaroxA9bgUsMoCbi9sxtk5ypemoQFFv; principles §13). They are provisional and open to revision by evidence.

**Status:** our working note. Each item is a decision Jon can make, with options, evidence and a lean. **Nothing is decided until he says so.** Labels: **[A]** agreement, **[P]** proposal, **[E]** external evidence (detail in [backstock/research/gap-filling/02](../../backstock/research/gap-filling/02-decision-ready-evidence-2026-12-14.md) as E17 to E19, and file 01 for E1 to E16), **[I]** my inference. Jon: "we are designing, not yet building" (principles §13), so every item here is a design choice, and none needs a pilot to be decided.

**How I picked these:** open items where research, not a pilot or Jon's private knowledge, was the missing piece, and where new evidence appeared since the proposal was written. Items that only Jon can know, or that only a pilot can show, were left out.

## R1. Who writes the system prompt (D-129)
Jon earlier: "Idk yet. We need to keep the size small as possible" [A words]. Measured: stacked Pi packages add about 60% to omp's starting load; omp's generated prompt is about 15k characters, and about 1.2k with it replaced (base-harness 05) [E H].
**New evidence [E17, M]:** Anthropic removed over 80% of Claude Code's system prompt for its newest models with no measurable loss on coding evaluations. Fixed behavioural rules were replaced by "match the surrounding code", tool guidance moved into short tool descriptions, and verification moved into skills called on demand.
| Option | What | Context cost | For | Against |
|---|---|---|---|---|
| SP-A | omp's generated prompt plus package text, unchanged | About 4k tokens and up, growing with each package | Nothing to write | The largest floor; text TurboGoost does not control |
| SP-B | **TurboGoost is the only writer: a short prompt (identity, the brief's shape, where to look things up), package prompt text suppressed, tool guidance only in tool descriptions, no generic "how to code" rules** | Smallest floor, about 1 to 2k tokens with four tools (measured on 19.4.11) | E17; Jon's size constraint; one owner for the text | TurboGoost must track any omp change to prompt injection points (B15) |
| SP-C | SP-B, but a package may add prompt text if it proves worth its cost on a measured task | SP-B plus each admitted package | Leaves room for a package that earns its place | Needs a measurement, so not until building |
**Lean SP-B, with SP-C as the admission rule later** [I]. The line E17 draws matters: **owned constraints** (Jon's clauses, project prohibitions) are still delivered by scope, but **generic behavioural rules** are not written for frontier models.

## R2. Search by meaning, or names plus the code map (D-106)
Jon allowed outside providers such as Voyage AI embeddings (D-117) [A words], which removed the earlier objection about data leaving the machine. Earlier lean: names plus map first, and search by meaning only after a measured miss [P].
**New evidence [E18, M and L]:** semantic search plus grep raised agent accuracy by 12.5% on average across models, with most of the gain on repositories over 1,000 files. On Claude Code it sharpened precision but not recall, and the agent struggled to know when to use the extra tool.
| Option | What | Context cost | For | Against |
|---|---|---|---|---|
| SM-A | Names plus code map only | Lowest | Naming is "EVERYTHING" (Jon); no index to keep fresh | Misses code that is related by behaviour but named differently |
| SM-B | **Names plus map first; search by meaning behind the same single "lookup" verb, switched on per repository when the repository is large (a file-count threshold) or a locate attempt fails** | Near zero when off; when on, an index lookup can replace thousands of tokens of grep-and-read (one trace: 6,314 against 424) | Matches where the gains are measured; one verb avoids the tool-choice confusion seen with Claude Code | An index to build and refresh; a threshold to set |
| SM-C | Search by meaning always on | An index everywhere; one more tool in every session | Simplest rule | Gains on small repositories are small; adds a tool to every floor |
**Lean SM-B** [I]. The threshold is a parameter. Cursor's split at 1,000 files is the only published number.

## R3. When to fork an investigator context (refines D-08)
D-08 proposes "lookups in throwaway investigator contexts that return bounded finding records" [P]. **New evidence [E19, L-M]:** forcing a specialist sub-agent raised cost by about 55% in Anthropic's audit, and vendor guidance is to fold sub-agents back unless the context would bloat, the work is truly parallel, or tools conflict.
| Option | What | For | Against |
|---|---|---|---|
| IV-A | Always fork for lookups (D-08 as written) | Keeps every working context small | Pays the fork overhead even for a two-file read |
| IV-B | **Fork only when the expected read exceeds a size cap, or the source is untrusted outside text (D-42); otherwise the agent reads directly** | Keeps the protection where it matters (large reads, untrusted text) and drops the forced cost | A cap to set; an estimate of expected size |
**Lean IV-B** [I]. This is engineering under the current sorting (D-08 is in group 2), so it can be reported rather than asked if Jon prefers.

## R4. How far "dynamic" goes (D-110)
Researched on 2026-12-14 in [gap-filling-options §11](gap-filling-options-2026-12-13.md): scopes D1 to D6, options DY-A to DY-D. **Lean DY-C:** dynamic per task, mid-run on evidence, and across iterations through verified evidence, with saved routes promoted through the gate. How open-ended a route may be depends on model strength. Free cross-task memory and self-rewriting harnesses stay off, because those are where measured harm sits [E13 to E16].

## R5. What "correct" means in "cost of correct context" (CAFE(S); not yet given a D number)
Researched on 2026-12-13 ([context-quality research 03](../../backstock/research/context-quality-and-context-engineering/03-implications-for-turbogoost.md) §4 and §5). Options: adopt the five properties as the definition, use them as a lens only, or no. **Lean: as the definition, checked by model-free brief checks (C0 + C1)**, which adds nothing to what a model sees. Jon's call, because it changes how his leading measure is read.

## R6. Engineering leans this round adds (reported, not asked)
- **Tool interfaces over examples (refines D-36):** agent-facing tools get short descriptions and enums, not worked examples [E17].
- **Generic rules are not authored:** no record or prompt text that restates what a frontier model does by judgment ("write tests", "keep functions small"). The advisory "smallest complete change" rule stays because Jon asked for it (D-132) [A words].
- **Verification stays at the increment, never per tool call** [E17: per-call review +89%]. The design already works this way; this item records why.

## How Jon can answer
R1 to R5, in one line each: "approve the leans", or name the ones to change. R3 and R6 can simply be reported if he prefers.
