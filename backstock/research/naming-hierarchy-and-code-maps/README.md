# Naming, hierarchy and code maps (2026-12-11)

Research behind [core/proposals/naming-placement-and-code-map-2026-12-11.md](../../../core/proposals/naming-placement-and-code-map-2026-12-11.md). It answers Jon's side note of 2026-12-11: "naming schemas, grouping, and hierarchy is EVERYTHING. Only what we don't want most agents to see should be abstracted and separate from the codebase itself. We need something like graphify for agents to use."

| File | What |
|---|---|
| [01-graphify-and-comparable-tools.md](01-graphify-and-comparable-tools.md) | What graphify is, how agents use it, how strong its evidence is, and comparable tools (Aider repo map, codebase-memory-mcp, code-review-graph, Serena, research code graphs, context files, per-file docs) |
| [02-naming-grouping-and-hierarchy-evidence.md](02-naming-grouping-and-hierarchy-evidence.md) | Evidence on identifier names, overviews against per-unit scent, flat against deep routing, grouping and change locality |
| [03-graphify-run-and-solution-types-2026-12-12.md](03-graphify-run-and-solution-types-2026-12-12.md) | graphify project health verified, graphify run on Concord, a 54-line thin-indexer prototype measured beside it, GitNexus and lgrep read, other kinds of solution by mechanism |
| [experiments/thinmap-prototype.py](experiments/thinmap-prototype.py) | The throwaway prototype measured in file 03 (Go only, name-level edges) |

Builds on [../semantic-graph-retrieval/](../semantic-graph-retrieval/README.md) and [../semantic-organization-measures-and-pilot/](../semantic-organization-measures-and-pilot/README.md). This is external evidence, not agreements. No product is selected. File 03 records small model-free measurements on Concord (2026-12-12); files 01 and 02 ran nothing.
