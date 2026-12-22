# Chapter 9: AI-Native FDE

Most enterprise customers have already run a proof of concept. What they lack is an AI application that fits a real workflow, passes security review, and runs reliably within cost and latency budgets. AI-native FDEs bring models, knowledge, tools, permissions, audit records, and human decisions into a system the customer can run and govern. They do not leave every business judgment to the model.

Take enterprise support tickets. Getting a model to read a ticket and draft a reply makes an easy demo. Before the system goes live, the team must decide which contracts it may see, whether it may close a ticket on behalf of support staff, and who takes over when it makes a mistake. This chapter uses that case throughout. It starts with the bottlenecks in deployment, then covers LLM application architecture, RAG and enterprise knowledge integration, and agent workflows. It ends with the limits on what the system may do without a person.

The figure below shows how the sections relate. Section 9.1 selects the use case and 9.2 provides the architecture. Sections 9.3 to 9.5 limit what the model can see, what it can do, and when a person takes over.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryBorderColor": "#A8A8A8", "primaryTextColor": "#161616", "lineColor": "#8D8D8D", "edgeLabelBackground": "#FFFFFF", "clusterBkg": "#F7F8FA", "clusterBorder": "#DDE1E6", "titleColor": "#525252"}, "flowchart": {"curve": "basis", "nodeSpacing": 36, "rankSpacing": 46, "padding": 14, "wrappingWidth": 300}}}%%
flowchart TB
    accTitle: How the sections of Chapter 9 fit together
    accDescr: Section 9.1 selects the workflow and 9.2 provides the architecture. Sections 9.3, 9.4, and 9.5 limit what the model can see, what it can do, and when a person takes over. Results go to auditing, evaluation, and operations, which feed back into the architecture.
    A("`**9.1 Bottlenecks**
    Right workflow, right metrics`")
    B("`**9.2 LLM application architecture**
    Context, tools, validation, audit`")
    C("`**9.3 RAG**
    Knowledge access
    and permission filters`")
    D("`**9.4 Agent workflows**
    State machine
    and action classes`")
    E("`**9.5 Human collaboration**
    Approval, takeover,
    and feedback`")
    F("`**Auditing, evaluation, operations**
    Chapters 10–12`")
    A -->|Choose the use case| B
    B -->|What it can see| C
    B -->|What it can do| D
    B -->|When a person decides| E
    C --> F
    D --> F
    E --> F
    F -->|Feedback| B
```

By the end of this chapter, readers should be able to tell whether an enterprise AI project is still a demo or ready for production. Has the team found the right workflow bottleneck? Is the architecture testable? Can the model access enterprise knowledge securely? Can the team limit what the agent does? Is someone accountable for each critical action?
