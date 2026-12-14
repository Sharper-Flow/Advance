# TurboGoost project files

**Goal:** foundational design of TurboGoost, built on one north star: *the agent works on the problem; the harness manages what the agent needs to know.* Three interacting pillars (Intent & Governance, Adaptive Engineering, Verification & Learning; a working reconstruction), user-governed intent with agent-governed engineering, independent verification, and just-in-time ephemeral context backed by durable external information. TurboGoost is intended as the next-generation replacement for Concord.

**Authority:** [core/foundation/foundational-conversation-2026-12-10.md](core/foundation/foundational-conversation-2026-12-10.md). Where other material differs, it wins.

## Layout: two tiers, organized by meaning
```
README.md          this file: entry point
CHANGELOG.md       what moved and why
core/              DURABLE: small, load first (about 190 KB)
  foundation/        authority, resume prompt, instructions draft
  agreements/        what is agreed
  proposals/         proposals and the detail behind approvals
  hypotheses/        hypotheses only
  open-questions/    open questions and the consolidated gap list
  synthesis/         living architecture map and full picture
backstock/         KEPT, NOT LOADED BY DEFAULT: reached through indexes
  research/          external research by topic (14 briefs and 2026-12-11 rounds)
  sources/           inputs received or extracted (Jon's words, original notes)
  history/           uploaded packages, recovery records, superseded drafts
uploads/           system-managed raw copies of Jon's uploads; leave as is
```

## Where things stand (2026-12-11)
| State | What | Where |
|---|---|---|
| **Agreed** | Principles, governance, JIT context, 14-concern coverage, approvals P1 to P10, working skeleton, merge model, Concord parts, validation experiments, semantic plus durability-tier organization. Base harness (omp.sh leaning) is a working assumption, not a commitment | [principles-and-decisions.md](core/agreements/principles-and-decisions.md) |
| **Hypotheses** | Tiered context orchestration, H01 to H12 | [architectural-hypotheses.md](core/hypotheses/architectural-hypotheses.md) |
| **Open** | Q19 (second principle), the base harness final choice, how the core/back-stock line maps to promotion stages, and more | [open-questions.md](core/open-questions/open-questions.md), [gap-list-2026-12-11.md](core/open-questions/gap-list-2026-12-11.md) |
| **Needs** | Base-harness-neutral inventory of every need (components, features, requirements), with status and source, and a checklist for measuring omp.sh or any alternative | [needs-inventory.md](core/synthesis/needs-inventory.md) |
| **Living** | **Architecture plan v0.13 and completion tracker** ([plan](core/synthesis/turbogoost-architecture-plan.md), [architecture map at a glance](core/synthesis/architecture-map-at-a-glance.html), [tracker](core/synthesis/completion-tracker.md)), architecture map v0.9, assembled architecture v0.5 and the full picture | [architecture-map.md](core/synthesis/architecture-map.md), [full-picture.md](core/synthesis/full-picture.md) |

## Start here
1. Newcomer or agent starting work: follow the load order in [core/README.md](core/README.md) (about 30 KB for the always-read tier).
2. Need evidence or depth on a topic: [backstock/README.md](backstock/README.md) maps each core topic to the research behind it.
3. Need provenance or old versions: [backstock/history/README.md](backstock/history/README.md).

## Rules
- Durable material in `core/`; research, sources and history in `backstock/`. Our work and external research stay separate.
- Agreements, proposals, hypotheses and open questions live in their own directories so they stay distinguishable.
- Promotion path: back-stock finding, distilled into `core/synthesis/full-picture.md`, proposed in `core/proposals/`, approved by Jon into `core/agreements/`. Nothing skips a step.
- Do not invent the unfinished second principle (Q19).
- Nothing is deleted. Superseded material moves to `backstock/history/`.
- Naming: lowercase-hyphen; dates in a name only where the date identifies the item; every directory has a README index.

Updated 2026-12-13: base-harness evidence is in `backstock/research/omp-capability-inventory/` and `backstock/research/pi-package-audit/`; plan v0.14, map v1.1, glance map v2.
Updated 2026-12-13 (later): context-quality research (CAFE(S), Breunig) is in `backstock/research/context-quality-and-context-engineering/`; distilled in full-picture section 19.
