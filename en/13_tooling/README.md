# Chapter 13: The Tool Ecosystem and Platform Engineering

FDE teams can shorten delivery times by building support for recurring tasks into the platform. The tool ecosystem gives developers, data engineers, operations staff, security teams, and business teams a common set of facts, processes, and boundaries. A developer portal helps teams find a system, identify its owner, and learn how to connect to it. The delivery platform builds best practices into templates and pipelines. Workflow and data orchestration make long-running tasks recoverable and observable. The AI engineering toolchain connects models, retrieval, evaluation, and deployment in a feedback loop. Platform governance balances self-service with risk control.

Teams can organize the tool ecosystem by function. [Backstage Software Catalog](https://backstage.io/docs/features/software-catalog/) brings together service metadata, ownership information, and plugin capabilities. [Dagger](https://docs.dagger.io/) encapsulates delivery processes in reusable functions and modules written in code. [Temporal](https://docs.temporal.io/) provides durable execution so work can resume where it left off after a failure. [Airflow](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/overview.html) and [Dagster](https://docs.dagster.io/) approach orchestration through task DAGs and data assets, respectively. [LangGraph](https://docs.langchain.com/oss/python/langgraph/persistence), [LlamaIndex](https://developers.llamaindex.ai/python/framework/), [Ray](https://docs.ray.io/en/latest/ray-overview/index.html), and [MLflow](https://mlflow.org/docs/latest/ml/tracking/) cover agent orchestration, context augmentation, distributed computing, and model lifecycle management, respectively.

```mermaid
flowchart LR
    A["Developer portal"] --> B["Service catalog and documentation"]
    B --> C["Template-based delivery"]
    C --> D["Workflow and data orchestration"]
    D --> E["AI engineering toolchain"]
    E --> F["Governance, auditing, and self-service"]
    F --> A
```

This chapter covers five layers of platform engineering: developer portals and service catalogs, delivery platforms and templates, workflow and data orchestration, AI engineering toolchains, and platform governance and self-service. Its central argument is that teams retain decision-making authority. The platform makes sound decisions easy to put into practice and puts high-risk actions through auditable processes.

This chapter builds on several earlier engineering chapters. Chapter 6 covers CI/CD pipeline design, quality gates, release strategies, and rollback practices. This chapter explains how to package those practices into reusable platform templates, modules, and self-service interfaces without revisiting individual pipeline designs. Chapter 7 covers data engineering, data quality, lineage, and data products. This chapter focuses on integrating data platform capabilities with a common portal, catalog, access controls, and orchestration system. Chapter 10 covers the LLMOps feedback loop across models, evaluations, prompts, retrieval, monitoring, and costs. This chapter examines how to replicate those capabilities across an organization. Who maintains the templates? Who approves high-risk actions? What evidence goes into the catalog, audits, and governance processes?

The question this chapter addresses is “How do you turn tools into a platform?” The goal is to integrate the service catalog, delivery templates, workflow orchestration, data assets, AI toolchain, and policy governance into a common workflow so teams can reuse FDE experience across customers, teams, and projects.
