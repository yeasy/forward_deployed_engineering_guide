## 13.6 Chapter Summary

**A platform turns what teams must repeatedly get right into the default path. Low-risk actions complete automatically, and high-risk actions can be approved, audited, and rolled back.**

- **Developer portals**: The service catalog must support production work. It should answer who owns a system, what it depends on, how to change it, and where the risks are, not stop at an asset inventory.
- **Delivery platforms**: Templates produce a production contract covering catalog metadata, observability, testing, security, and rollback. Each output states who maintains it and when to validate it.
- **Workflow and data orchestration**: Choose tools by what must be recovered after a failure. For long-running transactions, look at state recovery. For batch processing, look at scheduling and reruns. For data platforms, look at asset lineage and quality.
- **AI engineering toolchains**: Combine tools by layer. Every response or automated action must be traceable to its model, prompt, index, tools, approvals, and costs.
- **Platform governance**: Policies come first, take their input from trusted sources, and deny by default. Metrics cover efficiency, quality, and risk, and have owners and triggered actions.

The result of this chapter is a set of platform contracts: service catalog fields, templates, workflow recovery semantics, AI Gateway evidence, policy checks, quotas and costs, data governance, and rollback evidence. The next chapters on organizational design assign team responsibilities around these contracts.
