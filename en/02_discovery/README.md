# Chapter 2: Problem Discovery in the Field

The first task in forward deployed engineering is to find a problem that engineering can solve. Architecture diagrams, schedules, and prototypes come later. Evidence may be scattered across meeting notes, spreadsheets, approval workflows, incident tickets, unwritten rules, legacy systems, and access controls. Sales, operations, legal, finance, and data teams may use the same term differently. Engineers must reconstruct how the work happens, what constrains it, and where a change could help.

During discovery, look beyond what the business wants and examine whether the delivery system itself can support fast, reliable, verifiable changes. The [capabilities identified and validated by the DORA team](https://docs.cloud.google.com/architecture/devops) can serve as a checklist. Practices such as continuous delivery, test automation, observability, and loosely coupled architecture help improve software delivery and organizational performance.

This chapter starts with the business context, then gathers evidence and identifies constraints. It goes on to agree on terms, model the workflow, divide the work into small slices, and prioritize them. The last step turns risk hypotheses into a validation plan. Discovery must also settle who can use the data, what privacy limits apply, and who will operate the system. The next chapter uses these findings to define the minimum system boundary.

Later chapters use several independent cases to cover architecture, pilots, production, and operational review. Look for the evidence, decision criteria, and responsibilities that each stage adds. The appendix templates bring these records together.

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
| Slice requirements | What should the first slice be? | Candidate slices, priorities, acceptance criteria, out-of-scope items |
| Validate risks | What is the greatest uncertainty? | List of hypotheses, experiments, exit criteria, conditions for human takeover, operational boundaries |
