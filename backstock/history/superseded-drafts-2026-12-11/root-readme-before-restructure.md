# TurboGoost project files: start here

## Project goal
Foundational design of TurboGoost, built on one north star: **the agent works on the problem; the harness manages what the agent needs to know.** That rests on three interacting pillars (Intent & Governance, Adaptive Engineering, Verification & Learning; a working reconstruction), a split between user-governed intent and agent-governed engineering, independent verification, and just-in-time, ephemeral context backed by durable external information. TurboGoost is intended as the next-generation replacement for Concord. Research existing work before inventing, and keep agreements, proposals, hypotheses and external evidence distinct.

**Authority:** [foundational conversation, 2026-12-10](our-work/2026-12-10-foundational-conversation-consolidated.md). Where other material differs, it wins.

## Where things stand (2026-12-11)
| State | What | Where |
|---|---|---|
| **Agreed** | Principles, governance, JIT context, 14-concern coverage, and proposals P1 to P10 (approved 2026-12-11). Base harness (omp.sh leaning) is a working assumption, not a commitment | [principles-and-decisions.md](our-work/principles-and-decisions.md) |
| **Proposed, awaiting Jon** | Consolidated recommended design; parallel agents and merging | [recommended-design-proposal-v0.1.md](our-work/recommended-design-proposal-v0.1.md), [parallel-agents-and-merging](our-work/parallel-agents-and-merging-2026-12-11.md) |
| **Hypotheses** | Tiered context orchestration, H01 to H12 | [architectural-hypotheses.md](our-work/architectural-hypotheses.md) |
| **Open** | Q01 to Q21 and others; Q19 (second principle) and Q16 follow-ups need Jon | [open-questions.md](our-work/open-questions.md) |
| **Living documents** | Architecture map v0.4 and the full research picture | [architecture-map.md](our-work/architecture-map.md), [FULL-PICTURE.md](external-research/gap-research-2026-12-11/FULL-PICTURE.md) |
| **Gaps** | What still needs to be figured out, consolidated | [gap-list-2026-12-11.md](our-work/gap-list-2026-12-11.md) |

## Folders
| Folder | Holds | Status |
|---|---|---|
| [our-work/](our-work/README.md) | Agreements, proposals, hypotheses, open questions, architecture map, resume prompt, source notes | Ours |
| [external-research/](external-research/README.md) | The 14 briefs and all 2026-12-11 research folders (gap research, governance mechanics, orchestration and verification, semantic graph retrieval, round 6 designs, round 7, parallel agents, Concord and base-harness lineage); each folder has an index | External evidence, not decisions |
| [archive/](archive/README.md) | Uploaded packages, share recovery, superseded drafts | History, not current |
| `uploads/` | Raw copies of files Jon uploads, stored by id by the system. Leave as is. The originals are filed in `archive/` and `our-work/` | System-managed |

## Key documents
| Document | Purpose |
|---|---|
| [our-work/conversation-resume.md](our-work/conversation-resume.md) | Resume prompt and current state |
| [external-research/concord-best-parts-2026-12-11/](external-research/concord-best-parts-2026-12-11/README.md) | Ranked recommendations on what to take from Concord (for Jon to approve) |
| [our-work/proposals-for-jon-2026-12-11.md](our-work/proposals-for-jon-2026-12-11.md) | Detail behind the approved proposals P1 to P10 |
| [our-work/project-instructions.md](our-work/project-instructions.md) | Draft behind the applied project instructions (live text is in project settings) |
| [our-work/source-notes/](our-work/source-notes/decision-governance-refinement-2026-12-10.md) | Governance refinement and principles inventory from the transcript |
| [external-research/research-synthesis.md](external-research/research-synthesis.md) | Overview of the 14 briefs |
| [external-research/evidence/](external-research/evidence/README.md) | The 14 briefs themselves |
| [archive/TurboGoost-share-recovery-2026-12-11/GAPS-UPDATE-2026-12-11.csv](archive/TurboGoost-share-recovery-2026-12-11/GAPS-UPDATE-2026-12-11.csv) | Which recovered-original gaps are closed or open |

## Rules
- Our work and external research stay separate. Research becomes a decision only when Jon approves it into `principles-and-decisions.md`.
- Do not invent the unfinished second principle (Q19).
- Nothing is deleted. Superseded material moves to `archive/`.
- Stable paths the project instructions point at: `external-research/gap-research-2026-12-11/FULL-PICTURE.md`, `our-work/architecture-map.md`, `principles-and-decisions.md`, `architectural-hypotheses.md`, `open-questions.md`.
