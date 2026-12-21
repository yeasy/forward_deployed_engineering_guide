# Delivery Evidence Package Templates

The quality of an FDE project ultimately shows in a set of evidence packages that others can review, take over, and reuse. These packages should let the customer’s designated owner, platform team, security and compliance teams, on-call staff, and successors answer the same question. Why is this system ready for production, who can respond if something goes wrong, and what needs to be checked again at the next change?

This appendix brings together fields introduced throughout the book in templates you can copy. Adapt them to the customer’s contract, industry regulations, data classification, and internal processes. Before including customer data, screenshots, logs, traces, tickets, or chat records, document the sensitivity level, masking and minimization measures, access scope, retention period, and responsibility for deletion.

## A.1 Facts and Constraints Table

During discovery, keep interviewees’ opinions, verified system facts, and untested hypotheses separate. Each record should identify its source and the next verification step.

| Field | What to Enter |
| --- | --- |
| record_id | Use a stable identifier such as `FACT-001` or `HYP-003`. |
| Type | `fact`, `opinion`, `hypothesis`, `constraint`. |
| Topic | Business, systems, data, permissions, compliance, organization, conflicting definitions, and so on. |
| Conclusion | Write one statement that the team can discuss. Avoid combining multiple judgments in one row. |
| Source | System name, log query, ticket, interviewee, meeting minutes, screenshot, or authorized sample. |
| Time window | Specify the period covered by the data or observations. |
| Data boundaries | Sample scope, masking method, who has access, retention period, and responsibility for deletion. |
| Confidence | High, medium, or low. Do not make requirements commitments based directly on low-confidence records. |
| How to verify | Query, dashboard, ticket link, sample path, or person responsible for verification. |
| Next action | Collect more samples, identify the owner, reconcile records, run an offline replay, discard a hypothesis, and so on. |
| Decision impact | Indicate whether the record affects requirements slicing, architectural boundaries, production gates, or risk acceptance. |

Example:

| record_id | Type | Topic | Conclusion | Source | Time Window | Confidence | Next Action |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `FACT-001` | fact | Business | The median time to identify the cause of an order exception manually is 18 minutes | Authorized ticket samples and daily operations reports | Last 4 weeks | High | Check the metric definition against a sample and establish a baseline |
| `HYP-002` | hypothesis | Data | The causes of payment failures can be reconstructed from transaction events and refund cases | Payment system field documentation and operations interviews | To be verified | Medium | Select 50 samples and replay the chain of evidence for each |
| `CON-003` | constraint | Compliance | Verbatim customer support chats must stay out of the model context | Security and compliance review | Current pilot | High | Retain only masked excerpts describing the cause and evidence IDs |

During discovery, link the facts table to a set of working artifacts so the findings inform execution beyond the meeting minutes.

| Artifact | Minimum Fields | Criteria for Advancing to the Next Phase |
| --- | --- | --- |
| Customer environment map | Business goals, triggering events, participating roles, key systems, data flows, decision points, failure recovery, unknowns | The map explains how the problem arises in the actual workflow, and each key role has an owner |
| Domain language package | Terms, states, events, bounded contexts, ambiguities, owner responsible for resolving disputes | Each term means the same thing across business, data, and system contexts, or the team has documented the conflicts |
| Requirements slice canvas | User story, inputs, outputs, acceptance thresholds, exclusions, high-risk triggers, exit criteria | The slice is small and complete enough to deliver end-to-end value beyond a single feature |
| Risk hypothesis validation plan | Hypothesis, consequences of failure, validation method, samples, owner, stop/go criteria | The team can run an experiment to address the largest uncertainty without increasing production risk if it fails |

## A.2 Architecture Decision Record

An architecture decision record (ADR) documents what the team decided and why it chose that approach. For FDE projects, it should also include evidence from the customer site, customer responsibilities, and review triggers.

| Field | What to Enter |
| --- | --- |
| adr_id | A stable identifier such as `ADR-ORDER-001`. |
| Status | proposed, accepted, superseded, deprecated. |
| Decision title | Describe the architectural trade-off in one sentence. |
| Supporting evidence | Link to the facts table, domain model, risk hypotheses, and existing system constraints. |
| Decision | State the chosen approach and explicitly identify the approaches the team will not pursue. |
| Alternatives | List at least 1–2 viable alternatives and explain why the team rejected them. |
| Scope of impact | Effects on users, systems, data, permissions, costs, operations, and migration. |
| Verification methods | Contract tests, shadow runs, sample replays, load tests, manual acceptance tests. |
| Risk acceptor | Identify the business, technical, or compliance owner who accepts the residual risk. |
| Rollback/exit | Conditions that trigger a rollback or a new decision. |
| Review triggers | Expanding the user base, introducing write operations, replacing a model, changing data sources, reaching the due date for an incident action item, and so on. |

Example:

| Field | Example Entry |
| --- | --- |
| adr_id | `ADR-ORDER-001` |
| Decision title | Start with read-only recommendations for rescheduling orders with exceptions and require human approval for writeback |
| Supporting evidence | `FACT-001` shows that manually identifying causes is time-consuming. `CON-003` restricts the use of raw chats in model context. Authorized users can query payment and fulfillment events but cannot write back directly. |
| Decision | The system generates rescheduling recommendations and links to supporting evidence. Once a dispatcher approves a recommendation, the production scheduling system writes it back through a controlled interface. |
| Alternatives | Direct automated writeback would speed up learning but leave accountability and rollback boundaries unclear. Reporting alone would carry little risk but would not let the team verify the value of the end-to-end workflow. |
| Verification methods | Run in shadow mode for 2 weeks. Provide a verifiable chain of evidence for at least 100 samples. Require human approval before every writeback. Include permissions, missing evidence, and exceptions for high-value customers in the regression set. |
| Rollback/exit | Immediately revert to read-only recommendations if evidence comes from unauthorized access, a writeback is incorrect, or a cluster of unexplained recommendations appears. |

## A.3 Engagement Model and Decision Log

FDE delivery requires an explicit cadence, clear roles, and documented decisions. Otherwise, meetings, chats, and ad hoc commitments can pull the field team in different directions. Later, the team may be unable to explain why it continued, paused, expanded the rollout, or rolled back.

| Template | Minimum Fields | Warning Signs |
| --- | --- | --- |
| Engagement Operating Model | Project goals, phases, cadence, key meetings, inputs and outputs, escalation path, decision owner | Frequent meetings but no clear entry or exit criteria |
| FDE RACI Matrix | R/A/C/I assignments for FDE, platform/SRE, business owner, data owner, security/compliance, and customer sponsor | Everyone participates in reviews, but no one has authority to accept risk |
| Project Decision Log | decision_id, context, options, decision, evidence, objections, owner, review triggers | Decisions exist only in chat logs, and successors cannot explain them |
| Weekly Value and Risk Review | Evidence of value this week, changes in risk, blockers, next experiment, recommendation to stop or expand | Reports cover task progress without reassessing value or risk |

Example decision log entry:

| decision_id | Context | Decision | Evidence | owner | Review Trigger |
| --- | --- | --- | --- | --- | --- |
| `DEC-ORDER-004` | Explanations for order rescheduling recommendations are inconsistent in samples from high-value customers | Keep recommendations read-only for high-value customers and exclude them from the limited rollout of automated writeback | Shadow run samples, records of manual revisions, customer risk tolerance | Customer operations owner | The regression set passes and the business owner accepts the residual risk |

## A.4 Production Readiness Gate Matrix

Production gates should break the question “Can we go live?” into ownership, thresholds, evidence, rollback procedures, and review criteria. The example below continues the order rescheduling scenario from the main text. The numbers are illustrative. In practice, the customer owner and platform team should calibrate them to the risks.

| Gate | Owner | Passing Threshold | Verification Evidence | Rollback Scope | Risk Acceptor | Review Triggers |
| --- | --- | --- | --- | --- | --- | --- |
| Prototype Exit | FDE Tech Lead | The team can reconstruct the key fields `Order`, `ExceptionEvent`, and `ReplanProposal` from authorized samples and generate a read-only recommendation for at least one type of exception | Sample replay records, draft field contracts, confirmation from user interviews | Stop the prototype before it enters the customer’s actual workflow | Customer operations owner | Change in sample definition or field owner |
| Hardening Ready | Platform/SRE owner | Interface contracts, trace fields, access policies, data retention policies, and evaluation sets are under version control | Contract tests, permissions review, sample traces, evaluation report | Restrict use to internal environments or offline replay | Technical lead | New write operation, data source replacement, failed evaluation regression test |
| Pilot Ready | Customer operations owner | A limited rollout can cover one region, a fixed shift team, and a few common exception types. All writebacks require human approval | Rollout plan, RACI, rollback drill, manual fallback procedure | Revert to read-only recommendations or pause expansion | Business lead | Expansion to more regions, additional exception types, impact on customer commitments |
| Production Ready | Customer business owner | SLOs, alerts, runbooks, cost caps, audit fields, and negative security tests all pass their checks | SLO card, alert configuration, runbook drill, red-team and negative regression tests, cost dashboard | Disable writeback, revert to the previous workflow, retain shadow mode | Business and compliance approvers | Changes to models, prompts, tools, schemas, or access policies |
| Handover Ready | Customer owner + platform/SRE | The customer can independently interpret dashboards, respond to alerts, roll back changes, approve exceptions, and close postmortem action items | Handover drill records, training records, access request process, list of open risks | Extend FDE support or narrow the production scope | Customer sponsor | On-call response failure, major incident, change in key personnel |

## A.5 AI Asset Inventory

When launching an AI feature, manage prompts, models, retrieval, tools, evaluations, and traces as a single set of production assets. Without an inventory, incident reviewers will struggle to answer the question “Which version caused the change?”

| Asset | Minimum Fields | Prerelease Evidence |
| --- | --- | --- |
| Prompt | prompt_id, version, owner, intended scenarios, prohibited uses, change history | Prompt diff, evaluation report, rollback version |
| Model routing | provider, model_id, region, project/API key boundaries, fallback, rate limits | Routing configuration, provider quotas, degradation drill |
| RAG index | index_id, source owner, ACL fields, refresh SLA, retention/deletion policy | Index contract, access filtering tests, plan to roll back to the previous index |
| Tool calls | tool_id, owner, environment, action category, side effects, outbound data transfers, authorized principals and permission scope, approval requirements, idempotency key, compensating actions, conditions for disabling the tool | Tool schema, negative tests for unauthorized access, approval records for write operations |
| Evaluation set | eval_set_id, sample sources, scenarios covered, scoring function, failure handling | Baseline report, regression thresholds, manually scored samples |
| Trace | trace schema, sensitivity level, sampling rate, retention period, roles with access | Masked examples, query permissions, deletion procedure |
| Cost budget | Token limit, budget by tenant/feature, hard cap, degradation strategy | Cost dashboard, budget alerts, billing reconciliation procedure |

## A.6 Release and Security Evidence Checklist

Recipients must be able to verify release and security evidence independently. Attaching an SBOM, a signature, or a scan report alone does not ensure that customers can reject deliverables that have been tampered with, exceed authorized permissions, or lack an accountable owner.

| Template | Minimum Fields | Recipient Acceptance Checks |
| --- | --- | --- |
| Release Manifest | release_id, artifact digest, source revision, builder, SBOM/ML-BOM, provenance, test report, eval set, approvals, rollback version | Verify that the digest, signature, provenance subject, builder/source/buildType, tests, and approvals all match |
| Promotion Record | Environment, candidate version, admission gates, change window, metrics to monitor, rollback owner, pause criteria | Confirm that rehearsals covered the rollout scope, observation window, and rollback procedure |
| Threat-to-Acceptance Card | `threat_id`, asset, trust boundary, abuse scenario (including the attack path), controls, negative test, expected denial/degradation/logging behavior, evidence path, owner, residual risk decision | Every open risk must have an expiration date, compensating controls, and a risk acceptor |
| Residual Risk Register | risk_id, impact, likelihood, compensating controls, risk acceptor, expiration date, review triggers | Block production release for any risk that lacks an owner, expiration date, or review trigger |
| Compliance Evidence Manifest | Regulatory/contractual clauses, evidence paths, owner, update frequency, scope, gaps | Verify that the team can locate evidence before an audit and avoid applying old evidence to a new scope |

Minimum artifact acceptance checklist:

1. Verify that the artifact digest exactly matches the digest in the release manifest.
2. Verify the signing identity or local root of trust and confirm that the signer is authorized to release the artifact.
3. Verify that the provenance subject digest, builder, source revision, build type, and external parameters comply with the release policy.
4. Verify that the SBOM/ML-BOM, test report, evaluation report, and security scans all reference the same release_id.
5. Record the pass/fail output, person who ran the checks, time, tool versions, and exception approvals in the promotion record.

## A.7 Operations Evidence Package

The operations evidence package gives teams a common vocabulary for SLOs, alerts, incidents, costs, and evidence of value. The examples below continue to use `ApprovalRecommendationQualityDrop`.

### SLO Definition Card

| Field | Example Entry |
| --- | --- |
| slo_id | `SLO-APPROVAL-QUALITY-001` |
| User journey | From generation of a procurement approval recommendation until it is ready for the approver to review |
| SLI formula | Number of recommendations that pass review / total number of high-value approval recommendations, grouped by `model_version`, `prompt_version`, and amount range |
| SLO | At least 95% of high-value approval recommendations pass review over a rolling 30-day window |
| Data sources | Approval recommendation traces, manual review results, approval system status |
| Exclusions | Customer approval system outages, samples with missing human annotations that cannot be reviewed again |
| Service owner | FDE Tech Lead, then the customer platform owner after handover |
| Business owner | Customer’s procurement operations lead |
| Error budget policy | When the budget is burning rapidly, freeze changes to models, prompts, and tools and prioritize quality regressions |
| Alert | `ApprovalRecommendationQualityDrop` |
| Runbook | `runbooks/approval-recommendation-quality.md` |
| Review triggers | Model switch, prompt change, approval policy change, change in amount thresholds, incident of SEV-2 or higher severity |

### Incident Log Entry

| Field | Example Entry |
| --- | --- |
| incident_id | `INC-2025-05-14-approval-quality` |
| SEV | SEV-2 |
| Timeline | Detected at 10:18, rolled back at 10:24, recovered at 11:05, postmortem completed the next day |
| Scope of impact | The quality of high-value procurement approval recommendations declined. The system routed 18% of new approval requests to the manual review queue |
| Key actions | Reverted to `model-a + approval-v17`, kept `model-b` running in shadow mode, and froze rollout expansion |
| Responders | FDE Tech Lead, platform SRE, customer procurement operations owner |
| Data/access impact | No unauthorized approvals. Samples marked failed were classified as `confidential`, and access was restricted |
| Residual risk | `model-b` still needs more evaluation samples for long-tail supplier categories |
| Action items | Add shadow evaluation thresholds, expand the set of failure samples, and update the runbook and customer report |

### Cost Alert Card

| Field | Example Entry |
| --- | --- |
| alert_id | `ApprovalAgentCostBurnRateHigh` |
| Budget calculation | Calculate the monthly budget by calendar month. Daily budget = monthly budget / number of days in the month. Use the customer’s financial reporting time zone throughout |
| Fast burn | Spending exceeds 2% of the monthly budget in 1 hour (about 14 times the steady rate), and the share of high-value approvals rises abnormally |
| Slow burn | Spending exceeds 5% of the monthly budget in 6 hours (about 6 times the steady rate). Open a ticket for investigation |
| Attribution dimensions | tenant, feature, model_id, prompt_version, cache_hit, tool_name, sku/resource_type, session_or_container_id, storage_class |
| Immediate containment | Reduce top-k, disable low-value explanations, switch to a lower-cost model, route work to human reviewers, or pause noncritical batch jobs |
| Prohibited actions | Never disable auditing, permission filtering, red-team regression tests, or required human review to reduce costs |

### Billing Reconciliation Entry

| Field | Example Entry |
| --- | --- |
| billing_period | `2025-05` |
| Internal estimate | Aggregate costs by trace for input/output/reasoning/cache tokens, search/grounding calls, file/vector storage, code/container sessions, guardrails/evaluations, and manual review |
| Provider bill | Aggregate by project/API key/SKU/consumed units |
| Reconciliation keys | provider_project, api_key_alias, tenant, feature, model_id, date |
| Discrepancy threshold | Investigate discrepancies over 3%. This threshold is an illustrative assumption used in this book |
| Causes of discrepancies | Exchange rates, cache discounts, retroactive SKU adjustments, missing traces, charges for retries, lingering storage, session renewals, unattributed search/grounding or guardrail/evaluation calls |
| Corrective actions | Correct the unit price table, add missing trace fields, adjust the budget dashboard, or confirm billing definitions with the provider |

### Evidence of Value Card

| Field | Example Entry |
| --- | --- |
| Business goal | Reduce rework and time spent on initial manual review of high-value procurement approval recommendations |
| Baseline window | 4 weeks before launch |
| Comparison window | Weeks 2–5 after the limited rollout |
| Sample size | Number of high-value approval recommendations, number returned by human reviewers, number of samples confirmed by the customer |
| Business metrics | Review pass rate, average initial review time, manual revision rate, escalation rate |
| Engineering metrics | SLO attainment rate, P95 latency, error budget consumption, rollback count |
| Cost metrics | Model cost per recommendation, cache hit rate, change in manual review costs |
| Risk metrics | Unauthorized access/audit gaps, unexplained recommendations, customer complaints, overdue postmortem action items |
| Decision | Expand the rollout, pause, rework, incorporate the capability into a reusable product, or continue observing in shadow mode |

## A.8 Customer Handover Checklist

Delivery is complete when the customer’s organization can take over the system. The FDE team’s ability to run it is only part of that requirement. The handover checklist should require the customer owner to conduct a hands-on drill. Signing off on the documentation alone does not count as a pass.

| Handover Item | Acceptance Check | Evidence of Passing |
| --- | --- | --- |
| Dashboard interpretation | The customer owner can explain the SLOs and the quality, cost, and business metrics | Screen recording, meeting minutes, or acceptance record |
| Alert response | On-call staff follow the runbook to handle a simulated alert | Drill logs, commit with revisions, record of failed steps |
| Rollback execution | The platform/SRE team can roll back a change or degrade service within its authorized permissions | Change ticket, command summary, recovery verification |
| Exception approval | A business or compliance approver can approve or reject a risk exception | Approval record, validity period, review triggers |
| Data governance | The data owner can explain who has access to traces, screenshots, logs, and samples and who is responsible for deleting them | Data contract, access list, deletion procedure |
| Open risks | Every open risk has an owner, expiration date, compensating controls, and a risk acceptor | Risk register, next review date |
| Further improvements | The evidence of value card and postmortem action items guide the next phase of investment | Product backlog, platform roadmap, or project plan |

If any critical handover item fails, the system should not move directly from FDE-assisted operations to unattended production. Instead, extend the observation window, narrow the user base, remove write operations, conduct additional drills, or formally transfer the risk to a customer representative with the authority to accept it.

After completing the individual templates, proceed to the [Capstone Exercise](capstone.md) to test whether all ten types of artifacts work together end to end in a single scenario. If any artifact cites an industry case study or vendor results from Chapter 14, also check the [Claims Ledger](claim_ledger.md). Do not adopt figures from external case studies directly as local acceptance targets.
