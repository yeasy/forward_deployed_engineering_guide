## 7.6 Chapter Summary

Source contracts define the schema, business meaning, SLAs, quality requirements, and access rules. Batch jobs, streaming, data-aware orchestration, and indexing pipelines deliver the data to consumers. Quality gates and lineage help teams diagnose failures, audit results, and manage changes. The semantic layer, ontologies, and operational applications let users act on what they find.

Lakehouse, Delta Lake, Apache Iceberg, dbt, OpenLineage, OpenMetadata, Great Expectations, and Palantir Ontology all point in the same direction. Data platforms must support evolution, governance, and business workflows that carry actions through to completion. FDE teams should avoid reducing data work to ETL or turning governance into approval forms disconnected from field operations.

At a minimum, a viable data product needs an owner, a contract, quality rules, run records, lineage, semantic documentation, identified consumers, permission boundaries, and a way to communicate changes. Use the following acceptance checklist before delivery.

| Check | Minimum Passing Criteria | Evidence | Response to Failure |
| --- | --- | --- | --- |
| Ownership and consumers | Clearly identify the producer, data owner, on-call contact, and core consumers | Contract, asset catalog page, notification group | Do not promote to the product layer |
| Contracts and changes | Version the schema, semantics, SLA, quality requirements, security requirements, and compatibility window | Contract YAML, RFC, regression queries | Move to draft/review and block cutover |
| Pipelines and reruns | Each DAG/job has an idempotency key, rerun window, quarantine table, and compensation steps | Pipeline design card, runbook, audit records | Disable automatic triggering of downstream actions |
| Quality and lineage | P0 blocks operations, P1 triggers degraded mode, and upstream/downstream dependencies and field-level mappings are available | Quality report, lineage graph, asset page | Mark data as stale or suspend publication |
| Semantics and metrics | Clearly specify the metric owner, formula, time basis, golden query, and version history | Metric RFC, saved query, regression results | Do not allow applications to define their own calculations |
| RAG/index data products | The index can be rebuilt. Embeddings, indexes, rerankers, and chunking policies are versioned. ACLs, purpose restrictions, and deletion propagation are verifiable | Index build records, evaluation dataset, trace fields, negative ACL test cases | Roll back to the previous index, restrict visibility, or fail closed |
| Operational actions | Clearly define the state machine, action permissions, approvals, audit allowlist, feedback levels, and purpose checks | Action matrix, state transition contract, audit table, feedback schema | Allow display only or require manual confirmation. Disable automatic execution |

| Chapter Topic | Core Methods | Delivery Criteria |
| --- | --- | --- |
| Data source integration | Data contracts, source declarations, layered ingestion | Changes are predictable and consumers understand the boundaries |
| Batch and stream processing, orchestration, and indexing pipelines | Choose processing modes based on latency and consistency, trigger jobs by data asset, and govern RAG data by index version | Pipelines can be rerun and teams can pinpoint the impact of failures |
| Quality and lineage | Executable assertions, quality gates, runtime lineage | Teams can block operations when anomalies occur, locate the cause, and establish accountability |
| Semantics and ontologies | Centralize metric definitions and model objects and actions | Business definitions are consistent and data feeds into workflows |
| Operational applications | Object queues, state machines, action audits, feedback writeback | The system surfaces problems and helps improve outcomes |
