# Chapter 1: The Scope of the FDE Role

Forward deployed engineering (FDE) places engineers where the customer’s work happens. They start with an important but poorly defined problem. Often the available information is incomplete, legacy systems are hard to change, and access controls and operating procedures limit what can safely run in production. The engineer’s job is to build a system the customer can run, monitor, govern, and reuse. That responsibility cuts across presales, consulting, implementation, and customer success.

Palantir helped establish the role and [describes FDE as a way to develop platforms and products continuously](https://www.palantir.com/docs/foundry/architecture-center/overview). Engineers work closely with customers and core engineering teams to incorporate field experience into the platform. Other organizations have adopted similar roles. OpenAI [embeds engineers in complex organizations to deploy frontier AI](https://openai.com/index/openai-launches-the-deployment-company/), identify high-impact applications, redesign workflows, and build systems that last. Anthropic’s hiring materials likewise ask engineers to [work alongside strategic customers, deliver AI applications, and share repeatable deployment patterns](https://job-boards.greenhouse.io/anthropic).

Titles vary. Anthropic has advertised both Forward Deployed and Applied AI Architect roles. Listings with Forward Deployed in the title disappeared for a time and later returned. Compare responsibilities across roles and check when the evidence was collected in the [verification table](../appendix/volatile_facts.md).

This chapter examines why the role emerged, how it changes software delivery, and how forward deployed engineers work with colleagues in solutions architecture, presales, site reliability, platform engineering, professional services, and customer success. It then considers how to measure the results and recognize common failures.

```mermaid
flowchart LR
    A["Business operations"] --> B["Problem discovery"]
    B --> C["Engineering delivery"]
    C --> D["Production operations"]
    D --> E["Value measurement"]
    E --> F["Product feedback"]
    F --> C
```

The role connects day-to-day operations with engineering decisions, product priorities, and business outcomes. It also needs clear limits on the problems the engineer takes on.
