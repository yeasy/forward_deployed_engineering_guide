## 12.7 Chapter Summary

**Field operations start from business commitments. Define SLOs first, use them to design telemetry, alerts, and runbooks, and then use consistently defined data to demonstrate value and control cost.**

- **Telemetry.** Work backward from user actions and business questions, and make sure metrics, logs, and traces can be correlated. For agents and GenAI, also record model and prompt versions, tool call chains, token usage, human takeovers, review pass rates, and redaction boundaries.
- **SLOs.** Specify measurement windows, data sources, and exclusions. Use error budgets to decide when to speed up releases and when to freeze changes.
- **Alerts and incidents.** Every alert must point to an action. Restore service first, then conduct a blameless postmortem and make long-term fixes. For security incidents, preserve evidence first.
- **Runbooks.** Organize them by symptom. Spell out mitigation, rollback, verification, and escalation, and rehearse them regularly using the on-call role.
- **Evidence of value.** Use a baseline, consistent comparisons, and a business explanation. DORA’s five metrics cannot substitute for business outcomes.
- **Cost.** Record cost per request and attribute it by tenant and feature. Use the same definitions for overspending alerts and bill reconciliation.

| Capability | Key Deliverables | Signs of Failure |
| --- | --- | --- |
| Observability | Telemetry schema, dashboards, correlation IDs, agent and GenAI telemetry fields, retention policies | Plenty of metrics but no way to pinpoint the impact on users |
| SLOs | SLI and SLO definitions, error budgets, SLO alerts | A promise of “high availability” with no defined calculation |
| Incident response | On-call schedule, incident roles, status document, postmortem action items | Multiple people make uncoordinated changes directly in production |
| Runbooks | Symptom-based entry points, mitigation steps, verification methods, escalation paths | Runbooks are outdated, and only experts can follow them |
| Evidence of value | Baseline, DORA’s five metrics, combined SLO and business KPI view, governance reports | Reports count launches but omit customer outcomes |
| Cost governance | Token and tool cost schema, tenant and feature attribution, budget alerts, bill reconciliation | Cost anomalies surface only at month-end, and no one can explain who is consuming the budget |

This chapter provides the platform requirements for Chapter 13: a unified telemetry schema, SLO definition cards, alert and runbook templates, cost attribution fields, a trace data governance contract, incident postmortem artifacts, and evidence that the customer owner can take over. The chapter on platforms turns these requirements into portals, templates, workflows, and policy controls.
