# What to take from Concord: ranked recommendations for Jon

Date 2026-12-11. **Update: Jon approved these recommendations as written (principles section 10).** Original text: External research plus recommendations for Jon to approve. **Nothing here is a decision.** It goes deeper on the keep side of `../concord-and-base-harness/01-concord-deep-read.md` (K1-K10) and checks each candidate against `core/agreements/principles-and-decisions.md` including section 9 (P1-P10, approved 2026-12-11).

Source: `github.com/Sharper-Flow/concord`, default-branch HEAD `2325197` (2026-12-09), read as a shallow clone. Paths below are repo-relative. Labels: **[SOURCE]** read in the repo; **[INFERENCE]** my judgment; **[UNVERIFIED]** not read or not run. I did not run Concord, so "works" below means "has a clear mechanism with a recorded rationale and checks in the repo", not "shown to improve outcomes" (no outcome data exists; it is a single-maintainer project).

**Working assumption from Jon:** omp.sh as the working base, not committed. For each item I note what ties it to Concord's current OpenCode adapter. Concord's host-specific surface is small [SOURCE]: the adapter registers tools through `ctx.tool.transform`, one `context` hook, generates OpenCode agent definitions with OpenCode permission rules (`contracts/agent-primary-profiles.v1.json`, `scripts/generate-agent-profiles.py`), qualifies the host with `opencode debug agents` (`scripts/qualify-opencode-host.py`), and relies on OpenCode's native Task tool for delegation. Whether omp offers equivalents for each is covered in `../base-harness-field-comparison/`; I have not built any of them on omp.

## Summary ranking

Ranked by (fit with agreements) x (low cost) x (portability), highest first. Rank is my recommendation only.

| # | Candidate | Fit with agreements | Context/token cost | Carry-over | Tied to OpenCode adapter? |
|---|---|---|---|---|---|
| 1 | Authority by location plus reviewed route (the "law folder") | Strong: sections 5, 6; P7, P8, P10 | None at runtime (read on demand) | As is, reshape the file schema | No (Git and CI) |
| 2 | Promotion ladder with revision-and-hash citation | Strong: P8 stages, P7 | None; review time | Reshape to our three stages | No |
| 3 | Enforce stable rules in CI, not prose | Strong: section 4, P6, P7 | None; maintenance cost | As is as a principle; keep checks few | No |
| 4 | Stated goal kept; discovered work forward-links; independent review; premise confirmation | Strong: section 5 (Intent Contract), P1, P2 | Small | Reshape (make independence attested) | Partly (uses host Task for review) |
| 5 | Closed list of human-reserved decision classes | Equivalent to P1, which is stronger | About 1 short section of prompt | Already covered by P1; borrow wording | No |
| 6 | Derive facts at their owner; mutation results carry a version pin and derived next actions | Good: section 3, P7 stamps | Per-call payload, bounded | Reshape | Yes (tool surface and envelope) |
| 7 | Bounded boot packet with digest references and stale-reference refusal | Good: section 7, resume without transcripts | Bounded at 65,536 bytes; typical not measured | Reshape smaller | Yes (launch prompt, `session-prepare`) |
| 8 | Capability recomputed per call from policy intersected with resolved scope | Good: P10, concern 14 | Small | Reshape | Yes (envelope identity fields) |
| 9 | Summaries never carry authority | Good: section 7 | None | As is | No |
| 10 | State-asserting scenarios and a tool-surface budget | Good: concern 13, token goals | None at runtime | Reshape (add token numbers Concord lacks) | Partly |
| 11 | One-question-at-a-time asking protocol | Fits P3 | About 870 words | As is, trim | No |
| 12 | Role profiles generated from one contract | Fits P10 | None (host config) | Host-dependent | **Yes** |
| 13 | Maturity promotion ladder with evidence bars | Weak-to-moderate: P8 style, product-specific | None | Optional | No |

Items I recommend **not** taking are listed at the end.

## Candidates in detail

### 1. Authority by location plus reviewed route

- **What it is in Concord.** A Product's current law is exactly the files under `.concord/law/` on the default branch; the first subdirectory gives the kind (`constitution/`, `specs/`, `decisions/`). "Folder membership supplies acceptance. No manifest, record shard, query answer, catalog, or database row confers or removes law status." Law is enacted by an independently reviewed PR with required checks, retired by deleting the file; unmerged branch content is "candidate text, not current law". Reads resolve one default-branch commit into an immutable snapshot; a file's revision is the SHA-256 of all its bytes. AGENTS.md is "host instruction, not law" [SOURCE `.concord/law/constitution/law-folder-authority.md`].
- **Why it works.** Authority cannot drift from where the file physically is and how it got there; there is no second index to keep in sync ("No second law index or SQLite law cache exists"). An agent cannot make something law by writing a database row.
- **Fit.** Directly implements "retrieved material is evidence, not authority because it was found" and "git alone does not enforce approval, so repository or harness protections are needed" (section 5-6). Maps to P10 (a folder is a scope and home, never an authority) only partly: Concord's folder *is* the authority, whereas P10 says a folder is never an authority and roles/protections live where the agent cannot write. These differ; the reconciliation is that authority comes from the *protected review route on that location*, not from the folder per se. [INFERENCE]
- **Cost.** No per-turn tokens: law is read on demand. The full corpus is large (decisions 720 KB, specs 347 KB, constitution 31 KB, about 1.1 MB), so the cost of this pattern is governance volume and review effort, not context. [SOURCE du]
- **Carry-over.** Idea carries as is. Needs reshaping: Concord's single "authority.tier" front matter and kind-by-directory do not model P7's separate strength, owner, status and supersedes fields; a TurboGoost record schema would add them. Protection depends on branch protection and required review in Git hosting, not on the harness. [INFERENCE]
- **omp tie.** None in the pattern itself. The harness-level protected-path rule for law files (so an agent cannot edit them directly) is a host feature: omp's `restrictedFolders` or a `tool_call` extension; opencode's policy layer. Both exist in docs; shell-redirect bypass applies to both.

### 2. Promotion ladder with revision-and-hash citation

- **What it is.** Observation (unproven) to `lesson` (proven, product-scoped markdown file published by a reviewed PR) to `decision`/`spec` (law, via reviewed PR into the law folder). A graduation "names a file revision, never a moving document", cited by path, commit and SHA-256; "Concord records no runtime event for a graduation" [SOURCE `CD-0106-lesson-owns-the-knowledge-ladder.md`, `CD-0026-learning-capture.md`]. Lessons are candidate text until the PR merges.
- **Why it works.** Agents can write candidate knowledge without write access to authority; the gate is outside the proposing agent; citations are by immutable revision so staleness is detectable. CD-0106 also records a negative result: an external `episode` memory store held 7 rows, all imported, none used, and was removed; a warning against building promotion stores before demand.
- **Fit.** Matches P8 ("task-local proposal, validated candidate, owner-accepted durable, with the gate outside the proposing agent") closely. Concord has three rungs where P8 names three stages, but Concord's first rung (observation store) was retired, leaving effectively two. Matches P7 (version stamps, supersede rather than edit). Concord's rung 2 to 3 gate is a human-reviewed PR; P2 allows agent approval by an independent approver plus a deterministic gate for non-reserved changes, which Concord's own CD-0243 also allows for review (spawned review subagent counts). [SOURCE/INFERENCE]
- **Cost.** No token cost; adds a PR per promotion. Concord noted its own friction: before CD-0106 "every promotion needed a human edit" because the target kinds were unwritable by agents.
- **Carry-over.** Reshape: adopt the shape (candidate in task state, validated candidate, durable accepted) and the "cite by revision and hash" rule; skip Concord's specific folder names. Whether promotion should always be a Git PR is open (Git-hosted review is one gate among possible ones).
- **omp tie.** omp ships agent-written memory/skill stores (`learn`, `manage_skill`, memory backends; off by default) that would bypass such a ladder if enabled; they would need disabling or wrapping. See field comparison file 03.

### 3. Enforce stable rules in CI instead of in prose

- **What it is.** `CD-0069` ("The Durable Tier Is Enforced, Not Advised"): after a controlled trial where prose rules drifted into committing 49.9 MB of JSON state blobs across 526 archived bundles into consuming repositories ("effectively permanent" to remediate), a repository check (`scripts/check-durable-tier.py`) fails CI on non-markdown artifacts, oversized notes and oversized fenced JSON, with bounds held once in `.concord/docs/durable-tier-budget.v1.json` and "zero tolerance with no ratchet baseline". The repo has 17 `scripts/check-*.py` checks (about 197 KB of Python) plus generators and a lefthook pre-push [SOURCE].
- **Why it works.** The rule is objectively testable, checked where it cannot be skipped, and the bound lives in one place ("restated bounds drift").
- **Fit.** Direct instance of section 4 ("stable, objectively testable rules migrate toward deterministic enforcement") and P6/P7 (mandatory-fixed rules enforced by mechanism). It also supplies an observed failure as evidence, which helps the "not every agreement is executable" balance: enforce only what is testable.
- **Cost.** Zero tokens at runtime; real maintenance and build-time cost. The check count (17), generator count and the volume of law about the checks themselves suggest the machinery can outgrow the problem; section 4's "without overengineering" argues for adding a check only after a stated rule is stable. [INFERENCE]
- **Carry-over.** Principle as is; implementations repo-specific. Host independent: CI and Git hooks.

### 4. Stated goal kept; discovered work forward-links; independent review; premise confirmation

- **What it is.** CD-0012 names four failure mechanisms: candidate-set error (benign), goal displacement, verb dilution (goal says *remove*, delivery *archives*), unchallenged inherited convention. Mechanisms: the work item's intent text states why the work exists and changes only by an ordinary recorded intent revision (D1); work found outside the agreed outcome "forward-links as successor work; it never substitutes" (D6); verification is independent of the executing agent, "Implement cannot accept its own result" (D7); the coordinator records premise confirmation of the active contract's goal and completion retains that fact (D9); a redirection follows operator approval classes [SOURCE `CD-0012-bind-stated-goals-to-delivered-outcomes.md`, `.concord/docs/workflows.md` 2.1a].
- **Why it works.** It names failure modes that "satisfy every step yet deliver the wrong thing" and puts a cheap structural answer on each; it separates research freedom (candidate lists) from goal freedom.
- **Fit.** Direct support for the Intent Contract/Engineering Plan split (section 5: altering protected intent needs user approval) and concern 08 (intent preservation), and for P1 (redirecting an item is reserved) and P2 (independent approver). Caveat that applies to Concord's version: the reviewer identity and the "clean pass" are agent-written records that Concord does not verify, and the completion gate does not recheck evidence (see round-1 file 01, section 1). So the *shape* is portable, the *attestation* is not.
- **Cost.** Small: a recorded intent text, a premise-confirmation record, a review step. No large prompt text.
- **Carry-over.** Reshape. Keep the four failure-mode taxonomy as review criteria; make independence attested by the harness (fresh context, not the author), which P2 already requires.
- **omp tie.** Review via sub-agent uses the host's task tool (omp `task`, with scoped tools). The recording of review results is Concord-side state, not host.

### 5. Closed list of human-reserved decision classes

- **What it is.** CD-0243 D2: six approval classes the operator owns (product direction, UI/UX, production application data, security, increased spending, legal), everything else agent-owned; "Neither an RTE, a Planner, an advisor, nor a reviewer can supply the operator's approval"; D3 says agents "do not stop to ask for discretionary approval" outside the list [SOURCE].
- **Fit.** Already superseded in specificity by P1, which is stronger on one point: P1 has the *harness classify a decision from observable facts* (paths touched, dependency/schema diffs, budget), whereas Concord's classes are applied by the agent's judgment of which class applies. [INFERENCE from P1 text and CD-0243] Concord adds two ideas P1 may want: explicit "no one else can supply this approval" and "recommendation plus material risks come with the question".
- **Cost.** About a section of prompt; Concord keeps the list in role prompts.
- **Carry-over.** Wording only; P1 governs. No host tie.

### 6. Derive facts at their owner; mutation results carry a version pin and derived next actions

- **What it is.** "Zero extra bookkeeping calls": Concord derives HEAD, base, CI results, versions at the owning boundary and refuses nothing it can derive (`priorities.md` 36-56). Every mutation result carries a `WorkPin` (work id, version, lifecycle, type, step, watermark) computed inside the mutation's transaction, and `next_valid_intents` is derived from the pin and admission, not hand-written (`CD-0113`) [SOURCE]. Plan writes are checked by one function under expected-version concurrency (workflow-engine-contract 2.3).
- **Why it works.** Agents never transcribe facts the harness knows; stale-write conflicts are detected by version, not by hope.
- **Fit.** "Instrumentation over narration" (section 3); P7 (version stamps detect stale results); concern 11. 
- **Cost.** Per mutation result, a small pin and an intents list; results bounded at 51,200 bytes (`agent-tool-surface.v1.json` bounds). Not measured in tokens.
- **Carry-over.** Reshape. The idea (derive, stamp, return next valid actions) carries; the specific eight-field pin and SQLite transaction do not unless TurboGoost keeps a transactional store (state-store choice is not decided).
- **omp tie.** Tied to Concord's custom-tool surface and envelope; on omp this would be extension-registered tools returning a stamped payload; feasible in principle [INFERENCE], not built.

### 7. Bounded boot packet with digest references

- **What it is.** CD-0252: for explicitly selected work, `session-prepare` supplies a versioned boot packet (resume plan, handoff frontier, identity, source-version watermark) bounded at 65,536 bytes; when documents do not fit, deterministic references carrying digest and byte length replace them, "References carry no complete authority", and stale references refuse and require fresh preparation. The packet is written at one store revision and "authoritative only at its captured revision". Consequential actions reread current state [SOURCE].
- **Fit.** Good match for section 7 (preserve progress independently so fresh agents resume without old transcripts; information persistence differs from context persistence) and for P7's stale detection. It also shows the cost of the opposite choice: CD-0016 deliberately rejected per-turn injection and the constitution still says Concord must supply context "when that context changes", an unreconciled wording difference [SOURCE].
- **Cost.** Up to 64 KiB in the launch prompt (about 16k tokens at 4 chars/token, worst case); the typical size is not measured. 64 KiB is large against our minimal-context goal; a TurboGoost version would set its own bound. [INFERENCE]
- **Carry-over.** Reshape smaller. Pattern carries; delivery is via the host's launch prompt.
- **omp tie.** Tied to how the host starts sessions: Concord's launcher/host places the packet in the first prompt. On omp this maps to `before_agent_start` or a `context` handler [DOCS]; not tested.

### 8. Capability recomputed per call from policy intersected with resolved scope

- **What it is.** CD-0080: the core authorizes every call from the envelope's identity fields plus Git-resolved Product/Project scope, intersected with the capability policy the operator registered; no stored grant token, so scope cannot drift from a snapshot. CD-0071 states exactly what this defends against: authority asserted in the model's *tool arguments*, not the agent's *process* (the SQLite file is same-UID writable) [SOURCE].
- **Fit.** Matches P10 ("roles set authority and capability ceilings in a place the agent cannot write") for the tool-argument boundary, and its honest limit matches concern 14.
- **Cost.** Identity fields on every call envelope (small).
- **Carry-over.** Reshape; depends on having a harness-owned identity per session/agent.
- **omp tie.** Identity fields come from the OpenCode adapter (`client_ref`, `session_ref`, `agent_ref`). omp session/sub-agent identities differ; the mapping is unbuilt. Process-level protection would still need an external sandbox for either host.

### 9. Summaries never carry authority

CD-0016: "A summary cannot carry authority, approval, law, workflow position, or evidence claims"; summaries are advisory and lossy and allowed only after a completed durable unit [SOURCE]. Zero cost, no host tie, directly supports section 7's "do not compress away exceptions". Carry as is.

### 10. State-asserting scenarios and a tool-surface budget

- **What it is.** TS9 requires scenario oracles on authoritative state or effects (not response wording), with negative probes (unknown fields, stale versions, mismatched digests, false success). TS2 caps always-visible tools at 8 (now 7), forbids a discovery meta-tool without evidence, and requires recording total schema tokens/bytes per candidate, but "sets no absolute token number"; I found no recorded token measurement [SOURCE `.concord/law/specs/agent-tool-surface-budget.md`, `agent-tool-surface-measurement.md`].
- **Fit.** Concern 13 (evaluation) and the token goal. Concord's own gap (never recorded the numbers) is something our baseline measurements can fill: the Concord manifest is 21 KB (about 5k tokens as raw JSON; as sent not measured).
- **Carry-over.** Reshape; the oracle-on-state discipline carries, tool count cap depends on harness.

### 11. One-question-at-a-time asking protocol

`.concord/instructions/asking.md` (about 870 words): one question at a time; stands alone; plain words with no internal identifiers; ask only when the answer changes the outcome and cannot be established from evidence; "do not ask for a fact you can look up". Fits P3 (park, don't guess). Cost about 870 words if always loaded, so load on demand. No host tie.

### 12. Role profiles generated from one contract

`contracts/agent-primary-profiles.v1.json` plus `scripts/generate-agent-profiles.py` generate per-role tool allowances and bash/edit patterns, checked for drift in CI (`check-agent-contracts.py`). Fits P10 in spirit. Caveats: output is OpenCode permission syntax (host-specific, would be regenerated for omp's approval policy); the main `Concord` profile allows nearly everything except `sudo *` and `rm -rf / *` [SOURCE], so the ceiling for the primary agent is weak; shell patterns are command-text and "not a sandbox". The *generation-from-one-contract* idea is portable; the profiles are not.

### 13. Maturity promotion ladder with evidence bars

CD-0091: a Product's `maturity` and `audience_commitment` rise only by citing evidence meeting each rung's bar ("a field set without that evidence is drift"). Structurally similar to P8, but specific to product release stages. Optional; revisit only if TurboGoost models release maturity.

## Not recommended to take as is (with reasons)

- **Four fixed workflow types with fixed required step order.** Conflicts with the agreed "no universal sequence" (section 1, 3); see round-1 C1.
- **Completion gate that checks records, plus unattested review.** Overstates assurance (round-1 section 1).
- **No-history store (CD-0242 D2, PM9).** Conflicts with "capture diffs, tool results, tests and provenance automatically" for replay and diagnosis.
- **The volume of self-referential law** (113 decisions, 27 specs about the system's own mechanisms). Evidence of discipline and of cost; not recommended as a target size.
- **SQLite as authority and Go core.** Not an agreed technology; section 6 says separate logical stores before assuming physical ones.

## Unverified and open

- I did not run Concord or trace its Go core, so none of the mechanisms is confirmed to behave as the law says; `CD-0069`'s 49.9 MB figure is Concord's own report of its trial.
- Concord's multi-agent behavior (RTE sequencing, worktree rules, overlap resolution) was not covered here; Jon's question on overlapping work items is handled in a separate thread.
- Items for Jon to approve or reject: which of 1-13 to adopt as direction; whether the boot-packet bound (65,536 bytes) is a sensible starting point or should be much smaller; whether the promotion ladder should always be a Git PR or allow other gates.
