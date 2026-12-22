## 3.6 Chapter Summary

**A prototype is ready to move toward a pilot and production only when field evidence has become five things a team can check: boundaries, decisions, integration paths, contracts, and a debt register.**

- **System boundaries.** Base them on responsibility, data ownership, rates of change, operating constraints, access, and compliance. Do not let pages or tickets define them.
- **Architecture decisions.** Record the context, alternatives, consequences, who accepts the risk, rollback limits, and review criteria. Otherwise, maintainers can only infer intent from the code.
- **Integration paths.** Start with one real path that is narrow in business scope but complete in production constraints. It exposes problems with identity, data, failure handling, auditing, and human takeover early.
- **Interface contracts.** Maintain them through versioning, compatibility rules, mocks, tests, and monitoring. The same applies to events, data, and AI tool calls.
- **Technical debt.** The term covers only trade-offs with an accepted risk, a deadline, and repayment triggers. Fix or escalate everything else as a quality risk.

Before Chapter 4, the team should have at least a boundary diagram, one key ADR, the design of a production-equivalent integration path with evidence that it works or of what blocks it, a set of contracts with test cases, and a debt register with owners and due dates.
