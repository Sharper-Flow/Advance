# Brief for omp documentation readers

Goal: an inventory of everything omp (oh-my-pi, "omp.sh") ALREADY HAS or HAS ACCESS TO, read from its full documentation at version 19.5.1 (repo clone at /tmp/omp/repo, commit 2bd588df, 2026-12-12). This is a FACT inventory, not a design and not a recommendation. It will be laid side by side with a list of what a new harness ("TurboGoost", built on top of omp as a working assumption) needs.

Read EVERY file in your slice in full (use Read with offset/limit for large files; for very large reference tables you may read section by section, but do not skip sections; say in your coverage list if anything was only skimmed).

Write your notes to /tmp/omp/notes/<your-slice-id>.md (plain markdown, no code dumps). Format:

1. `## Coverage` : every file in your slice, marked READ-FULL or SKIMMED (with reason).
2. `## Capabilities` : a table, one row per distinct capability, columns:
   | Area | Capability (short name) | What the docs STATE (tight paraphrase, quote key phrases, defaults, limits) | Source (path + section heading) | Inference (only if any; label it, keep separate from stated facts) | Context/token cost bearing (only if the doc says or it is cheap to note) |
   Areas (use these exact names): Agent loop & orchestration code; Tools (built-in); Subagents & parallelism; Hooks & extension events; Plugins, skills, commands, marketplace; Context assembly (context files, rules, TTSR, system prompt); Memory & learning; Compaction & context budget; Sessions, resume, branching; Models, providers, routing; Permissions, approval, sandboxing, secrets; MCP; LSP & code intelligence; Configuration & settings; SDK, RPC, headless, ACP; Observability, usage & cost; UI/TUI & UX; Platform support (OS, Windows, install); Collaboration & remote; Other.
   Give defaults (on/off) wherever stated. Be concrete: names of events, tools, settings keys, commands.
3. `## Special attention` (only what your slice covers): (a) HOOK POWERS: for each hook/event, what it can SEE, what it can CHANGE, whether it can BLOCK, failure behavior (fail open/closed, timeouts), whether it fires in subagents/nested calls; (b) ORCHESTRATION extension points: anything that lets code (not prompts) drive agents, loops, workflows, subagents dynamically; (c) WINDOWS and cross-platform story: what is stated, what is missing.
4. `## Silent or vague` : things the docs do not say or say ambiguously that a harness builder would want.
5. `## Not reachable` : anything referenced but missing.

Rules: separate what the docs state from your inference. Cite file and heading for every row. Do not evaluate omp as good or bad, do not recommend. Be thorough but terse: aim for dense rows, not prose. Do not write anywhere except your notes file. Final reply to me: 5 lines max summary plus the notes path.
