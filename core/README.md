# core: the durable, load-first set

Everything a newcomer, human or agent, needs to work on TurboGoost without reading the back-stock. Load it by tier, not all at once: the always-read tier is about 17 KB, and all of core is about 1.1 MB (proposals about 540 KB, synthesis about 365 KB including about 90 KB of HTML renderings). Research depth lives in [../backstock/](../backstock/README.md).

## Load order (minimal correct context)
| Tier | Read | Why | Size |
|---|---|---|---|
| 1. Always | [foundation/foundational-conversation-2026-12-10.md](foundation/foundational-conversation-2026-12-10.md) | The authority. Where anything differs, it wins | 7 KB |
| 1. Always | [agreements/agreements-at-a-glance.md](agreements/agreements-at-a-glance.md) | One-page derived index of the agreements with section pointers; load the cited section of the principles file only when a task touches it | 6 KB |
| 1. Always | [foundation/conversation-resume.md](foundation/conversation-resume.md) | Where we are and the resume prompt | 4 KB |
| 1. On demand | [agreements/principles-and-decisions.md](agreements/principles-and-decisions.md) | Everything agreed: approvals P1 to P10 (section 9), skeleton and merge model (section 10), leading measure (11), elicitation direction (12), Jon's answers one at a time (13) | 47 KB |
| 2. For the current work | [open-questions/decisions-for-jon.md](open-questions/decisions-for-jon.md) | The decision list: what waits on Jon, what he answered, what is parked | 40 KB |
| 2. For the current work | [open-questions/gap-filling-options-2026-12-13.md](open-questions/gap-filling-options-2026-12-13.md) | How each remaining gap closes, questions only Jon can settle, options and leans (sections 10 and 11: assumptions challenged; how far "dynamic" goes) | 36 KB |
| 2. For the current work | [open-questions/decision-ready-round-2026-12-14.md](open-questions/decision-ready-round-2026-12-14.md) | Round 1 (approved as working proposals) and [round 2](open-questions/decision-ready-round-2-2026-12-14.md) (approved); [round 3](open-questions/decision-ready-round-3-2026-12-14.md) (approved); [round 4](open-questions/decision-ready-round-4-2026-12-14.md) sorts the remaining 74 | 30 KB |
| 2. For the current work | [hypotheses/architectural-hypotheses.md](hypotheses/architectural-hypotheses.md); older open lists [open-questions/open-questions.md](open-questions/open-questions.md) and [open-questions/gap-list-2026-12-11.md](open-questions/gap-list-2026-12-11.md) | What is only a hypothesis; the Q and A/B/C/D ids other files still cite | 36 KB |
| 2. For the current work | [synthesis/turbogoost-architecture-plan.md](synthesis/turbogoost-architecture-plan.md) (one page first), [synthesis/completion-tracker.md](synthesis/completion-tracker.md) | The finish line: a full architecture plan, and the state of each part | 68 KB |
| 2. Before any base-harness design | [synthesis/needs-inventory.md](synthesis/needs-inventory.md) | Everything TurboGoost needs, independent of omp.sh, with status and source per need; section 18 is the base-harness checklist | 42 KB |
| 3. Living synthesis, on demand | [synthesis/architecture-map-at-a-glance.md](synthesis/architecture-map-at-a-glance.md) (v2), [synthesis/architecture-map.md](synthesis/architecture-map.md) (v1.1), [synthesis/full-picture.md](synthesis/full-picture.md), [proposals/recommended-design-proposal-v0.1.md](proposals/recommended-design-proposal-v0.1.md) | Where concepts sit and the working skeleton | 85 KB |
| 3. Base-harness evidence, on demand | [../backstock/research/omp-capability-inventory/README.md](../backstock/research/omp-capability-inventory/README.md), [../backstock/research/pi-package-audit/README.md](../backstock/research/pi-package-audit/README.md), [proposals/code-map-on-omp-2026-12-12.md](proposals/code-map-on-omp-2026-12-12.md) | What omp.sh has and lacks, Pi packages, the code map on omp (evidence and proposals; omp is only assumed) | large |
| 3. Any other proposal, on demand | [proposals/README.md](proposals/README.md) | One line per proposal; open only the one a task touches | varies |

## Directory map
| Directory | Holds | Epistemic status |
|---|---|---|
| [foundation/](foundation/README.md) | Foundational conversation, resume, mirror of the project instructions, proposed replacement lines | Authority and orientation |
| [agreements/](agreements/README.md) | Principles and decisions, and their one-page index | **Agreed** |
| [proposals/](proposals/README.md) | Proposals and their detail; three approved, the rest awaiting Jon | Approved or **proposal, not an agreement** (each file says which) |
| [hypotheses/](hypotheses/README.md) | Architectural hypotheses H01 to H16 | **Hypothesis only** |
| [open-questions/](open-questions/README.md) | Decision list, gap-filling options, open questions, gap list | **Open** |
| [synthesis/](synthesis/README.md) | Plan, maps, needs inventory, tracker, full picture | Living, theoretical, not decisions |

## Rules for this folder
- Only durable material belongs here. Raw research, source reads and history go to `backstock/`.
- An item enters `agreements/` only with Jon's approval. The path is: back-stock finding, distilled into `synthesis/full-picture.md`, proposed in `proposals/`, approved into `agreements/principles-and-decisions.md`.
- Keep agreements, proposals, hypotheses and open questions in their own directories so they stay distinguishable. Do not write research findings as agreements.
- Superseded versions and folded-in notes move to `backstock/history/`, never deleted.
