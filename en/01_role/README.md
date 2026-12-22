# Chapter 1: The Scope of the FDE Role

Forward deployed engineering (FDE) places engineers where the customer’s work happens. They start with an important but poorly defined problem, incomplete information, legacy systems, access restrictions, and production risk. Their job is to turn that problem into a system the customer can run, monitor, govern, and reuse. The responsibility cuts across presales, consulting, implementation, and customer success, so a job title alone does not define it.

Palantir [describes FDE as a way to develop platforms and products continuously](https://www.palantir.com/docs/foundry/architecture-center/overview). Engineers get as close as possible to the problem and work with core engineering teams to turn field feedback into platform features. Other companies have adopted similar roles. OpenAI [embeds engineers in organizations working on complex problems](https://openai.com/index/openai-launches-the-deployment-company/), where they identify where AI can have the greatest impact, redesign workflows, and build systems that last. Anthropic’s job postings ask forward deployed engineers to [embed with strategic customers, deliver AI applications, and codify repeatable deployment patterns](https://job-boards.greenhouse.io/anthropic).

Titles change. Anthropic advertises both Forward Deployed and Applied AI Architect roles. Listings with Forward Deployed in the title disappeared for a time and later returned. Compare roles by responsibility rather than by title. The [verification table](../appendix/volatile_facts.md) records when this information was last checked.

This chapter examines why the role emerged, how it changes software delivery, and how forward deployed engineers work with colleagues in solutions architecture, presales, site reliability, platform engineering, professional services, and customer success. It then considers how to measure the results and recognize common failures.

The diagram shows how the sections relate. Section 1.2 is the main thread, and the antipatterns in Section 1.5 appear when boundaries slip or results go unmeasured.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryBorderColor": "#A8A8A8", "primaryTextColor": "#161616", "lineColor": "#8D8D8D", "edgeLabelBackground": "#FFFFFF", "clusterBkg": "#F7F8FA", "clusterBorder": "#DDE1E6", "titleColor": "#525252"}, "flowchart": {"curve": "basis", "nodeSpacing": 36, "rankSpacing": 46, "padding": 14, "wrappingWidth": 300}}}%%
flowchart TB
    accTitle: How the sections of Chapter 1 relate
    accDescr: Section 1.1 shows that no one owns the path from field problem to business outcome. In 1.2 the FDE enters the field and fills that gap. Section 1.3 sets the boundary with neighboring roles and 1.4 measures results. When boundaries slip or measurement is missing, the antipatterns in 1.5 appear.
    A("`**1.1 Why FDE emerged**
    No one owns the whole path to results`")
    B("`**1.2 Embedding in the field**
    Deliver the end-to-end workflow on site`")
    C("`**1.3 Division of roles**
    What the FDE owns and what others own`")
    D("`**1.4 Closing the value loop**
    Did results improve, and what proves it?`")
    E("`**1.5 Antipatterns**
    Quick wins that leave customers dependent`")
    A -->|"fill the gap"| B
    B -->|"set boundaries"| C
    B -->|"measure results"| D
    C -->|"boundaries slip"| E
    D -->|"nothing measured"| E
    classDef neutral fill:#FFFFFF,stroke:#A8A8A8,color:#161616
    classDef bluekey fill:#D0E2FF,stroke:#0F62FE,color:#161616,stroke-width:2px
    classDef bad fill:#FFF1F1,stroke:#FA4D56,color:#161616
    class A,C,D neutral
    class B bluekey
    class E bad
    linkStyle 3,4 stroke:#FA4D56
```

The role connects day-to-day operations, engineering, product priorities, and business outcomes. That makes it all the more important to state which problems it does not own.
