Durable state and memory: how does work
survive failure and carry across runs?
As of ​Dec 9, 2026


Short answer
Work survives failure when every step boundary is journaled (inputs, outputs, side-effect
receipts, versions), and it carries across runs when the harness keeps raw records in an
external store and promotes only validated, versioned lessons into skills. Checkpointed
chat state alone does neither. Three rules follow for TurboGoost: (1) treat the run journal,
not the context window, as the source of truth; (2) wrap every mutating tool in an
idempotent, receipt-producing layer; (3) gate cross-run learning, because the 2026
evidence shows self-learned skills help only selectively and can collapse a run's score.


Critical lessons and patterns
Evidence strength: Strong = measured in a benchmark or profiling study; Moderate =
several independent practitioner or lab accounts, no controlled test; Weak = single source
or reasoning only. No source here is a confirmed peer-reviewed publication: all papers are
arXiv preprints, and I did not verify any venue.


 #      Lesson                 Evidence             Adopt                 Avoid

 1      A saved                Moderate: Diagrid    Append-only step      Treating chat
        checkpoint does        (vendor), Zylos,     journal; failure      history or a latest-
        not tell you which     Temporal (vendor),   detection and         state checkpoint
        side effects           Thoughtworks         restart outside the   as the recovery
        already ran, and                            agent process         log
        nothing restarts
        the run

 2      Mutating tools         Moderate:            Tool gateway with     Exposing raw
        must be                reasoning shared     idempotency keys      mutating tools to
        idempotent and         by Zylos, Diagrid;   and a receipt         the model
        leave receipts, or a   no experiment        check before any
        resume can repeat                           retry
        them




                                                                                                 1 / 13
#   Lesson                 Evidence               Adopt                  Avoid

3   Fresh sessions fail    Moderate:              Progress log plus      Free-form
    by overreaching,       Anthropic, Nov         git history; JSON      markdown status
    declaring victory      2025 (one lab, one     feature list the       files the model
    early, and marking     app)                   agent may only flip    may rewrite;
    work done                                     pass/fail; one         "done" claimed
    untested;                                     feature per            without a test
    structured                                    session; end-to-
    handoffs counter                              end checks
    this

4   Context resets         Moderate:              Make resets a          Hard-wiring reset
    versus                 Anthropic, Mar         switch; re-test per    logic tuned for
    compaction             2026                   model release and      one model
    depends on the                                remove parts that
    model; a harness                              are no longer
    fix can become                                needed
    dead weight

5   Memory failures        Strong-to-             Keep raw records;      Summarizing over
    come from the          moderate: profiling    filter, dedupe,        summaries;
    write path: stale or   study plus survey      version and            unfiltered auto-
    contradictory                                 contradiction-         save of
    records, drift from                           check on write;        reflections
    repeated                                      report cost beside
    summaries, one                                accuracy
    bad write polluting
    later steps

6   Learning skills        Strong for the risk,   Gate by validation,    Auto-injecting
    from your own          benchmark-             protect new skills     every learned skill
    runs is not reliably   specific:              during trial, retire   into every run
    positive and can       EvoClawBench           by measured utility
    collapse a model's                            (TrackRL, WikiSkill)
    score

7   Memory is an           Weak-to-moderate:      Provenance on          Letting one
    attack surface         survey, abstract       every record,          agent's output
    across write,          only, no               versioned stores,      become another's
    store, retrieve,       experiments            rollback               trusted memory
    share and rollback                                                   unchecked




                                                                                               2 / 13
 #       Lesson                Evidence                Adopt              Avoid

 8       Replay diverges       Weak: Zylos only        Version and hash   Resuming old
         when model,                                   these in each      runs on a newer
         prompt or tool                                journal entry      harness without a
         schema changes                                                   version check


Single most important pattern: the journal is truth, the context window is a view of it, and
long-term memory and skills are separate stores with their own admission gates.

Caveat on lesson 6: TrackRL trains a small model with reinforcement learning on ALFWorld
and AppWorld, and WikiSkill reports gains on five benchmarks. Neither tests a coding
harness, so the size of the gain for TurboGoost is unproven.


Key findings
 1. Checkpointing is not durable execution. A checkpoint records where a run stopped;
     it does not say which side effects already happened, nor restart the run. Diagrid's
     example is a crash mid-refund that a naive restart pays twice (Diagrid, Aug 2026).
     Vendor source, so the framing is promotional, but the failure mode is real and echoed
     independently (Zylos, Apr 2026).
 2. Replay boundaries are LLM calls, tool calls, shell, file writes, approvals and
    outbound messages. Record their results and return them on recovery, so a 10-step
     run failing at step 9 pays for step 9 only (Diagrid; Zylos).
 3. Replay breaks when versions drift. Hash model, prompt, tool schema, retrieval
    snapshot and policy versions into the journal; add one run-level retry budget to stop
    nested-retry storms (Zylos).
 4. Durability is becoming a default. Thoughtworks Radar put "ignoring durability in
     agent workflows" under Caution in April 2026 and advises starting with the
     framework's native durability (Thoughtworks). Temporal's Agent Harness (Aug 2026,
     explicitly early) wraps existing agent SDKs in an event-sourced workflow (Temporal).
 5. Across context windows, files and handoffs carry state. Anthropic's long-running
    app harness used files for inter-agent contracts, git for versioning, and structured
    handoff artifacts on context reset. Resets fixed "context anxiety" on Sonnet 4.5; Opus
     4.5 largely removed the need, so the harness dropped them (Anthropic, Mar 2026).
     Handoff design is model-dependent and should be re-tested per model.




                                                                                              3 / 13
 6. Memory is a systems workload, not just an accuracy problem. Construction (the
    write path) dominates lifecycle cost; per-session construction spans about 1 ms to
   about 10 s across systems, no system forgets by default, and async construction
   serves stale memory (Omri et al., no date on the page).
 7. Memory failure modes are write-side. Staleness, summarization drift, self-reinforcing
   wrong reflections and schema drift all stem from unfiltered writes.
   Recommendations: keep raw records, filter, dedupe and version on write, and report
   cost beside accuracy (survey, Mar 2026). A multi-session agentic benchmark drops
   near-perfect LoCoMo scorers to 40-60% (same survey).
 8. Learning across runs is selective and needs lifecycle control. EvoClawBench found
   the same skill mechanism lifting one model (90.97% to 94.50%) and wrecking others
   (77.77% to 0.99%) (EvoClawBench, Jun 2026). Managed libraries do better: TrackRL
   admits skills only if novel, protects them during incubation, and retires or removes
   them by measured utility (TrackRL, Oct 2026); WikiSkill keeps raw traces immutable,
   gates each skill change on validation, and rolls back rejects (WikiSkill, 2026). In
   WikiSkill, a 9B model with skills (47.4%) beat a 27B without (39.4%), which bears
   directly on cheap-model harnessing.

Second-pass findings:

   Long-running coding agents fail in three repeatable ways: overreaching in one
   session, declaring the project done early, and marking features complete untested.
   Anthropic's fix was an initializer agent, a progress log, git commits, and a JSON
   feature list agents may only flip from failing to passing, chosen because the model
   rewrote Markdown more readily (Anthropic, Nov 2025).
   Checkpointers differ in what they cover. Temporal says LangGraph checkpoints
   state but the run still lives in one process, so another system must detect the death
   and restart it (Temporal, Jul 2026, vendor source). Microsoft's Durable Task page says
   every state transition is checkpointed and completed LLM calls are not repeated, but
   it states no determinism rules, and its Agent Framework extension is in preview
   (Microsoft Learn, May 2026).
   Memory has a security lifecycle. The memory security survey frames attacks across
   six phases, Write, Store, Retrieve, Execute, Share and Propagate, Forget and Rollback,
   and proposes provenance, versioning and policy-aware retention (Lin et al., Apr 2026,
   abstract only).




                                                                                          4 / 13
Competing approaches

Approach           What survives     Side-effect    Cost /             Best for              Evidence
                   a crash           safety         complexity

Chat-history or    Conversation      None;          Lowest             Short, read-only      Zylos
session            only              unknown                           tasks
persistence                          which
                                     actions ran

Framework          Graph state at    Weak; code    Low                 Pause and             Zylos,
checkpointer       last step         before an                         resume, human         Thoughtworks
(state per step,                     interrupt may                     approval
e.g.                                 re-run
LangGraph)

Workflow           Full step         Strong if      Extra              Long, costly, side-   Temporal,
engine with        history;          tools are      infrastructure;    effecting runs        Diagrid
journal and        completed         idempotent     determinism
replay             steps return                     rules
(Temporal,         recorded
Restate,           results
Diagrid, Azure
Durable Task)

Files + git +      Work product      Git gives      Cheap; relies on   Coding and build      Anthropic
handoff            and next steps    rollback; no   handoff quality    tasks over many
artifacts          across context    receipts                          context windows
(Anthropic         resets
harness)

Cross-run          Facts and         n/a            Write path         Personalization,      Omri et al.,
memory store       experience                       dominates cost;    recurring work        survey
(vector, graph,    across sessions                  no forgetting by
agentic)                                            default

Managed skill      Distilled         n/a            Needs validation   Repeated task         TrackRL,
library with       procedures                       set and utility    families              WikiSkill,
gating                                              tracking                                 EvoClawBench




Design patterns for TurboGoost
These are proposals drawn from the sources above, not tested designs.

 1. Append-only run journal as source of truth. Stable run_id and step_id ; per step:
    inputs, outputs, versions (model, prompt, tool schema, policy), approvals, receipts,
    errors. Context windows are rebuilt from it (Zylos).



                                                                                                            5 / 13
 2. Idempotent tool gateway. The model never sees raw mutating tools. Each call records
   intent, runs with an idempotency key, stores a receipt, and checks it before any retry
   (Zylos; Diagrid's refund case).
 3. Scope-local journals for nested scopes. Each child scope owns its own journal and
    returns a result plus receipt references; the parent journals only the result. Resuming
   re-enters at the deepest unfinished scope. This is an inference from the journal model,
   not found in a source.
 4. Structured handoff artifact per scope or context reset. Goal, constraints, decisions
   with rationale, done and next, open risks, file and commit pointers. Keep it as a file
   under version control (Anthropic). Make resets optional and re-test per model, since
   Opus 4.5 made them unnecessary.
 5. Hash-bound approvals. Persist approver, time, expiry and a hash of the exact artifact
    reviewed; re-ask if the artifact changed (Zylos).
 6. Three stores, three lifetimes. Run state (journal, discarded after audit window),
    project memory (raw records plus filtered, deduped, versioned facts), and skills
   (validated procedures). Never promote straight from trace to skill (survey).
 7. Gated skill promotion with retirement. Propose a skill from failed or expensive
    traces, admit only if novel, hold in incubation, A/B against no-skill, roll back on
   regression, retire once the model internalizes it or utility drops (TrackRL, WikiSkill).
   Measure per model and per harness, because EvoClawBench shows large negative
   swings (EvoClawBench).
 8. Memory writes off the critical path. Treat construction as background work with
    admission control, and flag memory as stale until consolidated (Omri et al.).
 9. Chaos-test recovery. Kill the run after an LLM response, after an external success but
    before the local write, after approval but before the action, and during outbox publish
   (Zylos).
10. Run-level retry budget and a redaction policy for journals, since full traces can leak
    prompts, secrets and user data (Zylos).


Overlaps with other concepts
   Intent preservation (8): handoff artifacts and the journal are the storage layer for
   goals, constraints and rationale; that thread owns what goes in them.
   Context isolation (2): the return path from a child scope is a journaled result plus
   receipts.




                                                                                              6 / 13
    Recursive decomposition (1) and adaptive orchestration (3): resume must work
    when the scope tree changed mid-run, so the journal needs a plan-version field.
    Evidence-driven replanning (5): replanning appends to the journal rather than
    rewriting it, so earlier decisions stay auditable.
    Verification and escalation (6): hash-bound approvals and durable human pauses sit
    here.
    Harness-model interaction (7): WikiSkill's small-model uplift and Anthropic's reset
    findings are harness-for-cheap-model evidence.
    Concurrency, budgets, observability, security (new concepts): write ownership of
    shared stores, retry and cost budgets, journals as traces, and memory poisoning (see
    the memory security survey, abstract read in second pass: its framework covers six
    lifecycle phases, Write, Store, Retrieve, Execute, Share and Propagate, Forget and
    Rollback).


Open questions
    Does replay of LLM calls stay correct when the model, prompt or tool schema
    changes mid-run, or should a version change force a fresh scope?
    How should journals and memory be shared by parallel agents without write
    conflicts? No opened source covers this well.
    What validation set can gate skill promotion for open-ended coding work, where
    WikiSkill-style benchmarks do not apply?
    Is a workflow engine worth its infrastructure for TurboGoost, or is a journal plus
    idempotent gateway in the harness enough? No source compares them head to head.
    How do corrections made by a person mid-run enter the journal and any promoted
    memory?
    Which memory-poisoning defenses actually work? The security survey proposes
    provenance, versioning, policy-aware retention and a five-primitive governance
    framework, but its abstract reports no experiments and the body was not read.


High-star open-source repos
Star counts are from GitHub search on 2026-12-09. Only repo metadata (stars, last push,
description) was read, not the code, so treat the notes as unverified. Direct reads of the
repos were blocked in this session.




                                                                                             7 / 13
Stars     Repo                      Last       Relevance
                                    push

319,606   affaan-m/ECC              2026-12-   Agent harness with skills, instincts,
                                    07         memory; very popular, quality unknown

83,451    ruvnet/ruflo              2026-12-   Multi-agent swarm harness;
                                    08         coordination angle

70,239    mem0ai/mem0               2026-12-   Memory layer; the system profiled in the
                                    08         Omri et al. paper

66,867    hindsightai/hindsight     2026-12-   "Agent memory that learns"
                                    09

46,016    langchain-ai/langgraph    2026-12-   Checkpointed graph state; durable
                                    09         execution is a cited feature

43,397    volcengine/OpenViking     2026-12-   Context database unifying memory and
                                    09         knowledge

33,405    getzep/graphiti           2026-12-   Temporal knowledge graphs for agent
                                    08         memory

32,558    conductor-oss/conductor   2026-12-   Durable workflow and agent
                                    09         orchestration

25,687    letta-ai/letta            2026-10-   Stateful agents with self-managed
                                    18         memory; MemGPT lineage

14,547    lsdefine/GenericAgent     2026-12-   Self-evolving agent that grows a skill
                                    08         tree

12,606    MemTensor/MemOS           2026-12-   Memory OS for agents
                                    08

4,799     restatedev/restate        2026-12-   Journal-based durable execution engine
                                    08

3,988     letta-ai/letta-code       2026-12-   Coding agent that self-improves with
                                    08         experience

1,734     dbos-inc/dbos-transact-   2026-12-   Postgres-backed durable workflows;
          py                        09         lightweight alternative to a separate
                                               engine




                                                                                          8 / 13
Second-pass additions, same date and method: microsoft/autogen 61,978 stars;
crewAIInc/crewAI 61,641; temporalio/temporal 24,961; EverMind-AI/EverOS 14,078
(portable Markdown-native memory layer). Stars signal attention, not correctness:
several of the highest-star repos are broad harness bundles, so any adoption needs a
code read first.


Direct links: papers and repos
Papers (all arXiv preprints; abstract pages):


 Paper                                                    Link

 TrackRL: Trackable Skill Library Lifecycle               arxiv.org/abs/2610.25126
 Management for Agentic RL

 WikiSkill: Compiling Agent Experience into Skills        arxiv.org/abs/2608.27454

 Agent Memory: Characterization and System                arxiv.org/abs/2606.06448
 Implications of Stateful Long-Horizon Workloads

 EvoClawBench: Can Agents Learn Reusable Skills           arxiv.org/abs/2607.09711
 from Their Own Runs?

 Memory for Autonomous LLM Agents:                        arxiv.org/abs/2603.07670
 Mechanisms, Evaluation, and Emerging Frontiers

 A Survey of Agent Memory in the Second Half              arxiv.org/abs/2602.06052

 A Survey on the Security of Long-Term Memory in          arxiv.org/abs/2604.16548
 LLM Agents


Repos (GitHub, star counts as of 2026-12-09):


 Repo                           Link                                       Stars

 affaan-m/ECC                   github.com/affaan-m/ECC                    319,606

 ruvnet/ruflo                   github.com/ruvnet/ruflo                    83,451

 mem0ai/mem0                    github.com/mem0ai/mem0                     70,239

 hindsightai/hindsight          github.com/hindsightai/hindsight           66,867

 microsoft/autogen              github.com/microsoft/autogen               61,978



                                                                                       9 / 13
 Repo                        Link                                      Stars

 crewAIInc/crewAI            github.com/crewAIInc/crewAI               61,641

 langchain-ai/langgraph      github.com/langchain-ai/langgraph         46,016

 volcengine/OpenViking       github.com/volcengine/OpenViking          43,397

 getzep/graphiti             github.com/getzep/graphiti                33,405

 conductor-oss/conductor     github.com/conductor-oss/conductor        32,558

 letta-ai/letta              github.com/letta-ai/letta                 25,687

 temporalio/temporal         github.com/temporalio/temporal            24,961

 lsdefine/GenericAgent       github.com/lsdefine/GenericAgent          14,547

 EverMind-AI/EverOS          github.com/EverMind-AI/EverOS             14,078

 MemTensor/MemOS             github.com/MemTensor/MemOS                12,606

 restatedev/restate          github.com/restatedev/restate             4,799

 letta-ai/letta-code         github.com/letta-ai/letta-code            3,988

 dbos-inc/dbos-transact-py   github.com/dbos-inc/dbos-transact-py      1,734




Needs further review
Nothing below has been checked beyond a summary or a search result. Do not build on
these without the listed check.


 Item                        What is unverified               Check needed

 All 7 papers above          Venue; peer-review status;       Open each arXiv page; look
                             every page was read as a         up the venue or acceptance;
                             fetch-tool summary, not the      read the method and results
                             raw text                         sections

 WikiSkill, Omri et al.      Publication dates (inferred      Confirm the submission
 memory profiling            from arXiv IDs and cited         dates on arXiv; recheck the
                             works); WikiSkill's 63.3% and    results tables
                             68.1% results




                                                                                            10 / 13
Item                      What is unverified               Check needed

TrackRL                   Last 20,000 characters           Read the limitations; judge
                          unread; results use a 4B         whether the gains apply to an
                          model trained with RL on         inference-only coding
                          ALFWorld and AppWorld            harness

EvoClawBench              The collapse numbers (77.77%     Read the setup and failure
                          to 0.99%) could reflect          analysis; reproduce one case
                          runtime or harness bugs, not
                          skills

Security survey           Abstract only; its five          Read the full paper
                          governance primitives are
                          unnamed in what I read

Diagrid, Temporal,        Vendor claims, no                Test one engine against a
Microsoft pages           benchmarks; Microsoft's page     crash-recovery scenario of
                          is silent on determinism rules   our own

Zylos article             Third-party synthesis; its       Verify each recommendation
                          recommendations have no          against Temporal, Restate or
                          experiments behind them          LangGraph docs

Anthropic posts (Nov      First-party experience, not      Re-read the current text; test
2025, Mar 2026)           controlled tests; Mar 2026       the handoff pattern on a
                          page was modified Oct 2026,      TurboGoost task
                          so the text may have changed

Thoughtworks Radar        Short; its ring and date came    Open the entry and check
entry                     from a summary                   the current ring

All 14 star-count repos   Stars and descriptions only;     Read each README and
and the 4 added ones      code, license, maintenance       recent commits; re-pull the
                          and quality not read; counts     stars before citing
                          change daily; direct reads
                          were blocked

Highest-star harness      Likely broad bundles; whether    Read how they store state
repos (ECC, ruflo)        they implement durable state     before treating them as
                          at all is unknown                references

Parallel-agent write      No source found                  Handled by the concurrency
conflicts                                                  thread




                                                                                          11 / 13
Sources
All were opened via a fetch tool that returns a model-written summary of the page, not
the raw text, so read them as secondary extractions. Dates are as the page or arXiv ID
shows.


 Date                 Source                               Note

 2026-10-18           TrackRL: skill library lifecycle     Preprint; ALFWorld and
                                                           AppWorld results; last 20k
                                                           characters unread

 2026-08-28           WikiSkill                            Preprint, Google Research; page
 (approx., from ID)                                        shows no date, so the date is
                                                           inferred from the listing title

 2026-08-20           Temporal Agent Harness               Vendor blog; self-described
                                                           early, no benchmarks

 2026-08-14           Diagrid: checkpointing vs durable    Vendor marketing; claims
                      execution                            unverified

 2026-06 (approx.)    Agent Memory: Characterization       Preprint; no date on page, ID
                      and System Implications              suggests June 2026; profiling of
                                                           10 systems

 2026-06-23           EvoClawBench                         Preprint; mixed results; last 20k
                                                           characters unread

 2026-04-24           Zylos: durable execution for agent   Third-party blog; no primary
                      runtimes                             experiments, useful synthesis

 2026-04-15           Thoughtworks Radar: ignoring         Short practitioner entry
                      durability

 2026-03-24           Anthropic: harness design for        Lab engineering blog; modified
                      long-running apps                    Oct 2026

 2026-03-08           Memory for Autonomous LLM            Survey; last 20k characters
                      Agents (survey)                      unread

 2026-02 (v4 Aug      A Survey of Agent Memory in the      Survey; taxonomy only used
 2026)                Second Half                          lightly




                                                                                               12 / 13
 Date                  Source                              Note

 2026-04               Memory security survey              Abstract read in second pass
                                                           (v6, 2026-11-23); no experiments


Second pass opened the three results previously left unread; they are listed below.

Added in second pass (same caveat: summaries of the pages, not raw text):


 Date        Source                                 Note

 2026-07-    Temporal: LangGraph plugin             Vendor marketing; Public Preview; no
 16                                                 benchmarks

 2026-05-    Microsoft Learn: Durable Task for AI   Vendor docs; extension in preview;
 05          agents                                 silent on determinism rules

 2025-11-    Anthropic: effective harnesses for     Lab engineering blog; source of the
 26          long-running agents                    progress-file and feature-list pattern


Checks that did not add anything: the unread final 20,000 characters of EvoClawBench
and of the Mar 2026 memory survey were only task tables and references, so their text
was not missing findings. TrackRL and WikiSkill pages (last 20,000 characters of TrackRL)
remain only partly read. Venue: none of the papers was confirmed as peer-reviewed; treat
all as preprints.




                                                                                             13 / 13
