## 8.7 Chapter Summary

Plan for security and compliance from the start of an FDE project. Identity management, data controls, supply chain checks, auditing, and threat modeling determine whether customers can operate, review, and expand the system. Together they support the move from pilot to production, handoff to operations, incident investigation, and compliance reviews.

This chapter draws six conclusions:

- Identity is the first line of defense in a system deployed at a customer site. Model tenant and customer boundaries, user delegation, and service identities together.
- Privacy controls start with data processing activities and must cover inputs, derived data, outputs, logs, evaluation sets, and deletion paths.
- Integrate SBOMs, ML-BOMs, signatures, and provenance attestations into the release pipeline. CI records serve only as supporting evidence.
- Audit trails help reconstruct events. Design the log fields, evidence manifest, retention periods, and health monitoring for the audit pipeline.
- Translate threat models into abuse cases, negative tests, release gates, and decisions about residual risk.
- Include AI assets in supply chain and threat governance. Prompt layering provides no security boundary. Policy gates outside the model must control tools and permissions.

| Area | Deliverables the FDE must leave with the customer | Common signs of failure | Release gates and review schedule |
| --- | --- | --- | --- |
| Identity and access | Permissions matrix, role mappings, service identities, privilege escalation procedures, review records | Shared accounts, permanent administrator privileges, cross-tenant exceptions with no expiration date | Block release if cross-tenant negative tests fail. Review when employees change roles or leave, tenants change, or a new version ships. |
| Data privacy | Data processing inventory, field-level governance table, masking and retention policies, evidence of deletion | Unknown data flows, raw sensitive content in logs | Keep sensitive fields out of unauthorized prompts, logs, evaluations, and exports. Review each new use. |
| Supply chain | SBOM/ML-BOM, VEX, scan reports, signatures, provenance attestations, release policies | Irreproducible artifacts, overwritable image tags, CI logs treated as provenance | Block deployment if artifacts are unsigned, evidence is missing, or exploitable high-severity vulnerabilities remain unaddressed. |
| Auditing and compliance | Audit field definitions, query procedures, evidence manifest, designated owners | No way to establish who did what after an incident | Verify that the sequence of sensitive operations can be replayed. Log pipeline failures must trigger alerts or block high-risk actions. |
| Threat acceptance criteria | Threat model, abuse cases, risk treatments, negative tests, release gates | Scan reports alone, with no follow-through on security requirements | Close all release blockers. Record an owner, approver, expiration date, and monitoring signals for each residual risk. |
| AI security | AI asset inventory, ML-BOM, model cards, system prompt versions, tool permissions, red team reports | Tests cover answer quality alone and omit unauthorized access, injection, supply chain risks, and cost abuse | Maintain regression tests for prompt injection, unauthorized access through RAG, tool tampering, recursive calls, and high-cost requests. |

To complete the hands-on work in this chapter, assemble a security acceptance package for an on-site RAG or agent deployment. Include a permissions matrix, data processing inventory, SBOM/ML-BOM, audit queries, threat model, negative tests, exception register, and release gates. Each item must have an owner, a path to the evidence, a review date, and a status (pass, fail, or exception with an expiration date).

The next chapter turns to AI-native FDE. It examines how to build these security and governance capabilities into a deliverable AI system as models, knowledge, tools, and human decisions become part of real workflows.
