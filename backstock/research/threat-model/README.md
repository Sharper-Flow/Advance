# threat-model: research behind the threat model (round R-J)

**Date:** 2026-12-11. **Status:** external research and inference; nothing here is an agreement. The proposal built from it is [core/proposals/threat-model-and-enforcement-perimeter-2026-12-11.md](../../../core/proposals/threat-model-and-enforcement-perimeter-2026-12-11.md).

## Files
| File | What it holds |
|---|---|
| [01-methods-and-agent-security-evidence.md](01-methods-and-agent-security-evidence.md) | Which threat-modelling method fits a theoretical design (STRIDE, MAESTRO, OWASP agentic top ten, Rule of Two, CaMeL patterns, attack trees); evidence that the agent under pressure is the main adversary (EvilGenie, ImpossibleBench, escalation channels); what holds against injection and poisoning |
| [02-incidents-and-base-harness-recheck.md](02-incidents-and-base-harness-recheck.md) | Incidents against coding agents (TrustFall, instruction-file poisoning, GitSpawn, s1ngularity, MCPoison) mapped to TurboGoost surfaces; re-check of omp 19.5.1 source on project trust and extension isolation; what changes under another base |

## Read depth
- Web sources: digests of stored copies through a fetch tool, never raw text. Escalation-channel paper read to 100k of 120k characters. MCPoison: search titles only.
- omp: raw source lines read directly from the default branch (`docs/extensions.md`, `runner.ts`, one test file); whole files not read.
- Earlier rounds reused without re-fetching: brief 14 (security), R8-B (poisoning), R8-D (isolation), R8-E (ImpossibleBench), field comparison (capability matrix, spikes), folder-vs-agent responsibility, walkthrough 06.

## Earlier work this builds on
[briefs/topics/14-security-and-trust-boundaries.md](../briefs/topics/14-security-and-trust-boundaries.md), [gap-closure-round8/](../gap-closure-round8/R8-D-isolation-tier-line-awareness.md), [base-harness-field-comparison/](../base-harness-field-comparison/README.md), [folder-vs-agent-responsibility/](../folder-vs-agent-responsibility/README.md), [end-to-end-walkthroughs/06](../end-to-end-walkthroughs/06-verifier-rejection-and-tampering.md).
