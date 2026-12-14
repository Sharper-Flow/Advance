# TurboGoost — Open questions and validation backlog
Updated: 2026-12-09

## High priority
1. How should Intent Contract approval be authenticated, versioned and enforced across worktrees, branches and merges?
2. Which Engineering Plan changes need a checkpoint and short rationale, and how can the harness detect them cheaply?
3. How should an approved intent amendment invalidate dependent plans, code and tests without restarting unaffected work?
4. What exact semantic-proximity or code-locality measure was referenced, and what primary research validates agent navigation effects?
5. Which navigability metrics correlate with successful, low-cost future agent maintenance?
6. How can agents search prior art efficiently without over-researching trivial work?
7. How do we keep verification independent when agents write implementation and tests?
8. When is recursion, delegation, concurrency or self-evolution worth its added cost?
9. How should model-specific harness complexity adapt without losing security controls?
10. Which data must survive compaction and delegation, and how is provenance preserved?

## Experiments to design
- Intent boundary bypass tests, including direct worktree edits and conflicting agent branches.
- Library substitution: evaluate equivalence, security/licensing, scope, evidence and escalation.
- Code navigation challenge with fresh agents across different module organizations.
- Static vs adaptive orchestration under fixed budget and independent acceptance.

## Research governance
All 14 concerns remain open; record mechanism, alternatives, dependencies, evidence, failure modes and validation before closing any. Avoid turning the three-plane hypothesis into an implementation requirement prematurely.
