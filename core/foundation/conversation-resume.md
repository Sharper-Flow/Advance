# Conversation resume

Basis: foundational conversation consolidation, section 10 ([source](foundational-conversation-2026-12-10.md)). Read in this order: [agreements-at-a-glance](../agreements/agreements-at-a-glance.md) (then the cited section of [principles-and-decisions](../agreements/principles-and-decisions.md)), [architectural-hypotheses](../hypotheses/architectural-hypotheses.md), [decisions-for-jon](../open-questions/decisions-for-jon.md).

## Resume prompt
Continue TurboGoost foundational design at a high level. Respect agreed intent-vs-engineering governance, the three decision domains and independent authority/durability/enforcement/scope/change-control dimensions, agent-native information architecture, just-in-time ephemeral context and tiered orchestration hypothesis. Distinguish agreements from hypotheses and external evidence. Research existing work before inventing, and keep our evolving notes separate from external research. Next: examine reliable, minimal just-in-time context and information promotion boundaries without overengineering.

## Notes
- Do not return automatically to older resume prompts (for example a D2-only calibration) or start implementation because an earlier synthesis proposed an experiment.
- Do not invent or complete Jon's principles; quote his words. Principle #1 is recorded as the card's wording "free agent experimentation", and Jon said its meaning is "already established" (D-114); principle #2 is semantic organization (D-01).
- "No pilot yet" (D-18) stands: no experiments, pilots or measurements run until Jon says otherwise. The live project instructions still carry the older clearance; proposed replacement lines are in [project-instructions-replacement-lines-2026-12-12.md](project-instructions-replacement-lines-2026-12-12.md).

## Current state (2026-12-14)
- **Agreed:** [principles-and-decisions.md](../agreements/principles-and-decisions.md); one-page index in [agreements-at-a-glance.md](../agreements/agreements-at-a-glance.md). Sections 9 and 10: P1 to P10, the sixteen-piece working skeleton, the merge model, the Concord parts. Sections 11 to 13: minimum context as the leading measure, the elicitation direction, and Jon's answers recorded one at a time with his words. omp.sh is a working assumption, not a commitment.
- **Hypotheses:** [architectural-hypotheses.md](../hypotheses/architectural-hypotheses.md), H01 to H16.
- **Open:** [decisions-for-jon.md](../open-questions/decisions-for-jon.md) (94 open, 18 answered, 10 parked, 9 moot or replaced); [gap-filling-options-2026-12-13.md](../open-questions/gap-filling-options-2026-12-13.md) (how each remaining gap closes; section 11 on how far "dynamic" goes, D-110, now a research question); [open-questions.md](../open-questions/open-questions.md) and [gap-list-2026-12-11.md](../open-questions/gap-list-2026-12-11.md) (older ids that other files still cite). Orchestration is under revision.
- **Living documents:** [turbogoost-architecture-plan.md](../synthesis/turbogoost-architecture-plan.md) (v0.14), [architecture-map-at-a-glance.md](../synthesis/architecture-map-at-a-glance.md) (v2), [architecture-map.md](../synthesis/architecture-map.md) (v1.1), [needs-inventory.md](../synthesis/needs-inventory.md), [completion-tracker.md](../synthesis/completion-tracker.md), [full-picture.md](../synthesis/full-picture.md).
- **Layout:** `core/` is the durable load-first set, `backstock/` holds research, sources and history. Entry point: [../../README.md](../../README.md); load order: [../README.md](../README.md).

The previous version of this file, with its dated updates, is in `backstock/history/superseded-drafts-2026-12-11/conversation-resume-before-2026-12-14-cleanup.md`.
