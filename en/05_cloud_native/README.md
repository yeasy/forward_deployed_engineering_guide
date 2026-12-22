# Chapter 5: Cloud-Native Runtime Infrastructure

Chapter 4 defined the conditions for moving from a prototype to a pilot and into production. Meeting them requires infrastructure that the customer can run reliably, change continuously, and review. The CNCF definition of [cloud native computing](https://github.com/cncf/toc/blob/main/DEFINITION.md) emphasizes programmable, repeatable ways to develop, build, and deploy workloads across public, private, and hybrid clouds. The goal is a loosely coupled system that is secure, resilient, manageable, sustainable, and observable.

Containers provide reproducible delivery units. Kubernetes schedules workloads and reconciles their state. Environment-specific configuration accounts for differences between sites. Gateways and service meshes control communication, while capacity and reliability planning help sustain real workloads. The chapter closes with GPU scheduling and inference services.

```mermaid
flowchart LR
    A["Container images"] --> B["Pods and workloads"]
    B --> C["Kubernetes control loops"]
    C --> D["Multiple environments and hybrid clouds"]
    D --> E["Gateways and service meshes"]
    E --> F["Resource capacity and reliability"]
    F --> G["GPUs and AI workloads"]
    G --> C
```

One idea runs through the chapter. Express images, deployments, networking, identity, capacity, monitoring, and recovery as assets that teams can review, automate, and move between sites. Site differences then need no manual exceptions, and managing production risk does not depend on one engineer's experience.
