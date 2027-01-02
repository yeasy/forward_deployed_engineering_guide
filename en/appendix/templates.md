# Delivery Evidence Package Templates

An evidence package should let the customer owner, platform team, security and compliance teams, on-call staff, and successors answer three questions. Why is this system ready for production? Who can respond if something goes wrong? What needs to be checked again at the next change?

This appendix gathers the main fields used throughout the book into templates you can copy. For the technical debt register, feedback form, rollback matrix, and runbook fields, see 3.5.3, 4.4.1, 11.4.2, and 12.4.3. Adapt them to the customer’s contract, industry regulations, data classification, and internal processes. All IDs, dates, and figures in the examples are illustrative.

Attach the six items below to any material that contains customer data, screenshots, screen recordings, logs, traces, tickets, or chat records. Wherever a later template lists “data handling” as a field, fill in these six items. If any item is blank, do not collect or keep the material.

| Data Handling Field | What to Enter | Example |
| --- | --- | --- |
| Sensitivity level | Use the customer’s data classification. If there is none, use public, internal, sensitive, or restricted | Sensitive |
| Purpose and authorization | Permitted uses, prohibited uses, and the person who authorized access | Only for checking the handling time of order exceptions. Not for training. Authorized by the customer data owner |
| De-identification and minimization | Which fields are kept, and whether the others are masked, summarized, or removed | Keep hashed ticket IDs and timestamps. Remove customer names, contact details, and chat text |
| Access roles | Name each role and when its access ends. “The project team” is not specific enough | FDE field lead and operations analyst, revoked on the day the pilot ends |
| Retention period | Start date and duration | 90 days from collection, or the period in the contract if it differs |
| Person responsible for deletion | One named person, and where the deletion record is kept | Customer data owner. The deletion record goes in the evidence package |

## A.1 Facts and Constraints Table

During discovery, keep interviewees’ opinions, verified system facts, and untested hypotheses separate. Each record should identify its source and the next verification step.

| Field | What to Enter |
| --- | --- |
| record_id | A stable identifier such as `FACT-001` or `HYP-002`. |
| Type | `fact`, `opinion`, `hypothesis`, or `constraint`. |
| Topic | Business, systems, data, permissions, compliance, organization, conflicting definitions, and so on. |
| Conclusion | One statement that the team can discuss. Do not combine several judgments in one row. |
| Source | System name, log query, ticket, interviewee, meeting minutes, screenshot, or authorized sample. |
| Date recorded and time window | The date of the record and the period covered by the data or observations. |
| Data handling | Sample scope, plus the six items at the start of this appendix. |
| Confidence | High for system records or repeatable queries. Medium for authorized samples, screenshots, or consistent accounts from several people. Low for one person’s judgment or recollections that cannot be checked. Do not base requirements commitments directly on low-confidence records. |
| How to verify | Query, dashboard, ticket link, or sample path. |
| Owner | The person who verifies the record and carries out the next action. |
| Next action | Collect more samples, identify the owner, reconcile records, run an offline replay, discard a hypothesis, and so on. |
| Decision impact | Whether the record affects requirements slicing, architectural boundaries, production gates, or risk acceptance. |

The example shows only the key fields.

| record_id | Type | Conclusion | Source and Time Window | Data Handling | Confidence | Owner | Next Action |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `FACT-001` | fact | The median time to identify the cause of an order exception manually is about 18 minutes | Ticket exports and processing timestamps from the past two weeks | See the six example entries above | High | Operations analyst | Check the definition against a sample of 50 orders and establish a baseline |
| `HYP-002` | hypothesis | The causes of payment failures can be reconstructed from transaction events and refund cases | Payment system field documentation and an interview with the operations supervisor | No customer data | Low | Data lead | Select 50 authorized samples and replay the chain of evidence for each |
| `CON-003` | constraint | Verbatim customer support chats must stay out of the model context | Minutes of the security and compliance review, applicable to the current pilot | No customer data | High | Security and compliance lead | Retain only de-identified excerpts describing the cause and evidence IDs |

During discovery, link the facts table to a set of working artifacts so the findings do not stop at the meeting minutes.

| Artifact | Minimum Fields | Criteria for Advancing to the Next Phase |
| --- | --- | --- |
| Customer environment map | Business goals, triggering events, participating roles, key systems, data flows, decision points, failure recovery, unknowns | The map explains how the problem arises in the actual workflow, and each key role has a named contact |
| Domain language package | Terms, states, events, bounded contexts, ambiguities, owner responsible for resolving disputes | Each term means the same thing across business, data, and system contexts, or the team has documented the conflict and who resolves it |
| Requirements slice canvas | User, user story, trigger, inputs, outputs, acceptance thresholds, high-risk triggers, data boundaries, exclusions, exit criteria, owner | The slice delivers end-to-end value beyond a single feature |
| Risk hypothesis validation plan | Hypothesis, consequences of failure, validation method, samples, thresholds for pass, partial pass, and failure, the decision each result leads to, owner | The team can run an experiment to address the largest uncertainty without increasing production risk if it fails |

## A.2 Architecture Decision Record

Besides the decision and its reasons, an architecture decision record (ADR) should include evidence from the customer site, customer responsibilities, and review triggers. Do not rewrite an accepted ADR. If the decision no longer holds, write a new one to replace it.

| Field | What to Enter | Example |
| --- | --- | --- |
| adr_id | A stable identifier | `ADR-ORDER-001` |
| Status | proposed, accepted, superseded, or deprecated. If superseded, link to the new record | accepted |
| Date and decision-makers | The date the decision takes effect and the people with authority to make it | 2025-12-08, customer business owner and platform/SRE owner |
| Decision title | The architectural trade-off in one sentence | Start with read-only recommendations for rescheduling orders with exceptions, then write back after human approval |
| Supporting evidence | Links to the facts table, domain model, risk hypotheses, and existing system constraints | `FACT-001` shows that identifying causes manually is time-consuming. `CON-003` restricts the use of raw chats in model context. The production scheduling system allows authorized queries but does not offer direct writeback |
| Decision | The chosen approach and the approaches the team will not pursue | The system generates rescheduling recommendations with links to evidence. Once a scheduler approves a recommendation, it is written back through a controlled interface of the production scheduling system. There is no automatic writeback |
| Alternatives | At least one viable alternative and why the team rejected it | Automatic writeback would remove the approval step but leave accountability and rollback boundaries unclear. Reporting alone would carry little risk but would not let the team verify end-to-end value |
| Consequences and scope of impact | Benefits, costs, and effects on users, systems, data, permissions, costs, operations, and migration | Mistakes can be caught before writeback. Approval limits processing speed. The team must add approval records, idempotency keys, and writeback auditing |
| Verification methods | Contract tests, shadow runs, sample replays, load tests, manual acceptance tests | Run in shadow mode for 2 weeks. Provide a verifiable chain of evidence for at least 100 samples. Require human approval before every writeback. Include permissions, missing evidence, and exceptions for high-value customers in the regression suite |
| Risk acceptor | The business, technical, or compliance owner who accepts the residual risk | Customer business owner |
| Rollback/exit | Conditions that trigger a rollback or a new decision | Revert to read-only recommendations immediately after one use of unauthorized evidence, one incorrect writeback, or three unexplained recommendations in a week |
| Review triggers | Expanding the user base, introducing write operations, replacing a model, changing data sources, reaching the due date for an incident action item, and so on | A new plant, a request for automatic writeback, a model change, or a change to the scheduling interface |

## A.3 Engagement Model and Project Decision Log

Write down the cadence, roles, and decisions. Otherwise the team cannot explain later why it continued, paused, expanded the rollout, or rolled back.

| Template | Minimum Fields | Warning Signs |
| --- | --- | --- |
| Engagement Operating Model | Project goals, phases, cadence, key meetings, inputs and outputs, escalation path, decision owner | Frequent meetings but no clear entry or exit criteria |
| RACI matrix | High-risk activities, with R/A/C/I assignments for the seven roles listed in [4.1](../04_delivery/4.1_team.md). Each activity has exactly one A | Everyone participates in reviews, but no one has authority to accept risk |
| Project Decision Log | See the next table | Decisions exist only in chat logs, and successors cannot explain them |
| Weekly value and risk review | Metric window, evidence of value this week, changes in risk, blockers, next experiment, recommendation to continue, narrow the scope, stop, or request expansion | Reports cover task progress without reassessing value or risk |

Section 4.1.2 has a completed RACI example. Fill in the project decision log as follows.

| Field | Example Entry |
| --- | --- |
| decision_id | `DEC-ORDER-004` |
| Decision date and decision-maker | 2025-12-15, customer business owner |
| Evidence | Explanations for rescheduling recommendations are inconsistent in samples from high-value customers. See the shadow run samples and records of manual revisions |
| Options | Enable approved writeback for all customers. Keep high-value customers read-only. Pause everything |
| Objections | The scheduling supervisor believes that read-only recommendations will lengthen handling time for high-value customers |
| Decision | Keep recommendations read-only for high-value customers and leave them out of the canary rollout of approved writeback |
| Affected scope | Orders with exceptions from high-value customers. Other customers are unaffected |
| Follow-up actions | The delivery engineer adds regression samples for high-value customers by 2025-12-22 |
| Review trigger | The regression suite passes and the customer business owner accepts the residual risk |

## A.4 Production Readiness Gate Matrix

The five gates match those in [11.2.3](../11_production/11.2_hardening.md). Record contract tests under verification evidence. The table continues the order rescheduling scenario, and its thresholds are illustrative. In practice, the FDE team, platform team, and customer owner calibrate them to the risks. Each gate has one owner. If a gate fails, stay within the current scope or fall back to read-only or internal use.

| Gate | Owner | Passing Threshold | Verification Evidence | Rollback Scope | Risk Acceptor | Review Triggers |
| --- | --- | --- | --- | --- | --- | --- |
| Prototype Exit | FDE field lead | The key fields of `Order`, `ExceptionEvent`, and `ReplanProposal` can be reconstructed in at least 95% of 100 authorized samples. At least one type of exception yields a read-only recommendation. The lists of what to keep, what to discard, and open risks are complete | Sample replay records, draft field contracts, confirmation from user interviews | Stop the prototype before it enters the customer’s actual workflow | Customer business owner | Change in sample definition or field owner |
| Hardening Ready | Platform/SRE owner | Interface contracts, trace fields, access policies, data retention policies, and evaluation sets all have version numbers. All contract tests and negative permission tests pass | Contract tests, permissions review, sample traces, evaluation report | Restrict use to internal environments or offline replay | Customer operations owner | New write operation, data source replacement, failed evaluation regression test |
| Pilot Ready | Customer business owner | The scope is limited to one region, a fixed shift team, and a few common exception types. Draft SLOs, capacity limits, and an observation window of at least one production scheduling cycle are confirmed. Minimal monitoring and alerts work, and stop conditions are documented. The rollback drill passes. All writebacks require human approval | Canary plan, RACI, SLO card, rollback drill, manual fallback procedure | Revert to read-only recommendations or pause expansion | Business or compliance approver | Expansion to more regions, additional exception types, impact on customer commitments |
| Production Ready | Customer business owner | SLIs meet their SLO targets over the observation window, and the human revision rate is no higher than 20%. Alerts, runbooks, cost caps, and audit fields are complete. All negative security tests pass. The customer owner can stop the system and transfer work to people without help | SLO card, alert configuration, runbook drill, red-team and negative regression tests, cost dashboard | Disable writeback, revert to the previous workflow, retain shadow mode | Business or compliance approver | Changes to models, prompts, tools, schemas, or access policies |
| Handover Ready | Customer business owner | Every handoff item in A.8 passes, and each outstanding debt has an owner and a due date | Handoff drill records, training records, access request process, list of open risks | Extend FDE support or narrow the production scope | Customer sponsor | On-call response failure, major incident, change in key personnel |

## A.5 AI Asset Inventory

When launching an AI feature, manage prompts, models, retrieval, tools, evaluations, and traces as a single set of production assets. Without an inventory, incident reviewers will struggle to answer the question “Which version caused the change?” Also record a risk status for each asset, using the values in [8.6.1](../08_security/8.6_ai_security.md).

| Asset | Minimum Fields | Prerelease Evidence |
| --- | --- | --- |
| Prompt | prompt_id, version, owner, intended scenarios, prohibited uses, change history | Prompt diff, evaluation report, rollback version |
| Model routing | provider, model_id, model status (GA or preview) and deprecation date, region, project/API key boundaries, provider data retention terms, fallback, rate limits | Routing configuration, provider quotas, degradation drill |
| RAG index | index_id, build version, source owner, ACL fields, refresh SLA, data handling | Index contract, access filtering tests, plan to roll back to the previous index |
| Tool calls | tool_id, schema version, owner, environment, action category (`read`, `draft`, `stage`, `commit`, or `irreversible`), side effects, outbound data transfers, authorized principals and permission scope, approval requirements, idempotency key, compensating actions, conditions for disabling the tool | Tool schema, negative tests for unauthorized access, approval records for write operations |
| Evaluation set | eval_set_id, version, owner, sample sources, scenarios covered, scoring criteria, passing thresholds, failure handling, data handling | Baseline report, regression thresholds, manually scored samples |
| Trace | schema version, sampling rate, data handling | De-identified examples, query permissions, deletion drill record |
| Cost budget | Token limit, budget by tenant/feature, hard cap, degradation strategy, cost owner | Cost dashboard, budget alerts, billing reconciliation procedure |

## A.6 Release and Security Evidence Checklist

Recipients must be able to verify release and security evidence independently. If the package only attaches an SBOM, a signature, or a scan report, customers still cannot reject deliverables that have been tampered with, exceed authorized permissions, or lack an accountable owner.

| Template | Minimum Fields | Recipient Acceptance Checks |
| --- | --- | --- |
| Release Manifest (the same in every environment) | release_id, artifact digest, source revision, builder, baseline configuration version, SBOM/ML-BOM and provenance digests, migration changeset, data contract version, AI asset versions, test and evaluation reports, rollback candidates | Verify the digest, signature, provenance subject, and builder/source/buildType, and confirm that the test reports cover the same version |
| Promotion Record (one per environment) | release_id, environment, person who promoted it and time, environment overrides, secret references (names only), IaC/GitOps revision, gate results, approver, exceptions and expiration dates, change window, metrics to monitor, pause criteria, rollback owner | Confirm that the approver has the authority to approve and that rehearsals covered the rollout scope, observation window, and rollback procedure |
| Threat-to-Acceptance Card | threat_id, asset, trust boundary, abuse scenario (attacker, preconditions, and attack path), controls, negative test, expected denial/degradation/logging behavior, gate level, evidence path, owner, residual risk decision | Rerun the negative test. Every open risk must have an expiration date, compensating controls, and a risk acceptor |
| Residual Risk Register | risk_id, scenario, treatment, remaining impact, likelihood, compensating controls, owner, risk acceptor, expiration date, review triggers, monitoring signal, production eligibility | Block production release for any risk that lacks a risk acceptor, expiration date, review trigger, or monitoring signal |
| Compliance Evidence Manifest | Regulatory/contractual clause or control, source system, evidence path, artifact version, generation time, owner/reviewer, hash/signature, scope, update frequency, retention period, evidence it replaces, query or runbook link, verification steps, gaps | Verify that the team can locate and validate evidence before an audit and does not apply old evidence to a new scope |

Minimum artifact acceptance checklist:

1. The artifact digest exactly matches the digest in the release manifest.
2. The signing identity or local root of trust is valid, and the signer is authorized to release the artifact.
3. The provenance subject digest, builder, source revision, build type, and external parameters comply with the release policy.
4. The SBOM/ML-BOM is bound to the same artifact digest, and the test report, evaluation report, and security scans all reference the same release_id.
5. No exploitable critical or high-severity vulnerability remains untreated, except under an approved exception that has not expired.
6. The promotion record contains the pass/fail output of each check, the person who ran it, the time, tool versions, and exception approvals.

## A.7 Operations Evidence Package

The operations evidence package puts SLOs, alerts, incidents, costs, and evidence of value on the same definitions. The examples continue the procurement approval case in Chapter 12, where “high-value” means a purchase of at least CNY 50,000.

### SLO Definition Card

| Field | Example Entry |
| --- | --- |
| slo_id | `SLO-APPROVAL-QUALITY-001` |
| User journey and related feature | Procurement approval recommendations, from generation until the approver completes the review |
| Limits of the customer commitment | Internal quality target, not part of the contractual SLA |
| SLI formula | Number of reviewed high-value approval recommendations that pass review / number of high-value approval recommendations reviewed, grouped by `model_version`, `prompt_version`, and amount range. The generation success rate is a separate SLI |
| SLO and measurement window | At least 95% over a rolling 30-day window |
| Data sources | Approval recommendation traces, manual review results, approval system status |
| Exclusions | Samples from periods when the customer’s approval system was unavailable, and samples with missing human annotations that cannot be reviewed again |
| Service owner | FDE technical lead, then the customer operations owner after handoff |
| Business owner | Customer’s procurement operations lead |
| Error budget policy | The budget is 5% of the high-value approval recommendations reviewed in the past 30 days. Freeze changes to models, prompts, and tools and prioritize quality regressions if the budget is exhausted or the number of failed reviews in the past 3 days exceeds 20% of that budget. Lift the freeze once the budget is positive and the review pass rate has stayed at or above 95% for 7 days. The business owner approves exceptions |
| Alerts | `ApprovalRecommendationQualityDrop`, with the trigger conditions in [12.4.5](../12_operations/12.4_runbook.md), plus burn-rate alerts set as described in 12.2.2, with the rates lowered for a 95% target, such as paging at a 6-hour burn rate of 3 (15% failures) |
| Runbook | `runbooks/approval-recommendation-quality.md` |
| Reporting and review schedule | Report monthly to the business owner and the customer operations owner. Review early after a model switch, prompt change, change to approval policy or amount thresholds, or an incident of SEV-2 or higher severity |
| Data handling | Traces and reviewed samples are `confidential` and used only for quality monitoring and incident review, never for training, as authorized by the customer data owner. Keep only de-identified inputs, evidence IDs, and handling results. Restrict access to the on-call FDE, the customer’s procurement operations lead, and platform SREs. FDE access ends on the day of handoff. Retain for 90 days from collection, or the period in the contract if it differs. The customer data owner is responsible for deletion. The deletion record goes in the evidence package |

### Incident Log Entry

| Field | Example Entry |
| --- | --- |
| incident_id | `INC-2025-05-14-approval-quality` |
| SEV | SEV-2 |
| Timeline | Started at 10:00 with the model switch, detected at 10:18, rolled back at 10:24, declared at 10:28. The review pass rate returned to at least 95% at 11:05. The recovery criteria in 12.4.5 were met at 11:35, and recovery was announced once the backlog cleared. The postmortem was completed the next day. The incident closes when the action items are done |
| Scope of impact | The quality of high-value procurement approval recommendations declined. About 18% of new approval requests went to the manual review queue. Nothing was approved automatically in error |
| Customer communication | First update sent at 10:30, then recovery metrics every 30 minutes |
| Key actions | Reverted to `model-a + approval-v17`, kept `model-b` in shadow mode for low-value requests only, and froze rollout expansion |
| Related change | `CHG-<id>` (model switch) |
| Responders | FDE technical lead (Incident Commander), platform SRE, customer procurement operations lead |
| Data/access impact | No unauthorized approvals |
| Data handling | Failed samples, screenshots, and communication records follow the data handling entry in the SLO definition card |
| Residual risk | `model-b` still needs more evaluation samples for long-tail supplier categories |
| Action item owners and due dates | Add shadow evaluation thresholds, and review and expand the set of failed samples: FDE technical lead, 2025-05-21. Update the runbook and customer report: platform SRE, 2025-05-16 |

### Cost Alert Card

| Field | Example Entry |
| --- | --- |
| alert_id | `ApprovalAgentCostBurnRateHigh` |
| Owner and recipients | Platform SRE. The customer finance lead is also notified |
| Budget calculation | Calculate the monthly budget by calendar month. Daily budget = monthly budget / number of days in the month. Use the customer’s financial reporting time zone throughout |
| Fast burn | Spending exceeds 2% of the monthly budget in 1 hour (about 14 times the steady rate). Respond immediately |
| Slow burn | Spending exceeds 5% of the monthly budget in 6 hours (about 6 times the steady rate). Open a ticket for investigation. Recalculate the threshold if usage is concentrated in working hours |
| Hard cap | Set one for each tenant and feature. When it is reached, cut off requests or degrade the service |
| Attribution dimensions | tenant, environment, feature, model_id, prompt_version, cache_hit, tool_name, human_takeover, sku/resource_type, session_or_container_id, storage_class |
| Immediate containment | Reduce top-k, disable low-value explanations, switch to a lower-cost model that has passed evaluation, route work to human reviewers, or pause noncritical batch jobs |
| Prohibited actions | Never disable auditing, permission filtering, red-team regression tests, or required human review to reduce costs |

### Billing Reconciliation Entry

| Field | Example Entry |
| --- | --- |
| billing_period | `2025-05` |
| Internal estimate | Aggregate costs from unsampled usage metrics or per-request records for input/output/reasoning/cache tokens, search/grounding calls, file/vector storage, code/container sessions, guardrails/evaluations, and manual review |
| Provider bill | Aggregate by project/API key/SKU/consumed units |
| Reconciliation keys | billing_period, provider_project, api_key_alias, model_id, sku. Once these match, allocate costs to tenant and feature from internal records |
| Discrepancy threshold | Investigate discrepancies over 3% |
| Causes of discrepancies | Exchange rates, cache discounts, retroactive SKU adjustments, unrecorded requests, charges for retries, lingering storage, session renewals, unattributed search/grounding or guardrail/evaluation calls |
| Corrective actions | Correct the unit price table, add missing usage record fields, adjust the budget dashboard, or confirm billing definitions with the provider |
| Owner and review date | Customer finance lead, 2025-06-10 |

### Evidence of Value Card

| Field | Example Entry |
| --- | --- |
| Business goal | Reduce rework and time spent on initial manual review of high-value procurement approval recommendations |
| Baseline window | 4 weeks before launch |
| Comparison window | Weeks 2–5 after the canary rollout |
| Sample size | Number of high-value approval recommendations, number returned by human reviewers, number of samples confirmed by the customer |
| Exclusions | Periods when the approval system was unavailable, test requests |
| Counterfactual or control group | Similar approval queues outside the canary rollout over the same period. Without a control group, describe the result only as an observed trend |
| Data sources | Approval system status, approval recommendation traces, manual review records |
| Business metrics | Review pass rate, average initial review time, human revision rate, escalation rate |
| Engineering metrics | SLO attainment rate, P95 latency, error budget consumption, rollback count |
| Change in cost | Model cost per recommendation, cache hit rate, manual review costs |
| Change in risk | Unauthorized access/audit gaps, unexplained recommendations, customer complaints, overdue postmortem action items |
| Owner and review date | Customer’s procurement operations lead, week 6 after the canary rollout |
| Next decision | Expand the rollout, pause, rework, incorporate the capability into a reusable product, or continue observing in shadow mode |

## A.8 Customer Handoff Checklist

Delivery is complete only when the customer’s organization can run the system on its own. The responsible person on the customer side performs each item. The FDE team only observes and takes notes, and signing off on the documentation alone does not count as a pass. Before the FDE team leaves, also check the full acceptance list in [4.5.3](../04_delivery/4.5_enablement.md).

| Handoff Item | Customer Responsibility | Acceptance Check | Evidence of Passing |
| --- | --- | --- | --- |
| Dashboard interpretation | Customer business owner | Explain the SLOs and the quality, cost, and business metrics | Screen recording, meeting minutes, or acceptance record |
| Alert response | Customer operations owner | On-call staff follow the runbook to handle a simulated alert and explain the escalation and communication paths | Drill logs, commit with revisions, record of failed steps |
| Release and rollback | Customer operations owner | Lead one minor release and one rollback drill within authorized permissions | Change ticket, command summary, recovery verification |
| Recommendation approval | Customer business owner | Approve or reject one AI recommendation and explain why | Approval record |
| Exception approval | Business or compliance approver | Approve or reject one risk exception | Approval record, validity period, compensating controls, review triggers |
| Permissions and data | Customer data owner | Explain the six data handling items for traces, screenshots, logs, and samples. Confirm that the FDE team’s production permissions have been transferred or revoked | Permissions matrix, revocation record, data contract, deletion procedure |
| Drill review | Customer operations owner | Lead one review, and assign an owner and due date to each action item | Review record, list of action items |
| Open risks | Customer business owner | Confirm that every open risk has an owner, expiration date, compensating controls, and a risk acceptor | Risk register, next review date |
| Further improvements | Customer business owner | Use the evidence of value card and review action items to decide the next phase of investment | Product backlog, platform roadmap, or project plan |

If any handoff item fails, the system must not move directly from FDE-assisted operations to unattended production. Extend the observation window, narrow the user base, remove write operations, repeat the drill, or formally transfer the risk to a customer representative with the authority to accept it.

After filling in the individual templates, use the [Capstone Project](capstone.md) to test whether all ten types of deliverables agree with one another in a single scenario. If a deliverable cites an industry case study or vendor results from Chapter 14, check the [Claim Ledger](claim_ledger.md). Do not adopt figures from external case studies directly as local acceptance targets.
