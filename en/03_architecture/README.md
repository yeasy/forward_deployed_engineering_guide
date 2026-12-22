# Chapter 3: Systems Thinking and Architectural Trade-offs

A report, an approval workflow, a model call, or a data sync can look like a self-contained task. In practice, each may depend on business goals, team responsibilities, data definitions, permissions, operating constraints, and the cost of future changes. This chapter uses field evidence to define a system boundary, record design choices, and make integration, interfaces, and technical debt part of routine delivery.

The approach in [ISO/IEC/IEEE 42010:2022](https://www.iso.org/standard/74393.html) is useful here. State what the architecture describes, who the stakeholders are, what concerns them, and which viewpoints address those concerns. The field, customer, and platform teams then share one description that future maintainers can check against the system.

Chapter 2 produced a map of the work, a record of facts and constraints, shared definitions, requirements slices, and a validation plan. These inform system boundaries, architecture decision records (ADRs), integration checks, contracts, and a debt register. Chapter 4 uses those artifacts to assess readiness for prototyping, piloting, and production. The example here follows a manufacturer designing an agent to handle inventory anomalies.

| Section | Key Question | Deliverables |
| --- | --- | --- |
| 3.1 | Where should the scope of a requirement end? | System boundaries, division of responsibilities, external dependencies |
| 3.2 | Why choose this architectural approach? | ADRs, records of trade-offs, basis for retrospective reviews |
| 3.3 | How can the team address integration risks first? | Integration paths, failure modes, observable interfaces |
| 3.4 | How can interfaces support long-term evolution? | Interface, event, data, and tool contracts |
| 3.5 | When is technical debt acceptable, and when must the team pay it down? | Debt register, interest metrics, governance schedule |
| 3.6 | How do this chapter's artifacts carry over into delivery? | Chapter summary, inputs to delivery gates |

| Chapter 2 Artifact | Corresponding Action in Chapter 3 | Use in Chapter 4 Delivery |
| --- | --- | --- |
| Field map | Define system boundaries, responsibilities, and external dependencies | Clarify how the squad collaborates and escalates issues |
| List of facts and constraints | Record context, constraints, alternatives, and review conditions in ADRs | Inform phase exit decisions and change reviews |
| Domain language package | Formalize events, states, fields, and interface contracts | Keep definitions consistent across the prototype, pilot, and production |
| Requirement slice | Choose the smallest viable integration path | Define pilot scope and acceptance examples |
| Validation plan | Translate it into integration acceptance criteria, contract tests, and triggers for addressing debt | Decide whether to continue, pause, roll back, or expand |
| Data and operating boundaries | Define trust boundaries, audit fields, and responsibility for human takeover | Provide evidence for pilot admission |

A team should be able to explain why it drew each boundary, what the alternatives would cost, and how to deliver quickly while preserving the ability to run in production, scale, and govern the system.
