# Structure as information: naming, grouping and hierarchy as a design driver

Status: **[N] proposals awaiting Jon**, except the quoted sentence, which is **[A]**. Tags: [A] agreed, [N] new proposal, [H] hypothesis, [O] open, [I] inference, [E] external evidence.

## 1. What Jon said [A]
Message cmsg_01NLY134FkEfRrBkaroxA9bgWCccHLiJ1Avaq8grWRRftE, verbatim: "A side note that’s critical to this whole thing: Naming schemas, grouping, and hierarchy is EVERYTHING. Only what we don’t want most agents to see should be abstracted and separate from the codebase itself. We need something like graphify for agents to use"

## 2. Proposal 1: a first-class design driver [N]
Naming, grouping and hierarchy sit beside minimum context as a design driver. The codebase's own structure and names should carry as much of what agents need as possible, so that a path and a filename answer "what is this, who owns it, what governs it" before any record is read. This strengthens the agreed semantic-organization principle (principles §11, §13 D-01); it adds no new guarantee. Whether it helps agents is **[H]**; it is measured by the same minimum-context measures (M1 to M4) and the semantic-organization pilot measures, which are parked by "No pilot yet" (D-18).

## 3. Proposal 2: default home is in or beside the code [N]
Rule proposed: **information lives in or beside the code unless most agents should not see it.** The separate store holds only the hidden remainder.

Re-examination of the seven stores (architecture doc, store table). All placements are proposals; the first column is the proposed home.

| Store | Proposed home | Why |
|---|---|---|
| S1 Protected intent (Intent Contract, ownership, elicited clauses) | In the repo, as well-named files at protected paths | Agents already receive parts of it. Protection is the gate rejecting any change to protected paths, not hiding. Jon-approved changes only. |
| S2 Rules, decisions, waivers | In the repo, beside what they govern (directory = scope) | Scope by location replaces a scope field and a lookup. |
| S3 Engineering Plan | In the repo, under the same naming scheme | Current truth only; history is Git. |
| S4 Task-carried | On the task branch | Already ephemeral and in Git. |
| S5 Run state (queue, leases, parked questions) | Outside the code, operational files | Not information about the code; small. |
| S6 Event log | Hidden: owned by the gate account | Enforcement evidence; agents must not edit it. |
| S7 Back-stock | In the repo (a `backstock/` tree, as in this project) | Already agreed not loaded by default; folder placement does that. |
| Hidden acceptance tests, gate script, authority and enforcement material | Hidden: owned by the gate account | The only material that must be unreadable (D-86, hooks-only proposal section 9). |

Consequences [I]:
- Area records, ownership records and catalogues become **directory structure plus short, consistently named files** rather than records in a store. A scope is a path; "who owns this" is the file at that path.
- The clause stamp `id@rev` can be a path plus a Git revision; one fewer identifier system. Needs checking against the record-schema proposal.
- The separate record store shrinks to the hidden set (tests, gate, event log) and operational run state. This fits "Simple and fast is best" and may cut: the area-record store, the scope-lookup index, and part of the records envelope (scope, id and rev fields derivable from path and Git).
- The cost: everything in the repo is writable by agents on Jon's account (hooks-only). Protection of intent and rules then rests on the gate refusing changes to protected paths, which is already the agreed shape (P10, test-gated queue). Needs a walkthrough before it is relied on **[O]**.

## 4. Proposal 3: a navigation tool for agents, and a hook [N]
Jon asked for "something like graphify for agents to use": a tool that lets an agent see structure (what exists, how it is grouped, what depends on what) without reading files. Another thread is researching the tool and the conventions for naming, grouping and hierarchy; it will write to `backstock/research/` and `core/proposals/`. Hook left here, unspecified on purpose:
- The tool is read-only over the repo's structure and the harness's deterministic indexes; it is called by agents, and by the harness when it builds a task brief.
- It must not become a second source of truth: derived from the tree, rebuilt, never authored **[N]**.
- Its output size counts toward minimum context.
- No product or technology is chosen here. Graphify is named by Jon as a kind of tool; I have not researched it and treat its properties as unknown **[O]**.

## 4a. Reconciliation with the naming, placement and code-map proposal [N]
The later proposal `naming-placement-and-code-map-2026-12-11.md` fills the hook in section 4 and supersedes sections 3 and 4 of this file where they differ. Agreement: the same placement rule; the same hidden set; the code map is derived, rebuilt and read-only. It adds: twelve naming conventions, a code map queried by the harness first and returning pointers, and an identification of the tool as Graphify-Labs graphify (to be confirmed, now D-101). Differences and points to settle:
- **Who protects repository files.** It says hosted protections decide who may change them. Under D-97 the gate and canonical main are local, so the same protection is the gate refusing protected paths, with the host as backstop (hooks-only section 9). Same placement, different enforcer. **[I]**
- **Intent Contract in the repository.** Both put it there; Jon's own words do not say. This is D-102, his to decide.
- **Schema fields.** Both derive scope, kind, rev and seq from path and Git; its section 7 lists the exact schema edits (waiting for the integration round).
- This file's S5 (run state) outside and S6 (event log) hidden matches its "outside the repository" list.

## 5. What this does not change
Agreed guarantees, P1 to P10, builder-sees-no-tests, the Jon-owned and agent-owned governance split. Nothing here is closed until Jon answers.

## 6. Open questions for Jon (his, if asked; now D-101 to D-105 in the decisions file)
1. Is "separate from the codebase" meant to cover only the hidden tests, gate and event log, as proposed here? If he also wants the Intent Contract kept out of agents' reach, the gate-path-protection idea changes.
2. Convention content (what names, what groups) is engineering for agents to propose, with Jon approving only where it encodes his intent **[N]**.
