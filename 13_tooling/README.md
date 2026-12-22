# 第十三章：工具生态与平台化

如果每个项目都重新搭建仓库、流水线、告警和权限，交付速度和质量就取决于哪几位工程师在场。平台化把这些重复工作沉淀为组织能力：正确的做法成为最省力的路径，高风险动作进入可审计的流程，技术选择仍由团队决定。

本章按能力分五节，每类能力举出常见的开源工具：

- **开发者门户**回答系统在哪里、谁负责、如何接入，例如 [Backstage 软件目录](https://backstage.io/docs/features/software-catalog/)。
- **交付平台**把成熟做法固化为模板和流水线模块，例如 [Dagger](https://docs.dagger.io/)。
- **工作流与数据编排**让长周期任务可恢复、数据可追溯：[Temporal](https://docs.temporal.io/) 负责持久执行，[Airflow](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/overview.html) 以任务 DAG 为中心，[Dagster](https://docs.dagster.io/) 以数据资产为中心。
- **AI 工程工具链**连接上下文、Agent 编排、计算和模型生命周期，例如 [LlamaIndex](https://developers.llamaindex.ai/python/framework/)、[LangGraph](https://docs.langchain.com/oss/python/langgraph/persistence)、[Ray](https://docs.ray.io/en/latest/ray-overview/index.html) 与 [MLflow](https://mlflow.org/docs/latest/ml/tracking/)。
- **平台治理**划定自助与审批的边界，并保留审计证据，例如 [Open Policy Agent](https://www.openpolicyagent.org/docs)。

五类能力按下图配合：请求从门户进入，经治理策略放行或审批后，调用三类工程能力；运行状态和证据再回到服务目录。

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryBorderColor": "#A8A8A8", "primaryTextColor": "#161616", "lineColor": "#8D8D8D", "edgeLabelBackground": "#FFFFFF", "clusterBkg": "#F7F8FA", "clusterBorder": "#DDE1E6", "titleColor": "#525252"}, "flowchart": {"curve": "basis", "nodeSpacing": 36, "rankSpacing": 46, "padding": 14, "wrappingWidth": 200}}}%%
flowchart TB
    accTitle: 五类平台能力的配合关系
    accDescr: 交付团队从开发者门户查找服务并发起自助请求，请求经平台治理放行或审批后，调用交付平台、工作流与数据编排、AI 工程工具链三类工程能力，运行状态和审计证据再写回门户的服务目录。
    T(["交付团队"])
    P("`**13.1 开发者门户**
    服务目录与自助入口`")
    G("`**13.5 平台治理**
    策略、审批与审计`")
    subgraph CAP["三类工程能力"]
        direction LR
        D("`**13.2 交付平台**
        模板与流水线模块`")
        W("`**13.3 工作流与数据编排**
        流程状态与数据资产`")
        A("`**13.4 AI 工程工具链**
        上下文、编排与模型`")
        D ~~~ W ~~~ A
    end
    T -->|"查找服务"| P
    P -->|"自助请求"| G
    G -->|"放行或审批后调用"| CAP
    CAP -->|"状态与证据"| P
```

本章不重复前面几章的工程细节：第 6 章讲流水线设计、质量门禁、发布和回滚，这里讲如何把它们封装为模板、模块和自助入口；第 7 章讲数据质量、血缘和数据产品，这里只讲数据能力如何接入统一的门户、权限和编排；第 10 章讲 LLMOps 闭环，这里讲如何在组织内复制它，包括谁维护模板、谁审批高风险动作、哪些证据进入目录和审计。
