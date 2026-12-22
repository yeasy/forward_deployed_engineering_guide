# Chapter 11: From Prototype to Production System

A prototype shows that an idea may have value. A production system must be something the organization can depend on over the long term. For a forward deployed engineer (FDE), the risk is that shortcuts taken during a successful prototype become permanent. Temporary accounts stay active. Critical jobs depend on manual scripts. Prompts have no version history, and backfills leave no audit trail. Performance targets hold only for the demonstration. No one owns on-call coverage, rollback, or the handoff to the customer’s operations team.

Google’s SRE chapter on [Service Level Objectives](https://sre.google/sre-book/service-level-objectives/) starts with the service behavior users care about, then defines indicators, objectives, and error budgets. DORA’s [software delivery performance metrics](https://dora.dev/guides/dora-metrics/) track both change throughput and instability. FDEs need both perspectives. A fast service still needs an operations team that can explain its behavior, restore it after an incident, and transfer responsibility to a successor.

```mermaid
flowchart LR
    A["Validate prototype value"] --> B["Tighten boundaries"]
    B --> C["Harden the architecture"]
    C --> D["Run performance tests and failure drills"]
    D --> E["Onboard users and transition operations"]
    E --> F["Review lessons and identify reusable product capabilities"]
    F --> B
```

Launch marks the start of an operational handoff. This chapter explains which prototype components to discard or retain, how to assess readiness and harden the architecture, and how to test performance, scaling, and recovery. It also covers user rollout, the handoff to operations, and the features worth carrying forward to future deployments.
