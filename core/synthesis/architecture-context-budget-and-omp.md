# Architecture: context budget (9a) and omp.sh mapping (9b)

**Moved out of [architecture-components-and-flows.md](architecture-components-and-flows.md) on 2026-12-11 to keep that document small (minimum-context measure). Section numbers are unchanged, so references such as "section 9a" or "section 10a" still resolve here. Tags and status rules are as in the main document.**

## 9a. Context budget: the leading measure as a design driver **[A §11 driver; everything below is [N] proposal unless tagged]**

### Definition of the measure **[A §11: context load is the size of what a model sees at once; total tokens secondary]**
Jon answered the question ("correct, the first"). The two differ here because lookups are *deliberately* generous **[A §3]** while context should be minimal **[A §11]**. The leading measure is **per-request context size**; total tokens are reported as secondary. The breakdown below (M1 to M4, the gate) is **[N]**. Reported per accepted increment:
| Measure | Meaning |
|---|---|
| M1 Floor | Tokens in the first request of each role (system prompt plus tool schemas, before any brief) |
| M2 Peak | Largest input size of any single request in an accepted increment |
| M3 Mean | Mean input size over the requests of the increment |
| M4 Total | All input tokens over all attempts per accepted increment, with cache-read share (secondary; includes throwaway investigator contexts) |
| Gate | An increment counts as *delivered* only if acceptance passes, independent verification passes, the delivery manifest equals the computed mandatory set, and no reserved decision is unparked. The success statement is **minimum M2 and M3 subject to the gate** (proposed wording); rule-miss and stale-leak rates are guard rails, so the metric cannot be gamed by dropping constraints **[A §7]** |
Arms to compare on the same work: default omp, restricted omp, and the TurboGoost configuration, on Jon's repositories **[A §10 experiments]**. No TurboGoost figure exists yet **[O C1]**.

### The always-loaded floor, measured for omp.sh **[E MEASURED, model-free, empty project, caveats in the source note]**
| Configuration | Characters | About tokens |
|---|---:|---:|
| omp default | 31,531 | 7.9k |
| omp, four tools (read, edit, write, bash), built-in prompt | 17,336 | 4.3k |
| omp, four tools plus a replaced 1,200-character prompt | 7,587 | 1.9k |
| omp, two tools (read, bash) plus the same prompt | 5,200 | 1.3k |
| Pi default, for scale | about 5.0k | about 1.2k |
Source: [../../backstock/research/base-harness-field-comparison/05-omp-restricted-tool-set-measurement.md](../../backstock/research/base-harness-field-comparison/05-omp-restricted-tool-set-measurement.md). Tool restriction and prompt replacement both work through omp's session options, so the floor is a configuration choice, not a fixed cost. Role-specific floors follow: a verifier that only reads and runs checks needs about 1.3k; a builder about 1.9k. The 1,200-character prompt is a placeholder, not a TurboGoost prompt.

### What is in an agent's context, and what stays in records and code **[N]**
| Item | In the agent's context? | Where it lives instead |
|---|---|---|
| System prompt and tool schemas (floor) | Yes, kept to the floor above | Harness config in operator-level location |
| The lifecycle, queue rules, promotion stages, classification rules | **No.** The agent is never told the process; the harness runs it and hands the agent only the next task | C4, C7, C8, C3 code |
| Mandatory rule set for this task | Yes, only the applicable rules, one line each | C1 records, selected by C2 |
| Enforceable rules (prohibitions, merge preconditions) | **No.** Delivered as denial feedback only on violation, zero standing tokens | C9, CI |
| Task brief (intent, constraints, dependencies, accepted decisions) | Yes, bounded | Rebuilt from C1 at each boundary |
| Delivery manifest, events, evidence, promotion records | **No** | C10, S6 |
| Other agents' state | **No**, only event-triggered notes **[A §10]** | C4 |
| Documentation and research | Only what the agent pulls, via a short index first | S7, C2 on-demand tier |
| Rationale for decisions, alternatives | Only the one-line decision record for in-scope decisions | S2 |
| Silent-decision assumption records | One line each on creation | S4, event log |

### Proposed context budget per lifecycle step **[N: placeholders to calibrate in a pilot, not derived from evidence]**
| Step | Agent context holds | Stays outside | Illustrative cap |
|---|---|---|---|
| 1 Intent | Jon's statement; the completeness-pass questions | Everything else | Not an agent working context |
| 2 Investigate | A *throwaway investigator context*: question, tools, pulled docs. Returns one bounded **finding record**; the working context never sees the raw lookups | Raw documents, search results | Floor plus finding record (the lookups are generous in total tokens **[A §3]** but never resident in the working agent) |
| 3 Architect | Intent excerpt, current plan increment, relevant decisions | Prior increments' detail | Brief cap |
| 4 Admit | None (harness predicates) | All | 0 |
| 5 Build context | None (harness builds) | All | 0 |
| 6 Execute | Floor, brief, mandatory set, tool outputs as it works | Lifecycle, queue, manifest | Floor ~1.9k plus brief ~1.5k plus mandatory ~0.5k as a starting target; tool output capped per call; a context-length cap per increment ends the context and rebuilds rather than compacting **[A §7 no selective erasure]** |
| 7 Verify | Floor (~1.3k, two tools), Intent excerpt, acceptance suite, the diff or a pointer to it; **not** the implementer's reasoning | Implementation context | Brief cap |
| 8 Merge | None (queue is code); the losing agent gets a bounded rejection payload with pointers | Full diffs by default | Payload cap |
| 9 Promote | None, except one review pass for reserved or promoted classes | | One pass |
| 10 Report | None (generated from events) | | 0 |
These caps are proposed *parameters to be enforced by the harness and measured*, not numbers anyone has agreed or evidence supports. The floor figure alone is measured.

### Where the current design spends context it could avoid **[N findings; I]**
1. **Default base-harness prompt and tool breadth** (31.5k chars, 7.9k tokens in omp): avoidable by restricting tools and replacing the prompt (measured above).
2. **An unbounded task brief.** The brief is defined as "intent, constraints, dependencies, accepted decisions plus the mandatory set" with no size limit. Needs a budget and a ranking rule, enforced by C2.
3. **Concord's inherited sizes.** Its boot packet is bounded at 65,536 bytes (about 16k tokens at 4 characters per token, an estimate) and its tool manifest is about 21 KB of JSON; K7 is approved "reshaped smaller" **[A §10]**. Reshape to the brief budget, not to Concord's.
4. **Explaining the process to agents.** Prose describing workflow, roles and promotion in prompts is standing context; the harness should instead enforce the process and show the agent only its next task.
5. **Rules in prose that could be gates.** Each rule moved into CI, host rules or a deterministic check leaves context entirely **[A §4 migrate toward deterministic enforcement]**. This is the largest single lever after the floor.
6. **Resident lookups.** "Cheap lookups, sparing no expense" **[A §3]** is compatible with minimum context only if lookups run in short-lived investigator contexts that return bounded findings; otherwise it conflicts with **[A §11]**. This resolves an apparent tension by *where* tokens are spent, and is a proposal.
7. **Rejection payload with full diffs** and event narration in context; use pointers and bounded summaries.
8. **Floor paid per concurrent agent.** With several agents the floor multiplies; the floor is the first thing to minimize, and caching may reduce price but not context size.
9. **omp's agent-callable context tools** (checkpoint, rewind, new_context, context_notes, learn, manage_skill) widen schemas and let agents manage context. Allowlisting tools by name leaves them out (measured: only the named tools plus a 197-character issue-reporting tool remain) **[E MEASURED]**.
10. **Standing retrieval.** Indexes and summaries are loaded only on demand; progressive disclosure cut cost in one wiki study **[E M-/L]**.

### Tension to keep in view **[A §7, §11]**
Minimum context must not drop mandatory constraints, exceptions or required dependencies. The gate above, the manifest and the guard rails exist to make the measure honest: context shrinks only while delivery stays correct.

---

## 9b. Concrete against omp.sh (working assumption, not a commitment) **[A §11]**
Where helpful, each component is mapped to the mechanism omp.sh provides. Evidence grades: SOURCE (code read), DOCS, MEASURED, UNKNOWN. Sources: `backstock/research/base-harness-field-comparison/` and `concord-and-base-harness/`. Nothing here selects omp.sh beyond Jon's stated assumption.

| Component | omp.sh mechanism | Grade | Gap or unknown |
|---|---|---|---|
| C5 Agent Runtime, floor | `createAgentSession` accepts `toolNames` (allowlist) and a fixed `systemPrompt` that replaces all generated blocks; extension discovery can be disabled | SOURCE, MEASURED | Real TurboGoost prompt and brief not measured; fixed prompt may also drop project-context blocks |
| C5 roles and narrowing | Agent frontmatter narrows `tools`, `mcp`, `skills`, `memory:false`; `task` runs children in isolated subprocess settings, optional git-worktree isolation | DOCS, SOURCE | What a child inherits (context files, rules) UNKNOWN |
| C4 Orchestrator as code | Sessions can be created and driven programmatically by the SDK, so orchestration is ordinary code outside the model; `session_stop` and `before_subagent_spawn` gates exist | SOURCE, DOCS | SDK stability: omp commits daily, no stability policy found |
| C2 Delivery | `context` event rewrites messages per call; `before_agent_start` replaces the system prompt; `rule://` rules with globs and scope; `additionalContext` after tool calls | DOCS | Whether rules fire on reads as well as edits UNKNOWN |
| C2 manifest check (J12) | `before_provider_request` is documented as a payload rewrite point, a candidate for the pre-call check on the serialized prompt | DOCS only | Not verified that it exposes the final payload; spike needed |
| C9 E4 hooks | `tool_call` can block, revise input or add context; errors and timeouts fail closed (30 s default); child sessions rebind parent extensions, so hooks follow into subagents | DOCS, SOURCE | Nested or eval-cell calls and MCP tools UNKNOWN |
| C9 E3 role ceilings | Per-tool approval policy, `bash.patterns` with absolute deny, `restrictedFolders` (symlink-resolved; project config cannot promote it to global) | DOCS | **Default approval mode is yolo**: must be overridden by operator config |
| C9 E2 isolation | **None.** Documentation says approval is not a sandbox; omp can run inside an external sandbox | DOCS | J13: isolation must come from the host, container or OS user, outside omp |
| C9 trust of project code | **No trust gate**: project extensions auto-load and `isProjectTrusted()` is always true | DOCS, SOURCE grep | Extension code and config that enforce rules must live in operator-level locations the agent cannot write, with the project directory treated as untrusted; tamper resistance untested (S9) |
| C1 records | Plain files and Git; omp also reads `.claude`, `.codex`, `opencode.json` for context and MCP discovery, which should be disabled for a minimal floor | DOCS | Discovery switches not measured |
| C10 Instrumentation | Append-only JSONL session tree with usage and approval entries, OTLP export forwarded to sub-agents, file-change journal | DOCS, SOURCE | Sufficiency for replay and rejection analysis UNKNOWN |
| Agent-writable stores (promotion bypass) | `learn`, `manage_skill`, memory backends, `checkpoint`/`rewind`/`new_context`/`context_notes` | SOURCE | Off by default or left out by allowlist; extensions and MCP could re-add them |
| C6, C7, C8, C3 | Not omp's job: CI, host rules, plain code | n/a | Independent of the base |

**Gaps this surfaces, as open items [O]:** no OS sandbox (E2 external); no project trust gate (pin enforcement code outside the working tree); permissive default (override); API churn (wrap omp behind a thin port so only C5 and parts of C9 change); manifest hook unverified; subagent inheritance and nested-call blocking unverified; real TurboGoost floor unmeasured.
**What would change under another base [I]:** only C5 (floor, roles, port) and parts of C9 (E3, E4) are base-specific; C1 to C4 logic, C6 to C8 and C10 stay. Pi has a small floor (5.0k chars) and a project-trust gate but no permission system or subagents, so TurboGoost would supply more. opencode ships a policy layer a repository cannot override and gives a child session only the prompt text (helpful for minimum context), but its default baseline is larger (about 22.6k chars) and only its `tool.execute.before` hook can reject. CodeWhale is the only candidate with an OS sandbox. None of this is a recommendation.

## 9c. Added 2026-12-12 [N]
- The code map's answers count toward the minimum-context measures; the proposal caps each answer at a few hundred tokens and returns pointers, not bodies (`../proposals/naming-placement-and-code-map-2026-12-11.md`).
- A dynamic route adds little to any one request if the orchestrating program holds only briefs and bounded returns, but adds total tokens; no source measures peak per-request context for fixed against dynamic orchestration (`../proposals/dynamic-code-orchestration-2026-12-12.md`).
- "Simple and fast is best" (principles §13) argues for a single-loop default and a small primitive set.

## 9d. Added 2026-12-13 [E, P]
- Fuller omp evidence (19.5.1) is in `../../backstock/research/omp-capability-inventory/` (06: configuration and levers for a small starting load). The 9b figures were measured on 19.4.11; re-measure per profile.
- Pi package audit: five or more loadable packages stacked add about 60% to omp's starting load (about 5,000 tokens on an 8,400-token floor); half did not load on omp. Jon: "keep the size small as possible" (who writes the system prompt is open, D-129).
- The "smallest complete change" rule is advisory (D-132): load it by scope, never in the always-on floor.
