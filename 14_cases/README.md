# 第十四章：行业实践案例

同一套前线部署方法，到了不同现场，最先要满足的约束并不相同。本章选取五类约束差异明显的场景，再加一组公开失败案例，说明团队怎样识别约束、怎样把系统嵌入既有业务流：

- **政府服务**强调用户研究、合规和可审计治理。
- **支付风控**要求毫秒级响应和误杀控制。
- **制造现场**关注物料、设备和工艺数据的连续性。
- **医疗与生命科学**必须把模型验证、临床流程和隐私保护放在交付之前。
- **能源、通信等关键基础设施**把韧性、安全和人工监督置于效率之上。

这些案例不代表行业的唯一正确路线，也没有覆盖物流、国防、零售、教育等场景。复用时应比较约束，不要比较行业名称：监管责任、实时性、物理安全、资金风险、数据敏感度和人工授权边界，比“属于哪个行业”更能决定部署方式。

| 小节 | 行业场景 | 主要工程问题 | 公开案例来源 |
| --- | --- | --- | --- |
| 14.1 | 政府与公共部门 | 政策、服务、用户反馈和敏捷治理协同 | [GOV.UK Service Manual](https://www.gov.uk/service-manual/agile-delivery/agile-government-services-introduction)、[GDS](https://gds.blog.gov.uk/2018/04/26/gov-uk-a-journey-in-scaling-agile/) |
| 14.2 | 金融与风控 | 实时评分、误报控制、规则与模型协作 | [Visa](https://usa.visa.com/about-visa/newsroom/press-releases.releaseId.20661.html)、[Mastercard](https://www.mastercard.com/us/en/news-and-trends/press/2024/february/mastercard-supercharges-consumer-protection-with-gen-ai.html) |
| 14.3 | 制造与供应链 | 数字孪生、物料流、工艺变更和可追溯 | [Siemens 客户案例](https://resources.sw.siemens.com/en-US/case-study-roj/) |
| 14.4 | 医疗与生命科学 | 临床数据、AI 验证、药物研发和安全报告 | [Mayo Clinic](https://www.mayo.edu/research/centers-programs/robert-d-patricia-e-kern-center-science-health-care-delivery/research-activities/clinical-data-science)、[Pfizer](https://www.pfizer.com/news/press-release/press-release-detail/cytoreason-announces-expanded-collaboration-deal-pfizer) |
| 14.5 | 能源、通信与关键基础设施 | 自治网络、智能电网、韧性和人机协同 | [Ericsson DNB case](https://www.ericsson.com/en/cases/2024/digital-nasional-berhad-intent-based-operations)、[美国能源部](https://www.energy.gov/nepa/articles/cx-032183-cognitive-digital-twin-development-secure-and-resilient-smart-grid) |
| 14.6 | 公开失败案例 | 高影响动作缺少限额和熔断、部署一致性缺失、演示与生产脱节（合成案例） | [JNCI Watson/MD Anderson 文章](https://academic.oup.com/jnci/article/109/5/djx113/3847623)、[Zillow SEC Form 8-K](https://www.sec.gov/Archives/edgar/data/1617640/000161764021000085/z-20211102.htm)、[Air Canada 裁决](https://decisions.civilresolutionbc.ca/crt/crtd/en/item/525448/index.do)、[SEC Knight Capital](https://www.sec.gov/files/litigation/admin/2013/34-70694.pdf) |

```mermaid
flowchart LR
    A["现场问题"] --> B["数据与流程建模"]
    B --> C["小范围验证"]
    C --> D["嵌入业务系统"]
    D --> E["监控与治理"]
    E --> B
```

阅读时要把公开材料证明的事实与可迁移的工程模式分开。前者可以通过链接核对，后者要结合自身的监管、数据质量、组织能力和风险承受度重新设计。本章按三档标注证据强度：

- **已证实事实**：监管文件、裁决、法定披露、论文或独立报道直接支持的内容。
- **供应商或机构口径**：来源方自述的结果，未经独立审计，不构成收益承诺。
- **本书推断**：从案例提炼的工程模式。案例卡中的“关键取舍”“不可外推边界”和本地验证指标都属于这一档；“现场问题”和“部署动作”中没有注明来源方的判断也属于这一档。
