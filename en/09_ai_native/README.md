# Chapter 9: AI-Native FDE

Most enterprise customers have already run a proof of concept. What they lack is an AI application that fits a real workflow, passes security review, and runs reliably within cost and latency budgets. AI-native FDEs bring models, knowledge, tools, permissions, audit records, and human decisions into a system the customer can run and govern. They do not leave every business judgment to the model.

Take enterprise support tickets. Getting a model to read a ticket and draft a reply makes an easy demo. Before the system goes live, the team must decide which contracts it may see, whether it may close a ticket on behalf of support staff, and who takes over when it makes a mistake. This chapter uses that case throughout. It starts with the bottlenecks in deployment, then covers LLM application architecture, RAG and enterprise knowledge integration, and agent workflows. It ends with the limits on what the system may do without a person.

```mermaid
flowchart LR
    A["Business workflow"] --> B["AI application architecture"]
    B --> C["RAG and knowledge access"]
    C --> D["Agent tool execution"]
    D --> E["Boundaries between human and AI responsibilities"]
    E --> F["Auditing, evaluation, and operations"]
    F --> B
```

By the end of this chapter, readers should be able to tell whether an enterprise AI project is still a demo or ready for production. Has the team found the right workflow bottleneck? Is the architecture testable? Can the model access enterprise knowledge securely? Can the team limit what the agent does? Is someone accountable for each critical action?
