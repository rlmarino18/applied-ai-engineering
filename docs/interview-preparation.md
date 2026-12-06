# Interview Preparation

Preparation for Applied AI Engineer interviews, organized by interview type. Each item is ready only when I can do it without AI assistance and explain my reasoning out loud.

Status values: **Not Started → Practicing → Ready**. Mark an item Ready only after doing it unassisted at least twice, with the attempt recorded in [development-time-log.md](../development-time-log.md).

---

## 1. Coding

| Area | What "ready" means | Status |
|---|---|---|
| Python fundamentals | Write idiomatic Python from a blank file: control flow, functions, comprehensions, exceptions, classes where they help, standard library. | Not Started |
| Data structures | Choose between list, dict, set, tuple, deque, and heap, and state the time complexity of common operations. | Not Started |
| Algorithms (junior SWE level) | Two pointers, sliding window, hashing, sorting, binary search, BFS/DFS, basic recursion; state complexity. | Not Started |
| SQL | Joins, GROUP BY/HAVING, subqueries, window functions basics, NULL handling; write queries by hand. | Not Started |
| Debugging | Read a traceback, form a hypothesis, isolate the failure with a test or debugger, fix, and explain the root cause. | Not Started |
| Testing | Write `pytest` tests for normal cases, edge cases, and failures; explain unit vs integration tests and what to mock. | Not Started |
| Coding without AI assistance | Complete timed problems with AI tools off. | Not Started |

Practice rule: coding interview practice is always done with AI assistance off. AI can review an attempt afterward, never during.

---

## 2. Applied AI

Be able to both **explain** (whiteboard, no code) and **implement** (from scratch, in plain Python plus the provider SDK) each item.

| Topic | Explain | Implement |
|---|---|---|
| LLM API workflow: request, response, tokens, errors, retries | Not Started | Not Started |
| Structured outputs and schema validation | Not Started | Not Started |
| Tool calling: definitions, model requests, execution, result loop | Not Started | Not Started |
| RAG pipeline end to end | Not Started | Not Started |
| Embeddings: what they are, similarity measures, limits | Not Started | Not Started |
| Retrieval: semantic, keyword, hybrid, metadata filters | Not Started | Not Started |
| Reranking: why, how, cost/latency impact | Not Started | Not Started |
| Evals: datasets, retrieval metrics, generation metrics, regression | Not Started | Not Started |
| Guardrails: input/output validation, restrictions, fallbacks | Not Started | Not Started |
| Agentic workflows: loop, state, stop conditions, approval | Not Started | Not Started |

---

## 3. AI System Design

For each question, practice a structured answer: clarify requirements, sketch the architecture, walk the request path, then cover evaluation, failure modes, latency, cost, security, and privacy.

| Practice question | Status |
|---|---|
| Design a document Q&A system. | Not Started |
| Design a customer-support AI assistant. | Not Started |
| Design an AI agent that interacts with internal tools. | Not Started |
| Explain what happens between a user asking a question about a 200-page PDF and receiving the answer. | Not Started |
| When should RAG be used instead of fine-tuning? | Not Started |
| How would you reduce hallucinations? | Not Started |
| How would you evaluate the system? | Not Started |
| How would you reduce latency? | Not Started |
| How would you control cost? | Not Started |
| What happens when the model or downstream tool fails? | Not Started |

Answers should reference systems I have actually built in this repository wherever possible. A design answer backed by a real implementation and real measurements is far stronger than a theoretical one.

---

## 4. Project Defense

Every featured project must be defensible on each point below. This checklist is copied into each project's README when the project is created, and filled in only with real information.

- [ ] **Problem:** What problem does it solve, and for whom?
- [ ] **Architecture:** What are the components, and how does a request flow through them?
- [ ] **Why AI was or was not appropriate:** What would a deterministic solution have achieved?
- [ ] **Alternatives considered:** What else was considered, and why was it rejected?
- [ ] **Data:** Where does the data come from, how is it prepared, and what are its limits?
- [ ] **Implementation:** What are the key modules, and what does each do?
- [ ] **Tests:** What is tested, and what is deliberately not?
- [ ] **Evals:** How is quality measured, on what dataset, with what results?
- [ ] **Failure modes:** How does it fail, and how do I know?
- [ ] **Guardrails:** What prevents unsafe or wrong outputs from reaching users or tools?
- [ ] **Cost:** What does a request cost, and how was it measured?
- [ ] **Latency:** How long does a request take, and where is the time spent?
- [ ] **Deployment:** Where and how does it run?
- [ ] **Tradeoffs:** What was given up, and why?
- [ ] **What I would improve next:** With more time, what would change first?
