# Chapter 14: Industry Case Studies

The same forward deployed approach meets different constraints at each site. This chapter covers five settings whose constraints differ sharply, plus a set of publicly documented failures. It shows how teams identify those constraints and fit systems into existing business workflows.

- **Government services** emphasize user research, compliance, and auditable governance.
- **Payment risk management** requires millisecond response times and controls on false declines.
- **Manufacturers** need continuity across materials, equipment, and process data.
- **Healthcare and life sciences** teams must address model validation, clinical workflows, and privacy before delivery.
- **Critical infrastructure** places resilience, safety, and human oversight ahead of efficiency.

These cases do not define the one correct approach for an industry, and they leave out settings such as logistics, defense, retail, and education. When reusing them, compare constraints instead of industry names. Regulatory responsibility, real-time requirements, physical safety, financial exposure, data sensitivity, and the limits of human authorization shape a deployment more than the industry label does.

| Section | Industry setting | Main engineering challenges | Public case sources |
| --- | --- | --- | --- |
| 14.1 | Government and the public sector | Coordinating policy, services, user feedback, and agile governance | [GOV.UK Service Manual](https://www.gov.uk/service-manual/agile-delivery/agile-government-services-introduction), [GDS](https://gds.blog.gov.uk/2018/04/26/gov-uk-a-journey-in-scaling-agile/) |
| 14.2 | Finance and risk management | Real-time scoring, false-positive control, coordination between rules and models | [Visa](https://usa.visa.com/about-visa/newsroom/press-releases.releaseId.20661.html), [Mastercard](https://www.mastercard.com/us/en/news-and-trends/press/2024/february/mastercard-supercharges-consumer-protection-with-gen-ai.html) |
| 14.3 | Manufacturing and supply chains | Digital twins, material flow, process changes, and traceability | [Siemens customer case study](https://resources.sw.siemens.com/en-US/case-study-roj/) |
| 14.4 | Healthcare and life sciences | Clinical data, AI validation, drug discovery and development, and safety reporting | [Mayo Clinic](https://www.mayo.edu/research/centers-programs/robert-d-patricia-e-kern-center-science-health-care-delivery/research-activities/clinical-data-science), [Pfizer](https://www.pfizer.com/news/press-release/press-release-detail/cytoreason-announces-expanded-collaboration-deal-pfizer) |
| 14.5 | Energy, telecommunications, and critical infrastructure | Autonomous networks, smart grids, resilience, and human-machine collaboration | [Ericsson DNB case](https://www.ericsson.com/en/cases/2024/digital-nasional-berhad-intent-based-operations), [U.S. Department of Energy](https://www.energy.gov/nepa/articles/cx-032183-cognitive-digital-twin-development-secure-and-resilient-smart-grid) |
| 14.6 | Publicly documented failures | High-impact actions without limits or circuit breakers, inconsistent deployments, gaps between demos and production (composite case) | [JNCI article on Watson and MD Anderson](https://academic.oup.com/jnci/article/109/5/djx113/3847623), [Zillow SEC Form 8-K](https://www.sec.gov/Archives/edgar/data/1617640/000161764021000085/z-20211102.htm), [Air Canada ruling](https://decisions.civilresolutionbc.ca/crt/crtd/en/item/525448/index.do), [SEC order on Knight Capital](https://www.sec.gov/files/litigation/admin/2013/34-70694.pdf) |

The five settings have different primary constraints but use the same deployment method. The failures in 14.6 serve as a check on that method.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"fontSize": "14px", "primaryColor": "#FFFFFF", "primaryBorderColor": "#A8A8A8", "primaryTextColor": "#161616", "lineColor": "#8D8D8D", "edgeLabelBackground": "#FFFFFF", "clusterBkg": "#F7F8FA", "clusterBorder": "#DDE1E6", "titleColor": "#525252"}, "flowchart": {"curve": "basis", "nodeSpacing": 36, "rankSpacing": 46, "padding": 14, "wrappingWidth": 200, "minNodeWidth": 80}}}%%
flowchart TB
    accTitle: Constraints at five kinds of sites and the shared deployment method
    accDescr: The five settings in Sections 14.1 to 14.5 have different primary constraints. Each adapts the same deployment method to them. The method is data and process modeling, small-scale validation, integration into business systems, and monitoring and governance, and monitoring results feed back into the modeling. The method is also checked against the failure patterns in the public failures in Section 14.6.
    subgraph CASE["Primary constraints in five settings"]
        direction LR
        A("`**14.1**
        **Government**
        User research,
        compliance,
        audit`")
        B("`**14.2**
        **Finance**
        Milliseconds,
        few false
        declines`")
        C("`**14.3**
        **Manufacturing**
        Continuous
        material and
        process data`")
        D("`**14.4**
        **Healthcare**
        Model
        validation,
        privacy`")
        E("`**14.5**
        **Infrastructure**
        Resilience,
        safety, human
        oversight`")
        A ~~~ B ~~~ C ~~~ D ~~~ E
    end
    subgraph WAY["The same deployment method"]
        direction LR
        M("Model data<br/>and process") --> V("Validate at<br/>small scale") --> I("Integrate into<br/>business systems") --> G("Monitor<br/>and govern")
        G -->|"Keep refining"| M
    end
    F("`**14.6 Public failures**
    Failure patterns and defenses`")
    CASE -->|"Adapt to the constraints"| WAY
    WAY -->|"Check against"| F
```

Keep facts established by public evidence separate from engineering patterns that may transfer. The facts can be checked against the links. The patterns must be redesigned for your own regulations, data quality, organizational capability, and risk tolerance. This chapter uses three levels of evidence:

- **Verified facts** are directly supported by regulatory documents, rulings, statutory disclosures, research papers, or independent reporting.
- **Vendor or institutional claims** are results reported by the source itself. They have not been independently audited and do not promise similar benefits.
- **The authors’ inferences** are engineering patterns drawn from the cases. In the case tables, “Key trade-offs,” “Limits on generalization,” and the metrics for local validation all belong here. So do any judgments under “Problem in the field” and “Deployment approach” that are not attributed to a source.
