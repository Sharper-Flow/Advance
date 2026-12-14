# Brownfield and cold start (round R-I): research index

**Date:** 2026-12-11. **Status:** external research and source reads only. Nothing here is an agreement or a decision. The proposal built on it is [core/proposals/brownfield-and-cold-start-2026-12-11.md](../../../core/proposals/brownfield-and-cold-start-2026-12-11.md).
**Question:** how does a coding-agent harness come up on (a) an existing repository with code, conventions, instruction files, tests, CI rules and history, and (b) an empty project; what does existing work say about discovering, trusting and adopting what is already there?

| File | What it holds |
|---|---|
| [01-evidence.md](01-evidence.md) | Evidence by topic, each with read depth and strength: repository instruction files (content, upkeep, effect), recovering requirements and rules from code, convention mining and learned best practices, codebase mapping and architecture recovery, code ownership signals, incremental adoption (diff-only checks, baselines, per-feature specs), poisoned instruction files, characterization tests, and what earlier TurboGoost rounds already found |
| [02-concord-carry-over.md](02-concord-carry-over.md) | What a repository governed by Concord contains and how each artifact would map into TurboGoost records, from the earlier Concord reads (no new clone in this round) |

**Labels used:** [E-H], [E-M], [E-L] external evidence of high, medium or low strength for the claim as used; [R] read in a project or vendor document; [I] my inference; read depth stated per source (full, partial, summary or abstract, or "known practice, not re-read this round").
