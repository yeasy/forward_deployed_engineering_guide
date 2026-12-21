# Chapter 14: Industry Case Studies

Forward deployed engineers adapt software to the customer’s business problem, data, workflows, existing systems, and organizational constraints. This chapter examines five settings: government and public services, financial risk management, manufacturing and supply chains, healthcare and life sciences, and critical infrastructure in energy and telecommunications. It focuses on three questions. How do teams identify constraints at a customer site? How do engineering systems fit into existing business workflows? What public evidence supports the reported benefits, limitations, and risks of each case, and where might marketing claims overstate them?

These cases do not establish a single correct approach for any industry. Each one puts different constraints first.

- **Government services** emphasize user research, compliance, and auditable governance.
- **Payment risk management** requires millisecond response times and controls on false declines.
- **Manufacturers** need continuity across materials, equipment, and process data.
- **Healthcare and life sciences** teams must address model validation, clinical workflows, and privacy before delivery.
- **Critical infrastructure** places resilience, safety, and human oversight ahead of efficiency.

Across these settings, forward deployed engineers share a responsibility to turn abstract capabilities into systems that people in the field can operate, explain, and maintain under their specific constraints.

This chapter samples only five industries with markedly different constraints. It does not cover every setting, such as logistics, defense, retail, SaaS, or education. When applying these lessons elsewhere, look for similar patterns of constraints across industries. Regulatory responsibilities, real-time requirements, physical safety, financial exposure, data sensitivity, and the limits of human authorization have more influence on deployment decisions than the industry label.

| Section | Industry setting | Main engineering challenges | Public case sources |
| --- | --- | --- | --- |
| 14.1 | Government and the public sector | Coordinating policy, services, user feedback, and agile governance | [GOV.UK Service Manual](https://www.gov.uk/service-manual/agile-delivery/agile-government-services-introduction), [GDS](https://gds.blog.gov.uk/2018/04/26/gov-uk-a-journey-in-scaling-agile/) |
| 14.2 | Finance and risk management | Real-time scoring, false-positive control, coordination between rules and models | [Visa](https://usa.visa.com/about-visa/newsroom/press-releases.releaseId.20661.html), [Mastercard](https://www.mastercard.com/us/en/news-and-trends/press/2024/february/mastercard-supercharges-consumer-protection-with-gen-ai.html) |
| 14.3 | Manufacturing and supply chains | Digital twins, material flow, process changes, and traceability | [Siemens customer case study](https://resources.sw.siemens.com/en-US/case-study-roj/) |
| 14.4 | Healthcare and life sciences | Clinical data, AI validation, drug discovery and development, and safety reporting | [Mayo Clinic](https://www.mayo.edu/research/centers-programs/robert-d-patricia-e-kern-center-science-health-care-delivery/research-activities/clinical-data-science), [Pfizer](https://www.pfizer.com/news/press-release/press-release-detail/cytoreason-announces-expanded-collaboration-deal-pfizer) |
| 14.5 | Energy, telecommunications, and critical infrastructure | Autonomous networks, smart grids, resilience, and human-machine collaboration | [Ericsson DNB case](https://www.ericsson.com/en/cases/2024/digital-nasional-berhad-intent-based-operations), [U.S. Department of Energy](https://www.energy.gov/nepa/articles/cx-032183-cognitive-digital-twin-development-secure-and-resilient-smart-grid) |
| 14.6 | Publicly documented failures | Gaps between demos and production, models directly triggering high-impact actions, inconsistent deployments | [JNCI article on Watson and MD Anderson](https://academic.oup.com/jnci/article/109/5/djx113/3847623), [Zillow SEC Form 8-K](https://www.sec.gov/Archives/edgar/data/1617640/000161764021000085/z-20211102.htm), [Air Canada ruling](https://decisions.civilresolutionbc.ca/crt/crtd/en/item/525448/index.do), [SEC order on Knight Capital](https://www.sec.gov/files/litigation/admin/2013/34-70694.pdf) |

```mermaid
flowchart LR
    A["Problem in the field"] --> B["Data and process modeling"]
    B --> C["Small-scale validation"]
    C --> D["Integration into business systems"]
    D --> E["Monitoring and governance"]
    E --> B
```

As you read this chapter, distinguish facts established by public evidence from engineering patterns that may apply elsewhere. Verify the facts against the linked sources. Adapt the patterns to your industry’s regulations, data quality, organizational capabilities, and risk tolerance.

This chapter uses three levels of evidence. `Verified facts` include only claims directly supported by public materials. `Vendor or institutional claims` identify the source and scope of verification. `The authors’ inferences` serve only to identify engineering patterns. They do not establish the benefits of a case or the causes of a failure.
