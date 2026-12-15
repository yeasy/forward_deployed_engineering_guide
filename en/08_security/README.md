# Chapter 8: Security, Compliance, and Governance

A field deployment often connects identity directories, business databases, third-party SaaS applications, model services, logging platforms, and delivery pipelines. If access or ownership is unclear at any point, a pilot that launches quickly can become difficult to audit, hand over, or expand.

Start by defining identities, permissions, and limits on data processing. Establish the trustworthiness of code, dependencies, models, and artifacts. Capture audit records that let the team reconstruct events in production. Use threat models and acceptance criteria to decide whether a release is ready. Apply the same controls to AI models, prompt templates, tools, vector indexes, and evaluation datasets.

Chapter 7 established data contracts, quality rules, lineage, semantic boundaries, and limits on operational actions as data product deliverables. This chapter maps those deliverables to access policies, privacy classifications, audit fields, supply chain evidence, assets in the threat model, and go-live gates. Without that connection, security becomes a separate review detached from the engineering system.

Zero trust moves away from reliance on static network perimeters. NIST [SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final) describes it as a shift toward protecting users, assets, and resources. The [CISA Zero Trust Maturity Model](https://www.cisa.gov/resources-tools/resources/zero-trust-maturity-model) also provides guidance on improving maturity across identities, devices, networks, applications and workloads, and data. For FDE teams, running on the customer’s internal network is insufficient grounds for trust. A single prerelease scan also leaves security gaps. Security should provide a continuous control plane across discovery, architecture, delivery, and operations.

```mermaid
flowchart LR
    A["Identity and permissions"] --> B["Data classification and privacy"]
    B --> C["Supply chain and build integrity"]
    C --> D["Audit and compliance evidence"]
    D --> E["Threat modeling and acceptance"]
    E --> F["Go-live gates"]
    F --> G["Governance cycle: Accountability, exceptions, review"]
    G --> A
    H["AI assets: Models, prompts, tools, evaluations, vector indexes"] -.-> A
    H -.-> B
    H -.-> C
    H -.-> D
    H -.-> E
```

| Control Area | Key Question | Minimum Deliverables | Acceptance Criteria |
| --- | --- | --- | --- |
| Identity and permissions | Who can access which tenants, resources, fields, and actions, and on whose behalf? | Permission matrix, service identity inventory, privilege elevation and revocation procedures | Negative tests confirm that cross-tenant access fails. High-risk actions require approval and auditing |
| Data privacy | Which data may the system process, output, retain, and delete? | Data processing catalog, field governance table, retention and deletion plan | Sensitive fields stay out of unauthorized prompts, logs, exports, and evaluation datasets |
| Supply chain | Do artifacts come from trusted sources, and can teams verify builds and releases? | SBOM/ML-BOM, signatures, provenance attestations, vulnerability remediation status | The system blocks deployment of unsigned artifacts and artifacts with missing evidence |
| Audit trails | Can the team reconstruct events after an incident, and is the evidence trustworthy? | Log field definitions, query scripts, evidence inventory, retention policy | The team can replay the full sequence of a sensitive operation within a specified time limit |
| Threat acceptance | Have risks been translated into testable gates? | Threat model, abuse cases, negative tests, residual risk decisions | Blocking issues are resolved or accepted by an authorized party, and exceptions have expiration dates |
| AI security | Do models, retrieval, tools, and agents expand the attack surface? | AI asset inventory, red team test cases, tool permissions, runtime policies | Regression tests cover negative cases for prompt injection, unauthorized retrieval, tool tampering, and cost abuse |

When arriving at a customer site, the FDE team should first complete a brief security kickoff checklist. Identify the customer’s security lead, system owner, data owner, runtime environment, identity directory, scope of external users, service accounts, key storage locations, network ingress and egress, log/SIEM destinations, change windows, incident contacts, exception process, and evidence delivery location. This checklist informs all subsequent design decisions about permissions, data, the supply chain, auditing, and gates.

By the end of this chapter, readers should be able to translate security requirements into concrete FDE engineering work, including permission models, data classification, SBOMs, signatures and provenance, log evidence, threat models, security acceptance gates, and the governance materials required for production handoff.
