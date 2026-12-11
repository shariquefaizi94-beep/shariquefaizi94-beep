<div align="center">

<!-- Custom vector identity; all core profile visuals are repository-hosted. -->
<img src="assets/profile-banner.svg" alt="Sharique Faizi, Backend and Applied AI Engineer — 7+ years, 1M+ API requests/day, 2M+ events/day, technical leadership for 9 engineers" width="100%">

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/sharique-faizi)
[![Email](https://img.shields.io/badge/Email-Say_hello-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:shariquefaizi94@gmail.com)
[![PyPI](https://img.shields.io/pypi/v/traceproof-agent-audit?style=for-the-badge&logo=pypi&logoColor=white&label=TraceProof&color=147D70)](https://pypi.org/project/traceproof-agent-audit/)

![AWS GenAI Professional](https://img.shields.io/badge/AWS_Certified-Generative_AI_Developer_Professional-FF9900?style=flat-square&logo=amazonwebservices&logoColor=white)
![AWS Developer Associate](https://img.shields.io/badge/AWS_Certified-Developer_Associate-232F3E?style=flat-square&logo=amazonwebservices&logoColor=white)

**Building reliable distributed systems and evidence-first AI agents.**  
Bengaluru, India · Open to global relocation

[Featured work](#featured-work) · [Engineering experience](#engineering-experience) · [Tech stack](#tech-stack) · [Resources](#resources)

</div>

## Featured work

I build tools that verify **what AI agents did, what changed, and whether a proposed action is safe**. Start with these six open-source projects.

| Project | What it solves | Explore |
| :--- | :--- | :--- |
| **[TraceProof](https://github.com/shariquefaizi94-beep/traceproof)** | Deterministic AI-agent audit verification: tool scope, approvals, citations, replay and budgets. CLI, MCP, LangGraph and Spring AI. | [Live demo](https://shariquefaizi94-beep.github.io/traceproof/) · [PyPI](https://pypi.org/project/traceproof-agent-audit/) |
| **[AgentDelta](https://github.com/shariquefaizi94-beep/AgentDelta)** | Isolates minimal observed combinations of configuration changes that break an agent release. | [Report explorer](https://shariquefaizi94-beep.github.io/AgentDelta/) · [Architecture](https://github.com/shariquefaizi94-beep/AgentDelta/blob/main/docs/architecture.md) |
| **[RecoveryTwin AI](https://github.com/shariquefaizi94-beep/RecoveryTwin-AI)** | Simulates incident remediation, gates on SLOs/data integrity and audits the decision; no production writes. | [Live demo](https://shariquefaizi94-beep.github.io/RecoveryTwin-AI/) · [Architecture](https://github.com/shariquefaizi94-beep/RecoveryTwin-AI/blob/main/docs/architecture.md) |
| **[JarProof](https://github.com/shariquefaizi94-beep/jarproof)** | Verifies AI-generated claims about legacy Java by executing the original JAR. | [Demo](https://github.com/shariquefaizi94-beep/jarproof#try-it-in-60-seconds) |
| **[MigrateProof](https://github.com/shariquefaizi94-beep/migrateproof)** | Detects behavioral regressions between old and AI-upgraded Java binaries. | [Demo](https://github.com/shariquefaizi94-beep/migrateproof#try-it-in-60-seconds) |
| **[Production AI Engineering Playbook](https://github.com/shariquefaizi94-beep/production-ai-engineering-playbook)** | Vendor-neutral learning path with runnable labs in agentic AI, RAG, LLMOps, Java and AWS. | [Start learning](https://github.com/shariquefaizi94-beep/production-ai-engineering-playbook#start-in-five-minutes) |

<p align="center"><img src="assets/profile-metrics.svg" width="100%" alt="Six featured projects: documented demonstration evidence and public GitHub push dates"></p>
<p align="center"><sub>Activity reflects public GitHub metadata from the latest refresh; demonstration counts are documented project fixtures, not production benchmarks. <a href="scripts/profile_metrics.py">Dashboard source</a>.</sub></p>

<details>
<summary><b>How the projects work together — architecture diagrams</b></summary>

> **AI agent lifecycle:** AgentDelta evaluates release changes → TraceProof audits agent executions → RecoveryTwin assesses incident-remediation proposals in simulation.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/diagrams/ecosystem-dark.svg">
    <img src="assets/diagrams/ecosystem-light.svg" alt="How the three projects fit together: AgentDelta tests every combination of an agent change and gates the release; the agent in use produces an audit trace that TraceProof verifies; TraceProof also verifies AgentDelta's variants and RecoveryTwin's decisions; RecoveryTwin turns AI-suggested incident fixes into an eligible plan for the SRE, and AgentDelta runs a regression contract against it" width="860">
  </picture>
</p>
<p align="center"><sub>Animated diagram made with <a href="https://github.com/tt-a1i/archify">Archify</a>. Each project's README has an architecture diagram plus a step-by-step workflow, sequence or lifecycle diagram, traced to its source code.</sub></p>

> **For legacy Java:** **JarProof** checks what your AI says an old JAR does → **MigrateProof** checks the AI's upgrade kept that behaviour.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/diagrams/java-toolkit-dark.svg">
    <img src="assets/diagrams/java-toolkit-light.svg" alt="Legacy Java workflow: the AI's claims about a legacy JAR are checked by JarProof; the verified facts guide an AI-assisted upgrade; MigrateProof compares the old and new JAR, reusing JarProof claims as probes; its diff report says whether the upgrade is safe to merge" width="640">
  </picture>
</p>

</details>

<details>
<summary><b>Full project catalog — setup commands, CI and documentation</b></summary>

<table>
<tr>
<td width="50%" valign="top">

#### 🛡️ [TraceProof](https://github.com/shariquefaizi94-beep/traceproof)
**Your agent reports success. Verify the evidence.**

A local-first CLI + MCP server that checks AI-agent audit traces: tenant and tool scope, independent human approval, replay detection, citation provenance and budgets. Adapters for **LangGraph** and **Spring AI**.

```bash
pip install traceproof-agent-audit
```

[![Stars](https://img.shields.io/github/stars/shariquefaizi94-beep/traceproof?style=flat-square&logo=github&color=147D70)](https://github.com/shariquefaizi94-beep/traceproof/stargazers)
![License](https://img.shields.io/badge/license-MIT-blue?style=flat-square)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Tests](https://img.shields.io/badge/tests-50_passing-2EA44F?style=flat-square)

[Website](https://shariquefaizi94-beep.github.io/traceproof/) · [Quick start](https://github.com/shariquefaizi94-beep/traceproof#quick-start) · [Showcase](https://github.com/shariquefaizi94-beep/traceproof#showcase)

</td>
<td width="50%" valign="top">

#### 🔬 [AgentDelta](https://github.com/shariquefaizi94-beep/AgentDelta)
**Which config change broke your agent release?**

Finds the *smallest combination* of model, prompt, knowledge, tool, access and guardrail changes that causes a failure — using bounded combinatorial testing, TraceProof-verified traces and CI exit codes. Opt-in **Amazon Bedrock / AgentCore** adapters.

```bash
git clone https://github.com/shariquefaizi94-beep/AgentDelta
```

[![Stars](https://img.shields.io/github/stars/shariquefaizi94-beep/AgentDelta?style=flat-square&logo=github&color=147D70)](https://github.com/shariquefaizi94-beep/AgentDelta/stargazers)
![License](https://img.shields.io/badge/license-MIT-blue?style=flat-square)
![Python](https://img.shields.io/badge/Python_3.10%E2%80%933.12-3776AB?style=flat-square&logo=python&logoColor=white)
![Tests](https://img.shields.io/badge/tests-44_passing-2EA44F?style=flat-square)

[Website](https://shariquefaizi94-beep.github.io/AgentDelta/) · [Architecture](https://github.com/shariquefaizi94-beep/AgentDelta/blob/main/docs/architecture.md) · [AIP-C01 skill map](https://github.com/shariquefaizi94-beep/AgentDelta/blob/main/docs/certification-map.md)

</td>
</tr>
<tr>
<td colspan="2" valign="top">

#### 🩺 [RecoveryTwin AI](https://github.com/shariquefaizi94-beep/RecoveryTwin-AI) — *prove the recovery before touching production*
An AI agent can suggest a fix that makes an outage worse. RecoveryTwin tests alternative recovery plans for **PostgreSQL saturation, Kafka consumer lag and Redis cache-miss storms** in a 12-tick synthetic workload model, gates them on SLOs and data integrity, and has every decision independently audited by **TraceProof** and regression-tested by **AgentDelta**. Interactive incident workbench, optional Bedrock adapter, zero production writes.

```bash
pip install git+https://github.com/shariquefaizi94-beep/RecoveryTwin-AI && recoverytwin serve
```

[![Stars](https://img.shields.io/github/stars/shariquefaizi94-beep/RecoveryTwin-AI?style=flat-square&logo=github&color=147D70)](https://github.com/shariquefaizi94-beep/RecoveryTwin-AI/stargazers)
[![CI](https://img.shields.io/github/actions/workflow/status/shariquefaizi94-beep/RecoveryTwin-AI/ci.yml?style=flat-square&label=verification&logo=githubactions&logoColor=white)](https://github.com/shariquefaizi94-beep/RecoveryTwin-AI/actions/workflows/ci.yml)
![License](https://img.shields.io/badge/license-MIT-blue?style=flat-square)
![Python](https://img.shields.io/badge/Python_3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![Scope](https://img.shields.io/badge/scope-simulation_only-F2BC75?style=flat-square)

[Quickstart](https://github.com/shariquefaizi94-beep/RecoveryTwin-AI#quickstart) · [Architecture](https://github.com/shariquefaizi94-beep/RecoveryTwin-AI/blob/main/docs/architecture.md) · [Security](https://github.com/shariquefaizi94-beep/RecoveryTwin-AI/blob/main/docs/security.md) · [Roadmap](https://github.com/shariquefaizi94-beep/RecoveryTwin-AI/blob/main/ROADMAP.md)

</td>
</tr>
<tr>
<td colspan="2" valign="top">

#### 🔍 [JarProof](https://github.com/shariquefaizi94-beep/jarproof) — *AI proposes what a legacy JAR does. The JAR decides.*
Verified reverse engineering for Java. An AI agent reads decompiled code and proposes what each method does; JarProof turns every claim into a real test, runs it against the **original JAR** and marks it **verified, refuted or invalid** with evidence. It catches off-by-one boundaries, wrong rounding modes, hidden state and invented methods. MCP server for Claude Code and Cursor, Vineflower decompilation, CI gate, no API key.

```bash
pip install "git+https://github.com/shariquefaizi94-beep/jarproof.git" && jarproof demo
```

[![Stars](https://img.shields.io/github/stars/shariquefaizi94-beep/jarproof?style=flat-square&logo=github&color=147D70)](https://github.com/shariquefaizi94-beep/jarproof/stargazers)
[![CI](https://img.shields.io/github/actions/workflow/status/shariquefaizi94-beep/jarproof/ci.yml?style=flat-square&label=verification&logo=githubactions&logoColor=white)](https://github.com/shariquefaizi94-beep/jarproof/actions/workflows/ci.yml)
![License](https://img.shields.io/badge/license-MIT-blue?style=flat-square)
![Java](https://img.shields.io/badge/Java_17%2B-ED8B00?style=flat-square&logo=openjdk&logoColor=white)
![Python](https://img.shields.io/badge/Python_3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)

[How it works](https://github.com/shariquefaizi94-beep/jarproof#how-it-works) · [Use with your AI agent](https://github.com/shariquefaizi94-beep/jarproof#use-with-your-ai-agent) · [Claims format](https://github.com/shariquefaizi94-beep/jarproof#the-claims-format)

</td>
</tr>
<tr>
<td colspan="2" valign="top">

#### 🔁 [MigrateProof](https://github.com/shariquefaizi94-beep/migrateproof) — *your AI upgraded the Java code. Did the behaviour survive?*
Runs the same inputs against the **old JAR and the new JAR** after an AI-assisted Java 8 → 21 or Spring Boot upgrade, and reports every method whose behaviour changed, with evidence. No expected values needed: the old JAR is the reference. Inputs are generated from the bytecode itself; JarProof claims add domain cases. Catches changed rounding, off-by-one dates, normalisation changes and removed APIs (with rename hints). MCP server, `--strict` CI gate.

```bash
pip install "git+https://github.com/shariquefaizi94-beep/migrateproof.git" && migrateproof demo
```

[![Stars](https://img.shields.io/github/stars/shariquefaizi94-beep/migrateproof?style=flat-square&logo=github&color=147D70)](https://github.com/shariquefaizi94-beep/migrateproof/stargazers)
[![CI](https://img.shields.io/github/actions/workflow/status/shariquefaizi94-beep/migrateproof/ci.yml?style=flat-square&label=verification&logo=githubactions&logoColor=white)](https://github.com/shariquefaizi94-beep/migrateproof/actions/workflows/ci.yml)
![License](https://img.shields.io/badge/license-MIT-blue?style=flat-square)
![Java](https://img.shields.io/badge/Java_17%2B-ED8B00?style=flat-square&logo=openjdk&logoColor=white)

</td>
</tr>
<tr>
<td width="50%" valign="top">

#### ☕ [Backend Engineering Portfolio](https://github.com/shariquefaizi94-beep/backend-portfolio-projects)
Six Java 21 / Spring Boot projects: workflow orchestration with sagas, transactional outbox, event-driven microservices, real-time streaming analytics, Kubernetes and observability.

[![Stars](https://img.shields.io/github/stars/shariquefaizi94-beep/backend-portfolio-projects?style=flat-square&logo=github&color=147D70)](https://github.com/shariquefaizi94-beep/backend-portfolio-projects/stargazers)
![Java](https://img.shields.io/badge/Java_21-ED8B00?style=flat-square&logo=openjdk&logoColor=white)
![Kafka](https://img.shields.io/badge/Kafka-231F20?style=flat-square&logo=apachekafka)

</td>
<td width="50%" valign="top">

#### 🧠 [AssumptionOS](https://github.com/shariquefaizi94-beep/assumption-os)
Discovers the implicit assumptions hiding in a codebase — Kafka ordering, idempotency, transaction boundaries — and turns them into verified invariants. *AI proposes, evidence proves.*

[![Stars](https://img.shields.io/github/stars/shariquefaizi94-beep/assumption-os?style=flat-square&logo=github&color=147D70)](https://github.com/shariquefaizi94-beep/assumption-os/stargazers)
![License](https://img.shields.io/badge/license-MIT-blue?style=flat-square)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)

</td>
</tr>
</table>

<details>
<summary><b>More projects</b></summary>
<br>

| Project | What it does |
| :--- | :--- |
| [**ServeWell IT Support Agent**](https://github.com/shariquefaizi94-beep/servewell-it-support-agent) | Offline agentic L1 IT-support POC: hybrid retrieval, grounded step-by-step guidance with citations, policy-gated actions and a full audit trace (~70 ms/ticket on CPU). |
| [**Europe PMC Institution Portfolio**](https://github.com/shariquefaizi94-beep/europepmc-institution-portfolio) | Spring Boot 3.5 service that maps a university name to its research grants and linked publications via the Europe PMC APIs. |

</details>

</details>

## Engineering experience

**Backend & applied AI engineer with 7+ years of experience** at British Telecom, previously Accenture and Oracle Financial Services.

| Production engineering | Highlights |
| :--- | :--- |
| Distributed services | 8 Java/Spring Boot microservices serving 1M+ daily requests |
| Event-driven architecture | Kafka pipelines processing 2M+ daily events |
| Performance engineering | p99 latency improved from approximately 450 ms to 180 ms |
| Technical leadership | Technical design and mentoring for a cross-geography team of 9 engineers |
| AI & automation | LangGraph workflow orchestration, MCP tooling, retrieval evaluation and human-in-the-loop guardrails |

Focused on **Senior / Staff Backend Engineering, AI Platform Engineering and Technical Lead** opportunities, with a reliability-first approach.

## Tech stack

<div align="center">

**Backend & distributed systems**

![Java, Spring, Kafka, PostgreSQL, Redis, Elasticsearch](https://skillicons.dev/icons?i=java,spring,kafka,postgres,redis,elasticsearch&theme=dark)

**AI engineering**

Python · FastAPI · LangGraph · LangChain · Spring AI · MCP · Amazon Bedrock · RAG · Evaluation

**Cloud & reliability**

![AWS, Docker, Kubernetes, Terraform, Prometheus, Grafana, GitHub Actions](https://skillicons.dev/icons?i=aws,docker,kubernetes,terraform,prometheus,grafana,githubactions&theme=dark)

</div>

## LeetCode

<div align="center">

[![LeetCode stats](https://leetcard.jacoblin.cool/4k2FDQt3JN?theme=light,dark&ext=heatmap)](https://leetcode.com/u/4k2FDQt3JN/)

</div>

## Resources

| Resource | What you'll learn |
| :--- | :--- |
| 📘 [**Production AI Engineering Playbook**](https://github.com/shariquefaizi94-beep/production-ai-engineering-playbook) | Free, vendor-neutral guide to reliable AI agents: architecture, evals, [agentic AI](https://github.com/shariquefaizi94-beep/production-ai-engineering-playbook/blob/main/agentic_ai/README.md), [enterprise RAG](https://github.com/shariquefaizi94-beep/production-ai-engineering-playbook/blob/main/enterprise_rag/README.md), [Java AI](https://github.com/shariquefaizi94-beep/production-ai-engineering-playbook/blob/main/java_ai/README.md), [AWS GenAI](https://github.com/shariquefaizi94-beep/production-ai-engineering-playbook/blob/main/aws_genai/README.md), [LLMOps](https://github.com/shariquefaizi94-beep/production-ai-engineering-playbook/blob/main/llmops/README.md) and [AI system design](https://github.com/shariquefaizi94-beep/production-ai-engineering-playbook/blob/main/system_design/README.md), with 60 runnable offline checks and reading paths by role. [![Stars](https://img.shields.io/github/stars/shariquefaizi94-beep/production-ai-engineering-playbook?style=flat-square&logo=github&color=147D70)](https://github.com/shariquefaizi94-beep/production-ai-engineering-playbook/stargazers) |
| ✅ [**Distributed systems readiness checklist**](guides/distributed-systems.md) | Idempotency, Kafka delivery guarantees, transactional outbox, failure drills and SLOs. |
| 🤖 [**Reliable AI agents checklist**](guides/reliable-ai-agents.md) | Policy-gated tools, grounding, evaluation and safety testing. |
| 🩺 [**Safe AI incident recovery — RecoveryTwin architecture**](https://github.com/shariquefaizi94-beep/RecoveryTwin-AI/blob/main/docs/architecture.md) | How to simulate remediation plans, gate them on SLOs and data integrity, and audit the decision before any production change. See also the [security model](https://github.com/shariquefaizi94-beep/RecoveryTwin-AI/blob/main/docs/security.md). |



### ⭐ Support the work

If any of these projects or guides saved you time:

- ⭐ **Star** [TraceProof](https://github.com/shariquefaizi94-beep/traceproof), [AgentDelta](https://github.com/shariquefaizi94-beep/AgentDelta) or [RecoveryTwin AI](https://github.com/shariquefaizi94-beep/RecoveryTwin-AI), [JarProof](https://github.com/shariquefaizi94-beep/jarproof) or [MigrateProof](https://github.com/shariquefaizi94-beep/migrateproof) — it helps other engineers find them
- 🍴 **Fork** and try them on your own agent traces and incidents — then tell me what broke
- 🐛 **Open an issue** on [TraceProof](https://github.com/shariquefaizi94-beep/traceproof/issues), [AgentDelta](https://github.com/shariquefaizi94-beep/AgentDelta/issues) or [RecoveryTwin AI](https://github.com/shariquefaizi94-beep/RecoveryTwin-AI/issues) with a bug, idea, framework adapter or incident scenario you'd like to see
- 🔁 **Share** a guide with your team

<div align="center">

<br>

**AI may propose. Evidence must prove.**

</div>

