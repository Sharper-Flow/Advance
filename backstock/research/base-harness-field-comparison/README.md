# Base harness field comparison (round 2), 2026-12-11

External research only; not agreements. **No harness is recommended or ranked.** Jon's lean toward omp.sh is treated as a stated preference whose reasons are tested in file 03, not as a decision. Extends `../concord-and-base-harness/` (round 1: opencode 2.5.1 vs omp 19.4.11 against requirements R1-R10, reused here).

| File | Contents |
|---|---|
| [01-field-and-candidate-list.md](01-field-and-candidate-list.md) | How the field was surveyed, who is in and out and why, reading depth per candidate |
| [02-capability-matrix.md](02-capability-matrix.md) | Candidates against what TurboGoost needs from a base, with an evidence grade on every cell |
| [03-baseline-cost-and-omp-reasons-tested.md](03-baseline-cost-and-omp-reasons-tested.md) | Measured baseline context cost (the gap round 1 left), and Jon's two stated reasons for omp examined against evidence |
| [04-unknowns-and-spikes.md](04-unknowns-and-spikes.md) | What is still unverified and the cheapest way to settle each item |
| [05-omp-restricted-tool-set-measurement.md](05-omp-restricted-tool-set-measurement.md) | Measured omp floor with restricted tools and replaced prompt (closes spike S2); scripts in `measurement/omp-restricted/` |
| `measurement/` | Scripts and rendered prompts behind the numbers |

Evidence grades: **SOURCE** (code read at the commit shown), **DOCS** (vendor docs only), **MEASURED** (computed by running the harness's own prompt/tool-definition code, no model call), **SECONDARY** (third-party article), **INFERENCE** (my reading), **UNKNOWN**.

Commits read (all 2026-12-09 to 2026-12-11): opencode `a45602fb` (2.5.1), oh-my-pi `05c04a3` (19.4.11), Pi `7b3466d` (coding-agent 1.9.1), CodeWhale `9eed912`, Goose `a27d7e3`, Cline `271201e`. Everything moves daily; re-check before relying on any cell.

Key results in one place:
1. Field: seven provider-neutral open harnesses were considered; six read (opencode v2, omp, Pi core, CodeWhale, Goose, Cline), the rest excluded or deprioritised with reasons in 01.
2. Only one candidate, **CodeWhale**, ships an OS-level sandbox in source (bubblewrap, seatbelt). Pi, omp, opencode, Goose and Cline do not; Pi and omp say so explicitly.
3. Pre-tool-call blocking exists in all six, but with different failure behavior (Goose's hook failure defaults to **allow**; omp and Pi block hooks fail closed; CodeWhale's hooks do not reach sub-agent calls).
4. **Project-code trust differs:** Pi has a project-trust gate (default ask); omp documents `isProjectTrusted()` as always true; opencode and Goose auto-load project plugins/hooks with a warning only.
5. **Measured baseline** (chars of system prompt plus default tool schemas): Pi 5.0k, Cline 13.1k, Goose 17.8k, opencode 22.6k, CodeWhale 31.0k, omp 31.5k. Four from live request capture against a stub endpoint (Jon approved), Pi and omp from library calls. Defaults only; see 03.
6. Pi is not a drop-in "core under omp": omp is a fork, and Pi has since added project trust, MCP, codemode, durable and telemetry packages. Whether omp's extension API and Pi's remain compatible is only partly verified (03).
