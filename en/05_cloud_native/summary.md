## 5.7 Chapter Summary

**Differences between customer sites stop being manual exceptions only when images, deployments, networking, identity, capacity, and recovery are all written as declarations that teams can review.**

- **Containers and runtimes.** Images are immutable, state lives outside the container, and runtime differences go into the environment baseline. Any version can be rebuilt from its image and manifests.
- **Core Kubernetes objects.** Teams declare the desired state, and controllers keep correcting the current state. Record new features by the version in which they reached GA. Design stateful applications together with their storage, backup and recovery, and migration.
- **Multiple environments and hybrid clouds.** Maintain the common baseline separately from environment-specific overrides. Settle the control plane, data plane, and trust boundaries in advance, and write rollback criteria before shifting traffic.
- **Ingress management and service meshes.** Prefer Gateway API for new entry points, and plan a migration wherever a site depends on `ingress-nginx`. Adopt a mesh only when it reduces the burden of managing communication and the team can maintain it.
- **Resources, capacity, and reliability.** Design requests, probes, HPA, PDB, and topology spread together. Load tests and failure drills establish the capacity limits.
- **GPUs and AI workloads.** Build a capacity model first, then choose the scheduling path, sharing method, and inference service. Weights need a version, a hash, and a signature.

Chapter 6 brings these objects into CI/CD, GitOps, infrastructure as code, release gates, and rollback records.
