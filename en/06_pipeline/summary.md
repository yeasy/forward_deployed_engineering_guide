## 6.6 Chapter Summary

An automated delivery pipeline encodes engineering judgment in a chain of evidence. Continuous integration provides fast feedback. Continuous delivery turns verified code into artifacts ready to deploy at any time. GitOps stores the desired state of each environment in Git and uses controllers to continuously reconcile the actual state with it. Infrastructure as code turns manually configured networks, compute resources, data, and permissions into assets that teams can version, review, and reproduce. Environment promotion moves the same immutable artifact and release manifest through each environment without rebuilding. Release strategies limit risk exposure through rolling deployments, blue-green deployments, canary releases, and feature flags.

Three principles guide delivery.

1. Keep artifacts and evidence separate but linked. Pin deployable artifacts by digest. Bind the SBOM, signatures, SLSA provenance, ML-BOM, internal AI asset inventory, test reports, evaluation sets, RAG indexes, and model and system cards to the same release in an evidence bundle.
2. Declare environment changes in versioned configuration. Account for drift, suspended synchronization, disconnected sites, and customer approvals. Otherwise, automation can amplify manual errors.
3. Define rollback procedures and quality gates in advance and rehearse them regularly. Teams need a tested recovery path before an incident occurs.

```mermaid
mindmap
  root((Automated Delivery Pipeline))
    CI/CD
      Fast feedback
      Deployable artifacts
      Release evidence package
    GitOps
      Declarative state
      Pull-based reconciliation
      Drift and exceptions
    IaC
      Plan review
      State protection
      Policy as code
    Promotion and rollback
      Release manifest
      Environment evidence
      Predesigned rollback procedures
    Release gates
      Progressive delivery
      Data products
      AI asset evidence
      Security admission controls
```

A production pipeline calls for human intervention only when judgment is required. The more critical the system, the more important it is to automate repetitive tasks, subject irreversible actions to review, and base release confidence on machine-verifiable evidence.
