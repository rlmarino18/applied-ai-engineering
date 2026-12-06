# Applied AI Engineering Portfolio

A hands-on engineering portfolio focused on building reliable AI-enabled software systems through strong foundations in Python, data, APIs, evaluation, and production engineering.

## Purpose

This repository documents my development into an Applied AI Engineer. The guiding principle is **software engineer first, AI engineer second**: AI components are only as reliable as the software, data, tests, and evaluations around them.

The repository grows as I actually learn and build. Empty directories are capability areas I have not started yet. Nothing here is presented as complete unless the code, tests, and evidence are in the repository.

## Current Focus

**Phase 1: Software Engineering Foundations.** Python, SQL, Git, HTTP/APIs, JSON, testing, and debugging.

See [docs/learning-roadmap.md](docs/learning-roadmap.md) for the full progression and the exit gate for each phase.

## Technical Development Areas

The work follows this progression:

> Software Engineering Foundations → Data & ML → LLM Engineering → RAG → Evals & Reliability → Agents → Production AI Systems

| Area | Directory | Covers |
|---|---|---|
| Software engineering foundations | `00-software-engineering-foundations/` | Python, SQL, Git/GitHub, HTTP/REST/JSON, testing |
| Data & ML foundations | `01-data-and-ml-foundations/` | Data cleaning, pandas, statistics, core ML concepts |
| LLM engineering | `02-llm-engineering/` | LLM APIs, structured outputs, tool calling, prompt/context engineering |
| Retrieval-augmented generation | `03-rag/` | Embeddings, retrieval, reranking, retrieval evaluation |
| Agents | `04-agents/` | Tool-using workflows, state, human approval, agent evaluation |
| Evals & reliability | `05-evals-and-reliability/` | Evaluation harnesses, regression testing, retries, fallbacks, guardrails |
| Production AI systems | `06-ai-systems/` | FastAPI, databases, Docker, deployment, observability, security |
| Featured projects | `07-featured-projects/` | End-to-end systems built from the capabilities above |

Directory numbers group the material; they are not the study order. Evals & reliability are studied before agents, because an agent cannot be judged without an evaluation method.

The skills each area should build, and how progress is judged, are defined in [docs/applied-ai-engineer-competency-model.md](docs/applied-ai-engineer-competency-model.md).

## Featured Projects

Production-grade projects will be added as capabilities are developed and validated. Each will include its architecture, tests, evaluation results, known failure modes, and tradeoffs.

## Engineering Principles

- Understand the underlying mechanism before adopting a framework or abstraction.
- Use deterministic software when it is sufficient. Introduce AI only where ambiguity or scale gives a real reason for it.
- Testing, debugging, evaluation, and reliability are first-class engineering work, not final steps.
- Report only real results. No fabricated metrics, evaluations, or deployment claims.
- Keep dependencies minimal and justify each one.
- Keep code small and clear enough to explain and defend every important piece in an interview.

Python standards for this repository: Python 3.11+, type hints, small focused functions, cohesive modules, explicit handling of expected errors, logging instead of scattered prints in production-style code, secrets only through environment variables, and tests for important behavior.

## Learning Method

Each capability is developed through the same loop:

> Learn → Recall → Practice → Build → Test → Debug → Explain → Apply

Focused work sessions are recorded in [development-time-log.md](development-time-log.md). Interview readiness is tracked in [docs/interview-preparation.md](docs/interview-preparation.md).

## Repository Structure

```
.
├── 00-software-engineering-foundations/
│   ├── python/
│   ├── sql/
│   ├── git-github/
│   ├── apis-http-json/
│   └── testing/
├── 01-data-and-ml-foundations/
├── 02-llm-engineering/
│   ├── llm-apis/
│   ├── structured-outputs/
│   ├── tool-calling/
│   └── prompt-context-engineering/
├── 03-rag/
│   ├── embeddings/
│   ├── retrieval/
│   ├── reranking/
│   └── evaluation/
├── 04-agents/
├── 05-evals-and-reliability/
├── 06-ai-systems/
│   ├── fastapi/
│   ├── databases/
│   ├── docker/
│   ├── deployment/
│   ├── observability/
│   └── security/
├── 07-featured-projects/
├── docs/
│   ├── learning-roadmap.md
│   ├── applied-ai-engineer-competency-model.md
│   └── interview-preparation.md
├── README.md
├── development-time-log.md
├── .gitignore
└── requirements.txt
```
