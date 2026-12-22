# Chapter 8: Security, Compliance, and Governance

A field deployment often connects identity directories, business databases, third-party SaaS applications, model services, logging platforms, and delivery pipelines. If access or ownership is unclear at any point, a pilot that launches quickly can become difficult to audit, hand over, or expand.

Start by defining identities, permissions, and limits on data processing. Establish the trustworthiness of code, dependencies, models, and artifacts. Capture audit records that let the team reconstruct events in production. Use threat models and acceptance criteria to decide whether a release is ready. Apply the same controls to AI models, prompt templates, tools, vector indexes, and evaluation datasets.

Chapter 7 established data contracts, quality rules, lineage, semantic boundaries, and limits on operational actions as data product deliverables. This chapter maps those deliverables to access policies, privacy classifications, audit fields, supply chain evidence, assets in the threat model, and go-live gates.

Running on the customer’s internal network is not grounds for trust, and a single prerelease scan does not secure a system. Security controls must span discovery, architecture, delivery, and operations. For the basis of zero trust, see [8.1 Identity, Permissions, and Zero Trust](8.1_identity.md).

In the figure, applications and AI assets go through the same controls, whose evidence feeds security acceptance and decides whether a release goes live. Blue marks the sections of this chapter.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryBorderColor": "#A8A8A8", "primaryTextColor": "#161616", "lineColor": "#8D8D8D", "edgeLabelBackground": "#FFFFFF", "clusterBkg": "#F7F8FA", "clusterBorder": "#DDE1E6", "titleColor": "#525252"}, "flowchart": {"curve": "basis", "nodeSpacing": 24, "rankSpacing": 40, "padding": 12, "wrappingWidth": 300}}}%%
flowchart TB
    accTitle: How the controls in Chapter 8 feed the go-live gate
    accDescr: Applications and AI assets go through the same controls for identity, privacy, supply chain, and auditing. Their evidence feeds threat modeling and security acceptance. A release goes live only when every blocking item is closed, and otherwise returns to fill the gaps. After go-live, a governance cycle reviews ownership, exceptions, and permission changes.
    S("`**Applications, data, interfaces**`") --> P
    AI("`**8.6 AI assets**
    models, prompts, tools, indexes, eval sets`") --> P
    subgraph P["One set of controls"]
        direction LR
        A("`**8.1 Identity**
        who can access what`") ~~~ B("`**8.2 Privacy**
        what may be processed`") ~~~ C("`**8.3 Supply chain**
        is the artifact trusted`") ~~~ D("`**8.4 Audit**
        can events be rebuilt`")
    end
    P -->|"controls and evidence"| T{{"8.5 Threat modeling, acceptance<br/>all blocking items closed?"}}
    T -->|"yes"| G("`**Live operation**
    keep reviewing owners, exceptions`")
    T -->|"no"| X("`**Go-live blocked**
    complete controls and evidence`")
    G -.->|"governance cycle"| P
    classDef blue fill:#EDF5FF,stroke:#4589FF,color:#161616
    classDef bad fill:#FFF1F1,stroke:#FA4D56,color:#161616
    class A,B,C,D,T,AI blue
    class X bad
    linkStyle 7 stroke:#FA4D56
```

| Control Area | Key Question | Minimum Deliverables | Acceptance Criteria |
| --- | --- | --- | --- |
| Identity and permissions | Who can access which tenants, resources, fields, and actions, and on whose behalf? | Permission matrix, service identity inventory, privilege elevation and revocation procedures | Every cross-tenant access attempt in negative tests is denied. High-risk actions require approval and auditing |
| Data privacy | Which data may the system process, output, retain, and delete? | Data processing catalog, field governance table, retention and deletion plan | Sensitive fields stay out of unauthorized prompts, logs, exports, and evaluation datasets |
| Supply chain | Do artifacts come from trusted sources, and can teams verify builds and releases? | SBOM/ML-BOM, signatures, provenance attestations, vulnerability remediation status | The system blocks deployment of unsigned artifacts and artifacts with missing evidence |
| Audit trails | Can the team reconstruct events after an incident, and is the evidence trustworthy? | Log field definitions, query scripts, evidence inventory, retention policy | The team can replay the full sequence of a sensitive operation within a specified time limit |
| Threat acceptance | Have risks been translated into testable gates? | Threat model, abuse cases, negative tests, residual risk decisions | Blocking issues are resolved or accepted by an authorized party, and exceptions have expiration dates |
| AI security | Do models, retrieval, tools, and agents expand the attack surface? | AI asset inventory, red team test cases, tool permissions, runtime policies | Regression tests cover negative cases for prompt injection, unauthorized retrieval, tool tampering, and cost abuse |

When arriving at a customer site, the FDE team should first complete a brief security kickoff checklist. Identify the customer’s security lead, system owner, data owner, runtime environment, identity directory, scope of external users, service accounts, key storage locations, network ingress and egress, log/SIEM destinations, change windows, incident contacts, exception process, and evidence delivery location. This checklist informs all subsequent design decisions about permissions, data, the supply chain, auditing, and gates.
