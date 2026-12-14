# 02. Capability matrix against what TurboGoost needs from a base

Neutral. Cells state what exists and the evidence grade; blank judgment is deliberate. "Block hook" = a pre-tool-call extension point that can stop the call. Needs come from the coordinator's list and `core/agreements/principles-and-decisions.md` sections 4, 6, 7 (round 1 file 02 defines R1-R10; this file reuses them where relevant). Depth differs by candidate (see 01): cells for CodeWhale, Goose and Cline are docs-led and less verified than opencode, omp and Pi.

## Matrix

### N1. Pre-tool-call blocking

| Harness | Mechanism | Failure behavior | Reaches sub-agent calls? |
|---|---|---|---|
| opencode 2.5.1 | In-process plugin `tool.execute.before`; reject with `Tool.Error` (only hook with a failure channel) [SOURCE `plugin/hooks.ts`]. Also fires for Code Mode nested calls (`codemode` flag) [SOURCE `tool.ts`] | Plugin runs in-process; a thrown `Tool.Error` rejects. Behavior on unexpected plugin defect: UNKNOWN | Sub-agents are child sessions in the same plugin runtime; events carry `sessionID` and `agent` [SOURCE]. Not run |
| omp 19.4.11 | In-process extension `tool_call`: block, revise input, add context [DOCS] | Fails closed on error/timeout (30 s default) [DOCS `extensions.md` 1723] | Child sessions rebind parent extensions [SOURCE `task/executor.ts`] |
| Pi 1.9.1 | In-process extension `tool_call` returns `{block, reason, terminate}` [DOCS `extensions.md` 973-1004] | Handler-level; fail-closed behavior on throw: UNKNOWN | No built-in sub-agents; the example extension runs sub-agents as separate `pi` processes [DOCS example README]; whether the child loads the same extensions: UNKNOWN |
| CodeWhale | Shell-command hook `tool_call_before`; exit 2 denies [DOCS `HOOKS.md`]; hook `ask` also possible | Headless `ask` fails closed [DOCS]. Hook timeout behavior: UNKNOWN | **No** for operator hooks on sub-agent calls; `deny` rules in `permissions.toml` do reach sub-agents [DOCS] |
| Goose | Shell-command `PreToolUse` hook: exit 2 or `{"decision":"block"}` [DOCS `hooks.md`] | **Default `on_failure: allow`**, i.e. a failing/timeout hook lets the call proceed unless set to `block` [DOCS line 127] | UNKNOWN |
| Cline SDK | Plugin `beforeTool` returns `{skip, reason}` or input replacement or policy [DOCS `sdk/plugins.mdx`]; CLI docs say to use a `PreToolUse` hook to block commands | UNKNOWN | Plugin example "agents-squad" spawns background agents; hook inheritance UNKNOWN |

### N2. Extension points, tool and MCP scoping

| Harness | Extension API shape | Tool/MCP scoping |
|---|---|---|
| opencode | In-process TypeScript `Plugin.define` with `ctx.*.hook`, tool transform, session API; npm/git/local; `plugins` array enable/disable [SOURCE/DOCS] | Permission actions per tool and per MCP tool; MCP default-routed through Code Mode `execute` unless `codemode:false` [DOCS `tools.mdx`]; per-agent permissions; sub-agent allow-list via `subagent` rules |
| omp | In-process TypeScript extensions (events, tools, commands, renderers, providers); wide event surface [DOCS] | Per-agent `tools`, `mcp` (names or none), `skills`, `memory:false` in agent frontmatter [DOCS `task-agent-discovery.md`]; per-tool approval policy |
| Pi | In-process TypeScript extensions, skills, prompt templates, packages via npm/git; `reachesTools` and `prepareLoadout` for tool visibility [DOCS/SOURCE grep] | MCP via `.pi/mcp.json` (project, behind trust) [DOCS]; no permission system by design [DOCS `security.md`] |
| CodeWhale | "Everything is a plugin" (hooks, tools, bundles; marketplace); shell-process hooks, not in-process [DOCS]; loads Claude-Code-style plugins [SECONDARY/DOCS filenames] | `permissions.toml` typed rules, path rules, per-command tool allow/deny, MCP [DOCS] |
| Goose | MCP extensions plus Open Plugins hooks (shell); oi-kit/ACP embedding [DOCS] | Per-extension tool permission levels; docs advise fewer than 25 enabled tools [DOCS `tool-permissions.md`] |
| Cline | SDK plugins (tools, hooks, slash commands, TS/JS) installed by CLI from file URL/git/npm [DOCS] | Auto-approve policy, `.clineignore` (enforced via hook per docs) [DOCS] |

### N3. Sub-agents and fresh context (R2)

| Harness | Sub-agents | What the child receives |
|---|---|---|
| opencode | Built-in `subagent` tool, child session, background, report returns on idle [SOURCE] | Only the prompt text, prefixed "You are a subagent spawned by another session." Parent history not copied [SOURCE]. Own system prompt/instructions load as a normal session [INFERENCE] |
| omp | Built-in `task`, optional git-worktree isolation, structured output, worker pools [DOCS/SOURCE] | Isolated child settings; scoped tools/MCP/skills/memory; context-file default for children UNKNOWN |
| Pi | **Deliberately none**; example extension [DOCS] | Separate process, isolated window per README |
| CodeWhale | Built-in sub-agents plus "Fleet" multi-agent [DOCS] | UNKNOWN |
| Goose | Built-in subagents, "independent instances", can be autonomously created in autonomous permission mode [DOCS] | UNKNOWN |
| Cline | Subagent orchestration as SDK plugin example; CLI "sub-agents/agent teams" [DOCS/SECONDARY] | UNKNOWN |

### N4. Enforcement outside the model, sandboxing, trust of project code (R3, R9)

| Harness | Permission layer | OS-level sandbox | Project-supplied code/config trust |
|---|---|---|---|
| opencode | Ordered allow/deny/ask rules; `policies` layer where broader config beats project config; two built-in policy plugins cannot be disabled by a repo [DOCS] | None found in core source [SOURCE grep]; remote workspace/machine drivers exist, isolation UNKNOWN | Project `.opencode/plugins` auto-load; no trust gate found in docs read [DOCS] |
| omp | Tiers, modes (default **yolo**), per-tool policy, bash patterns, `restrictedFolders` [DOCS] | None; docs: "approval is not a sandbox"; embeds inside external sandbox via write/delete fallback hooks [DOCS] | `isProjectTrusted()` always true; project extensions auto-load; no `project_trust` in source [DOCS/SOURCE grep] |
| Pi | **None by design**; "does not ask for approval before every tool call" [DOCS `security.md`] | None built in; documents container/VM/Gondolin patterns [DOCS] | **Project trust gate**: `.pi/` settings, MCP, extensions, skills, system-prompt files load only after trust (`ask` default, saved in `~/.pi/agent/trust.json`, `project_trust` event). Context files (AGENTS.md, CLAUDE.md) load regardless [DOCS] |
| CodeWhale | Explicit 9-layer order: posture, mode admission, hooks, tool approval baseline, typed rules, auto-review, "repository law" (protected paths, can only tighten), human approval, sandbox [DOCS `AUTHORIZATION_ORDER.md`]; project overlay may tighten but not loosen posture/sandbox [DOCS] | **Yes**: crate `sandbox` with bubblewrap, seatbelt (macOS), Windows, OpenSandbox backends; sandboxed PTY needs bwrap [SOURCE listing/DOCS]. On Linux without bwrap and on Windows "no enforcing wrapper" for some paths [DOCS TOOL_SURFACE.md:170]. Enforcement strength not tested | Overlay can only tighten [DOCS]; plugin trust model UNKNOWN |
| Goose | Per-tool permission levels, modes (including autonomous), prompt-injection detection/"adversary mode" docs [DOCS] | None for tool execution found in source grep (Flatpak handling only) [SOURCE] | Project plugins/hooks load with a warning only [DOCS] |
| Cline | Approval prompts, auto-approve settings; CLI one-shot defaults to yolo [SECONDARY] | None found [DOCS grep] | UNKNOWN |

Shared limit [DOCS in every case that states it]: command-text matching on shell is not a sandbox; protected-path rules on file tools do not cover shell redirects. CodeWhale's "repository law" is explicitly limited to its file-write tools and does not apply to shell or MCP [DOCS table].

### N5. Context injection by scope and context management (R1, R7-adjacent)

| Harness | Scope-based injection | Context management features |
|---|---|---|
| opencode | AGENTS.md (global/ancestors/nested on read), `instructions` config, keyed per-session instruction entries, `context` hook [SOURCE/DOCS] | Compaction hook, fork, session API; Code Mode keeps intermediate values out of context [DOCS] |
| omp | Context files, `rule://` rules with globs/scope/agents, TTSR regex-triggered rules, `context` event, `additionalContext` after tool calls, `before_agent_start` prompt replacement [DOCS] | Compaction, handoff pipeline, branch/rewind; agent-callable `checkpoint`, `rewind`, `new_context`, `context_notes` tools exist in the registry (enabled by default: UNKNOWN) [SOURCE]. Optional memory backends (off by default) [DOCS/SOURCE] |
| Pi | AGENTS.md/CLAUDE.md, system prompt sections, extensions can add `sections` and rewrite prompt via `before_agent_start`; prompt diffing of sections (`diffSystemPromptSections`) [SOURCE] | Compaction doc; tree sessions; `pi-durable` package ("durable conversation, task and document runtime") UNREAD |
| CodeWhale | Project instructions with trust, compaction crate, memory crate [DOCS/listing] | UNKNOWN in detail |
| Goose | `.goosehints`, persistent instructions, skills, prompt templates, context-management crate [DOCS/listing] | Context limit handling, subagent offload [DOCS] |
| Cline | Rules, skills, `.clineignore` [DOCS] | UNKNOWN in detail |

### N6. Instrumentation and provenance (R5)

| Harness | What exists |
|---|---|
| opencode | Typed durable event stream in SQLite (tool called/success/failed, shell started/ended, usage recorded, instructions updated, permissions, compaction, agent/model selected) [SOURCE `schema/session-event.ts`] |
| omp | Append-only JSONL session tree with usage and approval entries; OTLP export forwarded to sub-agents; file-change journal for edit-tool writes [DOCS/SOURCE] |
| Pi | JSONL tree sessions (`session-format.md`); `pi-telemetry` package [listing; depth UNREAD] |
| CodeWhale | `telemetry`, `approval_log`, README claims "verifiable receipts" [SOURCE listing/README; mechanism UNREAD] |
| Goose | `otel` module and `tracing` in core source tree [SOURCE listing]; hook events including `PreToolUseResult` observation event with `decision`, `blocked_by`, `reason` [DOCS] |
| Cline | OpenTelemetry events doc under enterprise monitoring [DOCS path]; SDK `onEvent` hook [DOCS] |

### N7. Model routing (concern 06)

opencode: per-agent model, sub-agent model override, `experimental.model.resolve` hook. omp: model roles, fallback chains, `before_subagent_spawn` can reroute, `before_provider_request` payload rewrite. Pi: provider/model registry, `virtual-models.md` and custom-provider docs exist (UNREAD). CodeWhale, Goose (`multi-model` guide dir), Cline (provider config docs): present, UNREAD. No candidate was assessed for cost-aware automatic routing.

### N8. Governance, maturity and API stability (R10)

| Harness | Facts |
|---|---|
| opencode | V1 to V2 plugin API break; `@opencode/plugin` 2.5.1 on npm; npm `opencode-ai` `latest` tag was 1.19.6 (modified 2026-11-17) [npm registry query]; how 2.x ships: UNKNOWN |
| omp | 19.x, commits daily; "Stencil Labs, Inc." copyright; legacy hooks API retained, extensions preferred; no stability policy found [DOCS] |
| Pi | 1.9.1 (1.0 announced Oct 2026 per roundup [SECONDARY]); repo README says new issues/PRs from new contributors are auto-closed by default [SOURCE README] |
| CodeWhale | 0.x, many releases; renamed from a DeepSeek-oriented project (LICENSE text) [SOURCE]; the clone showed a single "CodeWhale Bot" commit author in the shallow history (not meaningful at depth 1) |
| Goose | 1.6x per roundup [SECONDARY]; foundation-governed (GOVERNANCE.md, MAINTAINERS.md in repo) [SOURCE listing] |
| Cline | CLI 4.x; SDK packages 0.2.2 [SOURCE package.json] |

## What the matrix does and does not show

- Every candidate can block a tool call before execution in some form. The differences that matter for an enforcement design are (a) fail-open versus fail-closed on hook failure, (b) whether the block reaches sub-agents, (c) whether the hook runs in-process (TypeScript) or as a shell command, and (d) whether project-supplied code is gated by trust.
- Only CodeWhale has an OS sandbox among those read. For the others, enforcement against an agent's *process* must come from outside the harness (container/VM), as Pi's own security doc says.
- Pi is the only candidate that ships a project-trust gate for project-level extensions; omp, whose extension model derives from Pi's, explicitly does not.
- Sub-agent context leakage was verified from source only for opencode; for all others it remains an open item (see 04).
