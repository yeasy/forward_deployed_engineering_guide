# Chapter 13: The Tool Ecosystem and Platform Engineering

If every project rebuilds its own repositories, pipelines, alerts, and permissions, delivery speed and quality depend on which engineers happen to be on site. A platform turns this repeated work into an organizational capability. The right practice becomes the easiest one, high-risk actions go through auditable processes, and teams still make their own technology choices.

The chapter has five sections, one for each capability, with common open-source tools as examples:

- **Developer portals** show where a system is, who owns it, and how to connect to it. [Backstage Software Catalog](https://backstage.io/docs/features/software-catalog/) is one example.
- **Delivery platforms** package proven practices as templates and pipeline modules. [Dagger](https://docs.dagger.io/) is one example.
- **Workflow and data orchestration** makes long-running tasks recoverable and data traceable. [Temporal](https://docs.temporal.io/) handles durable execution, [Airflow](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/overview.html) centers on task DAGs, and [Dagster](https://docs.dagster.io/) centers on data assets.
- **AI engineering toolchains** connect context, agent orchestration, compute, and the model lifecycle. Examples are [LlamaIndex](https://developers.llamaindex.ai/python/framework/), [LangGraph](https://docs.langchain.com/oss/python/langgraph/persistence), [Ray](https://docs.ray.io/en/latest/ray-overview/index.html), and [MLflow](https://mlflow.org/docs/latest/ml/tracking/).
- **Platform governance** sets the line between self-service and approval and keeps audit evidence. [Open Policy Agent](https://www.openpolicyagent.org/docs) is one example.

The figure below shows how the five capabilities work together. Requests enter through the portal and, once governance policy allows or approves them, call one of three engineering capabilities. Status and evidence then flow back to the service catalog.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryBorderColor": "#A8A8A8", "primaryTextColor": "#161616", "lineColor": "#8D8D8D", "edgeLabelBackground": "#FFFFFF", "clusterBkg": "#F7F8FA", "clusterBorder": "#DDE1E6", "titleColor": "#525252"}, "flowchart": {"curve": "basis", "nodeSpacing": 36, "rankSpacing": 46, "padding": 14, "wrappingWidth": 200}}}%%
flowchart TB
    accTitle: How the five platform capabilities work together
    accDescr: Delivery teams find services and submit self-service requests in the developer portal. After platform governance allows or approves a request, it calls one of three engineering capabilities: the delivery platform, workflow and data orchestration, or the AI engineering toolchain. Status and audit evidence flow back to the service catalog in the portal.
    T(["Delivery team"])
    P("`**13.1 Developer portal**
    Catalog and self-service`")
    G("`**13.5 Platform governance**
    Policy, approval, audit`")
    subgraph CAP["Three engineering capabilities"]
        direction LR
        D("`**13.2 Delivery platform**
        Templates and
        pipeline modules`")
        W("`**13.3 Orchestration**
        Workflow state and
        data assets`")
        A("`**13.4 AI toolchain**
        Context, agents,
        and models`")
        D ~~~ W ~~~ A
    end
    T -->|"Find services"| P
    P -->|"Self-service request"| G
    G -->|"Allowed or approved"| CAP
    CAP -->|"Status and evidence"| P
```

This chapter does not repeat the engineering details of earlier ones. Chapter 6 covers pipeline design, quality gates, releases, and rollback. Here the question is how to package them as templates, modules, and self-service interfaces. Chapter 7 covers data quality, lineage, and data products. Here the question is how data capabilities connect to a common portal, access controls, and orchestration. Chapter 10 covers the LLMOps feedback loop. Here the question is how to replicate it across an organization: who maintains the templates, who approves high-risk actions, and what evidence goes into the catalog and audits.
