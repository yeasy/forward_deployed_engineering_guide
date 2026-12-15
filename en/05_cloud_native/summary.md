## 5.7 Chapter Summary

Production infrastructure must be reproducible, manageable, and recoverable across customer environments. Containers package applications and dependencies. Teams still need version control, layered configuration, and external storage for state. The runtime defines how nodes isolate workloads, allocate resources, capture logs, and enforce security controls.

Kubernetes derives its value from declarative objects and control loops. Teams declare the desired state, and controllers continually reconcile the current state with it. Objects such as Pod, Deployment, StatefulSet, Service, PVC, StorageClass, ConfigMap, Secret, ServiceAccount, and NetworkPolicy collectively define the boundaries for execution, access, storage, configuration, identity, and communication. Multiple environments and hybrid clouds also require teams to make differences explicit. A common baseline keeps the application contract consistent, while environment-specific overrides capture differences in domain names, certificates, storage, node pools, and capacity. Hybrid cloud design depends on clearly defined control planes, data planes, and trust boundaries. Broad claims about operating across clouds offer little guidance.

Ingress management and service meshes give teams control over how connected services communicate. Gateway API is particularly well suited to separating ingress responsibilities between platform and application teams. Service meshes such as Istio provide security, observability, and traffic control for complex east-west communication. Teams should introduce them only when they can operate them. Resource, capacity, and reliability planning determine whether a system can handle real business workloads once it starts. Teams must design requests, limits, probes, HPA, PDB, topology constraints, observability, and rollout strategies together.

| Chapter topic | Core methods | Delivery criteria |
| --- | --- | --- |
| Containers and runtimes | Immutable images, externalized state, RuntimeClass, least privilege | Any version can be rebuilt from images and manifests |
| Kubernetes objects | spec/status, controllers, Service, StatefulSet, PVC, StorageClass, labels, configuration and identity objects | Teams can declare, review, and automate runtime and storage boundaries |
| Multiple environments and hybrid clouds | Separate baselines from overrides and distinguish control planes, data planes, and trust boundaries | Teams can explain differences and detect drift |
| Ingress and service meshes | Layered ingress with Gateway API and mesh management of east-west traffic | Traffic, security, and observability policies have clear owners |
| Capacity and reliability | Requests/limits, probes, HPA, PDB, topology spread | The system operates predictably under peak loads and during failures |
| GPUs and AI workloads | DRA/Device Plugin, GPU Operator, inference services, weight distribution | Teams can audit GPU resources, model services, and costs |

A deployment review should establish whether images are reproducible, workload identities have clear boundaries, and configuration records differences between sites. Identify who owns ingress and internal traffic, and check the evidence for both. Validate capacity assumptions with load tests and failure drills. For AI workloads, trace GPU costs to model versions and SLOs. Chapter 6 brings these objects into CI/CD, GitOps, infrastructure as code, release checks, and rollback records.
