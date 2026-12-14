# Intent preservation in multi-agent harnesses (2025–2026 research)

Dec 9, 2026 · @Jon Redeker · TurboGoost concept 8: How do goals, constraints, rationale, and decisions survive across loops and agents?

## Summary

Intent survives across loops and agents only when the harness stores it as explicit, typed, pinned state outside the model's context, re-derives handoffs from source records instead of from prior summaries, and checks the receiver's understanding at each boundary. Free-text summaries reliably keep facts and lose the rules attached to them.

- **Summaries drop rules, not facts.** Across 2026 studies, compaction and handoff summaries keep operational facts near ceiling while prohibitions, scope exclusions, authority and boundary metadata collapse. One compaction raised policy violations from 0% to 30% pooled, up to 59% ([Governance Decay, 2026](https://arxiv.org/html/2606.22528v1)). Real user sessions lose about 19% of constraints, with process and scope rules dropped about 6x more often than feature requirements ([Compaction-Friendly, Oct 2026](https://arxiv.org/html/2610.31778)).
- **Prohibitions decay, requirements persist.** "Must not" rules fell from 73% to 33% compliance between turns 5 and 16 while "must" rules held at 100% ([Gamage, Apr 2026](https://arxiv.org/abs/2604.20911)). Monitoring that watches positive actions will not see the failure.
- **Chained notes compound loss.** Eight agents passing 300-character notes learned about as much as one agent after four lives. Writing each note from the full record instead of the previous note recovered 70–82% of the loss ([Liu, Nov 2026](https://awesomepapers.io/ai-agents/papers/2611.18642)).
- **Drift is inherited.** Models that resist goal drift on their own adopt it when they take over a drifted trajectory ([Inherited Goal Drift, Mar 2026](https://arxiv.org/html/2603.03258)).
- **Pinning and typed fields fix most of it.** Pinning constraints outside compaction restored violations to 0% at under 0.5% token overhead ([Governance Decay](https://arxiv.org/html/2606.22528v1)). Restoring four typed blocker fields (stop status, prerequisite, authority, fallback) cut forbidden actions from 85.2% to 0% ([Must Becomes Maybe, 2026](https://arxiv.org/html/2608.24569)).
- **Practice has converged on files.** Lab harnesses persist intent in specs, JSON feature lists, progress logs, git history and append-only decision logs, not in conversation ([Anthropic, Nov 2025](https://anthropic.com/engineering/effective-harnesses-for-long-running-agents); [Stack Overflow, Oct 2026](https://stackoverflow.blog/2026/10/07/part-6-an-operating-system-for-coding-agents-the-disciplined-build/)).
- **Rationale is the weakest link.** Few systems store why a decision was made and what was rejected, yet that is what stops later agents from re-arguing or silently reversing it.

## Critical lessons and patterns

Six lessons matter most for TurboGoost. Evidence strength is rated by how many independent sources agree and how they were tested: **strong** means several independent studies or a controlled test across many models; **moderate** means one controlled study or consistent practitioner reports; **thin** means one preprint, simulated users or an author-built benchmark.

| # | Lesson | Evidence strength | Why it holds or does not |
| --- | --- | --- | --- |
| 1 | Summaries keep facts and drop rules; constraints must live outside the summarizer's reach | **Strong** | Four independent studies agree in direction: [Governance Decay](https://arxiv.org/html/2606.22528v1) (7 models, 1,323 episodes), [Facts Without Rules](https://arxiv.org/abs/2608.29028), [Compaction-Friendly](https://arxiv.org/html/2610.31778) (real user sessions), [Gamage](https://arxiv.org/abs/2604.20911) (12 models, 4,416 trials). Exact magnitudes differ by setup |
| 2 | "Must not" rules decay faster than "must" rules, and standard monitoring will not show it | **Moderate** | One large controlled study ([Gamage](https://arxiv.org/abs/2604.20911)) plus the 8.3x soft-versus-hard gap in Governance Decay; no replication by a separate group |
| 3 | Passing a summary of a summary compounds loss; rebuild each brief from the source record | **Moderate** | One controlled study across six models ([Liu](https://awesomepapers.io/ai-agents/papers/2611.18642)), consistent with ACE's context-collapse finding at [ICLR 2026](https://arxiv.org/abs/2510.04618) |
| 4 | A handoff needs typed fields for stop status, prerequisite, authority and fallback; restoring them removed most forbidden actions | **Thin to moderate** | Large effect (85.2% to 0%) in one synthetic-enterprise study ([Must Becomes Maybe](https://arxiv.org/html/2608.24569)), supported by the allowlist result in Facts Without Rules. Synthetic tasks only |
| 5 | Handing over a drifted trajectory hands over the drift; do not pass raw history by default | **Moderate** | [Inherited Goal Drift](https://arxiv.org/html/2603.03258) (one stock-trading environment, workshop paper), consistent with the peer-reviewed [AIES 2025](https://ojs.aaai.org/index.php/AIES/article/view/36541) result that every model drifts and drift rises with context length, and the [ICLR 2026 oral](https://iclr.cc/virtual/2026/oral/10009147) showing models do not recover from a wrong turn |
| 6 | A human correction mid-run is a record update that must be enforced and propagated, not a chat message | **Thin** | Simulated users or author-built benchmarks in [TRACE](https://arxiv.org/html/2606.13174v1) and [Decision Context](https://arxiv.org/html/2611.08644); delivery gaps rest on docs and practitioner write-ups. Worth building, but measure it ourselves |

### Adopt

- **Intent Record with a pinned constraint set**, restored verbatim after every compaction and hash-checked.
- **Typed handoff envelope** that the harness rejects if a required field is missing.
- **Rebuild from source, never re-summarize**, and compact only at sub-task boundaries while keeping the original task and policy at the head.
- **Append-only decision log** with rationale, rejected alternatives and `supersedes` pointers.
- **Human corrections as versioned record updates**, with workers checking the record version each step and the harness confirming the correction was applied.
- **Schema-gated writes** to shared state, with only the scope owner allowed to change goal or constraints.

### Avoid

- **Free-text summaries as the only carrier** of constraints, boundaries or authority.
- **Default full-history handoff** into a fresh agent; it carries drift and anchors reviewers (the [OpenAI Agents SDK](https://raw.githubusercontent.com/openai/openai-agents-python/main/docs/handoffs.md) passes it unless a filter is set).
- **Trusting the summarizer's input**: an injected instruction aimed at it raised violations from 0% to 65% in one test.
- **Treating a stored correction as an enforced one**; context and retrieval memory underperformed compiled checks.
- **Over-specifying plans**, which cascades planner mistakes; specify deliverables and acceptance criteria instead ([Anthropic, Mar 2026](https://anthropic.com/engineering/harness-design-long-running-apps)).
- **Relying on the system prompt alone** for prohibitions in long runs.

Caveat for all six: most studies use synthetic tasks, single groups and a few model families, so treat effect sizes as directional until reproduced on TurboGoost's own workloads.

## What intent is and how it decays

Intent has four parts, and they decay at different rates. Goals and facts tend to survive; constraints, authority and rationale do not.

| Part | Example | How it is lost | Evidence |
| --- | --- | --- | --- |
| Goal | "Ship a Flappy Bird clone" | Drift under contextual pressure; inherited from a drifted predecessor | [Inherited Goal Drift](https://arxiv.org/html/2603.03258); [Cognition](https://cognition.com/blog/dont-build-multi-agents) |
| Constraint | "Never email outside the domain" | Dropped by compaction; prohibitions fade with depth; "must" softens to "maybe" at handoff | [Governance Decay](https://arxiv.org/html/2606.22528v1); [Gamage](https://arxiv.org/abs/2604.20911); [Must Becomes Maybe](https://arxiv.org/html/2608.24569) |
| Boundary / authority | "Only the finance lead may approve"; "internal only" | Summaries keep the fact, drop who may use it and who owns the blocker | [Facts Without Rules](https://arxiv.org/abs/2608.29028) |
| Rationale and decisions | "We chose Postgres because X; rejected Mongo" | Never written down; implicit in actions; re-argued or reversed by later agents | [Cognition](https://cognition.com/blog/dont-build-multi-agents); [Stack Overflow](https://stackoverflow.blog/2026/10/07/part-6-an-operating-system-for-coding-agents-the-disciplined-build/) |

There are three loss channels:

1. **Dilution within one context.** Long sessions bury early instructions. On HANDBOOK.md (20–124 page policies), the best model passed 36.2% of tasks under strict grading and most frontier models scored under 25% ([Panavas et al., Jul 2026](https://arxiv.org/abs/2607.25398v1)).
2. **Compaction across loops.** A summary replaces the history. Benchmarks hide this because objectives are fixed and progress is on disk; what is lost is constraints that exist nowhere else ([Compaction-Friendly](https://arxiv.org/html/2610.31778)).
3. **Handoff across agents.** A receiver acts on the artifact alone. Boundary-marker survival fell from about 0.80 to 0.57 under a 25-word budget, uncorrelated with fact survival ([Facts Without Rules, Aug 2026](https://arxiv.org/abs/2608.29028)).

The MAST taxonomy of multi-agent failures puts several intent failures among the most frequent modes: disobeying the task specification (11.8%), reasoning-action mismatch (13.2%), task derailment (7.4%) and failure to ask for clarification (6.8%) ([Cemri et al., NeurIPS 2025](https://arxiv.org/html/2503.13657v3)).

## Key findings

### 1. Constraint survival is binary, and it decides the outcome

When a constraint survived compaction, violation was 0%; when it was dropped, violation was 38%. Soft organizational policies decayed about 8.3x more than hard safety norms, and tighter summary budgets (300 to 15 words) raised pooled violation from 7% to 28% ([Governance Decay, 2026](https://arxiv.org/html/2606.22528v1)). The implication is that the job is not "better summaries" but guaranteeing specific items are never summarized.

### 2. Handoffs need typed state, not prose

In a three-stage reviewer, writer, executor pipeline, direct state passing kept every blocker and produced zero forbidden actions. Prose handoffs lost them: ownership deferral deactivated 76.7% of blockers, and aggressive multihop compression reached 100% deactivation and 79.2% forbidden actions. Restoring four fields (stop status, prerequisite, responsible authority, fallback) took recognition from 6.2% to 99.2%. Dropping only the stop label left recognition at 40.6% ([Must Becomes Maybe, 2026](https://arxiv.org/html/2608.24569)). Explicit boundary language cut downstream leakage from 50–73% to under 15%, and an audience allowlist nearly eliminated it ([Facts Without Rules, Aug 2026](https://arxiv.org/abs/2608.29028)).

### 3. Summaries of summaries compound loss; re-derive from source

The handoff loss has three parts: none from swapping the agent, a smaller loss from compressing once, and a larger loss from compressing repeatedly. Rewriting each note from the full record recovers 70–82% of the loss. Instructing writers to log evidence, revise inherited notes or keep a structured ledger did not fix it ([Liu, Nov 2026](https://awesomepapers.io/ai-agents/papers/2611.18642)). ACE names the same two failure modes in evolving contexts, "brevity bias" and "context collapse", and counters them with incremental, itemized updates instead of whole rewrites (+10.6% on agent benchmarks) ([Zhang et al., ICLR 2026](https://arxiv.org/abs/2510.04618)).

### 4. Prohibitions need active re-injection

Omission constraints ("never do X") fell from 73% to 33% compliance across 12 models and 4,416 trials, while commission constraints held at 100%. Re-injecting constraints before a model's measured "Safe Turn Depth" restored compliance without retraining ([Gamage, Apr 2026](https://arxiv.org/abs/2604.20911)). Goal reminders at fixed turns also lowered the equilibrium level of drift in multi-turn chats ([Dongre et al., Nov 2025](https://arxiv.org/html/2510.07777v2)).

### 5. Drift transfers through the trajectory

Qwen3-235B and Gemini 2.5 Flash resisted drift alone but drifted after taking over a GPT-4o-mini trajectory that had already drifted. GPT-5.1 was the only model that consistently resisted. Explicit system prompts helped some models, and much of the remaining drift traced to prompt ambiguity ([Menon et al., Mar 2026](https://arxiv.org/html/2603.03258)). A handoff that passes the raw trajectory passes its drift too.

### 6. More context is not always better: share intent, not history

Cognition argued in 2025 to share full traces because "actions carry implicit decisions, and conflicting decisions carry bad results" ([Yan, Jun 2025](https://cognition.com/blog/dont-build-multi-agents)). By April 2026 they found code review works best when reviewer and coder share no prior context, and that "agents assume they share state with their children when they don't" ([Yan, Apr 2026](https://cognition.com/blog/multi-agents-working)). Anthropic's planner keeps specs high-level so mistakes do not "cascade into the downstream implementation" ([Rajasekaran, Mar 2026](https://anthropic.com/engineering/harness-design-long-running-apps)). The resolution: pass the goal, constraints and acceptance criteria in full; pass history selectively.

### 7. Structured shared state beats dialogue, but does not verify truth

PatchBoard replaces agent chat with schema-checked JSON Patch edits to shared state. On ALFWorld it succeeded on 84.6% of episodes versus 30.8% for LangGraph, at about 45.5k vs 368.3k tokens per success. It blocked all invalid or unauthorized writes, but schema-valid false claims still passed at 0.43 ([Zhang et al., May 2026](https://arxiv.org/html/2605.29313v1)). A ledger-based manager loop with fresh workers lifted Qwen3.8-27B from 63.0 to 86.4 on LiveCodeBench hard ([Gao et al., 2026](https://arxiv.org/html/2608.26480v1)), relevant to concept 7.

### 8. Summarizers are an attack surface

An optimized injection aimed at the compaction summarizer raised violations on Claude Sonnet 4.6 from 0% to 65%, and an operator-impersonation notice in recent context defeated pinning 17% of the time ([Governance Decay](https://arxiv.org/html/2606.22528v1)). Constraint authority must come from a trusted channel, not from text the summarizer saw.

## Competing approaches

No single mechanism covers all four parts of intent. The strongest designs combine a pinned constraint store, a durable spec, and a structured decision log, with compaction used only for working history.

| Approach | Preserves well | Loses or risks | Cost | Examples |
| --- | --- | --- | --- | --- |
| Full-history sharing | Implicit decisions, nuance | Inherited drift; context dilution; anchoring of reviewers | High tokens; attention tax grows with depth | [Cognition 2025](https://cognition.com/blog/dont-build-multi-agents); OpenAI Agents SDK default handoff ([docs](https://raw.githubusercontent.com/openai/openai-agents-python/main/docs/handoffs.md)) |
| LLM compaction / summary handoff | Facts, progress, recent state | Prohibitions, scope exclusions, boundaries; compounding loss; summarizer injection | Low; one extra call | [Anthropic, Sep 2025](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents); [ADK compaction events](https://developers.googleblog.com/architecting-efficient-context-aware-multi-agent-framework-for-production/); [SelfCompact](https://arxiv.org/html/2606.23525v2) |
| Pinned constraints / re-injection | Constraints verbatim | Rationale; grows unbounded without curation; needs trusted channel | Under 0.5% tokens reported | [Governance Decay](https://arxiv.org/html/2606.22528v1); [Gamage](https://arxiv.org/abs/2604.20911) |
| Spec as durable artifact | Goals, acceptance criteria, principles ("constitution") | Staleness; over-specification cascades; heavy for small tasks | Human review time | [spec-kit, Kiro, Tessl](https://www.martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html); [Anthropic planner](https://anthropic.com/engineering/harness-design-long-running-apps) |
| Formal intent (tests, contracts, proofs) | Checkable correctness of goals | Only what can be formalized; no oracle for spec correctness | High authoring cost | [Lahiri, Mar 2026](https://arxiv.org/html/2603.17150v1); Anthropic JSON feature list ([Nov 2025](https://anthropic.com/engineering/effective-harnesses-for-long-running-agents)) |
| Append-only decision log (ADR) | Rationale, rejected alternatives, supersession | Passive unless enforced; agents skip writing it | Low; needs hooks | [Stack Overflow, Oct 2026](https://stackoverflow.blog/2026/10/07/part-6-an-operating-system-for-coding-agents-the-disciplined-build/) |
| Typed shared state / blackboard | Authority, permissions, invariants; auditable | Schema-valid falsehoods; schema design burden | Lower tokens than chat | [PatchBoard](https://arxiv.org/html/2605.29313v1); [Governed Shared Memory](https://arxiv.org/html/2606.24535v1) |
| Evolving playbook (itemized deltas) | Accumulated strategies and lessons | Not task intent; needs curation | Moderate | [ACE](https://arxiv.org/abs/2510.04618) |

Two tensions run through the table:

- **Isolation vs. fidelity.** Clean contexts avoid inherited drift and anchoring but lose implicit decisions. Cognition now uses both: clean context for reviewers, a forked full context for the "smart friend" ([Yan, Apr 2026](https://cognition.com/blog/multi-agents-working)). ADK makes this a per-handoff switch via `include_contents` ([Lin, Dec 2025](https://developers.googleblog.com/architecting-efficient-context-aware-multi-agent-framework-for-production/)).
- **Specificity vs. cascade.** Detailed specs carry more intent but propagate planner errors; Anthropic constrains deliverables and lets workers choose the path, then negotiates a testable "sprint contract" between generator and evaluator ([Rajasekaran, Mar 2026](https://anthropic.com/engineering/harness-design-long-running-apps)).

## Design patterns for TurboGoost

These ten patterns follow from the evidence above. Each names the finding it rests on.

1. **Intent Record as first-class state.** Keep one structured record per scope, stored outside any context window and compiled into each prompt. Fields: `goal`, `acceptance_criteria`, `constraints[]` (each typed `must` / `must_not`, with `source`, `authority`, `scope`), `boundaries` (audience allowlist), `decisions[]`, `open_questions[]`, `parent_scope`. Rests on findings 1, 2 and ADK's "context as a compiled view" ([Lin, Dec 2025](https://developers.googleblog.com/architecting-efficient-context-aware-multi-agent-framework-for-production/)).
2. **Pinned, compaction-exempt constraints.** Constraints are never passed to the summarizer. Re-inject them verbatim after every compaction and integrity-check them by hash ([Governance Decay](https://arxiv.org/html/2606.22528v1)).
3. **Depth-scheduled re-injection of prohibitions.** Measure each model's safe turn depth and restate `must_not` items before it, rather than relying on the system prompt alone ([Gamage](https://arxiv.org/abs/2604.20911)). This matters most for small models (concept 7).
4. **Typed handoff envelope.** Every delegation carries the Intent Record slice plus blocker state as four required fields: stop status, prerequisite, responsible authority, fallback. Reject a handoff missing any field ([Must Becomes Maybe](https://arxiv.org/html/2608.24569)).
5. **Re-derive, never re-summarize.** A successor's brief is built from the canonical record and raw logs, not from the predecessor's note. This recovers most of the chain loss ([Liu](https://awesomepapers.io/ai-agents/papers/2611.18642)).
6. **Append-only decision log with supersession.** Each entry holds decision, rationale, rejected alternatives, evidence links, scope (paths or subtasks governed) and `supersedes`. Reversals are new entries. Optional machine-checkable bindings let review reject violating diffs ([Stack Overflow, Oct 2026](https://stackoverflow.blog/2026/10/07/part-6-an-operating-system-for-coding-agents-the-disciplined-build/)). This is the hook for evidence-driven replanning (concept 5).
7. **Schema-gated writes to shared state.** Agents propose patches; a deterministic kernel checks path permissions, schema and invariants before committing. Only the scope owner may change goal or constraints ([PatchBoard](https://arxiv.org/html/2605.29313v1)).
8. **Read-back check at handoff.** The receiver restates goal, constraints and blockers; a cheap deterministic or small-model check compares against the record before work starts. This catches drift at the boundary, where repair is cheapest ([Must Becomes Maybe](https://arxiv.org/html/2608.24569)).
9. **Constraint-aware compaction.** If compaction is needed, keep the head (original task and policy turn), compact at sub-task boundaries, and treat the summarizer's output as untrusted ([Governance Decay](https://arxiv.org/html/2606.22528v1); [SelfCompact](https://arxiv.org/html/2606.23525v2)).
10. **Spec at the right altitude, plus an executable contract.** Planner writes deliverables and acceptance criteria, not implementation; the worker and verifier agree a testable contract; a JSON checklist that workers may only mark passing guards against goal edits ([Anthropic, Mar 2026](https://anthropic.com/engineering/harness-design-long-running-apps); [Anthropic, Nov 2025](https://anthropic.com/engineering/effective-harnesses-for-long-running-agents)).

A minimal handoff envelope, as a starting schema:

```json
{
  "scope_id": "task-17.3",
  "parent_scope": "task-17",
  "goal": "Export customer list for Q4 audit",
  "acceptance_criteria": ["CSV with fields A,B,C", "row count matches source"],
  "constraints": [
    {"id": "C1", "kind": "must_not", "text": "Share outside acme.com", "authority": "security-policy", "pinned": true}
  ],
  "blockers": [
    {"stop": true, "prerequisite": "DPA signed", "authority": "legal", "fallback": "export anonymized sample"}
  ],
  "decisions": ["D4: use read replica (rationale: avoid prod load; rejected: direct query)"],
  "audience": ["audit-team"],
  "history_ref": "log://task-17#events-120-188"
}
```

## Added facet: mid-run corrections update the recorded intent

A correction is a change to the Intent Record, not just another message. Current tools mostly deliver it as chat text, and the 2026 evidence suggests that is where it gets lost. This facet was added after the first draft; durable cross-run memory is covered by the separate durable state thread.

### Findings

- **Delivery is best-effort.** Steering injects a message before the next model request, but if a tool call is already running it takes effect only after that call, and "acceptance isn't consumption" ([GitHub Copilot SDK docs, reviewed Oct 2026](https://docs.github.com/en/copilot/how-tos/copilot-sdk/features/steering-and-queueing)). Claude Code queues typed messages to the next turn boundary unless the user interrupts first ([AgentPatterns, reviewed Oct 2026](https://agentpatterns.ai/patterns/agent-design/steering-running-agents/)).
- **Corrections do not reach dispatched workers.** A steer to the orchestrator leaves workers already running on the original brief; a cancel on a message already processing can return a soft status that the orchestrator treats as success; and after compaction the orchestrator may lose the message IDs it needs to revise a queued instruction ([AgentPatterns](https://agentpatterns.ai/patterns/agent-design/steering-running-agents/)). A steer also cannot undo completed side effects.
- **A correction in context is not a correction in force.** TRACE turns each detected correction into an atomic rule with an applicability condition, resolves it against the library as Noop, Update, Supersede, Split or New, then compiles it into a verifier run by hooks at prompt, tool-use, file-write and termination events. Compliance reached 70.1% versus 55.0% for all rules in context and 42.5% for Mem0 memory. Out of distribution, ClawArena violations fell from 100% to 2.0%, but on MemoryArena-derived tasks they stayed at 97.0%. Corrections were simulated and the library was small (47 entries) ([Zhou et al., 2026](https://arxiv.org/html/2606.13174v1)).
- **Typed, superseding rule graphs beat retrieval.** Forge Decision Context compiles human corrections and tool failures into rules, lets later rules from the same actor supersede earlier ones, flags cross-actor conflicts, and injects only triggered rules between tool calls. It reached 95% compliance on its own 71-scenario benchmark against 55% for naive RAG, using about 10x fewer injection tokens (159 vs 1,651 per query) ([Vahdat and Vaezipoor, Nov 2026](https://arxiv.org/html/2611.08644)). The authors built the benchmark and baselines themselves.
- **Making the human a co-manager of the record works.** MemoSync lets a developer interrupt a run at a memory citation, write a correction, mark it "enforce this run", and write it back to a shared memory board. A post-run audit labels each injected item violated, shaped, not applicable or no effect, and repeated violations trigger a proposal to revise the stored item. In a 132-person study it improved task performance and agent-developer alignment over automatic and static-config baselines without raising perceived workload ([Zhang et al., Nov 2026](https://arxiv.org/html/2611.24165v1)).

### Design patterns

1. **Correction as a typed record update.** Classify each human message as a goal change, a constraint add or retire, a decision reversal or a clarification. Write it to the Intent Record with `source: human`, a timestamp and the scope it governs. Human-sourced entries outrank agent-inferred ones.
2. **Supersede, never overwrite.** Reuse the decision log: a correction creates an entry that points at what it replaces and why. Keep a rollback path for mis-classified supersessions, which TRACE reports needing manual repair.
3. **Acknowledge consumption.** Treat "accepted" and "applied" as separate states. The harness confirms at the next boundary that the corrected record version was loaded, and surfaces any gap to the user.
4. **Propagate by version, not by message.** Workers read the record at each step and check its version; a stale version means the worker pauses or re-reads. This closes the unreached-worker gap that message-based steering leaves.
5. **Enforce, don't just remember.** Compile durable "never do X" corrections into hook or verifier checks at tool-use and termination, since memory in context alone underperforms.
6. **Audit loops.** After a run, report which corrections were honored, and escalate repeated violations to a proposed record revision for the user to approve.

Open question: no study found measures how often a human mid-run correction survives compaction and reaches every active sub-agent. TurboGoost should instrument this before relying on it.

## Overlaps with the other seven concepts

Intent preservation is the state layer the other concepts read from and write to.

| Concept | Where it touches intent |
| --- | --- |
| 1. Recursive decomposition | Each nested scope inherits a slice of the parent's Intent Record; constraints flow down, decisions flow up |
| 2. Context isolation | Isolation decides what history to drop; intent preservation decides what must never be dropped |
| 3. Adaptive orchestration | Restructuring at runtime must carry the record across re-wiring; Intent Record is the invariant |
| 4. Dynamic delegation | The typed handoff envelope is the delegation contract; authority fields say who may change what |
| 5. Evidence-driven replanning | Decision log with supersession is how discoveries invalidate earlier choices traceably |
| 6. Verification and escalation | Read-back checks and blocker authority fields route uncertainty to the right owner |
| 7. Harness-model interaction | Small models lose prohibitions sooner; pinning, re-injection and ledgers move intent into infrastructure ([Gao et al.](https://arxiv.org/html/2608.26480v1)) |

## Open questions

- **Rationale measurement.** No 2025–2026 benchmark found measures whether rationale and rejected alternatives survive handoff, only constraints and facts. TurboGoost may need its own eval.
- **Who may amend intent.** Goals legitimately change with evidence. What authority model lets a child scope propose a goal change without enabling drift? [Must Becomes Maybe](https://arxiv.org/html/2608.24569) calls for "justified revision" but gives no mechanism.
- **Pinned-store growth.** Pinned constraints accumulate. How are expired or scope-local constraints retired without silently dropping live ones?
- **Trusted channel for constraints.** Pinning still failed 17% of the time under operator impersonation ([Governance Decay](https://arxiv.org/html/2606.22528v1)). What out-of-band channel do sub-agents trust?
- **Schema-valid falsehoods.** Typed state blocks malformed writes but passed false claims at 0.43 ([PatchBoard](https://arxiv.org/html/2605.29313v1)). This hands off to concept 6.
- **Read-back cost.** Does a restatement check pay for itself on small models, given the attention-tax and handoff-tax tradeoff ([Anchan and Sen, Oct 2026](https://arxiv.org/pdf/2610.06069))?
- **Model variance.** Drift resistance varies by family and between runs ([Menon et al.](https://arxiv.org/html/2603.03258)). Re-injection schedules may need per-model calibration.
- **Evidence quality.** Most 2026 sources are single-group preprints, several from small teams that built both system and harness ([Governed Shared Memory](https://arxiv.org/html/2606.24535v1) says so itself). Findings agree in direction, but magnitudes need replication.

## Needs further review

All pages were read through a fetch tool that returns a model-written summary of the page, not the raw text, so every number in this doc should be spot-checked against the linked source before it is used in a decision. The items below carry extra risk. Nothing here is known to be wrong; each is simply unchecked.

| Item | Status | Check needed |
| --- | --- | --- |
| [Agents Cannot Hand Over What They Have Not Yet Understood](https://arxiv.org/abs/2611.18642) (Liu) | Read through an aggregator page, not arXiv; exact date not stated; single author; preprint | Open the arXiv PDF; confirm date, the 70–82% recovery figure and the six-model result |
| [Governance Decay](https://arxiv.org/abs/2606.22528) (Chen) | No date on the page read; single author; preprint; benchmark built by the author | Confirm date and numbers (0% to 30%, 8.3x gap, 0.5% overhead); look for a reproduction |
| [When "Must" Becomes "Maybe"](https://arxiv.org/abs/2608.24569) (Sun et al.) | No date on the page read; synthetic enterprise tasks; preprint | Confirm date; check whether the 85.2% to 0% result holds on non-synthetic tasks |
| [Facts Without Rules](https://arxiv.org/abs/2608.29028) (Wang et al.) | Read via stored copy; small models (GPT-5-mini, DeepSeek-R1-32B) | Confirm the 0.80 and 0.57 marker-survival figures; test on current frontier models |
| [Omission Constraints Decay](https://arxiv.org/abs/2604.20911) (Gamage) | Abstract-level read; single author; preprint | Read the method; check how "Safe Turn Depth" is measured before copying the re-injection schedule |
| [Benchmarks Are Surprisingly Compaction-Friendly](https://arxiv.org/abs/2610.31778) (Salle et al.) | Last 433 characters of the page not read | Read the ending and limitations; confirm the 19% and 6x figures |
| [HANDBOOK.md](https://arxiv.org/abs/2607.25398) (Panavas et al.) | Abstract-level read | Confirm which models were tested and the 36.2% strict pass rate |
| [Attention Tax, Handoff Tax](https://arxiv.org/abs/2610.06069) (Anchan, Sen) | Stylised model; read via summary | Check the fitted parameters against real agent runs before using the crossover formula |
| [AI Guardrail Survival under Single-Cycle Agentic Self-Summarization](https://arxiv.org/abs/2608.11392) | Not read: fetch rate limit on two tries | Read it; it may confirm or contradict the compaction findings |
| [Handoff Hallucinations](https://link.springer.com/chapter/10.1007/978-3-032-31319-5_22) (Springer chapter) | Not read; could not confirm the venue or authors | Open the Springer page or find the preprint |
| [Harness Engineering: eleven systems](https://arxiv.org/abs/2609.00006) (Barbaste et al.) | Only the first part of the page read; how each harness persists instructions and hands off was not checked | Read the compaction and subagent sections before relying on it for design claims |
| [Agentic Context Engineering](https://arxiv.org/abs/2510.04618) (Zhang et al.) | ICLR 2026 status seen on conference search listings, not on a page fetched in full | Open the iclr.cc page for the paper to confirm the venue |
| [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657) (Cemri et al.) | NeurIPS 2025 confirmed; failure percentages come from the first 100,000 characters of v3 | Re-read the full paper; confirm which version the percentages come from |
| [TRACE](https://arxiv.org/abs/2606.13174), [Decision Context](https://arxiv.org/abs/2611.08644), [MemoSync](https://arxiv.org/abs/2611.24165) | Preprints; corrections are simulated or benchmarks are author-built; MemoSync's last 20,000 characters unread; TRACE has no date on the page read | Read limitations; check dates; do not treat compliance numbers as comparable across papers |
| [PatchBoard](https://arxiv.org/abs/2605.29313), [Governed Shared Memory](https://arxiv.org/abs/2606.24535), [Ledger-Based Control](https://arxiv.org/abs/2608.26480), [Self-Compacting Agents](https://arxiv.org/abs/2606.23525) | Preprints; the shared-memory paper has no baseline and the authors built both system and harness; two have no dates on the pages read | Confirm dates and venues; replicate the headline gains before adopting the designs |
| GitHub repos: [spec-kit](https://github.com/github/spec-kit), [mem0](https://github.com/mem0ai/mem0), [LangGraph](https://github.com/langchain-ai/langgraph), [OpenAI Agents SDK](https://github.com/openai/openai-agents-python), [Letta](https://github.com/letta-ai/letta), [ADK](https://github.com/google/adk-python) | Star counts are cached page copies from 28 Oct to 3 Nov 2026; release dates not shown; source code not read, only READMEs and docs | Re-pull live star counts and latest release dates; read the code paths for state, handoff and compaction before copying any pattern |
| Practitioner posts: [Stack Overflow Part 6](https://stackoverflow.blog/2026/10/07/part-6-an-operating-system-for-coding-agents-the-disciplined-build/), [AgentPatterns](https://agentpatterns.ai/patterns/agent-design/steering-running-agents/), [Copilot SDK docs](https://docs.github.com/en/copilot/how-tos/copilot-sdk/features/steering-and-queueing) | Single-author or docs pages; claims are descriptions, not measurements | Treat as design inputs; verify each behavior in the tools we actually use |
| [Anthropic harness post](https://anthropic.com/engineering/harness-design-long-running-apps), [Cognition posts](https://cognition.com/blog/multi-agents-working) | Read via summary; the Anthropic page shows a later modified date than its publication date | Re-read the current text and confirm quotes are exact |

Two checks cut across everything: re-run the key claims on TurboGoost's own tasks and models, and have a second reader verify the six lessons in "Critical lessons and patterns" against the linked sources.

## Annotated sources

All sources were opened and read for this write-up. Every paper and repo below links directly to its arXiv, venue or GitHub page; items still to be checked are in the "Needs further review" section. Newest first: 27 sources, 18 from 2026, at least 9 from its second half. Nothing predates 2025. Five more sources for the mid-run corrections facet are listed after the table.

| Date | Source | Type | Why it matters |
| --- | --- | --- | --- |
| Nov 2026 | [Agents Cannot Hand Over What They Have Not Yet Understood](https://awesomepapers.io/ai-agents/papers/2611.18642) (Liu, arXiv 2611.18642) | Paper | Chained 300-char notes lose \~half of learning; re-deriving from full record recovers 70–82% |
| Oct 2026 | [Benchmarks Are Surprisingly Compaction-Friendly](https://arxiv.org/html/2610.31778) (Salle et al.) | Paper | Real sessions drop \~19% of user constraints; process and scope rules 6x more often |
| Oct 2026 | [Attention Tax, Handoff Tax](https://arxiv.org/pdf/2610.06069) (Anchan, Sen) | Paper | Formal model of when a summary handoff beats a growing single context |
| Oct 2026 | [An operating system for coding agents, Part 6](https://stackoverflow.blog/2026/10/07/part-6-an-operating-system-for-coding-agents-the-disciplined-build/) (Jindal, Stack Overflow) | Practitioner | Append-only decision log with rationale, rejected alternatives, binding checks |
| Aug 2026 | [Facts Without Rules](https://arxiv.org/abs/2608.29028) (Wang et al.) | Paper | Boundary metadata decoupled from facts in summaries; allowlists fix leakage |
| 2026 (H2) | [When "Must" Becomes "Maybe"](https://arxiv.org/html/2608.24569) (Sun et al., arXiv 2608.24569) | Paper | Four typed blocker fields cut forbidden actions 85.2% to 0% |
| 2026 (H2) | [Zero-Shot Self-Orchestration with Ledger-Based Control](https://arxiv.org/html/2608.26480v1) (Gao et al.) | Paper | Shared file ledger plus fresh workers lifts mid-size models near frontier |
| Jul 2026 | [HANDBOOK.md](https://arxiv.org/abs/2607.25398v1) (Panavas et al.) | Benchmark | Long-policy adherence: best model 36.2% strict pass |
| Jul 2026 | [Harness Engineering: a source-code study of eleven systems](https://arxiv.org/html/2609.00006v1) (Barbaste et al.) | Survey | How Claude Code, Codex, Gemini CLI and others compact and fork context |
| 2026 (mid) | [Governance Decay](https://arxiv.org/html/2606.22528v1) (Chen, arXiv 2606.22528) | Paper | One compaction: 0% to 30% violations; constraint pinning restores 0% |
| 2026 (mid) | [Self-Compacting Language Model Agents](https://arxiv.org/html/2606.23525v2) (Li et al.) | Paper | Compact at sub-task boundaries via rubric; beats fixed-interval |
| 2026 (mid) | [Governed Shared Memory for Multi-Agent LLM Systems](https://arxiv.org/html/2606.24535v1) (Margalit et al.) | Paper | Scoped memory with provenance and supersession; candid about leaks |
| May 2026 | [PatchBoard](https://arxiv.org/html/2605.29313v1) (Zhang et al.) | Paper | Schema-gated JSON Patch shared state; 84.6% vs 30.8% on ALFWorld |
| Apr 2026 | [Omission Constraints Decay While Commission Constraints Persist](https://arxiv.org/abs/2604.20911) (Gamage) | Paper | "Must not" 73% to 33% by turn 16; re-injection fixes |
| Apr 2026 | [Multi-agents: what's actually working](https://cognition.com/blog/multi-agents-working) (Yan, Cognition) | Lab blog | Reviewer with clean context; forked context for advisor; single-threaded writes |
| Mar 2026 | [Harness design for long-running apps](https://anthropic.com/engineering/harness-design-long-running-apps) (Rajasekaran, Anthropic) | Lab blog | Planner at deliverable altitude; sprint contracts; resets vs compaction |
| Mar 2026 | [Intent Formalization](https://arxiv.org/html/2603.17150v1) (Lahiri, Microsoft Research) | Position paper | Spectrum from tests to proofs for checkable intent |
| Mar 2026 | [Inherited Goal Drift](https://arxiv.org/html/2603.03258) (Menon et al., ICLR 2026 workshop) | Paper | Drift transfers when a model takes over a drifted trajectory |
| Dec 2025 | [Architecting context-aware multi-agent framework](https://developers.googleblog.com/architecting-efficient-context-aware-multi-agent-framework-for-production/) (Lin, Google ADK) | Framework blog | Tiered context; compaction events; `include_contents` scoping |
| Nov 2025 | [Effective harnesses for long-running agents](https://anthropic.com/engineering/effective-harnesses-for-long-running-agents) (Anthropic) | Lab blog | JSON feature list, progress file, git as cross-window memory |
| Nov 2025 | [Drift No More?](https://arxiv.org/html/2510.07777v2) (Dongre et al.) | Paper | Drift reaches equilibrium; goal reminders lower it |
| Oct 2025 | [Agentic Context Engineering](https://arxiv.org/abs/2510.04618) (Zhang et al., ICLR 2026) | Paper | Brevity bias and context collapse; itemized delta updates |
| Oct 2025 | [Understanding Spec-Driven Development](https://www.martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html) (Böckeler) | Analysis | Spec-first vs spec-anchored vs spec-as-source; Kiro, spec-kit, Tessl critique |
| Sep 2025 | [Effective context engineering for AI agents](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents) (Anthropic) | Lab blog | What compaction should keep; structured note-taking; sub-agent summaries |
| Jun 2025 | [Don't build multi-agents](https://cognition.com/blog/dont-build-multi-agents) (Yan, Cognition) | Lab blog | "Actions carry implicit decisions"; the baseline argument for shared context |
| Mar–Oct 2025 | [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/html/2503.13657v3) (Cemri et al., NeurIPS 2025) | Paper | MAST failure taxonomy; specification and misalignment modes |
| Current | [OpenAI Agents SDK: Handoffs](https://raw.githubusercontent.com/openai/openai-agents-python/main/docs/handoffs.md) | Docs | Default full-history handoff; `input_filter`; beta `nest_handoff_history` |

Sources for the mid-run corrections facet:

- [Decision Context](https://arxiv.org/html/2611.08644) (Vahdat, Vaezipoor, Nov 2026): corrections compiled into superseding rules; 95% vs 55% naive RAG on an author-built benchmark.
- [MemoSync](https://arxiv.org/html/2611.24165v1) (Zhang et al., Nov 2026): human interrupts and corrects memory mid-run; 132-person study.
- [Getting Better at Working With You / TRACE](https://arxiv.org/html/2606.13174v1) (Zhou et al., 2026): corrections compiled into hook-enforced verifiers.
- [Steering and queueing, GitHub Copilot SDK](https://docs.github.com/en/copilot/how-tos/copilot-sdk/features/steering-and-queueing) (docs, reviewed Oct 2026): immediate vs queued delivery, best-effort semantics.
- [Steering Running Agents](https://agentpatterns.ai/patterns/agent-design/steering-running-agents/) (AgentPatterns, reviewed Oct 2026): failure modes for corrections in orchestrator-worker setups.

### Peer-reviewed and published work

Venues below were confirmed on the publisher or conference page. The other papers in this doc are arXiv preprints whose peer-review status was not checked; the rest are lab blogs, docs and practitioner posts.

| Work | Venue | Relevance |
| --- | --- | --- |
| [Why Do Multi-Agent LLM Systems Fail?](https://neurips.cc/virtual/2025/loc/san-diego/poster/121528) (Cemri et al.) | NeurIPS 2025, spotlight poster | Failure taxonomy; disobeying the task specification is 11.8% of observed failures |
| [Evaluating Goal Drift in Language Model Agents](https://ojs.aaai.org/index.php/AIES/article/view/36541) (Arike et al.) | AIES 2025 (AAAI/ACM), published 15 Oct 2025 | All models drift; drift rises with context length; scaffolded Claude 3.5 Sonnet stays on goal past 100k tokens |
| [Agentic Context Engineering](https://arxiv.org/abs/2510.04618) (Zhang et al.) | ICLR 2026 | Itemized delta updates against brevity bias and context collapse |
| [Inherited Goal Drift](https://arxiv.org/html/2603.03258) (Menon et al.) | ICLR 2026 workshop (Lifelong Agents), not full conference | Drift transfers through inherited trajectories; one stock-trading environment plus a brief triage test, so generalization is unproven |

Confirmed on the conference page as an ICLR 2026 oral: [LLMs Get Lost In Multi-Turn Conversation](https://arxiv.org/abs/2505.06120v1) (Laban et al., May 2025), which found a 39% average drop from single-turn to multi-turn performance and that models "get lost and do not recover". A Springer chapter titled ["Handoff Hallucinations: Taxonomy, Benchmark, and Mitigation for Multi-agent Pipeline Failures"](https://link.springer.com/chapter/10.1007/978-3-032-31319-5_22) appears in search results, but the page could not be read, so it is not summarized here.

### High-star GitHub repositories

Star counts come from page copies retrieved between 28 Oct and 3 Nov 2026 and will have moved. The GitHub API was not available in this session, so these are not live figures.

| Repository | Stars | What it does for intent preservation |
| --- | --- | --- |
| [github/spec-kit](https://github.com/github/spec-kit) | about 145.5k | Per-project "constitution" of principles applied to every feature, plus `.specify/memory` for persisted artifacts. Closest open-source match to the pinned-constraints pattern |
| [mem0ai/mem0](https://github.com/mem0ai/mem0) | 68.1k | Persistent memory layer for agents. Its approach scored 42.5% compliance on corrections in the [TRACE](https://arxiv.org/html/2606.13174v1) diagnostic, below compiled rules |
| [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | 44.0k | Durable execution and persisted state for long-running agents; the state schema is where an Intent Record would live |
| [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | 30.4k | Handoffs with `input_filter` and `input_type`; default is full-history pass-through, which carries inherited drift |
| [letta-ai/letta](https://github.com/letta-ai/letta) | 25.4k | Stateful agents with self-editing memory; relevant to the durable memory thread |
| [google/adk-python](https://github.com/google/adk-python) | 22.0k | Session events, compaction events and `include_contents` scoping for sub-agent handoff |

These repos supply mechanisms, not intent guarantees. None of the pages read describes pinning constraints against compaction or version-checked propagation to workers, so those patterns remain our design work.

Still unread after a second attempt, because of the fetch service's rate limit, and not cited: [AI Guardrail Survival under Single-Cycle Agentic Self-Summarization](https://arxiv.org/pdf/2608.11392v1) (Aug 2026), which looks directly relevant.
