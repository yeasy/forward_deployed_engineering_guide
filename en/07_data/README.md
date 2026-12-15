# Chapter 7: Data Integration and Data Products

Consider an FDE team building a queue of orders at risk of late delivery. The team combines order, inventory, shipping, and customer tier data, identifies likely delays, and writes the actions taken back to the business systems. This information affects customer commitments, inventory allocation, and which orders staff handle first. It must be managed as a production asset.

In field deployments, data serves three roles at once. It informs analysis and decisions, drives automated workflows, and represents objects that users and systems can act on in operational applications. This chapter covers five areas. Section 7.1 defines how to connect data sources and specify contracts. Section 7.2 covers batch and streaming pipelines, orchestration, and indexing pipelines. Section 7.3 establishes quality gates, observability, and lineage. Section 7.4 aligns the semantic layer, ontology, and metric definitions. Section 7.5 extends data products to object queues, action auditing, and feedback writeback.

Lakehouses and open table formats share a goal of turning collections of files into a foundation for data products that can evolve, support audits and rollbacks, and serve multiple compute engines. See [Delta Lake](https://docs.delta.io/) for examples of ACID transactions, unified batch and stream processing, schema enforcement, and time travel. See [Apache Iceberg](https://iceberg.apache.org/docs/latest/evolution/) for schema evolution, partition evolution, and hidden partitioning. For FDE teams, the key question is whether these capabilities support data product contracts, reruns, quality gates, and closed-loop business actions in the field.

```mermaid
flowchart LR
    A["Source systems and events"] --> B["Data contracts"]
    B --> C["Batch, streaming, and indexing pipelines"]
    C --> D["Quality and lineage"]
    D --> E["Semantic layer and ontology"]
    E --> F["Operational applications"]
    F --> G["Action writeback"]
    G --> A
```

A data product needs an owner, a contract, quality gates, and clear definitions. It should support operational decisions and capture the results of those decisions.

This chapter builds on the release and quality gates in Chapter 6. Its deliverables include data contracts, pipeline design cards, quality rules, lineage and asset catalogs, semantic metric definitions, and closed-loop operational workflows. Chapter 8 covers identity, privacy, auditing, and compliance controls. Chapters 9 and 10 examine model evaluation for RAG, agents, and LLMOps.
