# 第一章：FDE 的角色边界

前线部署工程（Forward Deployed Engineering，FDE）的关键在于“前线”和“工程”同时成立：工程师进入真实业务现场，面对不完整的信息、遗留系统、权限约束和生产风险，把一个模糊但高价值的问题推进为客户能够运行、监控、治理和复用的系统。这份责任横跨售前、咨询、实施和客户成功，只看岗位名称无法判断。

Palantir 把 FDE [描述为持续开发平台与产品的方法](https://www.palantir.com/docs/foundry/architecture-center/overview)：工程师尽可能贴近问题，与核心工程团队协同，把现场反馈转化为平台能力。其他公司也设立了类似职责。OpenAI 让 FDE [进入面对复杂问题的组织](https://openai.com/index/openai-launches-the-deployment-company/)，找出 AI 影响最大的环节，重构工作流并建成持久的系统。Anthropic 的招聘材料要求 FDE [嵌入战略客户、交付 AI 应用，并总结可重复的部署模式](https://job-boards.greenhouse.io/anthropic)。

岗位名称会变。Anthropic 同时招聘 Forward Deployed 和 Applied AI Architect 两类岗位，前者曾一度从招聘板上消失，后来又重新挂出。对照岗位应看职责，不看名称，核验日期见[快变事实核验表](../appendix/volatile_facts.md)。

本章先说明 FDE 为何出现、如何改变软件交付，再划清它与解决方案架构师、售前工程师、SRE、平台工程师、专业服务和客户成功的分工，最后讨论如何衡量成效、识别常见反模式。

```mermaid
flowchart LR
    A["业务现场"] --> B["问题发现"]
    B --> C["工程交付"]
    C --> D["生产运行"]
    D --> E["价值度量"]
    E --> F["产品反哺"]
    F --> C
```

FDE 连接现场、工程、产品和业务结果，更需要说清哪些问题不归它承担。
