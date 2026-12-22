# Chapter 7: Data Integration and Data Products

Consider an FDE team building a queue of orders at risk of late delivery. The team combines order, inventory, shipping, and customer tier data, identifies likely delays, and writes the actions taken back to the business systems. This information affects customer commitments, inventory allocation, and which orders staff handle first. It is a production asset and needs an owner, a contract, quality gates, and clear definitions.

This chapter follows data from source systems to business actions. Section 7.1 defines how to connect data sources and specify contracts. Section 7.2 covers batch and streaming pipelines, orchestration, and indexing pipelines. Section 7.3 establishes quality gates, observability, and lineage. Section 7.4 aligns the semantic layer, ontology, and metric definitions. Section 7.5 extends data products to object queues, action auditing, and feedback writeback.

The figure shows where each section acts on the data path. Blue marks the sections of this chapter.

![Data moves from source systems through the pipelines and indexes in 7.2 to data products and on to the operational applications in 7.5, whose actions are written back to the source systems. Contracts in 7.1 constrain ingestion, quality and lineage in 7.3 decide what may be published, and the semantic layer and ontology in 7.4 align the definitions and objects that applications use.](_images/data-path.svg)

Lakehouses and open table formats provide the foundation. Tables can evolve, support audits and rollbacks, and serve multiple compute engines. See [Delta Lake](https://docs.delta.io/) for examples of ACID transactions, unified batch and stream processing, schema enforcement, and time travel. See [Apache Iceberg](https://iceberg.apache.org/docs/latest/evolution/) for schema evolution, partition evolution, and hidden partitioning. Choose among them by how well they support the contracts, reruns, quality gates, and closed-loop actions your deployment needs.

This chapter builds on the release and quality gates in Chapter 6. Its deliverables include data contracts, pipeline design cards, quality rules, lineage and asset catalogs, semantic metric definitions, and closed-loop operational workflows. Chapter 8 covers identity, privacy, auditing, and compliance controls. Chapters 9 and 10 cover evaluation for RAG, agents, and LLMOps.
