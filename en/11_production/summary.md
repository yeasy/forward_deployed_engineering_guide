## 11.6 Chapter Summary

The transition from prototype to production brings the biggest shift in responsibilities in an FDE project. During prototyping, the team aims to learn quickly. In production, the customer’s organization begins relying on the system to do real work. Tests, monitoring, and deployment cover only part of the transition. The team must also revisit goals, boundaries, architecture, performance, failure modes, rollout timing, operational responsibilities, and what to carry forward into the product.

This chapter draws five main conclusions. First, the prototype must answer the smallest question needed to assess risk and identify which capabilities to keep, which temporary implementations to discard, and which assumptions remain unverified. Second, architecture hardening starts with interfaces, state, and responsibilities. Configuration, prompts, data contracts, permissions, and release policies all need version control and governance. Third, define performance and scaling requirements around user experience, business process latency, and failure modes. Averages and peak results from a single load test are insufficient. Fourth, launch changes how people work. An operational handoff requires a customer owner, alert runbooks, an access process, a rollback path, and an observation window. For AI changes, use shadow mode, champion-challenger evaluation, and a handoff acceptance check for the customer owner. Fifth, retrospectives turn field evidence into reusable domain knowledge, platform components, and product capabilities.

| Stage | Key Question | Required Deliverables | Common Signs of Failure |
| --- | --- | --- | --- |
| Prototyping | Which risk are we testing? | Success criteria, evidence, list of what to keep and discard | The demo succeeds, but the team still cannot make a decision |
| Hardening | How will the system be maintained? | Interface contracts, state model, owner, SLOs | Only the original author can run it |
| Scaling | How does the system degrade under load? | Performance baseline, capacity plan, failure runbooks | Averages look good, but tail latency is out of control |
| Launch | Who takes over day-to-day operations? | Launch plan, training, alerts, rollback | The system remains usable only with ongoing hands-on FDE support |
| Reuse | How can the next delivery go faster? | Retrospective, templates, evaluation datasets, platform backlog | Lessons remain in individual team members’ memories |

Chapter 12 builds on draft SLOs and error budgets, a rollback matrix, candidate alerts, draft runbooks, eval/trace fields, access and retention policies, a cost budget, and evidence that the customer owner can take over. Use the same fields and definitions for alerting, on-call coverage, incident response, cost attribution, and evidence of business value.

Four questions determine production readiness. Can the intended users continue to use the system over time? Can the customer team run it independently? Can the team restore it quickly after a failure? Can it continue to evolve as personnel change? Only when the system meets these criteria has the prototype completed its transition to production.
