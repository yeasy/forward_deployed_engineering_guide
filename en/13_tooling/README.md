# Chapter 13: The Tool Ecosystem and Platform Engineering

If every project rebuilds its own repositories, pipelines, alerts, and permissions, delivery speed and quality depend on which engineers happen to be on site. A platform turns this repeated work into an organizational capability. The right practice becomes the easiest one, high-risk actions go through auditable processes, and teams still make their own technology choices.

The chapter has five sections, one for each capability, with common open-source tools as examples:

- **Developer portals** show where a system is, who owns it, and how to connect to it. [Backstage Software Catalog](https://backstage.io/docs/features/software-catalog/) is one example.
- **Delivery platforms** package proven practices as templates and pipeline modules. [Dagger](https://docs.dagger.io/) is one example.
- **Workflow and data orchestration** makes long-running tasks recoverable and data traceable. [Temporal](https://docs.temporal.io/) handles durable execution, [Airflow](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/overview.html) centers on task DAGs, and [Dagster](https://docs.dagster.io/) centers on data assets.
- **AI engineering toolchains** connect context, agent orchestration, compute, and the model lifecycle. Examples are [LlamaIndex](https://developers.llamaindex.ai/python/framework/), [LangGraph](https://docs.langchain.com/oss/python/langgraph/persistence), [Ray](https://docs.ray.io/en/latest/ray-overview/index.html), and [MLflow](https://mlflow.org/docs/latest/ml/tracking/).
- **Platform governance** sets the line between self-service and approval and keeps audit evidence. [Open Policy Agent](https://www.openpolicyagent.org/docs) is one example.

```mermaid
flowchart LR
    A["Developer portal"] --> B["Service catalog and documentation"]
    B --> C["Template-based delivery"]
    C --> D["Workflow and data orchestration"]
    D --> E["AI engineering toolchain"]
    E --> F["Governance, auditing, and self-service"]
    F --> A
```

This chapter does not repeat the engineering details of earlier ones. Chapter 6 covers pipeline design, quality gates, releases, and rollback. Here the question is how to package them as templates, modules, and self-service interfaces. Chapter 7 covers data quality, lineage, and data products. Here the question is how data capabilities connect to a common portal, access controls, and orchestration. Chapter 10 covers the LLMOps feedback loop. Here the question is how to replicate it across an organization: who maintains the templates, who approves high-risk actions, and what evidence goes into the catalog and audits.
