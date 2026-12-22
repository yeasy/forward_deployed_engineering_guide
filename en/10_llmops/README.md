# Chapter 10: Model Evaluation and LLMOps

Once a language model application reaches a customer site, the team needs to know when its answers are reliable, why performance has declined, what a change affected, and how to reproduce a production failure. Unit tests, integration tests, and monitoring still matter. LLM systems also have to account for variable output, prompt changes, changes in retrieval sources, side effects of tool calls, model upgrades, and revised security policies. LLMOps gives teams a way to measure, trace, replay, and govern these changes.

Evaluation sets must draw on real tasks, failure cases, and business acceptance criteria, not just general-purpose leaderboards, and they need continuous maintenance. OpenAI's [evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices) recommend running evaluations on every change and adding new cases of nondeterminism found in production. This chapter first builds evaluation sets and acceptance criteria, then evaluates prompts, retrieval, and tool calls layer by layer. It goes on to use traces to manage cost and latency, red teaming to test security boundaries, and versioning, replay, and tiered gates to prevent regressions.

The figure below shows how the sections relate. Section 10.1 sets the standard, 10.2 and 10.4 check quality and security, and 10.5 decides what can ship. The traces in 10.3 reveal production failures, which are replayed as described in 10.5 and added to the evaluation set.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryBorderColor": "#A8A8A8", "primaryTextColor": "#161616", "lineColor": "#8D8D8D", "edgeLabelBackground": "#FFFFFF", "clusterBkg": "#F7F8FA", "clusterBorder": "#DDE1E6", "titleColor": "#525252"}, "flowchart": {"curve": "basis", "nodeSpacing": 36, "rankSpacing": 46, "padding": 14, "wrappingWidth": 300}}}%%
flowchart TB
    accTitle: How the sections of Chapter 10 fit together
    accDescr: Section 10.1 builds the evaluation set and acceptance criteria from real tasks and failure cases. Layered evaluation in 10.2 and red teaming in 10.4 check each candidate, and the tiered gates in 10.5 decide whether it ships. Traces in 10.3 monitor production. Failures are replayed as described in 10.5 and added to the evaluation set.
    S(["Real tasks and failure cases"])
    A("`**10.1 Evaluation set and criteria**
    Define what counts as a pass`")
    B("`**10.2 Layered evaluation**
    Prompts, retrieval, tool calls`")
    C("`**10.4 Red teaming**
    Security of the whole system`")
    D("`**10.5 Tiered gates**
    Decide what can ship`")
    E("`**10.3 Tracing**
    Quality, cost, latency`")
    F("`**10.5 Replay**
    Reproduce production failures`")
    S --> A
    A --> B
    A --> C
    B --> D
    C --> D
    D -->|Release| E
    E -->|Failure found| F
    F -->|Add cases| A
```

By the end of this chapter, readers should be able to define an evaluation set, acceptance thresholds, prompt and retrieval evaluations, tool call checks, trace fields, cost and latency metrics, security red-team cases, version replay procedures, and regression gates for an LLM application.
