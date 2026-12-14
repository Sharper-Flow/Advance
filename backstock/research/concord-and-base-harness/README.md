# Concord and base-harness candidates: deep read (2026-12-11)

External research only; not agreements. Extends `../gap-research/round2-B-concord-and-base-harness-candidates.md` (first pass). No harness is recommended or ranked, and no Concord redesign is proposed.

| File | Contents |
|---|---|
| [01-concord-deep-read.md](01-concord-deep-read.md) | What Concord does, what works, where it conflicts with our agreed principles (table C1-C10), what a replacement must keep (K1-K10) and fix (F1-F7). Concord is public; no access is needed. |
| [02-base-harness-capability-vs-requirement.md](02-base-harness-capability-vs-requirement.md) | opencode 2.5.1 vs omp 19.4.11 against requirements R1-R10, static baseline-size notes, corrections to the first pass, unknowns U1-U9 with cheapest resolutions. |

Evidence grades used: SOURCE (code read), DOCS (vendor docs only), INFERENCE (my reading), UNVERIFIED (not read or not run). Nothing was executed against a model; the one attempt to capture live baseline token cost was blocked by the environment's permission check and was not retried.

Headline changes versus the first pass:
- opencode's `tool.execute.before` hook **can reject** a call (source-confirmed); other opencode hooks cannot.
- Neither harness has OS-level sandboxing in source; both match commands by text.
- Both auto-load project extension code with no trust gate found (omp documents this explicitly).
- Concord's README overstates its completion gate; the spec says completion does not recheck evidence.
- The Concord context-injection inconsistency is partly reconciled by CD-0252 (boot-time packet), but wording differs in the constitution.
