# TurboGoost open questions

Current December 10, 2026. These questions remain open; a listed experiment is a proposal. Start with existing research before creating new mechanisms.

| ID | Question | Next useful evidence or decision |
|---|---|---|
| Q01 | What minimum information schema separates authority, durability, enforcement, scope, status, provenance, and change control without overengineering? | Trace the banner, library, CI, and project-constraint examples; preserve qualifications. |
| Q02 | Which constraints must be supplied automatically, and which information can be retrieved on demand? | Define scope applicability, inheritance, exceptions, and completeness checks; compare against semantic retrieval alone. |
| Q03 | When do discoveries become authoritative durable knowledge? | Examine checkpoint, task, merge, and intermediate promotion; identify validation, authorization, invalidation, and rollback conditions. |
| Q04 | How are conflicting, stale, superseded, rejected, or unapproved records handled? | Trace dependencies and ownership across harness, project, feature, and task; define who can approve exceptions. |
| Q05 | How can temporary context expire reliably while durable information remains available? | Compare fresh contexts and bounded tasks; do not assume selective erasure of active model context. |
| Q06 | When are deterministic logic, a small model, stronger reasoning, or human judgment most effective? | Measure complete correct context and downstream success, including error/rework cost and latency. |
| Q07 | How is protected intent enforced while technical changes stay autonomous? | Validate equivalent library replacement and attempted outcome/acceptance changes; test when both documents are edited together. |
| Q08 | Should established policy be its own authority category or a constraint on all decisions? | Apply the independent decision dimensions without forcing each record into one exclusive circle. |
| Q09 | What constitutes sufficient architectural agreement before consequential production work? | Calibrate risk, reversibility, dependency, problem shape, and cost of being wrong; preserve the accepted exploration/production distinction. |
| Q10 | How should implementation and validation depend on each other? | Compare test ownership, TDD, Gherkin, properties, independent acceptance, and validation of the requirement itself. |
| Q11 | Which coordination representation and revision scope are justified? | Fixed control flow versus graph edits versus code regeneration versus hybrid; local changes versus full regeneration. |
| Q12 | Which fourteen concerns share mechanisms, and where do responsibilities conflict? | Build cross-criterion scenarios, dependency relationships, and failure cases; avoid fourteen predetermined components. |
| Q13 | How should budgets, stopping, failed verification, and escalating disagreements work? | Named outcomes, bounded recursion/concurrency, retained valid work, and false-completion scenarios. |
| Q14 | What evidence establishes trustworthy recovery and safe concurrency? | Version-bound evidence, ownership, semantic integration, replay, resumability, and capability boundaries. |
| Q15 | Which research claims transfer to professional software engineering? | Full texts, methods, independent replication, production maturity, contradictory evidence, and matched baselines. |
| Q16 | Which semantic/structural measures predict agent comprehension and maintenance? | Fresh-agent localization and safe changes; identify the user's recalled proximity metric rather than guessing it. |
| Q17 | Does cross-task harness evolution help without forgetting older capabilities? | Regression-gated comparisons distinct from within-task adaptation; protect acceptance and security controls. |
| Q18 | When are decision models such as Jev useful? | Keep a separate research track until a specific bounded decision and measured benefit justify integration. |
| Q19 | What was the user's unfinished second major principle? | Leave unresolved. The subsequent knowledge/context discussion must not be assumed to be that missing statement. |
| Q20 | When is Concord comparison appropriate? | After the operating model and evaluation criteria are sufficiently clear; compare before proposing redesign. |
| Q21 | Which linked original artifacts and shared Project Sources remain unavailable? | Consult the [gap inventory](../archive/TurboGoost-everything-2026-12-10/03-reconciliation-2026-12-10/GAPS.csv), retrieve missing originals, compare their bytes/content, and then reconcile any unique material. |

## Immediate continuation

Continue the foundational discussion at a high level, beginning with Q01–Q06: reliable minimal context, information authority, and promotion boundaries. Source audits and the earlier orchestration comparison support that discussion. They do not replace it or establish an implementation order.
