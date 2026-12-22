## 6.6 Chapter Summary

**A pipeline delivers a verified artifact, along with the evidence that it can be released and rolled back.**

- **Continuous integration and delivery.** Build the code once to produce an artifact ready to deploy at any time. Bind the SBOM, signatures, provenance, test reports, and AI asset inventory to the same digest in an evidence bundle.
- **GitOps.** Declare the desired state of each environment in Git and let controllers reconcile it continuously. Drift, suspended synchronization, disconnected sites, and customer approvals each need a defined procedure.
- **Infrastructure as code.** Networks, compute resources, data, and permissions become assets that teams can version, review, and reproduce. The plan that was approved is the plan that runs. Protect both state and plans as sensitive assets.
- **Environment promotion and rollback.** Move the same immutable artifact and release manifest through each environment without rebuilding. A rollback path that has never been rehearsed does not count as ready for production.
- **Release strategies and quality gates.** Choose rolling, blue-green, or canary releases or feature flags according to how the change could fail. Gates cover products, data, AI, and the supply chain. Automate explicit thresholds, and leave contextual judgments and irreversible actions to human approval.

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
