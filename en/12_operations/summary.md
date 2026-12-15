## 12.7 Chapter Summary

Observability and field operations determine whether an FDE project can sustain service after launch. Teams first translate business commitments into SLIs and SLOs, then incorporate them into metrics, logs, distributed traces, and agent and GenAI telemetry fields. Alerting, on-call duty, and incident response give teams an organized way to handle anomalies. Change risk management and runbooks make critical operations repeatable, auditable, and transferable. Operational metrics and evidence of value connect engineering work to customer outcomes.

This chapter draws six main conclusions. First, field operations follow a sequence: business commitments, SLIs and SLOs, telemetry design, alerting and incident response, runbooks, and evidence of value. Second, design telemetry by working backward from user actions and business questions. Teams must be able to correlate metrics, logs, and traces. Third, monitoring agents and GenAI requires more than tracking successful calls. Record model and prompt versions, tool call chains, input, output, reasoning, and cache token counts, human takeovers, review pass rates, and redaction boundaries. Fourth, SLOs form a reliability control system and must specify measurement windows, data sources, and error budgets. Fifth, alerts must point to actions. Incident response should restore service first, followed by a blameless postmortem and long-term fixes. Sixth, demonstrating operational value requires a baseline, consistent comparisons, DORA’s current five metrics, and an explanation of what the results mean for the business. Tool dashboards alone are insufficient.

| Capability | Key Deliverables | Signs of Failure |
| --- | --- | --- |
| Observability | Telemetry schema, dashboards, correlation IDs, agent and GenAI telemetry fields, retention policies | Plenty of metrics but no way to pinpoint the impact on users |
| SLOs | SLI and SLO definitions, error budgets, SLO alerts | A promise of “high availability” with no defined calculation |
| Incident response | On-call schedule, incident roles, status document, postmortem action items | Multiple people make uncoordinated changes directly in production |
| Runbooks | Symptom-based entry points, mitigation steps, verification methods, escalation paths | Runbooks are outdated, and only experts can follow them |
| Evidence of value | Baseline, DORA’s five metrics, combined SLO and business KPI view, governance reports | Reports count launches but omit customer outcomes |
| Cost governance | Token and tool cost schema, tenant and feature attribution, budget alerts, bill reconciliation | Cost anomalies surface only at month-end, and no one can explain who is consuming the budget |

This chapter provides the platform requirements for Chapter 13: a unified telemetry schema, SLO definition cards, alert and runbook templates, cost attribution fields, a trace data governance contract, incident postmortem artifacts, and evidence that the customer owner has taken over operations. The chapter on building a platform should turn these requirements into portals, templates, workflows, and policy controls.

The technical discussion of FDE has now reached long-term operations. The following chapters explore scaling, organizational collaboration, and building lasting capabilities. They examine how to turn one successful field deployment into repeatable methods, platforms, and team practices.
