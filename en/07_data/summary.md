## 7.6 Chapter Summary

**A data product is ready to deliver as a production asset only when it has an owner, a contract, quality gates, and clear definitions, and can write the results of business actions back to the source systems.**

- **Sources and contracts.** Identify consumers and the impact of failure before choosing how to integrate. Take breaking changes through dual-field compatibility, consumer migration, cutover, and retirement.
- **Pipelines and indexes.** Choose batch or streaming by latency, replay needs, and side effects. Trigger jobs from the state of data assets. Vector indexes need versions, permissions, and rollback just as tables do.
- **Quality and lineage.** Derive rules from business failure modes and handle them by P0–P3 severity. Use lineage to determine the scope of impact and whom to notify.
- **Semantics and ontologies.** Define metrics centrally under version control. An ontology keeps objects, relationships, actions, and permissions in one layer.
- **Operational applications.** Quality, risk, and whether an action can be compensated determine whether it is blocked, approved, confirmed by a person, or automated. Feedback must be reviewed before it is used for evaluation or training.

Use the following acceptance checklist before delivery.

| Check | Minimum Passing Criteria | Evidence | Response to Failure |
| --- | --- | --- | --- |
| Ownership and consumers | Clearly identify the producer, data owner, on-call contact, and core consumers | Contract, asset catalog page, notification group | Do not promote to the product layer |
| Contracts and changes | Version the schema, semantics, SLA, quality requirements, security requirements, and compatibility window | Contract YAML, RFC, regression queries | Return to RFC review and block cutover |
| Pipelines and reruns | Each DAG/job has an idempotency key, rerun window, quarantine table, and compensation steps | Pipeline design card, runbook, audit records | Disable automatic triggering of downstream actions |
| Quality and lineage | P0 blocks release or action, P1 triggers degraded mode, and upstream/downstream dependencies and field-level mappings are available | Quality report, lineage graph, asset page | Mark data as stale or suspend publication |
| Semantics and metrics | Clearly specify the metric owner, formula, time basis, golden query, and version history | Metric definition, saved query, regression results | Do not allow applications to define their own calculations |
| RAG/index data products | The index can be rebuilt. Embeddings, indexes, rerankers, and chunking policies are versioned. ACLs, purpose restrictions, and deletion propagation are verifiable | Index build records, evaluation dataset, trace fields, negative ACL test cases | Roll back to the previous index, restrict visibility, or fail closed |
| Operational actions | Clearly define the state machine, action permissions, approvals, audit allowlist, feedback levels, and purpose checks | Action matrix, state transition contract, audit table, feedback schema | Allow display only or require manual confirmation. Disable automatic execution |
