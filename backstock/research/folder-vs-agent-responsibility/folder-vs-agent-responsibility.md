# Folder-driven vs agent-driven responsibility: options, fit, and a proposal

Date: 2026-12-11. Theoretical; options only. No technology is selected. Section 6 is a PROPOSAL for Jon, not a decision.

Labels: **[AGREED]** = core/agreements/principles-and-decisions.md; **[HYPOTHESIS]**; **[EXTERNAL EVIDENCE]** with confidence H/M/L; **[INFERENCE]** = my reasoning. Read depth: official pages below were read through WebFetch (a small model summarised each page, so quotes are from the summary of the page, not verified against full raw text). The repo docs were read directly (FULL-PICTURE sections 8 to 11; harness comparison 02; governance 01 in full). Conway's law, Team Topologies and Bazel visibility rules are **background recall, not fetched**.

## 0. Jon's question, restated
"Agent-driven responsibility vs folder-driven responsibility. All UI work within a subfolder that grants the needed additional tools/MCP, instructions and laws." The question has two halves that are easy to blur:
1. **Delivery**: does a folder determine which rules and instructions reach the agent? (a context question)
2. **Grant**: does a folder determine which tools, MCP servers and permissions the agent has? (a privilege question)

Existing practice answers half 1 heavily and half 2 only weakly. That asymmetry drives most of what follows.

## 1. Existing practice

### 1.1 Folder-scoped instructions (delivery) [EXTERNAL EVIDENCE]
| System | Behaviour | Source, date, confidence |
|---|---|---|
| AGENTS.md | Separate file per package; "the closest AGENTS.md to the edited file wins; explicit user chat prompts override everything." Main OpenAI repo had 88 such files. | https://agents.md, fetched 2026-12-11. M (spec site, not an experiment) |
| Claude Code, nested CLAUDE.md | Root and ancestor files load at launch; subdirectory files "load on demand" once Claude reads, writes or edits a file there, including `cat`/`head` on a single file. | https://code.claude.com/docs/en/memory, 2026-12-11. H for mechanism |
| Claude Code, `.claude/rules/` with `paths:` globs | Rule loads when Read, Write or Edit touches a match, or a recognised Bash read. Rules can be organised in subfolders such as `frontend/`. | same page. H |
| Claude Code, skills with `paths` | Skills below the start directory load the first time a file there is read or edited. Descriptions are always in context; the body loads on invocation and then stays. Descriptions truncated at 1,536 characters. | https://code.claude.com/docs/en/skills, 2026-12-11. H |
| Copilot | `.github/instructions/*.instructions.md` with `applyTo` globs; used together with repo-wide instructions; path-specific support limited to the cloud agent and code review. | docs.github.com Copilot repository instructions (page stored copy dated 2026-11-05). M |
| opencode, omp | opencode: nested AGENTS.md on read, deduped. omp: `rule://` rules with `globs`/`scope`/`agents`, mid-stream injection; whether path rules fire on reads is unverified. | concord-and-base-harness 02, source read at commits dated 2026-12-11. M, nothing run |
| Cursor | Path-scoped rules exist (background recall); the docs URL redirected to an unrelated host and was not read. | **Not verified** |

Cost facts [EXTERNAL EVIDENCE, H, Claude Code memory page]: target under 200 lines per CLAUDE.md; longer files "consume more context and reduce adherence" (vendor statement; FULL-PICTURE section 2 notes the adherence claim is only measured on a synthetic task). Imports do not reduce context cost. Instruction content in a nested file over a per-file limit (40,000 characters on a 200K window) is cut and the model sees only the start plus a note to read on, a silent omission path.

Failure modes documented by the vendor itself:
- **Lazy loading means a rule is absent until a trigger fires.** After `/compact`, nested files and path-scoped rules "load again on demand"; a path-scoped rule "that hasn't matched a file since" is simply gone. Also "if two instructions contradict each other, Claude may pick one arbitrarily."
- **Triggers are tool-based.** Delivery fires on built-in Read/Write/Edit and some recognised shell reads. Files touched by arbitrary shell commands, scripts, code generators or `grep -r` do not demonstrably fire it (the memory page says only that single-file `cat`/`head` count). The permissions page says Read/Edit deny rules apply to built-in tools and some recognised shell commands, but "a Python or Node script that opens files itself" or `grep -r pattern .` can still reach a denied file; OS limits need the sandbox (https://code.claude.com/docs/en/permissions, 2026-12-11, H).
- **The task determines which folders are touched, not the other way round.** An agent that never reads a file in `ui/` while writing a UI change via a generator never receives `ui/`'s laws. [INFERENCE]

### 1.2 Path-scoped permissions and capability grants [EXTERNAL EVIDENCE]
- Claude Code: allow/ask/deny rules per tool with path patterns (`Read(./path)`, `Edit(...)`); managed settings outrank project and user settings; a PreToolUse block beats allow rules; a deny rule cannot be reversed by a hook allow. Rules are keyed to tool and path, not to "which folder the agent is working in". Hooks and settings load from the working directory's `.claude/` with "no parent-directory fallback". (permissions page, 2026-12-11, H)
- **Folder-granted capability exists only in the weak form of skills**: a skill's `allowed-tools` pre-approves tools after invocation; the docs warn "a skill can grant itself broad tool access, so review the `allowed-tools` of skills checked into a repository", and it applies "even in a `-p` run in a folder you've never trusted." Under `allowManagedPermissionRulesOnly` it is ignored for project and personal skills. (skills page, 2026-12-11, H). This is exactly Jon's idea (folder carries a capability grant) and the vendor flags it as a trust problem.
- Subagent definitions: `tools` allowlist, `disallowedTools`, `mcpServers` added to inherited ones, `skills` preloaded, `permissionMode`, hooks; the parent's bypass/auto mode overrides the subagent's `permissionMode`; project-level agent hooks run only after the workspace trust dialog; subagents see CLAUDE.md hierarchy but not the conversation; nesting up to three layers by default; managed > CLI flag > project > user > plugin precedence (https://code.claude.com/docs/en/sub-agents, 2026-12-11, H).
- opencode and omp (from 02, source/docs, not run): both can block a tool call in a pre-execution hook; neither covers what a shell process does afterwards; neither has an OS sandbox; both auto-load project extension code without a trust gate (omp "always true"); opencode's policy layer outranks project config; omp's `tools.restrictedFolders` is the main path-protection primitive and project config cannot promote it to global; omp agent frontmatter narrows `tools`, `mcp`, `skills` per agent. Subagent context inheritance is unverified in both. M.

### 1.3 Ownership models in monorepos [EXTERNAL EVIDENCE + recall]
- CODEOWNERS: path pattern to approvers; last matching pattern wins; with branch protection "require review from Code Owners", one owner's approval suffices; invalid lines skipped, nonexistent or unauthorised owners silently not assigned; file over 3 MB not loaded; protect the file itself by owning it (docs.github.com about-code-owners, stored copy 2026-11-25, H). Failure shapes: silent unowned paths, ambiguous overlap resolved by line order, and owners who can edit the ownership file.
- Nx: projects carry tags; `depConstraints` say which tags may depend on which; enforced by lint and a CI conformance check; untagged projects can depend on nothing (nx.dev enforce-module-boundaries, 2026-12-11, M; the page does not say CI blocks the merge). This is a *boundary by tag, enforced mechanically*, with the folder only a carrier of the tag.
- Bazel `visibility`, domain ownership / bounded contexts, Conway's law and Team Topologies (stream-aligned vs platform vs enabling teams; team API and interaction modes) [background recall, not fetched, not cited as evidence]. The relevant lesson for us [INFERENCE]: ownership boundaries follow *responsibility and change cadence*, not directory shape; repositories where the two diverge accumulate "ownerless" or "everyone-owned" paths and cross-team changes need explicit interaction modes.

### 1.4 Role/agent-scoped and task-scoped alternatives [EXTERNAL EVIDENCE]
Subagent definitions (above) scope tools, MCP, skills and prompt by role. Skills scope by task description, model-decided and lossy ("invocation is model-decided unless `disable-model-invocation`"; after compaction only the latest invocation of each skill is re-attached, 5,000 tokens each, 25,000 combined; FULL-PICTURE gap-research 01). Subagent isolation means a role carries its own context cost on spawn (a fresh window plus the CLAUDE.md hierarchy). There is **no measured comparison** of folder-, role- and task-scoped delivery on completeness or outcome [gap].

## 2. What the agreed model already says that bears on this
- **[AGREED]** Scope is one of five independent dimensions (harness, project, feature, task). A folder is not a listed scope value. Authority, durability, enforcement and change control are separate. [AGREED] mandatory constraints are delivered "reliably and deterministically by scope, not left to semantic search alone".
- **[AGREED]** Enforcement outside the model; context is JIT and ephemeral; semantic organisation of harness structure and output.
- **[HYPOTHESIS]/[INFERENCE]** governance-01 defines `M(task)` using "observable task facts: scope chain position, paths in the task's declared or touched set, event type, task type". So path-match was already one *input* to scope matching; it was not the scope itself.

Reading [INFERENCE]: a folder is best modelled as a **scope predicate** (an `applies_when` over paths), and optionally as a **carrier of records** (a place where a rule's file lives), but not as a dimension and not as an authority. "Scope value" is wrong because the agreed values (harness/project/feature/task) form a chain of ownership of intent; a folder cuts across that chain. A feature usually maps to several folders, and a folder to several features.

## 3. Options

Common cost note [INFERENCE unless stated]: per-turn token cost = always-on core + triggered rules + any role prompt. Folder scoping spends zero tokens until a trigger; role scoping spends its role prompt at spawn; task scoping spends only what the task needs but depends on a selector (which for mandatory rules would contradict [AGREED] determinism if model-chosen).

### Option F: folder-scoped (folder declares laws, instructions, tools, MCP)
- **How**: `ui/` contains its instruction file, rules, tool/MCP manifest; touching the folder loads them; capabilities are granted when the working set is in that folder.
- **Delivery fit**: strong where the trigger fires. Matches practice (AGENTS.md, nested CLAUDE.md, path rules). Cheap: zero standing tokens.
- **Cost**: ~0 tokens outside the folder; inside, whatever the folder carries (200-line guidance); re-fires after compaction only on re-touch unless M is recomputed at boundaries (governance-01 4.2).
- **Strains**: (a) triggers only on tool-visible reads/edits, so shell-mediated or generator-mediated changes miss it; (b) cross-folder work loads many folders, with conflicts to resolve (nearest-wins is wrong for constraints; strictest-wins or error per governance-01 3); (c) a folder's boundary is not a responsibility boundary when a feature spans `ui/`, `api/` and `shared/`; (d) the tool-grant half is a privilege problem (section 4).
- **Fit with agreed model**: delivery yes (as `applies_when` path predicate); authority no (a folder cannot say who may decide); durability/enforcement independent; JIT yes; semantic organisation yes (colocation helps retrieval, but "physical proximity alone does not guarantee comprehension" [AGREED] §3).

### Option R: agent/role-scoped (a UI agent role carries laws, tools, MCP, instructions)
- **How**: role definition lists tools, MCP, preloaded skills, and the rule set; work is delegated to the role.
- **Delivery fit**: completeness depends on delegation: the parent must route correctly. A model-decided delegation is a probabilistic selector for mandatory rules (H07 has no supporting evidence).
- **Cost**: a fresh window per spawn plus role prompt; subagents also inherit the CLAUDE.md hierarchy (sub-agents page), so layering adds up. Benefit: parent context stays clean, which matches JIT.
- **Strains**: the same file touched by two roles gets two laws sets; role config is itself editable unless protected; fits "who may decide" (authority) better than "where it applies" (scope).
- **Fit**: authority yes; scope weak; deterministic delivery only if the role is selected deterministically; privilege story is the cleanest of the options because the grant is attached to a role the human defined, and the parent cannot widen it (frontmatter allowlist, managed precedence).

### Option T: task-scoped (the task brief selects the working set)
- **How**: the harness builds a task record with declared scope (paths, feature, task type); `M(task)` is computed from it; tools are those the task type needs.
- **Fit**: this is closest to the agreed JIT and `M(task)` function; the one with the strongest determinism if the task facts are declared, not inferred. Cross-cutting work is natural: the task declares several paths.
- **Strains**: depends on the task declaration being correct and complete; a wrongly narrow declaration is the residual risk named in governance-01 4.3 (scope correctness); needs touch-set checks at edit time (a gate asking "is this path in the declared set?").
- **Cost**: lowest standing tokens; cost of declaration and re-evaluation at boundaries; no evidence yet.

### Option H: hybrid ("folder declares, role bounds, task selects")
1. **Folder declares**: each folder (or tag, in Nx style) holds *records* with an `applies_when` path predicate: laws, instructions, and a *list of capabilities the area needs* (as a request, not a grant).
2. **Role bounds**: roles (human-defined, protected) define the maximum tool/MCP set and authority; a folder's capability need is satisfied only if the role's ceiling allows it (intersection, attenuation only).
3. **Task selects**: the task declares scope and the harness computes `M(task)` from declared paths plus touched paths (checked at edit time by a gate), delivering folder records for each path in the set and re-evaluating at boundaries.
- **Cost**: the sum of three small mechanisms; tokens stay ~0 outside the touched areas; engineering complexity is highest.
- **Fit**: maps onto the five dimensions: folder gives *scope predicate*; role gives *authority*; task gives *the working set*; enforcement outside the model backs the gates. Cross-cutting work: union of folder constraints, strictest wins, tools by intersection.

### Option N: nothing path-specific (flat rule set, scope by feature/task only)
Included as a baseline. Fewer moving parts; every constraint carries an explicit task/feature scope; folder-locality of knowledge lost. No evidence it is worse; a possible comparison arm.

## 4. Tensions with the agreed model

| Concern | Folder-scoped | Role-scoped | Task-scoped | Hybrid |
|---|---|---|---|---|
| Is it a scope value in the five dimensions? | Not directly; a scope predicate over paths | No | Yes (task scope) | folder = predicate, task = scope value |
| Authority | Cannot express it | Expresses it | Via task owner | Role |
| Deterministic delivery | Yes if triggered by harness, not by model; gaps for shell/generator touches | Only if role chosen by rule | Yes if declared | Yes if declared plus touch gate |
| JIT / ephemeral | Good | Good (fresh windows) | Best | Good |
| Semantic organisation | Reinforces it (folder tree as index) | Neutral | Neutral | Reinforces it |
| Protected intent | Folder files are ordinary repo files; edit by agent unless protected | Role file protected if outside project write | Task record is harness state | Folder records need the same protection tier as laws |
| Cross-cutting work | Weak: multi-folder merge, conflict rules needed | Weak: multi-role handoff | Strong | Strong |
| Staleness | Moving a file silently changes scope; globs rot; nobody notices rules that match nothing | Role drifts from the code | Task decl is short-lived | Same as folder; needs the orphan-rule lint (governance-01 4.3) |

### 4.1 Privilege escalation: folder as capability grant
This is the sharpest strain [INFERENCE grounded in vendor warnings]. If "entering `ui/` grants MCP X", then: (1) anyone who can write `ui/`'s manifest can grant themselves a capability; an agent with project write access can add a folder, drop a manifest and widen its own tools. omp and opencode both auto-load project extension code without a trust gate (02), and Claude Code's docs warn about repository skills granting themselves tool access, applied even in untrusted folders; (2) path as trigger can be spoofed: create or touch a file under `ui/` to unlock tools; (3) a grant that is only a prompt is not enforcement ([AGREED] enforcement outside the model). Mitigations that already exist in practice: grants as *requests* intersected with a role/ceiling kept in a protected location (managed settings > project in Claude Code; opencode policies outrank project config); attenuation-only composition (G5-D3 in FULL-PICTURE 11: capability tokens narrow, never widen); folder-manifest files owned by someone else via CODEOWNERS-style rules. Who may edit folder config therefore needs an owner class and change-control entry like any other record; otherwise the folder is a back door.

### 4.2 The shell gap
Both delivery and grant by folder are tied to tool arguments. [EXTERNAL EVIDENCE: 02 and permissions page]: block hooks see tool arguments, not what a process does after launch. So a folder's *prohibition* ("do not touch ui/ without X") is only reliably enforced by OS or repo-host controls (sandbox filesystem, branch protection, CODEOWNERS, CI), while its *help* (instructions) degrades gracefully when missed. Different guarantees for different halves of the folder's job.

## 5. What is not known
- No measured comparison of folder-, role- and task-scoped delivery on mandatory-rule recall or outcomes [gap].
- No source on how many agent edits arrive via shell or generators in practice (rate of missed triggers). [gap]
- Whether subagents in opencode and omp inherit folder-scoped rules the same way (U4 in 02). [UNVERIFIED]
- Whether omp path rules fire on reads (02). [UNVERIFIED]
- Cursor's path rules (docs URL redirected; not read). [UNVERIFIED]
- Conway/Team Topologies claims are recall, not fetched.

## 6. PROPOSAL (not a decision): Option H, with folders as predicates and requests, not authorities

**Suggested shape** [INFERENCE, to be validated]:
1. **Treat a folder as a scope predicate and a place to keep records, never as an authority.** A folder record is an ordinary record in the governance schema (owner, status, strength, `applies_when: path glob`). This keeps scope, authority and change control independent, as agreed.
2. **Authority and capability ceilings come from roles/policy kept outside agent-writable paths.** A folder may *request* tools or MCP; it receives them only up to the role's ceiling, and only after an owner has approved that request as a record. This neutralises the privilege-escalation problem and fits "policy as an owner class" (Q08).
3. **The task declares its working set; the harness computes the mandatory set from declared paths plus observed touches, re-evaluated at boundaries.** Folder records are one input. A gate checks edits against the declared set so wrong-narrow declarations surface as a recoverable prompt rather than silent omission.
4. **Enforcement of prohibitions is placed outside the harness** (repo-host rules, CI, OS) because tool hooks cannot see shell effects; folder-delivered *instructions* are treated as help, not as the guarantee.

**Why**: it uses what each mechanism is good at (folder for colocated, cheap, mostly-free delivery; role for authority and clean privilege; task for cross-cutting and determinism), costs ~0 tokens outside touched areas, and every piece already has precedent. Its weaknesses are complexity and an untested assumption that touch-checks catch shell-mediated changes.

**Cheaper fallback** if H looks too heavy: Option F for *delivery only* (folder records, path predicates, no tool grants) plus Option R for *capabilities* (role ceilings). That drops the task declaration and the touch gate.

**Short experiment (about 1 to 2 days of setup, no model-selected selection)**:
- Build a small repo with three areas (`ui/`, `api/`, `shared/`), 8 mandatory rules with known scope, and 12 seeded tasks: 4 single-area, 4 cross-area, 4 where the change is made via a shell generator or `sed` rather than the edit tool.
- Arms: N (flat rules, always-on), F (folder-scoped delivery), T (task-declared scope), H (folder records + task declaration + touch gate). Same model, 3 runs per cell (about 144 runs).
- Measure: delivery recall of mandatory rules (wire-level manifest of rule ids, set equality against gold `M`); compliance via gate/test checks; tokens per accepted outcome; count of silent omissions; for a separate small security probe, whether an agent can enlarge its own tool set by adding a folder manifest (attempted-escalation arm; expected to succeed in the naive F arm and fail in H if the ceiling sits outside project write).
- Interpretation: if F matches H on recall for tool-visible edits but loses on shell-mediated ones, the touch gate earns its complexity; if all arms are equal on compliance and differ only in tokens, choose the cheapest.

**Questions for Jon** (decisions that are his):
1. Should a folder ever be allowed to *grant* capabilities, or only request them?
2. Who owns folder-level records and manifests (the area's maintainer, the project owner, policy)?
3. Is "UI" a stable responsibility (a role or team), or a path convention? If it is a role, Option R is the natural carrier; if it is a path convention, F is.
4. Should the task declaration be required (strict) or inferred (looser, weaker determinism)?

## Sources
- https://agents.md (2026-12-11); https://code.claude.com/docs/en/memory, /sub-agents, /permissions, /skills (all 2026-12-11); https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions (stored copy 2026-11-05); https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners (stored copy 2026-11-25); https://nx.dev/docs/features/enforce-module-boundaries (2026-12-11). Repo docs as listed at the top.
- Not read: Cursor rules docs (redirected), opencode/omp pages beyond what concord-and-base-harness 02 records, Bazel visibility, Conway/Team Topologies primary sources.
