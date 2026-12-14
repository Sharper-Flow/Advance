# Replacement lines for the project settings (proposal for Jon to edit)

Only Jon can change the project settings. The live text (mirrored in `project-instructions-draft.md`) says "Jon has cleared the validation experiments to run, including on his repos" and omits his later answers. Proposed replacement, one sentence per answered item. Each sentence is recorded in `agreements/principles-and-decisions.md` (section given); nothing here adds an agreement.

- No experiments, pilots or measurements run until Jon says otherwise (§13 D-18, "No pilot yet"); this replaces the earlier clearance. Jon, 2026-12-14: "i do not think we have anything to pilot! we are designing, not yet building. no rush".
- Semantic organization is the second principle (§13 D-01); Jon: naming, grouping and hierarchy are "EVERYTHING", and only what most agents should not see is kept apart from the codebase (§13).
- Builders see the clause and Jon-confirmed examples, never the tests (§13 D-86).
- Agents run on Jon's machine behind hooks only (§13 D-14); only Jon starts work (§13 D-72); the host enforces branch protection (§13 D-75).
- The gate and hidden tests run "as ci on the machine (pre local merge) , scripted" (§13 D-97).
- "Simple and fast is best" (§13 D-99).
- Concord is "not a good enough base" (§1); code as orchestration "needs to be dynamic af" (§1); omp.sh remains a working assumption only.
- Proposals stay proposals until Jon approves them; decisions-for-jon.md lists what waits on him.

Also remove "Do not invent the user's second major principle; it is incomplete": D-01 closed it (§13). Its first principle is recorded only as the card's wording; D-114 asks what he meant.
