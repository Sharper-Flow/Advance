# TurboGoost project files

**Goal:** foundational design of TurboGoost, built on one north star: *the agent works on the problem; the harness manages what the agent needs to know.* Three interacting pillars (Intent & Governance, Adaptive Engineering, Verification & Learning; a working reconstruction), user-governed intent with agent-governed engineering, independent verification, and just-in-time ephemeral context backed by durable external information. TurboGoost is intended as the next-generation replacement for Concord.

**Authority:** [core/foundation/foundational-conversation-2026-12-10.md](core/foundation/foundational-conversation-2026-12-10.md). Where other material differs, it wins.

## Layout: two tiers, organized by meaning
```
README.md          this file: entry point
CHANGELOG.md       what moved and why
core/              DURABLE: load first, by tier (the always-read tier is about 17 KB; all of core is about 1.1 MB)
  foundation/        authority, resume prompt, mirror of the project instructions
  agreements/        what is agreed, and a one-page index of it
  proposals/         proposals: three approved, the rest awaiting Jon
  hypotheses/        hypotheses only
  open-questions/    the decision list, gap-filling options, open questions, gap list
  synthesis/         living plan, maps, needs inventory, tracker, full picture
backstock/         KEPT, NOT LOADED BY DEFAULT: reached through indexes
  research/          external research by topic (14 briefs and later rounds)
  sources/           inputs received or extracted (Jon's words, original notes)
  history/           uploaded packages, recovery records, superseded drafts
uploads/           system-managed raw copies of Jon's uploads; leave as is
```

## Where things stand (2026-12-14)
| State | What | Where |
|---|---|---|
| **Agreed** | Principles, governance, JIT context, 14-concern coverage, approvals P1 to P10, working skeleton, merge model, Concord parts, semantic plus durability-tier organization, and Jon's answers recorded one at a time (section 13), including "No pilot yet" (D-18). Base harness (omp.sh) is a working assumption, not a commitment | [principles-and-decisions.md](core/agreements/principles-and-decisions.md), index in [agreements-at-a-glance.md](core/agreements/agreements-at-a-glance.md) |
| **Open** | 94 decisions waiting on Jon (18 answered), how each remaining gap could close, and how far "dynamic" orchestration goes (D-110, a research question) | [decisions-for-jon.md](core/open-questions/decisions-for-jon.md), [gap-filling-options-2026-12-13.md](core/open-questions/gap-filling-options-2026-12-13.md) |
| **Hypotheses** | Tiered context orchestration, H01 to H16 | [architectural-hypotheses.md](core/hypotheses/architectural-hypotheses.md) |
| **Needs** | Base-harness-neutral inventory of every need, with status and source, and a checklist for measuring omp.sh or any alternative | [needs-inventory.md](core/synthesis/needs-inventory.md) |
| **Living** | Architecture plan v0.14, map at a glance v2, architecture map v1.1, completion tracker, full picture | [plan](core/synthesis/turbogoost-architecture-plan.md), [glance](core/synthesis/architecture-map-at-a-glance.md), [map](core/synthesis/architecture-map.md), [tracker](core/synthesis/completion-tracker.md), [full picture](core/synthesis/full-picture.md) |

## Start here
1. Newcomer or agent starting work: follow the load order in [core/README.md](core/README.md).
2. Need evidence or depth on a topic: [backstock/README.md](backstock/README.md) maps each core topic to the research behind it.
3. Need provenance or old versions: [backstock/history/README.md](backstock/history/README.md).

## This repository
Published on the [`turbogoost` branch of Sharper-Flow/Advance](https://github.com/Sharper-Flow/Advance/tree/turbogoost), an orphan branch that shares no history with Advance itself, as a snapshot of the TurboGoost project folder. It holds design documents and research only, no code. Some files in `backstock/` and `uploads/` are kept verbatim for provenance (packages, archives, conversation exports), so the same file can appear more than once; git stores each identical file only once. Verbatim conversation transcripts and chat exports, the archives that bundle them, and the raw `uploads/` copies are kept in the project folder but left out of this repository (see `.gitignore`), so a few provenance links and checksums in `backstock/history/` point to files not published here.

Licensed under the [MIT License](LICENSE). The license covers this project's own writing; quoted or archived third-party material (articles, papers, source excerpts in `backstock/`) stays under its original terms.

## Rules
- Durable material in `core/`; research, sources and history in `backstock/`. Our work and external research stay separate.
- Agreements, proposals, hypotheses and open questions live in their own directories so they stay distinguishable.
- Promotion path: back-stock finding, distilled into `core/synthesis/full-picture.md`, proposed in `core/proposals/`, approved by Jon into `core/agreements/`. Nothing skips a step.
- Do not invent or complete Jon's principles; quote his words or ask.
- Nothing is deleted. Superseded material moves to `backstock/history/`.
- Naming: lowercase-hyphen; dates in a name only where the date identifies the item; every directory has a README index.
