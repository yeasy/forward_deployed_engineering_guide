# Chapter 16: Trends and the Future

AI is changing how engineers and software share responsibility for delivery. Models and agents will take on more retrieval, generation, change drafting, verification, and operational support. FDEs will devote more attention to defining problems, setting system boundaries, documenting governance, assessing value, and driving organizational adoption. Existing capabilities already point in this direction. See the [OpenAI Responses API](https://openai.com/index/new-tools-for-building-agents/) for core agent capabilities such as tool calling, file search, web search, and computer use. See [Palantir AI FDE](https://www.palantir.com/docs/foundry/ai-fde/overview) for how natural language requests can translate into operations on data pipelines, the Ontology, code repositories, and governance settings in Foundry.

Multimodal models, robotics, open-source agent frameworks, AI governance standards, and compliance automation are evolving rapidly. Cost, reliability, permissions, accountability, and organizational acceptance still constrain many capabilities. This chapter examines six developments: how AI FDE and automated agents change the division of engineering work, how multimodal systems and robotics extend field delivery into the physical world, how compliance automation and trustworthy AI become prerequisites for production, what opportunities and risks the open-source ecosystem creates, how FDEs can judge whether a new capability offers lasting value, and how inference costs and computing capacity reshape deployment architecture. The chapter applies five tests to each trend, covering outcomes, boundaries, evidence, reuse, and exit. Section 16.5 explains these tests in detail.

```mermaid
flowchart LR
    A["Improved model capabilities"] --> B["Agents and automation"]
    A --> C["Multimodal understanding"]
    C --> D["Field and robotics deployments"]
    B --> E["Compliance, auditing, evaluation"]
    D --> E
    E --> F["Trustworthy production systems"]
    G["Open-source ecosystem"] --> B
    G --> E
    I["Cost and available computing capacity"] --> J["Deployment architecture/TCO"]
    J --> F
    F --> H["Long-term business value"]
```

This chapter distinguishes two kinds of statements about the future. It presents publicly released capabilities that readers can verify in official sources as facts. It presents judgments about industry trends, changing roles, and organizational impact as inferences and states the conditions under which they apply.
