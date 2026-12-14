# Pi package audit (packages from pi.dev judged for TurboGoost), started 2026-12-12

External research only. **Not agreements, not a selection.** Every verdict is a recommendation with evidence for Jon to decide on. omp.sh stays a working assumption, not a commitment [A §11].

**Asked for by Jon, 2026-12-12** (cmsg_01NLY134FkEfRrBkaroxA9bgMutknTTnRJx6kW9uotsZzw), verbatim: "im going to rip a bunch of additional pi packages at you. You need to have each one audited to see if they are (in order, plus whatever you come up with or refine this list)" followed by his five tests (below). Follow-up the same day (cmsg_01NLY134FkEfRrBkaroxA9bg5J84EyJmYrr7Tje8h4rog8): "Once we audit each individually, we have to also audit from an architectural perspective of if they match with what we want to do and how we want to best do it".

**Reusable.** More batches will arrive. Add one entry per package to a new batch file using the entry template in section 4, add its row to the table in section 3, and re-run the architectural pass (file 02) for anything that changes the set.

## 1. Files
| File | Contents |
|---|---|
| [01-batch-1-2026-12-12.md](01-batch-1-2026-12-12.md) | Twelve packages, one entry each, plus the codegraph pair and the graphify trio compared |
| [02-architectural-pass-2026-12-12.md](02-architectural-pass-2026-12-12.md) | Jon's second pass: how the packages fit the design (layers, sixteen pieces, agreements) and each other, as a set |
| [measurement/omp-load-probe.ts](measurement/omp-load-probe.ts) | The script that loaded each package into omp 19.5.1 through its SDK (no model call) |
| [measurement/omp-load-probe-results.txt](measurement/omp-load-probe-results.txt) | Raw results: load errors, tool count, system-prompt size before and after `before_agent_start` |

## 2. The rubric
Jon's five tests come first, in his order and his words (T1 to T5). My additions (X1 to X7) are marked as mine; Jon can strike or reorder them.

| # | Test | Whose |
|---|---|---|
| T1 | "needed and not already included or overlapping with something omp.sh has unless its a CLEAR upgrade." | Jon |
| T2 | "a good idea that builds towards this projects goals" | Jon |
| T3 | "an optimized and ideal and best-in-class implementation that can't be easily beat." | Jon |
| T4 | "Adds more than it costs." | Jon |
| T5 | "It might be something we take inspiration from and build our own instead of accepting the downsides of the package." | Jon |
| X1 | **Loads on omp at all.** Measured where possible (SDK load, section 3), otherwise read from source against omp's compatibility rules (omp inventory 05). A package that does not load is at best T5 | mine |
| X2 | **Always-on cost.** Characters it adds to every request (system prompt, tool listings) versus per-use cost; judged by the cost of correct context [A §7, §11] | mine |
| X3 | **Fence safety.** Does it write config, install or upgrade code, change the toolchain, or sit where the fence should be (D5, D16, B4, B7, B15)? | mine |
| X4 | **Data egress.** What leaves the machine, by default (needs §19 lists this as uncovered and Jon's to answer) | mine |
| X5 | **Maintenance and churn.** Release rate, last change, authors, pinning (B15) | mine |
| X6 | **Fit with the agreements.** Just-in-time ephemeral context, fresh contexts, harness-first delivery, deterministic mandatory set with manifest, no silent override, promotion gate | mine |
| X7 | **Who calls it.** Agent-optional tool versus harness-called engine. Agents used an optional graph tool 42% of the time in the one study we have [E-L, semantic-graph-retrieval]; harness-called engines avoid that | mine |

**Verdict scale (a recommendation, not a decision):** *Trial* (worth a measured trial on omp, pinned), *Mine for ideas* (T5: take the idea, build our own), *Domain pack* (useful only for some repositories, opt-in), *Pass* (no case for TurboGoost).

**Labels:** [READ] read in source or docs; [RUN] measured here; [VENDOR] the package's own claim; [I] my inference; [A], [P], [E] as in core.

## 3. Verdicts so far
Measured on omp 19.5.1 via its SDK, `disableExtensionDiscovery: true`, no model call. Baseline: 11 active tools, 18,265 schema characters, 15,239 system-prompt characters. "Per request" is what `before_agent_start` added, plus any growth of the base prompt (skill and discoverable-tool listings). Characters, not tokens (about 4 characters per token).

| Package | Loads on omp [RUN] | Added per request [RUN] | Verdict | One line |
|---|---|---|---|---|
| billion-context | Not run (patches `fetch`, spawns a proxy, auto-updates) | Not measured; 5 tools injected [READ] | **Pass**; mine for ideas | Model-driven compression of one long live context, the opposite of the agreed fresh-context design |
| pi-mcp-adapter | **No** (pi-tui import) | n/a | **Mine for ideas** | omp already has lazy MCP, idle stop and first-line descriptions; `extract` and saved script tools are the ideas |
| modern-web-guidance | Skills only; not loaded by the probe | Skill listing only [I] | **Domain pack**, pinned, telemetry off | Good curated web guidance; calls `npx …@latest` each time and sends search text to Google by default |
| openwiki | Not run (omp route is MCP plus skill) | 10 MCP tools, first line each on omp [READ, DOCS] | **Mine for ideas** | Claims tied to source evidence with drift detection is the idea; generation costs model tokens, telemetry on |
| @dietrichgebert/ponytail | **Yes** | 4,723 chars (1,864 base + 2,859 injected) | **Mine for ideas** (as a rule, not a package) | The content matches "simple and fast is best"; the delivery bypasses our manifest |
| pi-rtk-optimizer | **No** (pi-tui import) | n/a | **Mine for ideas** | Semantic compaction of test, build and git output in `tool_result`; stale since July |
| @quintinshaw/pi-dynamic-workflows | **No** (pi-tui import) | n/a (about 5,000 bytes on Pi [VENDOR]) | **Mine for ideas**, strongest in batch | Generated JS orchestration per request; overlaps omp's `eval` agent(), workpool(), judge() |
| @bopstack/pi-codegraph | **Yes** | 2,427 chars (215 base + 2,212 injected) | **Trial** as an engine, not as a tool | One action tool over CodeGraph; better of the two codegraph wrappers |
| @vndv/pi-codegraph | Only when given the file path; the manifest's directory form was not picked up | 1,342 chars (601 base + 741 injected) | **Pass** (prefer bopstack) | Eight tools; starts a fresh CodeGraph MCP process per call |
| @gaodes/pi-graphify | **No** (pi-tui import) | n/a | **Pass**; mine for ideas | Eleven tools, agent can upgrade the Python CLI, LLM extraction defaults to DeepSeek; its harness-first "auto-context" is the idea |
| graphify-pi | Only when given the file path | 0 without a graph (495 base from its skill) | **Pass** | Stale (targets graphify 0.5.x; graphify is at 0.9.x); graph-freshness reminders are the idea |
| @patimweb/pi-mindplace | **Yes** | 1,309 chars without a graph; with one, instructions plus a repo map capped at about 1,500 tokens [READ] | **Mine for ideas** (closest to our P2) | Local, model-free, TypeScript, budgeted query; but always-on map and "Do NOT read source files" steering |

**Standing answers from Jon that apply to every batch** (cmsg_01NLY134FkEfRrBkaroxA9bg2oqqbUgtFF9Qauhbi6Ztv2, principles §13): telemetry off where possible; outside providers acceptable; keep prompt size as small as possible (prompt ownership itself undecided); extend omp `eval` before adding a Pi package; UI usually lives in a separate repository. Details: [02](02-architectural-pass-2026-12-12.md) section 7.

## 4. Entry template (copy for each new package)
```
## N. <package> (<version>, <date read>)
Links: pi.dev page; npm; source repository (commit or date read)
**What it is** [READ]: one paragraph.
**How it is built** [READ]: entry points, hooks, tools, runtime, dependencies, size.
**What it adds to every request** [RUN or READ]: tools, prompt text, hooks; per-use cost.
**Maintenance** [READ]: versions, last change, authors, licence.
**Data that leaves the machine** [READ]: by default, and how to turn it off.
**On omp** [RUN or I]: loads or not, and why; Pi-only APIs used.
**Overlap with omp** [DOCS]: what omp already has.
**Tests:** T1 … T5, X1 … X7, each one line.
**Verdict (recommendation):** Trial / Mine for ideas / Domain pack / Pass, with the tradeoff.
**Not checked:** what was not run or read.
```
