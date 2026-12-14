# 01. What Charcoal is and does

Labels: see [README](README.md). All of this file is **[R]** unless tagged.

## Identity and status
- `Sharper-Flow/charcoal`, public, Unlicense. Same GitHub organization as Concord, which TurboGoost's agreements identify as Jon's repository [A §1]. Charcoal's vision calls the person it quotes "the operator"; that the operator is Jon is **[I]** from the shared organization and the quoted voice, not stated in the files read.
- README: "Charcoal helps senior software engineers and coding agents prepare a repository or turn ideas into a complete specification."
- Three entry points. `/coal`: idea to confirmed requirements, acceptance criteria and design. `/sear`: the same engine entered mid-conversation, extracting what the conversation already settled. `/charcoal`: repository agent-infrastructure setup, **still in design** (README).
- Hosts: `/coal` and `/sear` "run on OpenCode v2 CLI. The `/coal` and `/sear` Claude Code entries follow the documented skill and hook mechanisms, but have not been run there" (README).
- Built under Concord governance: `.concord/law/` holds specs and decisions CHD-0001 to CHD-0009; `.concord/docs/` holds the vision and research (README "Repository layout"). The vision says "Charcoal must not require Concord; Concord governs Charcoal's own development only."
- Form (CHD-0004): methods as shared Markdown skills; one stdio MCP server holds phase state, decisions, the concern catalogue and the confirmation gate; thin host adapters restore state after compaction. The server exposes three effect-family tools (`subject` read, `record` change, `output` publish) after a measured 23-tool surface (11,670 serialized characters) was judged too large (`.concord/docs/research/charcoal-tool-surface.md`).
- State (CHD-0007, CHD-0009): in-progress state lives in a per-user store **outside** the target repository, keyed by the repository's Git common directory; on final confirmation decisions and specifications are written into the repository and **removed from the store**, "so each fact has one home at a time".
- Outputs (CHD-0008): `requirements.md` and `design.md` per subject and one Markdown file per decision, at locations detected from the repository or defaults, each carrying an ownership marker; writes only through the server after a confirmation bound to a content digest.
- Measurement (CHD-0003): measures read existing host history and outputs; "provide the tools to measure but we shouldnt need to set up local recording" (operator quote).

## The operator's own words on principles (quoted from `.concord/docs/product-vision.md`)
The vision states: "Quoted text is the operator's own words; the rest is text the operator approved." Approved 2026-11-30.
- Purpose: "The goal of this project is to provide users and coding agents with a plugin that includes scripts/hooks/engine/commands/cli or mcp/whatever is needed so the agent and user can have an optimal conversation and elicitation leading to an optimized and ideal and complete setup of all of these things for an existing codebase or for a new project, or to call it for an optimized workflow for working with an agent to fully spec and plan out an application in a way that is complete."
- What hurts now: "Agents often miss questions that should be asked or clarified during planning and instead have to ask questions during implementation. Setup knowledge is scattered. Always-loaded context with rules documents get fat. Agents have to verify facts instead of being able to trust a set knowledge base. Some key or even crucial parts of app development are skipped because the user never prompts or asks for it and the agent creates without it, like logging. Things get implemented first and then refactored into a shape they can be refactored into, instead of having a designed and thoughtful shape from the get-go. Major feature planning can stray too much towards starting to layout implementation plans before everything is fully understood and confirmed that needs to be"
- Knowledge principles: "A set of rules that deal with this problem like point instead of re-write for documentation. Gets rules down to core meaning and no fluff. Clarity through lack of noise."
- Where `/coal` ends: "Coal ends at confirmed design and requirements/acceptance criteria etc defined. Implementation planning is left to user's own agents or tools."
- Research stays with the product: "Charcoal will also ship with these research documents in the repository, so that we can continue to build on them, refine them, and use them when improving Charcoal"
- Audience: "Intend for the user audience to be senior software engineers."

## Goals with measures that bear on elicitation (agent-proposed, operator-approved 2026-11-30)
- **B. Complete specification from ideas.** "At handoff, no unresolved decision could materially change scope or behavior; critical requirements have observable acceptance checks; and remaining unknowns and their impact are named." The vision adds that the research "treats this as a sufficiency judgment, not proof against all omissions."
- **E. Respect senior engineers' time and judgment.** "Spot checks find no question the repository could answer. Decision questions include a recommendation."
- **H. Questions settled before implementation.** "Spot checks of implementation sessions find no question that planning should have settled."
- **I. Lean always-loaded context.** Always-loaded instruction text stays within a size bound the user accepted; adding a rule moves detail to an on-demand home.
- **J. No silently skipped concerns.** "Every applicable concern in Charcoal's concern list is decided or explicitly declined before planning closes."
- **K. Design before implementation.** `/coal` and `/sear` "produce no implementation plan".
- Non-goal: "Charcoal does not make hidden decisions for the user about product direction, security, spending or data."

[I] Goals H and J are Jon's TurboGoost request in measurable form: H is "up front", J is "extensive".
