# 04. What omp's documentation is silent or vague on, where pages conflict, and what could not be reached

Date 2026-12-12, omp 19.5.1. Consolidated from the "Silent or vague" and "Not reachable" sections of every file in [reading-notes/](reading-notes/). A gap in the docs is not a gap in omp; source code may answer it (not read in this round, except where earlier rounds did).

## Silent (a harness builder would want these, the docs do not say)
**Context and cost**
1. No token count for the default system prompt, the always-on blocks, or tool schemas; no figure for `tools.commands` savings. (Earlier round measured 19.4.11, see 02 B16.)
2. No size cap on context files or RULES.md.
3. How "discoverable" tools are surfaced to the model (lookup mechanism, cost) is not defined.
4. Whether MCP tool schemas go to the provider as full tool definitions or only as a catalog.
5. Which built-in tools a child gets when an agent omits `tools`.
6. Template variables for `--system-prompt-template`.

**Hooks**
7. Whether `context`, `before_agent_start`, `before_provider_request`, `assistant_message`, compaction hooks fire inside subagents.
8. Failure policy (open or closed) for every handler except `tool_call` (closed) and shutdown (open); `before_provider_request` and `before_subagent_spawn` behavior on throw or timeout.
9. Ordering across multiple extensions beyond registration order; full `ExtensionEvent` payload shapes; `pi.events` shared bus names.

**Governance and trust**
10. Whether a project config can loosen `tools.approvalMode` or `tools.approval.*` over the operator (only a short list of keys is stated as protected; the example shows loosening).
11. No managed or admin settings layer; tamper resistance of `~/.omp/agent/config.yml` against an agent with write access.
12. No plugin signing or verification; no per-extension resource limits; whether Claude Code shell hooks inside imported plugins run.
13. Why `memory_edit` and `retain` are approval tier "read".

**Subagents, budgets, cost**
14. No per-subagent token or cost cap (only soft request budget, wall clock, session `--max-cost`).
15. How `async.maxJobs` and `task.maxConcurrency` interact.
16. Where per-subagent cost totals are stored and aggregated.

**Observability**
17. No OTel span or attribute schema; `/trace` format undocumented.
18. Bash-originated file changes are not journaled (edit-tool writes are).

**Durability and operations**
19. Session writes are not fsynced (stated); remote storage backends mentioned but not configured.
20. The omp daemon (MCP hosting, session leases) has no lifecycle or management page; `o2ctl services` unexplained.
21. Memory backend storage paths and formats (Sharpshooter, Mnemopi DB, embedding model).
22. Collab and Tern protocols; self-hosting a relay.
23. `/schedule` has no unattended runner; goal auto-continue not available in `-p`; plan/loop modes TUI-only.

**Platform**
24. No single statement of Windows support level or list of Windows gaps; no minimum Windows version or ConPTY build.
25. ovnfs on Windows; Windows behavior of context-file discovery (case, home boundaries), Sharpshooter/Mnemopi IPC, `pi.exec` shell.

**Lineage**
26. Which parts came from upstream Pi versus omp additions is never itemized.

## Conflicts between pages
- Whether AGENTS.md reaches subagents: omp.sh/docs/subagents ("your project's context files") vs `docs/context-files.md` and omp.sh/docs/context-files ("Subagents do not receive AGENTS.md").
- MCP: deferred tools exist ("Cached definitions may be returned as deferred tools") vs "There are no deferred or cached tool handles"; tool name format `mcp__<server>_<tool>` vs `mcp__<server>__<tool>`; `OMP_MCP_TIMEOUT_MS` 30,000 vs a 10-minute tool-call default; elicitation listed in places while only `roots` is declared.
- Memory backend list differs between the coding-agent README (3) and root README / docs.
- TTSR expanded as "time-traveling stream rules" (README) vs "too-short response" (`docs/skills/authoring-hooks.md`).
- In-process utility count 46 / 58 / 67.
- `before_agent_start` return shape `{message}` (catalog) vs `{systemPrompt}` (example).
- `plan.autosave` default false in the table, true in the YAML example.
- vLLM "built in" (providers) vs "not probed automatically" (custom-models).
- Command precedence: built-ins always win vs `/review`, `/init` replaceable.
- Recommended install: bun (landing) vs standalone binary (docs).
- `task-follow-up.md` template calls isolated runs non-resumable, contradicting the lifecycle doc (the doc admits this).
- The extensions examples README lists four files that do not exist and links a broken path.
- ERRATA-GPT5-HARMONY.md refers to sections it does not contain.

## Not reachable or not read
- **omp.sh live site**: blocked for `curl` by this session's network allowlist; the site's page sources were read from `site/src/routes/docs/pages/*.mdx` at the same commit (the site is built from them per `site/README.md`). One reader fetched `omp.sh/llms.txt` through WebFetch successfully. [INF] The live site may lag or lead the commit by hours.
- **GitHub contents and releases API** for pi-mono was refused in one reader's session; raw.githubusercontent.com and npm were used instead.
- npm download counts were blocked.
- Not fetched: `skills.omp.sh`, `live.omp.sh`, `my.omp.sh`, stencil.so/tern, Hindsight server docs, the ACP and MCP specs, the MCP config JSON Schema, `rpc-wire.schema.json` (in the repo, not opened).
- No docs page exists for: the daemon, ovnfs, Spotlight, `omp images`, `omp tiny-models`, `omp ps` / services, the eval kernel API, the `browser`/`computer` object APIs (examples only), the `workflowz` API, binary-analysis usage, `generate_image` details.
- Changelog history before 19.2.1 is not in the repo file; recovered from npm package files and read for Breaking/Removed only.
- Skimmed rather than read row by row: the provider-quirks catalog sections beyond transports, Copilot, OpenRouter and catalog routes; the model-native format details in `docs/toolconv/`; the provider API-key table in `docs/environment-variables.md`.
