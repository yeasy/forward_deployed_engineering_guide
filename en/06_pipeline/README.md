# Chapter 6: Automated Delivery Pipelines

An automated delivery pipeline makes decisions from code change to production repeatable and auditable, with a way to roll back each release. An FDE must also account for conditions at the customer site. The customer may own the infrastructure, restrict network access, or use an offline image registry. The pipeline must respect regulatory release windows and security approvals, support handoff to operations, and allow the customer to roll back without relying on a vendor to log in at short notice.

Teams manage deployable artifacts and release evidence separately. They pin each image or package by digest and bind the software bill of materials (SBOM), provenance, signatures, test reports, scan results, release tickets, and acceptance records to that digest. To avoid direct changes from individual workstations, teams use infrastructure as code, environment repositories, GitOps controllers, and release gates. Runtime observations complete the audit trail.

Section 6.1 shows how continuous integration and delivery shorten feedback cycles and produce bundles customers can verify on site. Section 6.2 explains how teams use Git to agree on the desired state and audit what runs in production. Section 6.3 covers versioning networks, compute resources, permissions, and customer environments through infrastructure as code. Section 6.4 examines promotion, rollback, and traceability. Section 6.5 brings release strategies, quality gates, data and AI assets, SLSA, and SBOMs into one release process.

The figure follows one change through these stages. Blue marks the sections of this chapter.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryBorderColor": "#A8A8A8", "primaryTextColor": "#161616", "lineColor": "#8D8D8D", "edgeLabelBackground": "#FFFFFF", "clusterBkg": "#F7F8FA", "clusterBorder": "#DDE1E6", "titleColor": "#525252"}, "flowchart": {"curve": "basis", "nodeSpacing": 30, "rankSpacing": 30, "padding": 10, "wrappingWidth": 300}}}%%
flowchart TB
    accTitle: The release control line from change to production
    accDescr: Continuous integration in 6.1 turns a change into an artifact and an evidence bundle. The artifact is registered in the environment repository, infrastructure code from 6.3 prepares the environment, and both meet the evidence at the quality gate in 6.5. After passing, GitOps from 6.2 reconciles the environment and 6.5 rolls the release out progressively. Good metrics lead to production, and bad ones to a pause, rollback, or degradation under 6.4. Changes that fail the gate stop.
    A(["Code, data, or AI asset change"]) --> B("6.1 Continuous integration<br/>fast feedback, checks, evidence")
    B --> E("6.4 Environment promotion<br/>register digest, release manifest")
    B -->|"evidence bundle"| F{{"6.5 Quality gate<br/>evidence and config pass?"}}
    A ~~~ G("6.3 Infrastructure as code<br/>networks, compute, permissions")
    G --> F
    E --> F
    F -->|"pass"| H("6.2 GitOps<br/>reconcile apps and policies")
    F -->|"fail"| X("Stop promotion")
    H --> I{{"6.5 Progressive rollout<br/>metrics on target?"}}
    I -->|"on target"| J(["Production<br/>feedback drives the next change"])
    I -->|"out of bounds"| K("6.4 Pause, roll back, or degrade")
    classDef blue fill:#EDF5FF,stroke:#4589FF,color:#161616
    classDef bad fill:#FFF1F1,stroke:#FA4D56,color:#161616
    class B,E,F,G,H,I blue
    class X,K bad
    linkStyle 7,10 stroke:#FA4D56
```
