# 第十五章：组织能力与职业发展

如果每次救火都靠同一位工程师，而同类事故没有减少，组织就还没有真正具备 FDE 能力。要把个人经验变成组织能力，需要可复核的能力标准、有梯队的培养机制、清楚的职业边界，以及把现场经验转成产品的通道。

各节的关系如下图：15.1 至 15.3 决定谁去现场、按什么边界工作，15.4 和 15.5 把现场经验分别沉淀到产品和个人成长中。

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryBorderColor": "#A8A8A8", "primaryTextColor": "#161616", "lineColor": "#8D8D8D", "edgeLabelBackground": "#FFFFFF", "clusterBkg": "#F7F8FA", "clusterBorder": "#DDE1E6", "titleColor": "#525252"}, "flowchart": {"curve": "basis", "nodeSpacing": 36, "rankSpacing": 46, "padding": 14, "wrappingWidth": 200}}}%%
flowchart TB
    accTitle: 个人经验转为组织能力的路径
    accDescr: 能力模型给出招聘与培养的标准，招聘与培养为客户现场交付提供人员，伦理与边界约束现场行为。现场交付的经验分两路沉淀：一路经产品组织变成模板和平台能力，再支持下一次交付；一路成为个人成长的证据，使工程师承担更大的责任。
    A("`**15.1 能力模型**
    可复核的标准`")
    B("`**15.2 招聘与培养**
    场景面试、分级培养`")
    C("`**15.3 伦理与边界**
    权限、复核与升级`")
    F("`**客户现场交付**
    从发现问题到客户接管`")
    D("`**15.4 产品组织**
    模板与平台能力`")
    E("`**15.5 职业路径**
    更大的责任范围`")
    A -->|"选人与带人的依据"| B
    B -->|"输送工程师"| F
    C -->|"约束现场行为"| F
    F -->|"共性需求"| D
    F -->|"成长证据"| E
    D -->|"支持下一次交付"| F
    class F bluekey
    classDef bluekey fill:#D0E2FF,stroke:#0F62FE,color:#161616,stroke-width:2px
```

本章先从岗位职责归纳 FDE 能力模型，再讨论招聘、培养与梯队，以及现场伦理与专业边界，接着说明怎样从项目制转向产品组织，最后讨论个人的职业路径与成长方法。
