# 09. Event log storage and retention (J14): a reasoning note

**Status:** reasoning note for tracker part T26 and join J14. Everything here is [N] or [I]; nothing is agreed. No store or technology is selected.
**Built on:** instrumentation over narration [A §3]; S6 event log written by C10 only [P N3]; the end-of-work decision report is produced from harness records [A §3]; Concord's no-history store was explicitly not adopted [A §10]; retention and load as two derived fields [P round 8, D-09b]; minimum context per request [A §11].

## What the eight walks needed from the log
| Walk | Event or record needed later | Needed by | How long it matters |
|---|---|---|---|
| 1, 2 | Delivery manifests | Invalidation (W4-2), audit of rule delivery, experiment E2 | As long as the work it describes can be suspect: until the versions it lists are superseded *and* the work is re-verified or retired |
| 3, 4, 7 | Approvals, waivers, stops, ownership answers, amendment events | Authority audit, end-of-work report, conflict resolution | As long as the record they authorised is current, then as history |
| 4 | Clause diffs, suspect markings, re-verification results | Suspect clearing, report | Until cleared, then as history |
| 5 | Rejections with class, retries, repair tokens | Overlap measurement (J20), starvation bound (W5-4) | Pilot window; aggregates long term |
| 6 | Denials and tamper attempts | Security review, report | Long term (small) |
| 8 | Usage per request, termination records, partial-work refs | Budgets, resume, M1 to M4 measurement | Termination records until resumed or retired; usage aggregates long term |
| all | Raw tool output (test logs, benchmark output, fetched pages) | Diagnosis and replay | Short; bulky; may contain secrets or personal data |

## Proposed classes ([N])
| Class | Contents | Retention (derived field [P D-09b]) | Load class | Notes |
|---|---|---|---|---|
| L1 Authority events | Approvals, waivers, stops, ownership and amendment events, promotion decisions, denials of protected-path or capability attempts | Long-term, append-only | On-demand (never in an agent context by default) | Small; the backbone of the end-of-work report and of "who decided" |
| L2 Work records | Manifests, termination records, rejection payload summaries, verification verdicts with version stamps | Long-term while any listed version is current or the work is suspect; then back-stock | On-demand | Needed for invalidation and resume; size modest |
| L3 Measurements | Per-request input size (M1 to M3), token totals (M4), counts of rejections, retries, misses | Raw for the pilot window, aggregates long-term | Never loaded into agents | Feeds the leading measure [A §11] |
| L4 Raw traces | Tool output, fetched pages, full transcripts | Back-stock with a short window set by Jon (default proposal: until the work item's outcome is accepted plus a fixed period) | Never loaded by default; reachable by reference for diagnosis | Bulky; treat as possibly containing secrets and personal data; redaction before long retention |

## Rules that keep it compatible with minimum context ([I])
- Nothing from S6 enters an agent's context except as a bounded record that a component chose to deliver (a rejection payload, a finding, a termination record's resume handle). Agents never search the log.
- The end-of-work report is generated from L1 and L2, not from L4; it costs no model tokens [A §3].
- Retention is a derived field, like durability [A §9 P8]: computed from record class and the status of the versions it references, never set by the writing agent.
- Narrative journals are not written at all [A §3]; L4 is tool output, not prose about decisions.

## Reconciliation with the piece-contracts round (R-C)
R-C proposes that Instrumentation is "never the only home of any fact" and fails open, catching up from Records' change log [P R-C]. That fits this note if L1 and L2 are *records in the Record Store* (approvals, waivers, termination records, manifests) and the event log holds only a copy or an index of them; then L3 and L4 are the only classes the event log alone holds, and losing them costs measurement and diagnosis, never authority. This is the reading recommended here [I].

## What remains open
- The window for L4 and whether personal data in traces needs redaction before storage: these are Jon's calls (privacy and cost). Default proposed above.
- Physical store: deferred to implementation [T32].
- Whether L3 aggregates are part of the end-of-work report or a separate measurement view: R-F (report layouts).
