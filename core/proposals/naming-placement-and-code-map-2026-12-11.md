# Naming, placement beside the code, and a code map for agents

**Date:** 2026-12-11. **Status: proposal for Jon, not an agreement.** Nothing here selects a product, vendor, storage engine or file syntax. omp.sh is the working assumption [A §11], and nothing below depends on it.
**Labels:** **[A]** agreed (principles section cited); **[P]** proposed elsewhere and awaiting Jon; **[N]** new in this proposal; **[H]** hypothesis; **[E-H/M/L]** external evidence and its strength; **[I]** my inference; **[est]** an estimate, not a measurement.
**Evidence:** [backstock/research/naming-hierarchy-and-code-maps/](../../backstock/research/naming-hierarchy-and-code-maps/README.md) (01: graphify and comparable tools; 02: naming and hierarchy evidence). It builds on [semantic-graph-retrieval](../../backstock/research/semantic-graph-retrieval/README.md) and [semantic-organization-measures-and-pilot](semantic-organization-measures-and-pilot-2026-12-11.md).
**What I read.**
- In full: README, core/README, agreements at a glance, the principles file, the architecture plan, the semantic-organization proposal (sections 0 to 7), and the semantic-graph-retrieval research.
- In part: the minimum record schema proposal (sections 0 to 2 and its scope rules), the brownfield proposal (section 0 and stages S0 to S3), the hooks-only proposal (sections 3 to 6), the architecture components (C1 stores and placement notes), and the walkthrough findings (area-record rows).
- By index line only: the other proposals.
- External sources: read depth is stated in the research files.
**No experiment or pilot was run** [A §13, D-18].

## 0. One screen
Jon's side note, in his words: "naming schemas, grouping, and hierarchy is EVERYTHING. Only what we don't want most agents to see should be abstracted and separate from the codebase itself. We need something like graphify for agents to use."
1. **Graphify is identified [E-H].** It is the open-source tool from Graphify-Labs (`graphifyy` on PyPI, the `/graphify` skill). It parses a repository with tree-sitter, with no model, into a graph of files, symbols and edges (calls, imports, inherits), each edge tagged EXTRACTED, INFERRED or AMBIGUOUS. It can add model-extracted concepts from docs and images. It stays current by content hash and git hooks. Agents query it through narrow verbs with a token budget (`query`, `path`, `explain`, `def`, `callers`, `affected`) rather than loading it. It already ships a plugin for omp. **Its own evidence is weak [E-L]:** six code questions, and a token claim measured against reading every raw file. The closest independent study of the same design found **about 10x fewer tokens and half the tool calls, at slightly lower answer quality** (0.83 against 0.92) [E L-M]. Jon should confirm this is the tool he meant (question N-1).
2. **Naming really is the key [E-M].** Every retrieval method keys on names: grep, code maps (graphify refuses ambiguous names) and the model itself. Renaming code to meaningless names cuts model understanding by 11 to 29 points. **Misleading names do more harm than no names**, cutting completion by 17 to 34%. Prose overviews (AGENTS.md style) raise cost and do not shorten the path to the right file. One-line scent per folder or file does shorten it. One flat routing level beats deeper ones.
3. **A twelve-rule convention set [N]** (section 2). Jon's terms become area and folder names. Grouping is by area, meaning what changes together, not by technical layer. Hierarchy is shallow. Every folder has a one-line-per-child index. Every derived file sits at a path predictable from its unit (test, doc, decisions). Exported names are unique. A file's kind is in its suffix. Examples are in section 2.3.
4. **The placement rule, made concrete [N]** (section 3). By default every record lives in or beside the code it concerns: the Intent Contract, rules, decisions, the plan, area notes and back-stock. Hosted protections decide who may change it, not hiding [A §9 P8, D-75]. Only two things leave the repository:
   - what builders must not see: the executable acceptance suite and its hidden cases, the gate, canaries and gold labels [A D-86, P8];
   - operational harness data no agent should read: the event log, run state and caches.

   This turns the record store (C1) from a separate system into views over the repository, plus one hidden store. Git provides versioning and history, the agreed merge queue becomes the promotion path, and the folder gives a record its scope by default.
5. **A code map, in technology-neutral terms [N]** (section 4). It is a derived, rebuildable index of the repository as builders may see it. It holds paths and one-line scent, symbols, deterministic structural edges and governance edges (rule governs path, check verifies clause, supersedes). It is rebuilt by plain code after each merge and patched per branch. It is queried through about eight verbs that return **pointers (`path:line`), not bodies, capped at a few hundred tokens**. The **harness** makes the first query when it builds a brief, because agents skip optional tools. Model-built concept edges are deferred.
6. **Model-free checks** exist for all of it: name uniqueness, vocabulary drift, path predictability, map coverage and freshness, leak checks and blast-radius recall against git history (section 6). Nothing was run.
7. Five questions for Jon (section 8).

## 1. Jon's three claims against the evidence
| Claim (his words) | What the evidence says | Strength |
|---|---|---|
| "naming schemas, grouping, and hierarchy is EVERYTHING" | **Names:** strongly supported. Model understanding and search depend on names, and misleading names are worse than anonymous ones (research 02, F1, F2, F9). **Grouping:** cleaner, modular code saves reading, most on multi-module work (input tokens down 10.7%, revisits down 50.8%) and as hop distance grows (F5, F10). Grouping by feature rather than layer is practitioner opinion only (F11). **Hierarchy:** shallow with scent wins, since one routing level with one-line summaries was enough and deeper levels did not help (F6, F7, F8). Organization buys **cost of correct context, not capability**, which is exactly the leading measure [A §11] | Names M; grouping M- to L; hierarchy M- |
| "Only what we don't want most agents to see should be abstracted and separate from the codebase itself" | No study tests placement directly. In its favour: agents find what sits where they already look (F7, F8), every indirection is another lookup [I], and found in-repo material is what brownfield work already starts from [P brownfield]. Against it: an always-loaded file in the repository costs context every turn (F3), so in-repo material must be **delivered by scope, not auto-loaded** | Inference on M evidence |
| "We need something like graphify for agents to use" | Deterministic code maps lower tokens and tool calls for structural questions ("who calls, what depends on, where is") by roughly an order of magnitude, at some quality cost. Grep and reading still win for full-source and exhaustive questions and on small repositories. Adoption by the agent is the weak point (research 01, section 5) | L-M |

## 2. Naming, grouping and hierarchy: a candidate convention set [N]
### 2.1 The rules
| # | Rule | Why (evidence or reason) | Checked how, with no model |
|---|---|---|---|
| N1 | **One vocabulary.** Jon's domain terms (from elicitation) are the names of areas, top-level folders and domain types. One term per concept, and a one-line glossary at the root maps each term to its area | Names are the join key (F1, F9). Vocabulary mismatch is the main cause of lexical misses (g3, earlier round) | Each glossary term appears as an area path. Path segments use no synonyms of glossary terms |
| N2 | **Group by area, meaning what changes together.** An area is a folder named for its meaning (`billing/export/`), not by technical layer (`controllers/`, `services/`). Cross-cutting technical code goes in a small, clearly named shared area | Change locality (F5, F10); opinion (F11) | Folders touched per commit, from git history (OS8) |
| N3 | **Shallow.** At most about three levels below an area root | One routing level is enough (F6) | Depth histogram |
| N4 | **Every folder has an index:** one line per child, saying what it is, not how it works | Per-unit scent (F7, F8). Prose overviews do not help (F3) | OS1, OS2, OS12 |
| N5 | **Predictable sibling paths.** For a unit `X`, its test, notes and decisions sit at paths computable from `X`'s path, such as `X.test.*` and `X.decisions.md` beside it. Where the ecosystem forces a parallel tree (a separate test project, `src/test`), use a mirrored path, so the rule is predictability, not adjacency | A path the harness can compute costs zero lookup tokens [I] | Share of units whose expected sibling exists or is explicitly absent |
| N6 | **The name predicts the content.** A file holds what its name says. No catch-all `utils`, `misc`, `common` or `helpers` except one named shared area | Misleading names do harm (F2) | Count of catch-all names. Files whose exported symbols do not share the file's stem |
| N7 | **Exported names are unique across the repository** and use full domain words. Verbs name actions, nouns name things | Ambiguous names are refused by maps and give noisy grep (research 01, section 5.4) | Homonym count for exported symbols |
| N8 | **The kind is in the suffix:** `.test.`, `.rules.md`, `.decisions.md`, `.clauses.md`, `README.md` | Glob by kind, so search can include or exclude a kind cheaply [I] | Every governing file has a known suffix |
| N9 | **Records have stable ids:** `<area>-<kind>-<nn>`, kept across revisions. Dates appear only when a date identifies the item | Citation by `id@rev` [A §9 P7]. This matches the existing project rule | Id uniqueness, and no id reused after supersession |
| N10 | **Unit size cap.** A file or record that is larger than the read cap is split by meaning | Unit size drives peak context (R-E demo [M]) | OS4 |
| N11 | **Derived aids are labelled and live in one ignored place.** The map, caches and generated summaries carry their basis (a commit hash) | Stale scent is a silent error (OS10) | Basis hash against HEAD |
| N12 | **A rename is a change like any other:** made by a tool, merged through the queue, recorded old to new for one window so links and maps resolve | Renames break every name-keyed tool [I] | Dangling references after a merge |

**Ownership of the rules [I, under A §11]:** N1's vocabulary is drawn from Jon's domain words, so the area names are his to approve (question N-3). N2 to N12 are engineering conventions, owned by agents [A §5], enforced by lint where they can be [A §4].

### 2.2 Applied to the harness's own files
The same rules apply to TurboGoost's own code and output, which Jon's semantic-architecture principle covers [A §3]: one folder per piece named for its responsibility, an index per folder, kind suffixes and stable ids. This project folder already follows N3, N4, N8 (partly) and N9. R-E's measurements found one core file in five over 8k tokens, which breaks N10.

### 2.3 Example (illustrative only, using the .NET and Angular example from principles §4)
```
repo/
  README.md                     root index: one line per area
  GLOSSARY.md                   Jon's terms, one line each, term -> area
  intent/                       Intent Contract: protected path, readable by every agent
    contract.md                 project-wide clauses
    billing.clauses.md          clauses for the billing area, with the examples Jon confirmed
  billing/                      area named in Jon's words
    README.md                   what the area is, its owner, one line per child
    billing.rules.md            governing records scoped to billing/** (each has an owner and strength)
    export/
      README.md
      InvoiceExport.cs
      InvoiceExport.decisions.md   plan-owned decisions about this unit (append, supersede)
      invoice-export.component.ts
  billing.tests/                mirrored tree where the ecosystem requires one (N5)
    export/InvoiceExport.tests.cs
  shared/                       the one named home for cross-cutting technical code
  backstock/                    kept, excluded from the default index and search
outside the repository (section 3): executable acceptance suite and hidden cases, gate, canaries, gold labels, event log, run state
```

## 3. Placement: in or beside the code, unless agents should not see it [N]
### 3.1 The rule
Default: **a record lives in the repository, as close as possible to the code it is about**, so that its folder is its scope [A §9 P10: folder as scope predicate and home, never an authority]. Authority comes from **who may change it**, which the repository host enforces with protected paths, code owners and the test-gated queue [A §9 P8, §10, D-75]. Authority does not come from hiding. Readable is not writable.
A record leaves the repository only for one of two reasons, both covered by "what we don't want most agents to see":
- **(a) Secrecy from builders:** knowing it would let a builder game its checks [A D-86; threat model's top threat].
- **(b) No agent should read it:** operational harness data that is noise to every agent and churns constantly.

"Most agents" matters: the acceptance author and the verifier do see the hidden store. Builders do not.

### 3.2 Where each thing lives
| Item | Where | Visible to | Who may change it, and how |
|---|---|---|---|
| Intent Contract clauses and confirmed examples | `intent/`, in the repository | All agents (builders see clause and examples [A D-86]) | Jon, through propose-amendment. Protected path on the host [A P8] |
| Rules and policies for an area or the project | `<area>/<area>.rules.md`, or the root for project rules | All agents, delivered by scope | The owner of each record. Protected path where Jon owns it |
| Engineering Plan: architecture, decisions, area notes | Folder `README.md` and `*.decisions.md` beside the code | All agents | Agents, through the queue with independent approval [A P2] |
| Task-carried proposals and discoveries | On the task branch, beside the code | That task. Others only after merge | The proposing agent. Promotion **is** the merge [A §10] |
| Back-stock (research, superseded material) | `backstock/` in the repository, or git history | On request only, labelled [A P8] | Through the queue |
| Harness-level and organization rules | The harness's own repository, under the same conventions | Delivered by scope | Harness or organization owner [A P6] |
| **Executable acceptance suite and hidden cases** | **Hidden store, outside the product repository** | Acceptance author and verifier only | Jon owns it as part of the protected set [A D-86, P8] |
| **Gate script and its configuration** | **Hidden store** | The gate only | Owned under D-99 ("simple and fast") |
| **Canaries and gold labels** | **Hidden store** | The harness log, Jon and his delegate [A P8] | Jon |
| **Event log, run state, leases, caches** | **Outside the working tree** | Harness code only | Harness code only |
| Credentials | Never in the repository or the agent's environment | No agent | Jon |

### 3.3 What this changes in the current design
- **Record store (C1):** of the seven logical stores, S1 (intent), S2 (rules and decisions), S3 (plan), S4 (task-carried, on branches) and S7 (back-stock) become **views over the repository**. S5 (run state) and S6 (event log) sit outside it, and there is one new **hidden store H**. The physical-store question D3 is then largely answered as "the repository, plus one hidden store" [N]. The agreement to separate logical stores before physical ones [A §6] is kept.
- **Record envelope (R-A, proposed):** several fields come from git or location instead of being authored:
  - `rev` becomes the blob or commit identity, and `seq` becomes order on main.
  - `scope.at` **defaults to the home folder**. It is written out only for cross-cutting scope (fact selectors, paths in several areas).
  - `kind` can be read from the suffix.
  - `status` is largely derivable: accepted means on main, proposed means only on a branch, superseded means replaced on main with history in git, rejected means never merged. Only `candidate` still needs a field or a branch convention.

  `owner`, `strength`, `slot`, `checks`, `basis` and `statement` stay. `origin` must still be stamped by plain code the agent cannot write (for example the queue at merge), never by the agent [P R-A, A P7].

  R-A wanted scope written out so that moving a file could not silently change what it binds. Under this rule, a move is a diff the gate sees, and a move of a governing file is classified like an edit to it [N].
- **Area records (walkthrough rank 2, proposed):** an area **is** its folder by default. Separate area records remain only for areas that are not a folder (personal data, customer-visible behaviour, spend). That is a large cut in records [I].
- **Scope resolver (C2, shared resolver in R-C):** the mandatory set for a task becomes the governing files on the path from each touched path up to the root, plus the cross-cutting records whose selectors match. That is a deterministic ancestry walk, the same pattern as nested instruction files and `.editorconfig` [I]. Mandatory rules are still delivered deterministically by scope, never found by search [A §6].
- **Brownfield (proposed):** existing READMEs, ADRs and instruction files are already in place. Adoption means annotating them in place as candidate records (found material is still evidence until accepted [P]), not copying them into a store.

### 3.4 What it saves
- **Mechanism [I]:** no record database or service, no synchronization between a store and the code, and no second versioning system (git is the history, and supersede-not-edit falls out of it). The promotion transport is the agreed merge queue. Backups and branching come free, as does one review surface (the pull request) for code and records together. Under "your machine, hooks only", the authoritative copy is the host's protected branch, which is what the hooks-only proposal already recommends.
- **Context [I, est]:**
  - One retrieval surface: agents find rules and decisions with the same file tools and the same code map they already use, with no second query language or tool schemas in the floor.
  - Fewer indirections: area resolves to folder, with no area-record lookup.
  - Brief lines can be pointers (`billing/billing.rules.md#billing-rule-03`) next to their one-line projection.

  These savings are small per request. Their real value is that they remove whole lookup steps.

### 3.5 Risks and how each is held
| Risk | Hold |
|---|---|
| Governance files add search noise or get read wholesale | Kind suffixes (N8) let search and the map exclude them by default. Records are one-line statements. Delivery is the scope projection, never auto-loading (F3) |
| A builder edits a rule or clause locally | It has no effect: only the host copy counts, protected paths need their owner, and the gate classifies diffs to governing files as reserved where Jon owns them [A P1, P8] |
| A hidden item leaks through the map or a summary | The map is built only from the builder-visible tree, and a leak check is a model-free set difference (section 6, NC8) |
| Rules that span several repositories | Kept in the harness's or organization's repository and delivered by scope. The project repository holds only project rules |
| Ecosystem layouts fight N2 or N5 | Predictability beats adjacency (N5), and a mirrored tree is fine |

## 4. A graphify-like capability for TurboGoost: the code map [N]
### 4.1 What it indexes (layered, cheapest first)
| Layer | Holds | Built by | Tier [A P8] |
|---|---|---|---|
| M0 Paths and scent | Path tree, the one-line index entry per folder and file, glossary term to area | Plain code from the files the conventions require | Default |
| M1 Symbols | Definitions with `path:line`, kind, signature, exported or not; file outlines | Parser, no model | Default |
| M2 Structural edges | contains, imports, calls, inherits or implements, tests (a test exercises a unit). Each is tagged extracted or inferred, with source location | Parser and resolver, no model | Extracted: default. Inferred: on-demand only [A P8] |
| M3 Governance edges | governs (record to path scope), verifies (check to clause, with the hidden target shown only as "has a hidden check"), owned-by, supersedes, basis, area membership | Plain code from record fields and location | Default. These are authored and reviewed links |
| M4 History edges (optional) | Co-change coupling from git | Plain code | On-demand |
| M5 Model-built edges (deferred) | Concepts from prose, `semantically similar` links | A model | On-demand. Deferred until a measured miss justifies it |

### 4.2 How it stays current cheaply
- **Main map:** rebuilt by the integration queue after each merge. It is plain code with one writer, the same identity that writes main. Unchanged files are skipped by content hash, so only touched files are re-parsed. Parsing takes milliseconds to seconds per file [E-M: codebase-memory reports about 1.2 s incremental].
- **Branch overlay:** the main map plus the files the task has changed, re-parsed at query time, since dirty files are few.
- **Freshness is visible:** every answer carries the commit it reflects and flags any file whose hash differs. The agent then reads the file. A stale map never blocks work, and it is never authority [A §6: retrieved material is evidence].
- **No model in the default build,** so building costs no tokens. Scent comes from authored index lines (N4), not from model-written summaries, given F3. Whether per-file summaries written by a model and checked against a basis hash should be added stays an open option (F7).

### 4.3 How it is queried without being loaded
About eight verbs. Each returns **pointers and one-line facts, never file bodies**, capped by default (about 20 lines, or a few hundred tokens [est]) with a cursor for more:
- `where <name>`: definitions.
- `uses <name|path>`: callers and importers, at depth 1 by default.
- `outline <path>`.
- `path <a> <b>`: how two things connect, with the weakest link's tag.
- `affected <path|symbol>`: reverse closure: dependants, the tests that exercise them, the rules that govern them and the clauses they serve. This is the blast radius.
- `area <term>`: glossary term to area to paths.
- `rules <path>`: a view of the scope resolver's result. Delivery itself stays in C2.
- `find <words>`: lexical search over names and scent only.

Rules for every verb:
- Ambiguous names are **refused, with the candidates listed**.
- An empty result is an explicit "none", so an agent can abstain (the null-query problem in the earlier round).
- Output lines look like `def InvoiceExport.Run billing/export/InvoiceExport.cs:42 [extracted]`.

### 4.4 Who calls it
- **The harness, first.** When C2 builds a brief, it runs `affected` and `uses` on the declared working set and adds the results as **pointers** (paths and lines, not content) under a small cap. That answers the adoption problem without hooks that deny reads [E-L 42% adoption; I].
- **Investigator contexts** use it for lookups, in throwaway contexts [A §3, P].
- **Builders** may call it. Hooks may nudge, never deny, under hooks-only [A §13].
- **The merge queue and overlap watch** use neighbourhood overlap between working sets to predict conflicts. This is the agreed "harness watches for overlap" [A §10], and graphify's `prs --conflicts` is a precedent.

### 4.5 One map per visibility class
Builders' map: the repository as builders may see it. Hidden-store contents are never indexed into it. A clause with a hidden check shows only "has hidden check". The verifier's or acceptance author's map may add the hidden store. This follows from D-86 [A] and is checked by NC8 in section 6.

### 4.6 Relation to H12 and Jon's "how near" measure
This map is H12's code arm, built deterministically. That removes the model-built graph cost the earlier research warned about. Hop distance in M2 and M3 is a ready candidate for the "how near definitions are" measure Jon tied to graph databases. It is **not confirmed as his meaning** (Q16 stays open). No graph database is needed by this design: the map can be a derived file or an embedded index, rebuildable from any commit [A §6; I].

### 4.7 Build or adopt (described, not selected)
| Option | Fit | Gaps |
|---|---|---|
| graphify (CLI and MCP) | M0 to M2, `affected`, path and budgets, an omp plugin, edge confidence tags | No governance edges. Model pass optional. Weak independent evidence. A hosted product upsell |
| codebase-memory-mcp | M1 and M2 in one embedded file, fast incremental updates, 14 tools | Single study. No governance layer |
| A language-server bridge (Serena-like) | Compiler-grade `where` and `uses`, no persisted graph | No graph-wide queries or history. Needs servers per language |
| Aider-style repo map | A ranked summary under a token budget | A ranking, not a query surface |
| A thin indexer of our own over a parser | Exactly M0 to M4 with governance edges, one writer | Build and maintenance cost |
Any of them would sit behind the same verbs, so the choice can wait until implementation, in line with "do not couple to omp".

## 5. Recommendation [P]
1. Adopt N1 to N12 as the working convention set for TurboGoost's own files and for repositories it works on. Apply them per area on first touch, never as a bulk restructure (question N-4).
2. Adopt the placement rule in section 3: everything in or beside the code except the hidden store and operational data. Fold its consequences into C1, R-A and the area records (section 7).
3. Specify the code map as layers M0 to M3 behind the verbs in 4.3, harness-first, one map per visibility class. Defer M4 until overlap data asks for it, and M5 until measured multi-hop misses justify it, keeping the triggers already proposed in R-E.
4. Keep the product choice open (4.7). If omp stays the base, graphify's existing omp plugin lowers integration cost, which is worth noting and not a reason to choose it.

**Simplicity check against "Simple and fast is best" [A §13]:**
- Section 3 removes a store and a sync path.
- The map adds one derived index built by code the queue already runs.
- The conventions are lint rules.
- Nothing here adds a model call to the default path.

## 6. What can be checked without running any model (not run; for when Jon allows it)
| # | Check | Input | Pass looks like |
|---|---|---|---|
| NC1 | Name uniqueness: homonyms among exported symbols | Parser output | Close to zero, with every homonym listed |
| NC2 | Vocabulary drift: path and type names against glossary terms and their synonyms | Glossary and path tree | Every term maps to one area, with no synonym folders |
| NC3 | Path predictability: units with their expected test, notes or decisions sibling (N5) | Path tree | High share, and explicit absences listed |
| NC4 | Change locality: folders and areas touched per commit, and hop spread (OS8) | Git history and the map | Lower after adoption than before, per area |
| NC5 | Map coverage: files parsed, unresolved references, inferred-edge share | Map build | Coverage near 100%, with blind spots (macros, reflection, DI) listed |
| NC6 | Map freshness and cost: files whose hash differs from the map; incremental rebuild time per merge | Map and HEAD | Zero stale files at merge, with rebuild time well under queue time |
| NC7 | Query output caps: size distribution of canned queries | Map | Every answer under the cap |
| NC8 | Leak check: hidden-store paths and content against the builders' map and index lines | Both stores | Empty set difference |
| NC9 | Blast-radius recall: does `affected` on each past commit's touched files cover the files changed in that commit and its follow-up fixes? | Git history | High recall, with misses explained by dynamic structure |
| NC10 | Scope from location: the resolver's mandatory set by folder ancestry against hand-written scope | Records | Agreement, with disagreements listed |
| NC11 | Static organization measures OS1 to OS12 from R-E | Store | As specified there |

Whether names and maps actually lower an agent's tokens-to-locate needs model runs (R-E Block 1). That stays parked under D-18.

## 7. What should change in documents maintained elsewhere (not edited here)
- **Principles file (only if Jon approves):** record his three statements verbatim as a new section. Add the placement rule and the convention ownership split if he answers N-2 and N-3.
- **Architecture plan:**
  - Part 3, item 10 (organization of knowledge): point to this file for the conventions, the placement and the code map.
  - Item 5 (records): records live as repository files, with the hidden store as the exception.
  - Item 4 (delivery): scope by folder ancestry.
  - Item 7 (parallel work): overlap prediction from map neighbourhoods.
- **Architecture components:**
  - C1's stores table gains a placement column (in repository, outside, hidden) and the hidden store H.
  - C2 gains the code map (or a "repository index" piece next to the shared scope resolver from R-C), with one map per visibility class.
  - The interfaces table gains "C2 to C5: pointers from the map".
- **Minimum record schema (R-A):**
  - `scope.at` defaults to the home folder.
  - `kind` comes from the suffix.
  - `rev` and `seq` come from git.
  - `status` is derived from git placement except `candidate`.
  - A move of a governing file is classified as an edit to it.
- **Walkthrough findings, rank 2 (area records):** area equals folder by default, and area records exist only for cross-cutting areas.
- **Brownfield (R-I):** S3 names areas from the glossary (N1). Adoption annotates found files in place.
- **Hooks-only and threat model:** add NC8, the leak check, and "map built per visibility class".
- **Hypotheses:** under H12, name the deterministic code map with hop distance as the first arm. Add a new hypothesis (next free number after R-E's H13): conventions N1 to N12 lower tokens-to-locate at equal locate success against the same code with its original layout. It is testable statically by NC1 to NC4 and OS3 and OS6, and by agents in R-E Block 1.
- **Semantic-organization proposal (R-E):** add NC1 to NC3 and NC9 to the static measures.
- **Open questions:** D3 (physical store) gains this proposal as a candidate answer. Q16 gains hop distance in the map as a candidate.
- **Completion tracker:** a new round entry for this proposal, plus the five questions below.

## 8. Questions for Jon (each his to decide), with recommended answers
| # | Question | Recommended answer |
|---|---|---|
| N-1 | Is "graphify" the Graphify-Labs tool (the `/graphify` skill, `graphifyy` on PyPI)? | Yes. If you meant another tool, name it and I will redo section 4.7 |
| N-2 | Should everything except what builders must not see (hidden tests and cases, the gate, canaries, gold labels) and the harness's own logs and run state live in the repository beside the code, including the Intent Contract and rules, readable by every agent and changeable only through protected paths? | Yes |
| N-3 | Should the top-level area names and glossary terms be yours to approve once per area during elicitation, with every name below them owned by agents? | Yes. Your words become folder and type names, so they should be your words |
| N-4 | On existing repositories, should the convention set be applied per area on first touch, never as a bulk restructure, unless you ask for one? | Yes. It follows the ratchet already proposed for brownfield |
| N-5 | Does "something like graphify" need to cover prose, PDFs and images through a model now, or is code plus TurboGoost's own records enough until a measured miss says otherwise? | Code plus records now. Model-built concept edges deferred |
