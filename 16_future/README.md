# 第十六章：趋势与未来

模型和 Agent 会承担更多检索、生成、变更草拟、验证和运维辅助工作，FDE 的精力则转向问题定义、系统边界、治理证据、价值判断和组织采用。但许多新能力仍受成本、可靠性、权限、责任和组织接受度约束，不能只凭演示效果进入生产。

下图是本章六个主题的关系：两类新能力先满足三方面的生产条件，再由五个测试判断能否进入平台化路线。

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryBorderColor": "#A8A8A8", "primaryTextColor": "#161616", "lineColor": "#8D8D8D", "edgeLabelBackground": "#FFFFFF", "clusterBkg": "#F7F8FA", "clusterBorder": "#DDE1E6", "titleColor": "#525252"}, "flowchart": {"curve": "basis", "nodeSpacing": 36, "rankSpacing": 46, "padding": 14, "wrappingWidth": 200}}}%%
flowchart TB
    accTitle: 本章六个主题的关系
    accDescr: AI FDE 与多模态和机器人是两类新能力。它们进入生产前，要满足可信与合规、开源治理、成本与算力三方面的条件，再用五个测试判断长期价值，通过的才进入平台化路线。
    subgraph NEW["两类新能力"]
        direction LR
        A("`**16.1 AI FDE**
        Agent 执行可验证的子任务`")
        B("`**16.2 多模态与机器人**
        交付进入物理世界`")
        A ~~~ B
    end
    subgraph COND["三方面生产条件"]
        direction LR
        C("`**16.3 可信 AI**
        合规证据与责任主体`")
        D("`**16.4 开源生态**
        许可证与可替换边界`")
        E("`**16.6 成本与算力**
        TCO 与部署架构`")
        C ~~~ D ~~~ E
    end
    V{{"`**16.5 长期价值**
    五个测试都通过？`"}}
    Y(["进入平台化路线"])
    N("不进入平台化路线")
    NEW -->|"进入生产前要满足"| COND
    COND --> V
    V -->|"是"| Y
    V -->|"否"| N
    class N bad
    classDef bad fill:#FFF1F1,stroke:#FA4D56,color:#161616
    linkStyle 6 stroke:#FA4D56
```

本章依次讨论六个主题：AI FDE 如何改变工程分工，多模态与机器人如何把交付推进到物理世界，合规自动化与可信 AI，开源生态的机会与治理，如何用五个测试判断一项新能力的长期价值，以及推理成本与算力如何影响部署架构。

本章把两类内容分开写：已公开发布、可由官方资料核查的能力写成事实；对行业走向、角色变化和组织影响的判断写成推断，并注明适用条件。
