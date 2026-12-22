## 11.6 Chapter Summary

**A system is ready for production when its intended users can keep using it, the customer team can run it independently, it can recover quickly from failure, and it can keep evolving as people change.**

- **Prototype.** Answer only the smallest risk question. At acceptance, separate the capabilities to keep, the temporary implementations to discard, and the assumptions still unverified.
- **Architecture hardening.** Start with interfaces, state, and responsibilities. Put configuration, prompts, data contracts, permissions, and release plans under version control. Every readiness gate needs evidence and a defined response when it is not met.
- **Performance and failure.** Define metrics around user experience and business latency. Averages and load test peaks are not enough. Before launch, list failure modes, degradation options, and the conditions for human takeover.
- **Launch and handoff.** Launch changes how people work, so write down the conditions for expanding, pausing, and rolling back in advance. Run AI changes in shadow mode before a controlled switch. The canary rollout ends only when the customer owner passes the handoff acceptance check.
- **Retrospectives and reuse.** Sort field evidence into delivery records, the domain knowledge base, and the product roadmap. Productize only capabilities that hold across use cases.

| Stage | Key Question | Required Deliverables | Common Signs of Failure |
| --- | --- | --- | --- |
| Prototyping | Which risk are we testing? | Success criteria, evidence, list of what to keep and discard | The demo succeeds, but the team still cannot make a decision |
| Hardening | How will the system be maintained? | Interface contracts, state model, owner, SLOs | Only the original author can run it |
| Scaling | How does the system degrade under load? | Performance baseline, capacity plan, failure runbooks | Averages look good, but tail latency is out of control |
| Launch | Who takes over day-to-day operations? | Launch plan, training, alerts, rollback | The system remains usable only with ongoing hands-on FDE support |
| Reuse | How can the next delivery go faster? | Retrospective, templates, evaluation datasets, platform backlog | Lessons remain in individual team members’ memories |

Chapter 12 builds on draft SLOs and error budgets, a rollback matrix, candidate alerts, draft runbooks, eval/trace fields, access and retention policies, a cost budget, and evidence that the customer owner can take over. It uses the same fields for alerting, on-call coverage, incident response, cost attribution, and evidence of business value.
