# Chapter 12: Observability and Field Operations

After deployment, the FDE team must understand how the system behaves at the customer site, keep it under control, and demonstrate its value over time. Customer environments typically span legacy systems, cloud services, third-party interfaces, manual processes, and organizational boundaries. A failure may stem from a code defect, data drift, a capacity miscalculation, a permissions change, an external dependency, a release window, or operator error. Without observability, the team can only guess during an incident. Without operating procedures, service continuity depends on what a few experts remember.

Observability can draw on telemetry signals such as metrics, logs, and traces, as described by [OpenTelemetry](https://opentelemetry.io/docs/concepts/observability-primer/). For reliability management, see [Google SRE](https://sre.google/sre-book/service-level-objectives/) on SLIs, SLOs, and error budgets. Field operations follow a sequence. First, clarify business commitments. Then define SLIs and SLOs, design telemetry, organize alerting and incident response around that telemetry, document concrete actions in runbooks, and finally use operational metrics to demonstrate value. This chapter covers telemetry before SLOs so that readers first see the questions telemetry must answer. In practice, still work backward from business commitments and SLOs.

The figure below shows how the sections relate. Their numbers do not fully match the order of implementation.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryBorderColor": "#A8A8A8", "primaryTextColor": "#161616", "lineColor": "#8D8D8D", "edgeLabelBackground": "#FFFFFF", "clusterBkg": "#F7F8FA", "clusterBorder": "#DDE1E6", "titleColor": "#525252"}, "flowchart": {"curve": "basis", "nodeSpacing": 36, "rankSpacing": 46, "padding": 14, "wrappingWidth": 300}}}%%
flowchart TB
    accTitle: How the sections of Chapter 12 fit together
    accDescr: Business commitments become the SLIs and SLOs in 12.2, which determine the telemetry in 12.1. Telemetry has two everyday uses. Anomalies go to alerting and incident response in 12.3, handled with the runbooks in 12.4, and usage data feeds the cost attribution in 12.6. Both feed the evidence of value in 12.5, which leads back to the business commitments.
    P(["Business commitments"])
    S("`**12.2 SLIs and SLOs**
    Measurable targets, error budgets`")
    T("`**12.1 Telemetry**
    Metrics, logs, traces`")
    I("`**12.3 Alerts and incidents**
    Severity, mitigation, review`")
    R("`**12.4 Runbooks**
    Response steps by symptom`")
    C("`**12.6 Cost attribution**
    Tenant, feature, model`")
    V("`**12.5 Evidence of value**
    Same measures as the baseline`")
    P --> S
    S -->|Decides what to collect| T
    T -->|Anomaly found| I
    I --> R
    T -->|Usage data| C
    R --> V
    C --> V
    V -->|Revisit commitments| P
```

The chapter covers, in order, the design of metrics, logs, traces, and observability fields for agents and GenAI; SLIs, SLOs, and error budgets; alerting, on-call coverage, and incident response; runbooks; the use of DORA metrics, SLOs, and business KPIs as evidence of value; and token cost observability and attribution across tenants.
