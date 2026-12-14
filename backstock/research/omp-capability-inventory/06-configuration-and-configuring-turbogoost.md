# 06. omp configuration in full, and how TurboGoost could be configured on it

Date 2026-12-12, omp 19.5.1 (commit `2bd588df`). Asked for by Jon (message cmsg_01NLY134FkEfRrBkaroxA9bgYQKSQMBAkCZyoTPKKHh6Zg, verbatim): "Look at omp.sh configuration etc too, and how we will configure for it." and "make sure we are thinking about optimizations and our research". His middle line, on graphify, is handled in the thread "Compare graphify with building our own".

**Status.** Part A is external evidence ([DOCS] = omp documentation). Parts B to D are **options with tradeoffs, not a selection**; [INF] marks my reading, [E] the project's own research, [A] agreements. omp remains a working assumption. Sources for Part A: `docs/settings.md`, `docs/config-usage.md`, `docs/environment-variables.md`, `docs/approval-mode.md`, `docs/cli-reference.md`, `docs/secrets.md`, `docs/task-agent-discovery.md`, `docs/context-files.md`, `docs/extension-loading.md`, omp.sh/docs/settings, /env, /approvals; row-level citations in [reading-notes/F1-config.md](reading-notes/F1-config.md) and the other notes.

**Match keys.** Needs ids from `core/synthesis/needs-inventory.md` v0.1; base checklist B1 to B16 (its section 18). Most relevant: B4 (operator configuration agents cannot overwrite), B5 (project discovery off), B6 and B16 (small, measured starting load), B7 (agent-written memory off), 1.3 and 1.4 (minimum context, cost of correct context), 5.14 (small floor), 8.5 (hardening profile), 11.5 and 11.7 (authority and protected set outside agent reach).

---

## Part A. What omp lets you configure, and where it lives [DOCS]

### A1. Layers and precedence (highest wins)
| Rank | Layer | How it is set | Who can write it |
|---|---|---|---|
| 1 | Runtime overrides | CLI flags (`--approval-mode`, `--yolo`, `--tools`, `--no-*` ...), SDK `overrides`, protocol defaults for RPC/ACP | Whoever launches omp |
| 2 | Setting env vars | Variables declared on a setting's definition; "never written back to `config.yml`" | Launcher's environment |
| 3 | Overlays | `PI_CONFIG_FILES` (path list; `;` on Windows), then repeated `--config <file>`; strict (missing or invalid file is a hard error); read-only | Whoever launches omp; the files can live anywhere |
| 4 | Project | `<cwd>/.omp/settings.json` then `<cwd>/.omp/config.yml`, plus other tools' project settings; **cwd only, no ancestor walk** | Anyone with write access to the repository, including the agent |
| 5 | Global | `~/.omp/agent/config.yml` (or the active profile's agent dir) | The user account, including an agent running as that user |
| 6 | Defaults | Setting definitions | omp |

Merge rules: objects deep-merge; scalars and most arrays replace. `bash.patterns`, `bashInterceptor.patterns`, `toolInterceptor.rules` **prepend** project entries ahead of global. `disabledExtensions` / `enabledExtensions` append, and `enabledExtensions` wins, "so a project can re-enable one globally disabled extension". Inside the project layer, items from several providers are deep-merged in priority order, "which means lower-priority provider settings can override higher-priority settings" (`config-usage.md` §8). `null` means unset. Path-scoped arrays (`enabledModels`, `disabledProviders`, `bash.patterns`, interceptor rules) can apply by path prefix.

**Operator protection stated in the docs.** "Operator" = global + overlays + runtime. A project "can tighten `bash.patterns` but never loosen them ... because repository settings files are writable by the agent"; a project cannot set `lsp.projectConfig`, `lsp.localBinaries`, `lsp.workspaceDiagnostics`, `auth.unpausedProviders`, or redirect `auth.broker.*`. For everything else the ordinary precedence applies: **a project beats global, but overlays and runtime beat a project** [DOCS precedence; INF consequence]. Nothing stated stops a project loosening `tools.approvalMode` or `tools.approval.*` relative to *global*; an overlay or a flag outranks it.

**Isolation units.** `--profile <name>` / `OMP_PROFILE` moves the whole agent directory (settings, auth, sessions, caches, skills, hooks, extensions, MCP, SYSTEM.md, agent.db) to `~/.omp/profiles/<name>/agent`. `PI_CODING_AGENT_DIR` relocates the default profile; `PI_CONFIG_DIR` the root name. SDK `Settings.isolated({...})` gives a session no user settings. Subagents get `parent.overlay(overrides)`: reads fall through to the parent, child writes are never persisted. Live reload: interactive and RPC hosts watch global, project and overlay files (print mode not listed).

### A2. Everything configurable, by area
| Area | Where and how | Defaults worth knowing | Project can override? |
|---|---|---|---|
| Models and providers | `modelRoles` (11 chat roles: default, smol, slow, vision, plan, commit, tiny, memory, task, advisor, widget; kind roles image, web, speech, dictation, judge), `modelPresets`, `enabledModels`, `disabledProviders`, `modelProviderOrder`, `retry.*` and `retry.fallbackChains`, `contextPromotion.*`, `thinkingBudgets.*`, `defaultThinkingLevel`; custom providers in `models.yml`; credentials via `/login`, env vars (about 110), `.env` files (process env, project `.env`, `~/.omp/agent/.env`, `~/.omp/.env`, `~/.env`), auth broker | `defaultThinkingLevel` high; `retry.maxRetries` 10; `contextPromotion` off; Codex Daybreak on | Yes, including `modelRoles` (`modelRoleStorage` global or project); a **project `.env` is read** |
| Subagents | Agent definitions (Markdown with frontmatter: `tools`, `spawns`, `mcp`, `skills`, `memory`, `model`, `thinking`, `blocking`, `structured`, `output`, `read-summarize`, ...) discovered from user, project and plugin roots and from Claude-plugin agents; settings `task.maxRecursionDepth` (1), `task.maxConcurrency` (32), `task.structured` (false), `task.isolation.*`, `task.agentModelOverrides`, `task.agentCompactionThresholdOverrides`, `task.agentAccountPools`, `task.peerMessaging` (true), `async.maxJobs` (100) | Children run headless yolo; no history; AGENTS.md dropped, RULES.md kept | Yes: project agent definitions and `task.*` settings |
| Hooks and extensions | `.omp/extensions`, `~/.omp/agent/extensions`, `hooks/pre|post`, plugins, `-e`, `--hook`, `--trusted-extension <abs>` (exact allowlist), `--no-extensions`, `disabledExtensions` / `enabledExtensions`, `extensionHandlers.toolCallTimeoutMs` (30,000) | Project extensions auto-load; `isProjectTrusted()` always true | Yes; a project can re-enable a globally disabled extension |
| Permissions | `tools.approvalMode` (yolo default; always-ask, always-ask-cached, write), `tools.approval.<tool>`, `bash.patterns`, `bash.allowCompoundCommands` (false), `bash.gitGuard` (false), `tools.restrictedFolders`, `toolInterceptor.*`, `bashInterceptor.*`, `computer.control` | Critical bash patterns force a prompt except in yolo | `bash.patterns` only tighten; approval mode and per-tool policy not stated as protected |
| Plugins and marketplaces | `omp plugin install|link|enable|disable`, `/marketplace add|install --scope project`, `marketplace.autoUpdate` | Plugins carry skills, hooks, tools, commands, rules, prompts, agents, MCP, LSP | Project-scope installs exist |
| Context files and rules | `AGENTS.md`, `CLAUDE.md`, `SYSTEM.md`, `SYSTEM_TEMPLATE.md`, `RULES.md` (always on), `rules/*.md|mdc`, `instructions/`, `contextFiles.extra`, `disabledProviders` for sources (`claude`, `codex`, `opencode`, `agents`, `agents-md`, `native`), `--no-context-files`, `--no-rules`, `--system-prompt(-template)`, `--append-system-prompt`, `NULL_PROMPT`, `personality` | One user file plus one project file per depth; `@` imports 5 hops; foreign project files read | Yes, wholly: these are repository files |
| Skills, commands, prompts | `.omp/skills`, `.omp/commands`, `.omp/prompts`, plus `.claude/…`, `.opencode/…`, `.agents/…`; `skills.*`, `--no-skills`, `--skills <globs>`, `enableSkillCommands`, `skillful` | Skill names and descriptions listed every request | Yes |
| MCP | `mcp.json` / `.mcp.json` (user and project), foreign MCP configs, `mcp.enableProjectConfig`, `mcp.allowedServers`, `--only-mcp`, per-agent `mcp`, timeouts | Project MCP read unless switched off | Yes unless `mcp.enableProjectConfig` off |
| Tools and output | Per-tool `*.enabled`, `--tools`, `--no-tools`, `tools.commands` (true), `tools.commandDocs`, `tools.intentTracing`, `read.defaultLimit` (300), `read.summarize.*` (on), `tools.artifactSpillThreshold` (50 KB), `tools.outputMaxColumns` (768), `shellMinimizer.*`, `spotlight.experiment.enabled` (off) | Spill to `local://` beyond 50 KB | Yes |
| Context budget | `compaction.*` (enabled, async, mid-turn, `methodOrder`, `thresholdPercent`, `thresholdTokens`, `modelThresholds`, `keepRecentTokens` 20,000, `autoContinue`), `extendedContext`, `providers.cacheRetention` (auto), `providers.cacheWarming` (idle) | Compaction on | Yes |
| Memory and learning | `memory.backend` (off), backend keys, `autolearn.enabled` (false) | Managed skills always discovered, writing gated | Yes |
| Secrets | `secrets.enabled` (`auto`; `on` scans env and `secrets.yml`), `secrets.yml` global and project, `eval.envPassthrough.*` | Static system prompt and tool definitions not redacted | Project `secrets.yml` adds entries |
| Cost and time | `session.warnCost`, `session.maxCost`, `--max-time` | Unset | Yes |
| Telemetry and outbound | `OTEL_EXPORTER_OTLP_*` (export only when set), `telemetry.otlpExportEnabled`, `dev.autoqa`, `spotlight.*`, `providers.webKeyless` (true), Daybreak (true), `update.auto` (false), `display.stepSummaries` (false), `--offline` ("not a network firewall") | Several outbound features on by default | Mostly yes |
| Headless and launch | `-p`, `--mode json|rpc|rpc-ui|acp`, `--output-schema`, `--session-id`, `--agent-name` (rule scoping), `--no-session`, `--prompt-cache-key` | `launch.persist` forced in print/RPC/ACP | n/a |
| UI | Themes, keybindings (`keybindings.yml`), status line, TUI settings | | Keybindings user only |
| Measuring | `omp config list --json --scope`, `omp config get` (with provenance), `omp toks` (offline token count), `/context`, `omp render-system` | | |

**Not documented in full** [SILENT]: `settings.md` says it "is not the complete schema"; `task.*`, `mcp.*`, `skills.*`, `contextFiles.*`, `telemetry.*`, `goal.*`, `loop.*` are deferred to `omp config list`. No managed or admin layer. Whether an agent with write access to `~/.omp/agent/config.yml` is addressed: not stated.

**Correction to [02](02-base-checklist-match.md) B4.** 02 says nothing stops a project loosening approval settings. That is true against the global file only; the documented precedence puts overlays (`--config`, `PI_CONFIG_FILES`) and runtime flags above the project, so an operator setting placed there outranks any project file [DOCS precedence]. B4 stays "Partly" because the overlay and its launcher must themselves be outside the agent's write reach, which omp does not provide.

---

## Part B. How TurboGoost could be configured on top (options, not a selection)

### B1. Where TurboGoost's own configuration lives
| Option | What it means | For | Against | Bears on |
|---|---|---|---|---|
| O1 Global file | Put settings in `~/.omp/agent/config.yml` | Simplest; omp's normal path | Outranked by every project file; writable by an agent on Jon's account [INF]; shared with Jon's other omp use | B4 weak |
| O2 Dedicated profile | `--profile turbogoost`: own settings, extensions, agents, MCP, sessions, auth | Separates TurboGoost from Jon's personal omp; one directory to protect | Profile files are still writable by the account [INF]; project files still outrank its global layer | B4 partial, 16.7 |
| O3 Overlay outside the repository | Launcher always passes `--config <operator.yml>` (or `PI_CONFIG_FILES`) | Outranks project files; strict loading (a missing or broken file stops omp); read-only to omp | Only as strong as the protection of the file and the launcher; needs a launcher | B4, 11.5, 11.7 |
| O4 Runtime only (SDK or launcher flags) | TurboGoost starts every session through the SDK (`createAgentSession`, `Settings.isolated`, `toolNames`, `restrictToolNames`, `systemPrompt`) or through `omp -p/--mode rpc` with flags | Highest precedence; no settings file for an agent to edit; fits "the fence sits outside" (B9, 7.3) | Couples TurboGoost's code to omp's SDK, which changes often (B15); flags may not cover every key | B4, B6, B9, 8.1 thin port |
| O5 A TurboGoost plugin | Extension plus agents, rules and MCP packaged as one plugin | Normal distribution route (npm, git, marketplace); easy to version | A plugin is code in omp's process with no sandbox; plugin location must be protected; does not by itself fix precedence | 16.1, 16.7 |
| O6 Combination | For example O4 or O3 for policy, O5 for behavior, O2 for separation | Each layer does one job | More parts to keep in step | 1.7 "simple and fast" tension |

[INF] The needs list asks for authority "in a place the agent cannot write" (11.5). omp's layers decide *precedence*, not *write protection*; protection would come from where the file lives and from operating-system permissions, which the agreed setup ("agents on Jon's machine, hooks only", D-14) does not otherwise provide. A `tool_call` hook (or `tools.restrictedFolders`, which prompts even in yolo and refuses headless) covering the profile and overlay paths is defence in depth, not a barrier, because hooks see arguments, not shell effects.

### B2. Locking what agents and projects could change (B4, B5, 8.5, 11.9)
Settings an operator layer or launcher could pin, as a hardening set [DOCS for each key; INF for the grouping]:
- Discovery: `--no-extensions` with `--trusted-extension <abs path>` for each TurboGoost extension; `mcp.enableProjectConfig: false`; `disabledProviders: [claude, codex, opencode, agents, agents-md]` (and `native` if project `.omp` should not contribute; note it does not suppress project `modelRoles`); `--no-skills` or `--skills <globs>`; `--no-rules` / `--no-context-files` if TurboGoost delivers its own rules.
- Approval: `tools.approvalMode` and `tools.approval.*` set in the overlay; `bash.patterns` deny list; `tools.restrictedFolders` for the protected set (Contract, acceptance store, harness config, profile and overlay paths, `.git`); `bash.gitGuard: true`.
- Agent-written stores: `memory.backend: off`, `autolearn.enabled: false` (both already default) (B7).
- Outbound: `providers.openai-codex.daybreak: false`, `providers.webKeyless`, `spotlight.experiment.enabled: false`, `dev.autoqa`, OTel endpoint only where wanted (D-117 open).
- Subagents: `task.maxRecursionDepth`, `task.isolation.*`, per-agent overrides.
- A start-up check (needs 8.5) could compare `omp config list --json` with provenance against the expected set [INF].

### B3. A small, measured starting load (B6, B16, 1.3, 5.14)
| Lever | Documented effect | Measured or not |
|---|---|---|
| Tool set (`toolNames` / `--tools`, agent `tools`) | Removes schemas from every request | [E] 19.4.11: default 31.5k chars (~7.9k tokens); 4 tools 17.3k; 2 tools 14.8k |
| Replace the system prompt (`systemPrompt`, `--system-prompt`, `NULL_PROMPT`, `SYSTEM.md`) | "a fixed string or array replaces all generated blocks" | [E] 4 tools plus a 1,200-char placeholder prompt: 7.6k chars (~1.9k tokens) |
| `tools.commands` (on) | Rarely used tools become bash commands, "instead of shipping their schemas on every request" | Not measured |
| `personality: none`, `includeModelInPrompt`, `tools.intentTracing`, `tools.commandDocs`, `includeWorkspaceTree` | Omit prompt blocks or schema fields | Not measured |
| Context files and RULES.md | Full text on every request | Size is whatever the repository holds |
| Skills listing | Name and description per skill, every request | Grows with installed skills |
| MCP | First line of each tool description until looked up | Not measured; docs conflict on deferred schemas |
| Memory | Up to ~5,000 (local, mnemopi) or ~15,000 (sharpshooter) tokens if on | Off by default |

[INF] The floor is most reliably held through the runtime or overlay layer (O4/O3), not the global file: a global setting can be outranked by a project file, and repository content (context files, skills, MCP, agents) adds to the load unless discovery is switched off. Re-measure on 19.5.1 before relying on the numbers (`omp toks`, `omp render-system`, or the earlier `measurement/` scripts).

### B4. Where TurboGoost's own behavior plugs in
| Need | omp configuration or code point | Option notes |
|---|---|---|
| Brief-only fresh context (B1, 5.2, 5.4) | SDK session with isolated settings and replaced prompt; or a task agent with `tools`, `skills`, `memory: false`, `--no-context-files` inherited | Task children still get RULES.md, skills and `local://` unless removed; SDK route is cleaner, task route cheaper to wire [INF] |
| Delivery manifest (5.6, B2) | `before_provider_request` sees the raw payload; `context` the messages | Check-only or rewrite; failure behaviour on throw not stated |
| Deterministic rule delivery (5.5, 5.7) | Options: TurboGoost extension injects by scope through `context` or `before_agent_start`; omp rulebook rules (globs advisory only); TTSR rules (pay only when triggered); RULES.md (always on) | omp's own rule features do not compute "mandatory set from scope"; TurboGoost would [INF] |
| Fail-closed gates (B3, 11.1) | `tool_call` (30 s, fails closed), `before_subagent_spawn`, `session_stop`; `toolInterceptor` pattern rules | Judge-backed interceptor rules fail open |
| Roles and ceilings (11.5) | Agent definitions in the profile or plugin, not the repository; `spawns` limits; `task.agentModelOverrides` | Project agent definitions can add roles unless discovery is narrowed |
| Models per role (B10, 7.17) | `modelRoles`, `task.agentModelOverrides`, `before_subagent_spawn` reroute, `retry.fallbackChains` | Account pools and subscription auth are omp-side |
| Compaction versus fresh contexts (5.2, 5.8) | `compaction.enabled`, `methodOrder`, thresholds; or keep sessions short and start fresh | The agreement says agents never choose what to keep (5.8); omp's compaction is harness-run, which fits, but a summary is still a lossy carry-over [INF] |
| Question channel (B12, 13.1) | `ask.enabled` with RPC UI forwarding | Headless has no answerer |
| Instrumentation (B8, 14.1) | Session JSONL, `--mode json`, RPC frames, OTel | No span schema documented |
| Cost caps (7.x budgets) | `session.maxCost`, `--max-time`, `task.*` limits | No per-subagent token cap |

### B5. Platform (16.2, B13; D-115 open)
Windows: native binary, PowerShell installer, omp's own bash engine on every OS, `PI_CONFIG_FILES` separator `;`, approval keys case-folded, compound-command allow only for POSIX shells. Config paths follow the user profile; whether ACLs protect them on Windows is not stated [SILENT].

---

## Part C. Optimizations: which configuration choices lower the cost of correct context, and what the research says
Measure agreed: per-request context size is the leading measure (1.3, [A] §11), judged by cost of correct context, never compressing away exceptions or dependencies (1.4, [A] §7).

| Choice | Expected effect | What the project's research says | Tension or risk |
|---|---|---|---|
| Restrict tools per role; replace the prompt | Cuts the always-on floor by about 75% in the measured case | [E MEASURED] `../base-harness-field-comparison/05` (31.5k to 7.6k chars); tool schemas were about half the default cost; Pi's default about 5.0k chars | Tool descriptions are omp's own and were not shortened; a too-small tool set raises tool-use errors (unmeasured) |
| Keep repository context files out, deliver only scoped mandatory rules | Removes generic overview text from every request | [E-M] Gloaguen et al. (arXiv 2602.11988): context files give no significant correctness gain and raise cost about 20% (LLM-written) or up to 19% (developer-written); recommend only non-standard practices (`../brownfield-and-cold-start/01-evidence.md`, `../gap-research/round2-a`) | Project-specific mandatory constraints are a different case [E-L]; the manifest must prove they arrived |
| Small always-on set, deterministic delivery by scope | Near-zero selection cost | [E medium] `../gap-research/00` Part 3 layer 1; rule bloat degrades compliance | Needs the scope predicate and working set (5.7) |
| Fresh, short contexts per step instead of long sessions | Avoids the "token snowball" and long-context decay | [E M-] SWE-Effi: input grows roughly linearly with calls, failures cost more (8.8M vs 1.8M tokens); long-context bug fixing: passing runs about 8.5k to 8.9k tokens, failing 15.6k to 17.6k, agentic success from short-context steps; Context Rot: accuracy falls with length in every experiment (`../semantic-organization-measures-and-pilot/01`) | Correlational; caps must be calibrated by intervention, not logs (same file) |
| Freeze the prompt and tool list per session, append-only history | Keeps the provider prompt cache warm | [E] brief 06 Facet A: cached reads about 10% of input price; caching cut agent cost 41 to 80%; changing tool definitions mid-session, timestamps in the prompt, and pruning old tool calls break the cache; a model switch rebuilds the prefix; subagents pay a cold start (`../briefs/topics/06-harness-model-interaction.md`) | Conflicts with dynamic tool activation (omp `tools.commands` discovery, Pi `setActiveTools`) and with mid-session rule injection; the leading measure is size, while cache is a price lever [INF] |
| `providers.cacheRetention` long, `cacheWarming` | Survives pauses | [E] 5-minute TTL expires on 17 to 27% of turns; 1-hour cache doubled routing savings (brief 06) | Cache warming sends background requests (cost); omp's `cache_warming_decision` hook can decide |
| Compaction timing | One compaction at a threshold, not repeated summaries | [E] CliffCompaction: up to 50% cost cut and higher Terminal-Bench score than auto-compaction (brief 06); "compaction is a cache event" | omp defaults to compaction on, async and mid-turn; the agreed model prefers fresh contexts (5.2) over carrying summaries |
| Spill large tool output to files, read on demand | Bounds per-result context | [DOCS] omp spills at 50 KB to `local://`; `read` pages at 300 lines and summarizes large code files | Summaries can hide the line that matters; measure recall |
| Subagent model per role (cheap model for scouting) | Lower unit cost | [E weak] small-model routing helps discovery, no evidence for selecting mandatory constraints (`../gap-research/00` layer 6); upward switches never break even (brief 06) | Omission risk; judge by accepted outcomes per total cost |
| Memory off | No background injection (up to 15k tokens for sharpshooter) | [DOCS] default off | Durable knowledge then has to come from TurboGoost's records (4.x) |
| Escalate on executable signals, not judge scores | Spend strong-model tokens only on proven failures | [E medium] `../gap-research/00` layer 7 | Weak tests |
| Pull-based discovery with optional structural map | Pay per use | [E medium, mixed] layer 5; code-map work in `../naming-hierarchy-and-code-maps/` (graphify question is in its own thread) | Missed dependencies; measure locate cost (H13, H14) |

[INF] Reading across: the configuration choices with the strongest support are the ones that remove text from every request (tools, prompt, context files, memory) and keep contexts short; the cache evidence argues for keeping whatever remains stable within a session. Those two pull against dynamic loading of tools and rules mid-session, which is the main open optimization tension for an omp configuration. None of it is measured on TurboGoost; "no pilot yet" (D-18) stands, so these stay expectations.

## Part D. What would settle the open points (cheapest first, not run)
1. Re-measure the floor on 19.5.1 for the hardening set in B2 (`omp toks` / `render-system` or the existing scripts): closes B16 for this version.
2. Read the source for which settings keys a project file can set over an overlay, and whether `enabledExtensions` in a project can re-enable an overlay-disabled extension.
3. Measure cache hit rate with and without `tools.commands` discovery over a scripted session.
4. Check what a task child receives under the hardening set (capture its first request).
5. Confirm how Windows permissions protect a profile and overlay path (if D-115 makes Windows in scope).
