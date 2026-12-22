# 第十三章：工具生态与平台化

如果每个项目都重新搭建仓库、流水线、告警和权限，交付速度和质量就取决于哪几位工程师在场。平台化把这些重复工作沉淀为组织能力：正确的做法成为最省力的路径，高风险动作进入可审计的流程，技术选择仍由团队决定。

本章按能力分五节，每类能力举出常见的开源工具：

- **开发者门户**回答系统在哪里、谁负责、如何接入，例如 [Backstage 软件目录](https://backstage.io/docs/features/software-catalog/)。
- **交付平台**把成熟做法固化为模板和流水线模块，例如 [Dagger](https://docs.dagger.io/)。
- **工作流与数据编排**让长周期任务可恢复、数据可追溯：[Temporal](https://docs.temporal.io/) 负责持久执行，[Airflow](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/overview.html) 以任务 DAG 为中心，[Dagster](https://docs.dagster.io/) 以数据资产为中心。
- **AI 工程工具链**连接上下文、Agent 编排、计算和模型生命周期，例如 [LlamaIndex](https://developers.llamaindex.ai/python/framework/)、[LangGraph](https://docs.langchain.com/oss/python/langgraph/persistence)、[Ray](https://docs.ray.io/en/latest/ray-overview/index.html) 与 [MLflow](https://mlflow.org/docs/latest/ml/tracking/)。
- **平台治理**划定自助与审批的边界，并保留审计证据，例如 [Open Policy Agent](https://www.openpolicyagent.org/docs)。

```mermaid
flowchart LR
    A["开发者门户"] --> B["服务目录与文档"]
    B --> C["模板化交付"]
    C --> D["工作流与数据编排"]
    D --> E["AI 工程工具链"]
    E --> F["治理、审计与自助"]
    F --> A
```

本章不重复前面几章的工程细节：第 6 章讲流水线设计、质量门禁、发布和回滚，这里讲如何把它们封装为模板、模块和自助入口；第 7 章讲数据质量、血缘和数据产品，这里只讲数据能力如何接入统一的门户、权限和编排；第 10 章讲 LLMOps 闭环，这里讲如何在组织内复制它，包括谁维护模板、谁审批高风险动作、哪些证据进入目录和审计。
