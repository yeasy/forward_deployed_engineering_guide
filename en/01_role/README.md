# Chapter 1: The Scope of the FDE Role

Forward deployed engineering (FDE) places engineers where the customer’s work happens. They start with an important but poorly defined problem, incomplete information, legacy systems, access restrictions, and production risk. Their job is to turn that problem into a system the customer can run, monitor, govern, and reuse. The responsibility cuts across presales, consulting, implementation, and customer success, so a job title alone does not define it.

Palantir [describes FDE as a way to develop platforms and products continuously](https://www.palantir.com/docs/foundry/architecture-center/overview). Engineers get as close as possible to the problem and work with core engineering teams to turn field feedback into platform features. Other companies have adopted similar roles. OpenAI [embeds engineers in organizations working on complex problems](https://openai.com/index/openai-launches-the-deployment-company/), where they identify where AI can have the greatest impact, redesign workflows, and build systems that last. Anthropic’s job postings ask forward deployed engineers to [embed with strategic customers, deliver AI applications, and codify repeatable deployment patterns](https://job-boards.greenhouse.io/anthropic).

Titles change. Anthropic advertises both Forward Deployed and Applied AI Architect roles. Listings with Forward Deployed in the title disappeared for a time and later returned. Compare roles by responsibility rather than by title. The [verification table](../appendix/volatile_facts.md) records when this information was last checked.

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

The role connects day-to-day operations, engineering, product priorities, and business outcomes. That makes it all the more important to state which problems it does not own.
