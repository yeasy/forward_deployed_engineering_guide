# Chapter 11: From Prototype to Production System

A prototype shows that an idea may have value. A production system must be something the organization can depend on over the long term. For a forward deployed engineer (FDE), the risk is that shortcuts taken during a successful prototype become permanent. Temporary accounts stay active. Critical jobs depend on manual scripts. Prompts have no version history, and backfills leave no audit trail. Performance targets hold only for the demonstration. No one owns on-call coverage, rollback, or the handoff to the customer’s operations team.

Google’s SRE chapter on [Service Level Objectives](https://sre.google/sre-book/service-level-objectives/) starts with the service behavior users care about, then defines indicators, objectives, and error budgets. DORA’s [software delivery performance metrics](https://dora.dev/guides/dora-metrics/) track both change throughput and instability. FDEs need both perspectives. A fast service still needs an operations team that can explain its behavior, restore it after an incident, and transfer responsibility to a successor.

The figure below shows how the sections relate. The three lists from 11.1 are the starting point. The work in 11.2 and 11.3 must pass the readiness gate before the canary rollout in 11.4, and the review in 11.5 follows the customer handover.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryBorderColor": "#A8A8A8", "primaryTextColor": "#161616", "lineColor": "#8D8D8D", "edgeLabelBackground": "#FFFFFF", "clusterBkg": "#F7F8FA", "clusterBorder": "#DDE1E6", "titleColor": "#525252"}, "flowchart": {"curve": "basis", "nodeSpacing": 36, "rankSpacing": 46, "padding": 14, "wrappingWidth": 200}}}%%
flowchart TB
    accTitle: How the sections of Chapter 11 fit together
    accDescr: The prototype in 11.1 produces lists of what to keep, what to discard, and which risks remain. They feed architecture hardening in 11.2 and performance and failure design in 11.3. After the readiness gate, the canary rollout in 11.4 begins. A system that does not pass stays at its current scope or is downgraded. Once the customer owner passes handover acceptance, the review in 11.5 turns lessons into reusable capabilities for the next project.
    A("`**11.1 Prototype**
    Keep, discard, and risk lists`")
    B("`**11.2 Architecture hardening**
    Interfaces, state, ownership`")
    C("`**11.3 Performance and failure**
    Capacity, fallbacks, drills`")
    D{{"Passes the<br/>readiness gate?"}}
    E("`**11.4 Canary rollout**
    Expand, pause, or roll back`")
    F("`**11.5 Review**
    Extract reusable capabilities`")
    X("Stay at the current scope, or<br/>go read-only or internal")
    A --> B
    A --> C
    B --> D
    C --> D
    D -->|Yes| E
    D -->|No| X
    E -->|Handover accepted| F
    F -->|Next project| A
    classDef bad fill:#FFF1F1,stroke:#FA4D56,color:#161616
    class X bad
    linkStyle 5 stroke:#FA4D56
```

Launch marks the start of an operational handoff. This chapter explains which prototype components to discard or retain, how to assess readiness and harden the architecture, and how to test performance, scaling, and recovery. It also covers user rollout, the handoff to operations, and the features worth carrying forward to future deployments.
