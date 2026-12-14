Result synthesis: merging, deduplicating and
reconciling child outputs
 Dec 9, 2026 · ​Jon Redeker · TurboGoost research, concept: "How are child outputs
merged, deduplicated and reconciled on the way back up?"


Short answer
Synthesis should pick and verify rather than blend, and it should count independent
sources rather than agent statements. The best 2026 evidence says three things. First,
selecting the best child output with a strong, independent judge beat free-form synthesis
on all 42 tasks in one study (Maryanskyy et al., rev. Jul 2026). Second, aggregators over-
count restated evidence: a forwarded copy counts for 0.06–0.42 of a fresh reading (Gao
et al., 5 Oct 2026), and naive aggregation's 95% interval coverage fell from 0.94 to 0.26
when 32 reports shared one root (Bara, Aug 2026). Third, when outputs are long
trajectories, an aggregator that can inspect and search them beat voting, final-answer
aggregation and summary aggregation (Lee et al., Apr 2026, v3 Aug 2026).

For TurboGoost: children return structured claims with provenance and evidence roots,
large artifacts go by reference, dedup works on evidence ancestry rather than text
similarity, and conflicts are resolved by a verifier or escalated, never silently averaged
away. Evidence strength is mixed: most results are single-paper, small-scale or synthetic,
and are flagged in the source list.

Items not yet fully verified are listed under Needs further review, with the check each one
needs. Direct links to every paper and repo are in the reference list just before it.


Critical lessons and patterns
The ten findings below reduce to seven lessons. Strength: strong means a controlled
study with numbers; moderate means one study or one production system; weak means
synthetic data, an abstract, or a product description. Nothing here rates strong, because
every study is a single paper with LLM judges.




                                                                                             1 / 14
#   Lesson                        Pattern for TurboGoost        Strength

1   Picking a candidate with an   Adopt: select, then repair.   Moderate: one study, 210
    independent judge beat        Avoid: a lead agent           runs, judge caveats
    free-form synthesis (0.810    rewriting child outputs
    vs 0.179 win rate). The       from scratch.
    authors call the selector
    the bottleneck, as a
    hypothesis.

2   Aggregators count a           Adopt: claims cite earlier    Moderate: four models,
    restated claim as 0.06–0.42   readings by id instead of     controlled logs
    of a new one, so agents       restating them. Avoid:
    repeating each other look     counting agents or
    like corroboration.           statements as evidence.

3   Text-similarity dedup         Adopt: dedup by evidence      Weak: synthetic, one
    cannot tell copies from       root. Avoid: embedding-       task, small model
    independent sources.          threshold dedup as the
    Evidence ancestry can.        main method.

4   Replicas of one model         Adopt: vary model family      Moderate: two separate
    share errors (correlation     across parallel attempts.     results agree
    about 0.72), and a same-      Avoid: N samples from one
    family team with a judge      model counted as N votes.
    scored near chance
    (0.512).

5   Majority vote hides correct   Adopt: surface                Moderate: small models,
    minorities (0.00% on the      disagreement and audit        math and QA tasks
    minority-correct subset;      only the divergence
    0.496 win rate on a diverse   points. Avoid: majority
    team).                        vote as the default
                                  reconciler.

6   For long trajectories, an     Adopt: store traces and       Moderate: three open
    aggregator with search        give the aggregator           models, 100–155 question
    and read tools beat the       inspect tools. Avoid:         subsets, LLM judges
    best final-answer baseline    compressing every
    by 2.4–5.3 points at about    trajectory into a summary
    5.7% overhead. Summary        first.
    aggregation cost 41%.




                                                                                           2 / 14
 #      Lesson                       Pattern for TurboGoost          Strength

 7      Passing references beats     Adopt: by-reference             Weak to moderate:
        passing payloads, and        artifacts, a single reducer     vendor blog and one
        shared stores contradict     for shared state, and an        production service
        themselves: detection was    explicit conflict log. Avoid:
        0.490 unless both writes     several writers on one key
        were admitted.               with no merge rule.


Two cautions. First, measure TurboGoost's own merge step on its own tasks before
trusting any number above. Second, most papers study voting or selection of whole
answers, not the merge of partial results from different subtasks, which is the main
TurboGoost case. That gap is in the open questions.


Key findings
 1. Selection beats synthesis, if the selector is good. In 210 runs over 42 tasks, a diverse-
    model team with judge selection reached a 0.810 bias-corrected win rate against a
    single-call baseline. Single-round synthesis reached 0.179, and a same-family team
    with a judge sat near chance at 0.512. The authors call the selector the bottleneck, and
    say that is a hypothesis. Majority vote on the diverse team scored 0.496, which erased
     the diversity benefit (Maryanskyy et al.). Caveats: single-round pipelines, judge and
     agent overlap, and independent-judge re-scoring cut win rates 53–67% while keeping
     rank order.
 2. Count sources, not statements. Four models from three providers treated a
    forwarded copy as 0.06–0.42 of a new reading. A one-paragraph declaration of what a
    copy contributes pushed the weight to 0.08 or less on controlled logs. A rule that
     agents reference earlier readings instead of restating them cut early over-
     commitment from 11.2% to 1.1% while keeping genuine corroboration (Gao et al.,
     abstract confirmed on arXiv, full text unread).
 3. Text-similarity dedup cannot separate copies from corroboration. Identical reports
    can come from one source or from independent ones, and no content-only rule
    distinguishes them. A rationale-embedding dedup moved its cluster count by +1.425
     for pure rewording but only +0.040 for a fourfold change in true ancestry.
     Provenance-aware aggregation restored coverage to about 0.94–0.95. This is
     synthetic, single-task and Haiku-class (Bara).




                                                                                           3 / 14
4. Replicas of one model share errors. Extraction errors from replicate runs of the same
   model correlated at about 0.72, so more samples from one model give less than their
  count suggests (Bara). This agrees with the same-family result in finding 1.
5. Keep disagreement visible, then audit it. AgentAuditor merges agent traces into a
   shared reasoning tree, so agreement forms shared paths and disagreement becomes
  branch points that an auditor judges. Gains were about 3% over majority vote on
  average, with up to 5% in the abstract; the paper's own figures are slightly
  inconsistent, and tests used small 3B–8B models (Yang et al., Feb 2026). On the
  GSM8K minority-correct subset, majority vote scored 0.00%, LLM-as-judge 6.70%
  and AgentAuditor 65.35%.
6. Aggregators should be agents that can look inside trajectories. AggAgent treats
   parallel rollouts as an environment with inspect and search tools. With 8 parallel
  rollouts it averaged 47.9, 55.8 and 57.3 across six benchmarks for three open models,
  against 42.6, 52.8 and 54.9 for the best baseline (final-answer aggregation). Gains
  reach 5.3 points on average and 10.3 on two deep-research tasks. Overhead was about
  5.7%, versus 41% for summary aggregation. Its tools are get_solution,
  search_trajectory, get_segment and finish. Caveats: 100–155 question subsets and
  LLM judges (Lee et al.; full method read, last ~10% of the page unread).
7. Pass references, not payloads. Anthropic's research system returns findings to a lead
  agent that synthesizes and then runs a separate citation pass. Its appendix describes
  subagents writing to external storage and passing lightweight references, to avoid
  the "game of telephone" and the token cost of copying outputs through history. Token
  usage explained about 80% of BrowseComp variance, and multi-agent runs used
  about 15× chat tokens (Anthropic, Jun 2025).
8. Intermediate aggregation tiers work in deep research. One pipeline has parallel
   readers extract citation-tagged evidence, an aggregator merges it into per-task mini-
  reports (deduplicating and resolving conflicts), and a writer composes the final
  report. Prompt optimization lifted ScholarQA-CS from 0.513 to 0.705 with GEPA. One
  domain, small set, no significance tests; arXiv preprint submitted 3 Apr 2026, no
  venue named (Câmara et al.).
9. Shared memory needs governance, and conflict detection is weak. A production
  memory service for agent fleets found contradiction detection of 0.490 overall, but
  1.000 when both conflicting writes were admitted. Semantic search leaked cross-fleet
  rows at 0.439 after direct reads were fixed. One service, one tenant (Margalit et al.,
  Jun 2026).




                                                                                           4 / 14
10. Product practice: subagents return summaries, teams share a task list. Claude Code
    subagents return a result to the caller, while agent teams use a shared task list,
   mailboxes, and idle notifications carrying the teammate's final answer. The docs say
   each teammate owns separate files to avoid overwrites, and suggest adversarial
   teammates for competing hypotheses (Claude Code docs, read Dec 2026).


Competing approaches

Approach         How it works       Strengths           Weaknesses          Evidence

Lead-agent       Lead reads child   Simple; flexible;   Loses detail,       Anthropic
free synthesis   summaries and      standard in         double-counts       2025;
                 writes the         products            copies, 0.179 win   Maryanskyy
                 merged answer                          rate in one test

Majority vote    Most common        Cheap; no judge     Erases diversity    Maryanskyy;
                 final answer       needed              gains; 0.00% on     Yang
                 wins                                   minority-correct
                                                        cases

Judge            Independent        0.810 win rate      Quality capped      Maryanskyy
selection        judge picks the    with diverse        by the judge;
                 best candidate     team; cost          judge bias; no
                                    scales with         merging of
                                    candidates          partial wins

Reasoning-       Merge traces,      Cheaper than        Tested on small     Yang
tree audit       judge only at      full judging;       models and
                 divergence         exposes where       math/QA
                 points             agents differ

Agentic          Aggregator         Keeps               Needs stored        Lee
aggregator       inspects and       trajectory          trajectories;
                 searches full      evidence;           abstract-level
                 trajectories       bounded cost        evidence only

Tiered           Readers, then      Compresses at       More stages to      Câmara
aggregation      per-task           each level;         tune; undated,
                 aggregator, then   citations survive   small benchmark
                 writer




                                                                                          5 / 14
 Approach         How it works        Strengths          Weaknesses           Evidence

 Provenance-      Weight reports      Fixes over-        Needs                Bara; Gao
 aware            by evidence root    confidence from    trustworthy
 aggregation      and dependence      copies             provenance;
                  model                                  synthetic
                                                         evidence

 Shared           Children write      Survives           Contradiction        Margalit
 governed         claims to a store   restarts;          detection 0.49
 memory           with scope, time,   auditable          unless both
                  provenance                             writes admitted

 By-reference     Children write      Avoids             Parent must read     Anthropic
 artifacts        files, return       telephone game     selectively;         2025
                  pointers            and token          needs a schema
                                      copying




Design patterns for TurboGoost
These are proposals built from the findings above, not tested results.

 1. Claim ledger return format. Each child returns a short structured result: claims, each
    with a confidence, an evidence root (URL, file, tool call id), and a status of observed,
    inferred or assumed. Large material is written as an artifact and returned by
    reference. Supported by findings 2, 3 and 7.
 2. Dedup by ancestry. Merge claims that share an evidence root and count them once.
    Do not merge by embedding similarity alone. Tell children to cite earlier readings
    instead of restating them. Supported by findings 2 and 3.
 3. Select, then repair. For competing candidate answers, run a verifier from a different
    model family to pick one, then patch it with verified claims from the losers. Do not
    rewrite from scratch. Supported by finding 1; the repair step is untested.
 4. Escalate on divergence. Cluster child answers; where they agree on evidence roots,
    accept. Where they split, send only the divergence point to a verifier or a stronger
    model, and if still unresolved, surface it to the person. Supported by finding 5.
 5. Inspectable trajectories. Keep each child's trace in storage, and give the aggregator
    search and read tools over it rather than pasting traces into context. Supported by
    finding 6.




                                                                                            6 / 14
 6. Tiered merge. Merge siblings in groups into a mini-report, then merge mini-reports.
    Keep the claim ledger across tiers so citations survive compression. Supported by
   finding 8.
 7. Single writer for shared state. Children propose writes; one reducer applies them,
    rejecting stale or conflicting ones and logging why. File or key ownership per child.
   Supported by findings 9 and 10.
 8. Diversity budget. When parallel attempts matter, vary the model family, not only the
    sampling temperature. A cheaper model from another family may be a useful extra
    candidate; the evidence is exploratory. Supported by findings 1 and 4.
 9. Final citation pass. A separate step checks that every claim in the merged output
    maps to a ledger entry. Supported by finding 7.


Overlaps with other concepts
   Context isolation (2), return path: the claim ledger and by-reference returns are the
   return path; the compression format is shared work.
   Verification and escalation (6): the judge, divergence audit and unresolved-conflict
   handoff to a person sit on the boundary.
   Evidence-driven replanning (5): a conflict or a low-coverage merge is a replanning
   trigger.
   Recursive decomposition (1): tiered merging mirrors the decomposition tree, so each
   level needs its own merge contract.
   Intent preservation (8): the merge must score claims against the recorded goal and
   constraints, not only against each other.
   Durable state, concurrency, security (new concepts): the reducer, shared memory
   governance and injected content in child outputs belong there.
   Harness-model interaction (7): selection can use a cheaper cross-family model, but
   the judge-quality threshold needs testing.


Open questions
   Does selection still beat synthesis on multi-step, tool-using work? The 42-task study
   used single-round pipelines.
   How good must a selector be? A pilot put the crossover near 0.567 (CI 0.48–0.65); it is
   a single estimate.




                                                                                            7 / 14
    How do we obtain trustworthy provenance when children are language models that
    can misreport their sources? The Bara paper leaves this open.
    Can claim ledgers be enforced at low cost by smaller models, and how much does the
    structure cost in tokens?
    Where is the line between a result safe to merge automatically and one that needs a
    person?
    Which sources are still partly unread? The last ~10% of the AggAgent page, the full
    text of Gao et al., the conclusion and limitations of the governed-memory paper, and
    every repo's source were not read.
    What merges partial results from different subtasks, as opposed to choosing among
    whole answers? I found no 2026 study that tests this directly.


High-star open-source repos
Star counts and last-push dates come from GitHub's search API on 2026-12-09. For three
repos I read the official docs rather than the code (listed below the table); the rest are
metadata only, so what they do with child outputs is unverified. I did not read any repo's
source.


 Repo                                 Stars    Last        Why it matters for result
                                               push        synthesis

 microsoft/autogen                    61,978   2026-11-    Multi-agent conversation
                                               12          framework; reducer and group-
                                                           chat patterns to inspect

 crewAIInc/crewAI                     61,641   2026-12-    Role-based crews with task
                                               09          outputs passed between agents

 mem0ai/mem0                          70,239   2026-12-    Shared memory layer; relevant to
                                               08          deduplication and conflicting
                                                           writes

 langchain-ai/langgraph               46,016   2026-12-    Graph state with reducers, the
                                               09          closest match to a single-writer
                                                           merge

 getzep/graphiti                      33,404   2026-12-    Temporal knowledge graph;
                                               08          handles facts that change or
                                                           conflict over time



                                                                                              8 / 14
 Repo                                 Stars     Last       Why it matters for result
                                                push       synthesis

 langchain-ai/deepagents              31,872    2026-12-   Planner, filesystem and
                                                09         subagents; by-reference returns

 openai/openai-agents-python          31,113    2026-12-   Agents-as-tools and handoffs;
                                                09         how a parent receives child
                                                           output

 letta-ai/letta                       25,687    2026-10-   Stateful agents with memory
                                                18         across runs

 google/adk-python                    22,601    2026-12-   Agent Development Kit with
                                                09         parallel and sequential agent
                                                           composition

 anthropics/claude-agent-sdk-         8,753     2026-12-   Subagent support in the SDK
 python                                         07         TurboGoost may build on

 SkyworkAI/DeepResearchAgent          3,570     2026-      Hierarchical deep-research
                                                05-04      system with a synthesis step

 aiwithremy/claude-skills-llm-        3,522     2026-      Five advisors with peer review, a
 council                                        04-26      lightweight selection pattern


Also checked after the rate limit cleared: gpt-researcher (31,113 stars, pushed 2026-11-28)
and open_deep_research (12,678 stars, pushed 2026-08-10), both deep-research agents
with a final report-writing step; behavior not inspected. togethercomputer/MoA (2,998
stars) was last pushed in January 2025, so it sits outside the date window and is left out of
the table.

What the official docs confirm, read 2026-12-09:

    LangGraph: state keys carry reducers, and the default reducer replaces the old value
    with the new one. Parallel nodes run in the same super-step, and with Send workers a
    reducer such as list concatenation merges their updates (graph API docs). The page
    does not say what happens when parallel nodes write one key with no reducer.
    Deep Agents: subagents run isolated by default, return one final report and cannot
    send several messages back. A fork mode inherits the parent's history, and async
    subagents support launch, check, update and cancel (overview). The page does not
    say how large outputs are handed back.




                                                                                               9 / 14
    OpenAI Agents SDK: as_tool returns the nested agent's final output to the parent,
    and custom_output_extractor can reshape or validate it. The only documented hook
    works on one sub-agent's result; nothing documented merges several (tools docs).

The lesson across all three: the frameworks give a single-result return path and a state
reducer, and leave deduplication, conflict resolution and provenance to the application.
TurboGoost has to build those itself.


Direct links to papers and repos
Papers (arXiv pages unless noted):

    Maryanskyy, Budnikov, Kaliyev, When Agents Disagree: arxiv.org/abs/2603.20324 (v2,
    21 Jul 2026)
    Gao et al., Copies or Sources?: arxiv.org/abs/2610.06192 (5 Oct 2026)
    Bara, Epistemic Sybil Resistance: arxiv.org/abs/2609.01873 (Aug 2026)
    Lee, Yen, Ye, Chen, Agentic Aggregation: arxiv.org/abs/2604.11753 (13 Apr 2026; v3 14
    Aug 2026)
    Margalit et al., Governed Shared Memory: arxiv.org/abs/2606.24535 (23 Jun 2026)
    Yang et al., AgentAuditor: arxiv.org/abs/2602.09341 (10 Feb 2026)
    Câmara, Slot, Zavrel, Self-Optimizing Multi-Agent Systems for Deep Research:
    arxiv.org/abs/2604.02988 (3 Apr 2026)
    Xiao et al., MASS-RAG: arxiv.org/abs/2604.18509 (20 Apr 2026)
    Anthropic, multi-agent research system: anthropic.com/engineering/multi-agent-
    research-system (13 Jun 2025)
    Claude Code agent teams docs: code.claude.com/docs/en/agent-teams

Repos (stars as of 2026-12-09):

    github.com/microsoft/autogen, 61,978
    github.com/crewAIInc/crewAI, 61,641
    github.com/mem0ai/mem0, 70,239
    github.com/langchain-ai/langgraph, 46,016
    github.com/getzep/graphiti, 33,404
    github.com/langchain-ai/deepagents, 31,872
    github.com/assafelovic/gpt-researcher, 31,113
    github.com/openai/openai-agents-python, 31,113



                                                                                           10 / 14
    github.com/letta-ai/letta, 25,687
    github.com/google/adk-python, 22,601
    github.com/langchain-ai/open_deep_research, 12,678
    github.com/anthropics/claude-agent-sdk-python, 8,753
    github.com/SkyworkAI/DeepResearchAgent, 3,570
    github.com/aiwithremy/claude-skills-llm-council, 3,522
    github.com/togethercomputer/MoA, 2,998 (last push Jan 2025, outside the window)


Needs further review
Every number in this doc came through a page fetcher that summarizes, not from reading
the PDFs myself. Before TurboGoost relies on a result, spot-check it against the paper.
Items below are the ones with a known gap.


 Item                             Gap                             Check needed

 Gao et al.                       Only the arXiv abstract         Read the method and the
                                  page read; full text unread.    four communication
                                  The earlier links in this doc   protocols; confirm 0.06–
                                  point to a third-party mirror   0.42 copy weight and
                                                                  11.2% to 1.1%

 Lee et al., AggAgent             Last ~10% of the page           Read the limitations; check
                                  unread; evaluation uses         the judge setup before
                                  100–155 question subsets        trusting the 2.4–5.3 point
                                  and LLM judges                  gain

 Maryanskyy et al.                The arXiv page says it          Confirm the venue and
                                  appeared in Applied             final numbers on the MDPI
                                  Sciences (MDPI) in 2026; I      page; compare v1 and v2
                                  did not find or open the
                                  journal page. Same-family
                                  judge and agent overlap

 Bara                             Preprint, no venue;             Re-run or find a replication
                                  synthetic data, one Haiku-      on real multi-agent logs;
                                  class model                     check the proof of
                                                                  Theorem 1




                                                                                             11 / 14
Item                           Gap                            Check needed

Margalit et al.                Last ~20% unread,              Read sections 9 and 10;
                               including limitations;         check whether the 0.490
                               vendor authors; one service    contradiction detection
                               on one tenant                  holds on other tenants

Yang et al., AgentAuditor      Abstract says up to 5% over    Reconcile the two figures;
                               majority vote, the body says   test on a larger model
                               about 3%; limitations not
                               seen; 3B–8B models only

Câmara et al.                  No venue; small benchmark;     Check the score table
                               no significance tests;         against the PDF
                               figures from a summarized
                               fetch

Xiao et al., MASS-RAG          Used as background only;       Read the results tables if
                               gains not checked; no          the multi-view synthesis
                               venue                          pattern is adopted

Anthropic blog                 June 2025, before the          Re-read the appendix on
                               favored window; read           by-reference returns and
                               through a summarizer           check for a newer post

Claude Code agent teams docs   Experimental feature;          Re-check before building
                               behavior depends on            on it
                               version

LangGraph, Deep Agents,        Read via a fetcher;            Test the behavior, or read
OpenAI Agents SDK docs         LangGraph page silent on       the source
                               same-key parallel writes;
                               Deep Agents page silent on
                               large-output handoff

All repos in the star table    Stars are as of 2026-12-09     Read the aggregation
                               and will drift. The "why it    code of each repo you plan
                               matters" column is my          to borrow from; re-pull star
                               inference from                 counts
                               descriptions; no source
                               code read. I left out
                               microsoft/agent-framework
                               because its star count
                               looked wrong (239)




                                                                                           12 / 14
 Item                             Gap                            Check needed

 gpt-researcher,                  Star counts only; I do not     Read the final-report step
 open_deep_research,              know how they merge
 DeepResearchAgent, llm-          outputs
 council skill

 Coverage                         I searched arXiv, lab blogs,   Run a proceedings search
                                  docs and GitHub. I did not     on aggregation, debate
                                  search conference              and mixture-of-agents
                                  proceedings (NeurIPS,
                                  ICLR, ACL, ICML 2026) or
                                  check citation counts




Sources
All fetched in this session (Dec 2026). Pages returned from stored copies, so "read"
means the fetched text, not necessarily the full paper.


 Date            Source                     Used for                Evidence flag

 Oct 2026        Copies or Sources?         Restated evidence       arXiv abstract
                 (Gao et al., arXiv         over-counted            confirmed (submitted
                 2610.06192)                                        5 Oct 2026); full text
                                                                    unread; link is a third-
                                                                    party mirror

 Aug 2026        Epistemic Sybil            Provenance-aware        Preprint; synthetic
                 Resistance (Bara, arXiv    aggregation             data, one small model
                 2609.01873)

 Aug 2026 (v3;   Agentic Aggregation        Aggregator over         Method, baselines and
 first Apr       (Lee, Yen, Ye, Chen,       trajectories            numbers read from the
 2026)           arXiv 2604.11753)                                  HTML paper; last ~10%
                                                                    unread; LLM judges,
                                                                    100–155 question
                                                                    subsets

 Jul 2026 (v2)   When Agents Disagree       Selection vs            Single study; authors
                 (Maryanskyy et al.,        synthesis               list overlap and judge
                 arXiv 2603.20324)                                  caveats




                                                                                               13 / 14
Date       Source                     Used for               Evidence flag

Jun 2026   Governed Shared            Memory governance,     Vendor authors; one
           Memory (Margalit et al.,   contradiction          service; last 20% of
           arXiv 2606.24535)          detection              page unread

Feb 2026   AgentAuditor (Yang et      Reasoning-tree audit   Small models; Abstract
           al., arXiv 2602.09341)                            and table figures
                                                             differ; conclusion read,
                                                             limitations section not
                                                             seen

Apr 2026   MASS-RAG (Xiao et al.,     Multi-view synthesis   Submitted 20 Apr
           arXiv 2604.18509)          agent                  2026; no venue named;
                                                             mixed results;
                                                             background only

Apr 2026   Self-Optimizing Multi-     Tiered aggregation,    arXiv preprint
           Agent Systems for          prompt optimization    submitted 3 Apr 2026,
           Deep Research                                     no venue named; no
           (Câmara et al.)                                   significance tests

Jun 2025   How we built our multi-    Lead synthesis, by-    Vendor engineering
           agent research system      reference returns      blog; fetched through a
           (Anthropic)                                       summarizer; predates
                                                             the favored window

Dec 2026   Orchestrate teams of       Subagent vs team       Product docs, read in
(docs,     Claude Code sessions       result flow            full; experimental
current)                                                     feature




                                                                                     14 / 14
