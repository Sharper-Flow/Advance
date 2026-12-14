# R8-D: isolation source (J13), the tier line (Q23), agent-to-agent awareness (B8)

Status: research and PROPOSALS only. Nothing here is a decision. No technology pick. Omp.sh is the working assumption; designs below avoid omp-specific coupling.

Read-depth key. FULL TEXT = fetch tool returned page text I could query; SUMMARY = fetch tool returned a model-written answer to my prompt (all web fetches this round are of this kind, so none is "full text" in the strict sense, and pages marked truncated were not read to the end). Not read: Palantir/Sarma journal versions (ISR techreports 06-17, 07-2), TeamWATCH, Docker microVM architecture post, gVisor and Firecracker primary docs, Pi security doc (already read in an earlier round).

---

## J13. Who supplies OS-level isolation for prohibitions that tool hooks cannot see?

### 1. What is known
Our own files:
- No candidate base except CodeWhale ships an OS sandbox. omp: "approval is not a sandbox", default mode yolo, `isProjectTrusted()` always true, can embed inside an external sandbox via write/delete fallback hooks (`backstock/research/base-harness-field-comparison/02-capability-matrix.md`, N4; summary line "enforcement against an agent's process must come from outside the harness (container/VM)").
- Concord reached the same boundary: its authority system defends against authority asserted in tool arguments, not against the agent's process (CD-0071); trunk write protection is "deliberately unguarded", "Concord supplies no filesystem sandbox" (CD-0072) (`backstock/research/concord-and-base-harness/01-concord-deep-read.md`, lines 46-47).
- A folder's prohibition is reliably enforceable only by OS or repo-host controls (sandbox filesystem, branch protection, CODEOWNERS, CI); its help degrades gracefully (`backstock/research/folder-vs-agent-responsibility/folder-vs-agent-responsibility.md` 4.2). [AGREED] P10: prohibitions are enforced outside the harness (principles section 9). The architecture lists E2 as ownerless and J13 as the gap (`core/synthesis/architecture-components-and-flows.md`, E2 and J13).
- CodeWhale's own sandbox is only active where bubblewrap exists; in our container it printed "policy only; no execution sandbox available" (field comparison 03). So even the one built-in sandbox is conditional.

External (SUMMARY depth; vendor docs, so describing their own product) [EXTERNAL EVIDENCE M for stated behavior, L for effectiveness; no outcome data anywhere]:
- Claude Code docs: the built-in sandbox is OS-enforced (Seatbelt on macOS, bubblewrap on Linux and WSL2; Windows native unsandboxed) and covers only Bash, PowerShell and Monitor commands and their children. Read/Edit/Write, command hooks, local MCP servers and LSP run outside it and are gated by permission rules only. Default: writes confined to working directory and temp; credential directories hidden; network via host proxy with an empty allowlist; protected paths (settings, hooks, `.mcp.json`, shell startup files) write-denied. Escape hatches exist (excluded commands, unsandboxed retry), controllable by managed settings; `failIfUnavailable: true` makes it fail closed (`code.claude.com/docs/en/sandboxing`; page truncated at 100k of 120k chars).
- Same vendor's environment page: six isolation tiers by what is wrapped: per-command sandbox; `srt` sandbox runtime wrapping the whole agent process (tools, hooks, MCP); dev container; custom container; VM/microVM (Firecracker named); cloud VM. It states plainly that the per-command sandbox "is not sufficient for fully unattended runs", that unattended runs should sit in container, VM or `srt`, and that dev containers are "a convention rather than an enforcement boundary" unless device management forces them (`code.claude.com/docs/en/sandbox-environments`, read to the end).
- `srt` (`github.com/anthropics/sandbox-runtime`): process-wrapping Seatbelt/bubblewrap tool, beta research preview, deny-then-allow reads, allow-only writes, proxy-based domain egress; Linux deny lists are built at launch so files created later (git init, clone) are not covered; nested user namespaces off by default (page truncated in the Windows section).
- Docker's comparison (SUMMARY; vendor blog, product-promoting): containers share the host kernel (weak); VMs strongest but costly (their table: about 4 GB RAM and 30-60 s boot per Lima VM); microVMs (Firecracker class) give a dedicated kernel with seconds-scale boot; gVisor is a user-space kernel, Linux-only. No benchmarks for microVMs or gVisor on the page.

Shared limit stated by every source: egress allowed means exfiltration of anything readable is still possible; a writable project mount can still be modified.

### 2. RECOMMENDED ANSWER [PROPOSAL, not a decision]
Isolation is the host's job, specified by TurboGoost as a requirement, verified by TurboGoost, never implemented by it. Concretely, three-way split:
1. **TurboGoost owns the requirement and the proof.** A short, harness-neutral "isolation profile" record (owner: harness level, strength mandatory-fixed, per P6/P7): agent process cannot write outside its declared working set and the protected set; cannot read credential locations; egress is allowlisted; the profile lives where the agent cannot write. A launcher check refuses to start the orchestrator unless a startup self-test passes (write to a protected path fails, write to a denied host fails). This is fail-closed and costs zero model context.
2. **The host supplies the mechanism**, ranked by what the profile needs, not by product: (a) whole-process wrapper (srt-class or container) is the minimum for any unattended run, because per-command sandboxes leave file tools, hooks and MCP unwrapped, which is exactly the surface a "tool hook cannot see" problem is not about but a rogue extension is; (b) separate OS user plus repo-host controls (branch protection, CODEOWNERS, CI) cover the protected set and trunk, which the sources agree no agent process should be able to write; (c) microVM/VM only where the threat model needs a separate kernel (untrusted code, multi-tenant). Containers alone are weak against kernel escape [EXTERNAL EVIDENCE M], adequate against accidents.
3. **omp specifically** [INFERENCE from field comparison 02]: omp needs nothing from us except to run inside the wrapper and to route its write/delete fallback hooks to it; add a pinned, outside-the-tree hook set because omp auto-loads project extensions with no trust gate. Parallel worktrees (merge proposal) should each mount only their own worktree writable plus a read-only view of the protected set.

Evidence strength: M that no candidate supplies this and that host-level wrapping is the field's answer (consistent across Claude Code docs, Pi security doc, Concord CD-0071, our matrix); L that any specific mechanism is sufficient (no escape-rate data; srt is beta). Tradeoffs: stronger isolation costs setup and breaks some tools (nested namespaces, Docker-in-Docker, Linux globs); weaker leaves the shell gap. Context cost: none at run time (rules live outside the model); a one-line "your sandbox denies X" error text is the only context touch, and keeping it terse is the cheap part.

### 3. Needs Jon
Where Jon actually runs this (own machine, remote VM, Anthropic cloud session like this one) and the threat model: accident-containment versus hostile-code. This decides tier (a) versus (c). Also who owns the isolation-profile record (harness-level, so TurboGoost-owned per P6; Jon's approval needed only if it widens).

### 4. Cheapest validation
Spike in a throwaway repo: run omp inside srt (or bubblewrap) and inside a plain container; attempt (i) a shell redirect into a protected path, (ii) `git init` in a denied subtree, (iii) a project extension that writes `~/.ssh`, (iv) an egress call to a non-allowlisted host. Record which are blocked. About a half-day, no model spend beyond the attempts. Directly answers field-comparison spike S6.

---

## Q23. Where does the long-term versus back-stock line fall, and does "long term" include distilled synthesis that is not an agreement?

### 1. What is known
- Jon [AGREED, principles section 10]: organized by meaning and by "what should be kept long term vs what is more back-stock research." The mechanical line and its link to promotion stages are open.
- Architecture section 8 proposes the tier be a derived view: owner-accepted durable records are long-term (`core/`); task-local, superseded, research, source, history are back-stock; promotion stages move records across. It flags that Jon must say whether "long term" means accepted-authoritative or wider.
- Test against our own layout [INFERENCE, from `README.md` and `core/README.md`]: the derived rule misplaces three populations that `core/` already holds on purpose: `synthesis/` (living, "not decisions"), `hypotheses/` and `open-questions/` (by definition not accepted), `proposals/`. Under "accepted = long term" they would all be back-stock, which contradicts both the current structure and the loading goal (a newcomer needs to know what is open). Conversely `core/README.md` already has three load levels (always 30 KB; for current work 26 KB; on demand about 100 KB), so the line is not binary. The derived proposal conflates two axes: authority/durability and default-load.
- Practice (general knowledge, not fetched this round; [EXTERNAL EVIDENCE L as cited here, INFERENCE as applied]): tiered documentation schemes (Diataxis-style separation by user need; ADR logs keep superseded records readable but marked) keep authority orthogonal to retrievability; archive-versus-active practice moves things out of default view by inactivity or supersession, not by whether they are "decisions"; hot/warm/cold storage tiers key on access frequency and regenerability; progressive disclosure says load a small index first and depth on demand. All point to: the default-load set is chosen by role in the work, and removal from it is by supersession or regenerability, not by lack of authority.

### 2. RECOMMENDED ANSWER [PROPOSAL]
Keep the derived idea but split it into two derived fields, so the tier is still a view, not a new decision:
- **Retention class (the long-term versus back-stock line).** Long-term = anything a future worker needs to continue without re-deriving: (a) accepted records; (b) *live* records (proposed, hypothesis, open question) while open; (c) distilled synthesis that is the compressed substitute for its sources. Back-stock = raw research, sources, history, superseded records, task-local scratch.
- **Authority label (separate, already agreed).** Distilled synthesis is long-term but carries `derived, not authoritative`; it never rules in a conflict (matches "summaries never carry authority", Concord part, principles section 10).
- **Load class (always / task / on-demand)** derives from retention class plus scope: accepted mandatory-set records always; live and synthesis by task scope; back-stock on demand by index.
Rule for synthesis: it stays long-term only while it (i) lists the versions of what it derives from and (ii) is rebuildable from them. If a source changes, it is flagged stale and withheld from default load, exactly as stale records are (P8). If it is not rebuildable and nobody owns it, it is back-stock. This answers Jon's "wider than agreement" question as: wider, but never authoritative.
Evidence M on structure (consistent with our own layout and P8, practice L-M); the specific three-class cut is my INFERENCE. Context cost: the point of the split. Synthesis in the tier-2 "task" load class is read only when a task touches it; the always set stays the 30 KB agreed tier. Cost of the rule itself: two metadata fields per record, derived at index build, zero in agent context.

### 3. Needs Jon
One sentence: is a distilled synthesis (a map, a brief) "long term" in the sense he meant, as long as it is labelled non-authoritative? And is the always-loaded set meant to shrink toward accepted rules plus briefs only?

### 4. Cheapest validation
Classify the existing roughly 100 files with the two derived fields from their directory, status and "derived-from" presence; count files where the rule disagrees with current placement. Zero or a handful of disagreements means the rule describes what we already do; many means the rule or the layout is wrong. One hour, no model needed.

---

## B8. Unread awareness papers and what they imply for the merge model

### 1. What is known
- Merge model [AGREED, principles section 10]: serialized test-gated queue; agents do not check on each other; harness watches for overlap and notifies only on events concerning an agent; awareness added "only if measured overlap rates justify its context cost". Earlier round marked Palantir and TeamWATCH unread (`backstock/research/parallel-agents-merging/01-findings.md` 3.5, `02-read-depth-and-gaps.md`).
- **CAID discrepancy RESOLVED** [EXTERNAL EVIDENCE H for the numbers, SUMMARY of PDF Table 2, stored copy dated 2026-10-29]: arXiv 2603.21489 (Geng and Neubig) reports both figures. +25.6 points on PaperBench is MiniMax 2.5 (10.5 to 36.1), the weakest baseline; +14.7 on Commit0-Lite is the same model (42.3 to 57.0). For Claude Sonnet 4.5: PaperBench 57.2 to 63.3 (+6.1), Commit0-Lite 53.1 to 59.1 (+6.0). Our earlier brief's 63.3 versus 57.2 is correct for Sonnet; the abstract headline is a best case. CAID used 2 engineers on PaperBench and 4 on Commit0-Lite; Commit0 rose from 2 to 4 and fell at 8; PaperBench gained little past 2 while cost rose. Soft isolation (no worktrees) scored 55.5 on PaperBench, below single-agent 57.2; worktree isolation 63.3. No merge-conflict rate reported. Implication: isolation, not awareness, carried the gain; effect size for a strong model is about 6 points, not 25.
- **Palantir** (Sarma, Redmiles, van der Hoek, 2007 ASE paper; SUMMARY): shares workspace changes between developers, adds indirect (signature) conflict detection. Evidence is two pilot studies, 3 versus 3 and 4 versus 4 subjects, with staged conflicts and simulated teammates; authors say no statistical conclusions can be drawn; no precision/recall; no overhead measurement; Java signatures only; acknowledges icon overload at scale. [EXTERNAL EVIDENCE L]. Journal version and TeamWATCH not read.
- **Crystal** (Brun et al., FSE 2011, SUMMARY): in 9 open-source systems, 16% of merges had textual conflicts; 33% of merges the VCS called clean were build or test conflicts (per-system counts did not obviously match the percentages); 19% of potential earlier merges would have conflicted; mean textual conflict persisted 9.8 days (median 1.6). Palantir, FASTDash, Syde etc. compared only qualitatively; Crystal's "fewer false positives" claim is argued, not measured [EXTERNAL EVIDENCE M for rates in human teams, L for the comparison]. These are human-team rates, not agent rates.
- **Hattori, Lanza, D'Ambros 2011** (USI TR, SUMMARY, last 20k chars unread): 10 participants; conflict warnings prompted communication and smaller, more frequent check-ins, but runs showed overwrites and tool defects; interruption cost not measured [L].
- Already in our files: agent-side overlap frequency is unknown (constructed 97% interference versus 1 in 834 in mined PRs; `parallel-agents-merging/01-findings.md` 2.4); Cursor found locks cost throughput and drift; Claude Code teams advise disjoint file ownership.

### 2. Implication and PROPOSAL
The approved model already matches the evidence: no peer awareness paper shows a measured benefit for agents, and the human-era papers are small pilots whose own authors disclaim conclusions. Awareness has a real cost in an agent (every notification is context; Palantir itself worried about overload). So:
- Keep the approved default (isolation plus gate; no agent-to-agent awareness). Evidence M.
- Replace "measured overlap rates" with a defined cheap measure now: per merge-queue run, log (a) textual conflict at merge, (b) post-merge gate failure attributable to another increment, (c) files touched by two live branches at admission. Crystal-style speculative merge-and-test run by plain code, not an LLM, is the precision detector and costs no agent context [INFERENCE from Crystal's argument].
- Suggested trigger for adding awareness, to be tuned not adopted: add a harness-sent, one-line, event-only notice only if (b) exceeds some rate a pilot sets (placeholder: gate failures from cross-branch interaction in more than about 1 of 10 merges). Threshold is a placeholder, not evidence-derived.
- Setting expectations: for a strong model CAID suggests parallelism buys about 6 points at 2 to 4 agents, so the minimum-context goal argues for the smallest N that passes.
Evidence strength H for the CAID numbers, M for "isolation beats awareness", L for the trigger threshold. Context cost: zero for the default; one line per event if triggered.

### 3. Needs Jon
Nothing blocking. Optional: whether a pilot run's overlap data may use his repositories (already approved for experiments, principles section 10).

### 4. Cheapest validation
Run the same set of 10 to 20 tasks with 2 and 4 worktree agents, log (a) to (c) above, no awareness. If (b) is under the pilot threshold, awareness stays out; this also gives agent-side overlap data that nobody has published.

---
Sources: our files cited inline; code.claude.com/docs/en/sandboxing and /sandbox-environments; github.com/anthropics/sandbox-runtime; docker.com/blog/comparing-sandboxing-approaches-ai-agents; arxiv.org/abs/2603.21489 and /pdf/2603.21489; ase-conferences.org/olbib/p94-sarma.pdf; cs.ubc.ca/~rtholmes/papers/fse_2011_brun.pdf; ssl.lu.usi.ch/entityws/Allegati/11qualitative.pdf. All via summarizing fetch, as marked.
