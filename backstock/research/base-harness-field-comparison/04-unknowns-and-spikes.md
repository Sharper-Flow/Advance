# 04. Unknowns and cheapest ways to settle them

Spike IDs are referenced from 02 and 03. None has been run. Items that need running a harness against a stub model endpoint need Jon's approval in this environment (a previous attempt was blocked by the permission check).

| ID | Unknown | Why it matters | Cheapest resolution | Needs approval? |
|---|---|---|---|---|
| S1 | **Partly done:** first-request capture now exists for opencode, CodeWhale, Goose, Cline (see 03). Still open: Code Mode on/off for opencode, Pi and omp via their CLIs, configured/project-loaded cases | Baseline cost for four of six candidates is missing | Run each against a local stub model endpoint that records the first request body; or write a test in each repo that dumps its tool definitions (opencode has `toolDefinitions` test helpers in `packages/core/test/lib/tool.ts`) | Stub route: yes. Test-helper route: no, but more effort |
| S2 | omp baseline with a TurboGoost-style restricted tool set, and with a model configured | Does breadth cost disappear when scoped? | Re-run `measurement/omp-baseline.ts` with tool restriction options and a configured model | No (model-free) |
| S3 | Do Pi extensions load and behave under omp, and vice versa (compat shim fidelity)? | Tests "Pi core extensibility" reason | Take 2-3 extensions from `earendil-works/pi` examples and load them in omp; list failures | No |
| S4 | Fail-closed behavior of Pi's `tool_call` handler on throw/timeout; whether sub-agent children inherit extensions | Enforcement design | Read `extensions/runner` source in Pi; one test extension that throws | No |
| S5 | Goose: does a blocking `PreToolUse` hook apply to sub-agent calls; effect of `on_failure` default | Fail-open default is a risk | Read hook dispatch in `crates/goose/src/hooks`; test | No |
| S6 | CodeWhale: does the sandbox enforce what the docs claim, on Linux with bwrap; plugin trust model | Only candidate with sandbox | Run its sandbox self-check (`doctor` per INSTALL.md) in a container | Likely (runs a binary) |
| S7 | Cline: sub-agent hook inheritance, project trust, sandboxing | Largely unread | Read SDK source for `beforeTool` dispatch and agent teams | No |
| S8 | omp: which agent-callable context tools (`checkpoint`, `rewind`, `new_context`, `context_notes`, `learn`, `manage_skill`) are enabled by default; can all be disabled | Promotion-boundary and "agents don't choose what to keep" principle | Read `tools/registry.ts` gating and defaults; list tools from the SDK session with each setting | No |
| S9 | Tamper resistance of operator-level policy against an agent with project write access (opencode policies, omp operator grants, Pi trust file, CodeWhale overlay) | R9 | Threat-model test per harness | Yes if it runs an agent |
| S10 | Stability: changelog breaking-change rate per harness over six months | R10 | Read CHANGELOGs | No |
| S11 | Candidates excluded unread (OpenHands, Open Interpreter, Kilo) | Field completeness | Read their extension and enforcement docs, same template | No |
| S12 | How opencode 2.x is distributed (npm `opencode-ai` `latest` was 1.19.6) | Dependency risk | Check releases/install docs | No |

What I verified versus inferred is marked per cell in 02 and 03 (SOURCE, DOCS, MEASURED, SECONDARY, INFERENCE, UNKNOWN).
