## Glossary

### FDE

FDE stands for Forward Deployed Engineering. In this practice, engineers work directly in customer or business environments to identify problems, design systems, write code, integrate data, deploy systems to production, govern operations, and provide product feedback, all in the context of real workflows. What defines FDE is accountability for the value a system delivers in production. Delivering a design document or a demo prototype alone falls short.

### AI FDE

AI FDE integrates models, agents, and tool calls into the FDE lifecycle. AI helps retrieve information, generate content, draft changes, run tests, update runbooks, and analyze logs. Forward deployed engineers remain responsible for defining identities, permissions, budgets, environment boundaries, rollback procedures, and evidence requirements.

### FDSE

FDSE stands for Forward Deployed Software Engineer, a job title used at Palantir and other companies. The title emphasizes the software engineering role. FDSEs typically write code, work with data, build applications, communicate with customers, and relay findings from the field to core product and engineering teams.

### Field Embedding

Field embedding means working in the customer’s actual business environment to understand the people, processes, systems, data, permissions, approvals, and failure paths involved. Engineers must identify systemic constraints in the field and translate them into implementable designs. Simply working on-site or passively taking requirements does not qualify.

### Business Workflow

A business workflow is a sequence of activities, decisions, data transfers, and system operations that an organization carries out to achieve a business goal. FDE focuses on whether the end-to-end workflow becomes faster, more accurate, more reliable, and easier to audit.

### Success Metrics

Success metrics are measurable criteria for determining whether an FDE engagement delivers tangible value. They typically cover business outcomes, user behavior, and engineering health. Examples include processing time, error rate, adoption rate, the share of cases that require manual workarounds, deployment frequency, recovery time, and support workload.

### Prototype

A prototype is the smallest system built to test a hypothesis about value and assess technical feasibility. Its purpose is to help the team learn. Teams should never present a prototype as a production system. Before it goes into production, they must harden it for security, access control, reliability, observability, data governance, change management, and operational handoff.

### Pilot

A pilot tests, within a controlled scope, whether a system produces consistent results with real users, data, and processes. A pilot should have a clearly defined scope, acceptance criteria, exit conditions, and a decision on whether to expand. These keep it from running indefinitely.

### Productionization

Productionization turns a working prototype into a system that can run over the long term and is maintainable, auditable, and scalable. It typically covers code quality, configuration management, release processes, identity and access management, data protection, monitoring and alerting, capacity planning, runbooks, and the transfer of responsibility.

### GitOps

GitOps is a delivery approach that uses Git as the source of declarative definitions of the desired system state. Under the [OpenGitOps](https://opengitops.dev/) principles, teams describe the desired state declaratively and keep it versioned and immutable. Automated agents pull that state and continuously reconcile the actual state with it. In FDE, GitOps makes changes to customer environments reviewable, replayable, and auditable.

### CI/CD

CI/CD stands for Continuous Integration and Continuous Delivery or Deployment. Continuous integration emphasizes frequent code integration and fast feedback through automated builds and tests. Continuous delivery keeps verified code ready to deploy at any time. Continuous deployment automatically deploys code to production once it passes all gates. In FDE, the CI/CD pipeline should capture artifact digests, test results, SBOMs, provenance, and evidence of release approval together.

### IaC / Infrastructure as Code

Infrastructure as code uses code or declarative configuration to manage cloud resources, networks, permissions, databases, and runtime environments. Terraform, OpenTofu, Pulumi, and Crossplane are all part of this ecosystem. FDE teams use infrastructure as code to reduce manual changes, control drift, and preserve evidence of approval. Uniformity for its own sake is not the goal.

### Observability

Observability is the ability to understand a system’s internal state through signals such as metrics, logs, traces, and events. For a classification of the core signals, see [OpenTelemetry](https://opentelemetry.io/docs/concepts/signals/) on metrics, logs, and traces. In FDE, observability is part of the deliverable from the outset, not an add-on after launch.

### Service Level Objective

A service level objective (SLO) is a reliability commitment for a user-facing aspect of system behavior. An SLO typically consists of a service level indicator (SLI) and a target threshold. FDE teams should derive SLOs from critical business workflows. CPU utilization or process availability alone is insufficient.

### SRE

SRE stands for Site Reliability Engineering. It applies software engineering methods to operating systems in production. Core concepts include SLIs, SLOs, error budgets, alerting, incident response, and blameless postmortems. FDE draws on SRE to establish measurable reliability commitments and feedback mechanisms after launch. It does not require the customer’s on-site staff to become an operations team.

### Platform Engineering

Platform engineering provides self-service capabilities to development and operations teams. It typically covers developer portals, templates, environment orchestration, permissions, pipelines, observability, and governance rules. In FDE, platform engineering turns work from one field engagement into reusable capabilities so teams need not rebuild the underlying infrastructure for each customer project.

### DORA

DORA stands for DevOps Research and Assessment. The term commonly refers to Google Cloud’s DORA research program and its software delivery performance metrics. The current DORA software delivery metrics are deployment frequency, change lead time, failed deployment recovery time, change fail rate, and deployment rework rate. FDE teams should use DORA metrics alongside the customer’s business KPIs and SLOs to avoid making delivery speed the sole objective.

### SPACE

SPACE is a framework for measuring developer productivity across five dimensions: Satisfaction and well-being, Performance, Activity, Communication and collaboration, and Efficiency and flow. It reminds teams that commit counts, hours worked, or deployment counts alone cannot measure engineering productivity.

### SBOM

SBOM stands for Software Bill of Materials. It records software components, versions, suppliers, dependencies, licenses, and identifiers. As described in [CISA’s SBOM guidance](https://www.cisa.gov/topics/information-communications-technology-supply-chain-security/sbom), an SBOM helps organizations understand software supply chain risks and determine what a vulnerability affects.

### ML-BOM / AIBOM

An ML-BOM, or machine learning bill of materials, describes models, datasets, training or fine-tuning processes, dependencies, environments, and model transparency information. When the customer’s toolchain supports it, teams should use a standardized ML-BOM format such as CycloneDX to describe model assets. Projects may use AIBOM as an internal name for an AI asset inventory that adds prompts, evaluation sets, tools, RAG indexes, model routing, and runtime policies. It should not replace a standard ML-BOM.

### SLSA

SLSA stands for Supply-chain Levels for Software Artifacts. It is a framework for maintaining the integrity of the software artifact supply chain. In FDE projects, [SLSA](https://slsa.dev/spec/latest/) makes build origins, build processes, and released artifacts traceable and verifiable. This reduces supply chain risks from patches applied in the field and customer-specific builds.

### Provenance

Provenance is verifiable information about which builder, inputs, and build process produced an artifact. In SLSA, teams typically distribute and verify provenance as an attestation. FDE projects should go beyond storing provenance files. Deployment gates should verify the subject digest, builder identity, source revision, build type, signature chain, and permitted build parameters.

### Evidence Package

An evidence package is a collection of materials that demonstrate, during delivery, release, change management, compliance review, or customer handoff, that a system can be operated, audited, rolled back, and transferred. A release evidence package ties artifacts, SBOMs/ML-BOMs, signatures, provenance, tests, and approvals to a specific release. A change evidence package documents a specific change to configuration, models, data, or permissions. A project or compliance evidence package supports audits and customer acceptance. A handoff package includes the runbooks, access procedures, training, and outstanding risks the customer needs to take over the system.

### Feature Flag / Feature Toggle

A feature flag separates code deployment from feature availability. It lets teams control which code path runs based on the user, tenant, region, role, or runtime state. Flags can reduce release risk, but they also introduce combinations of states and long-term maintenance costs. Each flag should have an owner, a safe default, monitoring metrics, an expiration date, and removal criteria.

### RAG

RAG stands for Retrieval-Augmented Generation. It retrieves external knowledge and supplies the evidence to a model to generate an answer. In FDE, RAG is a systems engineering effort that covers integrating customer knowledge, managing the chain of evidence, controlling access, and evaluating answers. It involves much more than a vector database and a prompt.

### Agent

An agent is an AI system that can reason and act across multiple steps based on a goal, context, and feedback from tools. Enterprise agents typically need tool calling, permission boundaries, state management, audit records, human takeover, and failure recovery mechanisms. Without these controls, an agent qualifies only as experimental automation.

### Tool Use

Tool use is the ability of a model or agent to invoke external functions, APIs, search services, databases, code execution environments, or business systems. FDE projects should treat tool calls as production interfaces. Each tool needs a schema, permissions, auditing, error handling, and explicit rules for prohibited actions.

### Context Window

A context window is the amount of context a model can accept and process in a single request. Larger windows are not always better. Excessive context increases cost, latency, and the risk of prompt injection. FDE teams should test context budgets, trimming rules, and evidence priorities.

### Token Budget

A token budget caps token consumption and spending for a task, tenant, or workflow. It controls both cost and reliability. When the system exceeds its budget, it should reduce functionality, trim context, switch models, or hand the task to a person. It must never call the model in an endless loop.

### Hallucination

A hallucination occurs when a model generates content that lacks supporting evidence, contradicts facts, or exceeds the scope of its authorization. FDE projects should limit the business impact of hallucinations through citations in RAG responses, structured outputs, evaluations, human review, refusal policies, and a process for acting on audit findings. Prompts alone are insufficient.

### Model Card

A model card documents a model’s intended uses, the scope of its training data, evaluation results, limitations, risks, and applicable scenarios. When FDE teams use third-party or local models, they should include model cards in the evidence required for launch. If no model card is available, the team must document equivalent information.

### System Card

A system card describes the complete AI system. Beyond the model, it covers tools, data, permissions, human–AI collaboration, evaluations, monitoring, and known limitations. It more closely reflects the scope of an FDE delivery than a model card does because the customer uses the entire system.

### LLMOps

LLMOps encompasses the practices used to develop, evaluate, deploy, monitor, and govern large language model applications. It differs from traditional MLOps in the need to manage prompts, context, retrieval corpora, tool calls, model versions, nondeterministic outputs, cost, latency, and security risks.

### MLOps

MLOps encompasses engineering practices for machine learning models from experimentation and training through deployment and monitoring. It focuses on managing datasets, features, training pipelines, model registration, online serving, and drift. LLMOps overlaps with MLOps but places greater emphasis on prompts, context, RAG, tool calls, and nondeterministic outputs.

### Human–AI Collaboration

Human–AI collaboration means that people and AI systems share responsibility for tasks, approvals, corrections, and decisions within the same business process. FDE projects should specify which actions can run automatically, which require human confirmation, when a person must take over, and how the system retains auditable evidence.

### Platformization

Platformization turns capabilities that recur across field engagements into standard interfaces, templates, tools, governance rules, and self-service offerings. It reduces the cost and operational risk of repeated deliveries while accommodating necessary differences among customers.

### Productization

Productization turns validated, reusable capabilities with clear business meaning from field engagements into product features with a roadmap, versions, support commitments, and a long-term owner. Platformization focuses on reusing the infrastructure that supports delivery. Productization focuses on domain capabilities that users can understand, purchase, and adopt, and that product teams can continue to develop.

### IDP

IDP stands for Internal Developer Platform. An IDP typically brings together a service catalog, templates, environments, pipelines, permissions, runbooks, and access to observability tools in a self-service interface. Its goal is to reduce the cognitive load on teams delivering and operating software.

### ADR

ADR stands for Architecture Decision Record. This brief document captures the context, options, decision, consequences, and conditions for revisiting a significant technical choice. FDE teams use ADRs to ensure that decisions made in the field are documented beyond meetings and chat histories.

### Customer Autonomy

Customer autonomy is the customer team’s ability to operate, maintain, extend, and govern the system independently. A mature FDE project typically meets its exit criteria when the customer understands the system’s boundaries, can handle routine changes and troubleshoot common failures, and knows when to escalate for help. The engineers’ departure alone does not meet those criteria.

### MCP

MCP stands for Model Context Protocol. Anthropic open-sourced it in 2024. This book consistently cites the [Model Context Protocol 2026-07-28 specification](https://modelcontextprotocol.io/specification/2026-07-28), the current revision. It removes the initialization handshake and protocol-level sessions from the previous revision, `2025-11-25`, making the protocol stateless. Roots, Sampling, and Logging have entered a deprecation period of at least twelve months. They remain available, but new implementations should avoid them. The book deliberately pins the version so that all references point to the same specification. MCP defines standard interfaces between LLM applications and external data sources and tools. Clients, hosts, and agent frameworks that support MCP can reuse tools without a separate adapter for each model SDK. According to public information from the Linux Foundation, MCP has joined the Agentic AI Foundation. Neutral protocol governance does not make production use secure by default. Teams must still manage MCP servers as supply chain assets and govern tool permissions.

### Ontology

In this book, ontology refers specifically to the semantic object layer in platforms such as Palantir Foundry. Palantir Foundry’s [Ontology documentation](https://www.palantir.com/docs/foundry/ontology/overview) describes how tables, properties, relationships, and actions map to objects expressed in business terms. Data pipelines, applications, and AI agents can then work with shared concepts instead of each integrating directly with raw tables.

### Evals

Evals are repeatable evaluation sets and procedures for LLM and agent systems. They typically include sample inputs, expected behavior, scoring functions, and regression reports. Evals are a core LLMOps deliverable. Offline evals serve as release gates, while online evals monitor drift and quality.

### Prompt Injection

In prompt injection, an attacker embeds malicious instructions in a model’s context through user input, retrieved documents, web pages, or tool outputs to steer the model away from its intended behavior. [OWASP LLM01](https://owasp.org/www-project-top-10-for-large-language-model-applications/) is a starting point for assessing prompt injection risks. Defenses include separating inputs by trust level, labeling trusted content, granting tools only the permissions they need, and auditing outputs.

### Guardrail

A guardrail is a policy layer at the boundaries where a model receives input, produces output, or calls tools. It blocks policy violations, sensitive data leaks, unauthorized actions, and anomalous call patterns. Guardrails enforce policy and monitor behavior independently of the model’s own capabilities.

### Service Mesh

A service mesh inserts sidecars or a proxy layer into communication paths between services to handle identity, encryption, retries, traffic control, and observability consistently. Common implementations include [Istio](https://istio.io/) and Linkerd. In environments with multiple teams and tenants, FDE teams often use a service mesh to enforce zero trust policies on service-to-service calls.

### Lakehouse

A lakehouse combines data lake and data warehouse architectures. It builds structured analytics capabilities such as transactions, schemas, and SQL on object storage and open table formats such as Delta, Iceberg, and Hudi. Batch processing, stream processing, BI, and ML can all share the same data, reducing the governance burden of maintaining multiple copies.

### Data Contract

A data contract is an enforceable agreement between data producers and consumers on fields, semantics, SLAs, and change procedures. It typically lives in a code repository as a schema, tests, version information, and ownership metadata. CI validates the contract. The goal is to manage data as a product rather than a by-product. ODCS stands for Open Data Contract Standard, a vendor-neutral specification for data contracts.

### Semantic Layer

A semantic layer centrally defines entities, dimensions, measures, metrics, and reusable queries. It lets BI tools, notebooks, product applications, and AI assistants access data using the same business definitions. This prevents definitions from drifting as teams copy and modify SQL independently.

### Lineage

Lineage traces data from source systems to downstream reports, models, applications, and actions. Technical lineage focuses on tasks, tables, columns, and run records. Business lineage focuses on the impact on metrics, decisions, and processes.

### OpenLineage

OpenLineage is an open standard for representing data lineage events. Its core concepts include run, job, dataset, and facets. It is well suited to emitting runtime lineage in a standard format from orchestration, transformations, queries, and data quality results.

### OpenMetadata

OpenMetadata is an open-source metadata and governance platform that supports data discovery, lineage, quality, data contracts, ownership, and collaboration. FDE projects can use it or similar platforms to bring together a data product’s owner, contracts, quality results, and relationships with consumers on its asset catalog page.

### Bounded Context

A bounded context is a concept from domain-driven design that defines the semantic boundaries within which a domain model applies. The same term, such as “order,” may have different meanings and lifecycles in different contexts. FDE teams use bounded contexts to define the responsibilities of services, datasets, and AI agents and avoid misapplying a generic model across contexts.

### Zero Trust

As defined in [NIST SP 800-207](https://csrc.nist.gov/pubs/sp/800/207/final), zero trust grants no implicit trust to assets or user accounts based solely on their physical or network location. Access decisions are made dynamically for each request under the principle of least privilege. The industry often summarizes this approach as “never trust, always verify,” though that wording does not come from SP 800-207. Zero trust requires a dynamic assessment of identity, device, context, and policy for every access request, without relying on the network perimeter. In field engagements, FDE teams apply it through identity management, permissions, approvals, auditing, and granting only the privileges needed to perform each action.
