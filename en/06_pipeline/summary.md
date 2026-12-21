## 6.6 Chapter Summary

**A pipeline delivers a verified artifact, along with the evidence that it can be released and rolled back.**

- **Continuous integration and delivery.** Build the code once to produce an artifact ready to deploy at any time. Bind the SBOM, signatures, provenance, test reports, and AI asset inventory to the same release in an evidence bundle.
- **GitOps.** Declare the desired state of each environment in Git and let controllers reconcile it continuously. Plan for drift, suspended synchronization, disconnected sites, and customer approvals. Otherwise, automation can amplify manual errors.
- **Infrastructure as code.** Networks, compute resources, data, and permissions become assets that teams can version, review, and reproduce. Review the plan before applying it, and protect state as a sensitive asset.
- **Environment promotion and rollback.** Move the same immutable artifact and release manifest through each environment without rebuilding. A rollback path that has never been tested does not count as a production capability.
- **Release strategies and quality gates.** Rolling, blue-green, and canary releases and feature flags limit risk exposure. Design gates in advance and rehearse them regularly.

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
