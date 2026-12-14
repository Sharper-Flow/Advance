# TurboGoost — Architectural hypotheses
Updated: 2026-12-09 | None are approved implementation designs

## H1 — Two authority-governed documents
A user-governed **Intent Contract** and agent-governed **Engineering Plan** both reflect current accepted truth. Baseline and subsequent Git commits preserve history. Protected intent changes require explicit user approval enforced by a trusted gate, not by prompt compliance alone.

## H2 — Three-plane separation
- **Durable intent and evidence:** approved objectives, decisions, artifacts, provenance, dependency links.
- **Mutable executable orchestration:** decomposition, delegation, execution graph, feedback and replanning.
- **Trusted runtime:** permissions, verification gates, resource budgets, checkpoints, rollback and escalation.

This is a conceptual separation; it need not imply three services, databases or repositories.

## H3 — Minimal traceability
Use version-controlled artifacts and automatic instrumentation rather than maintaining a verbose decision-history file. Capture meaningful rationale for consequential changes. Checkpoint plans before material transitions; do not assume every tool action needs a commit.

## H4 — Agent-native software architecture
Optimize semantic clarity, symbol discoverability, dependency transparency, localized changes and verifiable behavior. Benchmark with fresh agents and real maintenance tasks; avoid assuming one universal module layout.

## H5 — Guarded self-evolution
Allow orchestration to evolve in response to evidence without redefining intent or bypassing trusted acceptance. Compare new strategies against previously validated outcomes, enforce budgets and support rollback.

## Distinguish authority from file permissions
An agent can technically edit a protected file in a worktree; the trusted promotion/merge gate must reject unauthorized changes. Git snapshots provide history, not authorization.
