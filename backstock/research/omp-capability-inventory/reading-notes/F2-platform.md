# F2-platform notes (natives, TUI, keybindings, theme, install, Windows)

## Coverage

| File | Status |
|---|---|
| docs/native-crates.md | READ-FULL |
| docs/natives-addon-loader-runtime.md | READ-FULL |
| docs/natives-architecture.md | READ-FULL |
| docs/natives-binding-contract.md | READ-FULL |
| docs/natives-build-release-debugging.md | READ-FULL (CI/Bazel/robomp-cache sections read; low relevance) |
| docs/natives-media-system-utils.md | READ-FULL |
| docs/natives-rust-task-cancellation.md | READ-FULL |
| docs/natives-shell-pty-process.md | READ-FULL |
| docs/natives-text-search-pipeline.md | READ-FULL |
| docs/porting-to-natives.md | READ-FULL |
| docs/macos-signing-notarization.md | READ-FULL |
| docs/install-id.md | READ-FULL |
| docs/tui.md | READ-FULL |
| docs/tui-core-renderer.md | READ-FULL |
| docs/tui-runtime-internals.md | READ-FULL |
| docs/keybindings.md | READ-FULL (Vim tables read, summarized only) |
| docs/theme.md | READ-FULL |
| Dockerfile | READ-FULL |
| Dockerfile.robomp | READ-FULL |
| flake.nix | READ-FULL |
| site/src/routes/docs/pages/install.mdx | READ-FULL |
| site/src/routes/docs/pages/troubleshooting.mdx | READ-FULL |
| Windows grep over docs/ + packages/*/README.md | Done with regex `\bWindows\b|win32|PowerShell|cmd.exe|\bWSL\b|MSYS|git bash` (case-sensitive "Windows" to drop the many "context windows"/`computer.windows()` false positives). 109 hit lines outside my slice; all reviewed; relevant ones listed in Special attention (c). computer-use.md / tools/computer.md hits (~35 lines) summarized, not enumerated line by line. |

## Capabilities

| Area | Capability | What the docs STATE | Source | Inference | Cost |
|---|---|---|---|---|---|
| Platform support (OS, Windows, install) | Prebuilt native addon targets | Supported publish tags: `linux-x64`, `linux-arm64`, `darwin-x64`, `darwin-arm64`, `win32-x64`, `win32-arm64`. One file per platform `pi_natives.<platform>-<arch>.node`. Unsupported tag throws `Unsupported platform: <tag>` after probing. | natives-addon-loader-runtime.md "Platforms and filenames"; natives-architecture.md "Loader and distribution" | No FreeBSD, no 32-bit, no Windows-on-x86 | |
| Platform support | Bazel build targets (8) | `//:natives-{linux-x64,linux-arm64,linux-musl-x64,linux-musl-arm64,darwin-x64,darwin-arm64,win32-x64,win32-arm64}`; musl reuses `linux-<arch>` filename. ALL release addons cross-built on Linux (Windows via clang-cl+lld-link+xwin; Darwin via LLVM 23.1.3 + MacOSX27.0.sdk). | natives-build-release-debugging.md "Build architecture" | | |
| Platform support | ISA/ABI floors | x64 built for x86-64-v2 floor, AVX2 picked at runtime; glibc 2.17 floor for linux gnu; macOS deployment target 12.0; Windows static CRT (`+crt-static`) so "the addon needs no VC++ Redistributable". | natives-build-release-debugging.md "Platforms and toolchains", "ISA floor" | | |
| Platform support | Release smoke matrix | `release_smoke` runs `--version` and `--smoke-test` on `ubuntu-22.04`/`ubuntu-24.04-arm` (musl in Alpine container), `macos-15-intel`/`macos-15`, `windows-2025`/`windows-11-arm`. Binaries named e.g. `omp-windows-x64.exe`, `omp-windows-arm64.exe`. | natives-build-release-debugging.md "Release binary builds and publishing" | Windows is a first-class release target with real-hardware smoke | |
| Platform support | Windows code signing | Windows addons and executables Authenticode-signed via Cloud KMS HSM (Stencil Labs, Inc.); signing mode `best-effort` (default; ships unsigned on KMS failure), `required`, `skip`. `SHA256SUMS.txt.p7s` CMS signature; GitHub attestation of SHA256SUMS. | natives-build-release-debugging.md "Release binary builds and publishing" | | |
| Platform support | macOS signing | Developer ID + notarization via rcodesign on Linux when 5 `APPLE_*` secrets present, else ad hoc; hardened runtime entitlements incl. `disable-library-validation` (needed to dlopen extracted addon). Bare Mach-O cannot be stapled; curl and brew formula installs skip Gatekeeper. | macos-signing-notarization.md (all) | | |
| Platform support | Install methods | Standalone binary (recommended; SHA-256 verified, delta self-update): `curl -fsSL https://omp.sh/install | sh` or Windows `irm https://omp.sh/install.ps1 | iex`. Also Homebrew (`can1357/tap/omp`), Bun global (`@oh-my-pi/pi-coding-agent`, Bun >= 1.4.4), Nix flake, mise. Install dir `~/.local/bin/omp`, Windows `%LOCALAPPDATA%\omp\omp.exe` (adds to user PATH); `PI_INSTALL_DIR` overrides. Signed manifest required (releases >= 19.4.11). | install.mdx "Install omp" | No winget/scoop/choco mentioned | |
| Platform support | Supported platforms (user-facing) | macOS arm64/x86_64; Linux x86_64/arm64 glibc+musl (Alpine needs `apk add libstdc++ libgcc`); Windows x86_64/arm64 "with Windows PowerShell 5.1 or PowerShell 7+". | install.mdx "Supported platforms" | PowerShell requirement is for the installer; runtime shell story is separate (see Special c) | |
| Platform support | Update | `omp update` (+`--check`,`--force`,`--plugins`,`--canary`,`--stable`); settings `startup.checkUpdate` (true), `update.auto` (false), `update.channel` (stable), `marketplace.autoUpdate` (notify), `startup.changelogMode` (summary). Uninstall `--uninstall` / `-Uninstall`, `--purge`. State in `~/.omp`. | install.mdx "Update omp", "Uninstall omp" | | |
| Platform support | Nix | Flake systems: `aarch64-darwin`, `aarch64-linux`, `x86_64-darwin`, `x86_64-linux` (x86_64-darwin pinned to nixpkgs-26.05-darwin). Outputs: packages.omp, apps, devShells, overlays.default, homeManagerModules (`programs.omp.enable`, `programs.omp.settings`), nixosModules. | flake.nix; install.mdx "Nix" | No Windows via Nix (expected) | |
| Platform support | Docker images | `Dockerfile`: stages natives-builder (rust:1.86 bookworm, cargo/napi host build, Linux only), wheel-builder (`omp_rpc` Python wheel), pi-base (python3.12 + bun 1.4.5 + rustup launcher + addon at `/opt/bun/bin` + `/usr/local/bin/omp` shim running `bun $PI_ROOT/packages/coding-agent/src/cli.ts`), pi-runtime (default; tini entrypoint). `Dockerfile.robomp`: robomp GitHub triage+fix bot orchestrator (FastAPI, SolidJS dashboard, ports 8080/8081, `/data` volume) on top of pi-base. | Dockerfile; Dockerfile.robomp header comments | robomp is an existing code-driven orchestrator of omp agents (Python) | |
| Platform support | Install ID | Random UUIDv4 at `<base-config-root>/install-id` (`~/.omp/install-id`, mode 0600), shared across profiles; used for Codex `installationId`, Claude `device_id` derivation, auth-broker/gateway attribution headers `x-omp-install-id`, OpenCode `x-opencode-session`, auto-QA reports. | install-id.md | | |
| Other (natives) | Native vs TS boundary | `@oh-my-pi/pi-natives` = ESM loader JS + Rust N-API addon. Rust owns algorithms/platform/cancellation; "Consumers own higher-level tool policy, rendering, artifacts, and user-facing fallbacks". No `packages/natives/src` wrapper layer. | natives-architecture.md "Ownership boundaries" | Agent loop, tools policy, TUI, providers are TS; heavy primitives are Rust | |
| Other (natives) | Native root capability list | search/glob/workspace scans/AST match+edit/code summaries/syntax highlight/text layout/token counting/structured diffs; shell, PTY, process, file-lock, isolation, work-profile; desktop capture/input/accessibility, clipboard, audio capture/playback, live WebRTC, device-check, SIXEL, snapcompact, vector ranking; PDF->Markdown, SVG raster, Mermaid ASCII, macOS spelling, word prediction, in-process Git/Jujutsu; streaming edit sessions, OAuth callback, Apple Foundation Models bridge. README adds `IpcServer`/`IpcConnection` (Unix sockets / Windows named pipes) and FileLock. | natives-architecture.md "Package entrypoints"; packages/natives/README.md lines 12-13 | | |
| Other (natives) | Rust crates | `omp-natives` (cdylib) + `omp-builtins`, `omp-diff`, `omp-edit`, `omp-predict`, `omp-vfs`, `omp-shell`, `omp-voice`, `omp-ast`, `omp-iso`, `omp-xfs`, `omp-vcs`; vendored grep-searcher, napi, tree-sitter-go, jaq-*. | native-crates.md | | |
| Other (natives) | Entrypoints | Root (eager load), `/desktop`, `/clipboard`, `/path`, `/vcs` (lazy). | natives-binding-contract.md "Public entrypoints" | | |
| Tools (built-in) | Embedded bash engine | `omp-shell`: own bash 5.3 engine (IR, VM, green-thread vprocs with O(1) COW fork images), not system bash. One-shot `executeShell` or persistent `Shell.run`; result `{exitCode?, cancelled, timedOut, minimized?, workingDir?}`. Env reconstructed explicitly; no profile/rc read; optional `snapshotPath` sourced. `$env:NAME` survives (PowerShell-style). | natives-shell-pty-process.md "Shell subsystem" | Same shell semantics on all OSes including Windows without Git Bash | |
| Tools (built-in) | In-process utilities | uutils-derived `cat head tail wc sort uniq ls find grep mkdir rm mv cp ln sed jq fd diff ...`, `rg`, `ast-grep`/`sg`, process builtins `ps top sleep pgrep pkill pidwait lsof`; found before PATH. Gates: `PI_DISABLE_UUTILS_BUILTINS`, `PI_DISABLE_UUTILS_DESTRUCTIVE`, `PI_DISABLE_RM_BUILTIN`, `PI_DISABLE_MV_BUILTIN`, `PI_DISABLE_TIMEOUT_BUILTIN`, `PI_DISABLE_NOHUP_BUILTIN`, `PI_DISABLE_SETSID_BUILTIN`. | natives-shell-pty-process.md "In-process utility builtins" | | |
| Permissions, approval, sandboxing, secrets | Git guard in shell | `PI_GIT_GUARD` (from `bash.gitGuard`): in a main checkout refuses destructive git (stash, reset --hard, checkout/switch, rebase/merge start, commit --amend, clean...) exit 1; in linked worktrees records discarded changes on `refs/omp/discarded`. `PI_SMART_GIT` serves `git worktree add` via COW clone (copies ignored files incl. `.env`). | natives-shell-pty-process.md "Session creation and environment model" | | |
| Hooks & extension events | Shell filesystem injection | `ShellFilesystem { handler, nativeLocalPaths?, onFileChange? }` intercepts redirections, globs, cwd, builtin file ops (not external programs). `onFileChange` reports `{path,before?,after?}` for text files <=4 MiB git would track, <=1024 files/32 MiB per command. | natives-shell-pty-process.md "Host-injected filesystem"; natives-binding-contract.md | A host-level file-change hook for shell builtins exists at native layer | |
| Tools (built-in) | Shell output/minimizer | Merged stdout/stderr streaming; bounded 64-chunk queue with backpressure; 30 s stalled callback disconnects; optional `minimizer` rewrites output and reports filter/bytes. | natives-shell-pty-process.md "Streaming/output and minimizer behavior" | | output minimizer reduces tokens |
| Tools (built-in) | Shell cancellation | timeoutMs/AbortSignal -> CancelToken; TERM/KILL waves over per-run spawn registry; 2 s grace (5 s on Windows); timeout -> `timedOut:true`, abort -> `cancelled:true`. | natives-shell-pty-process.md "Cancellation"; natives-rust-task-cancellation.md | | |
| Tools (built-in) | PTY | `PtySession.start` (through shell; `cmd.exe`->`/c`, `powershell`/`pwsh`->`-Command`, others `-lc`; default shell `sh`) or `startArgv`; `write/resize/kill`; default 120x40, clamp cols 20..400 rows 5..200; Unix openpty, Windows ConPTY (sideloaded `conpty.dll` preferred, 5 s creation timeout). | natives-shell-pty-process.md "PTY subsystem" | | |
| Tools (built-in) | Process API | `Process.fromPid/fromPath`, `killTree`, `terminate({group,gracefulMs=1000,timeoutMs=5000,signal})`, `waitForExit`, `children`, `status`; `execReplace` Unix only. | natives-shell-pty-process.md "Process subsystem" | | |
| Tools (built-in) | Search natives | `grep` (Rust regex then PCRE2 fallback, literal fallback, hidden=true, gitignore=true, skips .git and node_modules unless named, 4 MiB prefix for big files, binary detection, `onMatches` streaming batches <=1024), `search`/`hasMatch` (in-memory), `glob`, `fuzzyFind` (default 100), `astGrep`/`astMatch`/`astEdit` (dryRun default true, limit 50). Optional per-directory listing cache (~64 MiB). `PI_WALK_WORKERS`. | natives-text-search-pipeline.md | | |
| Observability, usage & cost | Token counting | `countTokens(input, encoding?)` default `O200kBase`; also `Cl100kBase`, `ClaudeV3`, `ClaudeV47`, `ClaudeV5`, `ClaudeV5Sonnet`, `Qwen3`, `DeepSeekV3`, `KimiK2`, `Glm5`, `Qwen2`, `MiniMax`, `Llama4`, `Jev`; content only, excludes framing. | natives-media-system-utils.md "Tokens"; natives-text-search-pipeline.md "7)" | Local token estimation available without API calls | relevant for budget accounting |
| Observability, usage & cost | Native work profiling | `getWorkProfile(lastSeconds)` -> folded stacks, markdown summary, optional flamegraph SVG; ring buffer 10,000 samples from task helpers. | natives-media-system-utils.md "Work profiling" | | |
| Tools (built-in) | Media/system natives | AudioCapture/Playback, LiveWebRtcPeer (Codex live media), SIXEL encode/decode, `rasterizeSvg`, `pdfToMarkdown` (reports OCR pages, no OCR), `renderSnapcompactPng`, `renderHtml` + sans-I/O `Reader` (no network; host does fetch), clipboard (arboard; Windows CF_DIB fallback), DeviceCheck (macOS), `PowerAssertion` (IOKit / login1 / Windows execution state), macOS appearance. | natives-media-system-utils.md | | |
| Permissions, approval, sandboxing, secrets | Isolation backends | `omp-iso`: APFS, btrfs, ZFS, Linux reflinks, overlayfs, Windows block clones, ProjFS; fallback git worktree or recursive copy. Exports `isoBackend/isoProbe/isoResolve/isoStart/isoStop/isoDiff`. | native-crates.md; natives-binding-contract.md | | |
| Other (natives) | Cancellation model | `task::blocking` (libuv worker, cooperative heartbeat, panic->rejection), `task::future` (Tokio), `task::filesystem_future` (drop future cancels). Abort either rejects (`Aborted: Timeout/Signal`) or resolves typed flags (shell/PTY). | natives-rust-task-cancellation.md | | |
| Other (natives) | Loader diagnostics/env | `PI_NATIVES_DIR` (extraction root; must be user-private), `PI_DEBUG_STARTUP` (startup markers), `PI_COMPILED`. Compiled binary embeds zstd addon, extracts to `~/.omp/natives/<version>/embedded-<hash>/`. Old version dirs cleaned after 10 min if unused. | natives-addon-loader-runtime.md; natives-build-release-debugging.md "Runtime flags" | | |
| UI/TUI & UX | TUI library architecture | `@oh-my-pi/pi-tui`: signals (`signal/computed/effect/batch`), compiler-less JSX (`/** @jsxImportSource @oh-my-pi/pi-tui */`), retained `UiNode` tree, `createSurface` with regions `main`/`dock`/`layer`; `startHost` renders natively via Tern Surface Protocol (TSP) or the terminal backend. Painters/role painters/widgets registries. | tui.md "Component model" | | |
| UI/TUI & UX | Extension UI mount | `ctx.ui.custom(factory, {overlay?, fullscreen?, onHandle?, signal?, mouse?})` -> Promise; factory gets `(ui, theme, keybindings, done)`; returns nodes or rows object `{render(width), handleInput?, dispose?}`. Interactive only; headless `hasUI===false`; RPC `custom()` unsupported (returns undefined). Hook UI `custom(factory)` same. Custom tool `renderCall`/`renderResult`. | tui.md "Mount points and return contracts" | | |
| UI/TUI & UX | TUI debug tool | `.omp/tools/tui.ts` project-local tool: start program in PTY (Windows ConPTY), ops `text/frame/tree/values/info/doc/tsp/keys/bytes/paste/mouse/quit` via `OMP_TUI_DEBUG` server (Unix socket or Windows named pipe). CI runs its PTY tests on Linux only. | tui.md "Project-local TUI debug tool" | Programmatic driving/inspection of a running omp TUI | |
| UI/TUI & UX | Renderer contract | Elastic Speculative Slots: program calls `settle(node)`; settled rows go to scrollback once in ordered acknowledged batches; viewport allocation newest-first with `⋯ N more running` summary; fail-stop writer; synchronized output; 64 KiB async writes. | tui-core-renderer.md; tui-runtime-internals.md | | |
| UI/TUI & UX | Screen modes | `tui.screen`: `inline` or `fullscreen` (alt screen, scroll window, mouse selection, transcript search `Host.openSearch`); `tui.fullscreenMouse`, `tui.exitTranscript`, `tui.resizeScrollback` / `PI_TUI_RESIZE_SCROLLBACK` (`rebuild` set by coding agent, `append`, `preserve`), `PI_TUI_RESIZE_IN_PLACE`. | tui-core-renderer.md "2.2", "3"; tui-runtime-internals.md "Resize" | | |
| UI/TUI & UX | Native rendering (Tern) | TSP handshake via APC; `PI_TUI_NATIVE=0/1`, `TERN_TSP=0`; native frames paced by acks; composer `send` event lets terminal submit prompts (`sendable` gate). | tui-core-renderer.md "Native rendering (Tern Surface Protocol)", "Explicit composer submission" | External terminal can inject a prompt into omp's composer | |
| UI/TUI & UX | Terminal capability probes | tmux client termtype probe, DA1 sentinels, SIXEL/Kitty/iTerm2 images, `PI_FORCE_IMAGE_PROTOCOL` (`kitty|iterm2|sixel|none`), OSC 52/8/66, ImageBudget. | tui-core-renderer.md "5", "6" | | |
| UI/TUI & UX | Keybindings | `~/.omp/agent/keybindings.yml` (action id -> chord or array; `[]` disables); profile overrides per action; namespaces `tui.editor.*`, `tui.input.*`, `tui.select.*`, `app.*`. Many app actions listed (model cycle Ctrl+P, plan toggle Alt+Shift+P, followUp Ctrl+Q/Ctrl+Enter, approve Ctrl+Enter/Ctrl+Q, agents hub Alt+A, display reset Alt+L, retry F5/Alt+R, STT push-to-talk Space, live Ctrl+L, transcript.*). `/hotkeys`. Legacy `keybindings.json` migrated. | keybindings.md | | |
| UI/TUI & UX | Vim mode | `tui.vimMode` (off), `tui.vimStartMode`, `tui.vimModeDisplay`, `tui.vimShowCommand` (on), `tui.vimYankToClipboard`; motions, operators, text objects, registers; no marks/macros/Ex. | keybindings.md "Vim editing mode" | | |
| UI/TUI & UX | Draft recall | Ctrl+C clears, Up recalls (100 entries, not persisted); `input.confirmClear`, `input.confirmInterrupt`, `composer.recallClearedDrafts` (on). | keybindings.md "Recover a cleared prompt" | | |
| UI/TUI & UX | Theme system | JSON themes (`name`, `colors` all required tokens, `vars`, `export`, `symbols`, `terminal`); built-ins + `~/.omp/agent/themes/<name>.json`; live reload watcher; `theme.dark`="titanium", `theme.light`="light", `symbolPreset`="unicode", `colorBlindMode`=false; `currentTheme()` reactive; `onThemeChange` causes. Persisted in `~/.omp/agent/config.yml`. `tui.colorfulMarkdown` (on), `tui.codeFrame` (off). | theme.md | | |
| Observability, usage & cost | Troubleshooting/diagnostics | `/debug` menu (dump session, perf profile, memory, logs, system info, terminal state, protocol test, TUI transcript export); `omp debug profile|report|memory <pid>`; logs `~/.omp/logs`, `OMP_LOG_LEVEL`; `/dump`, `/dump anon`, `omp anonymize`; `PI_DEBUG_STARTUP=1`. | troubleshooting.mdx "Collect diagnostics" | | |
| MCP | MCP troubleshooting knobs | `OMP_MCP_TIMEOUT_MS` (default 30000), `mcp.startupTimeoutMs` (default 250 ms interactive wait), `OMP_MCP_REQUIRE_READY=1` for CI, `/mcp list|test|reconnect|reload|reauth|enable`. | troubleshooting.mdx "MCP servers" | | |
| Models, providers, routing | Retry/limits (from troubleshooting) | `retry.enabled` on, `retry.maxRetries` 10, `retry.fallbackChains`; `/schedule reset <prompt>`, `/usage reset`, `/switch`, `/fresh`. | troubleshooting.mdx "Rate limits" | | |
| Orchestration (Other) | robomp natives cache | Orchestrator-side content-addressed cache of built addons for per-issue worktrees; env `ROBOMP_NATIVES_CACHE_*`. | natives-build-release-debugging.md "Orchestrator-side content-addressed build cache (robomp)" | robomp (python/robomp) is a pre-existing multi-worktree agent orchestrator | |

## Special attention

### (a) Hook powers
Only native-layer seams are in this slice (no agent-level hook events here):
- `ShellFilesystem.handler`: sees every shell filesystem op (metadata/readDir/open/read/write/close/mutations) for builtins, redirections, globs, cwd; can CHANGE results/deny (return `{error}`) or delegate to host paths (`local`/`localTarget`); a rejected promise = provider failure (command fails). Does NOT see external programs' own file I/O. Scoped per session or per run. Source: natives-shell-pty-process.md "Host-injected filesystem".
- `ShellFilesystem.onFileChange`: observe-only after-the-fact report of host text-file changes by builtins/redirections; cannot block. Limits 4 MiB/file, 1024 files, 32 MiB/command, 64 MiB/filesystem.
- Output `minimizer`: can rewrite shell output (details of configuration not in this slice).
- Host `intercept` (TUI): sees every decoded input event first and may consume it (coding-agent uses it for input interceptors). `onKey` bubbling returns true to stop. Source: tui-runtime-internals.md "Input and focus".
- Not stated: whether any of these fire in subagents.

### (b) Orchestration extension points (code, not prompts)
- `ctx.ui.custom` / `pi.registerCommand` example shows extensions driving UI flows (tui.md).
- Native `Shell`/`executeShell`/`PtySession`/`Process` give code-level process orchestration primitives with AbortSignal/timeout.
- TUI debug server (`OMP_TUI_DEBUG`) lets external code inject keys/paste and read screen/tree: an automation channel into a live omp TUI.
- TSP `send` event: a terminal can submit a prompt into the composer programmatically.
- robomp (Dockerfile.robomp, natives-build doc): existing Python orchestrator that runs omp per-issue in worktrees, using `omp_rpc` Python wheel.

### (c) Windows and cross-platform story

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

## Silent or vague
- Which shell `shellPath` defaults to on Windows (unset default; what `!` commands use when unset) is not stated in this slice.
- Whether natives are mandatory: root import throws if no addon loads; no pure-JS fallback is described, so unsupported platforms presumably cannot run omp at all (inference).
- Minimizer configuration format (only "Optional minimizer configuration" mentioned).
- No subagent behavior statements for TUI/UI hooks (e.g., does `ctx.ui.custom` work from subagents).
- Install ID: is any telemetry opt-out? Not stated.
- `Windows staging` cleanup across users and AV interference: not discussed.
- TSP/Tern availability on Windows not stated.

## Not reachable
- References not followed (outside slice): `docs/fs-scan-cache-architecture.md` (partly grepped), `docs/user-facing-packages.md`, `docs/agent-hub.md`, `docs/extensions.md#rendering-extension-points`, `docs/tree.md`, `docs/local-models.md`, `docs/token-counting-for-foreign-models.md`, `bazel/toolchains/msvc/NOTES.md`, `infra/docs/03-caching.md`, Elastic Slots paper URL, README "Install" section. No broken references observed within the slice.
