# Chapter 2: Problem Discovery in the Field

The first task in forward deployed engineering is to find a problem that engineering can solve. Architecture diagrams, schedules, and prototypes come later. Evidence may be scattered across meeting notes, spreadsheets, approval workflows, incident tickets, unwritten rules, legacy systems, and access controls. Sales, operations, legal, finance, and data teams may use the same term differently. Engineers must reconstruct how the work happens, what constrains it, and where a change could help.

During discovery, FDEs must look beyond what the business wants and examine whether the delivery system itself can support fast, reliable, verifiable changes. Google Cloud groups practices such as continuous delivery, test automation, observability, and loosely coupled architecture into the [DORA capabilities model](https://docs.cloud.google.com/architecture/devops) and links them to software delivery and organizational performance. Early risk assessments should also inform specific responses, a purpose NIST identifies in [SP 800-30 Rev.1](https://csrc.nist.gov/pubs/sp/800/30/r1/final).

Start with the business context. Gather evidence, identify constraints, and agree on terms before modeling the workflow. Divide the work into small, testable changes and prioritize them. Then design tests for the riskiest assumptions. Record who can use the data, what privacy limits apply, and who will operate the system. The next chapter uses these findings to define the system boundary.

Later chapters follow several independent cases from discovery through architecture, pilot, production, and operational review. Compare the evidence, decision criteria, and responsibilities that each stage adds. The appendix templates bring these records together.

```mermaid
flowchart LR
  A["Understand the business scenario"] --> B["Gather facts and identify constraints"]
  B --> C["Define domain language and model workflows"]
  C --> D["Slice and prioritize requirements"]
  D --> E["Formulate risk hypotheses and plan validation"]
  E --> F["Begin delivery with an actionable scope"]
```

| Stage | Main question | Outputs |
| --- | --- | --- |
| Understand the scenario | Why does the current situation need to change? | Goals, roles, signs of success |
| Gather facts | How does the current system work? | Evidence, constraints, unknowns |
| Model the domain | Is everyone speaking the same language? | Glossary, workflow diagrams, boundaries |
| Slice requirements | Where should the first slice begin and end? | Candidate slices, priorities, acceptance criteria, out-of-scope items |
| Validate risks | What is the greatest uncertainty? | List of hypotheses, experiments, exit criteria, conditions for human takeover, operational boundaries |
