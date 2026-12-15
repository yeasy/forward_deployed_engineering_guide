# Chapter 9: AI-Native FDE

FDEs bring models, knowledge, tools, permissions, audit records, and human decisions into a system the customer can run and govern. A chat interface alone adds little, and a model cannot own every business decision. Most enterprises already have proofs of concept. The challenge is to build applications that fit real workflows, pass security reviews, meet cost and latency budgets, and improve within the limits of the organization’s policies.

The chapter begins with the constraints that often matter most in deployment. Can the team access the right data, integrate with existing workflows, enforce permissions, evaluate results, and assign operational responsibility? It then examines how prompts, model gateways, tools, context management, evaluation, and observability work together in a large language model (LLM) application.

The section on retrieval-augmented generation (RAG) covers retrieval quality, access controls, citations, updates, and auditing. The discussion of agent workflows compares deterministic orchestration, semiautonomous agents, and teams of agents. Before a team of agents enters production, reviewers must be able to audit trust boundaries, tool permissions, handoff schemas, arbitration rules, and trace isolation. The final section examines which decisions to automate, which actions require confirmation, and where people retain responsibility.

In its [announcement of tools for building agents](https://openai.com/index/new-tools-for-building-agents/), OpenAI describes agents as systems that independently complete tasks on behalf of users. It also expanded support for production deployments through the Responses API, built-in tools, the Agents SDK, and tracing. In [Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents), Anthropic emphasizes that successful implementations typically start with simple, composable patterns and avoid adopting complex frameworks too early. Prompt injection, sensitive information disclosure, excessive agency, and supply chain risks change traditional application security boundaries. The [OWASP LLM Top 10](https://owasp.org/www-project-top-10-for-large-language-model-applications/) covers these risks. FDEs translate model capabilities and risk controls into engineering designs that teams can implement at the customer site.

```mermaid
flowchart LR
    A["Business workflow"] --> B["AI application architecture"]
    B --> C["RAG and knowledge access"]
    C --> D["Agent tool execution"]
    D --> E["Boundaries between human and AI responsibilities"]
    E --> F["Auditing, evaluation, and operations"]
    F --> B
```

By the end of this chapter, readers should be able to tell whether an enterprise AI project is still a demo or ready for production. Does the team know which workflow bottleneck it needs to address? Is the architecture testable? Can the model access enterprise knowledge securely? Can the team limit what the agent does? Do people take responsibility at the right points in the workflow?
