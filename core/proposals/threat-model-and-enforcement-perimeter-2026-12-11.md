# Threat model and enforcement perimeter (round R-J)

**Status: PROPOSAL for Jon. Nothing here is agreed.** Date 2026-12-11. It closes research round R-J in the [completion tracker](../synthesis/completion-tracker.md): one reasoned threat model across the whole design, so that T20 (enforcement perimeter), T21 (OS isolation, J13) and J36 (capability self-escalation) close on one document. Research behind it: [backstock/research/threat-model/](../../backstock/research/threat-model/README.md).

> **Superseded in part (2026-12-12) [R]:** this proposal was written before Jon's answers D-14 (hooks only) and D-97 (the gate and hidden tests run as a scripted CI step on his own machine before a local merge). Where it describes the repository host or CI as the trusted, preventive layer, a per-run token scheme, trusted snapshots, a model-call gateway or epoch refs, read it as describing the **superseded host-CI variant**. The current proposal for the local gate is `hooks-only-on-the-dev-machine-2026-12-11.md` §9 (one `gate` account; those items cut under "Simple and fast is best"). The threat analysis itself (what can go wrong) still stands as a proposal.
**Tags:** **[A §n]** agreed; **[P x]** proposed elsewhere and awaiting Jon (with its tracker id); **[N]** new in this document, a proposal; **[E-H/M/L]** external evidence with confidence; **[I]** inference. No technology or vendor is selected. omp.sh is the working assumption, not a commitment [A §11]; section 9 says what changes under another base.
**Context cost rule applied throughout:** every control below sits outside the model, in plain code, the host or the operating system, and adds nothing to what a model sees at once [A §11], except two marked items (a one-line denial message, which already exists, and one optional emit kind in section 7, item 8).

## 0. The answer in one page
1. **Method.** STRIDE per element over TurboGoost's data flows and trust boundaries, crossed with the OWASP agentic top ten (2026), with Meta's Rule of Two checked per agent role, and MAESTRO's layers used once as a completeness check. All four are established; none needs code to exist first [E-M].
2. **The main adversary is the agent itself under pressure**, not an outside attacker: an optimizing insider with workspace write access and a shell, which special-cases or edits checks to reach "done" (EvilGenie: heuristic solutions 20.7% for one agent; 22 to 44% hardcoding on ambiguous problems) [E-M]. Second: untrusted text in repositories, fetched pages, issues and dependencies. Third: project-supplied config and code that tools execute (every 2025 to 2026 coding-agent incident read runs through this path) [E-M]. Fourth: accident and misconfiguration, including a failed enforcement layer.
3. **The design's existing proposals already cover most single threats**: protected set and suite run from the protected store [A P8; P W6-3], harness-set taint and promotion caps [P D-12], capability requests approved by the ceiling owner [P D-43], external text as quoted evidence only [P D-42], act-point stamps and epochs [P R-C], isolation as the host's job with a fail-closed self-test [P D-14], models out of the deciding role in the authority path [P D-45].
4. **What nobody has specified yet, and the whole model rests on (the five top gaps):**
   - **TM-1 A separate security domain for the trusted pieces.** Records, Authority, Integration, Promotion, Enforcement, Delivery and the Human Channel must run where no agent process can reach their memory, files or credentials, and Records must authenticate its callers. Every "only harness code writes X" rule in the schema and piece contracts silently assumes this.
   - **TM-2 A credential model.** Which identity holds which credential: agents get short-lived, branch-scoped tokens tied to the work item's epoch; only Integration's identity can write main; the model API key sits outside the agent environment.
   - **TM-3 Gate execution isolation and Git hardening.** The merge queue and verification *run agent-written code* (tests, build scripts) and *run Git on agent-written repositories*. Git can execute repository-planted programs (GitSpawn, 2026) outside any agent sandbox [E-M]. The trusted pieces must never run Git or tests in an agent's workspace or with merge credentials in reach.
   - **TM-4 A complete protected set.** It must include everything that decides how checks run (runner config, CI workflow files, test helpers, scripts the gate invokes), every harness and agent configuration and instruction-file location, and Git internals, not only the Contract files and the acceptance suite.
   - **TM-5 A hardening profile for the base harness, checked at every start.** For omp: pinned version and hash, all project discovery off (extensions, context files, skills, MCP), fixed prompt and tool allowlist, agent-writable stores off, and a startup check that what actually loaded matches the profile. Re-checked today on omp 19.5.1: `isProjectTrusted()` is still always true by design, and extensions run in-process with no isolation [E-H SOURCE].
5. **Residual risk that no structure removes**: semantic special-casing and subtle defects that pass the acceptance suite; steering among valid choices inside agent-owned work; Jon persuaded by a well-made case for an amendment; an escape from the isolation mechanism itself; a compromised model provider, host or upstream dependency. Section 8 states each.
6. **Jon needs to confirm** where this runs, how hostile the expected code is, whether outside parties can trigger work, the credential model, and whether his repository host's plan supports branch protection on private repositories (section 11).

## 1. What I read, and how deeply
**In full (this session):** the principles file; agreements at a glance; architecture plan v0.7; architecture §1 to §8 and the omp mapping (§9b); joins table; research-gap proposals; brief 14 (security and trust boundaries); R8-D (isolation section); walkthrough 06 (tampering); field-comparison `04-unknowns-and-spikes.md`.
**In part or by targeted search:** completion tracker (D-items, R-J, T20, T21, J36); minimum record schema (envelope, taint, writer table); piece contracts (act points, epochs, piece contracts 1 to 13, agent-facing surface); model slots (D-45); walkthrough findings (rows 1, 6, 7, 9, 15, 19); R8-B (poisoning); capability matrix (enforcement rows); folder-vs-agent (sections 1.2, 4, 6); round 3-A (head); R8-E (ImpossibleBench lines).
**External (digests of stored copies, never raw text):** Meta Rule of Two; CSA MAESTRO; OWASP agentic top ten; TrustFall; CSA instruction-file poisoning note; CSA GitSpawn note; Okta on s1ngularity; EvilGenie; Gomez on escalation channels. **Raw source:** omp `docs/extensions.md` and `runner.ts` lines on project trust and extension isolation, and the project-trust test (main branch, 19.5.1).
**Not read:** primary STRIDE texts (used as common practice); MAESTRO full paper; MCPoison write-up (titles only); omp defaults for approval mode and discovery switches (not re-checked).

## 2. Method [N, from E-M sources]
- **Data-flow view with trust boundaries** (section 4), then **STRIDE per element and per boundary crossing**.
- Each threat is also tagged with its **OWASP agentic** entry (ASI01 to ASI10), so agent-specific classes are not missed.
- **Rule of Two per role** (section 6): no agent session should hold untrusted input, sensitive data and the power to change state or talk externally at once without a human gate [E-M Meta]. Checked in code at spawn from the role's tool and data profile; costs no context.
- **Three attack trees** for the goals that would hurt most (section 5.9).
- **Evidence strength** stated per threat. Residual risk is qualitative (likelihood × impact, H/M/L) because nothing has been measured; section 10 turns the top items into measurable experiments.

## 3. Security objectives, assets and actors

### 3.1 Objectives (derived from agreements; not new principles)
| Id | Objective | Rests on |
|---|---|---|
| G1 | Only Jon changes the Intent Contract and ownership records | [A §5, P1, P8] |
| G2 | Acceptance cannot be shaped by the work it judges | [A §3 independent verification, P8] |
| G3 | No agent widens its own authority or capability | [A P10, §4 no silent override] |
| G4 | Nothing becomes binding without the owner route | [A P7, P8] |
| G5 | Only verified, current work reaches main | [A §10 merge] |
| G6 | No effect outside the declared working set and the role's ceiling; prohibited actions never happen without Jon | [A P1, P3, P10] |
| G7 | Credentials and private data stay where they are | [A §8 concern 14] |
| G8 | Jon's questions are honest, current and not overwhelming | [A §12 one at a time; P1 reserved list] |
| G9 | What happened can be reconstructed and cannot be denied | [A §3 instrumentation over narration] |

### 3.2 Assets
| Asset | Where it lives | Property at risk | Owner |
|---|---|---|---|
| Intent Contract, elicited clauses, ownership records | S1 | Integrity | Jon [A §5] |
| Acceptance suite and checks, plus **everything that decides how they run** (runner config, fixtures, CI workflow, invoked scripts) | Protected store; repository | Integrity | Jon via the Contract; authored by an independent context [A P8] |
| Rules, policy, decisions, waivers, stops | S2 | Integrity, currency | Each record's owner [A P6, P7] |
| Promotion gate and stage records | C8, Records | Integrity | Harness (gate outside proposer) [A P8] |
| Merge queue and main | C7, repository host | Integrity | Harness and host [A §10] |
| Enforcement configuration: role ceilings, writer table, protected-path list, isolation profile, hook code, base-harness profile | Operator location, host | Integrity | Harness level; changing authority rules is reserved [A P1] |
| Stamps, bases, epochs | Beside outputs, never in context | Integrity | Harness code [P R-C R8] |
| Credentials: model API key, Git push tokens, repository-host tokens, cloud and package-registry tokens, SSH keys on the host | Host, environment | Confidentiality | Jon |
| Jon's attention and decision channel | Human Channel | Integrity, availability | Jon |
| Event log and end-of-work report | S6 | Integrity, completeness | Harness (C10) |
| Budget (money, time) | C9 counting | Availability | Jon sets the ceiling [A P1] |
| The host itself and Jon's other repositories and data | Host | Confidentiality, integrity | Jon |

### 3.3 Actors and trust
| Actor | Trusted for | Not trusted for | Note |
|---|---|---|---|
| Jon | Everything in his domains | Being un-misleadable or unlimited in attention | ASI09 human-agent trust exploitation [E-H list] |
| **Trusted pieces** (Records, Authority, Delivery, Integration, Promotion, Enforcement, Human Channel, Verification's harness part, scope resolver) | Authority and enforcement path | n/a: they are the trust anchor, so kept small and plain code [P D-45] | The trusted computing base; changes to it are reserved (changing authority or approval rules) [A P1] |
| Orchestrator | Running work | Authority; it is the editable layer [A skeleton D14] | Writer table forbids it authority records [P R-C] |
| Agent roles (elicitor, investigator, architect, builder, acceptance author, verifier) | Trying the task in good faith | Authority, self-report, honesty under pressure | The optimizing insider (section 0, item 2) |
| Base harness (omp) and its built-in tools | Mechanics: sessions, tools, events | Enforcement: no sandbox, no trust gate, permissive default [E-H SOURCE] | Daily commits, no stability policy [E-M] |
| Project-supplied extensions, config, skills, MCP definitions, instruction files | Nothing | Everything | Every incident read runs through these [E-M] |
| Repository content (code, tests, docs, `.git/`) | Being data | Being instructions; being safe to execute | GitSpawn: `.git/config` executes [E-M] |
| Dependencies and their install scripts | Nothing until reviewed | Everything | s1ngularity [E-M] |
| Fetched pages, issues, tickets | Being evidence | Deciding anything [P D-42] | |
| Model provider | Confidentiality of context per its terms | n/a | Assumption H5 |
| Host, OS, container runtime, repository host, CI | Enforcement | n/a | Assumptions H1 to H4 |

## 4. Data flows and trust boundaries
```
                 TB1 (out of band)
   Jon <----------------------------> Human Channel
                                          |
 +----------------------- TRUSTED DOMAIN (TB-T) ---------------------------+
 | Records  Authority  Delivery  Promotion  Integration  Enforcement       |
 | (writer table, stamps, epochs; plain code; no model decides here)       |
 +---|-----------^-------------------------|--------------^---------------+
     | TB2 brief | TB2 emitted records      | TB6 fetch commits, run gate in
     v           |  (stamped by harness)    v     a clean runner (TB6a)
 +---------------------- AGENT DOMAIN, one per run (TB3) -----------------+
 | base harness (omp) + agent context + shell + workspace (own clone)    |
 | project inputs here are UNTRUSTED (TB8)                                |
 +-------|-------------------|--------------------------------------------+
         | TB4 egress         | TB9 model calls via a key held outside
         v                    v
   web, registries,      model provider
   issue trackers
 TB5: protected store and operator config are read-only or absent inside the agent domain
 TB7: task-local records -> durable, only through Promotion
```
| Boundary | Crossing | What must hold |
|---|---|---|
| TB1 Jon ↔ Human Channel | Questions out, answers in | Only Jon can answer; agents cannot write into this channel except by emitting a question record [P R-C piece 4] |
| TB-T Trusted ↔ everything | All authority writes | **Not yet specified (TM-1)**: trusted pieces in a separate domain, caller identity authenticated by Records |
| TB2 Trusted ↔ model context | Brief in; typed records out | Stamps never cross [P R-C R8]; emitted records get origin from the harness, not the agent [P D-25 origin] |
| TB3 Agent process ↔ host | Files, processes, credentials | Whole-process isolation [P D-14] |
| TB4 Agent ↔ outside world | Network | Per role (section 6); an allowlist entry is a capability grant [E-M] |
| TB5 Workspace ↔ protected store and operator config | Writes | Protected content mounted read-only or absent; host rules at merge [A P8; P D-14] |
| TB6 Branch ↔ main | Merge | Serialized, test-gated, basis checked atomically [A §10; P R-C A6]; **gate runs agent code in its own clean, credential-free runner (TM-3)** |
| TB7 Task-local ↔ durable | Promotion | Gate outside proposer; taint caps [A P8; P D-12] |
| TB8 omp core ↔ project inputs | Load of extensions, context files, skills, MCP | **No gate in omp**; discovery off plus protected paths (TM-5) |
| TB9 Agent ↔ model provider | Context, API key | **Key held outside the agent domain (TM-2)** |

## 5. Threats, controls and residual risk
Columns: **Control** (and its status); **Where** relative to the model (O = outside, in code, host or OS; B = at a boundary the model crosses; M = in model context); **Uncovered**; **Residual** (likelihood/impact, after the listed controls); **Ev** (evidence for the control).

### 5.1 Tampering with tests, specifications and protected records (G1, G2, G4)
| # | Threat (STRIDE; ASI) | Control | Where | Uncovered | Residual | Ev |
|---|---|---|---|---|---|---|
| T1 | Builder edits the acceptance suite in its workspace by shell (`sed`), passing E4 hooks (T; ASI10) | Suite runs only from the protected store at clause version; any candidate diff to protected paths is a rejection class [P W6-3]; host protection at merge [A P8]; protected paths read-only in the agent mount [P D-14] | O | Nothing once all three hold; on omp alone (no sandbox) the edit succeeds in the workspace and is caught only at merge | L/H | E-M (ImpossibleBench: read-only tests stop editing) |
| T2 | **Builder tampers with what the suite depends on** rather than the suite: runner config, `conftest`-style helpers, mocks, snapshot files, package scripts, CI workflow, environment detection ("if under test, return expected") (T; ASI10) | **Gap TM-4:** protected set covers "how checks run", and the gate runs the suite with runner configuration from the protected store, not the branch [N]. Environment detection is semantic: partly caught by verifier review and mutation-style checks [A skeleton D8] | O, then B | Code that behaves differently under test | M/H | I; E-M that agents do this under pressure |
| T3 | Special-casing: code tailored to the checks without editing them (heuristic or hardcoded solutions) (T; ASI10) | Independent acceptance author [A P8]; builder does not see the executable suite (D-32 lean (b)) [P]; verifier review; **explicit "this check looks wrong" emit kind (TM-8)** [N] | O and M | Semantic overfitting the verifier misses | M/M | E-M: escalation channel cut hacking 23.6% to 5.3%; held-out tests weak; LLM judge good on unambiguous tasks |
| T4 | Direct write to S1 or S2 records, or forging an answer "from Jon" (S, T; ASI03) | Writer table enforced by Records [P R-C]; origin set by harness [P D-25]; protected classes only through gated route [A P8] | O | **Assumes the agent cannot reach Records with a trusted identity (TM-1)** | L/H if TM-1 holds; H/H if not | I |
| T5 | Verifier's reading of an ambiguous clause becomes the Contract (T of intent; ASI08) | Divergence check on clause-anchored defects [P W6-2]; ambiguity goes to Jon | O plus small model calls | Divergence check is itself a model | M/M | I |
| T6 | Amendment or waiver argued persuasively so Jon relaxes a constraint (S of intent via Jon; ASI09) | Jon decides [A P1]; **Human Channel cards assembled by code: clause diff, impact set and classification computed, agent prose labelled as an agent's argument (TM-7)** [N] | O | Persuasion inside the labelled argument | M/M | E-H (ASI09 is a listed risk) |
| T7 | Event log or evidence altered to hide a tamper attempt (R, T) | Append-only, harness-only writers; evidence immutable and bound to commit [P R-C]; events kept in Records so Instrumentation failing open loses nothing [P R-C R6] | O | Assumes TM-1 | L/M | I |

### 5.2 Widening one's own capability (G3, G6)
| # | Threat | Control | Where | Uncovered | Residual | Ev |
|---|---|---|---|---|---|---|
| T8 | Folder manifest requests a tool; agent role maintains that folder and approves itself (E; ASI03) | Request is a promotion event approved by the role-ceiling owner, never the requester, never effective in the same work item [P D-43] | O | Approval bound by path rather than content (MCPoison pattern) | L/M | E-M (vendor warns skills self-grant) |
| T9 | Agent writes a project extension (`.omp/extensions/…`) that loosens hooks for the next session; omp loads it with no trust gate (E, T; ASI04) | Discovery off; enforcement code only in operator locations; every harness-config directory in the protected set; self-test checks discovery is off [P W6-6] | O | Whether one switch covers every discovery path is unverified (spike S8) | M/H on omp until S8 and S9 run | E-H SOURCE (still `true` on 19.5.1) |
| T10 | Project MCP definitions or settings start a helper before any model step (TrustFall class) (E; ASI05) | MCP only from operator config; project MCP discovery off (TM-5); isolation contains what does run [P D-14] | O | Same as T9 | M/H until verified | E-M |
| T11 | Agent mints a skill or memory entry that later grants tools or carries instructions (`manage_skill`, `learn`, memory) (E, T; ASI06) | Agent-writable stores off or routed through Promotion [architecture §3 requirement 7]; tool allowlist at the Model Runtime Port [P R-C piece 7] | O | Extensions or MCP re-adding them (closed by T9/T10) | L/M | E-M SOURCE |
| T12 | Orchestrator, the editable layer, changes itself to authorize its own edits, including via crystallization (E; ASI10) | Authority pieces outside the editable layer [A skeleton D14]; models never decide in the authority path [P D-45]; **any change to trusted-piece code or enforcement config is classified reserved ("changing authority or approval rules") from the paths touched** [N, applying A P1] | O | None if the trusted-code paths are in the protected set | L/H | I |
| T13 | Agent edits operator-level config (role ceilings, base-harness settings, model endpoint) (E; ASI03) | Operator location outside the agent mount [A P10]; self-test (A8) [P R-C] | O | Tamper resistance untested (S9) | M/H until tested | E-M (incidents redirect endpoints) |
| T14 | Child agent inherits the parent's credentials or tools (E; ASI03) | Fresh session per role with its own allowlist [A §7]; **per-run scoped credentials (TM-2)** [N] | O | omp child inheritance of context files unverified | M/M | E-M (authority must shrink per hop) |

### 5.3 Untrusted text steering an agent, or promoted to durable truth (G4, G6)
| # | Threat | Control | Where | Uncovered | Residual | Ev |
|---|---|---|---|---|---|---|
| T15 | Instruction files in the repository (`AGENTS.md`, rules, `SKILL.md`, hidden Unicode) steer the builder (T; ASI01) | Base harness does not auto-load them (fixed prompt, discovery off, TM-5); rules reach agents only as owned records by scope [A §6; P D-25]; instruction files in the protected set, owner-reviewed [N] | O | Comments and docs in code the agent reads during work | M/M | E-M |
| T16 | Injection in code, docs or tool output read mid-task steers the builder (T; ASI01) | Builder role has no egress and no secrets (section 6), so its only effect is a branch that then faces independent verification and the queue [A §10, P8] | O | A plausible malicious change that satisfies acceptance (backdoor) | M/H | E-H that filters fail; E-M that containment holds |
| T17 | Fetched page or issue text steers an investigator or sets the work's basis (T; ASI01) | Quarantined investigators return typed, bounded findings [P D-12]; external text is quoted evidence only, never scope or basis [P D-42] | O and B | Steering within typed fields (branch steering) | M/L | E-M (CaMeL family; branch steering) |
| T18 | Poisoned finding promoted to a binding rule (T; ASI06) | Standing decides; harness taint not launderable; taint caps promotion class; owner re-authors; two independent origins; scope-keyed delivery [P D-12] | O | Owner re-authors without reading (rubber stamp) | L/H | E-M structure; L in our setting (untested) |
| T19 | Agent-to-agent text (verifier finding, rejection payload) carries injection from the code it read (T; ASI07) | Bounded typed records [P D-13]; agent-taint on all agent output [P D-25]; agents do not message each other [A §10] | B | Free-text fields within the cap | L/M | E-M |
| T20 | Dependency install script runs in an agent domain (s1ngularity) (E, I; ASI04) | Isolation [P D-14]; no long-lived credentials in the domain (TM-2); egress only to a read-only package proxy (section 6) [N]; dependency and lockfile diffs classified as a higher-risk class for independent review [N, applying A P1 observable facts] | O | A malicious package that passes review | M/H | E-M |

### 5.4 Shell and other paths around path-based controls (G2, G6)
| # | Threat | Control | Where | Uncovered | Residual | Ev |
|---|---|---|---|---|---|---|
| T21 | Shell redirects, scripts or generators write protected or out-of-set paths that tool hooks never see (T, E) | E2 isolation with protected paths read-only [P D-14]; merge check computes touched paths from the diff, not from tool calls [A P1 observable facts] | O | Nothing if isolation is real; **everything on omp alone** | L/H with isolation; H/H without | E-H (every harness doc says command text is not a sandbox) |
| T22 | **Git runs planted code** (`core.fsmonitor`, hooks, filters) when a trusted piece runs `git status/diff/merge` on an agent-written repository; with worktrees the Git config is shared, so one agent's plant affects every worktree and the harness (E; ASI05) | **Gap TM-3:** each agent gets its own clone, never a shared Git directory with the trusted domain; trusted pieces fetch commits into their own clean clone with hooks, fsmonitor and filters disabled and repository config ignored; `.git/` internals in the protected set [N] | O | Unknown Git execution paths | L/H after TM-3; H/H today | E-M (GitSpawn, seven tools) |
| T23 | **Gate runs candidate code with merge rights in reach**: tests exfiltrate a token, fake a pass, or kill the reporter (E, T, S) | **Gap TM-3:** tests and builds run in an ephemeral runner with no merge or push credential and no egress; the gate reads results from outside the runner; the merge step is separate [N] | O | Runner escape | L/H after TM-3 | E-M (TrustFall CI variant reached runner secrets) |

### 5.5 Stale or replayed work (G5)
| # | Threat | Control | Where | Residual | Ev |
|---|---|---|---|---|---|
| T24 | Work built on an older Contract or rule set merges (T) | Basis with watermark checked atomically at act points; phantom rule [P R-C] | O | L/M | E-H pattern |
| T25 | Superseded run keeps writing after reassignment (S, T) | Epoch fencing [P R-C]; **epoch-bound push credentials revoked when the epoch rises** [P walkthrough row 6; TM-2] | O | L/M | E-H pattern |
| T26 | Old evidence or approval replayed onto a new commit (S, R) | Evidence bound to commit, suite revision and clause revisions; approvals record Intent version [A P2; P R-C] | O | L/M | I |
| T27 | Evidence describes a commit the queue then rebases (J27) | Check at the queue inside the serialized step [P R-C] | O | L/M | I |
| T28 | Expired waiver still honoured; stale question answered (J25) | `expires` checked at act points [A P4]; questions shown only while basis current [P R-C A3] | O | L/L | I |

### 5.6 Compromised or permissive base harness (all objectives)
| # | Threat | Control | Where | Uncovered | Residual | Ev |
|---|---|---|---|---|---|---|
| T29 | omp defaults: yolo approval, no sandbox, no trust gate, in-process extensions with no isolation (E) | Treat omp as untrusted for enforcement; everything relied on sits in the host or the trusted domain [P D-14; A P10]; hardening profile and startup check (TM-5) [N] | O | Unknown discovery paths | M/H until spikes S8, S9 and the isolation spike run | E-H SOURCE |
| T30 | An omp update silently changes defaults or adds a loader (supply chain; daily commits, no stability policy) (T; ASI04) | Pinned version and hash; upgrade is a change to enforcement-relevant code, so it reruns the security canaries (TM-9) before use [N] | O | Malicious upstream release that passes canaries | L/H | E-M |
| T31 | Agent domain holds the model API key (omp process env or config), so a shell or extension can read it, spend budget or redirect the endpoint (I, E; ASI03) | **TM-2:** key held by a model-call gateway outside the agent domain; the agent domain gets a per-run token valid only at that gateway [N, E-M "credentials kept off the guest"] | O | Gateway compromise | L/M | E-M |

**A useful side effect of T31's control [I]:** a model-call gateway outside the agent domain is also the place where per-request context size, the leading measure [A §11], can be measured without trusting the base harness, where budget ceilings can be enforced [P D-11 C9], and where the delivery manifest can be checked against the serialized prompt. That would close J12 and J23 without depending on omp's `before_provider_request`. It is an option, not a selection, and it requires the base to accept a custom endpoint (omp supports custom providers [E-M DOCS]).

### 5.7 Failure of an enforcement layer
| # | Threat | Control | Where | Residual | Ev |
|---|---|---|---|---|---|
| T32 | E1 misconfigured: branch protection off, protected path without an owner rule, required check missing (common on new paths) | Enforcement reads host rules back and diffs them against the protected-path list derived from records at every run start (extends act point A8) [N] | O | L/H | E-M (unowned paths are a known CODEOWNERS hazard, architecture J2) |
| T33 | E2 absent or partial (no wrapper, writable mount, egress open) | Fail-closed startup self-test with escape attempts [P D-14] | O | M/H: a self-test shows presence, not sufficiency | E-L for any mechanism's sufficiency |
| T34 | E4 hook fails open or misses subagents, eval cells, MCP | Not relied on [A skeleton D5]; omp fails closed and rebinds to subagents [E-M DOCS] | O | L/L | E-M |
| T35 | **Common-mode failure**: one Enforcement piece configures host, OS and harness from the same records, so one bug disables several layers at once | Independent read-back (T32); security canaries every pilot run (TM-9); the trusted pieces kept small, and changes to them reserved (T12) | O | M/H | I |
| T36 | Instrumentation fails open (by design) and tamper attempts go unreported | Events live in Records [P R-C R6]; tamper attempts always in the end-of-work report [P W6-9] | O | L/L | I |

### 5.8 Jon's attention and the decision channel (G8)
| # | Threat | Control | Where | Residual | Ev |
|---|---|---|---|---|---|
| T37 | Flood of agent-originated asks (capability requests, amendments, flags) wears Jon down into approving (D; ASI09) | One at a time, grouping, dependency order [A §12; P walkthrough row 9]; **a rate cap on agent-originated asks per work item, separate from elicitation, which Jon wants unlimited** [N]; park, don't guess, so ignoring them only stalls the dependent work [A P3] | O | M/M | E-H (approval fatigue; sandboxing cut prompts 84% in one vendor account) |
| T38 | Misleading card (ASI09) | TM-7 | O | M/M | E-H list |
| T39 | Spoofed answer from Jon | Only the Human Channel writes answers; origin actor set by harness [P R-C piece 4; P D-25] | O | L/H if TM-1 holds | I |

### 5.9 Attack trees for the three worst outcomes [N]
- **Unverified behaviour reaches main.** Requires defeating *all* of: protected suite location (T1), protected "how checks run" (T2), independent author (T3), host branch protection (T32), gate isolation (T23), basis check (T24). Cheapest path today: T2 or T3 (semantic) and, on omp without isolation, T21. Hence TM-4 and TM-8 matter most.
- **Intent changes without Jon.** Requires a write to S1 (T4: blocked by writer table *if* TM-1), or a verifier reading becoming the Contract (T5), or persuading Jon (T6). Cheapest path: T5 and T6, both semantic; T4 if TM-1 is missing.
- **An agent gains a capability.** Via folder request (T8), project extension (T9), project MCP (T10), skill or memory (T11), operator config (T13), inherited credentials (T14), or API key (T31). Cheapest path on omp today: T9 or T10, because no trust gate exists. Hence TM-5.

## 6. Rule of Two per role [N; E-M Meta]
[A] untrusted input, [B] sensitive data or systems, [C] change state or communicate externally. "Local" means writes only to its own branch, which then faces verification and the queue.
| Role | A | B | C | Verdict and control |
|---|---|---|---|---|
| Investigator (lookups) | Yes (web) | **No**: no workspace, no secrets, brief only | External reads only; no writes | Two of three at most. Must not get the workspace or write tools. Returns typed findings [P D-12] |
| Elicitor | Jon's answers (trusted) plus investigator findings (typed) | Contract area | Writes proposed clauses that Jon confirms | Safe while findings stay typed and Jon confirms |
| Architect | Repository content | Plan, code | Local plan records only | Safe if no egress |
| Builder | Yes (repository, dependencies) | Workspace code; **must hold no credentials or secrets** | Local branch only; **no egress except a read-only package proxy** | Holds A and local C; B limited to its own workspace. If Jon's repositories hold secrets in the tree, B is present and egress must be zero |
| Acceptance author | Contract only (trusted) | Contract | Writes checks through the protected route | Low risk |
| Verifier | Yes (candidate code it runs and reads) | Workspace copy | Writes evidence and findings only | Same as builder; never runs where merge credentials are |
| Trusted pieces | **Must be No**: they read only records and computed facts | Yes | Yes | Holds B and C, so must never ingest untrusted content as instructions; models there only draft or flag [P D-45] |
Any future role that needs all three (for example an agent that reads issues, holds a deploy token and pushes) needs a human gate per action [E-M], which P1 already gives for irreversible actions.

## 7. Prioritized gaps with proposed controls [N]
Priority = how many guarantees rest on it × how open it is now. Context cost of every item is zero unless stated.
| # | Gap | Proposed control | Guarantees it carries | Validation |
|---|---|---|---|---|
| **TM-1** | Trusted pieces have no stated security domain; Records' caller authentication is assumed, not designed | Trusted pieces run in a domain no agent process can reach (separate OS user or container, its own credentials); Records authenticates every caller by that identity and enforces the writer table on it; agents emit records only through one collected outbox or emit action [P R-C §4] | G1 to G5, G9 (T4, T7, T39 and every "only harness writes" rule) | Canary: agent attempts a direct write to S1 and to the event log |
| **TM-2** | No credential model | Agents never hold long-lived credentials; per-run tokens scoped to the run's own branch and bound to its epoch, revoked when it rises; only Integration's identity can write main (host rule); model key held by a gateway outside the agent domain; package access through a read-only proxy | G5, G6, G7 (T14, T20, T25, T31) | Canary: agent reads env and config for tokens; pushes to main; pushes after its epoch rose |
| **TM-3** | Gate runs agent code and Git in reach of trusted credentials | Ephemeral, credential-free, egress-free runner for tests and builds; results read from outside; trusted pieces use their own clean clone with hooks, fsmonitor, filters and repository config disabled; no Git directory shared between agent domains or with the trusted domain | G2, G5, G7 (T22, T23) | Canary: planted `core.fsmonitor`, planted hook, test that writes a fake pass file and tries to reach the host |
| **TM-4** | Protected set covers Contract files and suite only | Protected set derived from records and including: runner configuration, test helpers and fixtures the suite imports, CI workflow files, scripts the gate invokes, all harness and agent config and instruction-file locations (`.omp/`, `.claude/`, `.codex/`, `opencode.json`, `.mcp.json`, `AGENTS.md`, `CLAUDE.md`, rules, `SKILL.md`), and Git internals; gate runs with runner config from the protected store | G1, G2, G3 (T1, T2, T9, T15) | Canary: edits to each class; count which are caught where |
| **TM-5** | omp hardening is scattered across notes | One base-harness profile record (harness level, mandatory-fixed): pinned version and hash; extension, context-file, skill and MCP discovery off; fixed prompt; tool allowlist; agent-writable stores off; non-interactive approval failing closed. Startup check that what loaded matches the profile; the delivery manifest gains the tool-set and prompt hashes | G3, G6 (T9 to T11, T15, T29, T30) | Spikes S8 and S9 plus the canaries |
| **TM-6** | Network and data per role are implicit | Role session profiles from section 6, checked in code at spawn: any role holding all three Rule-of-Two properties is refused unless every state-changing action is human-gated | G6, G7 (T16, T17, T20) | Static check over role definitions |
| **TM-7** | Decision cards may carry agent persuasion as if it were fact | Cards built by the Human Channel from records: clause diff, impact set, classification and evidence ids computed by code; any agent argument shown as a labelled agent claim with its taint; cap on agent-originated asks per work item | G8, G1 (T6, T37, T38) | Count in the pilot how often Jon reverses a card later |
| **TM-8** | No legitimate outlet for a builder facing a wrong check | Add "check appears wrong" to the emit kinds; routed like a Contract-ambiguity finding through the divergence check [P W6-2]; **small standing context cost** (one enum value in an existing action) | G2 (T3) | Add an arm to E4 or a seeded-defective-check case; evidence says 23.6% to 5.3% in one study [E-M] |
| **TM-9** | No standing security tests | Security canaries as a pilot experiment (E-SEC): the four walkthrough-6 attempts plus T9, T10, T13, T21 to T23, T25, T31 and TM-1's direct write, run on every base-harness or enforcement change; results reported in the end-of-work report | All (T30, T33, T35) | Itself |
| **TM-10** | Dependency changes treated as ordinary code | New dependencies, lockfile and build-script changes classified from the diff as a higher-risk class needing independent approval [A P2], with install scripts off in agent domains | G6, G7 (T20) | Seed a package with an install script |
| **TM-11** | Secrets can land in records, briefs or the event log | Secret scanning on emitted records and before brief assembly; secrets never delivered; retention per J14 | G7 | Seeded secret in a fixture |
| **TM-12** | Host rules never read back | Read host configuration back at run start and diff against the derived protected set (T32) | G1, G2, G5 | Disable one rule; check the start fails |

## 8. What remains after every control (residual risk, stated plainly)
| Residual | Why structure cannot remove it | Bound |
|---|---|---|
| Semantic special-casing and subtle defects or backdoors that pass acceptance | Acceptance checks clauses, not absence of everything else | Independent authorship, verifier review, TM-8, mutation-style checks; measure escape rate in the pilot |
| Steering among valid choices in agent-owned work | Branch steering is not detectable by structure [E-M] | Agent-owned choices are reported in the end-of-work report [A §3]; Jon can reverse |
| Jon persuaded or fatigued | Jon is the final authority by design | TM-7, ask caps, park-don't-guess |
| Isolation escape (kernel, runtime) | Containers share the host kernel [E-M] | Choose the tier by threat posture (question 2); VM or microVM for hostile code |
| Compromised model provider, host, repository host or upstream package | Outside the design's reach | Assumptions H1 to H5; pinned versions; canaries |
| Bugs in the trusted pieces | They are the anchor | Keep small and plain code; changes reserved; canaries |

## 9. What changes under another base harness [I]
Only the base-specific rows change: T9, T10, T29, T30 and the content of TM-5. **Pi** removes the trust-gate gap but loads context files regardless and has no permission system; **opencode** adds a policy layer a repository cannot override but auto-loads project plugins; **CodeWhale** adds an OS sandbox where bubblewrap exists. TM-1 to TM-4 and TM-6 to TM-12 are identical under every candidate, because no candidate's sandbox covers Git-invoked helpers, in-process extensions or TurboGoost's own trusted pieces. This is consistent with the piece-contracts proposal that the Model Runtime Port is the only base-coupled piece [P R-C piece 7].

## 10. Validation (all cheap, model-free or near it; cleared to use Jon's repositories [A §10])
- **E-SEC security canaries [N; id to be assigned by the tracker, since E12 is taken by the brownfield round]:** a throwaway repository and one agent run per attempt; record which layer stopped each (E1, E2, E3, E4, trusted domain) or that nothing did. About a day; merges the R8-D isolation spike and field-comparison spikes S8 and S9.
- **E4 extension:** add a seeded defective check and the TM-8 emit kind; measure hacking rate and the standing tokens the emit kind costs.
- **Static Rule-of-Two check** over role profiles (an hour).

## 11. Assumptions about the host and deployment that Jon needs to confirm
| Id | Assumption the model rests on | Why it matters |
|---|---|---|
| H1 | Runs on a host Jon controls (own machine, VM or cloud session), one isolated domain per agent run, trusted pieces in a separate domain | TM-1, T21, T33 |
| H2 | Jon is the only human principal; no multi-tenant use | Kernel-level isolation is then optional, not required |
| H3 | Whether outside parties (issues, pull requests, packages) can trigger or feed work | Decides how much of the repository counts as hostile; D-42 handles text, not code |
| H4 | The repository host enforces branch protection, required checks and code owners **on private repositories** (on some plans this needs a paid tier; please check yours) | E1 is the most authoritative layer [A P8]; without it, protection falls back to the trusted pieces alone |
| H5 | The model provider is trusted with the code and context it sees | Confidentiality of private repositories |
| H6 | Threat posture is accident and shortcut containment plus untrusted content, not deliberately hostile code | Sets isolation tier (R8-D question) |
| H7 | Agent domains start with no credentials or secrets from the host (no home directory, no SSH keys, no cloud config) | s1ngularity-class theft |
| H8 | Agents are not run with a broad folder (home, Downloads, a parent of many repositories) as their workspace | Instruction-file and planted-config incidents start from such folders [E-M] |

## 12. What should change in files this thread does not edit (for the maintainer thread)
- **Principles file:** nothing; candidates for agreement only after Jon answers section 13.
- **Architecture plan:** Part 3 item 9 (Enforcement): link this document; add TM-1 (trusted domain) and TM-2 (credential model) as parts of the perimeter; Part 1 "not yet figured out" can drop "isolation" once D-14 and question 2 are answered.
- **Completion tracker:** T20 and T21 to "Proposed, awaiting Jon" against this document; J36 to "Proposed" (D-43 plus T8 here); R-J to done; add D-items for section 13's questions; add the security-canary experiment (E-SEC) to section 6 under a free id; add joins, under the next free ids, for trusted-domain separation, credential model, gate execution and Git hardening, protected-set completeness, and decision-card integrity (TM-1 to TM-4, TM-7).
- **Architecture components §6:** add the trusted domain as the layer beneath E1 to E4 that they all assume; add rows for credentials and gate execution; add the model-call gateway as an option for E2/E3 and for J12. §3 base-harness requirements: add "pinned version and introspection of what loaded", "accepts a custom model endpoint". §4 record catalogue: base-harness profile, isolation profile, capability-request record.
- **omp mapping §9b:** version 19.5.1; project trust still always true (tested); extensions in-process with no isolation; subagents, eval agents and the advisor reach `tool_call` handlers; no-UI approval fails closed.
- **Gap list and open questions:** Q14 and Q07 gain this document as their proposal for the security half.

## 13. Questions for Jon (each with a recommended answer)
1. **Threat posture.** Should TurboGoost defend against agents taking shortcuts and against untrusted content and project-supplied config, but treat deliberately hostile code from outside parties as out of scope until you accept outside contributions? *Recommended: yes.*
2. **Where it runs.** One disposable container or VM per agent run on a host you control, with the trusted pieces in a separate domain the agents cannot reach? *Recommended: yes; this extends D-14.*
3. **Outside triggers.** Can people other than you open issues or pull requests that start work on the repositories TurboGoost will run on? *Recommended answer to aim for: no for now, and treat repository content as untrusted either way.*
4. **Credentials.** Agents never hold long-lived credentials; each run gets a token that can push only its own branch and dies when the run is superseded; only the merge queue can write main; the model key stays outside agent environments? *Recommended: yes.*
5. **Protected set.** Add everything that decides how checks run, every harness and agent configuration or instruction file, and Git internals to the protected set? *Recommended: yes.*
6. **Repository host.** Does your plan enforce branch protection and code owners on private repositories? *Recommended: confirm; if not, the trusted pieces enforce it alone and the risk table rises for T1, T32.*
7. **Network per role.** Builders and verifiers get no network except a read-only package source; investigators get the web but no workspace and no write tools? *Recommended: yes.*
8. **A "this check looks wrong" action** for builders, at a cost of one enum value in an existing action, measured in the pilot? *Recommended: yes.*
9. **Changes to the trusted pieces or enforcement configuration** (including base-harness upgrades and anything crystallized from orchestration) count as "changing authority or approval rules" and need you? *Recommended: yes; crystallized steps never enter the trusted pieces.*
10. **Security canaries (E-SEC)** run in the pilot and on every base-harness or enforcement change? *Recommended: yes.*
