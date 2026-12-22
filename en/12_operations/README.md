# Chapter 12: Observability and Field Operations

After deployment, the FDE team must understand how the system behaves at the customer site, keep it under control, and demonstrate its value over time. Customer environments typically span legacy systems, cloud services, third-party interfaces, manual processes, and organizational boundaries. A failure may stem from a code defect, data drift, a capacity miscalculation, a permissions change, an external dependency, a release window, or operator error. Without observability, the team can only guess during an incident. Without operating procedures, service continuity depends on what a few experts remember.

Observability can draw on telemetry signals such as metrics, logs, and traces, as described by [OpenTelemetry](https://opentelemetry.io/docs/concepts/observability-primer/). For reliability management, see [Google SRE](https://sre.google/sre-book/service-level-objectives/) on SLIs, SLOs, and error budgets. Field operations follow a sequence. First, clarify business commitments. Then define SLIs and SLOs, design telemetry, organize alerting and incident response around that telemetry, document concrete actions in runbooks, and finally use operational metrics to demonstrate value. This chapter covers telemetry before SLOs so that readers first see the questions telemetry must answer. In practice, still work backward from business commitments and SLOs.

```mermaid
flowchart LR
    A["Business commitments"] --> B["SLI/SLO"]
    B --> C["Telemetry design"]
    C --> D["Alerts/incidents"]
    D --> E["Runbooks"]
    E --> F["Evidence of value"]
    F --> A
```

The chapter covers, in order, the design of metrics, logs, traces, and observability fields for agents and GenAI; SLIs, SLOs, and error budgets; alerting, on-call coverage, and incident response; runbooks; the use of DORA metrics, SLOs, and business KPIs as evidence of value; and token cost observability and attribution across tenants.
