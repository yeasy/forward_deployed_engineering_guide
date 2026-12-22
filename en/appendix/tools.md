## Tool Index

This index groups tools by the capabilities they support in the FDE workflow. Before choosing a tool, answer four questions. Does the customer’s environment allow its use? Can the team maintain it? Does it reduce long-term risk? Can it produce auditable evidence?

### Developer Portals and Service Catalogs

[Backstage](https://backstage.io/docs/) supports service catalogs, technical documentation, service creation from templates, and a central portal for platform services. FDE teams can use it to give customers a unified view of their systems, owners, runtime environments, dependencies, runbooks, and deployment interfaces.

[Humanitec](https://humanitec.com/) provides Platform Orchestrator and the open source Score workload specification. It can dynamically generate application configurations and infrastructure manifests across environments and clouds. It can serve as the orchestration layer behind a portal, and it also offers its own portal.

[Port](https://www.port.io/) is a SaaS developer portal with configurable catalogs, self-service actions, and scorecards. It suits customers who want to launch a portal quickly without hosting Backstage themselves.

[Cortex](https://www.cortex.io/) complements its service catalog with engineering health scorecards and self-service workflows. It suits organizations that use quantitative metrics to manage engineering maturity.

### Containers and Cloud-Native Platforms

[Kubernetes](https://kubernetes.io/docs/) is the de facto standard for container orchestration. It supports containerized applications, declarative deployments, elastic scaling, and self-healing. Service meshes such as [Istio](https://istio.io/latest/docs/) can manage east-west traffic, provide mutual TLS, split traffic, and enforce policies. Introduce a service mesh only when the benefits clearly justify the added complexity.

### GitOps and Delivery Controls

[Argo CD](https://argo-cd.readthedocs.io/) and [Flux](https://fluxcd.io/flux/) pull the desired state of Kubernetes applications from Git, Helm, or OCI artifacts and continuously reconcile it with the actual state in the cluster. Along with automating deployments, they keep the desired state, change history, rollback procedures, and approval evidence consistent across customer environments.

### Infrastructure as Code

[Terraform](https://developer.hashicorp.com/terraform/intro), [OpenTofu](https://opentofu.org/docs/), [Pulumi](https://www.pulumi.com/docs/iac/), and [Crossplane](https://docs.crossplane.io/) can manage cloud resources and platform abstractions. Terraform and OpenTofu are particularly well suited to declarative resource lifecycle management. Pulumi lets teams encapsulate infrastructure capabilities in general-purpose programming languages. Crossplane exposes external cloud resources through Kubernetes APIs.

### Reproducible Pipelines

[Dagger](https://docs.dagger.io/) expresses build, test, release, and runtime tasks as programmable pipelines. It suits teams that need to reproduce delivery steps locally, in CI, and in customer environments. In FDE projects, it reduces the risk that a delivery process will run only on one engineer’s machine.

### Reliable Workflows

[Temporal](https://docs.temporal.io/) supports long-running transactions, cross-system workflows, approvals, retries, compensating actions, and failure recovery. Integrations at customer sites often involve ERP, CRM, ticketing, warehousing, payments, human approvals, and third-party APIs. These workflows are typically more complex than a single HTTP request. A reliable workflow engine reduces the amount of exception handling that teams have to write themselves.

### Data Orchestration

[Dagster](https://docs.dagster.io/) emphasizes data assets and works well for organizing pipelines around data products, lineage, and quality. [Apache Airflow](https://airflow.apache.org/docs/apache-airflow/stable/) emphasizes workflow scheduling and suits organizations with many existing DAGs, batch jobs, and an established enterprise scheduling ecosystem. FDE teams should choose based on the customer’s existing systems and governance goals.

### Data Governance and Quality

[OpenLineage](https://openlineage.io/) can standardize lineage events. [OpenMetadata](https://docs.open-metadata.org/) supports metadata management, lineage, data quality, ownership, and governance. [Great Expectations](https://docs.greatexpectations.io/) lets teams define and validate data quality rules. Together, these tools help teams explain how data products work, establish accountability, and manage changes.

### AI Application Orchestration

[LangGraph](https://docs.langchain.com/oss/python/langgraph/overview) supports stateful agent workflows with tool calls, human participation, and resumable execution. [LlamaIndex](https://developers.llamaindex.ai/python/framework/) focuses on connecting to enterprise knowledge sources, indexing, retrieval, and RAG applications. FDE teams should use both within a framework for access control, evaluation, observability, and auditing.

### Vector Search and Knowledge Indexing

[Milvus](https://milvus.io/docs/overview.md), [Weaviate](https://docs.weaviate.io/weaviate), [Qdrant](https://qdrant.tech/documentation/), and [pgvector](https://github.com/pgvector/pgvector) can provide the vector search layer for enterprise RAG. Along with benchmark results, consider ACL filtering, metadata schemas, backup and recovery, hybrid search, reranking, tenant isolation, and the operations team’s existing database expertise.

### Evaluation and Regression Testing

[Ragas](https://docs.ragas.io/), [promptfoo](https://www.promptfoo.dev/docs/intro/), [Langfuse](https://langfuse.com/docs), [Arize Phoenix](https://arize.com/docs/phoenix), and [Braintrust](https://docs.braintrust.dev/) support offline evaluation, trace analysis, and regression gates for LLMs, RAG systems, and agents. The OpenAI Evals API and dashboard shut down on November 30, 2026. Existing evaluations can move to promptfoo with the [official migration guide](https://developers.openai.com/api/docs/guides/evals). FDE teams should define task samples, scoring functions, and procedures for handling failures before choosing tools.

### Guardrails and Runtime Protection

[NVIDIA NeMo Guardrails](https://docs.nvidia.com/nemo/guardrails/about-nemo-guardrails-library/overview), [Llama Guard](https://dev.meta.ai/llama/docs/model-cards-and-prompt-formats/llama-guard-3), [Amazon Bedrock Guardrails](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html), and [Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) can enforce content safety policies, trigger refusals, apply policy constraints, and block high-risk outputs. They cannot replace identity management, authorization, or auditing. They provide one layer of control over model inputs, model outputs, and tool execution.

### AI Gateways and Model Routing

[LiteLLM](https://docs.litellm.ai/), [Portkey](https://portkey.ai/docs), [Agent Router](https://theagentrouter.ai/docs/) (formerly Envoy AI Gateway), [Kong AI Gateway](https://developer.konghq.com/ai-gateway/), and cloud providers’ model gateways can centralize model calls, rate limiting, retries, cost tagging, caching, auditing, and provider switching. When introducing an AI gateway at a customer site, FDE teams should determine whether it processes sensitive data or logs prompts, how it integrates with existing identity and logging systems, and whether it can record provider/model routing, fallback events, guardrail decisions, and cost attribution fields.

### AI Platforms and Model APIs

[Claude / Anthropic API](https://platform.claude.com/docs/en/home) provides access to the Claude model family, tool calling, and long contexts. It can serve as a common entry point for internal agents, customer-facing applications, and offline evaluations. For projects involving medical, private, or regulated data, check the contract first. Anthropic’s commercial terms incorporate its [DPA](https://privacy.claude.com/en/articles/7996862-how-do-i-view-and-sign-your-data-processing-addendum-dpa), while access through a third-party platform is governed by that platform’s terms. A BAA must be arranged separately. Consult [Anthropic’s BAA guidance](https://support.claude.com/en/articles/8114513-business-associate-agreements-baa-for-commercial-customers) to verify which products and API features are covered, the HIPAA-ready configuration, ZDR requirements, and exclusions for third-party integrations.

[Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/) (formerly Azure AI Foundry, renamed in November 2025) integrates a model catalog, agents, evaluations, and responsible AI tools on Azure. It suits customers already in the Microsoft ecosystem who need private networking and compliance audits.

[Amazon Bedrock](https://docs.aws.amazon.com/bedrock/) hosts models from multiple providers within AWS Regions, along with Guardrails and Knowledge Bases. Integration costs are relatively low for projects that already manage data and permissions on AWS. The original Bedrock Agents is now called Agents Classic and no longer accepts new customers. New agent projects should use [Amazon Bedrock AgentCore](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html).

[Google Gemini platform](https://docs.cloud.google.com/gemini/platform) (formerly Vertex AI, then Gemini Enterprise Agent Platform) brings together the Gemini model family, Model Garden, Pipelines, and Model Registry on GCP. It suits projects that need TPUs, BigQuery data, or deep integration with Google Workspace workflows.

### Model and Experiment Governance

[MLflow](https://mlflow.org/docs/latest/) supports experiment tracking, model registration, evaluation, and lifecycle management. [Ray](https://docs.ray.io/) can scale Python, machine learning, and inference workloads. Both suit teams moving from single-machine prototypes to repeatable, traceable AI workloads on clusters.

### Supply Chain Security

[SLSA](https://slsa.dev/spec/latest/), [Sigstore](https://docs.sigstore.dev/), [CycloneDX](https://cyclonedx.org/specification/overview), [SPDX](https://spdx.dev/about/overview/), and [in-toto](https://in-toto.io/docs/getting-started/) are key parts of the software supply chain security ecosystem. At a minimum, FDE teams should understand artifact provenance attestations, signature verification, software bills of materials, and predeployment checks.
