# 01. CAFE(S): Your Agent Is Only As Good As Its Context (ACM Queue, 2026)

**Status: external evidence [E], with my inferences marked [I].** Nothing here is agreed. Jon called this source "very important" (2026-12-13, message cmsg_01NLY134FkEfRrBkaroxA9bg4BKn1g7AJA3L4xoN4Xqv9d).

## Source
- Houck, B. (DX), Kanat-Alexander, M. (Capital One), Kalliamvakou, E. (GitHub), Storey, M.-A. (University of Victoria), Forsgren, N. (Google). "CAFE(S): Your Agent Is Only As Good As Its Context. Five durable properties for evaluating context quality." *ACM Queue* 24(5), published 24 September 2026. DOI 10.1145/3847288. https://queue.acm.org/doi/10.1145/3847288. Licensed CC BY 4.0. 32 references.
- **Read depth: full text, read 2026-12-13** through the built-in browser (the page sits behind a bot check that blocked plain fetches; the browser passed it without any action from me). All three tables and the reference list were read. Not read: the PDF layout. Of the 32 cited works, one was opened (the Meta engineering post, reference 12, see the end of this file); the rest are reported as the authors cite them.
- Also published by DX as a gated whitepaper; secondary summaries exist (DX blog, Waydev, a Substack post). One secondary summary says the paper catalogues 13 smells, another says 18. The article itself has **18** rows in table 2. Use the article, not the summaries.

## What kind of paper it is
A **definition and position paper**, not an empirical study. The authors say plainly that CAFE(S) is a definition of good context and **not a measurement system**, and that measurement is future work. No new data is reported. The evidence is cited cases, incidents and prior literature. Authors are well known for productivity frameworks (SPACE, DORA, DevEx, DX Core 4), and it sits beside those.

**Evidence grade [I]:** high confidence that the taxonomy is a sound, well-considered vocabulary; the quantitative claims inside it are second-hand (vendor case studies) and should be graded on their own sources, mostly low to medium.

## What it claims
1. **The chain Intent → Context → Harness → Model.** Each layer has its own discipline: product and requirements work for intent, harness engineering for orchestration, ML for models. The least-studied layer is the **translation from intent into context**. CAFE(S) addresses only that layer. It is neither a model evaluation nor a harness design method.
2. **Context** is everything available to the agent during a task (instructions, task, code and docs, retrieved knowledge, tool output, memory). **Context engineering** is the practice of assembling it; it does not say whether the result is good. CAFE(S) supplies criteria for judging the *assembled* context, whatever built it.
3. **Prerequisites come first and are outside scope:** the information must exist (be written down at all), be accessible (wired to the agent), and be findable (retrievable within budget). The authors call "existing at all" the hardest, since much knowledge was never written down. They say most teams should start there, not with a rubric.
4. **Five properties.** The first four ask whether context lets the agent do good work; the fifth asks whether the agent should have it at all.
   | Property | Question | Characteristic failure |
   |---|---|---|
   | **Clarity** | Can the agent read the request as intended? | Several plausible readings; the agent picks one silently. Ambiguity matters only where the task turns on it. Invisible to the author |
   | **Actionability** | Can the agent proceed, and know when it is done? | No objective, constraints, or definition of done: never starts, never stops, or stops in the wrong place (the last is the most expensive, because it looks like progress) |
   | **Fidelity** | Can the agent trust that the context is true? | Stale, contradictory, unsupported or unreliable content; **gaps** too, because a gap becomes a guess that then reads as fact. Fidelity needs a mechanism to *stay* true: source of truth, freshness checks, attribution, review |
   | **Efficiency** | Can the agent focus on what matters? | Irrelevant material competes for attention and costs tokens. **Not brevity:** the goal is the highest signal-to-noise ratio, not the smallest context |
   | **(S)ecurity** | Should the agent have this at all? | Untrusted content (an attacker's text arriving through a legitimate channel) and overshared content (secrets, personal or regulated data the task does not need) |
5. **Why five.** A property gets its own pillar only if it is not derivable from the others, can be acted on independently, and names a failure the others miss. Timeliness and provenance fold into fidelity; cost is a consequence of efficiency; accessibility is a prerequisite. Properties are independent, but one bad instruction can fail several.
6. **Properties are kept apart from mechanisms and outcomes**, so the definitions survive changes in models and tools.
7. **Eighteen "context smells"** (table 2), each mapped to the properties it mainly violates: confident hallucination; zero-click leak; silent exfiltration; weekend runaway; lost in the middle; specification ambiguity; impossible task; contradictory context; stale guidance; cross-channel eavesdrop; paste-in-the-prompt leak; schema drift; negative-constraint fragility; indirect prompt injection; goal drift; lost in the details (detail without rationale); referential ambiguity; overspecification (prescribing more "how" than warranted, displacing behaviour the model would do better unguided). The core observation: in many failures the needed information **was** present but stale, ambiguous, contradictory, buried, or mixed with untrusted content. The right question is fitness for the task, not presence.
8. **Quality depends on where context lives and when it is used.** Their example: an instruction about one rarely touched file is noise in a root AGENTS.md loaded into every session, and high quality as a comment in that file. Context must be judged in place.
9. **Good enough, not perfect.** A slightly verbose context usually beats one missing critical information. Remove missing, wrong and stale content before optimizing for brevity.
10. **Practice.** Individuals: treat everything an agent may read (comments, READMEs, architecture docs, specs) as context held to the same standard; brief like a senior engineer (goal, how to know it is solved, what is off limits and why, where the code is if you are sure, when to come back). Avoid rigid prompt templates, which lose value as models improve. Teams: shared context is maintained like code; **context review** against the properties; **review effort proportional to reuse impact** (a root file shaping thousands of sessions deserves more than a two-person note); conventions for where each kind of context lives; personal context stays personal. Organizations: an owner and review cadence for every major shared source, ownership by team, safe retrieval infrastructure, education, and treating context as an asset.
11. **Good context enables autonomy but does not grant it.** Whether to give autonomy still depends on stakes, risk tolerance and accountability.
12. **Relation to other frameworks (table 3):** orthogonal to DORA, SPACE, DX Core 4, RAG evaluation (mostly fidelity, partly efficiency), OWASP LLM Top 10, and context- or harness-engineering guidance (which is prescriptive; CAFE(S) gives the criteria). MCP standardizes how context is gathered; CAFE(S) asks whether it is any good. Closest kin: Storey's Triple Debt model (technical, cognitive, **intent** debt). Delegating to an agent is where intent debt becomes visible: whatever intent was never written down is simply absent from the context.

## Evidence it cites, graded
| Claim | Source as cited | Grade [I] |
|---|---|---|
| Prompt caching of reused context cut Notion's costs about 90% at the same quality | Anthropic customer case study (vendor) | L (vendor-reported, no method) |
| Precomputed concise context files cut tool calls and tokens about 40% | Meta engineering post. **Opened this round:** 59 files of 25 to 35 lines (~1k tokens) each, "compass, not encyclopedia" (commands, 3 to 5 key files, non-obvious patterns, see-also), **opt-in, loaded only when relevant**, revalidated every few weeks by automated jobs; the 40% comes from **preliminary tests on six tasks**, no baseline, model or variance stated; a "what depends on X" lookup fell from ~6,000 to ~200 tokens via a graph | L (vendor blog, six tasks) |
| Organizations stay liable for what their agents say | Moffatt v. Air Canada, 2024 BCCRT 149 | H (legal record) |
| Untrusted content in context leads to real exfiltration | EchoLeak CVE-2025-32711 (AAAI symposium paper); CamoLeak CVE-2025-59145 (vendor research blog) | M to H |
| Performance degrades with input length, unevenly | Lost in the Middle (TACL 2024); Chroma context-rot report | M (well replicated pattern; model-dependent) |
| Agents pick an interpretation of semi-ambiguous requests and proceed | Liu et al., EMNLP 2023 | M |
| Negated instructions are handled poorly | Jang et al., 2023 | M (older models) |
| Goal drift in agents | Arike et al., arXiv 2505.02709 | L to M (preprint) |
| Multi-agent systems fail by underspecification and missing termination | Cemri et al., arXiv 2503.13657 | M |
| Schema evolution causes structured hallucination | StructHallu-Drift, SURGeLLM 2026 | L to M |

## Limits and my reading [I]
- It is explicitly not a measure, so it cannot replace TurboGoost's context measures (D-08); it can define what "correct" means in them.
- Its unit is the **assembled context** for a task, which is exactly what TurboGoost's harness builds (the brief). Most of its practice advice is aimed at humans writing shared files; TurboGoost moves much of that into code, so the question for us is which properties a harness can check by itself.
- It is written for organizations; TurboGoost is for one user on his own machine so far (D-119 open). Ownership and review cadence collapse onto Jon's attention, which is the scarcest resource.
- It does not discuss long-running context growth or resets; for that see file 02.

Implications for the design are in [03-implications-for-turbogoost.md](03-implications-for-turbogoost.md).
