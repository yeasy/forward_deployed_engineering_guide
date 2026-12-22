# 第十一章：从原型到生产系统

原型证明一件事可能有价值，生产系统则要让组织能够长期依赖它。原型成功后若没有及时收紧边界，项目最容易出问题：临时账号继续存在，手工脚本进入关键路径，提示词没有版本，数据回填没有审计，性能指标只在演示样本上成立，值班、回滚和运营交接无人负责。

Google SRE 的[服务等级目标](https://sre.google/sre-book/service-level-objectives/)一章从用户关心的服务行为出发，定义 SLI、SLO 和错误预算；DORA 的[软件交付性能指标](https://dora.dev/guides/dora-metrics/)同时衡量变更吞吐与不稳定性。FDE 需要兼顾两者：系统既要交付得快，也要在真实组织中可恢复、可解释、可交接。

各节的关系如下图：11.1 输出的三份清单是后续工作的起点，11.2 和 11.3 的结果通过准入门禁后，才能进入 11.4 的灰度上线；客户接管后，由 11.5 复盘沉淀。

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryBorderColor": "#A8A8A8", "primaryTextColor": "#161616", "lineColor": "#8D8D8D", "edgeLabelBackground": "#FFFFFF", "clusterBkg": "#F7F8FA", "clusterBorder": "#DDE1E6", "titleColor": "#525252"}, "flowchart": {"curve": "basis", "nodeSpacing": 36, "rankSpacing": 46, "padding": 14, "wrappingWidth": 200}}}%%
flowchart TB
    accTitle: 第十一章各节的关系
    accDescr: 11.1 的原型验收输出保留、丢弃和风险三份清单，作为 11.2 架构硬化和 11.3 性能与故障设计的输入。两方面都通过准入门禁后进入 11.4 灰度上线，未通过的停留在当前范围或降级。客户 Owner 通过接管验收后，11.5 复盘并沉淀可复用能力，用于下一个项目。
    A("`**11.1 原型**
    输出保留、丢弃、风险清单`")
    B("`**11.2 架构硬化**
    接口、状态与责任`")
    C("`**11.3 性能与故障**
    容量、降级与演练`")
    D{{"通过准入门禁？"}}
    E("`**11.4 灰度上线**
    扩面、暂停或回滚`")
    F("`**11.5 复盘**
    沉淀可复用能力`")
    X("停留在当前范围<br/>或降级为只读、内部使用")
    A --> B
    A --> C
    B --> D
    C --> D
    D -->|是| E
    D -->|否| X
    E -->|通过接管验收| F
    F -->|用于下一个项目| A
    classDef bad fill:#FFF1F1,stroke:#FA4D56,color:#161616
    class X bad
    linkStyle 5 stroke:#FA4D56
```

本章把上线视为责任转移的开始，依次说明：原型的哪些部分该丢弃、哪些值得保留，如何硬化架构并设置生产准入门禁，如何定义性能、伸缩和故障模式，如何完成用户上线与运营切换，以及如何把项目经验沉淀为可复用的平台资产。
