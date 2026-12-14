# 02. What separate services cost compared with one process

Date: 2026-12-11. Round R-C. Labels as in [01](01-prior-art-contracts-integration-consistency.md). Read depth: fetch-tool summaries, not full text.

## 1. Evidence
- **Fowler, MonolithFirst** [E M, opinion from long practice, summary]. "Almost all the successful microservice stories have started with a monolith that got too big and was broken up." "Even experienced architects working in familiar domains have great difficulty getting boundaries right at the beginning." "Any refactoring of functionality between services is much harder than it is in a monolith." Companion: "Microservice Premium" (not re-read): the extra cost is only worth paying above a complexity threshold.
- **Segment, "Goodbye Microservices" (2018)** [E M, first-hand engineering report, summary]. 140+ destination services were folded into one. Costs that drove it: shared-library version drift across repositories (engineers updated one service and left the rest), operational overhead that grew per service ("We were literally losing sleep over it"), and tests that failed across services. Gains after merging: one version of each dependency, a full test suite that dropped from up to an hour to milliseconds with recorded traffic, shared-library improvements up from 32 to 46 in a year. What they gave up: fault isolation (one crash takes down every destination), cache locality, and safe isolated upgrades.
- **Prime Video monitoring service (InfoQ, 2023)** [E M, report of the team's own write-up; 90% figure not independently verified]. A distributed design with an orchestrator making several state transitions per second of stream and object storage between steps was merged into one process passing data in memory; reported cost down 90%. "We realized that distributed approach wasn't bringing a lot of benefits in our specific use case." The cost came from per-step orchestration and intermediate storage, not from separation as such.
- **Anthropic Managed Agents** [E M, see 01 §2]. The counter-case: separating state, loop and execution bought recovery (a crashed harness resumes from the log), a credential boundary, and lower time to first token. The separation followed *failure and trust* lines, not feature lines.

## 2. Reading for TurboGoost [I]
| Concern | One process (pieces as modules) | Separate services |
|---|---|---|
| Context load (the leading measure) | No difference if every piece is harness-called | No difference if every piece is harness-called. Separation neither adds nor removes model tokens; agent-exposed tools do |
| Atomic check-and-act | A local transaction | Needs conditional writes and fencing in the record store, specified per act point |
| Dual writes (record plus event) | One transaction | Needs the outbox rule or events derived from the store's log |
| Partial failure | A failed call is a bug | A normal event; every boundary needs a fail-closed or fail-open rule and an "absent" behaviour |
| Version skew between pieces | None | Contract and schema compatibility rules, or lockstep deploys (the distributed-monolith failure Segment describes) |
| Trust boundary (agent cannot tamper with gates) | Weak: a process the agent can influence holds the gate | Strong: Integration, Promotion and Enforcement run where the agent process cannot write, which the agreements already require [A §9 P10, skeleton D14] |
| Independent replacement (for example the base harness) | Requires a clean module port anyway | Natural |
| Operating burden for one owner | Low | Grows per service (Segment) |
| Getting boundaries right early | Cheap to move a boundary | Expensive to move (Fowler) |

The strongest reason to separate is the **trust boundary**, and it already cuts the system in about three places: what the agent process can reach (orchestration, runtime), what it cannot (gates, authority, protected records, enforcement), and the human channel. Feature-level separation beyond that buys independent shipping at a cost that, by the Segment and Fowler evidence, is high for a single owner and early boundaries. Contracts defined at piece granularity keep later splitting cheap without paying the premium now.

## Sources
- [Fowler, Monolith First](https://www.martinfowler.com/bliki/MonolithFirst.html); [Microservice Premium](https://martinfowler.com/bliki/MicroservicePremium.html) (not re-read)
- [Segment / Twilio, Goodbye Microservices](https://www.twilio.com/en-us/blog/developers/best-practices/goodbye-microservices)
- [InfoQ, Prime Video switched from serverless to EC2 and ECS to save costs](https://infoq.com/news/2023/05/prime-ec2-ecs-saves-costs)
- [Anthropic Engineering, Scaling Managed Agents](https://anthropic.com/engineering/managed-agents)
- [MCP client best practices (tool definitions in context, progressive discovery)](https://modelcontextprotocol.io/docs/2026-07-28/develop/clients/client-best-practices): loading every tool definition up front "wastes tokens, increases latency, and degrades model performance"; illustrative figure about 150,000 tokens of definitions against about 2,000 with on-demand discovery [E M, protocol docs; figures illustrative]. Used for the agent-exposed-surface rule.
