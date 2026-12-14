# TurboGoost — Evidence ledger
Updated: 2026-12-09

Evidence classes: **Production report** (operational account, not controlled trial); **Controlled study** (reported experimental result, replication not established); **Exploratory paper** (mechanism candidate); **Conversation decision** (agreed direction, not external evidence).

| Claim or mechanism | Source lead | Evidence class | Limitation / next check |
|---|---|---|---|
| Harness design and agent-readable environment matter | OpenAI harness engineering report, cited in imported deep research | Production report | Inspect primary report and operational context |
| Clean subagent contexts and external notes can help | Anthropic agent guidance, cited in imported deep research | Production guidance | Task-specific tradeoffs; verify original |
| Model-harness performance varies materially | Pairing Matters, described in imported deep research | Controlled study | Reproduce benchmark setup and costs |
| More agents can be costly or harmful | Coding-agent team study, described in imported deep research | Controlled study | Validate task mix and evaluation |
| Dynamic orchestration script regeneration | COS, described in imported deep research | Exploratory paper | Not established for professional SWE |
| Graph growth and task-scoped context | GAD, described in imported deep research | Exploratory paper | Need SWE production validation |
| Independently audited durable state | LongHorizon-Harness, described in imported deep research | Exploratory paper | Inspect threat model and audit independence |
| Requirements-to-code traceability | TraceDev and ADR-Control, described in imported deep research | Exploratory research | Test effect on accepted changes |
| Semantic navigability / code proximity | Current discussion and research candidates | Open research question | Identify exact metrics and primary empirical studies |
| Protected intent + agent-editable plan | User/assistant foundational discussion, 2026-12-09 | Design principle | Enforcement design not selected |
| Git as historical ledger | User/assistant foundational discussion, 2026-12-09 | Design principle | Git does not prove authorization or capture uncommitted state |

This ledger intentionally avoids treating the imported report's numerical claims as independently verified. See original briefs for further leads and references.
