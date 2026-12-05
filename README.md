<div align="center">

![Sharique Faizi — Backend & Applied AI Engineer](assets/profile-banner.svg)

**Building reliable systems at scale — from event-driven microservices to evidence-grounded AI agents.**

![AWS GenAI Professional](https://img.shields.io/badge/AWS-Certified_Generative_AI_Developer_Professional-FF9900?style=for-the-badge&logoColor=white)
![AWS Developer Associate](https://img.shields.io/badge/AWS-Certified_Developer_Associate-232F3E?style=for-the-badge)

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=flat-square&logo=linkedin)](https://www.linkedin.com/in/sharique-faizi)
[![Email](https://img.shields.io/badge/Email-Contact-D14836?style=flat-square&logo=gmail)](mailto:shariquefaizi94@gmail.com)

Bengaluru, India · Open to global relocation

</div>

---

## Flagship open-source project — TraceProof

[![TraceProof — Verify AI agent execution traces](traceproof/assets/traceproof.svg)](https://github.com/shariquefaizi94-beep/traceproof)

**Your agent reports success. Verify the execution evidence.**

TraceProof is my MIT-licensed, standalone open-source CLI and MCP verification tool for AI-agent audit traces: tenant and tool scope, independent approval, replay detection, citation provenance and budgets. Install from PyPI: `pip install traceproof-agent-audit`.

[**PyPI package**](https://pypi.org/project/traceproof-agent-audit/0.2.0/) · [**Live website**](https://shariquefaizi94-beep.github.io/traceproof/) · [**Download release**](https://github.com/shariquefaizi94-beep/traceproof/releases/tag/v0.2.0) · [**Get started**](https://github.com/shariquefaizi94-beep/traceproof#quick-start) · [See a reproducible example](https://github.com/shariquefaizi94-beep/traceproof#showcase) · [Connect an AI agent](https://github.com/shariquefaizi94-beep/traceproof#connect-an-ai-agent)

[LangGraph adapter](https://github.com/shariquefaizi94-beep/traceproof/blob/main/docs/langgraph.md) · [Spring AI adapter](https://github.com/shariquefaizi94-beep/traceproof/blob/main/integrations/spring-ai/README.md) · [Local web playground](https://github.com/shariquefaizi94-beep/traceproof/blob/main/docs/playground.md)

**v0.2.0 · 50 tests passed in GitHub Actions (47 Python + 3 Java).** [Verified CI run](https://github.com/shariquefaizi94-beep/shariquefaizi94-beep/actions/runs/47487788691)

## AWS GenAI Professional showcase — AgentDelta

[**AgentDelta — AI agent change-impact and failure isolation**](https://github.com/shariquefaizi94-beep/AgentDelta)

AgentDelta tests combinations of model, prompt, retrieval, tools, access and guardrail changes, using TraceProof as an independent policy verifier. The included deterministic fixture isolates an unapproved write attempt caused by a knowledge-base and access change acting together.

**44 tests passing on Python 3.10 and 3.12 · 6 Floci integration checks passed.** [Verified unit CI](https://github.com/shariquefaizi94-beep/AgentDelta/actions/runs/47514361558) · [Floci integration evidence](https://github.com/shariquefaizi94-beep/AgentDelta/actions/runs/47514361580). AgentDelta runs actual AWS SDK requests through Floci 2.6.0 and a deterministic local model fixture: 12 trials, 15 emulated Converse calls, KMS signing, S3 archival, and AgentCore registry/stub validation. Zero real AWS calls; live AWS deployment remains a planned milestone.

[Explore the project](https://github.com/shariquefaizi94-beep/AgentDelta) · [Architecture](https://github.com/shariquefaizi94-beep/AgentDelta/blob/main/docs/architecture.md) · [AIP-C01 skill map](https://github.com/shariquefaizi94-beep/AgentDelta/blob/main/docs/certification-map.md)

## Engineering knowledge hub — Production AI Engineering Playbook

[![Explore the playbook](https://img.shields.io/badge/Explore-Production_AI_Engineering_Playbook-147D70?style=for-the-badge)](production-ai-engineering-playbook/README.md)

A vendor-neutral learning path for engineers building **reliable AI agents and platforms**.

- Reference architectures and trust boundaries
- Evaluation, release gates and operational failure drills
- Runnable Python policy-gated agent lab with seven regression tests
- [Agentic AI Engineering](production-ai-engineering-playbook/agentic_ai/README.md): tool authorization, independent human review and 12 additional tests

[Start learning →](production-ai-engineering-playbook/README.md) · [Run the lab →](production-ai-engineering-playbook/engine.py)

- [Enterprise RAG](production-ai-engineering-playbook/enterprise_rag/README.md): scoped retrieval, rank fusion, evidence validation and 16 additional tests

- [Java AI Engineering](production-ai-engineering-playbook/java_ai/README.md): Java 21 policy gateway and Spring AI integration design
- [AWS Generative AI](production-ai-engineering-playbook/aws_genai/README.md): Bedrock Converse request adapter and guardrail configuration
- [LLMOps and AI Observability](production-ai-engineering-playbook/llmops/README.md): metrics and release gates
- [AI System Design](production-ai-engineering-playbook/system_design/README.md): design case studies and capacity planning

**v0.4 · Seven starter modules · 54 Python tests + 6 Java checks passed locally.**

## Start here — Engineering field guides

Practical resources for engineers building distributed systems and AI-powered products.

| Read | Learn |
| :--- | :--- |
| [**Distributed systems: production readiness checklist**](guides/distributed-systems.md) | Idempotency, Kafka delivery, transactional outbox, failure drills and SLOs |
| [**Reliable AI agents: engineering checklist**](guides/reliable-ai-agents.md) | Reference architecture, policy-gated tools, grounding, evaluation and safety testing |

If these resources help, explore the implementations below, star the repository or share a concrete improvement through [GitHub Issues](https://github.com/shariquefaizi94-beep/shariquefaizi94-beep/issues).

## Engineering impact

| Production scale | Event streaming | Technical leadership | Experience |
| :---: | :---: | :---: | :---: |
| **1M+** requests/day | **2M+** events/day | **9** engineers | **7+** years |

I design and operate distributed systems at **British Telecom**, with a focus on Java, Spring Boot, Kafka and AWS. Previously, I worked at Accenture and Oracle Financial Services. My current focus combines backend reliability with agentic AI, grounded retrieval, evaluation and human-in-the-loop automation.

## Explore my open-source projects

| Project | Engineering focus |
| :--- | :--- |
| [**Backend Engineering Portfolio**](https://github.com/shariquefaizi94-beep/backend-portfolio-projects) | Six original Java 21 / Spring Boot projects covering sagas, transactional outbox, streaming, APIs, Kubernetes and observability. |
| [**AssumptionOS**](https://github.com/shariquefaizi94-beep/assumption-os) | AI-assisted discovery of software assumptions and deterministic verification of invariants. |
| [**ServeWell IT Support Agent**](https://github.com/shariquefaizi94-beep/servewell-it-support-agent) | Offline-capable agentic AI proof of concept with hybrid retrieval, grounded guidance, policy-gated actions and audit trails. |

## What I build

| Distributed systems | Applied AI | Cloud & platform |
| :--- | :--- | :--- |
| Event-driven microservices | LangGraph workflows | AWS & Kubernetes |
| Kafka, idempotency, replay | MCP tool integrations | CI/CD & infrastructure as code |
| BPMN / DMN orchestration | Evaluation & guardrails | Observability & SLOs |
| APIs, caching, data platforms | Human-in-the-loop automation | Security & resilience |

## Technology stack

**Backend & data**

![Java](https://img.shields.io/badge/Java_17%2F21-ED8B00?style=flat-square&logo=openjdk&logoColor=white) ![Spring Boot](https://img.shields.io/badge/Spring_Boot-6DB33F?style=flat-square&logo=springboot&logoColor=white) ![Kafka](https://img.shields.io/badge/Kafka-231F20?style=flat-square&logo=apachekafka) ![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white) ![Redis](https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white) ![Elasticsearch](https://img.shields.io/badge/Elasticsearch-005571?style=flat-square&logo=elasticsearch)

**AI engineering**

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![LangGraph](https://img.shields.io/badge/LangGraph-1C3C3C?style=flat-square) ![MCP](https://img.shields.io/badge/MCP-334155?style=flat-square) ![Bedrock](https://img.shields.io/badge/Amazon_Bedrock-FF9900?style=flat-square) ![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain)

**Cloud & reliability**

![AWS](https://img.shields.io/badge/AWS-232F3E?style=flat-square) ![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=flat-square&logo=kubernetes&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white) ![Terraform](https://img.shields.io/badge/Terraform-844FBA?style=flat-square&logo=terraform&logoColor=white) ![Prometheus](https://img.shields.io/badge/Prometheus-E6522C?style=flat-square&logo=prometheus&logoColor=white) ![Grafana](https://img.shields.io/badge/Grafana-F46800?style=flat-square&logo=grafana&logoColor=white) ![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)

## Let’s connect

I'm interested in senior backend, platform and applied AI engineering opportunities, especially teams building reliable AI-enabled products and large-scale distributed systems.

**AI may propose. Evidence must prove.**
