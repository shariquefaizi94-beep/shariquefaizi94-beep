<div align="center">

![Sharique Faizi — Backend & Applied AI Engineer](assets/profile-banner.svg)

<a href="https://github.com/shariquefaizi94-beep/traceproof"><img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&pause=1200&color=74DCC8&center=true&vCenter=true&width=640&lines=Your+AI+agent+says+it+succeeded.+Prove+it.;Event-driven+systems+at+2M%2B+events%2Fday;Prove+the+recovery+before+touching+production;Java+21+%C2%B7+Spring+Boot+%C2%B7+Kafka+%C2%B7+AWS;LangGraph+%C2%B7+MCP+%C2%B7+Bedrock+%C2%B7+Evaluation" alt="Typing intro" /></a>

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/sharique-faizi)
[![Email](https://img.shields.io/badge/Email-Say_hello-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:shariquefaizi94@gmail.com)
[![PyPI](https://img.shields.io/pypi/v/traceproof-agent-audit?style=for-the-badge&logo=pypi&logoColor=white&label=TraceProof&color=147D70)](https://pypi.org/project/traceproof-agent-audit/)

![AWS GenAI Professional](https://img.shields.io/badge/AWS_Certified-Generative_AI_Developer_Professional-FF9900?style=flat-square&logo=amazonwebservices&logoColor=white)
![AWS Developer Associate](https://img.shields.io/badge/AWS_Certified-Developer_Associate-232F3E?style=flat-square&logo=amazonwebservices&logoColor=white)
![Profile views](https://komarev.com/ghpvc/?username=shariquefaizi94-beep&style=flat-square&color=147D70&label=Profile+views)

📍 Bengaluru, India · 🌍 Open to global relocation

</div>

---

### 👋 About me

I'm a **backend & applied AI engineer with 7+ years** building distributed systems — currently at **British Telecom**, previously **Accenture** and **Oracle Financial Services**. I design event-driven platforms on Java, Spring Boot, Kafka and AWS, and I build open-source tools that make **AI agents verifiable instead of just impressive** — from auditing what an agent did, to proving an AI-suggested incident fix is safe before it reaches production.

<div align="center">

| ⚡ Production scale | 🔄 Event streaming | 👥 Technical leadership | 🗓️ Experience |
| :---: | :---: | :---: | :---: |
| **1M+** requests/day | **2M+** events/day | Led **9** engineers | **7+** years |

</div>

> 🔭 Building **TraceProof**, **AgentDelta**, **RecoveryTwin AI**, **JarProof** and **MigrateProof** — open-source verification tooling for AI agents<br>
> 🤝 Looking for **contributors** — framework adapters, new [RecoveryTwin incident scenarios](https://github.com/shariquefaizi94-beep/RecoveryTwin-AI/blob/main/docs/architecture.md), examples and docs are great first PRs<br>
> 💼 Open to **senior backend, platform and applied AI** roles

---

### 🚀 Featured open source

> **One ecosystem for trustworthy AI agents:** **TraceProof** verifies what an agent did → **AgentDelta** finds which change broke it → **RecoveryTwin** proves a fix is safe before production.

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

---

### 📚 Free learning resources

| Resource | What you'll learn |
| :--- | :--- |
| 📘 [**Production AI Engineering Playbook**](https://github.com/shariquefaizi94-beep/production-ai-engineering-playbook) | Free, vendor-neutral guide to reliable AI agents: architecture, evals, [agentic AI](https://github.com/shariquefaizi94-beep/production-ai-engineering-playbook/blob/main/agentic_ai/README.md), [enterprise RAG](https://github.com/shariquefaizi94-beep/production-ai-engineering-playbook/blob/main/enterprise_rag/README.md), [Java AI](https://github.com/shariquefaizi94-beep/production-ai-engineering-playbook/blob/main/java_ai/README.md), [AWS GenAI](https://github.com/shariquefaizi94-beep/production-ai-engineering-playbook/blob/main/aws_genai/README.md), [LLMOps](https://github.com/shariquefaizi94-beep/production-ai-engineering-playbook/blob/main/llmops/README.md) and [AI system design](https://github.com/shariquefaizi94-beep/production-ai-engineering-playbook/blob/main/system_design/README.md), with 60 runnable offline checks and reading paths by role. [![Stars](https://img.shields.io/github/stars/shariquefaizi94-beep/production-ai-engineering-playbook?style=flat-square&logo=github&color=147D70)](https://github.com/shariquefaizi94-beep/production-ai-engineering-playbook/stargazers) |
| ✅ [**Distributed systems readiness checklist**](guides/distributed-systems.md) | Idempotency, Kafka delivery guarantees, transactional outbox, failure drills and SLOs. |
| 🤖 [**Reliable AI agents checklist**](guides/reliable-ai-agents.md) | Policy-gated tools, grounding, evaluation and safety testing. |
| 🩺 [**Safe AI incident recovery — RecoveryTwin architecture**](https://github.com/shariquefaizi94-beep/RecoveryTwin-AI/blob/main/docs/architecture.md) | How to simulate remediation plans, gate them on SLOs and data integrity, and audit the decision before any production change. See also the [security model](https://github.com/shariquefaizi94-beep/RecoveryTwin-AI/blob/main/docs/security.md). |

---

### 🛠️ Tech stack

<div align="center">

**Backend & data**<br>
![Java](https://img.shields.io/badge/Java_17%2F21-ED8B00?style=for-the-badge&logo=openjdk&logoColor=white)
![Spring Boot](https://img.shields.io/badge/Spring_Boot-6DB33F?style=for-the-badge&logo=springboot&logoColor=white)
![Kafka](https://img.shields.io/badge/Kafka-231F20?style=for-the-badge&logo=apachekafka&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-DC382D?style=for-the-badge&logo=redis&logoColor=white)
![Elasticsearch](https://img.shields.io/badge/Elasticsearch-005571?style=for-the-badge&logo=elasticsearch&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)

**AI engineering**<br>
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)
![MCP](https://img.shields.io/badge/MCP-334155?style=for-the-badge)
![Amazon Bedrock](https://img.shields.io/badge/Amazon_Bedrock-FF9900?style=for-the-badge&logo=amazonwebservices&logoColor=white)
![Spring AI](https://img.shields.io/badge/Spring_AI-6DB33F?style=for-the-badge&logo=spring&logoColor=white)

**Cloud & reliability**<br>
![AWS](https://img.shields.io/badge/AWS-232F3E?style=for-the-badge&logo=amazonwebservices&logoColor=white)
![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=for-the-badge&logo=kubernetes&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Terraform](https://img.shields.io/badge/Terraform-844FBA?style=for-the-badge&logo=terraform&logoColor=white)
![Prometheus](https://img.shields.io/badge/Prometheus-E6522C?style=for-the-badge&logo=prometheus&logoColor=white)
![Grafana](https://img.shields.io/badge/Grafana-F46800?style=for-the-badge&logo=grafana&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)

</div>

---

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
