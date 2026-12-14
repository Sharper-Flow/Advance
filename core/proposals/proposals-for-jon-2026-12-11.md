# Proposals for Jon (not agreements)

**Status update 2026-12-11: Jon replied "Approve all" and these proposals are now recorded as agreements in principles-and-decisions.md section 9.** Original status: every item was a **proposal** with a recommended answer, reasoning, evidence and tradeoffs, including context and token cost. Nothing here is decided or promoted. An item becomes an agreement only when Jon approves it into [principles-and-decisions.md](../agreements/principles-and-decisions.md). Evidence labels: [E] external with confidence H/M/L, [I] my inference, [A] already agreed. Detail sources: `backstock/research/gap-designs/` (G1 to G5), `backstock/research/folder-vs-agent-responsibility/folder-vs-agent-responsibility.md`, `core/synthesis/full-picture.md`.

**Directions Jon had responded to positively (since approved with the rest, 2026-12-11; see principles-and-decisions section 9):** (a) "how strongly a rule binds" as a field separate from how it is checked; (b) versioned records. Both are folded into the proposals below.

## P1. Which decisions are reserved for Jon (closed list)
**Proposal:** a short closed list of human-reserved classes, kept deliberately small: changing the Intent Contract (goals, requirements, acceptance criteria, non-negotiable constraints); changing a rule whose strength is "mandatory-fixed"; changing authority or approval rules themselves; spending beyond a declared budget; irreversible or externally visible actions (production, deletion, publishing, spending money); license/legal commitments; picking among options where the Intent Contract is silent and the choice changes outcome, cost or risk. Everything else is agent judgment inside the Contract, reported afterwards [A: end-of-work report].
**Why:** matches [A] three decision domains and Jon's own substitution example. Concord's K8 shows a closed list works in practice [E, M, source read]. Heavyweight approval hurts delivery, so keep the list short [E, M: DORA, summary-level].
**Tradeoffs:** a closed list is predictable and cheap, but it can miss novel risks (mitigation: an escalation catch-all, see P3) and is gameable by classification (proposer relabels a decision) [E-ish, G5]. So classification must be done by the harness from observable facts (paths touched, dependency or schema diffs, budget), not by the proposing agent.
**Cost:** zero model tokens for classification when done from diffs; one approval card per reserved event.

## P2. May one agent approve another agent's plan change?
**Proposal:** yes for Engineering Plan changes that stay inside the Intent Contract and are not on the reserved list, if the approver is independent in *context and authorship* (fresh context, did not write the change) and a deterministic gate passes (tests, scope checks). No for anything reserved, and no for waivers. The approval record (who, what evidence, which Intent version) is stored.
**Why:** a fresh-context verifier found more seeded faults than the builder's own checks, while a different-provider model added nothing in one small study [E, L-M]; model errors are correlated, so a second agent is not automatically independent and a quorum overstates independence [E, M]. So independence should be defined by context and authorship, and backed by executable checks, not by agreement between models.
**Tradeoffs:** cheaper than human review and avoids approval fatigue (93% of manual prompts approved in Anthropic's auto-mode post, vendor source [E, M]), but correlated errors remain. Low-risk, reversible changes only.
**Cost:** one fresh-context review pass per plan change; no human tokens.

## P3. What happens when Jon is unavailable?
**Proposal:** park, don't guess. A reserved decision blocks only the work that depends on it; independent work continues; the harness records the question, the options and the evidence, and the default for anything irreversible is deny. Reversible reserved decisions may proceed on a branch behind a flag, un-promoted, until Jon answers.
**Why:** consistent with promotion needing authorization [A] and with spike practice (promote findings, not code) [E, M-]. Avoids both stalls and silent overrides.
**Tradeoffs:** parked work can age; need an expiry and a reminder. Cost: one stored question record; no tokens while parked.

## P4. Who may waive a rule or stop a change?
**Proposal:** the owner of the excepted rule may waive it (Jon for the Intent Contract and mandatory-fixed rules); waivers are recorded with scope, reason and expiry; harness-level rules marked non-waivable cannot be waived at project level. Anyone with standing (any agent, any verifier, Jon) may *stop* a change (a stop is always safe); only the owner may *resume* it over an unresolved objection.
**Why:** exceptions sit with the rule's owner in GitHub bypass lists, Sentinel override levels and the two-person rule [E, M]; asymmetry (stop easy, resume owner-only) is the safety-critical escalation norm [I].
**Tradeoffs:** easy stops can be abused to stall; mitigated by requiring evidence on a stop and logging it. Cost: one record per stop or waiver.

## P5. May exploratory code be copied into production?
**Proposal:** default "promote findings, not code": exploratory work answers a declared question and the answer is promoted; production code is re-implemented in a fresh context from the answer. Copying is allowed only through a provenance-labelled route (labelled artifact, harness-set provenance, passes the full production gate), never by moving files.
**Why:** XP spike practice and technical-debt origin of prototypes support it [E, M-, L for agents: no agent-specific evidence on leakage]; it also fits [A] exploratory code may inform agreement but production needs sufficient agreement.
**Tradeoffs:** re-implementation costs tokens (a second pass) but removes the prototype-debt class of defects; the copy route preserves speed for clean, tested code. Cost: roughly one extra implementation pass for promoted spikes.

## P6. Is established policy its own class of owner?
**Proposal:** no. Treat policy as a *record with an owner and an enforcement mechanism*, not a fourth authority category: same fields as any rule, with owner = harness/organization and strength = mandatory-fixed or mandatory-waivable.
**Why:** the schema, OPA, XACML and rulesets precedents keep authority, scope, enforcement and status as separate fields [E, M]; making policy an owner class would blur authority and enforcement, which [A] says are independent dimensions. Owner rank (harness above project above feature above task for restrictions, strictest wins) falls out of scope.
**Tradeoffs:** less intuitive naming; more uniform handling. Cost: none.

## P7. How strongly a rule binds, and versioned records (favored directions)
**Proposal (strength):** add a strength value to each rule, separate from the enforcement mechanism: advisory (informs), mandatory-waivable (binding; owner may waive with record), mandatory-fixed (binding; not waivable below its owner). Mechanism stays separate (automated, independently verified, judgment).
**Proposal (versioned records):** every record carries a version stamp, an owner, status (proposed, accepted, superseded, rejected) and a supersedes pointer; changes supersede rather than edit; promoted work records the Intent version it was checked against, so stale results are detected by comparing stamps (lazy invalidation).
**Why:** strength levels follow Sentinel (advisory, soft-mandatory, hard-mandatory) [E, M]; it makes revisable choices (G3) and exceptions (G5) representable [E/I]; supersede-don't-edit and checksummed immutable history are the ADR and migration-tool practice [E, M]. Stale-rule damage is invisible to success metrics, so version stamps give a mechanical detector [E, M narrow].
**Tradeoffs:** one more field per rule; version bookkeeping. Cost: tiny in tokens (a stamp and a strength tag); the saving is that advisory rules can be loaded only when relevant while mandatory ones are always delivered by scope.

## P8. Other open items, with proposals
| Item | Proposal | Reasoning and cost |
|---|---|---|
| Promotion stages and approvers (Q03) | Three stages: task-local proposal, validated candidate, owner-accepted durable; promotion gate lives outside the proposing agent; reserved classes need Jon, others need independent verifier plus deterministic checks | GovMem shows gates trade false promotion for review burden [E, M]; keep reserved set small. Cost: review passes only for promoted items |
| Durability stored or derived | Derived (from status, scope and expiry), not a stored field | Fewer fields to keep consistent [I]; cost zero |
| Stale records: labelled or withheld | Withheld from default delivery; shown only when asked and labelled | Stale rules are followed (78/80) with no success penalty, so withholding is safer [E, M narrow]; cost: less context |
| Invalidation: eager or lazy | Lazy version-stamp checks at gates, plus eager impact sets only for reserved changes | Eager invalidation about 2.3x tokens in one study [E, L]; cost-sensitive |
| Dependency links ("requires") | Authored and reviewed by owners; inferred links only in the on-demand tier | A missing 30% of edges collapsed accuracy in one synthetic study [E, L]; keeps mandatory path deterministic |
| Protected set and amendment path | Intent Contract files and acceptance suite protected by host rules plus owned CODEOWNERS; a first-class "propose amendment" action | Flag-for-human cut GPT-5 cheating from 54% to 9% but barely moved Opus 4.1 [E, M]; so also keep independent acceptance. Cost: one proposal record per amendment |
| Test and acceptance ownership (Q10) | Acceptance suite authored from the Intent Contract by a context that has not seen the implementation; implementer may add tests but not edit acceptance | Independent tests catch more faults than the implementer's own (direction M, exact numbers unconfirmed) |
| Gold labels for rule-delivery testing | Jon (or a delegate he names) owns them; waiving a surviving mutant is a recorded owner decision | Authority question; no model tokens |
| Canary rules in the end-of-work report | Disclose them in the harness log, not the agent's context | Keeps canary integrity; costs nothing in tokens |
| Canonical layer numbering | Use the architecture map's layers as the index | Map is the structural axis; FULL-PICTURE is a mechanism cut |
| Evidence-use rule | One common evidence rubric across briefs; a claim is citable only with read depth and confidence stated | Brief grades were inconsistent (round 2) |

## P9. Folder-driven vs agent-driven responsibility
See P10 below and the research file. Short proposal: a hybrid.

## P10. Folder-scoped, role-scoped, task-scoped, or a hybrid
**Proposal (hybrid, not a decision):** let a folder be a *scope predicate and a home for records* (path-scoped rules, the folder's laws, its documentation), let the *role* set the authority and capability ceiling in a place the agent cannot write, and let the *task* declare its working set. The harness computes the mandatory rules from the working set and checks them at edit time. Folders may request tools or MCP, but a folder cannot grant itself privileges.
**Where it fits:** folder as scope matches deterministic delivery by scope [A], semantic organization (UI laws live where UI code lives), and just-in-time cost (nothing loads outside touched areas). It does not add a sixth dimension: it is a *value* of scope.
**Where it strains:** the agreed scope values (harness, project, feature, task) cut across folders; a folder cannot express *authority* or change control; cross-cutting work touches several folders; shell-mediated access can bypass path triggers; lazy rules can disappear after compaction until a matching file is touched again; and folder-granted tools are a privilege escalation if anyone with project write access can edit the folder's manifest (a repo skill can grant itself broad tool access in current harnesses [E, M]). Prohibitions need enforcement outside the harness.
**Options and costs:** folder-only (cheap, weak on authority); role-only (strong on authority, pays a fresh context plus role prompt on each spawn, weak on file-level laws); task-only (precise, needs good task declarations); hybrid (best coverage, a little more design). Detail and the proposed 144-run experiment are in the research file.
**Questions for Jon:** are folders a scope value or a record container only; who may edit a folder's tool-request manifest; are cross-folder tasks the norm; is a UI folder's law set owned by the same owner as the project's?

## Which items need your decision (summary)
P1 reserved list; P2 agent approvals; P3 unavailable behavior; P4 waiver and stop; P5 copy-allowed; P6 policy as owner class; P7 strength field and versioned records (favored); P8 table items; P10 folder hybrid.
