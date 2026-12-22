# Chapter 10: Model Evaluation and LLMOps

Once a language model application reaches a customer site, the team needs to know when its answers are reliable, why performance has declined, what a change affected, and how to reproduce a production failure. Unit tests, integration tests, and monitoring still matter. LLM systems also have to account for variable output, prompt changes, changes in retrieval sources, side effects of tool calls, model upgrades, and revised security policies. LLMOps gives teams a way to measure, trace, replay, and govern these changes.

Evaluation sets must draw on real tasks, failure cases, and business acceptance criteria, not just general-purpose leaderboards, and they need continuous maintenance. OpenAI's [evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices) recommend running evaluations on every change and adding new cases of nondeterminism found in production. This chapter first builds evaluation sets and acceptance criteria, then evaluates prompts, retrieval, and tool calls layer by layer. It goes on to use traces to manage cost and latency, red teaming to test security boundaries, and versioning, replay, and tiered gates to prevent regressions.

```mermaid
flowchart LR
    A["Real tasks and failure cases"] --> B["Evaluation set"]
    B --> C["Acceptance criteria"]
    C --> D["Offline evaluation"]
    D --> E["Release gate"]
    E --> F["Tracing and monitoring"]
    F --> G["Issue replay"]
    G --> B
```

By the end of this chapter, readers should be able to define an evaluation set, acceptance thresholds, prompt and retrieval evaluations, tool call checks, trace fields, cost and latency metrics, security red-team cases, version replay procedures, and regression gates for an LLM application.
