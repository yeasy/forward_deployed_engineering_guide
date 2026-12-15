# Chapter 10: Model Evaluation and LLMOps

Once a language model application reaches a customer site, the team needs to know when its answers are reliable, why performance has declined, what a change affected, and how to reproduce a production failure. Unit tests, integration tests, and monitoring still matter. LLM systems also have to account for variable output, prompt drift, changes in retrieval sources, side effects of tool calls, model upgrades, and revised security policies. LLMOps gives teams a way to measure, trace, replay, and govern these changes.

This chapter examines how FDEs establish model evaluation and operational governance at customer sites. Evaluation sets must draw on real tasks, failure cases, and business acceptance criteria. General-purpose leaderboards alone are insufficient. OpenAI's [evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices) recommend running continuous evaluations on every change and adding newly discovered sources of uncertainty in production to the evaluation set. MLflow's [GenAI dataset documentation](https://mlflow.org/docs/latest/genai/datasets/) likewise treats evaluation datasets as test suites for preventing regressions, comparing versions, and isolating problems. For FDEs, evaluation serves as the quality control plane throughout delivery.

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

By the end of this chapter, readers should be able to define an evaluation set, acceptance thresholds, prompt and retrieval evaluations, tool call checks, trace fields, cost and latency metrics, security red-team cases, version replay procedures, and regression gates for an LLM application. The goal is to make model applications as easy to deliver, audit, and review as other production systems, without relying on demos or individual experience.
