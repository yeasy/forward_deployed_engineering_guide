# Chapter 2: Problem Discovery in the Field

The first task in forward deployed engineering is to find a problem that engineering can solve. Architecture diagrams, schedules, and prototypes come later. Evidence may be scattered across meeting notes, spreadsheets, approval workflows, incident tickets, unwritten rules, legacy systems, and access controls. Sales, operations, legal, finance, and data teams may use the same term differently. Engineers must reconstruct how the work happens, what constrains it, and where a change could help.

During discovery, look beyond what the business wants and examine whether the delivery system itself can support fast, reliable, verifiable changes. The [capabilities identified and validated by the DORA team](https://docs.cloud.google.com/architecture/devops) can serve as a checklist. Practices such as continuous delivery, test automation, observability, and loosely coupled architecture help improve software delivery and organizational performance.

This chapter starts with the business context, then gathers evidence and identifies constraints. It goes on to agree on terms, model the workflow, divide the work into small slices, and prioritize them. The last step turns risk hypotheses into a validation plan. Discovery must also settle who can use the data, what privacy limits apply, and who will operate the system. The next chapter uses these findings to define the minimum system boundary.

Later chapters use several independent cases to cover architecture, pilots, production, and operational review. Look for the evidence, decision criteria, and responsibilities that each stage adds. The appendix templates bring these records together.

The diagram shows how the output of each section feeds the next. When the exit criteria are not met, the team returns to facts and constraints to fill the gaps.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryBorderColor": "#A8A8A8", "primaryTextColor": "#161616", "lineColor": "#8D8D8D", "edgeLabelBackground": "#FFFFFF", "clusterBkg": "#F7F8FA", "clusterBorder": "#DDE1E6", "titleColor": "#525252"}, "flowchart": {"curve": "basis", "nodeSpacing": 36, "rankSpacing": 46, "padding": 14, "wrappingWidth": 260}}}%%
flowchart TB
    accTitle: How the outputs of Chapter 2 connect
    accDescr: The field map from 2.1 feeds fact gathering in 2.2 and domain modeling in 2.3. Their fact list and language package together inform the choice of slice in 2.4. Section 2.5 tests the risks of that slice. When every exit criterion is met the team moves to Chapter 3; otherwise it returns to 2.2 to fill the gaps.
    A("`**2.1 Enter the scenario**
    Who loses what, and at which step?`")
    B("`**2.2 Facts and constraints**
    What is confirmed? What is fixed?`")
    C("`**2.3 Domain language**
    Do terms, states, and rules agree?`")
    D("`**2.4 Slice requirements**
    Which slice comes first?`")
    E("`**2.5 Validate risks**
    Can the largest uncertainty be removed?`")
    G(["Chapter 3: set system boundaries"])
    A -->|"field map"| B
    A -->|"field map"| C
    B -->|"fact and constraint list"| D
    C -->|"language package"| D
    D -->|"chosen slice"| E
    E -->|"all exit criteria met"| G
    E -.->|"not met: fill gaps"| B
    classDef neutral fill:#FFFFFF,stroke:#A8A8A8,color:#161616
    class A,B,C,D,E,G neutral
```

| Stage | Main question | Outputs |
| --- | --- | --- |
| Understand the scenario | Why does the current situation need to change? | Goals, roles, signs of success |
| Gather facts | How does the current system work? | Evidence, constraints, unknowns |
| Model the domain | Is everyone speaking the same language? | Glossary, workflow diagrams, boundaries |
| Slice requirements | What should the first slice be? | Candidate slices, priorities, acceptance criteria, out-of-scope items |
| Validate risks | What is the greatest uncertainty? | List of hypotheses, experiments, exit criteria, conditions for human takeover, operational boundaries |
