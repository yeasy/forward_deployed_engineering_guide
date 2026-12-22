# Chapter 15: Organizational Capabilities and Career Development

If the same engineer handles every emergency and similar incidents keep happening, the organization does not yet have an FDE capability. Turning individual experience into an organizational capability takes reviewable competency standards, a training path with several levels, clear professional boundaries, and a route for bringing field experience into the product.

The figure below shows how the sections relate. Sections 15.1 to 15.3 determine who goes into the field and within what boundaries. Sections 15.4 and 15.5 turn field experience into product capabilities and individual growth.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryBorderColor": "#A8A8A8", "primaryTextColor": "#161616", "lineColor": "#8D8D8D", "edgeLabelBackground": "#FFFFFF", "clusterBkg": "#F7F8FA", "clusterBorder": "#DDE1E6", "titleColor": "#525252"}, "flowchart": {"curve": "basis", "nodeSpacing": 36, "rankSpacing": 46, "padding": 14, "wrappingWidth": 200}}}%%
flowchart TB
    accTitle: How individual experience becomes an organizational capability
    accDescr: The competency model sets the standard for hiring and training, which supply people for customer delivery. Ethics and boundaries constrain conduct in the field. Experience from delivery is retained in two ways. The product organization turns shared needs into templates and platform capabilities that support the next delivery, and evidence of growth lets engineers take on wider responsibility.
    A("`**15.1 Competency model**
    Reviewable standards`")
    B("`**15.2 Hiring and training**
    Scenarios, staged training`")
    C("`**15.3 Ethics and boundaries**
    Access, review, escalation`")
    F("`**Customer delivery**
    From discovery to handoff`")
    D("`**15.4 Product organization**
    Templates and platform`")
    E("`**15.5 Career paths**
    Wider responsibility`")
    A -->|"Basis for hiring and training"| B
    B -->|"Supply engineers"| F
    C -->|"Constrain conduct"| F
    F -->|"Shared needs"| D
    F -->|"Evidence of growth"| E
    D -->|"Support next delivery"| F
    class F bluekey
    classDef bluekey fill:#D0E2FF,stroke:#0F62FE,color:#161616,stroke-width:2px
```

This chapter starts with job responsibilities and derives an FDE competency model from them. It then covers hiring, training, and team structure, followed by field ethics and professional boundaries. Next it explains how to move from project-based delivery to a product organization, and it closes with individual career paths and professional growth.
