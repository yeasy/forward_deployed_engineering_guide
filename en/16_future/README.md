# Chapter 16: Trends and the Future

Models and agents will take on more retrieval, generation, change drafting, verification, and operational support. FDEs will devote more attention to defining problems, setting system boundaries, documenting governance, assessing value, and driving organizational adoption. Many new capabilities, however, are still constrained by cost, reliability, permissions, accountability, and organizational acceptance. A good demo is not enough reason to put one into production.

The figure below shows how the six topics relate. Two kinds of new capability must first meet production conditions in three areas. Five tests then determine whether they go on the platform roadmap.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryBorderColor": "#A8A8A8", "primaryTextColor": "#161616", "lineColor": "#8D8D8D", "edgeLabelBackground": "#FFFFFF", "clusterBkg": "#F7F8FA", "clusterBorder": "#DDE1E6", "titleColor": "#525252"}, "flowchart": {"curve": "basis", "nodeSpacing": 36, "rankSpacing": 46, "padding": 14, "wrappingWidth": 200}}}%%
flowchart TB
    accTitle: How the six topics of this chapter relate
    accDescr: AI FDE and multimodal systems with robotics are two kinds of new capability. Before entering production, they must meet conditions in three areas: trustworthy AI, the open source ecosystem, and cost and compute. Five tests then judge long-term value, and only capabilities that pass go on the platform roadmap.
    subgraph NEW["New capabilities"]
        direction LR
        A("`**16.1 AI FDE**
        Agents run verifiable
        subtasks`")
        B("`**16.2 Multimodal, robotics**
        Delivery enters the
        physical world`")
        A ~~~ B
    end
    subgraph COND["Conditions for production"]
        direction LR
        C("`**16.3 Trustworthy AI**
        Compliance evidence,
        accountability`")
        D("`**16.4 Open source**
        Licenses, replaceable
        boundaries`")
        E("`**16.6 Cost and compute**
        TCO, deployment
        architecture`")
        C ~~~ D ~~~ E
    end
    V{{"`**16.5 Long-term value**
    All five tests passed?`"}}
    Y(["Add to the platform roadmap"])
    N("Keep off the roadmap")
    NEW -->|"Before production"| COND
    COND --> V
    V -->|"Yes"| Y
    V -->|"No"| N
    class N bad
    classDef bad fill:#FFF1F1,stroke:#FA4D56,color:#161616
    linkStyle 6 stroke:#FA4D56
```

This chapter covers six topics in turn: how AI FDE changes the division of engineering work, how multimodal systems and robotics extend delivery into the physical world, compliance automation and trustworthy AI, opportunities and governance in the open source ecosystem, five tests for judging the long-term value of a new capability, and how inference costs and compute capacity affect deployment architecture.

The chapter keeps two kinds of statements apart. Publicly released capabilities that readers can verify in official sources are stated as facts. Judgments about industry trends, changing roles, and organizational impact are stated as inferences, with the conditions under which they apply.
