# 01. Field survey and candidate list

Date 2026-12-11. Scope per Jon: provider-neutral, open harnesses in the same bracket as opencode and omp. Excluded by instruction: Codex, Claude Code, and any harness from a specific model vendor.

## How the field was surveyed

1. Searched the web for 2026 roundups of open-source terminal coding agents (standard and extended search). Used one roundup in detail: Agentpedia, "Best Open-Source Terminal Coding Agents in 2026" (updated Nov 2026; release data fetched 2026-11-27) **[SECONDARY]**. Other roundups appeared in results (Pinggy, ml.ai, critique.sh, betterclaw, autocoder.dev); I did not read them. A single secondary source is a weak basis for completeness, so treat the list as a reasonable sample, not a census.
2. For each plausible candidate, cloned the repository (shallow) and read docs and targeted source. Release numbers quoted from the roundup are secondary and may be stale.

## Candidates considered

| Harness | License (as read) | Provider-neutral? | Decision | Reason |
|---|---|---|---|---|
| **opencode v2** (anomalyco/opencode, 2.5.1) | MIT [SOURCE] | Yes (custom OpenAI-compatible providers, many providers) | In (read in depth, round 1 and here) | Named by Jon; Concord's current host |
| **omp / oh-my-pi** (can1357, 19.4.11) | MIT [SOURCE] | Yes | In (read in depth) | Named by Jon; Jon's stated lean |
| **Pi** (earendil-works/pi, coding-agent 1.9.1) | MIT [SOURCE] | Yes | In (read in depth) | omp is a fork of Pi; Jon's reason ("Pi core") requires looking at it directly. Not previously compared |
| **CodeWhale** (Hmbown/Codewhale, Rust) | MIT [SOURCE] (LICENSE text credits "DeepSeek-TUI Contributors") | README says any model; origin appears DeepSeek-focused (INFERENCE from the license text and docs filenames such as `DSH_COMPATIBILITY.md`) | In (read: hooks, authorization order, sandbox crate) | Only candidate with an OS sandbox crate; layered authorization docs close to our enforcement questions |
| **Goose** (block/goose, now under a Linux Foundation project per roundup, Apache-2.0) | Apache-2.0 [SOURCE] | Yes | In (read: hooks, permissions, subagents docs; prompt size) | MCP-centric architecture; blocking hooks via Open Plugins spec |
| **Cline** (cline/cline, SDK 0.2.x plus CLI) | Apache-2.0 [SOURCE] | Yes | In (read: plugin/hook docs, prompt size) | New SDK with `beforeTool` blocking hook, subagent plugin example |
| Crush (Charm) | FSL-1.1-MIT, source-available, not OSI [SECONDARY] | BYO key | Out (not read) | Not fully open source; Jon asked for open harnesses |
| Kilo CLI | MIT [SECONDARY] | Yes | Out (not read) | Roundup says acquired by Anaconda (Jul 2026) and main branch not taking features: maintenance risk [SECONDARY] |
| OpenHands | MIT [SECONDARY] | Partial | Out (not read) | Different class: server and Docker sandbox platform rather than an extensible CLI harness; could be revisited if a container-first base is wanted |
| Open Interpreter (Rust, 0.0.x) | Apache-2.0 [SECONDARY] | n/s | Out (not read) | Very early version numbers; not read, so unassessed rather than rejected |
| Qwen Code | Apache-2.0 [SECONDARY] | Partial, "tightly tied to Qwen" | Out | Vendor-tied by the roundup's own description |
| Aider | Apache-2.0 [SECONDARY] | Yes | Out | No extension mechanism documented; slowest-moving per roundup |
| Plandex | MIT [SECONDARY] | Yes | Out | Cloud service winding down, last release Jul 2025 per roundup |
| Codex CLI, Claude Code, Gemini CLI, etc. | n/a | Vendor | Out by instruction | |

Judgment calls to flag: (a) OpenHands, Open Interpreter and Kilo were excluded without reading source; a reviewer may want one of them in. (b) CodeWhale is young (0.x) and was renamed, so including it is a capability probe more than a maturity peer.

## Reading depth per candidate (what "in" means)

| Candidate | Depth |
|---|---|
| opencode, omp | Round 1 plus this round: source for hooks, subagents, sessions, events, prompts; docs for permissions/policies/approval; built and ran omp's SDK to measure (03) |
| Pi | Docs (security, extensions, how it works), source for system prompt and tool definitions, npm package installed and measured, subagent example read |
| CodeWhale | HOOKS.md and AUTHORIZATION_ORDER.md fully skimmed; sandbox crate listing and install docs; prompt golden fixtures sized. Rust source not traced |
| Goose | Hooks, subagents, tool permissions docs; prompt template sizes; grep for sandbox. Rust source not traced |
| Cline | Plugin/hook docs, CLI reference, system prompt source sizes. SDK source not traced |

Nothing was run against a model. Hook and permission behavior is as documented or as read in code, not exercised.
