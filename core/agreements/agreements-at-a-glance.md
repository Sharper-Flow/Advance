# Agreements at a glance (derived index; the principles file wins)

**What this is:** a one-page, derived pointer list so a newcomer or agent can load the agreements by section instead of reading all of [principles-and-decisions.md](principles-and-decisions.md) (about 8k tokens). It adds no agreement. If this page and the principles file differ, the principles file is right and this page is stale. Read the cited section when a task touches it.

| Agreed (short) | Where |
|---|---|
| Purpose: a next-generation agentic software-engineering harness; the agent works on the problem, the harness manages what it needs to know | §1, §7 |
| Three decision domains (human judgment, agent judgment, established constraints); authority, durability, enforcement, scope, change control are independent dimensions | §2, §4 |
| Intent Contract (user-governed) versus Engineering Plan (agent-governed) | §5 |
| Agent-native information architecture; semantic organization means by meaning and by a durability tier | §6, §10 |
| Just-in-time ephemeral context; fresh contexts, no selective erasure | §7 |
| Incremental architect-then-implement loops; cheap lookups, early; findings not code | §3, §9 P5 |
| Fourteen solution concerns must be covered | §8 |
| Approvals P1 to P10: closed reserved list, agent approval conditions, park don't guess, waive/stop asymmetry, policy as record, rule strength, promotion stages, folder as scope with role ceilings | §9 |
| Sixteen-piece design as working skeleton; parallel agents merge through a serialized test-gated queue; Concord and its research as sources of elements, not practices; experiments may use Jon's repositories | §10, §12 |
| Minimum context load is the leading measure of success; context load means the size of what a model sees at once | §11 |
| omp.sh is the working assumption, not a commitment | §11 |
| Jon on Pi, 2026-12-12, verbatim: "keep in mind that omp.sh is based on pi so we can use pi extensions/plugins and make our own". Statement only; a route, not a selection | §11 |
| Who decides depends on who owns the domain | §11 |
| Extensive up-front elicitation of user-owned domains is part of the goal; asked one at a time, batched for the agent (grill-me); no limit on early questions | §11, §12 |
| Vector analysis for finding gaps is a strong inclination, not a decision; ship in pieces that work together | §12 |
| Principle order: #1 free agent experimentation, #2 semantic organization (Jon's card selection; Q19 closed; on 2026-12-14 Jon said #1's meaning is "already established": section 3, agents experiment within constraints and escalate material changes, with P5) | §13 |
| Agents run directly on Jon's dev machine behind harness hooks ("your machine, hooks only"); no container or VM per run; the repository host and CI are the trusted layer | §13 |
| Only Jon starts work on these repositories; nobody else can open issues or pull requests that trigger it | §13 |
| No pilot yet: the design stays theoretical and no experiments run until Jon says otherwise (supersedes the earlier clearance to run experiments) | §13 |
| The repository host enforces branch protection on Jon's private repositories, so it can be the trusted layer | §13 |
| The hidden acceptance tests and the merge gate run as a scripted CI step on Jon's own machine before a local merge (his own words); the host is at most a backstop | §13 |
| Design preference in Jon's words: "Simple and fast is best"; protection of the local gate and its tests uses simple, fast on-machine means with little abstraction, the mechanism being an agent-owned engineering choice that keeps the builder-sees-no-tests guarantee true | §13 |
| A builder sees the clause and the examples Jon confirmed, never the tests; tests live in a protected store with a hidden case per critical clause | §13 |
| Agents may question rules with evidence but must not silently override them | §4, §9 |
| Jon, verbatim: "Naming schemas, grouping, and hierarchy is EVERYTHING. Only what we don’t want most agents to see should be abstracted and separate from the codebase itself. We need something like graphify for agents to use" (naming, grouping and hierarchy are critical; only what most agents should not see is kept separate from the codebase; a graphify-like navigation tool for agents). Design consequences are proposals only | §13 |
| Jon on Concord, 2026-12-12, verbatim: "I just dont think concord is a good enough base, it seems too often to make things rigidly workflow-done". Statement only; Concord stays a source of elements, not the base; no element dropped | §1, §13 |
| Jon on code as orchestration, 2026-12-12, verbatim: "code as orchestration, and it needs to be dynamic af". Statement only; restates the agreed direction and adds that orchestration must be dynamic; options are a proposal (dynamic-code-orchestration-2026-12-12) | §1 |
| Jon's idea, 2026-12-12, verbatim: "https://github.com/charmbracelet/turtle we could use something like this for cross platform". A candidate only, not a selection; D-115 was later answered "Assume linux and no" (2026-12-14, row below) | §13 |
| Jon on the Pi audit questions, 2026-12-12 (cmsg_01NLY134FkEfRrBkaroxA9bg2oqqbUgtFF9Qauhbi6Ztv2): telemetry off "where we can and it’s not needed"; outside providers such as Voyage AI embeddings are fine ("pretty open"); prompt ownership "Idk yet", keep the size "small as possible"; "Yes!" to lean smallest-complete-change as "Simple and fast is best", strength "Advisory" (2026-12-13, cmsg_01NLY134FkEfRrBkaroxA9bgGvHB5Bag4BwUQnUyzdAXB2); orchestration ideas: "extend Eval if possible otherwise add or create pi package"; UI usually in a separate repository | §13 |
| Jon, 2026-12-14 (cmsg_01NLY134FkEfRrBkaroxA9bg5Si3hRpBD5ZKRgRtzsVt4z): "No pilot yet" stands, plus "Challenge your assumptions and preferences"; principle #1's meaning is "already established" (section 3 experiment-within-constraints wording and P5); models: "several, and it shouldnt matter"; OS: "Assume linux and no" (not cross-platform); hand edits while agents work: "not usually but it shouldnt matter"; only for Jon: "for now, but it shouldnt matter"; dynamic: "Investigate what is most beneficial" | §13 |
| Jon on piloting, 2026-12-14, verbatim: "i do not think we have anything to pilot! we are designing, not yet building. no rush". Restates D-18; D-120 (pilot trigger) stays open | §13 |
| Working proposals approved 2026-12-14 (card cmsg_01NLY134FkEfRrBkaroxA9bgUsMoCbi9sxtk5ypemoQFFv): TurboGoost is the only writer of a short system prompt (D-129); search by meaning behind the lookup verb when the repository is large or a locate fails (D-106); investigator contexts only for big reads or untrusted text (D-08 refinement); dynamic scope DY-C (D-110); CAFE(S)'s five properties define "correct" context. Provisional, open to revision by evidence | §13 |
| Working proposals approved 2026-12-14 (card cmsg_01NLY134FkEfRrBkaroxA9bg3DmpPrvZRNzvhLngwjuDxk): fence and route frame orchestration, D14 revised (D-111); single agent loop by default (D-113); maturity ladder dropped from the kept Concord list (D-112); code map covers code plus records only for now (D-105); critical questions: Jon answers first, then sees the recommendation (D-56); Intent Contract and rules beside the code, only the hidden set apart (D-102) | §13 |
| Working proposals approved 2026-12-14 ("Approve all", cmsg_01NLY134FkEfRrBkaroxA9bgBhSEsoLpVTuVxoBhLNgUSV): models only draft or flag in authority paths, checks before model calls (D-45, D-19); exact code resolution per task kind (D-107); outside tools pinned behind our verbs (D-108); self-evolution only via building evidence (D-95); D-96 deferrals; pilot trigger = start of building, no Concord comparison (D-120, D-121); plan Part 4 defines complete (D-123); card-style questions first (D-122); needs inventory is the checklist (D-128) | §13 |
