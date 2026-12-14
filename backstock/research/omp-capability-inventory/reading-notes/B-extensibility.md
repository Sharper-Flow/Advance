# B-extensibility notes (omp 19.5.1, commit 2bd588df)

## Coverage

All under /tmp/omp/repo/docs/:

| File | Status |
|---|---|
| extensions.md | READ-FULL (all 1741 lines) |
| extension-loading.md | READ-FULL |
| hooks.md | READ-FULL |
| custom-tools.md | READ-FULL |
| marketplace.md | READ-FULL |
| plugin-manager-installer-plumbing.md | READ-FULL |
| user-facing-packages.md | READ-FULL |
| skills.md | READ-FULL |
| slash-command-internals.md | READ-FULL |
| magic-keywords.md | READ-FULL |
| agent-hub.md | READ-FULL |
| collab.md | READ-FULL |
| sdk.md | READ-FULL |
| rpc.md | READ-FULL (all 1923 lines) |
| stream.md | READ-FULL |
| omptype-guide.md | READ-FULL |
| system-prompt-customization.md | READ-FULL |

Terminal-launch provider detail in extensions.md ("Launching terminal commands": tmux/Zellij/Herdr/CMUX/Orca quoting/version rules) was read fully but summarized coarsely below.

## Capabilities

Abbreviations: ext = extensions.md; load = extension-loading.md; RPC = rpc.md.

### Hooks & extension events

| Area | Capability | What the docs STATE | Source | Inference | Context/token cost |
|---|---|---|---|---|---|
| Hooks & extension events | Extension module model | TS/JS module, default export factory `(pi: ExtensionAPI)`, may be async. One module can register event handlers, tools, slash commands, shortcuts, flags, renderers, providers, and use message-injection APIs. Factories import concurrently and run sequentially in path order. | ext "What an extension is", "Runtime model" | | |
| Hooks & extension events | Load-phase restriction | Action methods (`sendMessage` etc.) throw `ExtensionRuntimeNotInitializedError` during load. `pi.exec()` works during load. Provider registration is queued until session setup. `getActiveTools/setActiveTools` throw in factory, work from `session_start`. | ext "Runtime model", "1) Registration" | | |
| Hooks & extension events | Not sandboxed | "Extensions run in-process with no isolation." They share one EventBus and ExtensionRuntime. A raw timer callback that throws is an uncaughtException and "the whole session is torn down". | ext "Background work"; load "Runtime isolation model" | | |
| Hooks & extension events | Load-time host guard | Import and factory run under `withHostGuard()`: `process.exit` throws `ExtensionExitError`, stdin listeners/raw mode restored. Protects startup only, not runtime code. Per-path import/factory errors are captured and do not stop other modules. | load "Failure handling" | | |
| Hooks & extension events | Handler timeouts | Most handlers: 30 s budget. `session_shutdown`: concurrent, 2 s. `tool_call`: `extensionHandlers.toolCallTimeoutMs` (default 30,000 ms), paused during extension UI waits, fail-closed on error or timeout. Time in host dialogs does not count for pre-event gates. Timeout "cannot undo arbitrary extension side effects." | ext "Constraints and pitfalls", "Session lifecycle"; load "After loading" | | |
| Hooks & extension events | Error channel | Handler exceptions are caught and emitted as extension errors (RPC frame `extension_error {extensionPath, event, error}`). | load "After loading"; RPC "Event Stream Schema" | | |
| Hooks & extension events | Session lifecycle events | `session_start`, `session_before_switch`/`session_switch`, `session_clear`, `session_before_branch`/`session_branch`, `session_before_compact`/`session.compacting`/`session_compact`, `session_before_tree`/`session_tree`, `session_before_shutdown`/`session_shutdown`. | ext "Session lifecycle" | | |
| Hooks & extension events | Cancelable pre-events | `session_before_switch` -> `{cancel}`; `session_before_branch` -> `{cancel, skipConversationRestore}`; `session_before_compact` -> `{cancel, compaction: CompactionResult}`; `session_before_tree` -> `{cancel, summary}`; `session_before_shutdown` -> `{cancel}`. | ext "Session lifecycle" | | |
| Hooks & extension events | `session.compacting` | Gets `{sessionId, messages}`; may return `{context?: string[], prompt?, preserveData?}` to customize summary context, summarizer prompt, stored data. Skipped if `session_before_compact` already supplied a result. | ext "Session lifecycle" | Allows a custom compaction strategy from code. | Controls summary content |
| Hooks & extension events | Prompt/turn events | `input`, `before_agent_start`, `before_provider_request`, `after_provider_response`, `context`, `agent_start`/`agent_end`, `session_stop`, `cache_warming_decision`, `turn_start`/`turn_end`, `assistant_message`, `message_start`/`message_update`/`message_end`. | ext "Prompt and turn lifecycle" | | |
| Hooks & extension events | `before_provider_request` | Receives `{payload}`; return the replacement payload itself. Handlers chain. Transports must invoke `onPayload`; `devin-agent` does not. | ext "Prompt and turn lifecycle" | Raw wire-level rewrite. | Can rewrite tokens sent |
| Hooks & extension events | `after_provider_response` | Notification before body consumption: `{status, headers, requestId?, metadata?}`; `ctx.model` = model used. | same | | |
| Hooks & extension events | `context` | Gets messages, may return `{messages}`; chains; does not rewrite persisted history. | same; hooks "What hooks can mutate" | Per-request context pruning/injection from code. | Directly controls context size |
| Hooks & extension events | `assistant_message` | Awaited once per finalized assistant message before persistence/tool dispatch; return `{content}` to replace text only (block count/order/non-text fixed). Already-streamed text is not retracted. Edited text loses its signature. | same | | |
| Hooks & extension events | `session_stop` | Main-session stop hook, awaited before settle. `{continue: true, additionalContext}` capped at 8 continuations; `{decision:"block", reason}` keeps blocking until allowed or operator interrupts. Never fires for task/subagent sessions. Defers until background jobs idle. | same | Equivalent of a Stop hook that can force continuation. | Each continuation is another turn |
| Hooks & extension events | `cache_warming_decision` | Exposes warmer economics (`method`, `warmCost`, `missCost`, `compactCost`, `spentCost`, `continuationProbability`, `action`); return `{action: warm/compact/stop}`; last wins; handlers slower than 2 s ignored. | same | | Prompt-cache cost control |
| Hooks & extension events | `before_agent_start` | Fires on dequeue of user work (`reason: "prompt"`) or revive (`reason: "revive"`, result discarded). Can override system prompt (complete replacement, chained) and return custom messages. Up to 3 attempts if base changes; handlers must tolerate re-entry. | same | Per-turn system prompt override from code. | Affects system prompt / cache |
| Hooks & extension events | `input` | Runs once at submission ingress (TUI Enter, RPC prompt/steer/follow_up/abort_and_prompt) before command/skill/template expansion. Can replace text/images, `handled: true` stops dispatch. Not fired for programmatic sendUserMessage, print, ACP, or focused-subagent input. | ext "External input interception" | | |
| Hooks & extension events | `agent_end` | Notification; `messages` = full active context, not a delta; `willContinue: true` while run goes on. | ext "Prompt and turn lifecycle"; sdk "Event subscription model" | | |
| Hooks & extension events | Tool events | `tool_call` (pre, may block, revise `input`, add `additionalContext`), `tool_result` (post, patch content/details/isError, add context), `tool_execution_start/update/end` (observability), `tool_approval_requested/resolved`. Both carry `toolCallId`; nested eval calls carry `parentToolCallId`. | ext "Tool lifecycle" | | |
| Hooks & extension events | Tool approval relay | `tool_approval_requested` carries rendered prompt + safetyChecks; answer with `ctx.resolveToolApproval(approvalId, "once"/"session"/"deny"/{grant, always})`. First answer wins vs host dialog. `answerable: false` for no-UI hosts, provider safety checks, `tools.restrictedFolders`. | ext "Answering tool approvals" | | |
| Hooks & extension events | Plan review events | `plan_review_requested` (choices `execute, compact, keep, refine, save`, tiers), `plan_review_resolved` (`by: local/extension`). Answer via `ctx.resolvePlanReview`. | ext "Plan review lifecycle" | | |
| Hooks & extension events | Mode/view events | `mode_changed {previous, state}`; `agent_view_changed {agentId, previousAgentId, sessionId}` (TUI only). | ext "Mode lifecycle", "Agent view lifecycle" | | |
| Hooks & extension events | Subagent spawn gate | `before_subagent_spawn` fires in parent once per child (`task`, eval `agent()`, workpool). Sees `agent`, `invocationKind`, `modelRole`, `patterns`, `spawnKey`, `parentToolCallId`, `itemIndex`. Return `{model, block, reason, note}`; last `model` wins. | ext "Subagent lifecycle" | Code-level model router / spawn policy. | |
| Hooks & extension events | Reliability events | `auto_compaction_start/end`, `auto_retry_start/end`, `retry_fallback_applied {from,to,role,reason}`, `retry_fallback_succeeded`, `ttsr_triggered`, `todo_reminder`, `goal_updated`, `credential_disabled`. | ext "Reliability/runtime signals" | | |
| Hooks & extension events | Misc events | `link_activate {url, scheme}` (no handler timeout, url untrusted); `mcp_notification {server, method, params}` (after manager handling; buffered cap 100 before first listener); `user_bash`/`user_python` (override with `{result}`); `resources_discover` (typed and implemented but "no AgentSession callsites"). | ext "Link activation", "MCP notifications", "User command interception", "resources_discover" | | |
| Hooks & extension events | Legacy hooks | `HookAPI` subsystem retained; `.omp/hooks/pre|post/*.ts` discovered and loaded via the extension runner (get `ExtensionAPI`). `--hook` = `--extension`. Factory directly in `hooks/` is not discovered. Legacy `HookToolWrapper` semantics differ (no tool_call timeout; isError patch not applied). | hooks "Current status in runtime", "Native discovery location" | | |
| Hooks & extension events | Hook conflict rules | `tool_call`: input last-wins, first block short-circuits, contexts all kept (dedup). `tool_result`: per-field merge. `context`: chained. `before_agent_start` (legacy): first message kept. `session_before_*`: cancel short-circuits. | hooks "Ordering and conflict behavior" | | |
| Hooks & extension events | Not covered by tool events | Eval prelude host-bridge calls (`browser.open`, `tab.run`, `computer.run`, etc.) are not AgentTool calls and emit no `tool_call`/`tool_result`. `input` replacement not applied to provider-native `computer` calls. | hooks "Tool events" | Gap for a policy gate. | |
| Hooks & extension events | Custom tool `onSession` | Tool-level lifecycle callback: `start, switch, branch, tree, shutdown, auto_compaction_*, auto_retry_*, ttsr_triggered, todo_reminder`; errors logged as warnings. | custom-tools "Session/state handling" | | |

### Plugins, skills, commands, marketplace

| Area | Capability | What the docs STATE | Source | Inference | Cost |
|---|---|---|---|---|---|
| Plugins, skills, commands, marketplace | Extension discovery roots | Native: `<cwd>/.omp/extensions` (cwd only, no ancestor walk), `~/.omp/agent/extensions`, `settings.json#extensions`; hook factories in `hooks/pre|post`; installed plugin `omp.extensions`/`pi.extensions`; explicit `-e/--extension`, `--hook`, `extensions:` setting. Order: native, hooks, plugins, explicit; dedupe by absolute path (not realpath), first wins. Auto-scan `.ts`/`.js`; explicit also `.mjs`/`.cjs`. | load "Inputs", "Load order" | | |
| Plugins, skills, commands, marketplace | Discovery controls | `--no-extensions` / SDK `disableExtensionDiscovery` (explicit-only); `--trusted-extension <abs-file>` exact allowlist, load failure aborts startup; `disabledExtensions: [extension-module:<name>]`, `enabledExtensions` re-enable; `/extensions` UI. Not a sandbox. | load "Enable/disable controls" | | |
| Plugins, skills, commands, marketplace | Live source changes | Changing `extensions`/disabled lists or cwd (`/move`) suspends/resumes sources live; modules never unloaded or re-evaluated; suspension does not stop extension timers. | load "Live source changes" | | |
| Plugins, skills, commands, marketplace | `disabledExtensions` cross-capability | Same list disables `context-file:<level>:<basename>`, `skill:<name>`, `slash-command:<name>`, etc. | load "Disable specific items"; skills; slash-command-internals | | Can prune context files |
| Plugins, skills, commands, marketplace | Legacy pi compat | Loader rewrites `@mariozechner/*`, `@earendil-works/*`, `@sinclair/typebox` to host copies; legacy shims. `@oh-my-pi/pi-tui` (old) imports fail to load. | load "Module import"; ext "Migrating from pi-tui" | | |
| Plugins, skills, commands, marketplace | Custom tools | Module factory `(CustomToolAPI) => CustomTool | CustomTool[]`. Discovered from `~/.omp/agent/tools`, `.omp/tools`, plugin manifests, explicit paths; SDK `customTools`. Wrapped as extension tools, pass through `tool_call/tool_result`. API: `cwd, exec, ui (no-op in normal SDK bootstrap), hasUI, logger, zod/arktype/typebox, pi, pushPendingAction`. `execute(toolCallId, params, onUpdate, ctx, signal)`. | custom-tools (all) | | |
| Plugins, skills, commands, marketplace | Tool mounting as bash commands | With `tools.commands` on and `bash` active, discoverable tools are mounted as bash commands (`<tool> --help`, flags, `-j '<json>'`), listed by one-line summary. Essential names stay top-level: `read, write, bash, edit, glob, find, eval, task, wait, learn, manage_skill, context_notes, new_context`. | custom-tools "How tools are exposed"; RPC "get_state payload" | | Explicitly a context saver: tool schemas not advertised top-level |
| Plugins, skills, commands, marketplace | Slash command discovery | Providers: native (100: `.omp/commands/*.md`, `~/.omp/agent/commands`), omp-plugins (90), claude (80, project `.claude/commands/**` recursive, `commands.enableClaudeProject` default true), claude-plugins (70, `<plugin>:<cmd>`), agents (70, `.agent(s)/commands`, WSL Windows home), opencode (55). First wins. Bundled fallback `/init`. No file watcher. | slash-command-internals §1-4 | | |
| Plugins, skills, commands, marketplace | Slash command pipeline | Order: built-ins, then extension commands, TS custom/MCP prompt commands, file commands (`$1`, `$@[s:l]`, `$ARGUMENTS`), prompt templates. Unknown `/x` falls through to LLM. `side: true` frontmatter runs as `/btw` side question (TUI only). Extension commands run immediately even while streaming. | slash-command-internals §5-8 | | |
| Plugins, skills, commands, marketplace | Skills | `SKILL.md` one level under `skills/`. Metadata (name+description) in system prompt when a tool has `readsSkillUris` (fallback: `read` present); body read on demand via `skill://`. Frontmatter: `name, description, globs, alwaysApply, hide, disableModelInvocation, enabled`. `globs`/`alwaysApply` are metadata only. `/skill:<name>` (needs `skills.enableSkillCommands`). | skills | | Only name+description in prompt; body on demand |
| Plugins, skills, commands, marketplace | Skill providers | native 100, skillshare 95 (`skills.lock.json`), omp-plugins 90, claude 80, agent-plugins 75, claude-plugins/agents/codex 70, opencode 55, omp-managed 5 (auto-learn, `~/.omp/agent/managed-skills`). Claude/Codex/OpenCode project-only. Collisions namespaced `<ns>/<name>`, `~2` suffix. Filters: `ignoredSkills`, `includeSkills`, `skills.manualSkills`, source toggles. | skills "Built-in skill providers" | | |
| Plugins, skills, commands, marketplace | Skill rediscovery | Unknown `skill://` name triggers main-session rediscovery (max once per 2 s); subagent inherited list gains none. MCP-advertised `skill://` resources served when no local skill owns the name. | skills "`skill://` URL behavior" | | |
| Plugins, skills, commands, marketplace | Subagent skills | Task subagents get session skills filtered by agent definition `skills` allowlist; `autoloadSkills` frontmatter injects hidden messages. | skills "System prompt exposure"; slash-command-internals §15 | | autoload adds body to context |
| Plugins, skills, commands, marketplace | Plugin manager (npm/git/link) | `omp plugin install/uninstall/list/link/doctor/features/config/enable/disable/upgrade`. Uses embedded Bun (`BUN_BE_BUN=1`); git sources need `git` on PATH. Feature syntax `pkg[a,b]`, `[*]`, `[]`. Install validates extension entries (import + init) and rolls back on failure. State in `~/.omp/plugins/{package.json,node_modules,omp-plugins.lock.json}`; project `.omp/plugins/`; `plugin-overrides.json`. No cross-process locking. Plugin code trusted, no sandbox. | plugin-manager-installer-plumbing | | |
| Plugins, skills, commands, marketplace | Plugin capability scan | `omp-plugins` provider scans enabled plugin roots for `skills/`, `hooks/pre|post/`, `tools/`, `commands/`, `rules/`, `prompts/`, `.mcp.json`/`mcp.json`, `agents/`. | plugin-manager "Current runtime wiring" | | |
| Plugins, skills, commands, marketplace | Marketplace | Claude Code plugin registry compatible (`.omp-plugin/marketplace.json` preferred, `.claude-plugin/marketplace.json` fallback). Sources: GitHub shorthand, git URL, SSH, local, direct JSON URL. Plugin sources: relative, bare name, url, github, git-subdir; npm parsed but rejected. Scopes user/project. `/marketplace …`, `omp plugin marketplace …`, `--dry-run`. `marketplace.autoUpdate` off/notify(default, debug log only)/auto. Lockfile 0600. `/reload-plugins` refreshes agents/skills/commands/MCP; tools/hooks/extensions need restart. | marketplace | | |
| Plugins, skills, commands, marketplace | Agent Plugins 1.0.0 | Root `plugin.json` packages use `agent-plugins` provider for skills and `mcp.json`; strict Agent Skills validation. | marketplace "Concepts"; skills | | |
| Plugins, skills, commands, marketplace | Magic keywords | `ultrathink`, `chillax`, `orchestrate` (needs `task`), `workflowz` (needs `eval`+`task`; eval `agent()`, `completion()`, `wait()`, `workpool()`), `jevify` (eval `judge()`). Hidden user-attributed notices, per-turn. Exact lowercase standalone word; ignored in code. `magicKeywords.enabled` + per-key, default true. | magic-keywords | | Adds hidden notice text per turn |
| Plugins, skills, commands, marketplace | `/review` | Builds prompt, main agent calls `task` with `agent: "reviewer"`; fan-out 1 to 16 reviewers by diff size; reviewer replaceable by any agent `name: reviewer`; output schema applies only with `task.structured`. | slash-command-internals §15 | | Diff >50,000 chars/20 files not inlined |
| Plugins, skills, commands, marketplace | `/annotate`, `/plan-review`, `/context`, `/btw`, `/pause` | Documented built-ins. `/context` viewer does not run hooks; estimates differ from provider request. `/pause` holds agents at safe boundaries. | slash-command-internals §10-14 | | `/context` = per-category token estimate |

### Agent loop & orchestration code

| Area | Capability | What the docs STATE | Source | Inference | Cost |
|---|---|---|---|---|---|
| Agent loop & orchestration code | Message injection | `pi.sendMessage(msg, {deliverAs: steer/followUp/nextTurn/aside, triggerTurn})`; `pi.sendUserMessage(content, {deliverAs, attribution: user/agent})` (no command/template expansion); `excludeFromContext: true` rows drawn/saved but never sent to model. `pi.appendEntry(customType, data)` for non-LLM state. | ext "Message delivery semantics", "Session and state patterns" | Programmatic driving of turns. | `excludeFromContext` zero model cost |
| Agent loop & orchestration code | Active tool control | `pi.getActiveTools/getAllTools/setActiveTools` from `session_start` on, in every session incl. subagents (check `ctx.agent.kind === "sub"`). | ext "1) Registration" | Per-agent tool shaping from code. | Fewer tools = smaller prompt |
| Agent loop & orchestration code | Model/thinking/tier control | `pi.setModel`, `get/setThinkingLevel`, `getServiceTiers/setServiceTier(family, tier)`; `ctx.models.list/current/resolve/family`. | ext "1) Registration", "Model selection" | | |
| Agent loop & orchestration code | Session control (commands) | `ExtensionCommandContext`: `waitForIdle, newSession, switchSession, branch, navigateTree, reload`. Only in command handlers. | ext "3) Command context" | | |
| Agent loop & orchestration code | Handler ctx actions | `compact(opts)` (modes soft/remote/snapcompact), `isIdle, hasPendingMessages, abort, shutdown`, `getContextUsage`, `getContextBreakdown` (systemPrompt, systemTools, systemContext, instructionFiles, skills, messages), `getSystemPrompt`, `skills`, `hideSkill/unhideSkill`, `getAsyncJobSnapshot/cancelAsyncJob`, `memory`, `annotations`. | ext "2) Handler context" | | Breakdown API for budget logic |
| Agent loop & orchestration code | Mode control | `ctx.sessionModes.getState()/set()` for plan, vibe, goal (objective, tokenBudget), loop (prompt, limit, condition). TUI only; `undefined` in print/JSON/RPC/ACP/subagents. Disable with `extensionHandlers.modeControl: false`. No transition submits a prompt. | ext "2) Handler context" | Loop/goal driving from code is TUI-only. | |
| Agent loop & orchestration code | Ephemeral side turns | `ctx.runEphemeralTurn({promptText, tools:false, maxTokens, maxContextBytes, onTextDelta, signal, history, conversationKey, dedupeReply})`: /btw pipeline, not appended to history, can run during main turn. Tool calls discarded. Nested call blocked only inside context/provider hooks of a side turn. | ext "Ephemeral side turns" | Code-callable one-shot LLM query over current context. | Sends full conversation snapshot; caps available |
| Agent loop & orchestration code | Agent-visible jobs | `ctx.startAsyncJob(label, run, {intent})` returns job id; visible to `wait`, `proc://`; result delivered to agent; spill over `tools.artifactSpillThreshold` (50 KB); limited by `async.maxJobs`; not persisted. | ext "Agent-visible jobs" | | Large results spilled |
| Agent loop & orchestration code | External agents as subagents | `ctx.startAgent(spec, run)` registers an agent driven elsewhere (remote host, queue, other harness) as a subagent: listed in roster, Hub, RPC; transcript from `append`; `onMessage`, `onFollowUp` for multi-turn; `close()`. | ext "Agents that run elsewhere" | Direct hook for bridging another harness into omp's agent tree. | |
| Agent loop & orchestration code | Managed timers | `ctx.setInterval/setTimeout/clearTimer`: isolated, unref'd, cleared on `session_shutdown`. | ext "Background work" | | |
| Agent loop & orchestration code | Todo backend | `pi.registerTodoBackend({id, replace, apply?})`; mirrors whole list; `apply` can refuse a `todo` call (~10 s). Main session only. `todo.backend` setting. | ext "Todo backends" | | |
| Agent loop & orchestration code | Shared event bus | `pi.events` shared EventBus. | ext "1) Registration" | Payload contract not documented here. | |
| Agent loop & orchestration code | Run lifecycle (SDK) | `agent_end` fires once per run; `agent_pause {messages, yielded, awaiting}` when loop stops but run continues; `session.isRunActive`, `wakeSources`, `waitForRunEnd()`. | sdk "Event subscription model" | | |
| Agent loop & orchestration code | Idle maintenance | `session.enableIdleMaintenance({isBlocked, scheduledTurn, onRecap})` opt-in (TUI does; SDK/RPC/print do not): idle recap, idle compaction. | sdk "Idle maintenance" | | Recap/idle compaction are model calls |

### Subagents & parallelism

| Area | Capability | What the docs STATE | Source | Inference | Cost |
|---|---|---|---|---|---|
| Subagents & parallelism | Extension rebinding in children | Factories rebound to every subagent session (task, eval `agent()`, `/tan` clones, revived); module globals shared. Restricted children keep parent hooks/providers, cannot widen tool set unless `allowRestrictedExtensionTools`. Worker-thread subagents re-import file-path extensions only; inline factories dropped with warning. Isolated (worktree) subagents bind no parent extensions. | ext "Runtime model"; load "Restricted children and revival"; sdk "Extensions" | | |
| Subagents & parallelism | `ctx.agent` identity | `{kind: main|sub, id, name, depth, parentId}` on every context incl. tool_call; advisor calls appear as `kind:"sub", name:"advisor"`. `depth` counts task nesting only. | ext "2) Handler context" | | |
| Subagents & parallelism | Agent Hub | TUI roster (`Alt+A`, `Ctrl+S`, double-left): status running/idle/parked/aborted, model, cost, tokens, tools; inspector; activity log; focus to steer; `r` revive, `x` kill. Persisted subagents rediscovered from artifacts. Advisors read-only. | agent-hub | | |
| Subagents & parallelism | Agent URIs | `agent://<id>` (output or status), `write agent://<id>` (steer/revive), `agent://all` broadcast (main only), `history://<id>`, `proc://`. `/jobs`, `/jobs kill`. | agent-hub "Related surfaces" | | |
| Subagents & parallelism | Pinned subagent list | `display.pinnedAgents` collapsed(default)/full/off; `display.subagentLivePreview` default off; `tui.mouse` default off. | agent-hub "Pinned jump list" | | |
| Subagents & parallelism | Agent definitions | `name`, `tools`, `spawns` (`*`, list), `model`, `autoloadSkills`, `output` schema, `structured`. Override order project `.omp/agents`, user, extension packages, claude plugins, bundled. `task.agentModelOverrides`. | slash-command-internals §15 | Full schema in task-agent-discovery.md (not in slice). | |

### SDK, RPC, headless, ACP

| Area | Capability | What the docs STATE | Source | Inference | Cost |
|---|---|---|---|---|---|
| SDK, RPC, headless, ACP | SDK `createAgentSession` | Bun 1.4.4+. "Provide to override, omit to discover." Returns `{session, extensionsResult, setToolUIContext, mcpManager, modelFallbackMessage, lspServers, startBackgroundModelDiscovery, eventBus, subagentEventBus}`. Exports SessionManager, Settings (`Settings.isolated`), AuthStorage, ModelRegistry, AgentRegistry, discovery helpers, `createTools`, `BUILTIN_TOOLS`, `buildSystemPrompt`. | sdk | | |
| SDK, RPC, headless, ACP | SDK session API | `prompt(text, {streamingBehavior})`, `sendUserMessage`, `steer`, `followUp`, `sendCustomMessage`, `abort`, `subscribe`, `getActiveToolNames`, `setActiveToolsByName`, `refreshMCPTools`, `dispose`/`beginDispose`. Private `AgentRegistry` per concurrent top-level session. | sdk | | |
| SDK, RPC, headless, ACP | SDK tool restriction | `toolNames` not an allowlist alone; `restrictToolNames: true` makes it one and disables ambient MCP/extensions/custom commands/LSP. `allowRestrictedExtensionTools`, `allowRestrictedCustomTools`, `requireYieldTool`. | sdk "Built-ins and filtering" | | |
| SDK, RPC, headless, ACP | SDK orchestrator options | `outputSchema`, `outputSchemaMode`, `requireYieldTool`, `taskDepth`, `parentTaskPrefix`, `bindProcessState:false`, `providerSessionId`, `providerPromptCacheKey`, `telemetry: {}` (OpenTelemetry spans), `interactivePrompts`, `additionalDirectories`. | sdk "Subagent-oriented options", "Host integration options" | | |
| SDK, RPC, headless, ACP | SDK events | `auto/manual_compaction_*`, `auto_retry_*`, `retry_fallback_*`, `model_changed`, `thinking_level_changed`, `ttsr_triggered`, `todo_reminder/auto_clear`, `irc_message`, `notice`, `goal_updated`, `queue_update`, `cache_warming_*`, `config_warnings_changed`, `advisor_*`. | sdk "Event subscription model" | | |
| SDK, RPC, headless, ACP | RPC transport | `omp --mode rpc` / `rpc-ui`; custom JSONL over stdio (not JSON-RPC 2.0). `ready` frame; v1 1 MiB frames; v2 `negotiate_protocol` enables `rpc_chunk` up to 64 MiB. Backpressure spool up to 128 MiB. `--no-ui` headless extensions. | RPC "Startup", "Transport and Framing" | | |
| SDK, RPC, headless, ACP | RPC commands | prompt, steer, follow_up, remove/promote_queued_message, abort, abort_and_prompt, abort_and_restore_queue, abort_and_deliver_queue, resume, new_session, clear_context, open_session, get_state, set_fast/slow_mode, goal, set_ask_dialog, get_available_commands, get_entries, get_tree, set_todos, set_host_tools, set_host_uri_schemes, set_subagent_subscription, set_event_filter, get_subagents, get_subagent_messages, cancel_subagent, steer_subagent, set_model, cycle_model, get_available_models, get_model_picker, thinking cmds, queue modes, compact, set_auto_compaction, set_cache_warming, set_auto_retry, abort_retry, bash, abort_bash, get_session_stats, get_session_lease, export_html, switch_session, branch, fork, navigate_tree, abort_branch_summary, set_label, get_branch_messages, get_last_assistant_text, set_session_name, handoff, get_messages(_page), login/logout, predict_word(_feedback), btw/btw_cancel/get_btw_history, live_*, dictation_*. | RPC "Command Schema" | | |
| SDK, RPC, headless, ACP | Completion semantics | `prompt` acked on admission; completes once via `agentInvoked:false` or `prompt_result {status completed/aborted/error, sessionSettled}`; `session_settled` when nothing can wake session. `agent_end {isTerminal, yielded, awaitingAsyncWork}`. Error `code: "cost_cap"` when `session.maxCost` hit. | RPC "prompt payload", "Yield vs settled" | | `session.maxCost` cost cap exists |
| SDK, RPC, headless, ACP | Host tools / host URIs | `set_host_tools` registers host-executed tools (`host_tool_call/update/result/cancel`); `set_host_uri_schemes` lets host serve `<scheme>://` reads/writes; built-in schemes reserved. | RPC "Host Tool Sub-Protocol", "Host URI Sub-Protocol" | Cross-language tool injection. | |
| SDK, RPC, headless, ACP | Subagent control over RPC | `set_subagent_subscription off(default)/progress/events`; `get_subagents`; `get_subagent_messages` incremental by byte; `cancel_subagent`; `steer_subagent`. | RPC "Subagent subscriptions" | | |
| SDK, RPC, headless, ACP | Goal over RPC | `goal` command; continuation over RPC only when `goal.continuationModes` contains `"rpc"`. | RPC "goal payload" | | |
| SDK, RPC, headless, ACP | RPC extension UI | `extension_ui_request` methods select/confirm/input/editor/ask/form/cancel + notify/setStatus/setWidget/setTitle/set_editor_text/open_url. `ask` tool sends full HTML `form`. Approval prompts fail closed under `--no-ui`. | RPC "Extension UI Sub-Protocol"; ext "RPC mode" | | |
| SDK, RPC, headless, ACP | Generated clients | `bun run gen:rpc` emits JSON Schema 2020-12 + TS types + Python (`omp-rpc`, `omp_rpc`), Rust (`omp-rpc`), Go (`github.com/can1357/oh-my-pi/sdk/go/omp-rpc`). TS `RpcClient` has `promptAndWait`, `waitForSettled`, `setCustomTools`. | RPC "Client libraries" | | |
| SDK, RPC, headless, ACP | ACP extension UI | ACP bridges dialogs to form elicitations; `ctx.mode` is `"rpc"`; widgets etc inert. | ext "ACP mode" | | |
| SDK, RPC, headless, ACP | Headless/print ctx | No UI: `ctx.hasUI false`, dialogs default (confirm false). | ext "Print/headless/subagent paths"; hooks "UI interactions" | | |

### Context assembly

| Area | Capability | What the docs STATE | Source | Inference | Cost |
|---|---|---|---|---|---|
| Context assembly | Prompt block layout | Static blocks first (block 0 instructions, eval prelude), then one `<project-context>` footer (workstation, context files `<repo-rules>`, dir context, workspace tree/roots, completion reqs, append). Anthropic cache breakpoint before first `<project-context>`/`<memories>` so different cwds share cached prefix. | system-prompt-customization "Block layout" | | Explicit prompt-cache design |
| Context assembly | Override inputs | `--system-prompt-template`, `--system-prompt`, `SYSTEM_TEMPLATE.md`, `SYSTEM.md`, `--append-system-prompt`, `APPEND_SYSTEM.md`, `systemPromptTemplates` (per-model, longest substring match), `PERSONALITY.md`, `TITLE_SYSTEM.md`, `personality` setting (default, friendly, pragmatic, none). Project-first then user; literal beats template. | system-prompt-customization "Inputs and precedence" | | |
| Context assembly | Template engine | Jinja-style subset with `sep`, `??`, `{% slot %}`; filters join, length, default, tojson, plural, wrap, trim, yield_schema, format, indent. Fields: skills, rules, alwaysApplyRules, toolInventory, internalUrls, mountedCommands, toolCommandDocs, toolRefs, subagent, eagerTasks... Each emitted only if referenced. Handlebars rejected (migration script). | system-prompt-customization "Template route" | | Omitting fields shrinks prompt |
| Context assembly | Programmatic full replacement | `CreateAgentSessionOptions.systemPrompt` string/array/callback replaces every generated block. | system-prompt-customization "Full provider-facing replacement" | | |
| Context assembly | Inputs by session type | Main: AGENTS.md, CLAUDE.md, APPEND, MCP tools/instructions, personality. Task subagent: AGENTS.md not inherited, CLAUDE.md inherited, no APPEND, MCP inherited, personality none. Advisor: WATCHDOG.md. | system-prompt-customization "Inputs by session type" | | |
| Context assembly | Passive context injection | `additionalContext` from `tool_call`/`tool_result` or `ctx.addAdditionalContext` delivered after tool results with developer/system priority; dedup. | ext "Adding passive context"; hooks | | Adds tokens per call |

### Other areas

| Area | Capability | What the docs STATE | Source | Inference | Cost |
|---|---|---|---|---|---|
| Models, providers, routing | `registerProvider` | Extensions can add providers (models, `fetchDynamicModels` 15 s timeout, 2 h cache), override built-in `stream`, `generateImage`, `webSearch`, `discoverModels`, KDL `rules`, lend `credentials` (list/fetch/pollMs 60 s), `usage` provider, `oauth`. Command-backed providers: extension-owned `api` + `streamSimple` for CLI/stdio transports (e.g. ride a vendor CLI subscription). Overrides run on main thread for worker subagents. | ext "Provider registration" ... "Command-backed providers" | Can wrap another agent CLI as a model. | |
| Permissions, approval, sandboxing, secrets | Tool `approval` field | `ToolDefinition.approval` default `"exec"`; tier, decision object, or function of args. | ext "Tool authoring details" | | |
| Permissions, approval, sandboxing, secrets | File write/delete fallback | `registerFileWriteFallback` / `registerFileDeleteFallback` on EPERM/EACCES/EROFS for write/edit/apply_patch; symlink-resolved `req.dst`; process-wide registries; register at load only. For sandboxed hosts with privileged write channel. | ext "File write fallback", "File delete fallback" | | |
| Permissions, approval, sandboxing, secrets | No project trust prompt | `isProjectTrusted()` always true: "OMP does not ask for per-directory trust before loading project inputs." | ext "2) Handler context" | Project `.omp/extensions` code runs without prompt. | |
| Permissions, approval, sandboxing, secrets | Native delegation | `ctx.invokeTool` runs the native built-in of the same name from a shadowing tool; not re-gated. | ext "Delegating to a native built-in" | Wrap built-ins with policy. | |
| Configuration & settings | Runtime setting overrides | `lookup(id)` from `@oh-my-pi/pi-coding-agent/config/registry`; `override` (in-memory, outranks project/global), `clearOverride`, `isConfigured`, `provenance`, `get`, `listen`. String-path settings API removed in 18.3. | ext "Runtime setting overrides" | | |
| Configuration & settings | Schema library | `@oh-my-pi/omptype` ArkType-compatible, lazy JIT on third call, `/zod`, `/typebox`, `/ark` facades, `toJsonSchema`, `fromJsonSchema`, Standard Schema V1. Exposed as `pi.zod/arktype/typebox`. | omptype-guide; user-facing-packages | | |
| UI/TUI & UX | Extension UI surface | dialogs (select/confirm/input secret/editor/askDialog), setEditorText, widgets, setStatus, setTitle, setWorkingMessage, custom overlays/fullscreen, addAutocompleteProvider, openTerminal (tmux/Zellij/Herdr/CMUX/Orca), composer hooks (key handlers, decorators, submit transform, shape), renderers (message, thinking, assistant text [opt-in], transcript presenter [opt-in], tool call/result), link schemes, shortcuts (reserved list), flags. setFooter/setHeader no-op. | ext "UI integration points", "Rendering extension points" | | |
| Sessions, resume, branching | Extension state persistence | `appendEntry` custom entries; rebuild from `getBranch()` on start/branch/tree; role names camelCase (`toolResult`). | ext "Session and state patterns" | | |
| Sessions, resume, branching | RPC session ops | fork/branch/navigate_tree/open_session/switch_session/get_entries/get_tree; `get_session_lease`. | RPC "Session" | | |
| Observability, usage & cost | `omp stats` | Local dashboard `127.0.0.1:3847` from session JSONL; `--summary`, `--json`; API endpoints; frustration judge uses `judge` role. | user-facing-packages "packages/stats" | | |
| Observability, usage & cost | Telemetry/usage hooks | SDK `telemetry: {}` OpenTelemetry spans; provider `usage` registration; cache-warming usage `purpose: cache-warm`. | sdk; ext; RPC | | |
| Collaboration & remote | Collab | `/collab`, `/collab view`, `/join`, `omp join`; AES-256-GCM E2E; relay `wss://my.omp.sh` default; full vs view-only link; guests prompt/interrupt/Agent Hub/answer dialogs; host-only commands. `collab.autoStart` off/view/control. Local registry `omp collab list --json`, `omp collab link`; IPC Unix socket or Windows named pipe. Relay not self-hostable (only local dev stand-in). | collab | Local registry is a documented integration point for dashboards. | |
| Collaboration & remote | Stream / record | `omp stream` to `live.omp.sh/<user>` (Stencil account, invite only); redaction; `/record` to `.ompcast`; `omp play`, `omp clip`. | stream | | |
| Collaboration & remote | Live voice | `ctx.startLive` (WebRTC peer), RPC `live_start/connect/stop/mute`; Codex sign-in or `live.endpoint` (OpenAI Realtime API). | ext "Live voice"; RPC "Live Voice" | | |
| Other | Packaged apps | `robomp` (GitHub triage/fix service driving `omp --mode rpc`), `metaharness` (benchmarks, Harbor, terminal-bench), `browser-relay`, `collab-web`, `snapcompact`, `mnemopi`, `typescript-edit-benchmark`. | user-facing-packages | robomp = reference RPC orchestration example. | |

## Special attention

### (a) Hook powers

| Event | Sees | Can change | Block? | Failure / timeout | Subagents / nested |
|---|---|---|---|---|---|
| `input` | text, images, source (`interactive`/`rpc`) | text, images; `handled:true` | yes (handled or empty) | 30 s default budget (stated generic) | Main session only; not focused-subagent input, print, ACP, programmatic sends |
| `before_agent_start` | prompt text of batch, images, reason (`prompt`/`revive`) | system prompt override (full replacement, chained), returned custom messages | no | Re-entry up to 3 attempts; side effects not rolled back | Fires in subagent revive with `reason:"revive"` |
| `context` | messages for request | `{messages}` replacement, chained, not persisted | no | generic | Not stated per subagent; factories rebound so likely yes (inference) |
| `before_provider_request` | raw payload, `ctx.model` | replacement payload, chained | no (not stated) | not stated | Also fires for cache-warm refresh and side turns |
| `after_provider_response` | status, headers, requestId | nothing (notification) | no | | |
| `assistant_message` | finalized assistant message | text of text blocks only | no | invalid replacements/errors reported and skipped | not stated |
| `tool_call` | toolName, input (normalized view; `edit` derived paths), toolCallId, parentToolCallId, ctx.agent | input (revalidated, persisted, seen by approval), additionalContext | yes `{block, reason}` | FAIL-CLOSED on error/timeout; `extensionHandlers.toolCallTimeoutMs` 30,000 ms paused during UI | Fires in all sessions incl. subagents and advisors (`ctx.agent`); nested eval calls carry parentToolCallId; not for eval host-bridge calls |
| `tool_result` | content, details, isError, input | content/details/isError per-field merge; additionalContext | no | errors reported (generic) | same as tool_call |
| `tool_approval_requested` | prompt, safetyChecks, approvalId, signal, answerable | answer via `ctx.resolveToolApproval` | answer can deny | dialog opens after handlers return; `answerable:false` headless | runner-wide incl. advisor loops |
| `before_subagent_spawn` | agent, invocationKind, modelRole, patterns, spawnKey, parentToolCallId, itemIndex | model chain, note | yes `{block, reason}` | spawn cancel releases handler; handler timeout implied | Fires in parent, once per child |
| `session_before_*` | entryId/reason etc | cancel, compaction result, tree summary, skipConversationRestore | yes (cancel) | dialog time not counted; shutdown: errors/timeouts let close proceed | not stated |
| `session.compacting` | sessionId, messages | context, prompt, preserveData | no | | |
| `session_stop` | (stop) | continue + additionalContext (cap 8), block + reason | yes (prevents completion) | | Never in task/subagent sessions |
| `cache_warming_decision` | economics | action | n/a | >2 s or failure: warmer decision stands | task subagents up to `streaming` |
| `session_shutdown` | | nothing | no | concurrent, 2 s | |
| `user_bash`/`user_python` | user `!`/`$` command | `{result}` override | effectively | | |
| `mcp_notification` | server, method, params | nothing; can inject via sendUserMessage | no | throw does not stop other handlers; buffer 100 | |
| `link_activate` | url (untrusted), scheme | | | no handler timeout | delivered to focused subagent's copy |
| Notifications | `agent_start/end`, `turn_*`, `message_*`, `tool_execution_*`, reliability events, `mode_changed`, `agent_view_changed`, `plan_review_*` | nothing (message_end is a detached snapshot) | no | | |

Legacy `HookRunner` path: `emitToolCall` errors propagate and block; no timeout; `HookToolWrapper` does not apply returned `isError`.

### (b) Orchestration extension points (code, not prompts)

- SDK `createAgentSession` in-process with private `AgentRegistry` per concurrent top-level session; `prompt`, `steer`, `followUp`, `sendCustomMessage`, `waitForRunEnd`, `isRunActive`, `wakeSources`, `subscribe`, `subagentEventBus`; orchestrator options `outputSchema`, `requireYieldTool`, `taskDepth`, `parentTaskPrefix`. (sdk)
- RPC JSONL: full session control, `prompt_result`/`session_settled` completion protocol, host tools, host URI schemes, subagent subscription/steer/cancel, `open_session` keyed by host ids, generated Python/Rust/Go/TS clients with `prompt_and_wait`. (rpc)
- Extension APIs: `sendMessage`/`sendUserMessage` (steer/followUp/nextTurn/aside, triggerTurn), `setActiveTools`, `setModel`, `ctx.compact`, `ctx.sessionModes.set` (plan/goal/loop, TUI only), command-context `newSession/switchSession/branch/navigateTree`, `ctx.runEphemeralTurn`, `ctx.startAsyncJob`, `ctx.startAgent` (external agents as subagents with follow-up turns), `before_subagent_spawn` routing/blocking, `session_stop` forced continuation, managed timers, `registerTodoBackend` with `apply` veto. (ext)
- Command-backed providers: wrap a CLI/stdio agent as a model (`streamSimple`). (ext)
- Eval kernel helpers named in magic-keywords: `agent()`, `completion()`, `wait()`, `workpool()`, `judge()` (defined elsewhere, not in slice).
- Collab local registry (`omp collab list --json`, `omp collab link`, NDJSON endpoint) for dashboards/bridges. (collab)
- robomp is a documented example of a service driving `omp --mode rpc` per issue. (user-facing-packages)

### (c) Windows and cross-platform

Stated:
- Extension loader uses filesystem-path specifiers "on Windows without the extended-length prefix". (load "Module import")
- `plugin link` creates "a junction on Windows". (plugin-manager "Link flow")
- Collab registry IPC: Unix socket on macOS/Linux, named pipe on Windows; Windows inherits config-root ACL ("that root must remain private to the user"); POSIX permissions tightened to owner-only. (collab "How it works")
- Stream local socket: Unix socket 0600, named pipe on Windows. (stream)
- Herdr terminal launches "rejected on Windows"; CMUX/Orca require `shellGrammar: "posix"`, quoting "not claimed to work in Nushell, PowerShell, cmd.exe". tmux `execution: "shell"` uses `/bin/sh -c`. (ext "Launching terminal commands")
- Link scheme names >=2 chars so none captures a Windows drive path `C:/`. (ext "Extension link schemes")
- `agents` command provider appends Windows-host home candidates under WSL. (slash-command-internals)
- XDG roots (`omp config init-xdg`) on Linux and macOS only. (marketplace, plugin-manager)
- `file mode 0600` lockfile (marketplace) with no Windows-equivalent stated.

Missing: no statement of overall Windows support level for extensions/plugins/RPC; no statement about path separators in extension manifests, `.omp` locations on Windows, `bun` plugin install on Windows, or shell used by `pi.exec` on Windows.

## Silent or vague

- `pi.events` shared EventBus: event names/payloads not documented in slice.
- Whether `context`, `before_provider_request`, `assistant_message`, `session_before_*` fire inside subagent sessions is not stated per event (only "factories rebound to every subagent session"; `session_stop` explicitly does not).
- Timeout behavior for non-`tool_call` handlers that error: stated as "caught and reported", but fail-open/closed per event is only explicit for `tool_call` (closed) and `session_before_shutdown` (open).
- `before_provider_request` failure behavior and whether a throw aborts the request: not stated.
- `ctx.sessionModes` (goal/loop) unavailable outside TUI; no documented code path to drive loop mode headless (RPC has `goal` only).
- `resources_discover` exists but is never emitted.
- Handler ordering across extensions for most events is "extension order"; precedence between same-event handlers in different extensions for `before_agent_start` override not fully specified beyond chaining.
- Custom tool `ctx` lacks `settings`, `fetch`, `autoApprove` in normal SDK conversion; custom tool factory `ui` is no-op even with TUI.
- No per-extension resource limits (CPU/memory), no sandbox, no signature/verification of marketplace plugins.
- `marketplace.autoUpdate: notify` only logs to debug log.
- No cross-process locking for plugin lockfile.
- Concurrency limits for subagents (`async.maxJobs` default) not given in slice.
- RPC `prompt` streamingBehavior lists only steer/followUp on wire (SDK also has aside).
- Collab relay not self-hostable; production relay source unpublished.
- Exact contents of the bundled `system-prompt.md` not in slice.

## Not reachable

- `resources_discover`: typed and implemented in `ExtensionRunner` but "no `AgentSession` callsites" (ext).
- npm marketplace plugin sources: parsed but rejected ("npm plugin sources are not yet supported").
- `setFooter`/`setHeader`: no-op in interactive controller.
- Collab production relay binary/source: not distributed.
- Referenced docs outside slice (not checked): task-agent-discovery.md, config-usage.md, session.md, models.md, context-files.md, advisor-watchdog.md, mcp-config.md, keybindings.md, mnemosyne-memory-backend.md; package READMEs (`python/robomp/README.md`, `sdk/python/omp-rpc/README.md`, `packages/*/README.md`) referenced but not part of the docs folder.
