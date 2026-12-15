## 2.6 Chapter Summary

Discovery turns a broad request into a testable engineering problem. Examine the business context, gather evidence, identify constraints, model the workflow in shared terms, prioritize small changes, and test the riskiest assumptions. Before work begins, the team should know what will change, why, which limits apply, and how to judge the first result.

Connect each business trigger to a measure of success, each system and data finding to organizational constraints, and each domain term to a process state. Give every proposed slice acceptance criteria and every material risk a test. This record helps keep scope and ownership clear throughout prototyping, piloting, and rollout.

The external references in this chapter suggest several practical steps. Use DORA's [DevOps capabilities](https://dora.dev/capabilities/) to assess system-wide delivery and operational capabilities. Use Martin Fowler's [Bounded Context](https://martinfowler.com/bliki/BoundedContext.html) to establish where domain language applies. Use [Atlassian User Stories](https://www.atlassian.com/agile/project-management/user-stories) and the [Scrum Guide 2020](https://scrumguides.org/scrum-guide.html) to organize goals, value, and testable increments. Use NIST [SP 800-30 Rev.1](https://csrc.nist.gov/pubs/sp/800/30/r1/final), OWASP's [Threat Modeling](https://owasp.org/www-community/Threat_Modeling), and the [LLM Top 10 2025](https://genai.owasp.org/llm-top-10/) to model risks in ways that allow teams to discuss, test, and mitigate them.

```mermaid
flowchart LR
  A["Vague request"] --> B["Facts"]
  A --> C["Constraints"]
  B --> D["Domain model"]
  C --> D
  D --> E["Requirement slice"]
  E --> F["Risk validation"]
  F --> G["Starting point for prototyping and architecture"]
```

| Chapter Artifact | Assessment Criteria |
| --- | --- |
| Field map | Describes roles, processes, systems, data, and exception paths |
| List of facts and constraints | Every conclusion has a source, and every unknown has a corresponding validation step |
| Domain language package | Key terms, states, events, context owners, and boundaries have no obvious ambiguities |
| Requirement slice | Small but complete. Identifies the user, value, acceptance criteria, exclusions, decision owner, and implementation approach (rules/automation/agent) |
| Validation plan | Every experiment has thresholds, and its results can change subsequent decisions |
| Data and operating boundaries | Specifies authorization to use samples, masking methods, audit fields, human takeover procedures, and alert owners |

The next task is to use this evidence to define system boundaries, integration methods, and data contracts. Decide what to build now, what only needs testing, and what to exclude before committing to an architecture.
