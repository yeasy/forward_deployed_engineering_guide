# Chapter 6: Automated Delivery Pipelines

An automated delivery pipeline makes decisions from code change to production repeatable and auditable, with a way to roll back each release. An FDE must also account for conditions at the customer site. The customer may own the infrastructure, restrict network access, or use an offline image registry. The pipeline must respect regulatory release windows and security approvals, support handoff to operations, and allow the customer to roll back without relying on a vendor to log in at short notice.

Teams manage deployable artifacts and release evidence separately. They pin each image or package by digest and bind the software bill of materials (SBOM), provenance, signatures, test reports, scan results, release tickets, and acceptance records to that digest. To avoid direct changes from individual workstations, teams use infrastructure as code, environment repositories, GitOps controllers, and release gates. Runtime observations complete the audit trail.

Section 6.1 shows how continuous integration and delivery shorten feedback cycles and produce bundles customers can verify on site. Section 6.2 explains how teams use Git to agree on the desired state and audit what runs in production. Section 6.3 covers versioning networks, compute resources, permissions, and customer environments through infrastructure as code. Section 6.4 examines promotion, rollback, and traceability. Section 6.5 brings release strategies, quality gates, data and AI assets, SLSA, and SBOMs into one release process.

```mermaid
flowchart LR
  A["Code/data/AI asset changes"] --> B["CI: Fast feedback and system verification"]
  B --> C["Deployable artifact: Image/package digest"]
  B --> D["Release evidence bundle: SBOM/provenance/signatures/reports"]
  C --> E["Environment repository: Release manifest"]
  D --> F{"Evidence verification and quality gates"}
  E --> F
  G["IaC: Networks/compute/permissions/underlying resources"] --> F
  F -- Pass --> H["GitOps reconciles application and policy state"]
  F -- Fail --> X["Block promotion"]
  H --> I["Progressive rollout and observation window"]
  I -- Metrics meet targets --> J["Production operation and feedback"]
  I -- Metrics exceed thresholds --> K["Pause/roll back/degrade gracefully"]
  J --> B
```

This chapter draws on official sources, including the four GitOps principles defined by OpenGitOps, HashiCorp Terraform's descriptions of IaC workflows and state, the SLSA v1.2 Build Track and Source Track and build provenance format, the CISA/NTIA definition of an SBOM, and guidance from Kubernetes, Argo CD, Flux, and Argo Rollouts on rolling updates, synchronization, drift, canary releases, and blue-green deployments.
