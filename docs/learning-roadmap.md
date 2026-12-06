# Learning Roadmap

This roadmap is capability-based, not course-based. Graduate coursework supports it, but progress is measured by what I can build, test, debug, and explain, not by time spent or courses completed.

## The Learning Loop

Every topic in every phase goes through the same loop:

| Step | What it means in practice |
|---|---|
| **Learn** | Read documentation or source material for the underlying mechanism. |
| **Recall** | Close the material and write down or explain what I learned, from memory. |
| **Practice** | Small, focused exercises that isolate one concept. |
| **Build** | Combine concepts into something that solves a real problem. |
| **Test** | Write tests that prove the important behavior and edge cases. |
| **Debug** | Find and fix real failures; record what broke and why. |
| **Explain** | Write a short explanation of the design and its tradeoffs, as if to an interviewer. |
| **Apply** | Use the capability in a later, larger system. |

The Recall and Explain steps are where independence is built. Skipping them, especially when AI wrote the code, produces code I cannot defend.

## Exit Gates

Each phase ends with an exit gate: demonstrated capabilities that must be true, with evidence in the repository, before the phase is considered done. Phases can overlap. Later phases can start early, but a phase is not "done" until its gate is met.

---

## Phase 1: Software Engineering Foundations

**Scope:** Python, SQL, Git, HTTP/APIs, JSON, testing, debugging.

**Directory:** `00-software-engineering-foundations/`

**Exit gate:**

- [ ] Write a small, multi-module Python program from a blank file without AI-generated code, using type hints, functions with clear responsibilities, and explicit error handling.
- [ ] Read and write files (text, CSV, JSON) and handle malformed input deliberately.
- [ ] Write unit tests with `pytest`, including edge cases and expected failures, and run them from the command line.
- [ ] Debug a failing program using tracebacks, a debugger, and targeted tests rather than guesswork.
- [ ] Write SQL queries with joins, aggregations, and filtering against a real relational database, and explain the query plan at a basic level.
- [ ] Call a public REST API from Python, parse the JSON, and handle HTTP errors, timeouts, and unexpected response shapes.
- [ ] Use Git professionally: branches, meaningful commits, pull requests, resolving a merge conflict.
- [ ] Solve common junior-level coding problems (lists, dicts, sets, strings, sorting, searching) without assistance.

## Phase 2: Backend Foundations

**Scope:** FastAPI, Pydantic, relational database integration, application architecture.

**Directory:** `06-ai-systems/fastapi/`, `06-ai-systems/databases/`

**Exit gate:**

- [ ] Build a FastAPI service with several endpoints, Pydantic request/response models, and correct status codes.
- [ ] Persist data in a relational database with a defined schema; implement CRUD and explain transaction behavior.
- [ ] Separate layers (routing, business logic, data access) so that business logic is testable without HTTP or a database.
- [ ] Write unit tests for logic and integration tests for endpoints.
- [ ] Load configuration and secrets from environment variables; no secrets in the repository.
- [ ] Explain synchronous vs asynchronous request handling and when async helps.

## Phase 3: LLM Engineering

**Scope:** LLM APIs, structured outputs, tool calling, context engineering, model/cost/latency tradeoffs.

**Directory:** `02-llm-engineering/`

**Exit gate:**

- [ ] Call an LLM API directly over its SDK or HTTP API, without an orchestration framework, and handle errors, timeouts, and rate limits.
- [ ] Produce structured outputs and validate them against a schema; handle invalid outputs explicitly.
- [ ] Implement tool calling by hand: define tools, execute the model's tool requests, return results, and loop until done.
- [ ] Explain tokens, context windows, and how prompt and context construction affect results.
- [ ] Estimate the cost and measure the latency of a real workload, and choose a model with a stated reason.
- [ ] Hide the provider behind a small interface so the core logic can be tested without network calls.

## Phase 4: RAG

**Scope:** Chunking, embeddings, vector stores, retrieval, reranking, grounded generation.

**Directory:** `03-rag/`

**Exit gate:**

- [ ] Build an ingestion pipeline that loads documents, chunks them, and stores embeddings with metadata.
- [ ] Implement semantic retrieval first with a brute-force similarity search in plain Python or NumPy, then with a vector database, and explain what the database adds.
- [ ] Add metadata filtering and hybrid (keyword + semantic) retrieval; explain when each helps.
- [ ] Add reranking and measure whether it improves retrieval on my own test set.
- [ ] Generate answers grounded in retrieved context, with citations back to source chunks.
- [ ] Explain the full path from a user question to a cited answer, including where it can fail.

## Phase 5: Evals & Reliability

**Scope:** Evaluation datasets, retrieval metrics, generation evaluation, retries, fallbacks, validation, guardrails.

**Directory:** `05-evals-and-reliability/`, `03-rag/evaluation/`

**Exit gate:**

- [ ] Build a golden dataset by hand for a real system, and explain how it was constructed and what it misses.
- [ ] Implement Recall@K, Precision@K, and MRR from scratch, and report real numbers for a real retriever.
- [ ] Evaluate generation for correctness and groundedness; use an LLM judge only alongside human-checked samples, and document its disagreement rate.
- [ ] Run evaluations as regression tests so that a prompt or model change cannot silently lower quality.
- [ ] Implement retries with backoff, timeouts, fallbacks, and output validation; test each failure path deliberately.
- [ ] Perform and write up an error analysis: categories of failure, frequency, and what to fix first.

## Phase 6: Agents

**Scope:** Tool-using systems, state, workflows, human approval, agent evaluation.

**Directory:** `04-agents/`

**Exit gate:**

- [ ] Build an agent loop in plain Python: model call, tool execution, state update, stop condition.
- [ ] Restrict tools to safe operations (allow-lists, read-only SQL, parameter validation) and require human approval for consequential actions.
- [ ] Handle failure modes: tool errors, loops, invalid tool arguments, runaway cost.
- [ ] Evaluate the agent on task success and tool-use accuracy with a fixed test set.
- [ ] Explain, for a given problem, why an agent is or is not the right design compared with a fixed workflow.

## Phase 7: Production AI Systems

**Scope:** Docker, deployment, logging, observability, security, scaling, cost monitoring.

**Directory:** `06-ai-systems/`

**Exit gate:**

- [ ] Containerize a service with Docker and run it identically on a laptop and in the cloud.
- [ ] Deploy a service to a cloud platform, with configuration and secrets managed outside the code.
- [ ] Add structured logging, basic metrics (latency, error rate, token usage, cost), and request tracing.
- [ ] Add caching and rate limiting where they are justified, and measure their effect.
- [ ] Identify the system's security boundaries and privacy risks (prompt injection, data leakage, tool misuse) and the controls in place.
- [ ] Explain how the system would scale and what would break first.

## Phase 8: Applied AI Engineering Interview Readiness

**Scope:** Coding, debugging, RAG explanations, AI system design, architecture tradeoffs, project defense.

**Reference:** [interview-preparation.md](interview-preparation.md)

**Exit gate:**

- [ ] Solve junior-level coding and SQL problems under time pressure without AI assistance.
- [ ] Debug unfamiliar code live and explain the reasoning.
- [ ] Whiteboard a RAG pipeline and an agentic workflow end to end, including evaluation and failure handling.
- [ ] Answer AI system design questions with explicit tradeoffs on accuracy, latency, cost, reliability, privacy, and security.
- [ ] Defend each featured project using the project-defense checklist.

---

## Featured Project Direction

These are **future target archetypes**, not current work. None of them is started. Each will be built only when the phases it depends on are underway, and documented only with real results.

### 1. Production RAG & Evaluation System

Depends on Phases 1 to 5 and 7.

Should eventually demonstrate: document ingestion, chunking, embeddings, a vector database, retrieval, reranking, LLM generation, citations, an evaluation dataset, Recall@K, groundedness/faithfulness evaluation, latency and cost measurement, error analysis, an API, tests, Docker, and deployment.

### 2. Agentic Operations Assistant

Depends on Phases 1 to 3, 5, 6, and 7.

Should eventually demonstrate: tool calling, structured outputs, state, API/SQL tools, validation, retry logic, safe execution, human approval, evaluation, and observability.

### 3. Hybrid AI Support Triage System

May evolve from my existing deterministic Ticket Triage exercise, once that work is migrated into `00-software-engineering-foundations/python/`.

Target progression:

> Rules → Hybrid Rules + LLM → Confidence/Evaluation → API → Deployment

The key engineering decision this project must keep visible: **use deterministic software when deterministic software is sufficient; introduce AI where ambiguity or scale creates a real reason for it.** The rules-only version is the baseline every later version is measured against.
