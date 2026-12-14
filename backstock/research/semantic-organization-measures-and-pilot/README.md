# semantic-organization-measures-and-pilot (round R-E, 2026-12-11)

Research behind [core/proposals/semantic-organization-measures-and-pilot-2026-12-11.md](../../../core/proposals/semantic-organization-measures-and-pilot-2026-12-11.md): how to measure whether a store is well organized for agent retrieval, and how the pilot that calibrates context caps should run. Research input only; nothing here is agreed. Predecessors: [../semantic-graph-retrieval/](../semantic-graph-retrieval/README.md) and [../gap-designs/g3-organizing-agent-output-for-retrieval.md](../gap-designs/g3-organizing-agent-output-for-retrieval.md).

| File | What |
|---|---|
| [01-external-measures-evidence.md](01-external-measures-evidence.md) | Existing measures from coding-agent context retrieval (ContextBench, budgeted yield), cost curves (SWE-Effi), context-length effects (long-context bug fixing, context rot), IR evaluation (retrievability, search length) and information architecture (tree testing, lostness, index files for agents); read depth and confidence per source |
| [02-model-free-demo-on-project-folder.md](02-model-free-demo-on-project-folder.md) | The static measures computed on this project folder, with no model: orphan rate, tokens-to-locate, unit sizes, index coverage |
| [measurement/](measurement/) | `orgmeasure.py` (standard-library script) and its JSON output for 2026-12-11 |
