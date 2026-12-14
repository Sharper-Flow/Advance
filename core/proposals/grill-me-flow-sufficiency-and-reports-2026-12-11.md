# Grill-me flow, sufficiency threshold and reports (proposal, not an agreement)

**Status:** proposal for Jon from research round R-F. Nothing here is approved, and no technology, model, store, interface or vendor is selected. omp.sh is the working assumption [A §11] and nothing below depends on it.
**Closes, if approved:** completion-tracker T27 and T30, joins J15 and J33, gap-list A8, open question Q09; fills the Human Channel's behaviour in the piece-contracts proposal.
**Builds on:** Jon's words recorded in principles §11 and §12 (quoted in section 0); the agreed decision domains, Contract versus Plan, park-don't-guess, rule strength, promotion and the end-of-work report [A §3, §4, §5, §9]; proposals not yet approved: [intent-contract elicitation](intent-contract-elicitation-proposal-2026-12-11.md) (E1 to E5), [gap finder](elicitation-gap-finder-proposal-2026-12-11.md) (G1 to G6), [class-7](reserved-class-7-contract-silent-decisions.md) v2, [piece contracts](piece-contracts-and-stamp-consistency-2026-12-11.md) (Human Channel, act points A3, A4), [walkthrough findings](end-to-end-walkthrough-findings-2026-12-11.md) (rows 9, 16, 18; R-B7), [minimum record schema](minimum-record-schema-and-contract-testability-2026-12-11.md) (kinds `answer`, `clause`).
**Evidence:** [backstock/research/grill-me-flow-and-reports/](../../backstock/research/grill-me-flow-and-reports/README.md). Labels: **[A]** agreed, **[P]** existing proposal, **[R]** read in Charcoal or Concord, **[E H/M/L/J]** external evidence (strong, moderate, weak, judgment or practice only) with read depth in research file 01, **[I]** my inference, **[N]** new proposal.

## 0. The answer in one paragraph
Jon asked to be "asked one question at a time, but ... batched for the agent", with "no limit on questions in that early stage", so as to "close as many gaps as possible before implementation starts" [A §12], about "the things that are in user ownership domains" [A §11]. The proposal: **no model holds the interview.** A fresh elicitor context produces one **round**: every user-owned decision whose prerequisites are settled (the dependency frontier, the grilling method's own unit [E J, A1]), each as a question record carrying a recommendation, the consequence of each option and the record it will fill. Then its context ends. A **Human Channel** with no model in it holds every question from every source in one queue, shows Jon one at a time, captures his reply verbatim as a record, and recomputes the frontier after each answer. Pausing loses nothing, because nothing lives in a model's context between questions. The stage ends on **coverage, not count or fatigue**: plain code checks eight conditions over the records (every catalogue item disposed, frontier closed for the first increment, ownership mapped, critical clauses checkable and confirmed, challenge run, unknowns named, clauses scope-tagged), and **Jon declares** "enough" from a one-screen coverage report. He can waive a named condition with a reason, and the agent cannot declare. Each later increment passes a **risk-scaled readiness check** computed from observable effects (this answers Q09). Three reports follow one layout rule, which is to lead with what Jon must do, give one line per item and link the detail: the coverage report, a while-you-were-away digest, and the end-of-work report of every substitution and decision.

---

# Part A. The grill-me flow

## A1. Who does what [N]
| Actor | Does | Model? | Sees |
|---|---|---|---|
| **Elicitor round** | Turns one area's frontier into question records; never talks to Jon | Yes, a fresh context per round | Floor, one area, frontier items, one-line accepted decisions they depend on, at most k findings, gap seeds |
| **Investigator** | Settles facts before a question is asked (repo, docs, prior records) [A §3 cheap lookups] | Yes, a throwaway context | One fact query |
| **Human Channel** | Admits, orders, groups and presents questions; captures answers verbatim; recomputes the frontier; builds report screens | **No**: templating and plain code | Nothing (it is code) |
| **Clause drafter** | Turns captured answers into draft clauses in "when ..., the system shall ..." form | Yes, fresh per answer group | The answers, the catalogue item, the area's existing clauses as one-liners |
| **Divergence readers** | Read a critical draft clause independently; a split becomes a "which reading?" question [P G2 layer 4] | Yes, k fresh contexts | One clause plus project conventions |
| **Gap finder** | Returns at most k ranked gaps and a saturation signal [P G1] | Service; a model only for its divergence and critique layers | Records at a watermark |
| **Harness code** | Computes frontier, readiness predicates, reports | No | n/a |
| **Jon** | Answers, delegates, defers, declines, pauses, declares enough | n/a | One card at a time, and the reports |

Why the model is taken out of the presentation loop [I]: every precedent runs the interview inside one model conversation, even Charcoal, which stores its state outside (research file 02 §1). With no cap on questions, a conversational interview grows without bound, which is against the leading measure, the size of what a model sees at once [A §11]. With the split above, peak context is set by one area's frontier, however many questions are asked in total.

## A2. The question record [N]
One record type for every question or decision card, closing the missing interface the walkthrough found (row 9, J33). It is written by the Channel from what a piece emits; models never see the stamps.
| Field | Content | Used for |
|---|---|---|
| `id`, `seq`, `basis` | Harness stamps; basis = the clauses, ownership records and findings it was built from at watermark W [P piece contracts] | Staleness check before display (act point A3) |
| `source` | elicitor, gap-finder, divergence, authority (reserved card or ownership question), promotion (owner acceptance), verification (reading split, R-B2), challenge (rule challenge), reconfirm (A4) | Priority class, report grouping |
| `owner_domain` | Must be `user` (or a P1 reserved class) | Admission filter: agent-owned matters are not asked |
| `fills` | Target: catalogue item id, decision slot key, clause id, ownership scope, or approval target | What the answer becomes (A8); de-duplication |
| `depends_on` / `unlocks` | Question or slot ids | Frontier computation |
| `blocks` | Work items parked on this question [A §9 P3] | Priority |
| `group` | Decision key shared by questions from one choice [P R-B7] | Shown consecutively as one card group |
| `critical` | true when the catalogue item or clause is critical (success and proof, data and security, money, irreversibility) | Confirmation and readiness rules |
| `title`, `question`, `why` | Plain words, no internal identifiers [R Concord asking]; one-line "why it matters" [E J Spec Kit] | The card |
| `options[]` | 2 or more labels, each with its **consequence** in one line [R Charcoal] | The card |
| `recommended`, `reason` | Index and one-line reason | The card; default-acceptance measurement |
| `evidence[]` | Finding and investigation ids, each at most 400 characters when shown [R Charcoal findings index] | "Why?" expansion, not shown by default |
| `status` | queued, shown, answered, deferred, withdrawn, superseded | Queue state |

## A3. Where questions come from [N over P]
| Source | Trigger | Example |
|---|---|---|
| Catalogue item with no disposition [P E2] | Area enters elicitation | "How will you know the export is right?" (success and proof) |
| Draft gap [R draft-first] | The draft Contract marks a field `gap` | Users of the export unknown |
| Implication edge [P G2 layer 2] | An answer implies a concern | "Includes personal data" implies retention and deletion questions |
| Gap-finder seed [P G1] | After a batch of answers | "No clause covers failure states for large exports" |
| Interpretation divergence [P G2 layer 4] | Readers of a critical clause disagree | "Does 'voided' include 'cancelled'?" with each reading as an option |
| Engineering finding at an increment boundary [P E1] | A user-owned question only became askable later | "The provider charges per export; set a monthly ceiling?" |
| Authority [A §9 P1, P3; P class-7] | Reserved decision or unowned area | "Who owns the look of exported PDFs?" |
| Promotion, verification, challenge [A §9 P4, P8; P R-B2, R-B5] | Owner acceptance, reading split, rule challenge | "An agent challenges rule R-12 with evidence: keep, change or waive?" |

## A4. Admission filters: plain code, before anything reaches the queue [N]
1. **Owner is Jon.** `owner_domain` resolves to user through ownership records, or the decision is in a P1 reserved class. Otherwise it is returned: agent-owned matters are decided and reported, never asked [A §11].
2. **Decision, not fact.** The record must cite at least one investigation, or mark why none applies (for example a pure preference). A question with neither is returned to the elicitor [R Charcoal; E J grilling: "facts are looked up"]. Whether the investigation was adequate stays model judgment (Charcoal's traceability table marks this "skill-only" [R]).
3. **Complete card.** Has a recommendation, a reason, and a consequence on every option.
4. **Not a duplicate.** Same `fills` and current basis as a queued question: merged, with both requesters attached; one answer serves both.
5. **Basis current.** Re-checked again at display (A3 in the piece contracts).

## A5. Ordering: dependency first, then a priority key [N over P]
- **Frontier.** A question is eligible only when every `depends_on` is answered [R Charcoal; E J grilling; E L Prism]. The harness computes this over owner-reviewed dependency edges, not the model [P walkthrough row 18].
- **Priority key within the eligible set**, in this order:
  1. **Class:** (a) blocking: work is parked on it [A §9 P3]; (b) reconfirm: an earlier answer's basis changed [P A4]; (c) elicitation frontier; (d) non-blocking approvals; (e) never a question: FYI goes to the digest.
  2. **Foundation rank** for elicitation: ownership pass first [P class-7], then Charcoal ch. 07's owner decisions by rework cost (success and proof, interpretation, exclusions and appetite, quality and risk, escalation and approvals, operational ownership), with ch. 04's queue-jumpers (data retention and deletion, shared data ownership, live migrations, security and tenancy, external integrations) pulled forward when present [R; E J].
  3. **Expected value:** the elicitor's estimate of how much the answer changes the outcome times how uncertain it is. Choosing questions by expected information gain beat naive model questioning by large margins in controlled tasks [E M BED-LLM, not software]. With no cap, this decides **order, not inclusion**: everything in the catalogue is still asked or disposed. It matters because Jon may pause at any point, so the most consequential questions should be behind him first [I].
  4. Age.
- **Groups.** Questions sharing a `group` key are shown back to back under one header ("3 questions about the export format, 1 of 3") but still one at a time [P R-B7].
- **Focus.** Jon can restrict the queue to one area or to blocking items only.

## A6. Batched for the agent, one at a time for Jon: the round lifecycle [N]
```
 records at W (clauses, dispositions, ownership, catalogue)
   │ harness: frontier per area (plain code over depends_on)
   ▼
 ELICITOR ROUND (fresh context)  brief = floor + area + frontier items
   │   + accepted decisions they depend on (one line each) + <=k findings + gap seeds
   │   investigators settle facts in throwaway contexts
   │   emits the round: N question records (frontier) + placeholder nodes for later questions
   ▼   context ends
 HUMAN CHANNEL (no model)  admit -> queue -> show ONE -> capture verbatim answer record
   │   after each answer: unlock dependents, withdraw moot ones, re-rank
   │   when an area's eligible set has nodes with no question text yet -> request next round
   ▼
 CLAUSE DRAFTER (fresh, per answer group) -> draft clauses -> divergence readers (critical only)
   │   -> confirm card (critical) or echo on the next card (others)    [A9]
   ▼
 GAP FINDER (service, incremental) -> seeds for the next round; saturation signal   [A12]
   ▼
 repeat until every area's frontier is empty -> coverage report -> Jon declares   [Part B]
```
- The elicitor writes question text **only for the frontier**. Later nodes are placeholders (slot, catalogue item, depends_on), because their wording depends on answers not yet given. This is what makes "batched for the agent" consistent with "ask alone when the answer shapes the next" [R Charcoal spec].
- Rounds are per area, so two areas can have rounds queued at once; the Channel interleaves them by the priority key.
- Jon never waits on a model between questions in the same round. He waits only when a round is exhausted and the next must be generated. The Channel can request it early, when the queue for that area falls below a few items [I].

## A7. The card Jon sees [N]
Worked example, continuing the invoice-export example of the record-schema proposal (section 6):
```
 Invoice export · Success and proof                        question 4 of 9 in this round
 ───────────────────────────────────────────────────────────────────────────────────────
 Which invoices should an export include?

 Why it matters: decides what accountants see; changing it later means re-issuing exports.

  1. All except voided ones (credit notes included)        ← recommended
     Consequence: matches how your billing screen counts revenue.
  2. Only paid invoices
     Consequence: open invoices never appear; accountants asked for them in issue #212.
  3. Everything, with status as a column
     Consequence: largest files; filtering moves to the accountant.

 Recommended because: the code already treats Voided as "not revenue" (Status enum, billing/summary).
 [Why? 2 findings]                    Fills: Contract › Export content (critical)

 Last answer recorded as: "Exports are available to account admins only."   [edit]

 Yes (recommended) · 1 · 2 · 3 · Own answer · You decide · Ask me later · Not deciding · Doesn't apply · Wrong question · Pause
```
Rules: plain words, no ids in the body; options carry consequences; the recommendation's reason cites evidence the investigator found; the footer says what the answer fills; one line echoes the previous answer as drafted (A9). "Why?" opens findings already on the record; it does not start a model [I].

## A8. Jon's responses and what each writes [N]
| Jon does | Writes (Channel, verbatim, never retyped by a model [P schema `answer`]) | Disposition of the catalogue item | Shown later in |
|---|---|---|---|
| **Yes (recommended)** | Answer, flagged `accepted_default` | decided (clause drafted) | Coverage stats (default-acceptance rate) |
| **Picks another option / own answer** | Answer | decided | |
| **You decide** | Answer plus an **ownership record**: this slot is agent-owned within its scope [P class-7: "'You decide' is itself an ownership statement"] | delegated | End-of-work report: "Choices you delegated" |
| **Ask me later** | Deferral with a required **trigger**: when work reaches this area, before a named milestone, or a date; plus a named unknown with impact taken from the option consequences | deferred | Coverage report; asked again when the trigger fires |
| **Not deciding** | Decline, optional reason; if it is an exclusion ("no localisation"), the drafter proposes an exclusion clause for confirmation | declined (reinstatable) | Coverage report |
| **Doesn't apply** | Not-applicable with reason [R Charcoal] | not applicable (reinstatable) | Coverage report |
| **Wrong question** | A correction; the question is withdrawn and its slot returns to the next round, never read as acceptance [R Charcoal] | open | |
| **Pause** | Session state only | unchanged | Resume header (A11) |

## A9. Answers become records [N over P]
1. Captured answer record (kind `answer`, owner Jon, load never) [P schema].
2. The clause drafter writes a draft clause (status proposed) in EARS-style wording, with interface-free Given/When/Then examples for critical clauses [R Charcoal; E M Onagh and Nayebi via Charcoal].
3. Critical clauses go to divergence readers; a split becomes a "which reading?" question [P G2].
4. **Confirmation, two weights:** a critical clause gets its own confirm card (D-04's "one card" rule). Other clauses are echoed on the next card as "Last answer recorded as: ..." with an edit action, and treated as confirmed when Jon moves on without editing. This halves the card count for routine clauses; the risk is a missed misreading, which the undetected-misreading evidence puts at a few percent [E L-M Ferrari et al.], and which divergence readers already screen on critical clauses. This changes D-04 and is question 2 in section 7.
5. Clause accepted by Jon's confirmation; ownership records from "You decide" accepted on capture, since Jon authored them [A §9 P8 owner acceptance].

## A10. One queue for every source [N over P]
- **One presenter.** Every piece emits question records; only the Channel shows them, so "one question at a time" holds whoever is asking [P piece contracts C1].
- **Cut-in rule.** A blocking question can cut in only at a question boundary, labelled "Blocking work: 2 tasks waiting". It never interrupts a card Jon is answering [I].
- **De-duplication and grouping** as in A4.4 and A5.
- **Withdrawal.** A question whose basis changed semantically is withdrawn and regenerated before Jon sees it; after Jon answered, a basis change gives one "does your earlier answer still hold?" card, never a silent re-map [P A3, A4, R-B7].

## A11. Pause and resume without rebuilding context [N]
- **Nothing to rebuild on the model side.** The queue and the records are the whole state; no model context spans two questions. A new elicitor round is built from records exactly as if no pause happened. This is Charcoal's resume shape (phase, open items, settled decisions, next step [R]), applied to the harness instead of a model.
- **Jon's side:** a three-line resume header: where he was (area, question n of m), the last answer as recorded, and what changed while he was away (questions withdrawn because their basis changed, new blocking items). If parked items accumulated, the away digest (C2) comes first. Evidence that a resumption cue helps is weak and from lab tasks [E L].
- **Abandonment is the real cost of one-at-a-time.** One-item-per-screen surveys showed less satisficing than grids but were slower and lost more respondents (25% on phones) [E M Vehovar et al.]. That is why pause must be free and resuming instant [I].
- **Long pauses:** stale questions are withdrawn by the basis check; deferred questions whose trigger fired join the queue.

## A12. How the gap finder feeds the flow [P G1 to G6, placed]
- Called by the harness after each answered batch, incrementally, with the new clause ids. Never called by an agent [P G1].
- **Gap → seed, not question.** Its ranked gaps enter the next elicitor round's brief as seeds, so they still pass fact-or-decision, recommendation and consequence [P G4].
- **Two template cards need no model:** "This seems covered by: <clause>. Is it?" from a pre-filled disposition [P G3], and "Which did you mean?" listing the competing readings from divergence.
- **Saturation** (n consecutive runs with no gap above threshold) is reported in the coverage report as advisory; it never ends the stage [P G4].
- **Absent:** the coverage report says "gap finder not run"; elicitation continues on the catalogue and dependency map [P piece contracts, fail open].

## A13. Bias and fatigue guards [N]
- **A recommendation is a default, and defaults pull.** In one controlled study, AI advice overturned correct expert judgments in 7% of cases, and anchoring grew under time pressure [E M- arXiv 2603.11821]. Proposed: record `accepted_default` on every answer; report the rate per area and the share of accepted defaults Jon later reversed. Only if the pilot shows a high acceptance rate with later reversals, switch critical questions to "choose first" (the recommendation appears after Jon picks or asks). Question 3.
- **Fatigue never ends the stage.** No count or time limit [A §12]. After a long run of quick default acceptances (a satisficing signal [E M survey layouts]), the Channel offers a pause; it never stops asking on its own.

## A14. Context cost [I, estimates to measure in the E1 pilot]
| Step | Peak context per request | Grows with total questions? |
|---|---|---|
| Elicitor round | About 4k tokens on a restricted floor (about 1.9k measured for omp with four tools and a replaced prompt [E]), about 10k on the default floor (about 7.9k [E]); on top of the floor: area brief about 0.5k, frontier and one-line dependencies about 1k, findings and seeds about 0.8k | No: bounded by one area's frontier |
| Investigator | Floor plus one query and its results | No |
| Human Channel, reports | 0 (no model) | No |
| Clause drafter | About 2k to 3k | No |
| Divergence reader | About 1.5k each, critical clauses only | No |
| Gap finder | 0 for its index layers; small for its divergence and critique layers [P G1] | No |
The walkthrough of extensive elicitation found no context above about 8k [P walkthrough]. Total tokens and Jon's time do grow with the number of questions, which is the agreed trade [A §11].

## A15. Worked example: one round, end to end [N, illustrative]
1. Ownership pass confirmed `OWN-billing@1`: Invoice export is Jon's for content and format; agent's for implementation [P schema §6].
2. Harness computes the frontier for Invoice export: 9 catalogue items with no disposition and no unmet dependency (users, success and proof, inclusion, format, access, size limits, failure states, personal data, retention). Placeholders: 6 later nodes (for example "retention period" depends on "personal data").
3. Elicitor round (fresh, about 5k tokens) asks investigators two facts (Status enum values; existing CSV utilities), then emits 9 question records and exits.
4. The Channel shows question 1 of 9. Jon answers 7 with "Yes (recommended)", picks option 3 on one, answers "You decide" on file naming, and pauses after 9. Elapsed about 6 minutes (estimate).
5. Answer "includes personal data: yes" unlocks the retention node; the Channel asks for a new round for that area. The clause drafter drafts 8 clauses; two critical ones go to divergence readers; one splits ("voided" versus "voided or cancelled") and becomes a "Which did you mean?" card at the top of the next session.
6. Gap finder run 1 returns 2 seeds ("no clause on exports above 10,000 rows"; "no clause on who is told when an export fails"). Both go into the next round's brief.
7. Next morning: the resume header, then the divergence card, then round 2 (6 questions). After round 3 the frontier is empty and the gap finder has returned nothing above threshold twice. The coverage report (C1) is built.

---

# Part B. When is enough agreed? The sufficiency threshold

## B1. Two gates, not one [N]
Q09 asks what makes architectural agreement sufficient before consequential production work. Under the agreements there are two different things to be sufficient:
1. **Contract readiness**: Jon's user-owned intent is covered well enough for implementation to start. Up front, once, then re-checked for each increment's areas [A §11 up front; §3 increments].
2. **Increment readiness**: the agent-governed design for one increment is ready to build, with its user-owned inputs settled. Per increment, scaled to risk and reversibility [A §3: "Consequential production work needs sufficient agreement and validated prerequisites, scaled to risk and reversibility"].

## B2. Options for ending the up-front stage
| Option | Ends on | For | Against | Verdict |
|---|---|---|---|---|
| a. Count or time cap | A number | Predictable | Contradicts "No limit on questions" [A §12]; Spec Kit's cap of 5 is what creates its "Deferred" and "Outstanding" [E J] | Rejected |
| b. Jon's word alone | Jon's sense of enough | Simple; owner decides | Ends on fatigue, the thing to avoid; nothing shows what is left | Not enough alone |
| c. Predicates alone, automatic | Plain-code conditions | Deterministic, cheap | Completeness cannot be proved, only coverage of a reference set [E M]; Charcoal: recording a review "does not prove that the model identified every concern" [R]; takes the call away from the owner | Not enough alone |
| **d. Predicates as the floor, Jon declares** | Conditions hold **and** Jon says enough | Ends on coverage, keeps the owner's call, visible residue | Jon's time | **Recommended** |
| e. d plus a residual-gap estimate | As d, with an estimate of gaps left | Puts a number on "probably left" | Capture-recapture needs four or more independent sources and underestimates [E M Briand et al.] | Show as advisory inside d |
| f. Value-of-information stop | Next question's expected value below its cost | Principled | Needs calibrated estimates nobody has; puts a price on Jon's time he declined to set | Not now |

## B3. Contract readiness: the conditions [N]
Computed by harness code over records at a watermark; the report carries its basis [P piece contracts].
| # | Condition | Hard or advisory | Precedent |
|---|---|---|---|
| H1 | Every catalogue item and project-added item has a disposition: decided, delegated, declined, not applicable (with reason), or deferred (with trigger) | Hard | Charcoal disposition rule [R] |
| H2 | No queued or shown user-owned question remains for any area the first increment touches; elsewhere only deferred-with-trigger | Hard | Grilling "frontier empty" [E J] |
| H3 | Every area named in the Contract and every area the first increment touches has an ownership record; no two records conflict at the same scope | Hard | Class-7 residue rules [P] |
| H4 | Every critical clause has at least one observable acceptance example | Hard | Charcoal sufficiency rule [R]; P8 needs it [A §9] |
| H5 | No drafted clause remains unconfirmed | Hard | Charcoal: settling needs the user's agreement [R] |
| H6 | The fresh-context challenger has run on the residue at the current watermark, and each finding became an answered question or a disposition | Hard | Charcoal challenge pass [R]; ecADR "Agreement" [E J] |
| H7 | Every deferred or declined critical item has a named impact | Hard | Charcoal "unknowns named with impact" [R] |
| H8 | Every clause has a scope tag that resolves to an area | Hard | Untagged clauses reach no one or everyone [R Charcoal fit D5; P walkthrough row 2] |
| V1 | Gap-finder saturation (n runs with no gap above threshold), or "not run" | Advisory | [P G4] |
| V2 | Critical clauses read alike by k independent readers | Advisory | [P G2] |
| V3 | Residual-gap estimate when four or more independent gap sources ran (catalogue pass, gap finder, challenger, divergence readers) | Advisory | [E M capture-recapture] |
| V4 | Default-acceptance rate and later-reversal rate per area | Advisory | A13 |

**Who declares.** Jon, as owner of the Contract [A §5, §11]. The harness computes; it cannot declare. The agent cannot declare. Jon's declaration is a record (owner Jon, basis W). He may **waive** a hard condition for a named item, with a reason; the waiver is recorded and appears in the end-of-work report [A §9 P4: the owner may waive]. If he says "enough" while hard conditions fail, the Channel shows the failing list once and offers to continue or waive; it does not refuse him silently or keep asking.

**What does not end the stage:** a pause, a long session, a run of defaults, or the agent's view that it has asked enough.

## B4. Increment readiness, scaled by risk (answers Q09) [N]
The increment's **tier** is computed by harness code from its declared effects (paths, dependency and schema diffs, public interfaces, external effects, spend) [A §9 P1: classify from observable facts, never the proposer]. The tier table lives outside the editable orchestration layer [P walkthrough row 16].
| Tier | Observable trigger | Before building | Who declares ready |
|---|---|---|---|
| T0 Routine | Reversible, inside one area, no new dependency, no interface change | Contract conditions H1 to H8 for its areas; gates and verification as always | Harness |
| T1 Standard | Crosses areas, adds a dependency, changes an internal interface | T0, plus a plan decision record whose drivers link to clauses and that names at least one alternative | Harness plus independent agent approval [A §9 P2] |
| T2 Consequential | Hard to reverse: data or schema migration, public interface, security or tenancy boundary, external integration | T1, plus at least two alternatives compared on drivers; evidence (lookup or spike) for each foundational assumption [A §3 independent verification of foundational assumptions]; independent challenge; a rollback or exit plan. START and ecADR in short [E J] | Harness plus independent approval |
| T3 Reserved | Irreversible or externally visible, money beyond budget, licence or legal, Contract change [A §9 P1] | T2, plus Jon's decision through the Channel | Jon |
Deferred questions whose trigger is this increment must be answered before it starts. Exploratory work is outside this gate: findings are promoted, not code [A §9 P5]. The most-responsible-moment idea [E J START] is what lets engineering decisions wait for their increment while user-owned intent is settled up front.

## B5. After the gate
A user-owned question raised during implementation is an **elicitation miss** [P E5]: it parks only dependent work [A §9 P3], becomes a clause, and becomes a candidate catalogue item or implication edge so the reference set improves [P G5]. The miss count per work item is the test of whether the threshold was right.

---

# Part C. Reports

## C0. Layout rules shared by every report [N]
1. **First screen:** a verdict line and "Needs you: n", because stating what feedback is wanted best predicted review engagement in a PR-description study [E M- abstract], and bottom-line-first is standard practice [E J].
2. **Group by what Jon does** (act, review, know), not by component.
3. **One line per item**, about 20 words at most, ending in a link to the record; detail is never inlined [E J ADR, MADR].
4. **Long tails are counted, not listed** ("37 routine decisions").
5. **Built by plain code** from records and events at a watermark, with the basis shown; no model writes narration [A §3: "produced by harness instrumentation, not agent narration"]. Report generation costs zero model context.
6. **Agents never load a report.** If a later work item needs something from one, it gets the record the line links to, by scope.

## C1. Coverage report (end of up-front elicitation) [N]
**Layout:** verdict line; conditions table; area-by-disposition counts; lists Jon must see (not-applicable with reasons [R Charcoal], deferred with triggers, delegated, declined, waivers); advisory signals; session stats; links.
**Worked example:**
```
 COVERAGE: Invoice export · Contract draft v7 · built at W=1842
 Ready for you to declare: 7 of 8 conditions met. Blocking: H4 (1 critical clause has no example).
 Needs you: 1  →  add an example for C-EXP-09, or waive it with a reason

 CONDITIONS   H1 ✓ dispositions  H2 ✓ frontier closed  H3 ✓ ownership  H4 ✗ 1 missing
              H5 ✓ confirmed    H6 ✓ challenge run    H7 ✓ impacts    H8 ✓ scope tags

 AREAS            decided  delegated  deferred  declined  n/a
 Export content       9        1          0         0       0
 Export format        5        3          1         0       1
 Access               4        0          0         1       0
 Data and retention   3        0          1         0       0

 SEE BEFORE DECLARING
 Not applicable   Localisation: "exports are for internal accounting only"         [reinstate]
 Deferred         Retention period, ask when: archive increment starts · impact: storage cost   [Q-EXP-031]
                  PDF layout, ask when: before first customer release · impact: rework of template   [Q-EXP-027]
 Delegated        File naming · time zone · empty-export behaviour                   [links]
 Declined         Export scheduling: "not in this feature"  → exclusion clause C-EXP-15

 ADVISORY   Gap finder: no new gap above threshold in 2 runs · Critical readings: 4 of 4 agree
            Estimated gaps left: not shown (only 3 independent sources ran)
            Defaults accepted: 71% (2 later changed)
 SESSION    41 questions · 3 sittings · about 34 minutes · peak model context 6.3k tokens
 Detail: clauses · answers · gap-finder runs · challenge findings
                                                   [Declare enough]  [Waive H4 for C-EXP-09]  [Keep going]
```

## C2. While-you-were-away digest [N]
**When:** the first time Jon opens the Channel after any question was parked while he was away; otherwise nothing [I]. It replaces a pile of separate notifications; no precedent in agent tools was found (research file 02 §3).
**Layout:** one verdict line (waiting on you, work blocked, work proceeding tentatively); "Answer now" list ordered by blocked work, one line each, which feeds straight into the queue; "Proceeding tentatively on branches" with the cap used [P walkthrough row 13]; "Done while you were away" as counts with a link to the reports; "Expired or withdrawn" (stale questions removed).
**Worked example:**
```
 SINCE TUESDAY 18:40 · 3 questions wait for you · 2 tasks blocked · 1 task proceeding tentatively

 ANSWER NOW (blocking first)
 1. Export provider charges per export: set a monthly ceiling?       blocks 2 tasks   [start]
 2. Who owns the look of exported PDFs? (no owner on record)          blocks 0, tentative work on branch
 3. "Does your earlier answer still hold?" Clause C-EXP-03 changed after you answered Q-EXP-004   [start]

 PROCEEDING TENTATIVELY (reversible, on a branch, not merged)
 - PDF template v1 on branch export-pdf, waiting for question 2 · tentative budget used 40% of cap

 DONE WHILE YOU WERE AWAY
 - 2 increments verified and merged (CSV export; access check) · end-of-work reports: none yet (feature open)

 WITHDRAWN
 - 1 queued question removed: its clause changed before you saw it; a new version is in the queue
                                                              [Start answering]  [Later]
```

## C3. End-of-work decision and substitution report [N for the layout; agreed in principle A §3]
**What it covers:** "a ... report of all the things that the agent ... decided on or switched or subbed in" (Jon, principles §3), at the end of a work item, built from records and events.
**What is listed one per line** (observable facts, computed by the harness, not chosen by the agent [A §9 P1 principle]): a substitution of anything named in the Contract, the Plan or an existing dependency; a dependency added, removed or moved a major version; a licence class change; a public interface or schema change; any choice in a slot Jon delegated; a deviation from a plan record; tentative work still waiting on Jon; a waiver used; a clause merged unverified [P R-B4]. Everything else is counted.
**Three layouts were asked for (tracker T27).** All three below use the same data.

**Layout A: action first (recommended).**
```
 END OF WORK · Invoice export (WI-112) · done, verified · checked against Contract v8 · 3 increments merged
 Needs you: 2 · Substitutions: 1 · Your delegated choices: 3 · Other notable decisions: 4 · Routine: 37 (not listed)

 NEEDS YOU
 1. Tentative: PDF template chosen while ownership was open (Q-EXP-033). Keep it?        [answer]
 2. Unverified: C-EXP-07 "export of 5,000 invoices finishes within 10 s" has no check (non-critical)   [add check | accept]

 SUBSTITUTIONS
 From                         To                        Why                                  Changes                          Undo
 CSV library "fastcsv"        standard library writer   fastcsv unmaintained since 2024      -1 dependency; same output,      easy
 (plan PL-3)                                                                                  checks T-EXP-03a to f pass
 CHOICES YOU DELEGATED
 - File name: invoices-YYYY-MM-DD.csv · Dates: account time zone · Empty export: header row only   [D-EXP-11..13]

 OTHER NOTABLE DECISIONS
 - New public endpoint GET /exports/invoices                                     [D-EXP-14]
 - Large exports stream in pages of 1,000 rows (plan said single response)        [D-EXP-16, deviation]
 - Added index on invoices(status, issued_at)                                     [D-EXP-17, schema]
 - Retry failed exports up to 3 times, then notify the admin                      [D-EXP-18]

 CONTRACT   12 clauses in scope · 11 verified · 1 unverified (above) · 0 waived
 RULES      waivers 0 · challenges 1 (R-12, still open, agent complying)
 COST       peak context 6.1k tokens (median 3.4k) · total 412k tokens · your time 18 min, 23 questions
 Detail: full ledger (layout B) · events · diffs
```
**Layout B: ledger.** One table of every listed item, sortable, with columns Kind (substitution, decision, deviation, waiver, unverified), What, From, To, Why, Domain owner, Reversible, Effect (outcome, cost, risk), Record. Precise and complete; slow to scan; good as the detail behind A.
```
 Kind          What             From              To                    Why                    Owner   Reversible  Effect           Record
 substitution  CSV library      fastcsv (PL-3)    standard library      unmaintained           agent   yes         -1 dependency    D-EXP-15
 delegated     File name        (Jon: you decide) invoices-DATE.csv     convention in repo     agent   yes         none             D-EXP-11
 deviation     Large exports    single response   paged, 1,000 rows     memory at 50k rows     agent   yes         latency +        D-EXP-16
 unverified    Clause C-EXP-07  n/a               n/a                   no check authored      Jon     n/a         risk: speed      C-EXP-07
```
**Layout C: by Jon's areas.** A tree under each of Jon's areas (Export content, Export format, Access), each showing its clauses' status, then decisions and substitutions made under it. Best for reviewing against intent; spreads the action items across sections, so "Needs you" is harder to see.
```
 Export content   4 clauses ✓ verified
   └ decision: retry failed exports 3 times, then notify admin            [D-EXP-18]
 Export format    5 clauses · 4 ✓ · 1 unverified (C-EXP-07)  ← needs you
   ├ substitution: fastcsv → standard library writer                      [D-EXP-15]
   └ delegated: file name, time zone, empty export                         [D-EXP-11..13]
```
**Recommendation:** A as the report, with B as its linked detail. C is useful as a filter on B rather than a third document [I].

**Size.** Layout A fits one screen for a feature of this size; the counts line keeps it there as work grows, because routine decisions are counted rather than listed [I].

## C4. When reports are made and who reads them [N]
| Report | Made | Audience | Model cost |
|---|---|---|---|
| Coverage report | When every frontier is empty, and on request | Jon | 0 |
| Away digest | First open after something was parked | Jon | 0 |
| End-of-work report | When a work item ends (any termination outcome [P round 8]) | Jon | 0 |
| Ledger | Always current | Jon; auditors | 0 |

---

## 5. What in the maintained documents should change (for the thread that maintains them; not edited here)
- **completion-tracker.md:** T27 and T30 to "Proposed, awaiting Jon", with this file as the link; J15 and J33 likewise; R-F marked done; add D items for the questions in section 7; add to experiment E1 the measures default-acceptance rate, later-reversal rate, time per question, abandonment, and miss count against the declared coverage; note E9 can test the V3 residual estimate against seeded omissions.
- **turbogoost-architecture-plan.md:** Part 1, "How intent is captured": add "ends on coverage conditions checked by plain code and Jon's declaration, not on a count". Part 3 item 2: link this proposal. Part 3 item 11: add default acceptance and miss count. Part 2 table: C10 line gains "coverage report, away digest, end-of-work report (layouts proposed)".
- **architecture-components-and-flows.md:** §5a "Jon declares enough ... No automatic stopping rule is proposed [O]" becomes the B3 conditions [P]; the C10-to-Jon interface row "format and audience [O A8]" points here; the records table gains the question record, the readiness declaration and the readiness tier; lifecycle step 3 (architect an increment) gains the B4 tier check; §10 joins J15 and J33 point here.
- **piece-contracts proposal (Human Channel):** add the priority classes, cut-in rule, response actions (A8), the resume header and the two template cards; Instrumentation offers the three reports.
- **minimum-record-schema proposal:** add a `question` operational record (A2); give `answer` a `response` field (accepted default, chosen, own, delegated, deferred with trigger, declined, not applicable, correction); add a readiness `declaration` (kind decision, owner Jon, basis W, waivers).
- **open-questions.md:** Q09 points to Part B. **gap-list:** A8 moves to "proposed".
- **principles-and-decisions.md:** nothing until Jon answers; if he approves, record each answer with its message id.

## 6. Cheap validation (cleared to run on Jon's repositories [A §10])
Run inside experiment E1 on one real feature: count questions, sittings, minutes and abandonment; default-acceptance and later-reversal rates; peak per-request context of each step against A14; whether H1 to H8 held when Jon declared; then count elicitation misses during the build. Compare declared coverage with misses to tune which conditions are hard. Add the residual estimate (V3) to E9's seeded-omission run to see how far it underestimates.

## 7. Questions for Jon (each with a recommended answer)
| # | Question | Recommended answer |
|---|---|---|
| 1 | Should the agent hand over a whole **round** (every question whose prerequisites are settled) and the tool show you one at a time, with a question that is blocking running work allowed to cut in between questions, labelled? | Yes |
| 2 | Should only **critical** clauses get their own confirmation card, with other clauses shown as a one-line "recorded as" echo on your next card that you can edit? (This changes D-04, which proposed a card for every clause.) | Yes |
| 3 | Should every question show a **recommended answer**, with the share you accept measured, and switch critical questions to "you choose first" only if the pilot shows many accepted defaults you later reverse? | Yes |
| 4 | Should the up-front stage end when the eight conditions in B3 hold **and you declare enough**, with you able to waive a named condition with a reason, and with neither the agent nor a count ever ending it? | Yes |
| 5 | Should "ask me later" always need a **trigger** (when work reaches the area, before a named milestone, or a date)? | Yes |
| 6 | For each increment, should readiness be scaled by the four **tiers** in B4, computed from what the increment touches, with the irreversible tier coming to you? | Yes |
| 7 | End-of-work report: **layout A** (action first) as the report, with the ledger (B) as its detail? | Yes, A with B behind it |
| 8 | Show the **away digest** the first time you return after something was parked, and otherwise nothing? | Yes |
| 9 | After a long run of quickly accepted defaults, should the tool **offer** a pause, never stopping on its own? | Yes |
