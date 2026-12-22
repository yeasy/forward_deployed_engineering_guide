# Forward Deployed Engineering Guide

How to identify problems on site and deliver production systems that customers can run themselves.

**[Read online](https://baohua.ai/books/forward_deployed_engineering_guide/en/)** · [Chinese edition](https://baohua.ai/books/forward_deployed_engineering_guide/) · [GitBook (Chinese)](https://yeasy.gitbook.io/forward_deployed_engineering_guide/di-yi-bu-fen-ru-men-pian-li-jie-fde/01_role)

[Contents on GitHub](https://github.com/yeasy/forward_deployed_engineering_guide/blob/main/en/SUMMARY.md) · [Download PDF](https://github.com/yeasy/forward_deployed_engineering_guide/releases/download/preview-pdf/forward_deployed_engineering_guide-en.pdf)

<a href="https://baohua.ai/"><img src="cover.png" width="210" alt="Cover of Forward Deployed Engineering Guide"></a>

## About This Book

In forward deployed engineering (FDE), engineers work alongside customers to solve operational problems with software, data, and AI. The role goes beyond presales support, contracted implementation, or a one-time consulting project. Engineers start with a loosely defined problem and deliver a production system the customer can run, monitor, govern, and improve.

FDE began as a practice at a handful of companies and is now used to deliver enterprise AI at scale:

- Palantir’s FDE practice brought the role to the industry’s attention. Its Foundry platform also includes [AI FDE](https://www.palantir.com/docs/foundry/ai-fde/overview), an agent that operates the platform through conversational commands.
- OpenAI launched the [OpenAI Deployment Company](https://openai.com/index/openai-launches-the-deployment-company/) to embed engineers in customer organizations, where they identify where AI can have the greatest impact and redesign critical workflows.
- Accenture and Microsoft launched an [FDE practice](https://newsroom.accenture.com/news/2026/accenture-launches-microsoft-forward-deployed-engineering-practice-to-help-organizations-scale-ai-across-the-enterprise) to help enterprises scale AI.

This book is for engineers, technical leads, product managers, solutions architects, platform engineers, AI application developers, and enterprise digital transformation leaders who want a systematic understanding of FDE.

## Where to Start

- **New to FDE** · Start with [Chapter 1 · The Scope of the FDE Role](01_role/README.md) to understand how FDE, presales, solutions architects, and platform teams divide responsibilities.
- **About to start working on-site with a customer** · Start with [Chapter 2 · Problem Discovery in the Field](02_discovery/README.md). Choose one business process, document its current state and constraints, and write down the hypotheses the first pilot will test.
- **Preparing to move a pilot into production** · Start with [User Rollout and Operational Cutover](11_production/11.4_launch.md) and plan a phased cutover. Use the [Delivery Evidence Package Templates](appendix/templates.md) to review the evidence for data, security, LLMOps, and operations, along with the conditions for rollback and handover and who is responsible for each.

The manufacturing case in the [Capstone Project](appendix/capstone.md) covers a complete delivery cycle, from field research to handoff. It comes with [synthetic data and a script](https://github.com/yeasy/forward_deployed_engineering_guide/tree/main/examples/capstone). After calculating your baseline, use the [worked answer](appendix/capstone_answer.md) to check your numbers, data contract, and acceptance decision. Use the [Delivery Evidence Package Templates](appendix/templates.md) to record baseline performance and operating constraints. Assemble the evidence the customer needs to assess readiness, then check the result against the [Automatic Failure Criteria](appendix/capstone.md#automatic-failure-criteria).

<details>

<summary>Reading paths by role</summary>

- **Forward deployed engineers and solutions engineers** · Read from [The Scope of the FDE Role](01_role/README.md) through Chapter 4 to document field findings, make architectural decisions, and develop a delivery plan. Then read Chapters 7–8 and 10–12 and use the appendix templates to prepare evidence for launch.
- **Platform and DevOps engineers** · Start with [Cloud-Native Runtime Infrastructure](05_cloud_native/README.md). Read Chapters 5–6, 8, and 12–13 in order to plan how to promote the same artifact across environments, roll it back, and operate it.
- **AI application engineers** · Start with [Connecting Data Sources and Defining Data Contracts](07_data/7.1_contract.md). Then read Chapters 8–12 and 16 to define data access permissions, evaluation thresholds, and conditions for human takeover in a RAG system or agent.
- **Technical and product leads** · Read [The Scope of the FDE Role](01_role/README.md) and [Delivery Cadence and Team Collaboration](04_delivery/README.md) first. Then use Chapters 11–12 and 14–16 and the appendix templates to clarify delivery responsibilities, define handover criteria, and identify opportunities to turn project work into product features.

</details>

## Book Structure

- **Introduction · Understanding FDE (Chapters 1–4)** · Read [The Scope of the FDE Role](01_role/README.md) first, then explore problem discovery in the field, architectural trade-offs, and collaboration during delivery.
- **Engineering · Cloud-Native Systems and Automated Delivery (Chapters 5–8)** · Start with [Cloud-Native Runtime Infrastructure](05_cloud_native/README.md) to learn about Kubernetes, GitOps, infrastructure as code, data integration, security, and compliance.
- **Production · AI-Native Systems (Chapters 9–12)** · Start with [AI-Native FDE](09_ai_native/README.md) to learn how to integrate LLMs, RAG, and agents into business workflows and use evaluation and observability to support launch and field operations.
- **Practice · Scaling and Industry Deployments (Chapters 13–16)** · Start with [The Tooling Ecosystem and Platform Development](13_tooling/README.md). Cases from finance, manufacturing, healthcare, and other industries illustrate how platforms and organizations enable teams to reuse delivery capabilities.

The appendices include a [Glossary](appendix/glossary.md), [References](appendix/references.md), a [Tool Index](appendix/tools.md), [Delivery Evidence Package Templates](appendix/templates.md), a [Capstone Project](appendix/capstone.md) with a [worked answer](appendix/capstone_answer.md), the [Chapter 14 Claim Ledger](appendix/claim_ledger.md), and a [Verification Checklist for Rapidly Changing Facts](appendix/volatile_facts.md).

## Further Reading

- **Containers, images, and Kubernetes** · [Docker Practice](https://baohua.ai/books/docker_practice/en/)
- **Task decomposition, prompt design, and evaluation** · [Prompt Engineering Guide](https://baohua.ai/books/prompt_engineering_guide/en/)
- **RAG, memory, and context management** · [Context Engineering Guide](https://baohua.ai/books/context_engineering_guide/en/)
- **Agent runtimes, tool layers, and observability** · [Harness Engineering Guide](https://baohua.ai/books/harness_engineering_guide/en/)
- **Prompt injection, data leaks, and AI governance** · [AI Security Guide](https://baohua.ai/books/ai_security_guide/en/)

## Feedback and Contributions

Report errors or suggest improvements through [GitHub Issues](https://github.com/yeasy/forward_deployed_engineering_guide/issues), or [submit a pull request](https://github.com/yeasy/forward_deployed_engineering_guide/pulls).

<details>

<summary>Local preview and builds</summary>

From the repository root, install and run [mdPress](https://github.com/yeasy/mdPress) to preview the English edition locally.

```bash
brew install --cask yeasy/tap/mdpress-cli
mdpress-cli serve en
```

Check Markdown links and code fences, then build the static site, PDF, and ePub.

```bash
python3 check_project_rules.py
mdpress-cli build --format site,pdf,epub en
```

Building a single-file HTML edition for offline reading requires Pandoc 3.5, Chrome, and Node.js. Set `CHROME_BIN` to the path of the Chrome executable on your machine.

```bash
PUPPETEER_SKIP_DOWNLOAD=true npm ci --prefix tools/mermaid --ignore-scripts
export PATH="$PWD/tools/mermaid/node_modules/.bin:$PATH"
export CHROME_BIN="/path/to/chrome"
python3 tools/render_mermaid.py --book-dir en --svg-out /tmp/fde-mermaid --strict
python3 tools/build_html_reader.py --book-dir en --title "Forward Deployed Engineering Guide" \
  --svg-dir /tmp/fde-mermaid --out forward_deployed_engineering_guide-en.html --strict
```

</details>

<details>

<summary>Preview editions, continuous integration, and releases</summary>

The preview edition tracks changes to the default branch. It includes an English [PDF](https://github.com/yeasy/forward_deployed_engineering_guide/releases/download/preview-pdf/forward_deployed_engineering_guide-en.pdf), a Chinese [PDF](https://github.com/yeasy/forward_deployed_engineering_guide/releases/download/preview-pdf/forward_deployed_engineering_guide.pdf), a Chinese [single-file HTML](https://github.com/yeasy/forward_deployed_engineering_guide/releases/download/preview-pdf/forward_deployed_engineering_guide.html), and [SHA256SUMS](https://github.com/yeasy/forward_deployed_engineering_guide/releases/download/preview-pdf/SHA256SUMS). Official releases currently cover only the Chinese edition and include build provenance attestations.

- `CI` runs tests and project checks on pushes to `main`, on pull requests, and when triggered manually. It also builds and verifies the Chinese PDF, single-file HTML, and checksums.
- `Update Preview Publications` builds and verifies the Chinese and English PDFs, the Chinese HTML, and checksums in a read-only job. A separate job publishes them to `preview-pdf`.
- `Auto Release` builds the Chinese PDF, HTML, and checksums when a `v*` tag is pushed. A separate job generates build provenance attestations and publishes the release to GitHub Releases. Manual runs produce only verified build artifacts.
- `Dependency auto-merge` merges patch and minor updates to GitHub Actions. Major updates and minor updates to 0.x versions wait for human review. The default branch must be protected, with the relevant checks marked as required.

</details>
