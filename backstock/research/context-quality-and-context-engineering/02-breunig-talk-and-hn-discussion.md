# 02. "The State of Context Engineering" (Breunig, 2026) and its Hacker News discussion

**Status: external evidence [E] and opinion [O], with my inferences marked [I].** Nothing here is agreed. Sent by Jon on 2026-12-13 (message cmsg_01NLY134FkEfRrBkaroxA9bg4BKn1g7AJA3L4xoN4Xqv9d).

## Sources and read depth
- **Hacker News item 50235780**, "The State of Context Engineering", 275 points, 67 comments. https://news.ycombinator.com/item?id=50235780. All comments read in full, 2026-12-13, through the built-in browser.
- **Linked article:** Drew Breunig, "The State of Context Engineering: The Job is Knowing When to Be Deterministic & When to Be Probabilistic", 24 October 2026, https://www.dbreunig.com/2026/10/24/the-state-of-context-engineering.html. Slides plus a lightly edited transcript of his AGNTCon talk "Context Fails & Fixes". **Full transcript read**, 2026-12-13, through the built-in browser. Slides were not viewed as images, so figures in them are known only as he describes them. Licensed CC BY-NC 4.0.
- **Not read:** the papers he cites (below). Their figures are as he reports them; arXiv ids are as given in the summaries and not checked.

## What the talk claims
1. **Long context was not a cure (2024 to 2025).** Larger windows let more errors in. His four failure modes from June 2025: **poisoning** (a bad fact or hallucination enters context and the model cannot get past it), **distraction** (long context pulls the model toward the context and away from its base knowledge), **confusion** (irrelevant material skews answers, including guesses about who the user is) and **clash** (tools, skills and information in the harness conflict).
2. **Evidence he cites for these:**
   - Gemini 2.5 technical report: playing Pokémon, the agent fixated for hours on a task item from a later version of the game once it entered its to-do list; past about 100K tokens the agent tended to repeat actions from its history instead of planning anew.
   - "Do as I Say, Not as I Do" (Camassa and Shiller): contradictory examples sitting in chat history steadily erode instruction following across 13 models as they grow from 1 to 50; small models fall below half after a few, a frontier model holds longer but is not immune. His gloss: every rejected attempt in a long back-and-forth is a bad example seeded in the context.
3. **The toolbox has stayed six tactics,** now moved into harnesses: augmentation (retrieval, skills), **tool loadout** (choose which tools and skills to expose; an enterprise team's agents degraded because 600 skills loaded for every engineer at startup), **quarantine** (subagents with blank history in the same environment), **pruning**, **offloading** (to files or a database) and **summarization** (compaction). His DSPy demo adds loadout, quarantine, pruning and compaction to a dozen-line agent loop in about 16 lines; a small fast decision model filters before compaction.
4. **The job stays the same as names change:** prompt engineering (2023), context engineering (2025), harness engineering (2026). In each, the work is **moving context assembly from probabilistic model calls into deterministic code.**
5. **2026: models trained to drive harnesses create two new failures.**
   - **Fighting the weights:** models overfit to the tools and environments they were trained in. Smaller models botch an unfamiliar tool's first call. Claude Code's system prompt repeats its parallel-tool-call instruction many times because training was largely serial. Repetition and capitals in a prompt are a sign you are working against the training.
   - **Context inertia:** long-running agents fixate on a hypothesis or subtask. Cited fixes are all the same move, **clear the context and keep the environment**: Anthropic's Memento harness (a short note every 90 minutes, then a cleared context with the workspace intact); Microsoft Research "Fork-and-Flush" (agents make ever smaller changes to one idea; scores plateau); "Scaling Discovery Requires Forgetting" (UC Berkeley; on one optimization task a 4-agent team with forgetting beat 4 parallel agents and a single agent).
6. **Practice:** reset the context when an agent misbehaves; around 200K tokens is his warning point.
7. **Prediction for 2027: strategic forgetting.** After six months with a personal agent, its self-written skills accumulated odd fixes and conflicting memories; solutions can get worse over time. Nobody has solved deciding what to forget.
8. **Closing:** output is a product of weights and context; improving context is the cheap, fast lever; the design job is choosing what goes into code and what the model drives.

**Grade [I]:** a practitioner's synthesis. The framing is strong and widely echoed; the specific numbers are second-hand from preprints and technical reports (L to M until read). His 200K threshold is personal and disputed in the comments.

## The Hacker News discussion (opinion unless it cites something)
| Thread | Point | Status |
|---|---|---|
| BenoitEssiambre and replies | Organization, not only length, matters: related information placed close together (dependency-length minimization, from psycholinguistics) helps; put a skill's key instructions near its end, since thinking follows it; restate early instructions after long thinking; the start of the context gets a small boost (U-shaped). Someone notes the two tips pull in opposite directions; the answer leans on the serial-position effect | [O]; the author says the U-shape came from asking a model. Project note: our round-2 read found a Claude Code study with **no** position effect (full-picture §2), so placement inside a brief is unsettled |
| infogulch | Tree of one-line summaries over chat history, more detail for recent turns, plus a zoom tool; an implementation on the Pi harness is linked (jonaslsaa/pi-optchat) | [O] plus a pointer; not inspected. Relevant because omp is Pi-based |
| losvedir, zby, WarmWash, podocarp | Is the Pokémon case "context poisoning" if the error came from the weights? Rough agreement: a low-frequency error that enters context poisons later turns and a reset fixes it; a high-frequency one in the weights recurs after a reset and needs an active counter | [O], useful distinction [I] |
| ethanj8011, nfw2, gnatolf | Newer models degrade much later (700K+); a code index beats grep for finding things; what the index contains matters | [O], model-dependent |
| mlmonkey, joshheitzman, jwpapi, throw-qqqqq, bluerooibos | Several report quality falling as context grows; auto-compaction thresholds of 200K to 400K; "minimum context needed" | [O], anecdotal; consistent with cited literature |
| kadoban, plasticchris, kqr, ptkachykby | A model starts suggesting a wrap-up near the end of its window, probably trained in; manual handoff files; Pi settings for earlier compaction and instructions to compaction; a vendor plugs a fact-provenance memory | [O]; the Pi setting is unverified; the plug is promotion |
| agentdev001, winwang, CBLT, orbital-decay | **Pruning a middle turn invalidates the prompt cache for everything after it**, so pruning can cost more than it saves; a decision model that reads the context to prune it pays to load that context too; provider-hosted compaction suits closed models that hide reasoning | Mechanism is correct for prefix caching [I, H]; the economics are [O] |
| viccis | A five-minute cache lifetime makes some sessions about ten times more expensive when caches go cold; a lightweight ticket system for planning, acceptance criteria and agent memory | [O] |
| DenisM, hd168 | Checkpoint into artifacts (code, a retroactive design, an execution plan), resume in a fresh context, and have a fresh agent on a different model validate; design and plan become **outputs** of coding, not inputs | [O]; bears on verifier independence (H09) |
| lurker137 | Next step: models editing their own context like a file, trained for it, with a suffix cache (cites arXiv 2609.37725) | [O] plus a citation, not read |
| lhk931122, bertmuir | Vendor harnesses now conflict with custom setups, so a bare setup did better; reply: turnkey tools lack institution-specific memory and portability | [O] |
| cadamsdotcom, jphorism, nottanjune | Strategic forgetting is a feature; append-only plus gardening (Zettelkasten); old facts get contradicted, not deleted, and the model picks the nearer one | [O] |
| antleys | The deterministic-or-probabilistic line also decides "do the task" versus "build something that does the task" | [O] |
| rwoerz, triyambakam, sdevonoes and others | Terminology is reinvented (offloading is swapping); scepticism about whether this is engineering | [O] |

Implications for the design are in [03-implications-for-turbogoost.md](03-implications-for-turbogoost.md).
