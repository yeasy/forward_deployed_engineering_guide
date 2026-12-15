## 3.6 Chapter Summary

Chapter 2 gathered field evidence. This chapter used that evidence to define boundaries, make architectural decisions, test integration, write contracts, and account for technical debt. Chapter 4 uses the resulting records to assess delivery readiness.

```mermaid
flowchart LR
    A["System boundaries"] --> B["Architecture decisions"]
    B --> C["Integration paths"]
    C --> D["Interface contracts"]
    D --> E["Technical debt governance"]
    E --> A
```

Draw boundaries around responsibility, data ownership, rates of change, operating limits, authorization, compliance, and opportunities for reuse. Record the context, alternatives, consequences, risk acceptance, rollback limits, and review criteria behind consequential decisions. Test a real integration early enough to expose problems with identity, data, error handling, auditing, ownership, replay, and human takeover.

Interfaces create lasting commitments between teams. Use contracts, versioning, compatibility rules, mocks, tests, and monitoring to detect changes in event, data, and tool behavior. Technical debt is a conscious trade-off with future costs. Make each item visible, assign responsibility for accepting and reviewing the risk, and repay it before it compromises security, data integrity, recovery, or scaling.

Bring five items to delivery planning. Prepare a boundary diagram, one key ADR, a production-equivalent integration path, a set of contracts with test cases, and a debt register with owners and due dates. These give teams a basis for coordination, preserve the reasons behind design choices, expose implicit dependencies, and keep short-term gains from delaying future work.
