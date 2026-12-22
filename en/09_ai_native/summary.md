## 9.6 Chapter Summary

**An AI use case is ready for production only when the enterprise can run, audit, and improve it. The more capable the model, the more clearly the team must specify what it may see, what it may do, and when it hands over to a person.**

- **Deployment bottlenecks.** Work backward from business actions to choose use cases. Define the workflow, roles, data sources, metrics, and actions that must stay manual first.
- **LLM application architecture.** Version context, tools, output validation, observability, and auditing together with prompts. Components outside the model enforce permissions and budgets.
- **RAG.** Permissions take effect before chunks reach the model. Measure retrieval and generation separately, and decline to answer when there is no evidence.
- **Agent workflows.** Establish control before granting autonomy. Use an explicit state machine, action categories, budgets, and stopping conditions to limit damage and make every step reviewable.
- **Human–AI collaboration.** The risk of an action determines where people step in. Bind approvals to what will actually run, and feed corrections into the knowledge base and evaluation sets.

Before moving on to Chapters 10–12, the team should deliver a use case description (workflow, roles, data sources, metrics, and actions that must not be automated), a permission matrix, a RAG index contract, a tool registry, a human–AI collaboration policy, and a rollback path. Chapter 10 uses these artifacts to build the evaluation set, trace schema, and regression gates. Chapter 11 integrates them into production readiness checks and cutover. Chapter 12 uses the same fields to organize alerts, runbooks, and operational reviews.
