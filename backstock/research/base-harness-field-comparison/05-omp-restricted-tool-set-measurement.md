# 05. omp baseline with a restricted tool set (spike S2, done)

Date 2026-12-11. Closes S2 in [04-unknowns-and-spikes.md](04-unknowns-and-spikes.md). Same method as 03: call omp's own session-construction code and count characters of the system prompt plus tool schemas (name, description, parameters JSON). **No model call, no provider, empty project, extension discovery off, isolated HOME.** `@oh-my-pi/pi-coding-agent` 19.4.11 from npm (the same version as 03). Scripts: `measurement/omp-restricted/`. Grade: **MEASURED**. Tokens use the same rough 4 characters per token as 03, so token figures are estimates within tens of percent.

| Configuration | System prompt chars | Tools | Tool schema chars | Total chars | About tokens |
|---|---:|---:|---:|---:|---:|
| Default (reproduces 03) | 15,418 | 11 | 16,113 | 31,531 | 7.9k |
| `toolNames: [read, edit, write, bash]` | 10,953 | 4 | 6,383 | 17,336 | 4.3k |
| `toolNames: [read, bash]` | 10,810 | 2 | 3,996 | 14,806 | 3.7k |
| `toolNames: []` (a 197-char `report_issue` tool still appears) | 11,281 | 1 | 197 | 11,478 | 2.9k |
| `toolNames: [read, edit, write, bash]` plus `systemPrompt: [1,200-char placeholder]` | 1,204 | 4 | 6,383 | 7,587 | 1.9k |
| `toolNames: [read, bash]` plus the same custom prompt | 1,204 | 2 | 3,996 | 5,200 | 1.3k |

For comparison from 03: Pi default about 5.0k chars (1.2k tokens).

## What it shows
- **Tool restriction works** through the session option `toolNames` and cuts the default by about 45% (4 tools) because tool schemas are about half the default cost. The built-in system prompt shrinks only a little (15.4k to 10.9k), because most of it is runtime and internal-URL text that stays.
- **Replacing the generated system prompt** with a fixed string (`systemPrompt` option, source `sdk.ts` around lines 4827 to 4833: "a fixed string or array replaces all generated blocks") brings the floor to the tool schemas plus whatever TurboGoost supplies: about 7.6k chars (1.9k tokens) with four tools, in the same range as Pi's default.
- **Caveats.** (1) The 1,200-char prompt is a placeholder, not a TurboGoost prompt. (2) A fixed prompt replaces *all* generated blocks, which may include project-context and rules blocks; what a real TurboGoost session would re-add (brief, mandatory set) is not measured. (3) No provider-specific wrapping is included. (4) Tool descriptions are omp's own and were not shortened; whether they can be overridden was not checked. (5) The empty-project, extension-discovery-off conditions exclude any extension, MCP, skill or memory additions. (6) Only the first request is covered, not growth over a session.

Unknowns still open from 04: S8 (which agent-callable context tools are on by default; the `none` row shows only `report_issue` remains once tools are named), S3 to S7, S9 to S12.
