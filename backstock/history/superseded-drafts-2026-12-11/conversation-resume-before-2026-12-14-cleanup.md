# Conversation resume

Basis: foundational conversation consolidation, section 10 ([source](foundational-conversation-2026-12-10.md)). Read in this order: [principles-and-decisions](../agreements/principles-and-decisions.md), [architectural-hypotheses](../hypotheses/architectural-hypotheses.md), [open-questions](../open-questions/open-questions.md).

## Resume prompt
Continue TurboGoost foundational design at a high level. Respect agreed intent-vs-engineering governance, the three decision domains and independent authority/durability/enforcement/scope/change-control dimensions, agent-native information architecture, just-in-time ephemeral context and tiered orchestration hypothesis. Distinguish agreements from hypotheses and external evidence. Research existing work before inventing, and keep our evolving notes separate from external research. Next: examine reliable, minimal just-in-time context and information promotion boundaries without overengineering.

## Notes
- Do not return automatically to older resume prompts (for example a D2-only calibration) or start implementation because an earlier synthesis proposed an experiment.
- Do not invent the second major principle. The earlier-conversation items (code as orchestration, 14-concern coverage, Concord, and so on) were confirmed by Jon on 2026-12-11 and are merged into the principles.

## Current state (synced 2026-12-11; see the 2026-12-12 update below, which wins: experiments are NOT cleared (D-18), Q19 is closed, map is v1.0, hypotheses H01 to H15)
- **Agreed:** [principles-and-decisions.md](../agreements/principles-and-decisions.md). Section 9: proposals P1 to P10 approved. Section 10: the sixteen-piece design ([recommended-design-proposal-v0.1.md](../proposals/recommended-design-proposal-v0.1.md)) approved as the **working skeleton** (provisional, open to evidence); the parallel agents and merging model ([parallel-agents-and-merging-2026-12-11.md](../proposals/parallel-agents-and-merging-2026-12-11.md)); the ranked Concord parts; validation experiments may run and may use Jon's repositories; organization is by meaning plus a durability tier (long-term core versus back-stock research). The base harness (omp.sh is the leaning) is a working assumption, not a commitment.
- **Hypotheses:** [architectural-hypotheses.md](../hypotheses/architectural-hypotheses.md) (H01 to H12).
- **Open:** [open-questions.md](../open-questions/open-questions.md) and the consolidated [gap-list-2026-12-11.md](../open-questions/gap-list-2026-12-11.md). Q19 (second principle) needs Jon. Also open: the final base-harness choice, and how the core/back-stock line maps to promotion stages (Q23; this layout is the working answer).
- **Living documents:** [architecture-map.md](../synthesis/architecture-map.md) (v0.5) and [full-picture.md](../synthesis/full-picture.md).
- **Layout:** `core/` is the durable load-first set, `backstock/` holds research, sources and history. Entry point: [../../README.md](../../README.md); load order: [../README.md](../README.md).

## Update 2026-12-12
Agreed answers since 2026-12-11 are in principles §13 and §1 (see agreements-at-a-glance). Orchestration is under revision (Jon: "code as orchestration, and it needs to be dynamic af"; Concord "not a good enough base"). Hypotheses now H01 to H16. The decision list is `open-questions/decisions-for-jon.md`; the current map is `synthesis/architecture-map-at-a-glance.md`. No pilot yet.

## Update 2026-12-13
Added: needs inventory, omp capability inventory, code map on omp, Pi package audit; Jon’s answers on outside providers, the advisory lean rule, eval first and prompt size (principles §11, §13). Plan v0.14, map v1.1. omp is an assumed, uncommitted base. Decisions open: see decisions-for-jon.md.
