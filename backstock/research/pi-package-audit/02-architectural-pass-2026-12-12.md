# Architectural pass over batch 1, 2026-12-12

Asked for by Jon, verbatim: "Once we audit each individually, we have to also audit from an architectural perspective of if they match with what we want to do and how we want to best do it" (cmsg_01NLY134FkEfRrBkaroxA9bg5J84EyJmYrr7Tje8h4rog8).

External research and inference; recommendations only, nothing selected. Reference used: the agreements (`core/agreements/principles-and-decisions.md`, via agreements-at-a-glance), the architecture map at a glance (layers L1 to L6), the sixteen-piece working skeleton D1 to D16 (`core/proposals/recommended-design-proposal-v0.1.md`), the needs inventory and checklist B1 to B16, the code-map proposal, and the dynamic code-as-orchestration proposal. Per-package evidence: [01](01-batch-1-2026-12-12.md).

## 1. The answer in one screen
1. **None of the twelve fits TurboGoost as shipped; four carry ideas worth building on** (dynamic-workflows, mindplace, openwiki's claims, ponytail's text), **one is worth a trial as an engine** (CodeGraph via bopstack), and one is a domain pack for web repositories (modern-web-guidance). [I]
2. **The main architectural mismatch is shared, not per package.** Every package that loads on omp works by adding its own text to the system prompt in `before_agent_start` and telling the agent to use it first. TurboGoost's design has the harness compute and deliver what the agent needs, deterministically and with a manifest (D4, D6, needs 5.4 to 5.7). A package that writes into the prompt is outside that delivery, unaccounted for and uncapped. [I from A, RUN]
3. **Taken together they would contradict each other in the prompt.** Measured or read directives from this batch: "Do NOT read source files before the graph is built" (mindplace), "Only use grep/read after CodeGraph is insufficient" (vndv), "Use `codegraph` with `action: \"explore\"` first" (bopstack), "MANDATORY: Execute FIRST for all HTML/CSS and clientside JS tasks" (modern-web-guidance), "Before answering architecture or codebase questions, read [the graph] first" (graphify-pi). Three code-navigation packages would each claim first call. Nothing arbitrates; the agreed rule is that conflicts are resolved by explicit priority and escalated, never silently (D10). [READ, A]
4. **Stacked, the loadable ones add about 60% to omp's floor.** ponytail 4,723 + bopstack 2,427 + mindplace with a graph about 7,100 + modern-web listing about 1,000 + dynamic-workflows about 5,000 if ported ≈ 20,000 characters ≈ 5,000 tokens on every request, against a measured default floor of about 8,400 tokens (33,500 characters) on the same omp. [RUN for the parts measured, I for the sum]
5. **Half of what was run does not load on omp.** Four of nine failed on `pi-tui` imports and two loaded only when pointed at the file. "omp.sh is based on pi so we can use pi extensions/plugins" (Jon) holds for small extensions that use only the shared surface; the larger, better-engineered packages here are the ones that fail. [RUN]
6. **What the batch argues for building, all small, all on omp's surface:** a harness-called code map with capped answers (code-map P2 or P3), a `tool_result` compactor, a route library with journaled resume on omp's `eval`, and rule records for lean-change behaviour. Section 5.

## 2. Where each package lands in the design
| Package | Layer | Pieces it touches | Fits | Conflicts |
|---|---|---|---|---|
| billion-context | L4 context | D6 fresh contexts; needs 5.2, 5.8 | Cost focus | **Directly opposes** "no reliance on selective erasure of a live context" and "Agents never decide which old transcript segments to keep" [A §7]; self-updating proxy in the model path (D16, B15) |
| pi-mcp-adapter | L4, runtime | D12 discovery, 5.13 two-action surface | One proxy tool; lazy servers | Duplicates omp MCP; writes host settings; does not load |
| modern-web-guidance | L3 records, L4 | D2 strength, D3 scope, D12 | Non-mandatory knowledge retrieved on demand is exactly D12 | Self-declared "MANDATORY" (strength is ours to set, D2); unpinned `@latest`; query egress |
| openwiki | L3, L6 learning | D1 versioned records, D9 promotion, D11 | Claims with evidence and drift = D1's stale detector for derived knowledge | Agent-written store outside promotion (B7, D9); derived files in the repository collide in the merge queue (§10) |
| ponytail | L1 rules, L4 delivery | D2, D4 manifest | Content fits D-99 "Simple and fast is best" | Delivered outside D4; always-on regardless of scope (D3) |
| pi-rtk-optimizer | L4 peaks | code-map §7.3 `tool_result` cap | Targets the measured source of peaks | Needs an extra binary; does not load; stale |
| pi-dynamic-workflows | **L5 orchestration (route)** | D14, dynamic proposal options; D8, D13 | Generated route held in code: Jon's "code as orchestration, and it needs to be dynamic af" | Its `verify`, `judgePanel`, `gate` are model judgments and must stay route, never fence (D8, D13, D-97 scripted gate); duplicates omp `eval`; does not load |
| bopstack / vndv codegraph | L4 code map | D11, D12, code-map P3 slot | Adds `affected` and `impact`, which omp lacks | Agent-optional tool (42% use, X7); guidance outside D4; size cap not token cap |
| gaodes / graphify-pi | L4 code map | D11, D12 | Harness-first orientation (gaodes) | Agent can upgrade its toolchain (D16); stale; not loading |
| mindplace | L4 code map | D11, D12, code-map P2 | Model-free, budgeted, same runtime | Always-on map (violates "smallest context at once" measure [A §11]); "do not read" steering; writes `graph-out/` into the repository |

## 3. How the packages interact with each other
- **Three code maps, three indexes, three steering prompts.** CodeGraph (`.codegraph/`), graphify (`graphify-out/`) and mindplace (`graph-out/`) each build their own index of the same code and each tells the agent to go to it first. Running two doubles upkeep and gives the agent contradictory first moves. The design needs **one** map behind **one** set of verbs, with any engine swappable behind it (code-map proposal §5) [P].
- **Two orchestration layers.** pi-dynamic-workflows and omp's `eval` both offer `agent()` and fan-out in code. If both were present the agent would have two ways to spawn subagents with different budget, resume and hook-inheritance behaviour (B11: subagents must inherit hooks). One route runtime, not two [I].
- **Two MCP layers.** The adapter switches Pi's own MCP off precisely to avoid double servers; on omp it would sit beside omp's MCP. [READ]
- **Two compaction layers.** billion-context and omp's compaction both rewrite history; its own docs warn that two compressors double-compress. [READ]
- **Prompt order.** All prompt-writing packages append in `before_agent_start`; the last handler's text wins position. That makes the effective prompt depend on extension load order, which is exactly the non-determinism D4 exists to remove. [I]
- **Egress adds up.** Default-on telemetry or remote calls: modern-web-guidance (search text to Google), openwiki (run events), CodeGraph (usage counts, asked at install), gaodes (code to DeepSeek on extract), billion-context (auto-update and a proxy for all traffic). What may leave the machine is still an open need (needs §19) and is Jon's to set; until he does, each package's default decides it. [READ]

## 4. Against the "how": the design's own principles
- **Harness manages what the agent needs to know** (north star). Every package here is agent-facing: it gives the agent a tool and a prompt saying "use me". The architecture wants the reverse: the harness calls the engine and puts capped pointers in the brief. The useful packages survive this test only as engines (CodeGraph, a mindplace-style core, openwiki's model-free retrieval). [A, I]
- **Fence and route** (dynamic proposal [P]): fixed code that constrains outcomes, dynamic code for the steps. pi-dynamic-workflows is pure route and fits there; billion-context, gaodes' upgrade tool and modern-web's `@latest` reach into what should be fence (what code runs, what the toolchain is) and fail it.
- **Cost of correct context** [A §7]: the packages measure tokens *processed* per answer (CodeGraph -62%, ponytail -45% [VENDOR]). The project's leading measure is the size of what a model sees at once [A §11]. CodeGraph's own finding that it leaves about 80% more context resident shows the two can move in opposite directions; trials must measure the peak, not only the total.
- **Promotion boundaries** (the current focus): anything a package writes that later reaches an agent as knowledge (openwiki pages, graph reports, mindplace's map, ponytail's mode) is information crossing into context without a promotion step. Derived maps are fine if rebuilt mechanically from the merged code and stamped (code-map §7.6); agent-written prose is not, until gated (D9).
- **Simple and fast** [A §13, D-99]: where a package and a few hundred lines of our own meet the same guarantee, the agreement prefers the simpler; the large packages here (billion-context 708K lines, dynamic-workflows 26K, openwiki's 27 dependencies) lose on that test even where their ideas win.

## 5. What the batch suggests TurboGoost builds or trials (options, not decisions)
| Option | Built from | Where it sits | Cost note |
|---|---|---|---|
| O-A. Harness-called code map with capped verbs | mindplace's budgeted query and ranking; bopstack's single action field; CodeGraph or graphify as resolved-edge engine; omp `lsp` for exactness | L4, code-map P2 or P3 | One discoverable command; answers under a cap; nothing always-on |
| O-B. `tool_result` compactor | rtk-optimizer's stages; the adapter's `extract` | L4 peaks | No always-on cost; reduces the measured peak source |
| O-C. Route library on omp `eval` | dynamic-workflows' journaled prefix resume, saved workflows, pattern names, always-on byte check | L5 route | A few hundred bytes of listing; trial against omp `eval` first |
| O-D. Lean-change rule record | ponytail's text, minus the package | L1 rules, D2 to D4 | About 900 tokens only where scope says so; in the manifest |
| O-E. Claims with evidence for derived knowledge | openwiki's claims and drift | L3, D1, D9 | Mechanical stale marking; no generation cost unless we add it |
| O-F. Domain packs | modern-web-guidance, pinned, telemetry off | L3 non-mandatory records | Zero unless a web path is in scope |
Cheapest experiment that would most change the picture [I]: run bopstack-wrapped CodeGraph and a mindplace build on Concord, called by a script (no agent), and compare answer size and correctness against gopls on the same 30 questions the code-map proposal already defines (its question C-4).

## 6. Questions put to Jon (answered 2026-12-12; see section 7)
1. **What may leave the machine by default** (telemetry, queries, code to model providers)? Several packages here decide it for him unless he sets it (needs §19).
2. **Who owns the system prompt?** Should TurboGoost be the only writer of what the agent sees, with package prompt injections suppressed, or may packages add guidance?
3. **Lean-change behaviour as a rule:** is ponytail's "smallest complete change" what you meant by "Simple and fast is best" for agent output too, and at what strength (advisory or mandatory)?
4. **Porting versus building:** where a good Pi package fails on omp (dynamic-workflows), would you rather port it (replace its pi-tui UI) or build the idea on omp's `eval`?
5. **Web front ends in your repositories?** Decides whether modern-web-guidance matters at all.

## 7. Jon's answers (2026-12-12, cmsg_01NLY134FkEfRrBkaroxA9bg2oqqbUgtFF9Qauhbi6Ztv2), and what they change
Recorded verbatim in principles §13. Effect on this audit:
1. **Egress:** "disable telemetry where we can and it’s not needed", outside providers "pretty open" (Voyage AI named). Every telemetry default in this batch has an off switch (modern-web-guidance, openwiki, CodeGraph), so the recommendation is: off. Sending code to model or embedding providers is no longer an objection in itself; gaodes' DeepSeek default and billion-context's proxy stay "Pass" for their other reasons (toolchain self-upgrade, not loading, opposing fresh contexts, self-update). **No verdict changes.**
2. **Prompt ownership:** "Idk yet. We need to keep the size small as possible". Still open. The measured stack (section 1, item 4) is the evidence for the size constraint either way.
3. **Lean change:** "Yes!" confirms O-D (ponytail's text as a rule record). Strength: "Advisory" (Jon, 2026-12-13, cmsg_01NLY134FkEfRrBkaroxA9bgGvHB5Bag4BwUQnUyzdAXB2), so it loads only where scope makes it relevant, which also keeps it out of the always-on floor.
4. **Orchestration route:** "We should extend Eval if possible otherwise add or create pi package". This sets the order for O-C: build the route library and journaled resume on omp's `eval` first; a ported or new Pi package only if `eval` cannot carry it. pi-dynamic-workflows stays "Mine for ideas"; the next step is the paper comparison against `eval`.
5. **Web:** "Yes at times but not always and I usually have the UI in a separate repo". modern-web-guidance stays a per-repository domain pack, scoped to UI repositories.
