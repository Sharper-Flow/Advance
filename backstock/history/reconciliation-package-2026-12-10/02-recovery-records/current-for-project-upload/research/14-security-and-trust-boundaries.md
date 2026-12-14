Security and trust boundaries in multi-agent
harnesses

Short answer
Contain injection with structure, not with model hardening: keep trusted instructions and
untrusted data in separate channels across every agent boundary, fix control flow before
untrusted data is read, give each agent a narrow, attenuating capability set, and enforce
all of it in the environment (sandbox, egress proxy, credentials) rather than in prompts.
Evidence through late 2026 is consistent. Model-level defenses and filters fall to adaptive
attackers, while architectural isolation (CaMeL-style) holds at a measurable utility cost,
and that cost shrinks with stronger planner models.

TurboGoost implication: treat every child agent return, tool output and retrieved
document as tainted data. Pass it between agents as opaque, provenance-tagged
references, never as free text inside a trusted message.


Critical lessons and patterns
Evidence strength: strong = replicated or mechanically proven; moderate = one solid
experiment or primary engineering account; preliminary = single evaluation or summary-
level reading.


 #      Lesson                       Evidence                      Pattern to adopt or avoid

 1      Securing each agent          Moderate: one attack on a     Adopt two-channel calls:
        separately does not          three-agent system, one       trusted message plus
        secure the system; the       benchmark (Peters-Gill et     opaque, tagged variables.
        boundary is where            al.)                          Avoid pasting child
        untrusted data gets                                        output into a parent
        reinterpreted as                                           prompt.
        instructions.

 2      Prompt-level defenses,       Strong: 12 defenses           Avoid treating a filter or
        classifiers and trained-in   broken, plus a second         system-prompt rule as a
        robustness fail against      independent attacker          boundary. Adopt it only
        adaptive attackers.          study (Nasr et al., Kurakin   as one layer.
                                     et al.)




                                                                                                1 / 15
#   Lesson                           Evidence                     Pattern to adopt or avoid

3   Order matters: tools must        Strong for the modelled      Adopt early fence and
    be revoked before the            attacks: mechanised proof,   fresh-session regrant.
    first untrusted read, and        but undated single-author    Avoid per-tool approval
    regranted only in a fresh        preprint (Dongol)            and untagged dual-LLM
    session. Late or mid-plan                                     setups.
    fences leak.

4   Authority must shrink at         Moderate: one synthetic      Adopt attenuating, per-
    every hop, and no shared         experiment (Donno et al.);   task, short-lived
    key may let a holder mint        OWASP ASI03 describes        credentials. Avoid
    it.                              the same failure (OWASP)     inheriting the parent's
                                                                  full permissions or
                                                                  passing tokens through.

5   Containment belongs in           Moderate: primary account    Adopt OS or VM
    the environment, and the         from the vendor              sandbox, default-deny
    custom parts (allowlist          (Anthropic)                  egress, credentials kept
    proxies) fail before the                                      off the guest. Avoid
    standard ones.                                                domain allowlists as a
                                                                  security control.

6   Pre-committed plans give         Moderate: shown              Adopt plan-first with few,
    control-flow integrity, not      independently in two         reviewed branches.
    safety: untrusted data can       papers (Foerster et al.,     Avoid assuming a plan is
    still choose among valid         Peters-Gill et al.)          safe because it was
    branches (branch                                              written before the read.
    steering).                                                    Gate high-impact
                                                                  branches.

7   Every defense costs              Moderate: about 21.6         Adopt a strong planner
    utility, and the cost falls as   points for single-agent      with cheap quarantined
    the planner gets stronger.       CaMeL, about 3.2 more for    workers. Avoid cheap
                                     multi-agent, and falling     models as planners of
                                     with stronger models         untrusted-data
                                     (Peters-Gill et al.)         workflows.

8   Measure against                  Strong (Nasr et al.)         Adopt adaptive red-
    optimizing attackers and                                      teaming in CI. Avoid
    report utility next to                                        static prompt lists as the
    attack success.                                               only test.




                                                                                               2 / 15
One bound to keep in mind: none of these results covers peer-to-peer, cyclic or shared-
state topologies. The multi-CaMeL authors state only a general principle for them: any
channel that can influence another agent's control flow must keep instructions and data
separate, with provenance attached.


Key findings
 1. Per-agent security does not compose. A three-agent system in which every agent
   was individually CaMeL-secure was still attacked successfully, because a downstream
   agent reinterpreted untrusted data as trusted instructions at the boundary (Peters-
   Gill et al., Oct 2026). Their multi-CaMeL protocol passes a trusted message plus an
   opaque variables dictionary. On MultiAgentDojo, attack success was 0.0% (multi-
   CaMeL), 0.2% (single-agent CaMeL) and 12.9% (no CaMeL). Single-agent CaMeL
   cost about 21.6 utility points on AssetOpsBench; multi-CaMeL added about 3.2 more,
   and the cost fell with stronger models. The framework only covers hierarchical agent-
   as-tool trees.
 2. Multi-agent systems add three risks beyond single-model injection: messages
    between agents, privilege escalation through shared tools, and a compromised agent
    steering its orchestrator. In a 6-agent test, 67% of agents had at least one scope
    violation despite system-prompt guardrails. A four-part defense (message signing,
    boundary sanitization, per-role tool scoping, anomaly detection) cut overall injection
   success from 31.2% to 4.2% (Paul and Nandy, Sep 2026). Treat these figures as
   preliminary: it is a single-system evaluation read from a summary.
 3. Model-level defenses and filters are not a security boundary. Twelve published
    defenses (spotlighting, prompt sandwiching, circuit breakers, StruQ, PromptGuard
    and others) were bypassed, mostly above 90% success, by adaptive attackers (Nasr
    et al., Oct 2025). Google DeepMind's agent-swarm attacker found no fully robust
   model, and its authors recommend defense in depth (Kurakin et al., fall 2026).
 4. Fence early, and govern reads as well as calls. A mechanised proof shows that
    revoking injectable tools at the first untrusted read, and regranting them only in a
    fresh session, makes a plan relatively secure. Late or mid-plan fences, tool-level
    approval and untagged dual-LLM setups leak (Dongol, late 2026, undated page). The
    guarantee covers only the modelled attacks, and a fence can block legitimate work.
 5. Pre-committed plans buy control-flow integrity but not safety against steering. The
    canonical pattern catalogue is action-selector, plan-then-execute, map-reduce, dual
    LLM, code-then-execute and context-minimization, and the authors recommend
    combining them (Beurer-Kellner et al., 2025). In computer-use agents, a plan written


                                                                                           3 / 15
   before any screen is observed raised small-model results by up to 19%, yet "Branch
   Steering" still pushes execution down valid but harmful branches (Foerster et al.,
   revised Jun 2026).
 6. Delegated authority must shrink at every hop. In a multi-hop A2A test, 14 of 15
    adversarial conditions were rejected, but a hop could still widen scope because only
   the path was verified, and a holder of a shared HMAC key could forge valid evidence.
   The authors recommend attenuable capabilities such as Macaroons (Donno et al.,
   2026). A2A should adopt the MCP OAuth 2.1 baseline: PKCE S256, resource-bound
   tokens, no token passthrough (Hitachi authors, AAIF, Nov 19, 2026).
 7. Contain at the environment layer; custom components fail first. Anthropic's account
   of Claude Code and Cowork describes OS-level sandboxing (Seatbelt, bubblewrap,
   gVisor, a VM), credentials kept off the guest, and per-session scoped tokens. Its own
   domain allowlist let an attacker exfiltrate through an allowed API host, so it now treats
   an allowlist as a capability grant. Hypervisors and gVisor held up, but the custom
   allowlist proxy did not (Anthropic Engineering, May 25, 2026).
 8. The risk taxonomy has settled. OWASP's 2026 Top 10 for Agentic Applications
    includes goal hijack, tool misuse, identity and privilege abuse, memory and context
   poisoning, insecure inter-agent communication, cascading failures and rogue agents,
   and it names "least agency" as the guiding principle (OWASP GenAI Security Project,
   Dec 9, 2025 for the list; the least-agency wording comes from the Auth0 summary,
   Feb 20, 2026, as the OWASP page I read does not use the term).


Comparison of approaches

Approach          Mechanism           Strength            Cost or            Evidence
                                                          weakness

Prompt            Mark or repeat      Cheap, no           Above 95%          Nasr et al.,
hardening,        instructions to     infrastructure      bypass under       Dongol
spotlighting,     the model                               adaptive search;
sandwiching                                               secure only if
                                                          the model
                                                          honours the
                                                          marking




                                                                                            4 / 15
Approach           Mechanism          Strength           Cost or             Evidence
                                                         weakness

Classifiers and    Detect             Easy to bolt on    Above 90%           Nasr et al.
filters            injections in                         bypass for
                   inputs or                             several
                   messages                              detectors

Signing,           Provenance on      Large measured     Single              Paul and
sanitization,      messages, per-     drop (31.2% to     evaluation;         Nandy
anomaly            role tools         4.2%)              sanitization is
detection at                                             itself a filter
agent
boundaries

Dual LLM or        Privileged         Strong when        Quarantined         Beurer-
quarantined        planner never      output is          output is still     Kellner et al.,
worker             sees untrusted     constrained        attacker-           Dongol
                   text                                  influenced; leaks
                                                         if refusals are
                                                         visible

CaMeL and          Plan as code;      Near 0% attack     Utility loss        Peters-Gill et
multi-CaMeL        interpreter        success in tests   (about 21.6 plus    al.
                   tracks                                3.2 points);
                   provenance and                        hierarchical
                   capabilities                          trees only
                   across agents

Plan-then-         Full plan before   Control-flow       Branch Steering;    Foerster et
execute with       observation        integrity for UI   data-dependent      al.
branching                             agents             tasks need many
(NOVA)                                                   branches

Taint fence        Capability         Proven relative    Blocks              Dongol
(revoke tools at   revocation,        security under     legitimate
first untrusted    fresh-session      stated             follow-up
read)              regrant            assumptions        actions




                                                                                               5 / 15
 Approach          Mechanism          Strength            Cost or            Evidence
                                                          weakness

 Attenuating       Authority only     Stops scope         Key                Donno et al.,
 delegation        narrows along      widening and        management,        AAIF
 (macaroon-        the chain          confused            policy work, no
 style, per-hop                       deputy              semantic check
 signatures,                                              in the tested
 OAuth token                                              design
 binding)

 OS, VM and        Environment-       Holds even if the   Custom proxies     Anthropic
 network           layer              model is fully      and allowlists     Engineering
 sandbox with      containment        compromised         are the weak
 scoped                                                   point; reduces
 credentials                                              endpoint
                                                          visibility

 Human             Ask before risky   Catches novel       Leaks through      Dongol,
 approval gates    calls              cases               timing; prompt     Anthropic
                                                          fatigue
                                                          (sandboxing cut
                                                          prompts 84%)




Design patterns for TurboGoost
These are recommendations derived from the sources above, not tested results.

 1. Two-channel agent calls. Every delegation carries a trusted message written by the
   parent's planner and a variables map of opaque, provenance-tagged handles to
   untrusted content. The child planner never sees variable contents as text. Enforce
   with an interpreter or schema check that the message cannot be built from tool
   output (multi-CaMeL).
 2. Fence at first untrusted read. When an agent ingests untrusted content, it loses
    injectable tools (send, write, network, spawn) for the rest of that session. Regrant
   only in a fresh session, with the decision made by the parent's trusted plan (Dongol's
   fence theorem).
 3. Quarantined readers with constrained returns. Untrusted documents go to tool-less
   worker agents (map step). Their returns are typed fields, enums or bounded
   summaries, never free text that a parent will paste into a prompt. Aggregation



                                                                                             6 / 15
   (reduce) happens over typed values.
 4. Capability tokens that only narrow. Each spawned agent gets a macaroon-style
   token listing tools, paths, hosts and budget. A child can only attenuate it. Verify
   attenuation at every hop, not only the path. No shared signing key that lets any holder
   mint authority.
 5. Environment-layer containment as the floor. Run each agent in a sandbox
    (bubblewrap, Seatbelt, gVisor or a VM) with default-deny network and workspace-
    only writes. Keep long-lived credentials on the host and give each session a scoped,
    revocable token. Treat any egress allowlist entry as a granted capability and prefer a
   proxy that also checks the session token.
 6. Trust prompts before config. Do not process project-level config, skills or MCP
    server definitions until the user has accepted them, and scan them before use.
 7. Authority gates out of band. Approvals for irreversible actions go through a channel
    the agent cannot write to. Approve exact calls with arguments, not whole tools, and
    avoid revealing denial reasons to untrusted content.
 8. Boundary telemetry. Log every inter-agent message with origin, taint label and
    capability used. Alert on a taint-bearing value reaching a sink. This feeds the
    observability concept.
 9. Adaptive red-team in CI. Evaluate the harness against optimizing attackers, not static
   prompt lists, and report utility alongside attack success.


Overlaps with other concepts
   Context isolation (2): the return path is the injection path. Constrained, typed
   returns serve both compression and containment.
   Dynamic delegation (4): recruiting a capability means minting an attenuated token.
   Delegation without attenuation is privilege escalation.
   Adaptive orchestration (3) and evidence-driven replanning (5): runtime plan
   changes weaken pre-committed plans. Replanning should be done by the privileged
   planner only, and never from untrusted content.
   Verification and escalation (6): approval gates, human interruption and out-of-band
   consent live here.
   Intent preservation (8): the trusted message is also the carrier of goals and
   constraints. Intent must not be rewritten by tainted data.
   Durable state and memory: memory poisoning is an OWASP risk, so memory writes
   need taint labels.


                                                                                             7 / 15
    Observability and evaluation: boundary telemetry and adaptive red-teaming.
    Harness-model interaction (7): stronger planners shrink the utility cost of isolation,
    which makes cheap models better suited as quarantined workers than as planners.


Open questions
    Can multi-CaMeL extend beyond hierarchical trees to peer or mesh agent topologies,
    and how much utility does it cost with small, cheap planners?
    How should a fence interact with long-running agents that must read untrusted
    content and then act, such as coding agents reading issues and then editing code?
    Which capability format fits TurboGoost: macaroons, signed per-hop delegation
    statements, or an OAuth 2.1 token exchange profile?
    How are taint labels preserved across memory writes and reads, and across
    summaries produced by an LLM?
    Branch Steering: how do we validate that an agent's chosen branch among valid
    branches is safe, short of a human gate?
    The multi-agent defense numbers (Paul and Nandy) come from one 6-agent system,
    so they need replication.
    Source coverage gaps: some papers are still read from digests of partial text (see
    source notes), and the Anthropic sandbox-runtime repository has no star count.


Needs further review
Nothing below is known to be wrong. Each item is something I could not fully verify, with
the check that would settle it.


 Item                              Why unverified              Check needed

 Paul and Nandy, 2609.22949:       Read as a digest of the     Read the full paper; check
 31.2% to 4.2%, 91% / 78% / 84%    abstract page; one 6-       the test setup and whether
 component figures                 agent system; no            the defenses were tuned to
                                   replication                 the attacks




                                                                                             8 / 15
Item                                Why unverified                Check needed

Peters-Gill et al., 2610.05640:     Digest only; first 100,000    Read the evaluation
0.0% / 0.2% / 12.9% and the 21.6    characters plus the           section; check
and 3.2 utility points              limitations tail; results     MultiAgentDojo and
                                    section not re-read           AssetOpsBench details and
                                                                  the refusal-adjusted
                                                                  numbers

Dongol, 2611.11506: fence           No date or venue on the       Confirm venue and date;
theorem and verdicts                page; no conclusion           read the assumptions list;
                                    section reached; single       check whether the Isabelle
                                    author; Isabelle proofs not   artifact is public
                                    inspected

Donno et al., 2611.07050            No publication date on        Confirm date and venue;
                                    the page; synthetic           read the cited capability
                                    healthcare workflow;          work
                                    Macaroons and Lineage
                                    cited but not read

Kurakin et al. (DeepMind),          No date on the page;          Confirm date; verify the
2611.11861                          model names and               numbers against the tables
                                    percentages come from a
                                    digest

Foerster et al., 2601.09923         Digest only; browser          Read the evaluation
                                    tasks only; Claude was        section; check the Branch
                                    run with a reduced step       Steering attack details
                                    budget

Nasr et al., 2510.09023             Preprint under review;        Check for a published
                                    last 5,000 characters         venue version
                                    unread

Beurer-Kellner et al., 2506.08837   Pre-2026 baseline; case       Confirm whether the case
                                    studies not read              studies add tradeoffs I did
                                                                  not capture

Anthropic, How we contain           Read as a digest of a         Re-read the live page for
Claude                              stored copy                   exact wording on egress
                                                                  and credentials




                                                                                                9 / 15
Item                              Why unverified             Check needed

Hitachi authors, AAIF post        Vendor-neutral             Compare with the current
                                  foundation blog, not a     A2A spec and MCP
                                  spec                       authorization spec

Auth0 OWASP summary               Secondary source           Use the OWASP PDF for
                                                             citations; the last 3,000
                                                             characters were unread

Unread search hits: IETF draft,   Titles and snippets only   Read abstracts and decide
2610.22594, SecOPD                                           whether they belong
2608.21500, Adaptive Attacks
Expose Superficial Defenses

Defenses named in passing         Mentioned via other        Locate the primary papers
(StruQ, MetaSecAlign,             papers; no direct link     and repos if they become
PromptGuard, MELON,               found                      design inputs
Spotlighting) and benchmarks
(MultiAgentDojo,
AssetOpsBench, OSWorld,
GraySwan Arena)

All GitHub star counts            Taken from GitHub search   Refresh counts at decision
                                  on 2026-12-09; code and    time; review code for any
                                  security quality not       repo TurboGoost would
                                  reviewed; most are         reuse
                                  scanners or gateways

anthropic-                        Not found in repository    Locate the repo (possibly
experimental/sandbox-runtime      search under that name     renamed) and record stars

NVIDIA/SkillSpector at 29,224     Unexpectedly high for a    Open the repo and check
stars                             security scanner;          the count and contents
                                  description only

Pipelock, OpenSandbox,            Marketing descriptions     Hands-on test before
Wasmer as sandbox or egress       only                       relying on them
options




                                                                                          10 / 15
Annotated sources
Reading caveat: pages were read through a fetch tool that returns a model-written digest
of a stored copy. On the second pass I read the tails of the multi-CaMeL paper (limitations
only) and of the Dongol paper (bibliography and appendix, no conclusion). Other long
papers (Foerster et al., Nasr et al., Beurer-Kellner et al.) were read only up to about
100,000 characters. No source is dated before 2025.


Papers and technical reports

 Date                 Source                     Type                 Note

 Fall 2026            Scaling Adaptive           arXiv tech report    No model fully robust;
 (undated page)       Prompt Injection                                recommends defense
                      Attacks with Agent                              in depth. Date inferred
                      Swarms, Google                                  from arXiv ID.
                      DeepMind

 Late 2026            On the Relative            arXiv,               Fence theorem and six
 (undated page)       Security of Prompt         Isabelle/HOL         design rules. Weaker
                      Injection, Dongol          mechanised           evidence: single
                                                                      author, analysis of
                                                                      modelled attacks only.

 2026 (undated;       Authorization              arXiv, experiment    Multi-hop delegation,
 references to Jul    Propagation in A2A                              attenuation gap.
 2026)                Systems, Donno et al.                           Synthetic healthcare
                                                                      workflow.

 Oct 5, 2026          Can CaMeLs Talk?,          arXiv                Multi-CaMeL; main
                      Peters-Gill et al.                              source for agent
                                                                      boundaries. Page
                                                                      truncated.

 Sep 19, 2026         Beyond Single-Model        arXiv                Threat model with 14
                      Injection, Paul and                             vectors. Single-system
                      Nandy                                           evaluation, treat as
                                                                      preliminary.

 Jan 2026, rev. Jun   CaMeLs Can Use             arXiv                NOVA and Branch
 4, 2026              Computers Too,                                  Steering.
                      Foerster et al.




                                                                                              11 / 15
 Date                    Source                    Type                  Note

 Oct 10, 2025            The Attacker Moves        arXiv preprint        Twelve defenses
                         Second, Nasr et al.                             bypassed. Authors
                                                                         from OpenAI,
                                                                         Anthropic, Google
                                                                         DeepMind and
                                                                         universities.

 Jun 2025 (v3 Jun        Design Patterns for       arXiv                 Six-pattern catalogue.
 27)                     Securing LLM Agents,                            Included as the
                         Beurer-Kellner et al.                           canonical baseline.



Lab and industry publications

 Date           Source                                     Note

 Nov 19,        Designing Secure Authorization             OAuth 2.1 profile for A2A.
 2026           across A2A and MCP, Hitachi authors
                on the AAIF blog

 May 25,        How we contain Claude, Anthropic           Sandboxing, credentials, egress
 2026           Engineering                                lessons. Primary source.

 Feb 20,        OWASP Top 10 for Agentic                   Secondary summary; source of the
 2026           Applications lessons, Auth0                least-agency, short-lived-token and
                                                           out-of-band-consent guidance. The
                                                           ten risk names were checked against
                                                           the OWASP original below.


Primary: OWASP Top 10 for Agentic Applications for 2026, OWASP GenAI Security Project,
Dec 9, 2025. The full PDF (version 2026, dated December 2025) was read on the second
pass: it confirms ASI03 (delegation chains, per-task credentials, human approval for
irreversible actions) and ASI07 (signed messages, mutual authentication, replay
protection, typed schemas). "Least agency" appears in its leaders' letter as an extension
of least privilege.

Search hits seen but not read: an IETF draft on agent authorization (draft-fane-opena2a-
aap-02, Sep 2026), The Model Knows Better (medical multi-agent injection, Oct 2026),
SecOPD (Aug 2026), and Adaptive Attacks Expose Superficial Defenses (Jun 2026).




                                                                                                  12 / 15
GitHub repositories (star counts from GitHub search on 2026-12-09;
descriptions only, code not reviewed)

 Repo                        Stars    Last       What it is
                                      push

 bytedance/deer-flow         86,280   2026-12-   Long-horizon agent harness with
                                      09         sandboxing; a reference for how a
                                                 large harness isolates execution

 BerriAI/litellm             64,774   2026-12-   AI gateway; a central policy point for
                                      09         model calls

 codewhale-hq/Codewhale      41,230   2026-12-   Rust coding agent with multi-agent
                                      08         fleet

 mksglu/context-mode         35,161   2026-12-   Keeps tool output out of the model
                                      08         context (sandboxed), relevant to
                                                 context isolation

 trycua/cua                  35,147   2026-12-   Computer-use agent drivers and
                                      09         cross-OS sandboxes

 ComposioHQ/composio         31,512   2026-12-   Toolkits with auth and sandbox
                                      09

 NVIDIA/SkillSpector         29,224   2026-12-   Security scanner for agent skills
                                      04

 wasmerio/wasmer             21,282   2026-12-   WebAssembly runtime marketed for
                                      04         agent sandboxes

 opensandbox-                18,262   2026-12-   Sandbox runtime for agents
 group/OpenSandbox                    09

 Portkey-AI/gateway          13,492   2026-11-   Gateway with 50+ guardrails
                                      20

 Tencent/AI-Infra-Guard      7,911    2026-12-   Red-teaming platform covering
                                      09         agent, skill and MCP scans

 guardrails-ai/guardrails    7,676    2026-12-   Output validation. Filter-class
                                      08         defense, see findings

 NVIDIA-NeMo/Guardrails      7,665    2026-12-   Programmable guardrails
                                      08



                                                                                      13 / 15
 Repo                             Stars   Last            What it is
                                          push

 snyk/agent-scan                  3,330   2026-12-        Scanner for agents, MCP servers
                                          08              and skills

 protectai/llm-guard              3,227   2026-07-        Input/output scanners. Filter-class
                                          08              defense, last push Jul 2026

 pipelab-org/pipelock             1,047   2026-12-        Agent firewall for MCP and egress,
                                          08              closest to the egress-proxy pattern


Added after the rate limit cleared:


 Repo                                            Stars      Last       What it is
                                                            push

 a2aproject/A2A                                  26,895     2026-      Agent2Agent protocol
                                                            12-09      spec; the authorization
                                                                       gaps discussed above
                                                                       apply here

 NVIDIA/garak                                    10,361     2026-      LLM vulnerability
                                                            12-07      scanner for red-
                                                                       teaming

 modelcontextprotocol/modelcontextprotocol       9,872      2026-      MCP spec, including its
                                                            12-08      OAuth authorization
                                                                       profile

 containers/bubblewrap                           9,785      2026-      Unprivileged Linux
                                                            11-25      sandbox; used by
                                                                       Claude Code on Linux
                                                                       per Anthropic

 meta-llama/PurpleLlama                          4,508      2026-      Meta's LLM security
                                                            12-08      tools and benchmarks

 ethz-spylab/agentdojo                           1,115      2026-      Attack and defense
                                                            06-02      benchmark behind
                                                                       much of the cited
                                                                       research




                                                                                                 14 / 15
 Repo                                          Stars    Last      What it is
                                                        push

 google-research/camel-prompt-injection        443      2025-     Reference code for
                                                        06-20     CaMeL. Few stars and
                                                                  no push since Jun 2025,
                                                                  so the strongest
                                                                  defense here has little
                                                                  tooling adoption


Also checked: [gvisor/gvisor](https://github.com/gvisor/gvisor) has 20,263 stars (last
push 2026-12-09). The Anthropic sandbox runtime repository (anthropic-
experimental/sandbox-runtime) did not appear in GitHub repository search under that
name, so I have no count for it, although the Anthropic post says the runtime is open-
sourced.


Direct links: papers (arXiv abstract pages)
   2609.22949 Beyond Single-Model Injection (Sep 2026)
   2610.05640 Can CaMeLs Talk? (Oct 2026)
   2611.11506 On the Relative Security of Prompt Injection (late 2026)
   2611.07050 Authorization Propagation in A2A Systems (2026)
   2611.11861 Scaling Adaptive Prompt Injection Attacks with Agent Swarms (fall 2026)
   2601.09923 CaMeLs Can Use Computers Too (Jan 2026, rev. Jun 2026)
   2510.09023 The Attacker Moves Second (Oct 2025)
   2506.08837 Design Patterns for Securing LLM Agents (Jun 2025)
   Original CaMeL paper, 2503.18813 (Mar 2025), seen in search results and not read; its
   reference code is google-research/camel-prompt-injection

The abstract-page URLs are built from the arXiv IDs of the PDF or HTML pages I opened,
and I have not opened each abstract page itself.

Note that most high-star repositories are scanners, gateways or sandboxes; none of the
ones listed implements multi-agent taint tracking of the multi-CaMeL kind. Star count
measures popularity, not security quality.




                                                                                         15 / 15
