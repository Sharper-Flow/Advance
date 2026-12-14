# 03. Baseline context cost, and Jon's reasons for omp tested

## Part A. Baseline context cost

Round 1 left this unmeasured because a live capture was blocked by the environment's permission check. I first used a model-free method (below), then, after Jon approved running the harnesses, captured real first requests for four more. The model-free method: call each harness's **own prompt-building and tool-definition code** and count the output. That gives exact character counts of what the harness would put in the system prompt and tool list. It is **not** a provider request capture: provider-specific wrapping, model-family prompt variants, and any per-request additions are not included.

### Measured (MEASURED; scripts and rendered prompts in `measurement/`)

| Harness (version) | System prompt chars | Tool schemas (name+description+parameters JSON) | Total chars | About tokens at 4 chars/token |
|---|---:|---:|---:|---:|
| **Pi** 1.9.1, default tool set (read, bash, edit, write), empty project | 2,244 | 2,712 (read 653, bash 512, edit 1,148, write 399) | **4,956** | about 1.2k |
| Pi with 7 tools (adds grep, find, ls) | n/m | 4,865 | n/m | n/m |
| **omp** 19.4.11, SDK `createAgentSession` with extension discovery off, isolated HOME, empty project, no model configured, 11 default tools | 15,418 | 16,113 (read 1,583; bash 2,548; edit 2,014; eval 3,176; glob 582; grep 466; task 2,289; wait 1,451; todo 1,478; web_search 288; write 238) | **31,531** | about 7.9k |

Ratio omp to Pi in this measurement: about 6.4x total, 6.9x system prompt, 5.9x tool schemas. The 4 chars/token conversion is a rough rule; the real figure depends on the model's tokenizer and is likely within tens of percent, not an order of magnitude.

### Live capture, added after Jon approved running the harnesses (MEASURED)

Method: each harness was run once from its own build or release against a local stub OpenAI-compatible endpoint that records request bodies and answers "ok". I counted the system/developer message and the `tools` array of the main request (title-generation side requests excluded). Stub scripts are in `measurement/`; captured bodies are in `measurement/*-captured-requests.jsonl` (Cline: first request only). The model id was `mock-model`, so any model-family prompt variants did not apply.

| Harness (version, how run) | System chars | Tools (count, chars) | Total chars | About tokens at 4 chars/token | Notes |
|---|---:|---|---:|---:|---|
| opencode 2.5.1 (built from source, `run`) | 14,663 | 5 (cancel, question, skill, subagent, execute): 7,950 | **22,613** | about 5.7k | Code Mode: built-ins are reached through `execute`; the system prompt is larger than the 1.1 KB template, so it includes a catalog or other injected text (not itemized) |
| Cline CLI 3.0.76 (npm, `--yolo`) | 4,508 | 4 (read_files, run_commands, editor, submit_and_exit): 8,548 | **13,056** | about 3.3k | Looped about 1,470 requests because the stub never called `submit_and_exit`; I stopped it |
| Goose 1.63.0 (release binary, `run -t`) | 4,262 | 17 (shell, edit, write, tree, analyze, delegate, load_skill, extensionmanager__*, apps__*...): 13,506 | **17,768** | about 4.4k | Default built-in extensions; docs advise under 25 tools |
| CodeWhale 0.10.5 (release binary, checksum verified, `exec`) | 4,592 | 12 (agent, edit, read, write, grep_files, execute_tools...): 26,423 | **31,015** | about 7.8k | Plus 3,940 chars in non-system messages (extra context) |
| omp 19.4.11 (SDK session, library call, not a request capture) | 15,418 | 11: 16,113 | **31,531** | about 7.9k | Earlier method; conditions below |
| Pi 1.9.1 (library call, not a request capture) | 2,244 | 4: 2,712 | **4,956** | about 1.2k | Pi's own CLI hung under the stub in one attempt (cause not investigated), so Pi and omp stay on the library method |

Reading across methods: library-call and request-capture numbers should be close for the same harness but I did not verify that for Pi or omp. Ranking by this measurement only (not a recommendation): Pi 5.0k, Cline 13.1k, Goose 17.8k, opencode 22.6k, CodeWhale 31.0k, omp 31.5k chars. All are defaults; configuration changes each.

Two incidental findings from the runs: CodeWhale prints "policy only; no execution sandbox available" on this container (no bubblewrap installed), so its sandbox is only active where the backend is present; and it enables usage telemetry by default (aggregate counts, "no content or IP" per its own notice; the delivery attempt was blocked by this container's proxy).

### Not captured

| Harness | Status |
|---|---|
| Concord on top of any host | Adapter manifest 21,252 bytes JSON for 7 tools; primary role prompt about 1,900 words; not captured as sent |
| Any harness with project context, MCP, rules, memory, or extensions | Not measured |

### What the baseline figures do and do not mean

- They are *floors with default settings*, before project context files, memory/skills injection, MCP servers, rules, or extension-added tools and sections. omp's memory is off by default; if the Sharpshooter backend is enabled, its injection cap is 15,000 tokens by default [DOCS].
- omp can restrict tools per agent or per run (agent frontmatter `tools`, session tool restriction) [DOCS/SOURCE], so the 11-tool figure is not a fixed cost of using omp; what a TurboGoost-style setup would load is a configuration choice. I did not measure a restricted omp configuration (04, S2).
- Prompt caching can make a large static prefix cheaper per turn on providers that support it; cost then depends on cache hit rates, which I did not measure. omp has cache-warming events and economics in its extension API [DOCS], which suggests the maintainers treat this as a live concern.
- Pi's small footprint is by design: its own prompt says "Additional tools may be available" and sub-agents, permissions and plan mode are left out.

## Part B. Jon's two stated reasons for leaning omp, tested

The lean is Jon's preference; this tests the reasons, it does not argue for or against.

### Reason 1: "extensive tool use"

- **Supported:** omp's registry contains about 30 built-in tools (including ast_grep, ast_edit, eval, lsp, github, gitlab, memory, checkpoint/rewind/new_context/context_notes, task, todo, learn, manage_skill) and 116 tool prompt files in source [SOURCE `tools/registry.ts`, `prompts/tools/`]. That is substantially more built-in capability than Pi (4 default tools, 7 available), opencode (see 02), or Goose/Cline (which lean on MCP).
- **Measured cost:** the default 11-tool set plus prompt is about 6x Pi's baseline (Part A). TurboGoost's agreed north star is minimal, just-in-time context [AGREED section 7]. Breadth that is available but not loaded costs nothing per request; breadth that is loaded by default does. Whether omp's tools can be cleanly scoped per task at low cost is the relevant question and is only partly verified (per-agent `tools`/`mcp`/`skills` narrowing exists in docs).
- **Governance angle:** several omp built-ins are agent-written durable stores or agent-managed context (`learn`, `manage_skill`, memory backends, `context_notes`, `checkpoint`/`rewind`). They are gated by settings (memory off, autolearn off by default), but each is a potential promotion path that bypasses a reviewed boundary unless switched off or wrapped [AGREED section 6]. Breadth therefore comes with a configuration surface that a promotion-boundary design would have to govern.
- **Alternative route to the same breadth:** opencode and Pi reach breadth through MCP/plugins and Code Mode; goose through MCP extensions. Whether that is equivalent for TurboGoost's purposes is not established.

### Reason 2: "extensibility via its Pi core"

- **Fact:** omp is a **fork** of Pi (README: "Fork of Pi by @mariozechner"; "Originally built on ... Pi"), not a layer over a shared core. Pi has since moved to a different organisation (`earendil-works/pi`, packages `@earendil-works/*`) and 1.9.1 [SOURCE/npm]. omp's extension loader contains a compatibility shim that rewrites legacy Pi package specifiers (`@mariozechner/*`, `@earendil-works/*`) onto omp's bundled copies [DOCS `extension-loading.md`, `custom-tools.md`; SOURCE `legacy-pi-compat.ts`]. So Pi-style extensions are intended to load in omp. **Verified:** the shim exists. **Not verified:** behavioral compatibility, which Pi 1.9.x extensions load and work under omp 19.x, or the reverse.
- **Divergence evidence:** features Pi has that omp lacks, or has differently: Pi's project-trust gate (omp: `isProjectTrusted()` always true); Pi's `mcp`, `codemode`, `durable` and `telemetry` packages (omp has its own MCP, eval and OTLP); Pi's extension event `project_trust`. Features omp adds: sub-agents, permission/approval system, rules/TTSR, memory backends, many tools. omp docs also record a breaking TUI package rename (`extensions.md` line 1704). [SOURCE/DOCS]
- **Reading of the reason:** "Pi core extensibility" is true of Pi itself (typed extension events, `tool_call` blocking, package distribution, SDK/RPC/JSON modes) and, in a superset form, of omp. The reason does not by itself favor omp over Pi; it favors the Pi family. What omp adds on top is batteries, at the cost shown in Part A and in a weaker project-trust posture. [INFERENCE]
- **An option the evidence surfaces, not a recommendation:** Pi's own security doc tells operators to rely on containment because Pi has no permission system, and it deliberately omits sub-agents. A design that intends to supply its own enforcement, delegation and context orchestration (as TurboGoost's principles imply for context) would be comparing "build on a minimal core" with "adopt a batteries-included fork". Which is better depends on how much of omp's built-in sub-agent/permission/rules machinery TurboGoost would use versus replace. That is Jon's call and is not decided here.

### Two checks on omp versus opencode v2 specifically (as asked)

- Both give in-process blocking hooks. omp's child sessions rebind parent extensions (source comment); opencode child sessions share one plugin runtime (inferred, not run). omp's block hooks are documented fail-closed and also cover `session_stop` and `before_subagent_spawn`; opencode's only failing hook is tool `execute.before`, with a stronger declarative **policy layer** that repo config cannot override (omp defaults to yolo and has no equivalent precedence layer in the docs read).
- Baseline: omp measured about 31.5k chars; opencode only partly known (system prompt small, tool cost unmeasured). **Do not read the omp number as "worse than opencode"**: the comparison is missing its other half.

## Caveats

- Measurement conditions for omp: SDK default session built with `disableExtensionDiscovery`, HOME pointed at an empty directory, empty project, no provider configured. A real configured session may enable or hide tools by model or settings, and omp's MCP/skills/rules/context files would add to it.
- Measurements were taken on 2026-12-11 on the commits listed in the README; re-run `measurement/` scripts to refresh.
- Character counts are exact for what the code produced; token counts are estimates.
