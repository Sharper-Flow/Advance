# Contracts between shippable pieces, and stamp consistency across them (proposal, not an agreement)

**Status:** proposal for Jon (research round R-C, completion tracker T29). Nothing here is approved. No technology, protocol, process model or vendor is selected; "piece" means a boundary with a stable contract, not a deployment. omp.sh is a working assumption [A §11] and nothing below depends on it.
**Builds on:** Jon's direction "We can ship in pieces as microservices that work together" [A §12]; minimum per-request context as the leading measure [A §11]; versioned records, supersede-only, stamps compared to detect stale results [A §9 P7]; promotion stages, lazy invalidation by stamp, stale withheld [A §9 P8]; park, don't guess [A §9 P3]; prohibitions outside the model, folders request but never grant [A §9 P10]; serialized test-gated merge [A §10]; the proposed cut in architecture §10b [P]; clause-level stamps and amendments in flight (D-06, D-07) [P round 8].
**Evidence:** [backstock/research/piece-contracts/](../../backstock/research/piece-contracts/README.md). Labels: [A] agreed, [P] earlier proposal, [N] new here, [E H/M/L] external evidence graded for its own domain, [T] my transfer of that evidence to TurboGoost (untested), [R] read earlier in Concord or Charcoal, [B] background engineering knowledge not re-read this round, [I] inference.
**Depends on parallel threads:** the minimum record schema thread (fields this proposal needs, §7) and the end-to-end walkthrough thread (mismatch scenarios to walk, §7).

## 0. The answer in one screen
1. **One home per fact, one sequence.** The Records piece is the only place any fact lives, and it stamps every write with a content revision and a store-wide sequence number (the watermark). Every other piece is stateless with respect to authority, or keeps only rebuildable caches. [N; E H pattern: optimistic concurrency, Concord's watermark packet]
2. **Every output carries its basis, kept beside it and never shown to a model.** A brief, a classification, a verification result, a question, a gap report: each records the watermark it was built at, the record revisions it read, the scope queries it ran, the versions of the scope resolver and record schema it used, and the work item's epoch. Agents never see or handle stamps; the harness attaches them to what agents emit. [N; T from session guarantees, phantom reads, fencing epochs]
3. **Check only at act points, atomically with the act, and lazily.** Eight act points (§2.3) re-validate the basis inside the same conditional write or serialized step that performs the act. Between act points nothing is checked and nothing is pushed. Notifications are hints for speed; correctness never depends on them. [N; E H fencing tokens, level-triggered reconciliation]
4. **Mismatch is classified, never silently repaired.** No change: proceed. Mechanical change to a cited record: proceed with early cutoff recorded. Semantic change or a new record in scope: the act fails closed and returns a bounded diff, routed by the round-8 amendment rules. Epoch mismatch: rejected outright. [N; P D-06, D-07]
5. **Cost:** zero model tokens; a handful of index lookups per act point. [I]
6. **Most pieces are harness-called.** Only two surfaces may be agent-facing, both optional and measured: on-demand lookup and one typed "emit" action. No piece's absence may trigger a fallback that loads more into a context. [N]
7. **The cut needs three corrections:** split out a Human Channel (the ask tool) and a Model Runtime Port as shared pieces, make the scope resolver one shared versioned function, and keep budget counting out of the fail-open Instrumentation piece. [N]
8. **Separate services cost more than one process except at trust boundaries.** Define contracts at piece granularity; deploy as few units as the trust boundaries require (about three). Jon decides (§8 Q1). [N; E M Fowler, Segment, Prime Video, Managed Agents]

## 1. The pieces after testing the cut [N]
Architecture §10b had eleven pieces. Testing it (§5) moves two responsibilities out and adds one shared function. Thirteen pieces, plus one library:

| # | Piece | Components | Agent-facing? | Outside the editable orchestration layer? |
|---|---|---|---|---|
| 1 | Records | C1 | No | Yes |
| 2 | Delivery | C2 | Optional on-demand lookup only | Yes |
| 3 | Authority | C3 | No | Yes |
| 4 | Human Channel (question broker, grill-me presentation) | split from Elicitation; also used by C3, C8, C10 | No (Jon-facing) | Yes |
| 5 | Elicitation | step 1 elicitor, catalogue, coverage | No | No (it is orchestration of asking) |
| 6 | Gap Finder | optional, advisory | No | n/a (advisory) |
| 7 | Model Runtime Port | C5's port, split from Run | No | Yes (the port), the agent inside it is not |
| 8 | Orchestrator (Run) | C4 | No | No: this is the editable layer [A skeleton D14] |
| 9 | Verification | C6 | No | Yes |
| 10 | Integration | C7 | No | Yes |
| 11 | Promotion | C8 | No | Yes |
| 12 | Enforcement | C9 | No (denials return as feedback) | Yes |
| 13 | Instrumentation | C10 | No | Yes |
| lib | Scope resolver | shared by Delivery, Authority, Enforcement, Records' scope queries | No | Yes; versioned, version recorded in every basis |

## 2. Stamps across pieces [N]

### 2.1 What a stamp is
| Stamp | Set by | Meaning | Analogue |
|---|---|---|---|
| **Revision** of a record | Records, on write | `id@rev`: per-id revision number with a content hash, as in the record-schema proposal [P R-A §2.2]; cites an immutable version forever | Concord revision-and-hash; Git object id [E] |
| **Sequence / watermark** | Records, on every write | Store-wide monotonic position; "as of W" | Salsa global revision, Kubernetes resourceVersion, Bayou version vector collapsed to one number [E] |
| **Basis** of an output | The piece that produced the output (harness code) | The record-schema proposal's `basis` field (`id@rev` list) [P R-A §2.1 field 11], **extended** for harness-derived outputs with: watermark W; scope queries run; scope-resolver version; record-schema versions; work-item epoch. The extension lives in the manifest or a sidecar, not in the record envelope | Session read-vector [E H]; Concord boot-packet watermark [R]; Salsa recorded dependencies [E M] |
| **Epoch** of a work item | Orchestrator, raised on every reassignment or restart | Fences out writes from a superseded agent run | Fencing token, read-generation fence [E H, E L agent report] |
| **Contract version** of a piece; **schema version** of a record | Piece owner; Records | Compatibility check between pieces | Pact can-i-deploy; schema-registry compatibility [E M, E H] |

Why scope queries are in the basis: a brief is "all mandatory records whose scope matches the working set". A rule *added* after W is in no read set, so a per-record check never sees it (the phantom problem) [B; T]. The currency question is therefore "has any record matching these scope queries, or any record in the read set, changed after W?". Records answers it from a scope-keyed change index.

### 2.2 Rules that hold across every piece
- **R1 One home.** A fact exists only in Records. Pieces may cache, but a cache is never cited; bases cite Records revisions only.
- **R2 Supersede, never edit** [A §9 P7]. Revisions are immutable; a newer revision supersedes. Moved, never deleted.
- **R3 Conditional writes.** Every write names the revision it expects to replace (or "create if absent"). Records rejects a mismatch with a conflict; the writer re-reads. [E H optimistic concurrency]
- **R4 Check atomically with the act.** A currency check followed later by an act is not a check. The basis is validated inside the conditional write (Records) or inside the serialized merge step (Integration). [E H Kleppmann: "You cannot fix this problem by inserting a check ... just before writing back"]
- **R5 Session guarantees per work item.** Monotonic reads: every piece serving a work item reads at a watermark not older than the work item's last basis (so a verifier never checks against an older Contract than the builder used). Read-your-writes: a work item's later briefs include its own accepted outputs. [E H Terry et al.; T]
- **R6 No outbox-free dual writes.** A piece that changes a record and emits an event does both in one Records write, or lets the event be derived from Records' change log. Consumers dedupe by record id and revision. [E M outbox]
- **R7 Notifications are hints.** Pieces may subscribe to Records' change feed to act sooner (for example to checkpoint work affected by an approved amendment, D-07). A lost notification costs time, never correctness, because act points re-validate. [B level-triggered reconciliation]
- **R8 Stamps never enter a model context.** The basis is stored beside the output. Agents receive briefs without stamps and emit records without stamps; the Orchestrator attaches the basis of the brief and the epoch to everything an agent emits. Agents therefore cannot forge, drop or misreport a stamp, and stamps cost zero context. [I]
- **R9 Readers are backward-transitive.** Records are kept forever, so a reader must handle every older record schema. New fields default; a field marked must-understand makes authority pieces fail closed when they do not understand it, while advisory pieces ignore it with a label. [E H schema compatibility; B critical extensions]
- **R10 No wall clocks for ordering.** Order comes from the Records sequence. Wall-clock time is a label (and a soft budget [P D-11]).

### 2.3 Act points: where the basis is checked
| Act point | Piece that checks | What must still be current | On mismatch |
|---|---|---|---|
| A1 Admit a task | Authority (classification written conditionally) | Ownership, reserved-list, waiver records and scope queries used to classify | Re-classify; if the class rises (now reserved), park [A §9 P3] |
| A2 Issue a brief | Delivery | Nothing to check: the brief *pins* W. This is where a basis starts | n/a |
| A3 Show a question to Jon | Human Channel, before display | The clauses and records the question was built from | Mechanical change: show. Semantic: withdraw and regenerate before Jon sees it |
| A4 Record Jon's answer | Elicitation via Records | The question's basis | Answer is stored against the question's basis. If a cited clause changed semantically after Jon answered, ask one short reconfirm, never silently re-map the answer (§8 Q3) |
| A5 Start verification | Verification | Verifier's W is not older than the increment's basis W (R5) | Re-read at a newer W; never verify against older intent |
| A6 Merge | Integration, inside the serialized step | Increment's basis (cited clauses, mandatory-set scope queries, classification), verification evidence bound to the commit under test, epoch | Fail closed: rejection payload with the diff of changed records, not a rewrite [A §10] |
| A7 Promote | Promotion, inside Records' conditional write | Proposal's basis and evidence; same-slot conflicts [P D-12] | Fail closed; route to owner if conflict [A skeleton D10] |
| A8 Start or continue enforcement config | Enforcement self-test at start of each run | The policy records the deployed configuration was derived from | Fail closed for new runs until redeployed (§3 piece 12) |
Not checked (by design, labelled instead): on-demand lookups, gap reports, instrumentation reports, and investigator findings until they reach A7.

### 2.4 Mismatch classes
| Class | Condition | Result |
|---|---|---|
| M0 | No record in the read set or matching the scope queries changed after W | Proceed |
| M1 | Changes after W exist, none in the read set or scopes | Proceed. This is what makes the scheme cheap: unrelated churn costs nothing |
| M2 | A cited record changed, and a deterministic diff classifies the change as mechanical (or its owner tagged it non-semantic when approving it, D-06) | Proceed; record the early cutoff in the event log [E M Salsa backdating] |
| M3 | A cited record changed semantically, or a new record now matches a scope query | Fail closed at this act point; bounded diff returned; handled by D-07 (park at boundary, resume fresh from the diff; accepted work marked suspect) |
| M4 | Epoch mismatch | Reject; the superseded run's output is discarded, its findings may be re-proposed by the current run [E L agent report; E H fencing] |
| M5 | Unknown must-understand field, resolver version or contract version | Authority pieces fail closed; advisory pieces skip with a label |

### 2.5 Cost [I]
Per act point: one read of the basis (stored beside the output, typically tens to a few hundred record ids), one query to Records' scope-keyed change index for "changed after W", and a comparison. No model call, no tokens, nothing in any context. The only model-cost path is M3, which is a real change that would cost rework anyway. The design avoids the two known failure modes from round 8: shipping stale work ("restore") and discarding valid work ("reset") [E L-M TRACE, via R8-A].

## 3. Contracts, piece by piece [N]
Format: **Offers**; **Requires**; **Writes** (record classes it may write, enforced by Records against a writer table owned by Enforcement); **Guarantees**; **Assumes**; **Failure** (closed or open); **When absent** (what the others do); **Caller and context cost**.

**1. Records.** *Offers:* read by id and revision; read by scope at a watermark; conditional write and supersede; basis check (read set plus scope queries after W); change feed after W; schema registry; writer-class check. *Requires:* an authenticated caller identity from the perimeter. *Writes:* nothing of its own except stamps. *Guarantees:* R1 to R3, R9, R10; immutable revisions; total order of writes; conditional writes linearizable; protected classes (Intent Contract, ownership, acceptance suite) writable only through their gated route [A §9 P8]. *Assumes:* host protection of the protected set exists (Enforcement). *Failure:* writes fail closed (no write without durable acknowledgement); reads unavailable means every act point fails closed. *When absent:* no new work starts, nothing merges or promotes; agents already running finish their step, and their output waits. Jon can still read the files. *Caller:* harness only; zero standing context. Illustration only, not a selection: a version-controlled repository plus a small scope index can provide every property here.

**2. Delivery.** *Offers:* build-brief(work item, role, declared working set) returns brief, mandatory set, manifest and basis; on-demand lookup of non-mandatory material, labelled, stale shown only on request [A §9 P8]. *Requires:* Records at a watermark; scope resolver; role ceilings. *Writes:* manifests (to the event store via Records). *Guarantees:* deterministic (same inputs and W give a byte-identical brief); mandatory set complete for the declared working set [A skeleton D4]; stale and superseded withheld; brief within the per-step cap [P D-08]; **if the mandatory set does not fit the cap, refuse and ask the Orchestrator to split the task; never truncate a mandatory item** [A §7]. *Failure:* closed. *When absent:* no agent starts; there is deliberately no fallback such as "deliver the whole Contract". *Caller:* harness; lookup may be agent-facing (§4).

**3. Authority.** *Offers:* classify(observable facts, scope) returns proceed (agent-owned), applies (covered constraint), reserved (park with question), ownership-unclear (one ownership question) [A §9 P1, §11; P D-02]; record waiver, stop, approval. *Requires:* Records; scope resolver; facts from the Orchestrator or Integration (paths touched, dependency and schema diffs, budget). *Writes:* classifications, parked questions, waivers, stops, approvals. *Guarantees:* a pure function of facts and records at W; never uses the proposer's description as input [A §9 P1]; classification carries its basis. *Failure:* closed, meaning **treat as reserved and park** [A §9 P3]. *When absent:* admission stops; independent work already admitted continues to its next act point. *Caller:* harness.

**4. Human Channel.** *Offers:* enqueue questions with dependency order, recommendation and consequence; present one at a time to Jon (grill-me) [A §12]; return answers as records; deliver reserved-decision cards, parked questions and the end-of-work report. *Requires:* Records; Jon's interface. *Writes:* answer records (author Jon, verbatim provenance not delivered [P D-04]). *Guarantees:* a question is shown only if its basis is still current (A3); a dependent question is released only after the one it depends on is answered; nothing is ever answered on Jon's behalf; one question at a time to Jon regardless of how many pieces enqueue. *Failure:* closed: questions wait. *When absent:* reserved and Jon-owned items park; agent-owned work continues [A §9 P3]. *Caller:* harness pieces (Elicitation, Authority, Promotion, Instrumentation); agents reach it only through an emitted question record.

**5. Elicitation.** *Offers:* run the ownership pass and per-area elicitation [P D-02, D-03]; coverage report. *Requires:* Records; Human Channel; Model Runtime Port (fresh elicitor and investigator contexts); Delivery (to build the elicitor's one-area brief); Gap Finder optionally. *Writes:* ownership records (proposed, Jon confirms), elicited clauses, catalogue dispositions, coverage report. *Guarantees:* each elicitor context sees one area only; questions carry their basis; clauses are scope-tagged records, not transcripts. *Failure:* closed for writes to protected intent (only Jon-confirmed answers become clauses). *When absent:* work runs with whatever Contract exists; uncovered user-owned choices park through Authority (the J2 residue grows). *Caller:* harness.

**6. Gap Finder.** As in the gap-finder proposal [P G1 to G6]. *Offers:* at most k ranked gaps with evidence ids and question seeds. *Requires:* Records (clauses, catalogue, reference sets at W). *Writes:* gap reports only (advisory class); never closes an item or writes a clause [P G3]. *Guarantees:* report carries its basis; re-run is cheap, so a stale report is discarded rather than repaired. *Failure:* **open**: elicitation continues on the catalogue and dependency map. *When absent:* the coverage report says "gap finder not run". *Caller:* harness.

**7. Model Runtime Port.** *Offers:* run one model context on exactly a given brief and tool set; return emitted records and the runtime event stream. *Requires:* a base harness capable of fresh sessions, per-agent tool narrowing and an event stream [architecture §3 requirements 1, 5, 6]. *Writes:* runtime events (through Records, R6). *Guarantees:* the context contains the brief and nothing else of TurboGoost's; per-call context size is measured. *Failure:* closed. *When absent:* nothing that needs a model runs (elicitation, building, verification, grey-zone checks); deterministic pieces still work. *Caller:* harness. This is the **only piece coupled to the base harness**; swapping omp.sh for another base touches this piece alone [A §11].

**8. Orchestrator (Run).** *Offers:* work-item lifecycle, increments, decomposition, admission requests, budget allocation inside Jon's ceiling [P D-11], the reduce step for parallel results. *Requires:* everything above through their contracts. *Writes:* work-item state, epochs, increments on branches, agent-emitted records **stamped with the brief's basis and the epoch** (R8). *Guarantees:* never holds authority; cannot write policy, protected or promotion records (writer table); raises the epoch on every reassignment. *Failure:* closed for its own steps. *When absent:* nothing new runs; all durable state survives in Records and resumes from it [E M Managed Agents "wake" pattern]. *Caller:* the top-level harness loop; it is the editable layer [A skeleton D14].

**9. Verification.** *Offers:* evidence record bound to (commit under test, acceptance-suite revision, cited clause revisions). *Requires:* Delivery (verifier brief built from the Contract and acceptance suite only, never the builder's reasoning [A §9 P8]); Model Runtime Port; Records. *Guarantees:* A5 monotonic reads; evidence is immutable and version-bound. *Failure:* closed: no evidence, no merge. *When absent:* increments wait on branches. *Caller:* harness.

**10. Integration.** *Offers:* serialized, test-gated merge or a rejection payload [A §10]. *Requires:* evidence (Verification), classification (Authority), basis check (Records), the repository host. *Writes:* merge records, rejection payloads (bounded: changed record ids, clause diff, failing checks). *Guarantees:* A6 inside the serialized step, so check and merge are atomic; the queue position is the fence. *Failure:* closed. *When absent:* nothing merges; work continues on branches. *Caller:* harness and the repository host.

**11. Promotion.** *Offers:* stage transitions [A §9 P8], supersede and rollback, conflict check by slot key [P D-12], taint caps [P D-12]. *Requires:* Records, Authority (for reserved classes), Human Channel (owner acceptance), Verification evidence. *Writes:* promotion records. *Guarantees:* A7 atomic; gate outside the proposer. *Failure:* closed. *When absent:* findings stay task-local; work continues; nothing durable changes, which is safe. *Caller:* harness.

**12. Enforcement.** *Offers:* host, CI, OS and role-ceiling configuration derived from policy and isolation-profile records [P D-14]; the writer table Records uses; denials as feedback. *Requires:* Records (policy records at W). *Writes:* deployed-configuration records carrying their basis; denial events. *Guarantees:* A8: a startup self-test fails closed if the deployed configuration's basis is behind the current policy records, or if isolation is not in force [P D-14]. Budget **ceilings are counted and enforced here**, not in Instrumentation (§5 C4). *Failure:* closed. *When absent:* no run starts. *Caller:* launcher, host and CI.

**13. Instrumentation.** *Offers:* measurement (per-request context size, the leading measure [A §11]), end-of-work report [A §3], overlap metrics [A §10]. *Requires:* Records' change log and the runtime event stream. *Writes:* reports (derived, rebuildable). *Guarantees:* never the only home of any fact; every report cites the watermark it was built at. *Failure:* **open**: work continues and Instrumentation catches up from the change log, losing nothing because every authoritative fact and runtime event is already in Records (R6). *When absent:* reports lag. *Caller:* harness; reports go to Jon through the Human Channel.

**Scope resolver (library).** One function, versioned, used by Delivery (mandatory set), Authority (ownership lookup), Enforcement (protected paths) and Records (scope index). Its version is in every basis, so a resolver change is detectable as M5 and re-resolution is forced at the next act point. Two implementations of "what applies here" would let a rule be delivered under one reading and classified under another [I].

## 4. Agent-facing surface and the context rule [N]
Rule: **no interface may enlarge an agent's context** [P §10b]. Made concrete:
1. Stamps, bases and epochs never enter a context (R8).
2. Pieces reach an agent only through a brief (Delivery) or one bounded item in the next brief (a rejection payload or verifier finding, capped [P D-13]).
3. At most two agent-facing actions, each optional: **lookup** (Delivery's on-demand tier, labelled) and **emit** (one typed action for increment ready, finding, question, amendment proposal). Option B is zero tools: the agent writes typed files to an outbox folder in its workspace that the Orchestrator collects; this has no tool schema but needs format instructions, which are standing tokens too. Which is smaller is an empirical question for the pilot [E M: tool definitions loaded up front "waste tokens, increase latency, and degrade model performance", MCP client guidance; measured omp floor about 1.9k tokens with four tools and a replaced prompt, base-harness research].
4. No absence fallback may load more: a missing Delivery never becomes "send the whole Contract"; a missing Gap Finder never becomes "have the elicitor review everything".
5. Every other piece is harness-called and costs zero standing context.

## 5. Testing the cut [N]
**Boundaries in the wrong place**
- **C1. The ask tool belongs to no single piece.** §10b puts it inside Elicitation, but Authority (reserved cards, ownership questions), Promotion (owner acceptance) and Instrumentation (report) all need Jon. With four owners of the channel, grill-me's "one question at a time" cannot be guaranteed. Split out the **Human Channel**.
- **C2. The model runtime is not only Run's.** Elicitation, Verification, the Gap Finder's divergence readings and Promotion's pairwise verifier all need fresh model contexts. Bundling the port into Run would make all of them depend on the orchestrator. Split out the **Model Runtime Port**; this also isolates the base-harness coupling to one piece.
- **C3. Scope resolution is duplicated.** Delivery and Authority (and Enforcement) each compute "what applies to this scope". Make it one versioned function (library) whose version is stamped.
- **C4. Budget counting cannot live in a fail-open observer.** Round 8 assigned counting to C10 [P D-11 says counting sits elsewhere than the orchestrator]. Instrumentation should be fail-open, so counting and hard ceilings move to Enforcement; Instrumentation reports.
- **C5. Verification evidence versus the merged commit.** Verification tests the branch commit; the queue tests main plus queued changes. Proposed rule: acceptance evidence is valid for the merge if the increment's basis passes A6 (no M3) and the deterministic gates pass on the merged result; acceptance re-runs only on M3. This needs the walkthrough thread to test it (§7).

**Pieces that must ship together**
- Records with the host protection of the protected set (part of Enforcement); otherwise the Intent Contract is writable by anything.
- Integration with Verification, or Integration with at least the deterministic test gate [A §10 "test-gated"].
- Promotion with Authority (reserved classes need classification) and the Human Channel (owner acceptance).
- Orchestrator with Delivery and the Model Runtime Port.
- Not coupled: Gap Finder (advisory, fail-open) and Instrumentation (fail-open, catches up).

**Smallest useful first slice.** Two candidates; both share the Records contract, which comes first either way.
| Slice | Pieces | What it proves | What it does not |
|---|---|---|---|
| **S1 value-first** (recommended to start) | Records, Human Channel, Elicitation, Model Runtime Port, host protection of the Intent Contract, Instrumentation-lite (context size per request) | Answers become scoped records, not standing context; per-request peak context stays flat as the Contract grows (the leading measure); grill-me works end to end; stamp mechanics on a real flow: a question built on a clause Jon then revises is withdrawn or reconfirmed (A3, A4); the elicitation miss baseline (experiment E1) | Rule-delivery completeness; merging; promotion |
| **S2 risk-first, in parallel** | Records, scope resolver, Delivery, against fixed record fixtures; no model, no Jon | Mandatory-set completeness and phantom detection (a rule added after W is caught) on fixtures: the cheap no-model half of experiment E2, plus E3's stamp replay | Anything about elicitation or human time |
S1 matches the §10b order and Jon's emphasis on up-front elicitation [A §11, §12]; S2 costs no human time and attacks the riskiest claim (J1), so it can run beside S1.

## 6. Where separate services add cost or risk [N; E M]
Honestly: for a single owner, separate deployments cost more than one process on every axis except the trust boundary and independent replacement. Partial failure becomes normal and needs the fail rules above; check-and-act needs conditional writes instead of a local transaction; dual writes need the outbox rule; version skew needs compatibility rules or lockstep deploys (the "distributed monolith" Segment escaped from, with 140+ services and library drift) [E M]. Early boundaries are hard to get right and costly to move [E M Fowler]. Prime Video's 90% cost drop came from removing per-step orchestration and intermediate storage between services [E M, self-reported]. Against that, Anthropic's split of session, harness and sandbox bought recovery, a credential boundary and faster starts [E M], and TurboGoost's agreements already require gates the agent cannot reach [A §9 P10, skeleton D14]. Context load is unaffected either way when pieces are harness-called.
**Options for deployment granularity (Jon's choice, §8 Q1):**
| Option | Shape | Gains | Costs |
|---|---|---|---|
| D1 one unit | All pieces as modules in one program, plus host and CI rules | Cheapest; atomic local checks | Gates share a process with the editable layer; weakest trust boundary |
| **D2 trust zones** | About three units: agent side (Orchestrator, Runtime Port, Elicitation); authority side (Records, Delivery, Authority, Verification, Integration, Promotion, Enforcement, Instrumentation), much of it at the repository host and CI; Human Channel. Gap Finder separate only if its index is heavy | The boundary the agreements need; a few units to run | Cross-zone conditional writes and fail rules needed (specified above) |
| D3 one per piece | Thirteen services | Maximum independent shipping | Segment-style overhead and skew for one owner |
In all three, contracts stay at piece granularity, so moving from D1 or D2 to D3 later needs no redesign.

## 7. Dependencies on the parallel threads
**Minimum record schema thread** (its proposal has landed: [minimum-record-schema-and-contract-testability-2026-12-11.md](minimum-record-schema-and-contract-testability-2026-12-11.md)). It already carries `id`, per-id `rev` with content hash, `supersedes`, `scope`, `slot`, `basis`, kind and the writer table, which this proposal reuses unchanged. Two additions this proposal needs from it: (1) a **store-wide sequence** stamp written by Records alongside `rev`, so a watermark exists; (2) its stale rule (a basis entry has a newer accepted rev) misses **phantoms**, so for briefs, classifications and other scope-derived outputs the stale test must also ask whether a new record now matches the scope queries the output ran. **Both were adopted by the schema thread on 2026-12-11** (harness stamp `seq`; a phantom clause in its stale derivation, section 2.3). Full list of what this proposal assumes: record id; revision (content hash); sequence number assigned by Records; supersedes pointer [A]; scope as a resolvable value (for scope queries and the scope-keyed change index); record class and writer class; schema version; per-field must-understand flag; slot key for binding records [P D-12]; clause ids inside the Intent Contract [P D-06]; and, on derived outputs, a basis (watermark, read set, scope queries, resolver version, schema versions, epoch). Whether the basis is a record field or a sidecar record is the schema thread's call.
**End-to-end walkthrough thread** should walk these mismatch paths: (a) Jon revises a clause while a question built on it is queued (A3) and after he answered it (A4); (b) a new mandatory rule is added in a task's scope after its brief was built (phantom, M3); (c) an agent run times out, is restarted, and the old run's output arrives late (M4); (d) a policy record tightens while runs are active (A8); (e) verification passed on the branch commit, then main moves under a semantic clause change before merge (C5); (f) each piece absent in turn, checking the "when absent" lines.

## 8. Questions for Jon (each with a recommended answer)
1. **How finely should the pieces be deployed: one unit (D1), about three trust zones (D2), or one service per piece (D3)?** Recommended: D2, with contracts written per piece so a later split needs no redesign.
2. **First slice: start with Records, the question channel and elicitation (S1), and run the no-model rule-delivery check (S2) beside it?** Recommended: yes to both.
3. **When a clause you answered from changes in meaning before your answer is used, should you get a one-line reconfirm, or should the agent re-map your answer?** Recommended: a one-line reconfirm, never a silent re-map; and a queued question whose basis changed is withdrawn and regenerated before you see it.
4. **May the agent-facing surface be at most two optional actions (lookup and emit), with the zero-tool outbox variant compared in the pilot?** Recommended: yes; the pilot keeps whichever has the smaller measured standing context.
5. **When a policy record changes during active runs, block new runs until enforcement is redeployed and re-check running work at the queue, rather than halting everything immediately?** Recommended: yes, with one exception: a tightened prohibition you mark urgent halts active runs.
6. **May a change count as mechanical (proceeds without rework) only through a fixed deterministic diff class, or when the owner tags it non-semantic while approving it?** Recommended: yes; everything else is treated as semantic.

## 9. What should change in the maintained documents (for the thread that maintains them; not edited here)
- **architecture-components-and-flows.md §10b:** replace the eleven-piece table with the thirteen pieces plus the scope-resolver library (§1); add the three properties "one home per fact", "basis beside every output, never in context", "check at act points atomically". **§3 interfaces table:** add the basis to every crossing and the act-point column. **§10 joins:** add J25 stale question at Jon (A3, A4), J26 shared scope resolver, J27 evidence commit versus merged commit (C5), J28 enforcement configuration drift (A8), J29 epoch fencing on reassignment (M4). **§10a J9 row:** counting moves from C10 to C9.
- **turbogoost-architecture-plan.md Part 3 item 12:** point to this proposal; first slice reads "Records, Human Channel and Elicitation, with the rule-delivery check in parallel".
- **completion-tracker.md:** T29 to "Proposed, awaiting Jon" with this file as the source and R-C done; add Q1 to Q6 above as D-25 to D-30 (or fold Q1 and Q2 into D-16); add experiment notes: E2 gains the phantom case, E3 gains the epoch and must-understand cases.
- **architecture-map.md:** a node for the Human Channel and the Model Runtime Port.
