# 03. How Charcoal elicits answers

Labels: see [README](README.md). Sources: `.concord/law/specs/charcoal-commands.md`, `.concord/law/specs/elicitation-engine.md`, `skills/coal/SKILL.md`, `skills/sear/SKILL.md`, `server/src/engine.ts`, `server/src/findings.ts`, `.concord/docs/research/concern-and-evidence-linkage.md`. All **[R]** unless tagged.

## Split of work: skill judges, server enforces
The model extracts and submits conversation content; "the server never reads the conversation". The server holds state, refuses out-of-phase moves and unsupported writes, and checks recorded conditions. The traceability table marks what is "skill-only": whether the repository answers a question, whether questions are truly dependent, presentation to the user, avoiding re-asks, semantic completeness and the CAFE(S) review. [I] This is an honest map of which elicitation rules a harness can enforce and which remain model judgment.

## Phases
`/coal`: orient, draft, clarify, specify, design shape, challenge and confirm, one at a time, enforced by the server. `/sear` starts with extraction (fills draft from the conversation, presents extracted decisions with the user's quoted wording for agreement or correction), then enters clarify. A later answer that changes earlier output forces a revisit of the affected phase and rework of downstream records before advancing; "A revisit never silently discards an agreed decision."

## Question generation
1. **Orient first.** Read the request, repository, instructions, contracts and examples before asking.
2. **Draft first.** Record seven draft fields (problem, users, goals, constraints, exclusions, assumptions, candidate checks), each with text or an explicit `gap: true`. Gaps and uncertain material become clarify items.
3. **Fact or decision.** "All three commands must investigate facts the repository or conversation can establish rather than ask the user for them. Each question must concern a decision evidence cannot settle and offer a recommended answer and its consequence." Acceptance example 1: asking the user for a fact the repository holds "is a violation".
4. **Concern catalogue.** Eight seeded concerns: logging, error handling, security, observability, testing, data migration, context security, agent context cost (`engine.ts` `catalogue`). "Charcoal must raise applicable cross-cutting concerns even when the user did not mention them." Subject-specific concerns can be added with an id, reason and optional link, under the same rules.
5. **Findings by decision kind.** A question tagged with a decision kind (only `agent-interface` so far) returns matching findings from a small versioned index (id, version, source digest, source path and anchor, a summary of at most 400 characters, and stated limits). Findings are shown as advice "separate from the user's answer"; they never settle the choice. The pilot note: "A phase says *when* to look; the decision kind says *what* to look for." "No match means no curated finding matched, not no risk."

## Ordering and batching
- Dependency order. Each recorded question carries `dependsOn` ids; the server refuses unknown dependencies but cannot judge true dependence.
- Command spec: "When one answer shapes the next question, Charcoal must ask that question alone; Charcoal may group questions known to be independent."
- The skills are stricter than the spec: "ask one question at a time in dependency order, with a recommendation and its consequence." [I] The skills apply the cautious end of the spec's rule.
- Research ch. 11 notes grill-me moved from one-at-a-time to rounds of independent questions; Spec Kit clarify caps at five questions per session. For weaker models: "a small question budget, an explicit 'fact or decision?' classification, one decision per turn when dependency is uncertain".

## Coverage
- Every catalogue and subject concern must end with a disposition: decided, declined, or not applicable, each with a reason. "A not-applicable judgment is not a decline and must retain its reason." Before final confirmation the user sees each not-applicable concern with a one-line reason and can reinstate it.
- The server refuses final confirmation while any concern lacks a disposition. Its own limit: "This records the review; it does not prove that the model identified every concern."

## Stopping
Final confirmation is refused until "no unresolved decision could materially change scope or behavior, every critical requirement has an observable acceptance check, remaining unknowns and their impact are named, and the user has reviewed the requirements and design". A challenge pass checks contradictions, hidden assumptions, testability and scope, and reviews outputs with the five CAFE(S) questions as prompts, not scores. There is no question count limit in Charcoal's own law. [I] Stopping is by sufficiency and coverage, not by budget.

## How answers are stored
- **Decisions, not transcript.** "Record a question and answer: ... keep the decision and its status, not a transcript." Answers preserve "the user's wording where it binds"; settling needs the user's agreement, with `quotedWording`. A correction is never treated as acceptance of the original.
- **Records** (`engine.ts`): draft fields, questions, decisions (with a `replaces` chain and a stable decision key), concerns, requirements (text plus observable `check`), unknowns (text plus `impact`), one design record (boundaries, ownership, constraints, rationale, quality scenarios). Each item has a phase and a `needsRework` flag. Finding references carry id and version; a changed or removed finding marks the record stale and blocks advance.
- **Where.** In progress: per-user store outside the repository, versioned with stale-write refusal. After confirmation: written into the repository as requirements, design and one file per decision; the store entry is removed. Each fact has "one home at a time".
- **Resume.** Returns phase, open items, settled decisions and next step, so "Do not re-ask a settled decision as unknown." A Claude Code `SessionStart` compact hook and an OpenCode plugin restore this after compaction.

## How answers are made testable
- Specify phase: obligations in EARS-style wording ("When ... the system shall ...") and Given/When/Then examples for important behaviour, edge cases and failures. A critical requirement must carry an observable `check`.
- Design shape: quality attributes as measurable scenarios.
- The server checks that checks exist, not that they are good: "Semantic judgments and user intent cannot be proven merely by recording a status."

## Confirmation and writing
Final confirmation is bound to the shown contents, paths, working tree and state version through a digest; any change needs fresh confirmation. Writes go only through the server, into files carrying a Charcoal ownership marker; unmarked files are refused, not overwritten.
