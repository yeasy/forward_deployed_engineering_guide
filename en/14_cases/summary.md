## 14.7 Chapter Summary

**Cases can suggest an approach but cannot replace local validation. Compare constraints before reuse, then set your own metrics, thresholds, and fallback conditions.**

- **Government services**: The GOV.UK case uses user outcomes and governance evidence to drive iteration. Launch is an intermediate milestone, and public needs, appeals, and accountability run throughout.
- **Finance and risk management**: The Visa and Mastercard cases place scoring in a millisecond authorization path. Teams must measure both false declines and missed fraud, while responses and appeals follow the transaction.
- **Manufacturing and supply chains**: ROJ connected design, equipment, and material data in steps over more than a decade, and part of the work was still a pilot. Start with a trustworthy data trail around one valuable workflow.
- **Healthcare and life sciences**: Mayo Clinic’s Control Tower only identifies and triages patients, and specialists make the call. Check an institution’s published percentages against the metric definitions in the study.
- **Critical infrastructure**: DNB’s Level 4 validation covers only throughput management, and the Department of Energy page states only project goals. Move from read-only monitoring toward controlled automation in steps.
- **Failures**: Missing evidence, unclear accountability, and a lack of exit criteria often appear together. Knight adds another lesson: an unverified rollback can increase the losses.

### 14.7.1 Conditions for Adapting the Cases

| Case | Prerequisites for reuse | What does not transfer | What to verify before launch |
| --- | --- | --- | --- |
| GOV.UK Lasting Power of Attorney service | A designated service owner, research with actual users, and policy and legal limits that can be built into service workflows | UK legal procedures, the GDS organizational model, specific forms and signature requirements | Completion rate, rate of applications returned, volume of requests for help, processing time, accessibility, appeals process |
| Visa VAAI Score for detecting enumeration attacks | A real-time transaction stream, an authorization rules engine, fraud and false-positive samples that can be labeled, and a customer service remediation process | VisaNet data, the conditions of the initial rollout to U.S. issuers, and Visa’s reported 20-millisecond latency and 85% lower false-positive rate | Authorization latency, false-positive rate, losses from missed fraud, rule coverage, human review, customer notification and card replacement procedures |
| Brief example: Mastercard Decision Intelligence Pro | Relationship data covering accounts, merchants, devices, locations, and past behavior, plus low-latency scoring in the authorization path | Mastercard’s proprietary network data, the vendor’s initial modeling results, the specific generative AI implementation | Quality of graph relationships, scoring latency, improvement in fraud detection, impact of incorrectly declined transactions, explanations for regulators, drift monitoring |
| Siemens ROJ digital twin | Access to equipment, MES, warehouse, and materials data, plus a clearly defined end-to-end process for new product introduction (NPI) or materials management | ROJ’s electronics manufacturing processes, the Siemens/Cadlog implementation, the benefits reported in the public customer case study | Changeover time, idle time during line stoppages, inventory turnover, expired materials, traceability coverage, equipment interface stability |
| Primary case: Mayo Clinic Control Tower for patient care support | A clinical lead, a unified data platform, an operator who screens patients on weekdays, specialists who can respond in time, and approval processes for ethics (IRB), privacy, and clinical governance | Mayo’s clinical organization, palliative care workflow, and publicly reported improvements in consultation time and readmissions | Proportion of alerts that are true positives, specialist response time, consultation completion rate, readmission rate, patient experience, risk of incorrect triage, procedure for discontinuing use |
| Sidebar: Mayo Clinic AI-ECG | A prospective or real-world evaluation design and the ability to integrate model outputs into clinical decision support while leaving diagnosis to clinicians | Trial population, clinic network, low ejection fraction use case, study results | External validation, primary endpoint, physician adoption rate, volume of downstream testing, handling of false positives and false negatives |
| Sidebar: Pfizer drug safety | A clearly defined adverse event intake process, review by pharmacovigilance specialists, and a chain of accountability for regulatory reporting | Scale of Pfizer’s global safety organization, specific platform, processing volume, benefits from R&D partnerships | Determination of report validity, seriousness classification, human review, audit logs, quality of regulatory submissions |
| Ericsson DNB intent-based network operations | Visibility into network topology, alarms, configurations, SLAs, and customer experience data, plus some existing automation in operations workflows | DNB’s multi-operator core network architecture, the Ericsson Operations Engine implementation process, vendor-reported benefits, and the Level 4 validation result | SLA attainment, alarm volume reduction, change failure rate, rollback time, frequency of manual intervention |
| Scope reference: DOE cognitive digital twin for the smart grid | The ability to model the physical power system, communications, controls, and operating conditions together, plus an environment for drills | The DOE project objectives themselves and any reliability gains that have not been publicly verified | Simulation fidelity, control boundaries, cybersecurity, failure modes, drills, human authorization |

Use the figure below to decide whether a case can be applied at your own site.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryBorderColor": "#A8A8A8", "primaryTextColor": "#161616", "lineColor": "#8D8D8D", "edgeLabelBackground": "#FFFFFF", "clusterBkg": "#F7F8FA", "clusterBorder": "#DDE1E6", "titleColor": "#525252"}, "flowchart": {"curve": "basis", "nodeSpacing": 36, "rankSpacing": 46, "padding": 14, "wrappingWidth": 200}}}%%
flowchart TB
    accTitle: Deciding whether a case can be reused
    accDescr: First compare the primary constraints of the case with those of the local site. If they differ, do not apply the approach. If they are similar, check the prerequisites for reuse and fill any gaps. Once the prerequisites are met, drop what does not transfer, reset metrics, thresholds, and rollback criteria, and validate locally. If the launch thresholds are met, move to auditable, ongoing operations. If not, roll back under the criteria.
    A{{"Similar primary constraints?<br/>Compliance, accountability,<br/>real-time performance, scale,<br/>safety, resilience"}}
    B{{"Prerequisites met?"}}
    P("Drop what does not transfer<br/>Reset metrics, thresholds,<br/>and rollback criteria")
    C{{"Launch thresholds met<br/>in local validation?"}}
    E(["Auditable delivery,<br/>ongoing operations"])
    X("Do not apply the approach<br/>Find a closer case")
    Y("Fill the gaps first<br/>Then assess again")
    Z("Roll back<br/>Find the cause, then retry")
    A -->|"Yes"| B
    A -->|"No"| X
    B -->|"Yes"| P
    B -->|"No"| Y
    P --> C
    C -->|"Yes"| E
    C -->|"No"| Z
    class Z bad
    classDef bad fill:#FFF1F1,stroke:#FA4D56,color:#161616
    linkStyle 6 stroke:#FA4D56
```

Before adapting any case, separate public evidence from the authors’ inferences, and document the owner, launch thresholds, rollback criteria, triggers for reassessment, and the person who accepts the risk. Even where a similar case exists, the limits of human authorization for high-impact automation must be set locally.

Who carries these responsibilities, and how they are sustained over time, is the subject of Chapter 15 on organizational capability.
