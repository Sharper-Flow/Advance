# 03. Hook powers, orchestration from code, and the Windows story

Date 2026-12-12, omp 19.5.1. External evidence only; the three topics Jon flagged ("code as orchestration, and it needs to be dynamic af"; Concord "too often to make things rigidly workflow-done"; charmbracelet/turtle "for cross platform"). Each fact is **[DOCS]** unless marked **[INF]** or **[SILENT]**. Fuller tables with line-level citations: `reading-notes/B-extensibility.md`, `C-context-memory-session.md`, `D1-tools.md`, `F2-platform.md`.

## 1. Hook powers: what each event can see, change and block
Source unless noted: `docs/extensions.md` (B notes). "Generic" budget = the 30 s handler budget the docs state generally.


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


Additional events from the context and session docs (C notes): `session_before_compact` can supply a whole compaction result or cancel (its presence disables speculative async compaction); `session_before_tree` can supply the branch summary or cancel; `session_tree` handlers may append entries; `session_clear` cannot cancel; `ttsr_triggered` is fire-and-forget; agent-core `beforeToolCall` / `afterToolCall` are internal hooks (used by TTSR to interrupt), and whether extensions get them directly is not stated.

**Legacy hooks API** (`docs/hooks.md`): `HookRunner` `emitToolCall` errors propagate and block, with **no timeout**; `HookToolWrapper` ignores a returned `isError`; chaining differs from the extension runner in unspecified ways.

**What no hook sees** [DOCS]: what a shell process does after launch (hooks see arguments); eval `browser`/`computer` calls and eval host-bridge calls; external programs' file writes (the native `ShellFilesystem.handler` covers only builtins and redirections; `onFileChange` reports after the fact and cannot block).

**Silent** [SILENT]: per-event firing inside subagents for `context`, `before_provider_request`, `before_agent_start`, compaction hooks; fail-open or fail-closed for any handler other than `tool_call` (closed) and shutdown (open); `before_provider_request` behavior on throw; `before_subagent_spawn` timeout and behavior on throw; ordering across extensions beyond registration order; the full `ExtensionEvent` type is referenced but not documented on the site; `resources_discover` is defined but never emitted.

**Cost bearing** [INF]: `context` and `before_provider_request` are the places a harness could trim or check what each call sends; `tool_call` `additionalContext` and TTSR inject only when triggered; `session_stop` forced continuation and `sendMessage` loops add turns.

## 2. Orchestration from code (not prompts)
Grouped by where the code runs. All [DOCS] unless marked.

**Outside omp (code drives omp as a process or library)**
- SDK `createAgentSession` in the same Bun process; one `AgentRegistry` per independent session; `prompt`, `steer`, `followUp`, `waitForRunEnd`, `isRunActive`, `subscribe`, `subagentEventBus`; `outputSchema`, `requireYieldTool`, `taskDepth`; `runStructuredSubagent` (`docs/sdk.md`).
- RPC JSONL (`--mode rpc`): full prompt and queue control, `prompt_result` / `session_settled` completion contract, `open_session` keyed by host ids, fork and switch, host-executed tools and URI schemes, subagent subscribe, steer and cancel, UI and approval requests forwarded to the host; generated TypeScript, Python, Rust and Go clients with `prompt_and_wait` (`docs/rpc.md`, `sdk/`).
- Headless `-p` / `--mode json` with `--output-schema`, exit codes, `--max-cost`, `--max-time` (omp.sh/docs/headless).
- Existing outside drivers: robomp (per GitHub issue, worktree per run), metaharness (benchmark manager over RPC).
- Command-backed providers: wrap any CLI or stdio agent as a "model" (`docs/extensions.md`).

**Inside a session, from code the model writes or runs**
- eval kernel: `agent()`, `workpool()`, `wait()`, `completion()`, `judge()`/`judge_batch()`, `tool.<any>()`, `@tool` functions callable by children, `budget`, `phase()` (`docs/tools/eval.md`). The `workflowz` keyword switches this on; no reference page for the eval-side API [SILENT].
- task tool: batches, `steps[]`, speculative launch, keep-alive follow-ups, revival, peer messaging, `task.autoParallel` (`docs/tools/task.md`).
- Vibe-mode director tools and the advisor roster (`docs/vibe-mode.md`, `docs/advisor-watchdog.md`).

**Inside a session, from extension code (harness side, not model side)**
- `before_subagent_spawn` (block or reroute any spawn), `tool_call` (block or rewrite any call), `session_stop` (refuse completion, force continuation), `context` and `before_agent_start` (reshape what the model sees), `sendMessage`/`sendUserMessage` with `triggerTurn`, `runEphemeralTurn`, `startAsyncJob`, `startAgent`, `setActiveTools`, `setModel`, `ctx.compact`, command-context `newSession`/`switchSession`/`branch`/`navigateTree`, managed timers, todo backends with `apply` veto (`docs/extensions.md`). Autoresearch is a documented example of a loop built only from these.
- TTSR rules: code-free, trigger-based injection by regex, AST pattern or judge question, scoped per agent (`docs/ttsr-injection-lifecycle.md`).

**Limits stated**: plan, goal and loop modes are driven by `ctx.sessionModes` only in the TUI; goal auto-continue not in `-p`; `task.maxRecursionDepth` default 1; children run headless yolo; no per-child token cap.

[INF] For "dynamic" orchestration the docs show three layers that already exist: outside code driving sessions (SDK/RPC), harness code gating and steering (extension events), and model-written code spawning agents (eval). The docs do not describe a way to make the eval layer itself subject to harness-side limits beyond `before_subagent_spawn`, `tool_call` and the task settings.

## 3. Windows and cross-platform
Source: `reading-notes/F2-platform.md` (every hit of a Windows grep over all docs and package READMEs, with line references).


STATED (my slice):
- Prebuilt natives for `win32-x64` and `win32-arm64` (plus linux x64/arm64 gnu+musl, darwin x64/arm64). Cross-built on Linux; static CRT; Authenticode-signed (best-effort by default); smoke-tested on `windows-2025` and `windows-11-arm`. (natives-build-release-debugging.md)
- Windows hosts building locally always use the Cargo backend and cannot build Bazel cross targets. (natives-build-release-debugging.md "Building addons")
- Installer: PowerShell `irm https://omp.sh/install.ps1 | iex`; requires Windows PowerShell 5.1 or PowerShell 7+; installs to `%LOCALAPPDATA%\omp\omp.exe`, adds user PATH. (install.mdx)
- Loader on Windows: `node_modules` installs stage the addon into `~/.omp/natives/<version>/` so updates are not blocked by a locked DLL; legacy dir `%LOCALAPPDATA%/omp`; case-insensitive path classification; post-load hook installs bounded Windows Tokio/Rayon pools. (natives-addon-loader-runtime.md)
- Shell on Windows: the agent's bash tool runs the EMBEDDED Rust bash 5.3 engine, not Git Bash/WSL/cmd/PowerShell; `shellPath` (e.g. PowerShell) is used only for named services, terminal routes and interactive `!` commands; for PowerShell syntax call `pwsh -Command '...'` explicitly. (docs/tools/bash.md:36; settings.md:859 `shellPath` "External shell for services, terminals, and `!`")
- Embedded shell Windows specifics: MSYS drive paths `/c/x`, `/mnt/c/x` = `C:/x`; PATH case-insensitive dedupe; Git-for-Windows paths appended (`crates/shell/src/windows.rs`); builtins shadow System32 `find`, `sort`, `timeout`, `whoami` but cmd-style syntax (`/X` switches) is routed to the System32 program; process groups emulated with console process groups (Ctrl-C forwarding, `CTRL_BREAK_EVENT`, jobs/fg/bg, `kill -STOP/-CONT`); Ctrl-Z does NOT suspend foreground programs; `<(…)` becomes named pipe `\\.\pipe\obash-pump-…` (MSYS programs may see a pipe as empty file: `diff <(slow) <(slow)` caveat); per-program ANSI code page decoding when console code page is non-UTF-8; cancellation grace 5 s instead of 2 s. (natives-shell-pty-process.md)
- `omp zsh` on Windows: process shell offering utilities only as fallback when PATH lacks a program; zsh function library taken from MSYS2/Cygwin/Git for Windows zsh (`C:\msys64`, `C:\cygwin64`, `C:\cygwin`). (natives-shell-pty-process.md)
- PTY on Windows: ConPTY (sideloaded `conpty.dll` wins), 5 s startup timeout ("ConPTY may be unavailable on this system"), `startArgv` quotes for `CommandLineToArgvW`, PATHEXT lookup, cwd fallback `USERPROFILE`, master drop offloaded with 2 s wait. Shell selection in PTY: `cmd.exe`/`cmd` -> `/c`, `powershell`/`pwsh` -> `-Command`. (natives-shell-pty-process.md "PTY subsystem")
- `Process.killTree` on Windows ignores signal argument, uses `TerminateProcess`; `execReplace` unsupported on Windows (must spawn-and-wait). (natives-shell-pty-process.md)
- Windows path helpers `expandWindowsLongPath`, `getWindowsShortPath` (lazy `/path` subpath); Windows console input exports `enableConsoleVtInput`, `restoreConsoleInputMode`, `translateWindowsAltGrSequence`. (natives-binding-contract.md)
- TUI on Windows: process sink async writes on Windows console too; ConPTY host excluded from in-place resize, uses borrow path and `ResizeScrollbackMode` rebuild; WSL through `wslhost` treated as ConPTY host. (tui-core-renderer.md "2"; tui-runtime-internals.md "Resize"; environment-variables.md:715)
- TUI debug tool on Windows uses ConPTY "without requiring a POSIX shell"; payloads must be valid UTF-8 (no raw 8-bit bytes); Windows-specific tests run only locally, CI Linux only. (tui.md)
- Keybindings: Windows Terminal swallows `Ctrl+Enter` -> `Ctrl+Q` binding for follow-up/approve; Windows Terminal may eat `Ctrl+V` -> `Alt+V` for image paste; `PI_TUI_RAW_BACKSPACE_IS_CTRL` for SSH hops hiding Windows Terminal. (keybindings.md; install.mdx "Terminal requirements"; environment-variables.md:705)
- Clipboard Windows raw `CF_DIB` fallback; PowerAssertion uses thread-affine execution state on Windows. (natives-media-system-utils.md)
- Listing cache supports NTFS/ReFS stamps; walks use `NtQueryDirectoryFile`. (natives-text-search-pipeline.md; fs-scan-cache-architecture.md:36,54)
- Isolation: Windows block clones and ProjFS backends. (native-crates.md; tools/task.md:177)

STATED (grep, outside slice; each with source):
- PI_BASH_NO_LOGIN adds PowerShell `-NoProfile`; "cmd.exe always uses `/c`" (environment-variables.md:647).
- `PI_CONFIG_FILES` uses `;` on Windows (environment-variables.md:628; settings.md:167,368).
- Approval-mode compound-command opt-in only for POSIX-quoting shells incl. `.exe` names; cmd/PowerShell/fish keep legacy approval (approval-mode.md:117; bash-tool-runtime.md:46; settings.md:242). Paths case-folded on Windows (approval-mode.md:48,64).
- Bash runtime: UTF-8 locale default applied on Windows for `!` only when none set; Python UTF-8 stdio env added on Windows; Windows terminates without catchable TERM on cancel (bash-tool-runtime.md:251,252,263).
- PTY `awaitsInput()` on Windows line prompts uses 2 s silence heuristic (tools/bash.md:256).
- `sleep/yes/timeout &` uses PATH exe; GNU-style invocations not redirected to System32 programs (tools/bash.md:57). Process builtins work on Linux, macOS, Windows (tools/bash.md:55).
- Python eval kernel on Windows: tool requests served only between cells, so kernel-defined tools cannot be served while a Python cell runs (tools/eval.md:263,265; python-repl.md:168). Interrupt via named auto-reset event `PI_PYTHON_INTERRUPT_EVENT` since Bun `kill("SIGINT")` terminates on Windows (python-repl.md:186).
- MCP stdio on Windows: command resolved via cwd then PATH x PATHEXT, npm shims run through `node` directly; NUL/CR/LF args rejected for batch targets (mcp-protocol-transports.md:89). MCP `platforms: ["win32"]` scoping (mcp-config.md:104,498,503).
- Autoresearch: on Windows substitutes resolved host POSIX shell for `bash` so it does not hit the WSL launcher (autoresearch.md:102).
- Session replacement: Windows uses a launcher that keeps terminal attached instead of exec (session-operations-export-share-fork-resume.md:548).
- Local IPC: named pipes on Windows for collab rooms (collab.md:90), stream (stream.md:66), LSP mux (tools/lsp.md:324), local model sockets (local-models.md:43), natives `IpcServer` (packages/natives/README.md:13). File locks use in-memory kernel names on Windows (packages/natives/README.md:12).
- Credentials vault: Windows Credential Manager (providers.md:47).
- Blob spill root: Windows paths >=180 chars fall back to `$TMPDIR/omp-local/<sessionId>` (blob-artifact-architecture.md:48); `/debug clear-cache` does not read `%TEMP%/omp-local` (tools/debug.md:162).
- Session file compression on NTFS via `compact /c` LZNT1 (session.md:720).
- Plugin install uses junctions on Windows (plugin-manager-installer-plumbing.md:162).
- Slash command discovery under WSL appends Windows-host home candidates (slash-command-internals.md:107).
- Settings symlink `..` semantics differ on Windows (settings.md:107); `eval.envPassthrough.prefixes` case-insensitive on Windows (settings.md:845); 8.3 home alias abbreviation (settings.md:1074); `tui.titleState` static under WSL (settings.md:1051).
- Computer use: Windows x64/arm64 native capture, Win32 input, UI Automation; many Windows-specific behaviors (WPF/WinForms, DWM covered windows, UAC secure desktop as `screenLocked`, cross-process InputBusy naming not on Windows) (computer-use.md:264 et al.; tools/computer.md).
- Browser: Windows Chrome from WSL2 requires mirrored networking; NAT unsupported (tools/browser.md:185,187). ABKit `ABHost.exe` on Windows (environment-variables.md:570).
- dsm tool: Ghidra supported on Windows x64 (not arm64) (tools/dsm.md:32).
- LSP venv uses `Scripts\` on Windows (lsp-config.md:20).
- Extensions: Herdr launches rejected on Windows; terminal-launch quoting not claimed for PowerShell/cmd.exe (extensions.md:1303,1315). Extension link schemes >= 2 chars so `C:` is never a scheme (extensions.md:1670).
- Security scan: 0700/0600 hardening only on non-Windows (tools/security_scan.md:180). Hindsight outbox dir sync skipped on Windows (tools/retain.md:70).
- AWS `credential_process` `.cmd`/`.bat` via `cmd.exe /c` (provider-quirks.md:341).
- pi-tui driver decodes win32 keys (packages/tui/README.md:12).

MISSING / not stated:
- No statement of a Windows-native sandbox for command execution (approval/sandboxing on Windows not described in this slice).
- No explicit list of "known Windows gaps" doc; gaps are scattered (Ctrl-Z, Python tool serving, raw PTY bytes, Herdr, WSL NAT, Ghidra arm64, CI Windows test coverage only local for TUI tool).
- Docker images are Linux-only; Nix has no Windows.
- No mention of Windows 10 vs 11 minimum, or ConPTY minimum OS build.


[INF] Relevance to the cross-platform question (D-115) without choosing anything: omp's Windows story is "native binary plus its own bash engine", so agent shell commands use bash syntax on every OS; the TUI is omp's own (`@oh-my-pi/pi-tui`), not a separate cross-platform UI layer such as the one Jon raised (charmbracelet/turtle was not examined here).
