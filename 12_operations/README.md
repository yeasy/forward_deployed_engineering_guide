# 第十二章：可观测性与现场运维

系统部署到现场之后，FDE 团队还要长期理解它、控制它，并证明它的价值。客户现场通常同时存在遗留系统、云服务、第三方接口、人工流程和组织边界。一次失败可能来自代码缺陷，也可能来自数据漂移、容量误判、权限变更、外部依赖、发布窗口或操作失误。没有可观测性，团队只能在事故中猜测；没有运行机制，服务只能靠少数专家的记忆维持。

可观测性建立在指标、日志和链路追踪等遥测信号之上，可参考 [OpenTelemetry](https://opentelemetry.io/docs/concepts/observability-primer/)；可靠性管理可参考 [Google SRE](https://sre.google/sre-book/service-level-objectives/) 对 SLI、SLO 和错误预算的论述。现场运维的顺序是：先明确业务承诺，再定义 SLI/SLO，据此设计遥测，用遥测组织告警和事故响应，把处置动作写进运行手册，最后用运营指标证明价值。本章先讲遥测、后讲 SLO，是为了让读者先看到遥测要回答的问题；实施时仍应从业务承诺和 SLO 反推遥测。

各节的关系如下图，节号与实施顺序不完全一致。

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryBorderColor": "#A8A8A8", "primaryTextColor": "#161616", "lineColor": "#8D8D8D", "edgeLabelBackground": "#FFFFFF", "clusterBkg": "#F7F8FA", "clusterBorder": "#DDE1E6", "titleColor": "#525252"}, "flowchart": {"curve": "basis", "nodeSpacing": 36, "rankSpacing": 46, "padding": 14, "wrappingWidth": 200}}}%%
flowchart TB
    accTitle: 第十二章各节的关系
    accDescr: 业务承诺先转化为 12.2 的 SLI 和 SLO，再据此设计 12.1 的遥测。遥测有两类日常用途，发现异常时进入 12.3 的告警与事件响应，并按 12.4 的运行手册处置；同时用于 12.6 的成本归因。可靠性和成本结果汇入 12.5 的价值证明，再回到业务承诺。
    P(["业务承诺"])
    S("`**12.2 SLI/SLO**
    可计算的目标与错误预算`")
    T("`**12.1 遥测**
    指标、日志与链路追踪`")
    I("`**12.3 告警与事件响应**
    分级、止血与复盘`")
    R("`**12.4 运行手册**
    按症状写明处置步骤`")
    C("`**12.6 成本归因**
    租户、功能与模型`")
    V("`**12.5 价值证明**
    与上线前基线同口径比较`")
    P --> S
    S -->|决定采集什么| T
    T -->|发现异常| I
    I --> R
    T -->|核算用量| C
    R --> V
    C --> V
    V -->|复核承诺| P
```

本章依次讲：指标、日志、追踪和 Agent/GenAI 观测字段的设计，SLI/SLO 与错误预算，告警、值班和事件响应，运行手册，如何用 DORA 指标、SLO 和业务 KPI 证明价值，以及 token 成本的观测与多租户归因。
