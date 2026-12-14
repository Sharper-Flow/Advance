# core: the durable, load-first set

Everything a newcomer, human or agent, needs to work on TurboGoost without reading the back-stock. Small on purpose: about 190 KB in total, and the first tier below is about 30 KB. Research depth lives in [../backstock/](../backstock/README.md).

## Load order (minimal correct context)
| Tier | Read | Why | Size |
|---|---|---|---|
| 1. Always | [foundation/foundational-conversation-2026-12-10.md](foundation/foundational-conversation-2026-12-10.md) | The authority. Where anything differs, it wins | 7 KB |
| 1. Always | [agreements/agreements-at-a-glance.md](agreements/agreements-at-a-glance.md) | One-page derived index of the agreements with section pointers; load the cited section of the principles file only when a task touches it | 2 KB |
| 1. On demand | [agreements/principles-and-decisions.md](agreements/principles-and-decisions.md) | Everything agreed, including approvals P1 to P10 (section 9) and the working skeleton and merge model (section 10) | 23 KB |
| 1. Always | [foundation/conversation-resume.md](foundation/conversation-resume.md) | Where we are and the resume prompt | 2 KB |
| 2. For the current work | [open-questions/open-questions.md](open-questions/open-questions.md), [open-questions/gap-list-2026-12-11.md](open-questions/gap-list-2026-12-11.md), [hypotheses/architectural-hypotheses.md](hypotheses/architectural-hypotheses.md) | What is unknown and what is only a hypothesis | 26 KB |
| 2. For the current work | [open-questions/decisions-for-jon.md](open-questions/decisions-for-jon.md) (the decision list), [synthesis/turbogoost-architecture-plan.md](synthesis/turbogoost-architecture-plan.md) (the converging plan, one page first), [synthesis/completion-tracker.md](synthesis/completion-tracker.md) (state, decisions for Jon, next rounds) | The finish line: a full architecture plan | 14 KB |
| 2. Before any base-harness design | [synthesis/needs-inventory.md](synthesis/needs-inventory.md) | Everything TurboGoost needs, independent of omp.sh, with status and source per need; section 18 is the base-harness checklist | 39 KB |
| 3. Living synthesis, on demand | [synthesis/architecture-map-at-a-glance.md](synthesis/architecture-map-at-a-glance.md) (current), [synthesis/architecture-map.md](synthesis/architecture-map.md) (v1.0), [synthesis/full-picture.md](synthesis/full-picture.md), [proposals/recommended-design-proposal-v0.1.md](proposals/recommended-design-proposal-v0.1.md) | Where concepts sit and the working skeleton | 100 KB |

| 3. Base-harness evidence, on demand | [../backstock/research/omp-capability-inventory/README.md](../backstock/research/omp-capability-inventory/README.md), [../backstock/research/pi-package-audit/README.md](../backstock/research/pi-package-audit/README.md), [proposals/code-map-on-omp-2026-12-12.md](proposals/code-map-on-omp-2026-12-12.md) | What omp.sh has and lacks, Pi packages, the code map on omp (evidence and proposals; omp is only assumed) | large |

## Directory map
| Directory | Holds | Epistemic status |
|---|---|---|
| [foundation/](foundation/README.md) | Foundational conversation, resume, instructions draft | Authority and orientation |
| [agreements/](agreements/README.md) | Principles and decisions | **Agreed** |
| [proposals/](proposals/README.md) | Proposals and their detail; all currently approved | Approved proposals (detail behind agreements) |
| [hypotheses/](hypotheses/README.md) | Architectural hypotheses H01 to H12 | **Hypothesis only** |
| [open-questions/](open-questions/README.md) | Open questions and the consolidated gap list | **Open** |
| [synthesis/](synthesis/README.md) | Architecture map and full picture | Living, theoretical, not decisions |

## Rules for this folder
- Only durable material belongs here. Raw research, source reads and history go to `backstock/`.
- An item enters `agreements/` only with Jon's approval. The path is: back-stock finding, distilled into `synthesis/full-picture.md`, proposed in `proposals/`, approved into `agreements/principles-and-decisions.md`.
- Keep agreements, proposals, hypotheses and open questions in their own directories so they stay distinguishable. Do not write research findings as agreements.
- Superseded versions move to `backstock/history/`, never deleted.
