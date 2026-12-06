# Applied AI Engineer Competency Model

This model defines what "capable" means for this repository and how progress is judged. It is the reference for deciding what to study next and what I can honestly claim.

## How to Use This Model

Every competency moves through the same progression:

| Level | Meaning | Evidence required |
|---|---|---|
| **Not Started** | Not yet studied. | None. |
| **Learning** | Studying the concept; can follow examples. | Notes or practice exercises in the repository. |
| **Can Implement With Guidance** | Can build it with references, examples, or AI assistance. | Working code in the repository. |
| **Can Implement Independently** | Can build, test, and debug it without step-by-step help or AI-generated code. | Code plus tests, written and debugged by me. |
| **Can Explain & Defend** | Can explain how it works, why it was chosen, its alternatives, and its failure modes, under interview questioning. | A written explanation or design note, plus the ability to rebuild it from memory. |

Rules for updating levels:

1. A competency moves past **Not Started** only when repository evidence supports the new level.
2. The **Evidence** column links to the specific files, tests, or notes that justify the level.
3. Levels can go down. If I cannot reproduce something I could before, the level is lowered.
4. AI-assisted work counts toward **Can Implement With Guidance** at most, until I can reproduce it without assistance.

All competencies currently start at **Not Started**. Levels are updated only as evidence is added.

---

## 1. Software Engineering

| Competency | Level | Evidence |
|---|---|---|
| Python | Not Started | |
| Data structures | Not Started | |
| Functions and modules | Not Started | |
| Object-oriented programming (where appropriate) | Not Started | |
| Type hints | Not Started | |
| Error handling | Not Started | |
| File I/O | Not Started | |
| Testing | Not Started | |
| Debugging | Not Started | |
| Dependency management | Not Started | |
| Git | Not Started | |
| Code organization | Not Started | |
| Basic algorithms | Not Started | |

## 2. Data & Databases

| Competency | Level | Evidence |
|---|---|---|
| SQL | Not Started | |
| Relational modeling | Not Started | |
| CRUD | Not Started | |
| Joins | Not Started | |
| Aggregations | Not Started | |
| Indexing fundamentals | Not Started | |
| Transactions | Not Started | |
| Data cleaning | Not Started | |
| Pandas | Not Started | |
| Basic statistics | Not Started | |

## 3. APIs & Backend Engineering

| Competency | Level | Evidence |
|---|---|---|
| HTTP | Not Started | |
| REST | Not Started | |
| JSON | Not Started | |
| Authentication concepts | Not Started | |
| API clients | Not Started | |
| FastAPI | Not Started | |
| Pydantic | Not Started | |
| Request validation | Not Started | |
| Async fundamentals | Not Started | |
| Database integration | Not Started | |

## 4. LLM Engineering

| Competency | Level | Evidence |
|---|---|---|
| LLM APIs | Not Started | |
| Tokens and context windows | Not Started | |
| Prompt/context engineering | Not Started | |
| Structured outputs | Not Started | |
| Schema validation | Not Started | |
| Tool/function calling | Not Started | |
| Model selection | Not Started | |
| Temperature and generation controls | Not Started | |
| Cost estimation | Not Started | |
| Latency considerations | Not Started | |

## 5. Retrieval-Augmented Generation

| Competency | Level | Evidence |
|---|---|---|
| Document ingestion | Not Started | |
| Chunking | Not Started | |
| Embeddings | Not Started | |
| Vector databases | Not Started | |
| Semantic retrieval | Not Started | |
| Metadata filtering | Not Started | |
| Hybrid retrieval | Not Started | |
| Reranking | Not Started | |
| Context construction | Not Started | |
| Grounded generation | Not Started | |
| Citations | Not Started | |

## 6. Evaluation

Evaluation is a core engineering competency, not an optional final step. Any AI component without an evaluation method cannot be judged reliable, and cannot be changed safely.

| Competency | Level | Evidence |
|---|---|---|
| Test-set construction | Not Started | |
| Golden datasets | Not Started | |
| Recall@K | Not Started | |
| Precision@K | Not Started | |
| MRR (where appropriate) | Not Started | |
| Groundedness | Not Started | |
| Faithfulness | Not Started | |
| Answer correctness | Not Started | |
| Tool-use accuracy | Not Started | |
| Regression testing | Not Started | |
| Error analysis | Not Started | |
| Human evaluation | Not Started | |
| LLM-as-judge limitations | Not Started | |

## 7. Reliability & Guardrails

| Competency | Level | Evidence |
|---|---|---|
| Input validation | Not Started | |
| Output validation | Not Started | |
| Retry logic | Not Started | |
| Timeouts | Not Started | |
| Fallbacks | Not Started | |
| Confidence thresholds | Not Started | |
| Human-in-the-loop | Not Started | |
| Safe tool execution | Not Started | |
| SQL/tool restrictions | Not Started | |
| Hallucination mitigation | Not Started | |
| Failure recovery | Not Started | |

## 8. Agents

| Competency | Level | Evidence |
|---|---|---|
| Tool calling | Not Started | |
| State | Not Started | |
| Planning | Not Started | |
| Multi-step workflows | Not Started | |
| Agent loops | Not Started | |
| Human approval | Not Started | |
| Memory concepts | Not Started | |
| Failure modes | Not Started | |
| When not to use an agent | Not Started | |

## 9. Production AI Systems

| Competency | Level | Evidence |
|---|---|---|
| Docker | Not Started | |
| Environment configuration | Not Started | |
| Secrets management | Not Started | |
| Cloud deployment | Not Started | |
| Logging | Not Started | |
| Metrics | Not Started | |
| Tracing | Not Started | |
| Observability | Not Started | |
| Caching | Not Started | |
| Rate limits | Not Started | |
| Cost monitoring | Not Started | |
| Security | Not Started | |
| Privacy | Not Started | |
| Scalability | Not Started | |

## 10. System Design & Engineering Judgment

These are reasoning competencies. Evidence is a written design note or decision record that applies the tradeoff to a real system in this repository, not a generic essay.

| Ability to reason about | Level | Evidence |
|---|---|---|
| Accuracy vs latency | Not Started | |
| Accuracy vs cost | Not Started | |
| RAG vs fine-tuning | Not Started | |
| Rules vs LLMs | Not Started | |
| Synchronous vs asynchronous workflows | Not Started | |
| Model size/quality tradeoffs | Not Started | |
| Managed services vs self-hosting | Not Started | |
| Human review thresholds | Not Started | |
| Failure recovery | Not Started | |
| Security boundaries | Not Started | |
