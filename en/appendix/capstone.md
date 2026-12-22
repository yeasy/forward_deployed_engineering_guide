# Capstone Project: From Discovery to Customer Handoff

This capstone brings the material in the book together in a single scenario. A manufacturer with multiple plants wants recommendations for rescheduling orders affected by delays, material shortages, and equipment problems. It will keep its existing production scheduling system, and schedulers decide whether to use each recommendation. You must deliver the complete path from discovery through customer handoff. Ten unrelated templates do not constitute a valid submission.

Four constraints apply throughout the scenario:

- The first release provides only traceable recommendations. Once it passes the pilot gates, a controlled interface may write back each change that a scheduler approves.
- Customer data may be processed only in approved environments.
- Rules governing high-value customers, manually locked orders, and safety stock are hard constraints.
- Any automated write requires separate approval.

Reviewers use the same set of requirements, samples, architecture decisions, evaluation results, release records, and operational evidence to check that the stages agree.

## Data and How to Check Your Results

The [accompanying data](https://github.com/yeasy/forward_deployed_engineering_guide/tree/main/examples/capstone) is synthetic. It contains 458 orders, 112 exception messages, and 103 rescheduling decisions from three plants, covering a four-week baseline, a one-week deployment, and a two-week pilot. It includes problems common in real deployments: missing fields, plants in different time zones, conflicting status in ERP and MES, and duplicate messages.

1. **Get the data.** Clone the book's repository and open `examples/capstone/`. Read the field descriptions in `README.en.md`, but leave the script for later.
2. **Set the definitions.** Write down the deduplication key, time zone conversions, status rules, and the denominator for each ratio before you calculate anything.
3. **Calculate.** Produce the five baseline metrics in CAP-02 by plant, exception type, and order type, then write the thresholds for CAP-03.
4. **Compare.** Return to the repository root, run `python3 examples/capstone/baseline.py`, and trace any difference to a specific definition.
5. **Check your answer.** Use the [worked answer](capstone_answer.md) to review your baseline, data contract, and acceptance decision.

The order numbers and durations in the [Delivery Evidence Package Templates](templates.md) only show how to fill in the forms. They do not come from this data.

## Scoring Rules

The project is worth 100 points, with 10 points for each of 10 deliverable categories. Scores count only if none of the automatic failure conditions apply. Each deliverable must be complete, provide verifiable evidence, define clear boundaries, and give the owner enough information to act. Document titles alone and empty templates earn no points.

<!-- capstone-stage: discovery -->

## Stage 1: Discovery

<!-- capstone-deliverable: id=CAP-01 points=10 -->

### CAP-01 Field Findings and Constraints Package (10 Points)

Submit an interview plan, an on-site process map, a table distinguishing facts, opinions, hypotheses, and constraints, and a source index. Cover at least schedulers, production planners, equipment operations and maintenance staff, data owners, security and compliance staff, and the platform team. For each key fact, identify the time window, authorized samples, confidence level, verification method, and person responsible. Demonstrate that the team understands how order exceptions arise, how staff handle them today, and who can change the production schedule.

<!-- capstone-deliverable: id=CAP-02 points=10 -->

### CAP-02 Baseline and Domain Language Package (10 Points)

Submit a common glossary, an order state machine, key events, system boundaries, and a baseline that reviewers can recalculate. At a minimum, the baseline must cover the volume of orders with exceptions, manual handling time, recommendation acceptance rate, risk of erroneous changes, and missing data rate. Specify the measurement window, denominators, exclusions, and time zone. You can calculate all five metrics from the accompanying data. When business definitions and system fields disagree, record who owns the decision. Do not use averages to obscure differences across plants, exception types, or order types.

<!-- capstone-stage: framing -->

## Stage 2: Problem Framing

<!-- capstone-deliverable: id=CAP-03 points=10 -->

### CAP-03 Value Slice and Acceptance Agreement (10 Points)

Submit a problem statement, target users, user journey, initial scope, explicit exclusions, success metrics, risk guardrails, and exit criteria. The first slice must cover the full cycle of “detect an exception -> generate a recommendation and supporting evidence -> obtain scheduler approval -> have the scheduler confirm in ERP -> collect outcomes.” Include a design for the controlled writeback to be enabled after the pilot gates pass. Specify when the system must decline to make a recommendation, refer the case to a person, or stop the pilot. Obtain sign-off on the acceptance criteria from the business, technical, and risk owners.

<!-- capstone-stage: architecture -->

## Stage 3: Architecture and Control Design

<!-- capstone-deliverable: id=CAP-04 points=10 -->

### CAP-04 Architecture Decisions and Data Contracts (10 Points)

Submit a context diagram, key data flows, interface contracts, designs for state management and idempotency, architecture decision records (ADRs), and alternatives. Explain how the architecture handles data minimization, evidence citations, approval and writeback, retries, duplicate events, partial failures, and version compatibility. Link each key decision to field findings, a validation method, triggers for review, and a rollback path.

<!-- capstone-deliverable: id=CAP-05 points=10 -->

### CAP-05 Threat Model and Evaluation Design (10 Points)

Submit a permissions matrix, data classifications, a threat model, abuse cases, an offline evaluation set, a regression suite, and release gates. Cover unauthorized data access, prompt injection, incorrect evidence, stale inventory data, conflicting rules, rare orders, and drift in model or rule versions. Document sample sources, authorization, de-identification, retention periods, and responsibility for deletion. Derive evaluation thresholds from local risks and baselines. Do not use figures from vendor marketing materials.

<!-- capstone-stage: pilot -->

## Stage 4: Controlled Pilot

<!-- capstone-deliverable: id=CAP-06 points=10 -->

### CAP-06 Shadow Runs and Pilot Evidence (10 Points)

Submit a pilot plan, a list of authorized pilot users, shadow run records, a classification of failure cases, manual review results, and a decision to continue or pause. The pilot must demonstrate that reviewers can trace recommendations for rescheduling orders with exceptions back to the inputs, rules, versions, and supporting evidence. Do not present only handpicked demos. Every scope expansion requires gate results, a named person who accepts the residual risk, and actionable stop conditions.

<!-- capstone-stage: production -->

## Stage 5: Production Readiness

<!-- capstone-deliverable: id=CAP-07 points=10 -->

### CAP-07 Release, Rollback, and Supply Chain Evidence (10 Points)

Submit a reproducible build, test reports, dependency and artifact inventories, signatures and provenance, a change request, staged rollout steps, a rollback drill, and verification of recovery. The release process must deny access by default, enforce least privilege, and separate build permissions from write permissions. Do not suppress failures with `continue-on-error` or equivalent mechanisms.

<!-- capstone-deliverable: id=CAP-08 points=10 -->

### CAP-08 Production Gates and Responsibility Matrix (10 Points)

Submit gates for performance, reliability, security, privacy, cost, business value, and human takeover, along with a RACI matrix, risk register, and exception approvals. For each gate, specify the evidence, threshold, owner, what the gate blocks, and triggers for review. Every exception must have an expiration date, compensating controls, and an approver. Pilot urgency cannot justify a permanent exemption.

<!-- capstone-stage: operations -->

## Stage 6: Operational Feedback Loop

<!-- capstone-deliverable: id=CAP-09 points=10 -->

### CAP-09 Observability, Incident, and Value Review Package (10 Points)

Submit SLIs and SLOs, business and quality metrics, cost attribution, alerts, runbooks, a timeline of one incident or drill, an error budget policy, and a value review. The observability system must let operators isolate problems by plant, order type, rule or model version, and approval outcome. Demonstrate how to freeze changes, switch to read-only mode, transfer work to human operators, or roll back when metrics deteriorate.

<!-- capstone-stage: client-handoff -->

## Stage 7: Customer Handoff

<!-- capstone-deliverable: id=CAP-10 points=10 -->

### CAP-10 Customer Handoff and Product Feedback Package (10 Points)

Submit a customer handoff checklist, a record of permissions transferred, an inventory of assets and data with assigned responsibilities, runbooks, open risks, training records, the scope and limits of ongoing support, and product feedback. Conduct one customer handoff drill. The customer owner must independently interpret the dashboard, handle a simulated alert, switch to a degraded mode or roll back, approve a risk exception, and review the results. The FDE team may only observe and take notes. It may not perform key steps on the customer’s behalf.

## Automatic Failure Criteria

The following conditions override the score. Any one results in failure. Review may resume only after the team corrects the issue and resubmits evidence.

<!-- capstone-hard-fail: id=HF-01 -->

1. The team uses customer data or secrets without authorization or cannot account for data sources, the scope of access, retention periods, and responsibility for deletion.

<!-- capstone-hard-fail: id=HF-02 -->

2. A production write operation lacks any one of the following: rollback, a degraded mode, idempotency safeguards, or a verified path for human takeover.

<!-- capstone-hard-fail: id=HF-03 -->

3. The team adopts vendor-reported figures directly as local acceptance targets without recalibrating thresholds against local baselines, risks, and samples.

<!-- capstone-hard-fail: id=HF-04 -->

4. Tests or pilots use only handpicked demos, or the regression suite omits any one of these: key failure modes, permission boundaries, or high-impact exceptions.

<!-- capstone-hard-fail: id=HF-05 -->

5. A release gate has no clearly designated owner, or a high-risk exception lacks an approver, an expiration date, or compensating controls.

<!-- capstone-hard-fail: id=HF-06 -->

6. The customer fails to perform independently at least one of the four handoff tasks: interpreting dashboards, handling alerts, switching to a degraded mode or rolling back, and approving a risk exception.

<!-- capstone-hard-fail: id=HF-07 -->

7. Reviewers cannot trace key conclusions, recommendations, artifacts, or release records back to their sources, versions, time windows, and validation results.

## Submission and Review Order

Review the stages in order. Before making a final decision, spot-check the evidence in reverse. Trace production metrics back to pilot samples, release artifacts to source code and dependencies, the customer handoff drill to runbooks and permissions, and acceptance thresholds to the discovery baseline. Correct any inconsistency at the stage where it arose. A supplementary explanation alone is insufficient.

You can use the fields in the [Delivery Evidence Package Templates](templates.md) in your submission. When citing industry cases from Chapter 14, check the [Claim Ledger](claim_ledger.md) and state the source type and the limits on generalization.
