## 8.7 Chapter Summary

**Controls for identity, data, the supply chain, auditing, and threats must start in discovery and end in testable release gates. AI assets are held to the same requirements.**

- **Identity and access.** Identity is the first trust boundary. Model tenant boundaries, user delegation, and service identities together.
- **Data privacy.** Start from processing activities. Controls cover inputs, derived data, outputs, logs, evaluation sets, and deletion paths.
- **Supply chain.** SBOMs, ML-BOMs, signatures, and provenance attestations belong in the release pipeline. CI records are only supporting evidence.
- **Auditing.** Events can be reconstructed only if log fields, the evidence manifest, retention periods, and pipeline health are designed in advance.
- **Threat acceptance.** Turn threats into abuse cases, negative tests, tiered gates, and decisions about residual risk.
- **AI security.** Prompt layering is not a security boundary. Policy gates outside the model control tools and permissions.

| Area | Required deliverables | Common signs of failure | Release gates and review schedule |
| --- | --- | --- | --- |
| Identity and access | Permissions matrix, role mappings, service identities, privilege escalation procedures, review records | Shared accounts, permanent administrator privileges, cross-tenant exceptions with no expiration date | Every cross-tenant access attempt in negative tests is denied. Review when employees change roles or leave, tenants change, or a new version ships. |
| Data privacy | Data processing inventory, field-level governance table, masking and retention policies, evidence of deletion | Unknown data flows, raw sensitive content in logs | Keep sensitive fields out of unauthorized prompts, logs, evaluations, and exports. Review each new use. |
| Supply chain | SBOM/ML-BOM, VEX, scan reports, signatures, provenance attestations, release policies | Artifacts that cannot be traced to a source, overwritable image tags, CI logs treated as provenance | Block deployment if artifacts are unsigned, evidence is missing, or exploitable high-severity vulnerabilities remain unaddressed. |
| Auditing and compliance | Audit field definitions, query procedures, evidence manifest, designated owners | No way to establish who did what after an incident | Verify that the sequence of sensitive operations can be replayed. Log pipeline failures must trigger alerts or block high-risk actions. |
| Threat acceptance criteria | Threat model, abuse cases, risk treatments, negative tests, release gates | Scan reports alone, with no follow-through on security requirements | Close all release blockers. Record an owner, approver, expiration date, and monitoring signals for each residual risk. |
| AI security | AI asset inventory, ML-BOM, model cards, system prompt versions, tool permissions, red team reports | Tests cover answer quality alone and omit unauthorized access, injection, supply chain risks, and cost abuse | Maintain regression tests for prompt injection, unauthorized access through RAG, tool tampering, recursive calls, and high-cost requests. |

Before launch, collect the deliverables in the table and the exception register. Each item must have an owner, a path to the evidence, a review date, and a status (pass, fail, or exception with an expiration date).
