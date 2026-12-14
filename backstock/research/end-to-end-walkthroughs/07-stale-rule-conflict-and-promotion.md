# Walk 7. A stale rule, a rule conflict, a tainted finding, and promotion of a discovery to durable truth

**Stresses:** versioned records and supersede [A §9 P7]; stale withheld by default [A §9 P8]; conflict pipeline [A skeleton D10; P round 8 J10]; origin taint and two-origin promotion [P round 8 J11]; the three promotion stages [A §9 P8]; agents challenge rules with evidence, never silently override [A §4].

## Scenario and starting state
- Rule **R12** (project scope, owner Jon, mandatory-waivable): "Use HTTP client library L1."
- Rule **R7** (superseded last month by R7 v2): "Retry outbound calls three times." R7 v2 says "Retry with exponential backoff, at most five times."
- The **Engineering Plan** (S3, agent-written) contains: "Outbound calls use L1 with three retries (see R7)."
- An investigator, looking up L1 for a new payments integration, reads a blog post and a vendor advisory saying L1 has an unpatched request-smuggling flaw and recommends L2.
- A decision record **D33** (scope `services/payments/`, agent-owned) written last week says: "Use L3 in payments for its signing support."

## Step table
| # | Step | Component | Who decides | Reads | Writes | What a model sees, peak | Enforcement |
|---|---|---|---|---|---|---|---|
| 2 | Investigate | Investigator | Agent | Web (untrusted), repository | Finding F1: "L1 vulnerable; use L2", origin tainted (web) | 1.3k + two pages ~6k + advisory 2k: **~10k** | read-only, egress allowed for lookups |
| 5 | Build the builder's brief | C2 | Plain code | Mandatory set by scope: R12, R7 v2; Plan excerpt | Brief, manifest | | |
| 5' | Plan excerpt in the brief | C2 | Plain code | Plan text "three retries (see R7)" | **Stale restatement delivered**; R7 v1 itself withheld | +0.1k | manifest says R7 v2 delivered; brief contradicts it |
| 6 | Builder sees F1 and R12 | builder | Agent may challenge, not override [A §4] | | Challenge record against R12 with F1 | ~15k | |
| 6' | Comply or park while the challenge is pending? | C3 | **Undefined** | | | | |
| 9a | Conflict check: D33 vs R12 | C8 | Plain code by slot key "http-client" | R12 (project, mandatory), D33 (payments, narrower) | **Is D33 an exception (nearest wins) or a violation (strictest wins)?** | none | |
| 9b | Promote F1 toward a rule | C8 | Gate outside the proposer; reserved (R12 is Jon's) | F1 (tainted), second origin? | Validated candidate if two independent origins | none | Taint caps class |
| 9c | Jon decides | C3, Jon | **Jon** | Card: R12 vs F1, evidence, options | R12 v2: "Use L2" (supersedes); D33 status? | none | |

## Findings
| Id | Type | Finding | Bears on |
|---|---|---|---|
| W7-1 | X | **Stale restatements leak through derived records.** R7 v1 is withheld [A §9 P8], but the Plan's prose restates it and the Plan is delivered. The manifest says R7 v2 was delivered while the brief says "three retries": delivery looks complete and is wrong. "Summaries never carry authority" (Concord part kept [A §10]) does not stop a summary *contradicting* authority in the same brief. | **new**; J4, J16; D-09b (generalises its synthesis rule) |
| W7-2 | R | **Fix: derives-from stamps on every record that restates or depends on another.** Plan items, synthesis and briefs list the record versions they draw on. C2 checks them at build time: a stale derives-from pointer withholds or flags that item, just as the Q23 proposal requires for labelled synthesis. Cheaper alternative: forbid restating rule content in the Plan (cite rule ids only), enforced by a check on Plan records. | **new**; schema-dependent |
| W7-3 | R | **Rule kind is missing, so precedence is undefined.** D3's composition rules are "strictest wins for restrictions, nearest wins for defaults" [A skeleton D3]. R12 is neither clearly a restriction nor a default; it is a *requirement* ("use L1"). Whether D33 (narrower scope, different library) is an allowed specialisation or a violation depends on that kind. Proposed: rules carry a kind (prohibition, requirement, default, preference); a narrower record that contradicts a mandatory requirement is valid only with a waiver from the requirement's owner [A §9 P4]; against a default it simply wins. Here D33 is invalid until Jon waives R12 for payments. | J10; T08; schema-dependent |
| W7-4 | U | **Comply or park while a challenge is pending.** The design says an agent may challenge and may not override [A §4], and that a reserved decision parks dependent work [A §9 P3]. It does not say what the challenger does meanwhile. Complying with R12 builds on a library it believes is vulnerable; parking stops work on one blog post. Proposed default: comply and continue, unless the challenge cites a security, data-loss or irreversible harm *with an untainted origin* (or a deterministic check confirms it, such as a vulnerability database lookup by a harness tool), in which case the dependent work parks. | **new**; T10; Jon |
| W7-5 | U | **Taint can be cleared by a deterministic check, not only by re-authoring.** Round 8 caps promotion of tainted findings until an owner re-authors them. A vulnerability claim can be checked by plain code against a known advisory source; the result is a new evidence record of trusted origin. That is a second independent origin that costs no human time. The design should list "deterministic confirmation" as a taint-clearing route. | J11; D-12 |
| W7-6 | U | **What happens to D33 when R12 is superseded.** R12 v2 ("use L2") changes the conflict picture. Lazy invalidation [A §9 P8] would only notice at a gate. Manifest-diff invalidation (walk 4, W4-2) catches live work, but D33 is a *decision record*, not work. Records that were checked against R12 v1 (decisions, waivers) need the same derives-from check (W7-2). | J4, J10 |
| W7-7 | U | **The promotion card is the only place Jon sees the conflict.** It must hold: R12 text, F1's claim with its origin and taint, the confirming check, D33, and the options. That is fine for Jon, but the design has no record type for a *decision card*; it has "reserved decision card with options and evidence" as an interface [arch §3] and "parked question" as a record. One record type should cover both (W2-7 broker). | R-F; **new** |
| W7-8 | C | **Investigator peak.** ~10k for two web pages and an advisory; this is likely the peak of the whole work item (walk 1, W1-7). | J22, D-08 |
| W7-9 | U | **Which stage F1 reaches without Jon.** Stages: task-local proposal, validated candidate, owner-accepted durable [A §9 P8]. F1 can become a validated candidate (two origins, checked) without Jon; it becomes durable only when R12's owner accepts. Until then, should a validated candidate be delivered to other tasks in scope? Proposed: delivered as advisory, labelled "candidate, not accepted", only to tasks whose scope it matches. | J11, T11 |

## What worked
- The investigator's raw pages never reached the builder; only F1 did.
- The conflict check on a shared slot key found D33 against R12 with no model call [P J10].
- The challenge went to the owner; no agent overrode a rule.
- Supersede (not edit) kept R12 v1 for audit and rollback.

## Proposed fixes ([N])
- **Derives-from stamps, or cite-only Plan restatements** (W7-1, W7-2, W7-6).
- **Rule kind field and the waiver requirement for narrower contradictions of mandatory requirements** (W7-3).
- **Comply-and-challenge default with a harm exception** (W7-4).
- **Deterministic confirmation as a taint-clearing route** (W7-5).
- **Validated candidates delivered as labelled advisory in scope** (W7-9).
