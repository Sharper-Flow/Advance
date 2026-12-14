# Reserved class 7 and up-front elicitation: ownership decides, elicitation shrinks silence (proposal v2, not an agreement)

**Status:** proposal for Jon; nothing here is approved. v2 reworks v1 around three statements Jon made on 2026-12-11, recorded in [principles section 11](../agreements/principles-and-decisions.md): (1) who decides depends on who owns the domain, (2) extensive up-front elicitation of user-owned decisions is part of the goal, (3) context load means the size of what a model sees at once. It builds only on what is agreed: the three decision domains and ownership by responsibility [A §4], the Intent Contract's authority boundaries [A §5], P1 (closed reserved list, classified by the harness from observable facts), P3 (park, don't guess), P7 (records carry owner, scope, strength), P8, and the end-of-work report [A §3]. v1 is superseded; its content is folded in below.
**Labels:** [A] agreed · [E] external evidence (H/M/L) · [I] my inference · [N] new proposal · [U] unvalidated. Evidence was read through fetch summaries, not full text; many studies are synthetic.

## 1. What Jon said (verbatim) and what it settles
- Ownership: "whether i decide or the agent decides something depends on who has ownership of that domain, see our previous convo on that" (cmsg_01NLY134FkEfRrBkaroxA9bgKHrvBvvFAxe6fp84bp3kot). His earlier words: "things that the user, is Responsible for and needs to uh, judge or make judgment on"; "the agent is responsible for, um, those things and those decisions and can do it autonomously"; "it's not just by type that we sort these things, but rather by uh, responsibility" (full quotes and turn ids in principles section 11).
- Elicitation: "An EXTENSIVE amount -- this is part of the goal -- the agent must elicit as many possible answers from the user about the things that are in user ownership domains as possible UP FRONT. see Sharper-Flow/Charcoal and the research in that repo" (cmsg_01NLY134FkEfRrBkaroxA9bgML2VuSau6nN42nYWhis6pe).
- Context: "correct, the first": context load is the size of what a model sees at once [A §11].

**Consequence.** v1 asked "should silence default to the agent or to Jon?" and proposed a handful of questions. Both framings are replaced. There is no global default: the owner of the domain decides, and the Contract is elicited extensively where Jon owns the domain, so that later silence is rare and mostly falls where the agent owns the decision and may simply decide and report. Class 7 shrinks to a small residue (section 4).

## 2. The resolution procedure for a decision the Contract does not already settle [N, built from agreed parts]
```
 decision arises -> (0) not material? (outcome, cost, risk: observable facts)  -> proceed, no record needed
                    (1) an established constraint governs it?  -> apply as written (challenge with evidence = amendment route, never silent override) [A §4]
                    (2) resolve the owning domain from ownership records by scope
                        agent-owned  -> decide, proceed, report at end [A §3]        (P1 classes 1-6 still reserved to Jon)
                        user-owned, covered by an elicited clause -> apply it
                        user-owned, NOT covered (an elicitation miss) -> reserved: P3 park; reversible work continues un-promoted; irreversible denied;
                                                                          Jon's answer becomes a Contract clause (late elicitation)
                        unclear / straddling / conflicting records -> the residue (section 4)
```
Why this is mostly deterministic: step (2) is a lookup of owner and scope fields on records [A §9 P7] that the Contract's authority boundaries already require [A §5]. The model is not asked whether the Contract is silent; the harness matches the decision's observable scope (paths, dependency or schema diffs, interface or UI surface, spend, external effect) against ownership records. P1's classes 1 to 6 (spending beyond budget, irreversible or external actions, licence, mandatory-fixed rules, authority rules, Contract changes) stay human-reserved regardless of area [A §9 P1].

**What counts as an ownership record.** An authority-boundary entry in the Intent Contract: a scope predicate (area, path, kind of decision), an owner domain (user, agent, constraint), strength (advisory, mandatory-waivable, mandatory-fixed), version and provenance [A §5, §9 P7]. Ownership is by responsibility, not by type [A §11]: the same kind of thing (for example a library) can be agent-owned in one area and user-owned in another.
**Precedence rules [E M, adjacent practice]:** constraints before ownership; more specific scope before general (nearest-wins for defaults); restrictions compose strictest-wins; two records at the same scope that disagree is an error to escalate, not to resolve by recency or by the agent. Known hazard from CODEOWNERS: a path with no owner is silently unassigned (nobody is required), so unowned must never silently mean "the agent decides"; it is the residue.

## 3. Extensive up-front elicitation, scoped to user-owned domains [N mechanism for an agreed goal]
**The goal is agreed [A §11]; everything below is a proposed mechanism.**

**Design tension to solve, not to argue:** the elicitation must be extensive, yet must not blow the minimum-context goal. Resolution: *breadth lives in records, never in standing context* [A §6, §7]; the working agents see only the clauses that apply to their task, delivered by scope. Under the agreed measure (size of what a model sees at once, section 11) many short, fresh, single-area elicitation contexts are cheap in the measure that matters even if their total tokens are large.

1. **A dedicated elicitor, in short fresh contexts, one area at a time.** Each elicitation context holds: the floor, one user-owned area, the questions for it, and pointers to answers already recorded for adjacent areas. It never holds the whole conversation or the whole Contract. It writes records, not transcripts.
2. **Scope: only user-owned domains.** First step is the *ownership pass*: a coarse list of areas, with Jon assigning each to user, agent or constraint (agent-proposed with a recommended answer and a reason, for Jon to confirm or change). "You decide" is itself an ownership statement and becomes an agent-owned record. This pass is small (areas, not decisions) and defines what the rest of the elicitation covers. Agent-owned and discoverable matters are not asked about.
3. **Research before asking [A §3 cheap lookups, early].** For each user-owned area the elicitor first looks up the codebase, documentation and existing implementations, in throwaway investigator contexts, so questions are informed and nothing discoverable is asked. This is where the generous lookup budget is spent, outside the working context.
4. **Question generation.** Scaffolded, not free: per area, cover the information dimensions the timing study used (goal, input, constraint, context) [E L-M]; derive questions from the plan's likely decision points and from the repository; use probing follow-ups rather than only direct clarifications, because probing uncovered more implicit requirements than clarifying in ReqElicitGym [E L]; run an ambiguity pass on each draft clause (rewrite in a structured form such as EARS, translate to a checkable form, treat disagreement between several translations as an ambiguity signal, as the vendor spec-analysis pipeline does) [E L, vendor, unmeasured].
5. **Batching and ordering.** **[A §12: asked one at a time, batched for the agent through a question/ask tool (grill-me); no limit on questions in the early stage; goal: close as many gaps as possible before implementation.]** The agent holds a batch by area; Jon sees one question at a time. Within a batch, order by decision impact (goal and constraint questions first, as clarification of goals pays most when early) [E L-M]; prefer choices with a recommended default over open questions, to lower Jon's effort; keep each batch bounded by a parameter Jon can adjust. "Extensive" means high coverage of user-owned decisions, not redundant or low-value questions: ranking and pruning by expected impact is compatible with extensiveness (CLARITI found 3 well-chosen questions beat 5 generic ones per task [E L]; that is about efficiency per question, not an argument for fewer questions overall).
6. **Where answers live.** Each answer becomes a typed Contract clause in the protected intent store (S1): owner = Jon, scope tags, strength (binding constraint versus advisory preference, per P7), version, and the verbatim answer kept as provenance in a non-delivered field. Delivery is by scope: a task receives only the clauses whose scope matches its working set, one line each, advisory preferences only when relevant [A §6, §9 P7]. The elicited Contract can therefore grow large while any one task's context stays small; the brief budget (J21) caps and ranks what is delivered.
7. **Stopping.** Extensive is not endless. Proposed coverage report: user-owned areas by information dimension, each cell answered, delegated ("you decide") or explicitly deferred; plus a saturation signal (recent probes uncover nothing new); Jon declares "enough" from that report. Residual gaps are then handled by late elicitation (step 4 of the procedure) at increment boundaries, not mid-execution, because late questions waste work [E L-M].
8. **Re-opening.** New user-owned areas discovered while architecting an increment trigger a batched elicitation at that boundary.
9. **Measurement.** Elicitation yield (new clauses per question), coverage of the user-owned grid, and, as the test that matters, **later silence in user-owned areas** (elicitation misses per work item) on a seeded or real run. Question-count and Jon-time are reported but are not success criteria; later silence is.

### Hook for the Charcoal findings (filled in [intent-contract-elicitation-proposal-2026-12-11.md](intent-contract-elicitation-proposal-2026-12-11.md), section 1; the rows below are the original pending list)
Jon pointed to `Sharper-Flow/Charcoal` and its research. A separate thread is studying it and will write findings under `backstock/research/`. An earlier project note records, second-hand, that Charcoal covers foundation order, elicitation, test ownership, context compaction and multi-agent failures, and the research synthesis retains it as "a curated lead and evidence collection" whose underlying studies should be assessed rather than taken as independent confirmation. When the findings land, fill this table; each row is a place where this proposal is currently my own scaffolding:
| Design point | This proposal's current answer | Charcoal finding | Change needed |
|---|---|---|---|
| Question generation (taxonomy, scaffolds) | Dimensions plus probing plus ambiguity pass | pending | |
| Ordering and batching | By impact, per area, with defaults | See the elicitation proposal: dependency first, impact second; Jon's answer: sequential for Jon, batched for the agent [A §12] | |
| Stopping and coverage | Coverage grid plus saturation, Jon declares enough | pending | |
| Elicited-answer form and storage | Typed scope-tagged clauses with verbatim provenance | pending | |
| Foundation order (what must be asked first) | Ownership pass first, then goals and constraints | pending | |
| Test ownership and acceptance elicitation | Acceptance authored from the Contract by a separate context [A §9 P8] | pending | |
| Evidence strength of the underlying studies | n/a | pending | |

## 4. The residue and how small it can be
After the ownership pass and extensive elicitation, a decision falls to Jon unexpectedly only when:
| Residue case | Example | Handling (proposed) |
|---|---|---|
| Elicitation miss in a user-owned area | A look-and-feel choice nobody asked about | Reserved; P3; the answer becomes a clause (late elicitation). Expected to be rare by construction |
| No ownership record matches (unowned area) | A new kind of decision no boundary mentions | **Ask one ownership question** ("who owns this area?"), batched; reversible work proceeds on a branch as a recorded tentative choice; irreversible waits; the answer becomes an ownership record, so the same case never recurs |
| Straddles domains | "Which UI library": agent-owned library choice, user-owned look | Split into domain-pure parts if separable: the agent-owned part proceeds, the user-owned part is reserved. If inseparable, the human owner prevails, because agent judgment is "within authorized boundaries" [A §4] and restrictions compose strictest-wins [E M]. [I] |
| Conflicting ownership records at the same scope | Two entries disagree | An error escalated to the owner of the records [E M]; never resolved by recency or by the agent |
| Ownership match uncertain (tags missing or ambiguous) | Decision scope not tagged | A fresh-context judge may only *add* a flag, never lower a reservation set by a deterministic step; two runs, escalate on disagreement [E M: detection by models is unreliable and model-dependent] |
**How small it can be.** Its size is set by three controllable quantities: coverage of the ownership map, coverage of the elicited user-owned grid, and how often genuinely new kinds of decisions occur. Each resolved case permanently shrinks it (monotone: ownership records and clauses persist and supersede). I cannot give a number: no study measures later silence against an elicited contract, and the starting rate depends on Jon's answers. It is measured by the owner-unresolved rate among material decisions and by elicitation misses per work item, in a pilot using Jon's gold labels [A §9 P8] and his repositories [A §10]. [U]

## 5. Evidence summary (kept from v1, with additions)
| Finding | Source | Grade |
|---|---|---|
| Models rarely ask on their own; detecting underspecification is unreliable and model-dependent (0.74 to 0.89 for the best, near chance for others; best misses 18% under strong prompting) | Ambig-SWE (arXiv 2502.13069) | [E M] direction; synthetic |
| Interaction recovers 54% to 89% of full-spec performance | same | [E M] |
| Goal clarification most valuable early; late clarification wastes work (up to 21.7% to 52.9% of actions); natural asking rates and success are low | Ask Early, Ask Late, Ask Right (arXiv 2605.07937) | [E L-M] |
| Few well-chosen questions beat many generic ones per task (3.0 questions reached 36.8% vs 35.6% for 5.1 from a stronger model) | CLARITI (arXiv 2604.14624) | [E L] |
| LLM interviewers elicit a small share of implicit requirements (best 0.32; GPT-5.2 0.13; Opus 4.5 0.08); probing beats clarifying | ReqElicitGym (arXiv 2602.18306) | [E L] |
| Refine, formalize, analyze pipeline for requirement defects (detail level, ambiguity, inconsistency, incompleteness); no quantitative results | Kiro spec analysis (vendor) | [E L] |
| Unverified mistakes compound (about 2x failure on top of one); agents judge own correctness about 53% of the time | BOBA-Bench (arXiv 2611.02207) | [E M] |
| One accountable decider per decision; multiple approvers diffuse accountability | RACI, DACI, RAPID background (project's G5 research, not fetched) | [E L] |
| Path to owner; last match wins; unowned paths silently unassigned | CODEOWNERS (project's folder-vs-agent research) | [E M] |
| Resolution pipeline: filter by standing, detect, compare on explicit priority, escalate when silent; same-scope disagreement an error | G1 research and governance mechanics | [E M adjacent] |
| Concord reserves six operator-approval classes and leaves the rest to the agent | Concord CD-0243 D2 | [E M] |
| Typed stored intent survives handoffs better than prose | Intent-preservation brief | [E M] |
**What evidence cannot say:** nothing measures eliciting an *extensive* contract from a human for a coding agent, or later silence against it; Charcoal findings are pending. [U]

## 6. Effect on the open items from v1
| v1 open item | Now |
|---|---|
| Should silence default to "agent decides" or "ask Jon"? | **Answered by Jon:** depends on domain ownership [A §11]. No global default. Remaining question is only how the residue is handled (section 4) |
| Is it acceptable that silent reversible choices proceed as recorded assumptions? | **Reshaped.** Agent-owned choices are ordinary decisions, reported at the end [A §3], not "assumptions". The tentative-choice record applies only to the residue (unowned area, reversible), pending Jon's ownership answer. The question narrows to that case |
| Would Jon answer a handful of completeness questions? | **Answered: an extensive amount, up front, for user-owned domains** [A §11]. Replaced by the mechanism in section 3 |
| Gold-set labeller | Still open (Jon or a delegate, per P8). Jon's elicited answers are themselves ground truth for user-owned areas |
| Model only adds flags in the grey zone | Retained, now applied to uncertain ownership matches (section 4) |
| Materiality predicate and coverage check | Materiality retained (it is class 7's own wording [A §9 P1]); "coverage check" becomes ownership lookup plus clause lookup |

> Principles §12 (2026-12-11): Concord and Charcoal supply elements, not practice. Vector analysis for finding gaps is Jon's strong inclination, hooked in the elicitation proposal section 6.

## 7. Questions for Jon (open)
1. **Unowned areas.** Is "ask one ownership question; reversible work proceeds tentatively on a branch; irreversible waits" the right handling when no ownership record matches?
2. **Straddling.** When a decision cannot be split by domain, should the human owner prevail?
3. **Pre-filled ownership.** May the elicitor propose an owner for each area with a reason, for you to confirm or change, rather than asking open-ended?
4. **Stopping.** Do you want to declare "enough" yourself from a coverage report?
5. **Storage of answers.** Keep your verbatim answer as non-delivered provenance on each clause, with a short normalized clause delivered to tasks?
6. **Seeding.** Are there user-owned areas you already know you will want to answer first (for example look and feel, product direction)?
