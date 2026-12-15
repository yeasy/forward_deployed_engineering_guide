## 10.6 Chapter Summary

Model evaluation and LLMOps establish whether the system remains reliable for defined tasks, under known constraints and risks. A leaderboard or demonstration alone cannot establish that. An FDE’s deliverables should include evaluation sets, traces, red team tests, cost and latency measurements, and regression gates.

1. Build evaluation sets from real tasks, failures, and business acceptance criteria. Each executable case needs inputs, context, expected and prohibited behavior, a grader, thresholds, blocking severity, and human review rules. Document the statistical basis of each threshold and calibrate it against human judgments.
2. Evaluate prompts, retrieval, and tool calls separately. Test how RAG and tools handle unanswerable questions, conflicting documents, insufficient permissions, stale indexes, similar but irrelevant matches, and writes requiring approval.
3. Trace model calls, retrieval, tool use, token consumption, cost, latency, content references or hashes, and key version fields.
4. Cover the whole system in security evaluations and red team tests. Use the OWASP LLM Top 10 2025 and OWASP Agentic Applications 2026 to check for gaps in controls over system prompt disclosure, vector and embedding weaknesses, unbounded resource consumption, excessive agency, tool misuse, agent identity and permissions, and cascading failures.
5. Version the system, replay incidents, and turn them into regression tests. Review model upgrades and prompt revisions as engineering changes.
6. Apply CI/CD gates in stages. Combine local checks, rapid pull request checks, release candidate gates, production canaries, and periodic drift checks into a consistent release process.

| LLMOps capability | Deliverables | Signs of failure |
| --- | --- | --- |
| Evaluation sets | Examples, labels, scoring rubrics, thresholds, human review rules | The team relies on demos and skips regression tests |
| Layered evaluation | Evaluations of prompts, RAG, tools, and orchestration, plus a matrix of negative cases | The answer is wrong, but the team cannot tell what to fix |
| Trace governance | Traces, cost, latency, errors, attribution, and version fields | The team cannot reproduce production failures |
| Security red teaming | OWASP risk cases, severity ratings, fixes, and gates | Prompts are the only defense against injection, leakage, or unauthorized access |
| Replay and regression testing | Version matrix, replay set, release gates | The team judges model or prompt upgrades by intuition |
| CI/CD gates | Local, PR, release candidate, canary, and drift checks | The team leaves all risk assessment to manual judgment just before launch |

The next chapter covers the transition from prototype to production system, including how to integrate evaluation, tracing, and gates into deployment, hardening, and the operational handoff.
