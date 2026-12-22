## 10.6 Chapter Summary

**Evaluation sets, traces, red team cases, and tiered gates are all deliverables. Only when they can be rerun and can block a release can the team show which tasks the system handles reliably and what each change affected.**

- **Evaluation sets and acceptance criteria.** Draw cases from real tasks and failures. Deterministic checks block releases. Model scores only rank results and trigger human review. Thresholds need a statistical basis.
- **Layered evaluation.** Evaluate prompts, retrieval, generation, tools, and orchestration separately. RAG and tools need negative cases. Unanswerable questions, insufficient permissions, and writes requiring approval are hard blockers.
- **Tracing and cost.** The application layer records versions, permission filtering, tool approvals, tokens, latency, and cost consistently, so answers can be reproduced, attributed, and audited.
- **Security and red teaming.** Test the whole system. Use the OWASP LLM Top 10 2026 to add gates for hidden context exposure, vector and embedding weaknesses, unbounded consumption, and excessive agency. Check agents against the Agentic Applications 2026 list as well.
- **Versioning, replay, and regression.** Version everything that affects behavior. Redact production failures and add them to the replay set, then set gates at five stages: pre-commit, PR, release candidate, canary, and periodic.

Chapter 11 covers how to integrate evaluation, tracing, and gates into deployment, hardening, and the operational handoff.
