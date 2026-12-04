# Applied AI Engineering — Master Roadmap

**Version:** 1.0.0  
**Last updated:** 2026-12-04  
**Target deadline:** January 1, 2027 (flexible; suggested buffer January 2–10)  
**Daily commitment:** 5–6 hours  
**Project:** OpsPilot — AI-powered incident investigation and resolution assistant  
**Target roles:** Applied AI Engineer, AI Backend SWE, Forward Deployed Engineer  
**Curriculum status:** All eight phases LOCKED; execution not started.

## 1. Curriculum principles

- Use [CampusX AI Engineering Roadmap 2026](https://ai-engineer-roadmap-2026.vercel.app/#map) as the reference curriculum, OpsPilot as the implementation vehicle, and hiring-market research as a prioritization mechanism.
- Prioritize agent harnesses, context engineering, agent orchestration, evaluations, AI security, observability, advanced RAG, production backend engineering and AI system design. Market research is indicative, not a comprehensive hiring census.
- Existing knowledge: Transformer architecture, causal self-attention, KV caching, Python/backend experience and conventional production RAG. Revise selectively; do not automatically mark other concepts complete.
- Learn through first principles, experiments and implementation. Use Codex for scaffolding and repetitive work; understand and defend critical implementation paths personally.
- Start with direct provider SDKs and simple workflows; introduce frameworks when their abstractions are understood.
- Maintain one evolving, runnable project rather than multiple disconnected tutorials.
- Introduce evaluation, security and telemetry early; deepen them in dedicated phases.
- Use selected YouTube chapters, official documentation and engineering blogs. Avoid excessive passive video consumption.
- Finish each phase with tested implementation, documented results and interview revision.

### Continuous AI system design track (approved)

For each major feature: requirements and constraints → HLD/LLD and alternatives → implementation → evaluation and failure tests → observability and optimization → interview revision.

Cover component boundaries, data flow, contracts, scalability, capacity, SLOs, security, persistence, failure recovery, and tradeoffs at the appropriate phase. The final phase includes dedicated end-to-end system design practice. Do not treat system design as a separate prerequisite course.

### Continuous containerization, deployment and production engineering (approved amendment, all phases)

Every phase must end with a runnable, tested, versioned containerized release. Integrate deployment and operational verification throughout, not only Phase 8. Preserve direct SDK first, custom harness first and existing phase scope. Proposed AWS-first implementation sequence (specific service selection and costs to be confirmed during design):

| Phase | Deployment learning and release milestone |
|---|---|
| 1 / V0 | Dockerfile, pinned dependencies, non-root user, environment config, local smoke tests; direct SDK first, add Bedrock model adapter via IAM and Converse where supported; ECR and initial low-cost dev deployment. |
| 2 / V1 | Compose API, PostgreSQL/pgvector and ingestion worker; volumes, migrations, networking, health checks; learn RDS/pgvector and S3, deploy retrieval service on selected AWS target. |
| 3 / V2 | Containerized LangGraph agent and MCP server; ECR, AgentCore Runtime deployment experiment, session lifecycle, streaming, IAM and approval persistence. Keep existing agent code; distinguish model inference from hosting. |
| 4 / V3 | Separate API and worker containers, RabbitMQ, durable state and sandbox; ECS/Fargate or EC2 for custom runtime, compare AgentCore managed runtime/harness; Amazon MQ and worker scaling as appropriate. |
| 5 / V4.1 | Containerized evaluation runner, CI/CD regression gates, GitHub Actions, versioned evaluation artifacts and staging smoke tests. |
| 6 / V4.2 | Secrets Manager, IAM least privilege, VPC/network policies, image scanning, adversarial security gates. |
| 7 / V5 | CloudWatch/OpenTelemetry/Langfuse, Redis/ElastiCache where justified, load tests, scaling, budgets and alerting. |
| 8 / V6 | Consolidated cloud architecture, IaC (one tool), rollout/rollback, backup/recovery, production readiness review and end-to-end deployment. |

Release checklist (applies to every phase):
- [ ] Design deployment topology and failure modes.
- [ ] Build reproducible Docker image(s), pin dependencies, exclude secrets; use least privilege and appropriate health checks.
- [ ] Run tests, evaluations and applicable security gates.
- [ ] Tag Git commit and image with immutable version; record digest, config and migration compatibility; publish to registry when configured.
- [ ] Deploy to development/staging (AWS when account/access/budget permit), run smoke tests and inspect logs; record rollback or redeployment procedure.
- [ ] Document changes, architecture, measured results and operational/cost implications; clean up paid resources when not needed.

AWS Bedrock is model access; AgentCore Runtime hosts custom agents; AgentCore harness provides managed orchestration. ECR stores images; ECS/Fargate or EC2 can host application services and queue workers. Avoid replacing custom learning components merely to adopt managed services. Use local Docker Compose as repeatable fallback. Cloud releases are conditional on credentials, region/model access and agreed budget; no claim of deployment until verified. Do not deploy real remediation tools or expose secrets. Choose one main hosting path; AgentCore is a targeted comparative deployment, not a requirement to rebuild everything twice. Learn IAM, VPC, TLS, logs, health checks, migrations, GitHub Actions and rollback incrementally. Use staging or disposable dev infrastructure rather than keeping every milestone live. 150-hour core target plus 20-hour planning buffer; see final execution planning.

References: https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/harness-vs-runtime.html ; https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-mcp.html ; https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-security-best-practices.html

### Change control and tracking

This document is the canonical approved curriculum. Append newly approved phases; keep earlier approved details intact. Explicitly record any approved amendments in the change log. Keep approval status separate from execution progress. Do not mark a concept complete without evidence or learner confirmation.

Execution statuses: PENDING, THEORY DONE, IMPLEMENTED, VERIFIED, REVISION, DONE. Markdown checkboxes represent completion, not curriculum approval. A phase is DONE when its exit criteria are met.

## 2. Phase approval tracker

| Phase | Scope | Approval | Execution |
|---|---|---|---|
| 1 | LLM fundamentals and application engineering | LOCKED | NOT STARTED |
| 2 | Backend foundations and advanced RAG | LOCKED | NOT STARTED |
| 3 | Agents, MCP, A2A and orchestration | LOCKED | NOT STARTED |
| 4 | Context engineering and agent harnesses | LOCKED | NOT STARTED |
| 5 | AI evaluations | LOCKED | NOT STARTED |
| 6 | AI security | LOCKED | NOT STARTED |
| 7 | Observability, caching and production optimization | LOCKED | NOT STARTED |
| 8 | System design, deployment, frontier concepts and interviews | LOCKED | NOT STARTED |

All eight discussion groups are approved. Core curriculum: 150 hours; recommended planning budget: 170 hours including deployment, debugging and revision. See final execution planning section.

## 3. OpsPilot project evolution (approved)

- V0: Typed incident classifier and tool-assisted triage service.
- V1: Incident knowledge assistant with retrieval and citations.
- V2: Tool-using investigation agent.
- V3: Context-managed, bounded and durable agent harness.
- V4.1: Evaluation platform.
- V4.2: Security-hardened system.
- V5: Production-oriented platform with observability, optimization and deployment.
- V6: Consolidated production capstone.

Target architecture: FastAPI, PostgreSQL, pgvector, direct LLM SDK, LangGraph, MCP, selective Redis, pytest, OpenTelemetry/Langfuse, Docker, CI/CD and one cloud provider. Technologies for all approved phases are retained as agreed; final hosting topology is selected during implementation. Start with simulated infrastructure data; no real production remediation actions.

---

## Phase 1 — LLM Fundamentals & Application Engineering

**Approval:** LOCKED (2026-12-03)  
**Execution:** NOT STARTED  
**Duration:** 3 days / 16.5 hours  
**CampusX alignment:** [L1](https://ai-engineer-roadmap-2026.vercel.app/level/1/), [L2](https://ai-engineer-roadmap-2026.vercel.app/level/2/), [L3](https://ai-engineer-roadmap-2026.vercel.app/level/3/)  
**Project milestone:** OpsPilot V0 — Intelligent Incident Triage Service.

### 1.1 LLM architecture and training revision (45 min)

- [x] Transformer architecture and causal self-attention — previously covered
- [x] Queries, keys, values and attention — previously covered
- [ ] Next-token prediction and autoregressive generation
- [ ] Dense models vs Mixture-of-Experts (MoE)
- [ ] Total parameters vs active parameters
- [ ] Pretraining and self-supervised learning
- [ ] Base models vs instruction-tuned models
- [ ] SFT, RLHF, RLAIF and DPO — conceptual overview
- [ ] Reasoning models and test-time compute

No Transformer training or repeated attention derivations; focus on application behavior.

### 1.2 Tokenization, inference and generation (2 hrs)

- [ ] Token IDs, vocabulary and BPE tokenization
- [ ] Tokenization of text, code, numbers and multilingual inputs
- [ ] Logits and softmax
- [ ] Greedy decoding, temperature, top-k and top-p
- [ ] Prefill vs autoregressive decoding
- [ ] KV cache — computation vs memory tradeoff (previously studied; revision)
- [ ] Context window and maximum output tokens
- [ ] TTFT, time per output token, throughput and total latency
- [ ] Reasoning tokens and inference budgets
- [ ] Input/output token pricing and cached input tokens

Experiments: compare tokenization, short vs long generation latency, and implement a small Python sampling algorithm. Inference flow: prompt → tokenization → prefill → KV cache → iterative decoding/sampling → termination.

### 1.3 LLM APIs and model selection (1.5 hrs)

- [ ] OpenAI Responses API and Chat Completions API differences
- [ ] Developer/system, user and assistant messages
- [ ] Stateless requests vs provider-managed conversation state
- [ ] Request and response lifecycle
- [ ] Sync vs async model APIs
- [ ] Model capability and cost tradeoffs
- [ ] Open-weight vs proprietary models
- [ ] General-purpose vs reasoning models
- [ ] Context limits, truncation and incomplete responses

Use direct OpenAI Python SDK and Responses API first; no LangChain or LangGraph implementation yet. Verify current API details at implementation time.

### 1.4 Prompt engineering (1.5 hrs)

- [ ] Prompt anatomy: instructions, context, constraints, examples and output
- [ ] Zero-shot and few-shot prompting
- [ ] Instruction hierarchy and separating instructions from data
- [ ] Task decomposition
- [ ] Prompting reasoning vs non-reasoning models
- [ ] Handling ambiguity and missing information
- [ ] Prompt versioning
- [ ] Prompt injection fundamentals
- [ ] Comparing prompt variants through evaluations

Compare V1 zero-shot, V2 explicit classification rules and constraints, and V3 few-shot examples covering ambiguous incidents on the same dataset. Treat prompting as empirical optimization.

### 1.5 Structured outputs (1.5 hrs)

- [ ] Unstructured text vs structured outputs
- [ ] JSON mode vs schema-constrained generation
- [ ] JSON Schema and Pydantic integration
- [ ] Enums, nested objects and optional fields
- [ ] Constrained decoding intuition
- [ ] Schema validity vs semantic correctness
- [ ] Refusals, incomplete responses and validation failures
- [ ] Generate → validate → accept, retry or reject

Initial contract:

```python
class IncidentClassification(BaseModel):
    title: str
    affected_service: str | None
    severity: Severity
    category: IncidentCategory
    symptoms: list[str]
    missing_information: list[str]
    recommended_next_steps: list[str]
```

Use enums, schema constraints and application-level validation. Valid JSON is not a guarantee of correct content.

### 1.6 Function calling and tool engineering (2.5 hrs)

- [ ] Why LLMs need external tools
- [ ] Tool definitions and parameter schemas
- [ ] Tool selection and argument generation
- [ ] Tool-call IDs and result correlation
- [ ] Application-side tool execution
- [ ] Returning tool results to the model
- [ ] Sequential and parallel tool calls
- [ ] Tool registry and dispatch
- [ ] Argument validation and authorization
- [ ] Tool failures and error contracts
- [ ] Tool descriptions and selection accuracy
- [ ] Structured outputs vs function calling

Flow: application sends prompt and schemas → model requests tool calls → application validates and authorizes → executes tools → returns results with call IDs → model generates final response.

Implement three simulated read-only tools:

```python
get_service_status(service_name: str)
get_recent_errors(service_name: str)
get_latest_deployment(service_name: str)
```

Expose through MCP in a later phase. The application executes custom tools, not the model.

### 1.7 LLM orchestration and reliability (3 hrs)

- [ ] Sequential LLM workflows
- [ ] Conditional routing and branching
- [ ] Fan-out and fan-in workflows
- [ ] Workflow vs autonomous agent
- [ ] Async LLM API calls
- [ ] asyncio.gather and bounded concurrency
- [ ] Batch processing vs concurrent requests
- [ ] RPM and TPM rate limits
- [ ] Timeouts and cancellation
- [ ] Exponential backoff and jitter
- [ ] Retryable vs non-retryable errors
- [ ] Model fallbacks
- [ ] Streaming and server-sent events
- [ ] Handling interrupted and incomplete streams
- [ ] Raw SDK vs orchestration framework tradeoffs

Build a reusable LLM gateway with centralized retry, timeout, usage and error handling. Introduce LangChain abstractions conceptually; defer substantial framework implementation.

### 1.8 Model evaluation, usage and observability fundamentals (3.25 hrs)

- [ ] LLM capabilities and common failure modes
- [ ] Hallucination and nondeterminism
- [ ] Context dilution and lost-in-the-middle effects
- [ ] Model benchmarks: MMLU, GPQA, coding benchmarks
- [ ] Benchmark limitations and data contamination
- [ ] Application-specific model selection
- [ ] Model and prompt version tracking
- [ ] Golden datasets and baseline evaluations
- [ ] Classification accuracy and per-class metrics
- [ ] Repeated trials and output consistency
- [ ] Input/output/cached token tracking
- [ ] Request latency and estimated cost
- [ ] Structured logs and correlation IDs
- [ ] Basic regression testing

### Phase 1 project specification

Build a reusable, typed LLM gateway and AI-powered incident triage service. Accept an unstructured incident description via CLI or minimal API; validate input; classify the incident; gather simulated service information using controlled tools; produce an evidence-based structured triage report. Record usage, latency, estimated costs and evaluation results. Do not execute remediation actions.

Example input: The payment service started returning HTTP 500 errors after the latest deployment. API latency has increased, and approximately 30% of payment requests are failing.

Illustrative output: Payment service degradation, category deployment-related, SEV-1 as an example severity subject to defined classification policy; observed evidence includes failure rate, latency and recent deployment. Potential regression is a hypothesis, not established causality. Recommend inspecting exceptions, comparing deployment versions and verifying database connectivity.

Architecture:

```mermaid
flowchart TD
    A[Incident description: CLI or minimal API] --> B[Pydantic input validation]
    B --> C[LLM gateway: SDK, retries, timeouts, usage]
    C --> D[Structured incident classification]
    D --> E[Controlled tool dispatch]
    E --> F[Service status]
    E --> G[Recent errors]
    E --> H[Latest deployment]
    F --> I[Structured triage report]
    G --> I
    H --> I
```

Evaluation and telemetry span every stage. Proposed repository layout (evolve as needed):

```text
opspilot/
├── app/
│   ├── config.py
│   ├── llm/
│   │   ├── gateway.py
│   │   ├── schemas.py
│   │   ├── exceptions.py
│   │   └── usage.py
│   ├── incidents/
│   │   ├── schemas.py
│   │   └── service.py
│   ├── prompts/
│   │   └── classification.py
│   ├── tools/
│   │   ├── registry.py
│   │   └── infrastructure.py
│   └── main.py
├── experiments/
│   ├── tokenization.py
│   ├── sampling.py
│   └── model_comparison.py
├── evals/
│   ├── datasets/
│   │   └── incidents.jsonl
│   └── evaluate.py
├── tests/
├── .env.example
├── .gitignore
├── pyproject.toml
└── README.md
```

### Phase 1 AI system design discussion

- Centralized LLM gateway vs direct provider calls from individual services.
- Python module vs independently deployed gateway service.
- Handling 100 concurrent LLM requests; bounded concurrency and backpressure.
- Token budgets, RPM/TPM limits, provider outages and fallbacks.
- Retry amplification and cost control.
- Per-user latency and cost accounting.
- Model switching without changing application logic.
- Typed interfaces, error contracts, tool authorization and separation of model decisions from application execution.
- Document HLD, LLD, alternatives and tradeoffs before implementing major components.

### Phase 1 experiments

| Experiment | Measurement |
|---|---|
| English, Hindi and code tokenization | Token consumption |
| Short vs long output | Generation latency |
| Sampling parameters | Output variance |
| Zero-shot vs few-shot prompting | Classification accuracy |
| Small vs reasoning model | Quality, cost, latency |
| Sequential vs concurrent execution | Throughput and latency |
| Structured vs unstructured output | Schema adherence |
| Simulated API failures | Retry and timeout correctness |
| Malicious incident input | Basic instruction robustness |

Cost formula (excluding special cached-token and other charges): `(input_tokens * input_price_per_million + output_tokens * output_price_per_million) / 1_000_000`. Use actual provider pricing when benchmarking; record assumptions. The earlier illustrative cost calculator used hypothetical prices, not measured tariffs.

### Phase 1 learning resources

Limit passive video consumption to roughly 2–3 hours within the phase; use relevant chapters.

- [Andrej Karpathy — Deep Dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI): selected chapters on tokenization, inference, pretraining, post-training, hallucinations and reasoning.
- [Andrej Karpathy — Let's build the GPT Tokenizer](https://www.youtube.com/watch?v=zduSFxRajkE): optional deeper BPE reference; no full tokenizer implementation required.
- [OpenAI Text Generation](https://developers.openai.com/api/docs/guides/text)
- [Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs)
- [Function Calling](https://developers.openai.com/api/docs/guides/function-calling)
- [Prompt Engineering](https://developers.openai.com/api/docs/guides/prompt-engineering)
- [Developer Quickstart](https://developers.openai.com/api/docs/quickstart)

### Phase 1 daily schedule (approved)

| Day | Activity | Time |
|---|---|---:|
| 1 | Architecture and training revision | 45 min |
| 1 | Tokenization and inference | 2 hrs |
| 1 | LLM APIs and first implementation | 1.5 hrs |
| 1 | Prompt experiments | 45 min |
| 1 | Interview revision | 30 min |
| 2 | Prompt engineering continuation | 45 min |
| 2 | Structured outputs | 1.5 hrs |
| 2 | Function calling and tool engineering | 2.5 hrs |
| 2 | Initial evaluation setup | 45 min |
| 3 | Orchestration and async execution | 1 hr |
| 3 | Retries, timeouts and error handling | 1 hr |
| 3 | Streaming | 1 hr |
| 3 | Evaluations and telemetry | 2 hrs |
| 3 | Interview revision | 30 min |

Day 1 deliverable: working LLM integration and tokenization/inference experiments. Day 2: typed classifier and three callable tools. Day 3: integrated V0 with reliability, evaluations and telemetry. Each day totals 5.5 hours. Module estimates total 16 hours; the approved daily plan totals 16.5 hours. Treat estimates as flexible within the timebox.

### Phase 1 interview question bank

1. What happens internally when you send a prompt to an LLM?
2. What is the difference between prefill and decoding?
3. Why do we cache keys and values but not queries?
4. How do temperature, top-k and top-p differ?
5. Does temperature zero guarantee deterministic output?
6. What is the difference between a dense model and MoE?
7. Why does a larger context window not necessarily improve quality?
8. What causes hallucinations?
9. How do reasoning models differ from general-purpose models?
10. How would you select an LLM for a production application?
11. How does structured output work internally?
12. What is the difference between JSON mode and structured outputs?
13. Explain the complete function-calling lifecycle.
14. What happens if a model generates invalid tool arguments?
15. How do you handle LLM API rate limits?
16. When should you retry an LLM request?
17. What is the difference between an LLM workflow and an agent?
18. How does streaming work, and does it reduce total latency?
19. How do you measure the quality of a prompt?
20. How do you estimate and optimize LLM application costs?

Expand with scenario-based, system design and implementation questions during execution.

### Phase 1 deferred topics

| Topic | Later phase |
|---|---|
| Embedding models and vector similarity | Advanced RAG |
| LangGraph implementation | Agents and orchestration |
| MCP and A2A | Agent interoperability |
| Durable execution and checkpointing | Agent harness |
| Context compaction and long-term memory | Context engineering |
| LLM-as-judge and agent trajectory evaluation | AI evaluations |
| Advanced prompt injection defenses | AI security |
| Semantic caching and Redis | Production optimization |
| OpenTelemetry and distributed tracing | Observability |
| Quantization, vLLM and continuous batching | Model serving |

### Phase 1 exit criteria

- [ ] Explain the LLM inference lifecycle without assistance
- [ ] Implement direct LLM SDK integration
- [ ] Build a reusable typed LLM gateway
- [ ] Generate and validate structured incident outputs
- [ ] Implement the complete tool-calling lifecycle
- [ ] Execute independent read-only tools concurrently
- [ ] Handle rate limits, timeouts and simulated failures
- [ ] Implement response streaming
- [ ] Create at least 20 labeled synthetic incident examples
- [ ] Compare prompt variants on the same evaluation dataset
- [ ] Record token consumption, latency and estimated cost
- [ ] Pass unit tests and complete interview revision

### Phase 1 execution notes

No new implementation or experimental results have been recorded yet. Two architecture checklist items reflect prior study, not new project execution. No other completion claims are made.

---

## Phase 2 — Backend Foundations & Advanced RAG

**Approval:** LOCKED (2026-12-04)  
**Execution:** NOT STARTED  
**Duration:** 5 days / 27 hours  
**CampusX alignment:** [L0](https://ai-engineer-roadmap-2026.vercel.app/level/0/), [L4](https://ai-engineer-roadmap-2026.vercel.app/level/4/)  
**Project milestone:** OpsPilot V1 — Production Incident Knowledge System.

### 2.1 Production backend foundations (5 hrs)

- [ ] FastAPI routing and RESTful API design
- [ ] Pydantic request and response contracts
- [ ] Dependency injection and middleware
- [ ] Application lifespan and resource management
- [ ] Async endpoints vs synchronous endpoints
- [ ] PostgreSQL relational schema design
- [ ] SQLAlchemy AsyncEngine and AsyncSession
- [ ] Connection pooling
- [ ] Database transactions and isolation
- [ ] Database indexes and query plans
- [ ] Alembic migrations
- [ ] JWT authentication and RBAC fundamentals
- [ ] Tenant isolation and authorization
- [ ] Docker Compose and environment configuration
- [ ] pytest unit and integration testing
- [ ] Git workflow and specification-driven development with Codex

Convert V0 into persistent FastAPI/PostgreSQL application. Discuss modular monolith vs microservices, API boundaries, pooling, consistency and tenancy. Conceptual tables: tenants(id,name), users(id,tenant_id,role), documents(id,tenant_id,active_version_id,status), incidents(id,tenant_id,severity,description), document_versions(id,document_id,content_hash), chunks(id,version_id,text,embedding). Add indexes, constraints and ingestion jobs during implementation.

### 2.2 Document ingestion and processing (3 hrs)

- [ ] Offline ingestion vs online retrieval pipelines
- [ ] PDF, Markdown, HTML and DOCX extraction
- [ ] Parsing vs OCR
- [ ] Handling tables, headings and document structure
- [ ] Text cleaning and normalization
- [ ] Metadata extraction and source provenance
- [ ] Document hashing and deduplication
- [ ] Document versioning
- [ ] Incremental ingestion and re-indexing
- [ ] Handling updates and deletions
- [ ] Asynchronous ingestion jobs
- [ ] Batch embedding requests
- [ ] Idempotent ingestion
- [ ] Partial failures and retry handling
- [ ] Atomic publication of indexed document versions

Upload → validate/hash → persist job/version → parse/chunk → batch embed → index → atomically activate completed version. Small persistent PostgreSQL-backed ingestion worker; advanced distributed workers deferred.

### 2.3 Chunking strategies (2 hrs)

- [ ] Why chunking is necessary
- [ ] Character-based vs token-based chunking
- [ ] Fixed-size chunking
- [ ] Sliding window and overlap
- [ ] Recursive text splitting
- [ ] Document structure-aware chunking
- [ ] Semantic chunking
- [ ] Parent-child retrieval
- [ ] Small-to-big retrieval
- [ ] Chunk metadata and source offsets
- [ ] Chunk size vs retrieval precision
- [ ] Overlap vs storage and embedding cost
- [ ] Chunking evaluation

Implement fixed-size, recursive and structure-aware splitting; study semantic and parent-child retrieval, implement one if justified by baseline results.

### 2.4 Embedding models and similarity search (2 hrs)

- [ ] What embeddings represent
- [ ] Embedding models vs generative LLMs
- [ ] Encoder-based embedding architectures
- [ ] Pooling strategies
- [ ] Contrastive learning intuition
- [ ] Query embeddings vs document embeddings
- [ ] Embedding dimensions and storage tradeoffs
- [ ] Dense vs sparse representations
- [ ] Cosine similarity
- [ ] Dot product
- [ ] Euclidean distance
- [ ] Vector normalization
- [ ] Embedding model selection
- [ ] Domain-specific and multilingual embeddings
- [ ] Embedding model versioning and migration
- [ ] Implementing exact top-k semantic search using NumPy

### 2.5 Vector databases and ANN indexing (3 hrs)

- [ ] Vector indexes vs conventional database indexes
- [ ] Exact nearest-neighbor search
- [ ] Approximate nearest-neighbor search (ANN)
- [ ] HNSW graph construction and search
- [ ] HNSW parameters: M, ef_construction, ef_search
- [ ] IVF clustering and partitioning
- [ ] IVFFlat lists and probes
- [ ] Recall vs latency vs memory tradeoffs
- [ ] Vector index build time
- [ ] Metadata-filtered vector search
- [ ] Pre-filtering vs post-filtering
- [ ] Filtered ANN retrieval and iterative scans
- [ ] Vector database selection
- [ ] FAISS vs ChromaDB vs pgvector vs Qdrant
- [ ] Index updates, deletes and maintenance
- [ ] Quantization and vector compression — conceptual
- [ ] Benchmarking exact search against ANN

Use pgvector to combine relational metadata, permission checks and vector search with transactions. Compare with dedicated vector databases; no universal superiority assumed.

### 2.6 Sparse retrieval and hybrid search (2.5 hrs)

- [ ] Lexical vs semantic retrieval
- [ ] Inverted indexes
- [ ] Term frequency and inverse document frequency
- [ ] TF-IDF
- [ ] BM25 scoring and intuition
- [ ] Sparse vector representations
- [ ] PostgreSQL full-text search
- [ ] tsvector, tsquery and GIN indexes
- [ ] Dense retrieval failure on exact identifiers
- [ ] Hybrid retrieval architecture
- [ ] Reciprocal Rank Fusion (RRF)
- [ ] Score normalization and weighted fusion
- [ ] Parallel dense and lexical retrieval
- [ ] Candidate deduplication
- [ ] Evaluating hybrid retrieval against individual retrievers

Implement RRF manually: sum 1/(k + rank) over ranked lists containing document. PostgreSQL built-in ranking is not BM25; run separate BM25 experiment. Example: exact error ECONNREFUSED and port 5432 versus semantically related connection incidents.

### 2.7 Reranking and query transformation (2.5 hrs)

- [ ] Bi-encoder vs cross-encoder architectures
- [ ] Retrieval vs reranking
- [ ] Cross-encoder relevance scoring
- [ ] Retrieve-many, rerank, select-few pattern
- [ ] Reranking latency and cost tradeoffs
- [ ] Query rewriting
- [ ] Query expansion
- [ ] Multi-query retrieval
- [ ] HyDE — hypothetical document embeddings
- [ ] RAG-Fusion
- [ ] Query decomposition
- [ ] Multi-hop retrieval
- [ ] Metadata extraction from user queries
- [ ] When to avoid additional LLM retrieval calls

Implement cross-encoder reranking and query rewriting. Multi-query and HyDE comparative experiments optional (multi-query experiment preferred if time allows).

### 2.8 Grounded generation and production RAG (2 hrs)

- [ ] End-to-end RAG request lifecycle
- [ ] Context assembly and token budgeting
- [ ] Top-k selection
- [ ] Chunk ordering and context duplication
- [ ] Prompt construction with retrieved evidence
- [ ] Claim-level citations
- [ ] Citation validation
- [ ] Groundedness vs factual correctness
- [ ] Abstention on insufficient evidence
- [ ] Handling contradictory documents
- [ ] Document freshness and version selection
- [ ] Permission-aware retrieval
- [ ] Indirect prompt injection from documents
- [ ] RAG failure modes and debugging

Relevant evidence → grounded answer; missed evidence → bounded retry; contradictory evidence → present conflicts; unavailable/inaccessible evidence → abstain or clarify. Do not rely on arbitrary similarity threshold alone. Authorize before content reaches model.

### 2.9 Advanced RAG architectures (2 hrs)

- [ ] Naive RAG vs advanced RAG
- [ ] Modular RAG
- [ ] Corrective RAG (CRAG)
- [ ] Self-RAG
- [ ] Adaptive RAG
- [ ] Iterative RAG
- [ ] Multi-hop RAG
- [ ] Agentic RAG
- [ ] GraphRAG
- [ ] Long-context models vs retrieval
- [ ] RAG vs fine-tuning
- [ ] RAG framework abstractions in LangChain and LlamaIndex
- [ ] Selecting RAG architectures according to failure modes

Implement bounded corrective retrieval; Self-RAG theory only, Adaptive RAG selective, GraphRAG conceptual/optional. Agentic RAG mandatory in Phase 3, reusing Phase 2 retrieval as a tool. Progression: naive → dense + lexical baseline → hybrid RRF → advanced hybrid with rewrite/rerank/citations → corrective hybrid → agentic hybrid → optional graph-enhanced agentic RAG. Separate retrieval failure from agent failure during debugging.

### 2.10 RAG evaluations and benchmarking (3 hrs)

- [ ] Creating a labeled retrieval evaluation dataset
- [ ] Ground-truth relevant documents and evidence chunks
- [ ] Recall@K
- [ ] Precision@K
- [ ] Hit Rate@K
- [ ] Mean Reciprocal Rank (MRR)
- [ ] Normalized Discounted Cumulative Gain (NDCG)
- [ ] Answer correctness
- [ ] Faithfulness and groundedness
- [ ] Answer relevance
- [ ] Context precision and context recall
- [ ] Citation correctness
- [ ] Abstention evaluation
- [ ] Latency and token consumption
- [ ] Baseline vs improved pipeline comparison
- [ ] Failure categorization and error analysis
- [ ] Regression tests and reproducible experiments

Manual retrieval metrics first; Ragas/DeepEval selective later. Compare dense, lexical, hybrid, hybrid + reranking quality and latency on same dataset. No hypothetical benchmark values count as measured results.

### Phase 2 project and architecture

Target: 30–50 synthetic engineering documents (runbooks, postmortems, troubleshooting, failover, deployments, dependencies, monitoring and security policies); at least 50 labeled queries. Larger synthetic corpus for ANN benchmarking. Reuse V0 gateway.

Ingestion path: upload → persistent ingestion worker → batch embeddings → PostgreSQL/pgvector (HNSW and GIN indexes). Query path: authenticated query → rewrite/embed → authorized active-version retrieval → parallel dense and lexical candidates → RRF → cross-encoder → context assembly → LLM gateway → grounded answer and validated citations.

| Method | Endpoint | Purpose |
|---|---|---|
| POST | /v1/documents | Upload and register |
| GET | /v1/ingestion-jobs/{id} | Indexing status |
| GET | /v1/documents | Authorized document list |
| PUT | /v1/documents/{id} | New version |
| DELETE | /v1/documents/{id} | Remove from retrieval |
| POST | /v1/search | Evidence retrieval |
| POST | /v1/knowledge/query | Grounded answer |
| POST | /v1/incidents | Create incident |
| GET | /v1/incidents/{id} | Incident details |

Separate search from generation for evaluation, debugging and agent tool reuse.

### Phase 2 system design and experiments

- Scale ingestion: workers, batching, queues, backpressure.
- Millions of chunks: ANN, replicas, partitioning.
- Document consistency: versions and atomic publication.
- Multi-tenancy: shared vs isolated indexes, authorization.
- Embedding migration: reindex, dual indexes and cutover.
- Database selection: pgvector vs dedicated vector DB.
- Latency: parallel retrieval and reranking budgets.
- Freshness: incremental ingestion and invalidation.
- Availability: failures and graceful degradation.
- Quality: evaluation-driven design.
- Capacity exercise: documents × chunks/document × embedding dimensions × bytes/component; account separately for text, metadata, indexes, pages, replicas and backups. Example 100k documents × 20 chunks × 1536 × 4 bytes = 12.288 GB raw payload. Design enterprise assistant for 10k employees and millions of documents.
- Benchmark chunking strategies, exact vs ANN (HNSW/IVFFlat), dense vs lexical vs hybrid vs reranked, query rewriting, citations and abstention; test cross-tenant leakage, update consistency and ingestion failures.

### Phase 2 resources

Selected video chapters (2–3 hours included in schedule):
- [CampusX — How to Test RAG Retrievers](https://www.youtube.com/watch?v=9Dkz3ckRj8c)
- [CampusX — Corrective RAG](https://www.youtube.com/watch?v=41XDn81nR5c)
- [pgvector](https://github.com/pgvector/pgvector)
- [PostgreSQL full-text search](https://www.postgresql.org/docs/current/textsearch.html)
- [Microsoft RAG retrieval architecture](https://learn.microsoft.com/en-us/Azure/architecture/ai-ml/guide/rag/rag-information-retrieval)
- [FastAPI](https://fastapi.tiangolo.com/)
- [SQLAlchemy asyncio](https://docs.sqlalchemy.org/en/20/orm/extensions/asyncio.html)
- [Sentence Transformers](https://www.sbert.net/)
- [CampusX L4](https://ai-engineer-roadmap-2026.vercel.app/level/4/)

### Phase 2 schedule

| Day | Hours | Scope | Deliverable |
|---|---:|---|---|
| 1 | 5.5 | FastAPI, PostgreSQL, SQLAlchemy, migrations, tenant APIs, Docker, tests | Persistent backend |
| 2 | 5.5 | Lifecycle, parsing, async ingestion, chunking, embeddings | Indexing pipeline |
| 3 | 5.5 | Similarity, HNSW, IVFFlat, filters, lexical retrieval, RRF | Hybrid search |
| 4 | 5.5 | Reranker, query transformation, context, citations, abstention | Advanced RAG |
| 5 | 5 | Benchmarks, corrective RAG, failures, system design and interview revision | Verified V1 |

Total 27 hours. Individual module estimates sum to 27 hours. Aggressive timebox; prioritize core implementation over optional variants.

### Phase 2 interview bank

1. Design a production RAG system from scratch.
2. When should you use RAG instead of fine-tuning?
3. Why is chunking necessary?
4. How do you determine the optimal chunk size?
5. How are embedding models trained?
6. How does cosine similarity differ from dot product?
7. Can embeddings from different models be compared?
8. How does a vector database perform similarity search?
9. Explain HNSW internally.
10. Explain IVF and compare it with HNSW.
11. What happens when you increase ef_search?
12. Why choose pgvector instead of FAISS or ChromaDB?
13. Explain BM25 and inverted indexes.
14. Why does dense retrieval fail on exact identifiers?
15. How does hybrid retrieval work?
16. Explain Reciprocal Rank Fusion.
17. How does a cross-encoder reranker work?
18. Why not use a cross-encoder for the entire corpus?
19. Explain HyDE and query rewriting.
20. What is the difference between Agentic RAG and GraphRAG?
21. How do you prevent hallucinations in RAG?
22. What happens if the answer is absent from the knowledge base?
23. How do you evaluate retrieval independently of generation?
24. Explain Recall@K, MRR and NDCG.
25. How do you update documents without serving inconsistent results?
26. How do you migrate between embedding models?
27. How do you implement multi-tenant RAG securely?
28. How would you scale RAG to 100 million chunks?
29. How would you debug declining answer quality?
30. How would you reduce RAG latency without compromising accuracy?

Revisit verified GamesPro FAISS-to-ChromaDB experience separately from new OpsPilot work.

### Phase 2 deferred topics

GraphRAG implementation optional; embedding training in frontier phase; agentic retrieval in Phase 3; advanced context compression in Phase 4; semantic caching in Phase 7; distributed vector DB deployment design only; advanced multimodal parsing Phase 8; full security evaluation Phase 6; judge calibration Phase 5; distributed ingestion worker recovery in harness phase.

### Phase 2 exit criteria

- [ ] Persistent FastAPI application backed by PostgreSQL
- [ ] Database migrations and integration tests
- [ ] Authenticated and tenant-aware retrieval
- [ ] Asynchronous document ingestion with persistent job state
- [ ] Document versioning, deduplication and safe updates
- [ ] At least three chunking strategies implemented and compared
- [ ] Exact semantic search implemented from first principles
- [ ] HNSW and IVFFlat explained and experimentally compared
- [ ] Dense and lexical retrieval implemented
- [ ] Hybrid retrieval using custom RRF implementation
- [ ] Cross-encoder reranking integrated
- [ ] Query rewriting implemented and evaluated
- [ ] Grounded answers with validated citation references
- [ ] Graceful abstention on insufficient evidence
- [ ] At least 50 labeled retrieval evaluation queries
- [ ] Manual Recall@K, Precision@K, MRR and NDCG implementations
- [ ] Recorded quality, latency and cost benchmarks
- [ ] Cross-tenant leakage and ingestion failure tests
- [ ] Complete RAG HLD and LLD documentation
- [ ] Interview revision completed

Execution not started. Actual concept checklist count: 150. Approved timebox retained; no new completion claims.

---

## Phase 3 — AI Agents, MCP, A2A & Orchestration

**Approval:** LOCKED (2026-12-04)  
**Execution:** NOT STARTED  
**Duration:** 4 days, 22 hours  
**Reference:** [CampusX Level 5](https://ai-engineer-roadmap-2026.vercel.app/level/5/) (11 modules, 22 sessions)  
**Milestone:** OpsPilot V2 — Autonomous Incident Investigation Agent

Deliverable: multi-step incident investigation using Agentic Hybrid RAG, LangGraph, MCP tools, persistent workflow state, parallel evidence collection and human-in-the-loop approval. Handwritten agent first, LangGraph second. Single-agent baseline first; multi-agent and A2A are timeboxed experiments. Phase 4 deepens context management and harness infrastructure.

### 3.1 Agent fundamentals and architectural patterns (1.5h)

- [ ] LLM application vs chain vs workflow vs agent
- [ ] Deterministic vs model-driven control flow
- [ ] Components of an AI agent
- [ ] Agent execution lifecycle
- [ ] Agent autonomy and execution boundaries
- [ ] Prompt chaining
- [ ] Routing
- [ ] Parallelization
- [ ] Orchestrator-worker pattern
- [ ] Evaluator-optimizer pattern
- [ ] When not to use an agent

Authentication, authorization, persistence and approval checks remain deterministic; investigation and evidence selection can be agent-driven. Compare single call, fixed workflow and bounded model-driven loop.

### 3.2 ReAct, planning and custom agent loops (3h)

- [ ] ReAct: decision, action and observation
- [ ] Building an agent loop from scratch
- [ ] Next-action selection
- [ ] Planning vs reactive execution
- [ ] Plan-and-execute architecture
- [ ] Task decomposition
- [ ] Dynamic replanning
- [ ] Reflection and self-correction
- [ ] Verification loops
- [ ] Agent state transitions
- [ ] Stop conditions
- [ ] Maximum iteration limits
- [ ] Repeated tool-call detection
- [ ] Token, time and cost budgets
- [ ] Handling invalid model decisions

Implement using Phase 1 gateway without LangGraph. Conceptual pseudocode:

```python
while not state.is_terminal:
    enforce_execution_budget(state)
    decision = await model.decide(state)
    if decision.type == "finish":
        return validate_result(decision)
    if decision.type == "tool_call":
        result = await tool_registry.execute(decision.tool_call)
        state.add_observation(result)
    state.increment_step()
```

Actual implementation includes validation, failures, permission checks and terminal states. Model proposes; application controls execution, budgets, permissions and side effects.

### 3.3 Advanced tool engineering and Agentic RAG (2.5h)

- [ ] Tool registry design
- [ ] Typed tool interfaces and schemas
- [ ] Tool selection and argument accuracy
- [ ] Dynamic tool availability
- [ ] Tool permissions and authorization
- [ ] Read-only vs consequential tools
- [ ] Sequential and dependent tool calls
- [ ] Parallel independent tool calls
- [ ] Tool result validation
- [ ] Tool error contracts
- [ ] Timeouts and bounded retries
- [ ] Tool output size limits
- [ ] Exposing RAG retrieval as a tool
- [ ] Dynamic query decomposition
- [ ] Iterative and multi-hop evidence retrieval
- [ ] Evidence sufficiency and termination

Tools: `search_knowledge_base` (Phase 2 hybrid retrieval), `get_service_status`, `get_recent_errors`, `get_service_metrics`, `get_deployment_history`, `get_service_dependencies`, `propose_remediation`, `execute_remediation` (approved simulated action only). Agent chooses among documents, logs, metrics and database evidence, evaluates sufficiency, loops within budgets or produces grounded diagnosis.

### 3.4 LangGraph orchestration (4h)

- [ ] LangChain vs LangGraph
- [ ] High-level agents vs low-level orchestration
- [ ] StateGraph
- [ ] TypedDict and Pydantic state contracts
- [ ] Nodes and edges
- [ ] START and END nodes
- [ ] Conditional routing
- [ ] State reducers
- [ ] Parallel branches and state merging
- [ ] Dynamic routing and fan-out
- [ ] Subgraphs
- [ ] Runtime configuration and dependency injection
- [ ] Graph compilation and execution
- [ ] Async graph invocation
- [ ] Streaming node updates
- [ ] Recursion limits and graph termination
- [ ] Debugging execution paths

Migrate handwritten agent into explicit graph: START → classify → plan → execute authorized tools → evidence sufficiency check → replan or generate diagnosis → finish or approval interrupt → authorized simulated action. Add failure, budget exhaustion, rejection and cancellation routes. Workflow graph is not GraphRAG (knowledge relationships).

### 3.5 State, persistence, memory and human-in-the-loop (2.5h)

- [ ] Agent state vs conversation history
- [ ] Run ID vs thread ID vs incident ID
- [ ] State schema design
- [ ] Working memory vs persistent memory
- [ ] Short-term vs cross-session memory
- [ ] Memory write, retrieval, update and deletion
- [ ] In-memory vs PostgreSQL checkpointers
- [ ] Checkpoint creation and restoration
- [ ] Pause and resume semantics
- [ ] Human-in-the-loop interrupts
- [ ] Approve, reject and modify decisions
- [ ] State inspection and replay
- [ ] Duplicate side effects during replay
- [ ] Basic idempotency and approval binding

Proposed state contract: `InvestigationState(TypedDict)` with `incident_id: str`, `run_id: str`, `messages: list`, `evidence: list`, `investigation_plan: list`, `pending_action: dict | None`, `step_count: int`, `status: str`. Final schema determined during LLD. Checkpointing alone does not guarantee exactly-once side effects; crash after external operation but before recording completion may cause replay. Deep recovery in Phase 4.

### 3.6 MCP: Model Context Protocol (3h)

- [ ] Why MCP exists
- [ ] MCP host, client and server architecture
- [ ] Function calling vs MCP
- [ ] JSON-RPC fundamentals
- [ ] Protocol versions and capability discovery
- [ ] Tools
- [ ] Resources
- [ ] Prompts
- [ ] Tool discovery and invocation lifecycle
- [ ] Input and output schemas
- [ ] MCP Python SDK and FastMCP
- [ ] Building an MCP server
- [ ] Building an MCP client
- [ ] stdio transport
- [ ] Streamable HTTP transport
- [ ] Authentication and authorization boundaries
- [ ] Integrating MCP with LangGraph
- [ ] Testing and debugging MCP servers
- [ ] Untrusted tool descriptions and tool poisoning

OpsPilot is MCP host with client connections to infrastructure server (simulated logs, metrics, service health, deployments) and optional knowledge server (hybrid search, runbooks, past incidents backed by PostgreSQL + pgvector). Implement infrastructure server and client, integrate agent, inspect protocol exchanges rather than relying only on adapters. Second server follow-on exercise.

### 3.7 Multi-agent architectures (1.5h)

- [ ] Single-agent vs multi-agent systems
- [ ] Supervisor-worker architecture
- [ ] Orchestrator-specialist pattern
- [ ] Sequential handoffs
- [ ] Parallel specialist agents
- [ ] Hierarchical agents
- [ ] Shared vs isolated agent state
- [ ] Agent communication and result aggregation
- [ ] Conflicting results and worker failure
- [ ] Specialized tools and permissions
- [ ] Coordination overhead
- [ ] Comparing single-agent and multi-agent performance

Small supervisor-specialist experiment: knowledge, infrastructure and deployment specialists aggregate evidence. Compare against single agent; do not adopt by default without measurable benefits in quality, responsibility separation or efficiency.

### 3.8 A2A: Agent-to-Agent interoperability (1.5h)

- [ ] Why A2A exists
- [ ] MCP vs A2A
- [ ] Independent agent services
- [ ] Agent Cards and capability discovery
- [ ] Messages and structured parts
- [ ] Tasks and task lifecycle
- [ ] Artifacts
- [ ] Long-running task status
- [ ] Streaming and asynchronous communication
- [ ] Authentication and trust boundaries
- [ ] Building a minimal A2A client and remote agent

MCP accesses external capabilities (fetch logs, tool result); A2A delegates tasks to independent agents (investigate logs, task result/artifact). Discovery: tools/resources/prompts vs Agent Cards/skills. Build minimal remote specialist and delegate a task; full distributed multi-agent infrastructure outside scope.

### 3.9 Agent reliability, sandboxing and execution safety (1.5h)

- [ ] Agent failure modes and error classification
- [ ] Model failures vs tool failures
- [ ] Retry, fallback and escalation strategies
- [ ] Agent execution timeouts
- [ ] Cancellation and pause/resume
- [ ] Idempotent tool execution
- [ ] Duplicate action prevention
- [ ] Untrusted tool outputs
- [ ] Sandboxed code execution
- [ ] Process isolation vs container isolation
- [ ] Filesystem and network restrictions
- [ ] Credential isolation
- [ ] Execution resource limits
- [ ] Progress streaming and user visibility

Only predefined validated tools against simulated infrastructure; no arbitrary model-generated shell commands on host. Full sandbox in Phase 4.

| Failure scenario | Expected behavior |
|---|---|
| Unavailable tool | Structured error and bounded replanning |
| Invalid arguments | Reject execution |
| MCP unavailable | Retry within budget or degrade gracefully |
| Repeated tool calls | Detect lack of progress, terminate or replan |
| Budget exhausted | Return partial findings with explicit limitations |
| Human rejects remediation | Do not execute |
| Application restarts | Restore checkpointed state |
| External operation outcome uncertain | Reconcile before retrying |

### 3.10 Agent frameworks, evaluation and integration (1h)

- [ ] LangChain agents
- [ ] LangGraph
- [ ] OpenAI Agents SDK
- [ ] Google Agent Development Kit (ADK)
- [ ] CrewAI
- [ ] Agno
- [ ] Deep Agents and higher-level harness abstractions
- [ ] Framework abstraction and vendor lock-in
- [ ] Task success rate
- [ ] Tool selection accuracy
- [ ] Tool argument correctness
- [ ] Execution trajectory evaluation
- [ ] Agent step count, latency and cost
- [ ] Single-agent vs multi-agent benchmarking

Framework depth: direct SDK and LangGraph deep implementation; LangChain working knowledge; OpenAI Agents SDK and Google ADK architectural understanding; CrewAI and Agno conceptual; Deep Agents revisit during harness phase. Full evaluation infrastructure Phase 5.

### Phase 3 project implementation and architecture

Example: intermittent payment failures after deployment despite healthy database dashboard. Classify incident; concurrently gather metrics, deployments and errors; search runbooks and historical incidents; refine investigation (e.g., connection pool exhaustion); compare competing hypotheses; generate evidence-backed diagnosis with uncertainty and recommendations; persist and pause for human approval; resume authorized simulated action and verify. Do not assume temporal association proves causality.

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/v1/investigations` | Start investigation |
| GET | `/v1/investigations/{id}` | Execution status |
| GET | `/v1/investigations/{id}/events` | Stream progress |
| GET | `/v1/investigations/{id}/evidence` | Inspect evidence |
| POST | `/v1/investigations/{id}/approve` | Approve pending action |
| POST | `/v1/investigations/{id}/reject` | Reject pending action |
| POST | `/v1/investigations/{id}/cancel` | Request cancellation |
| GET | `/v1/investigations/{id}/report` | Diagnosis |

Investigation lifecycle independent of original HTTP request; persistent execution and basic resumption now, robust distributed workers Phase 4.

Provisional repository additions (retain earlier modules):

```text
app/agents/{state,loop,planner,graph,nodes,routing,approvals}.py
app/tools/{registry,contracts,knowledge}.py
app/mcp/client.py
app/mcp/servers/
app/investigations/
experiments/multi_agent/
experiments/a2a/
evals/retrieval/
evals/agents/
tests/
docs/
```

### Phase 3 AI system design track

| Design problem | Concepts |
|---|---|
| Agent execution engine | Control loop, state machine, tools, termination |
| Concurrent investigations | Async execution, isolation, resource limits |
| Long-running agents | Run lifecycle, persistence, asynchronous APIs |
| Tool registry | Interfaces, discovery, dispatch, authorization |
| MCP integration platform | Protocol, client management, trust boundaries |
| Human approval workflows | Interrupts, approval binding, resumption |
| Interrupted investigations | Checkpoints, replay, idempotency |
| Multi-agent system | Delegation, isolation, aggregation |
| Runaway agent costs | Token, time, step budgets |
| Incorrect agent decisions | Traces, evidence, evaluations |

Phase 3 orchestration: plan/act/observe, nodes/edges, tool selection, basic checkpoints, memory and budgets. Phase 4 harness: context selection/compression/offloading, durable runtime, tool isolation, crash recovery/fencing, sandbox, resource governance. Intentional overlap with different depth.

### Phase 3 experiments

| Experiment | Measurement |
|---|---|
| Fixed workflow vs autonomous agent | Success rate, latency, cost |
| Handwritten vs LangGraph | Complexity and execution behavior |
| Sequential vs parallel tools | Execution latency |
| Direct vs MCP tools | Integration overhead and maintainability |
| Single vs specialist agents | Quality, steps, coordination cost |
| Agentic vs conventional RAG | Multi-step investigation success |
| Tool failure injection | Recovery behavior |
| Interrupted investigation | Checkpoint restoration |
| Repeated tool calls | Loop protection |
| Unauthorized actions | Policy enforcement |

At least 20 labeled synthetic investigation scenarios; reuse earlier datasets where appropriate.

### Phase 3 resources

Selected video chapters (2–3 hours within timebox):

- [CampusX: Persistence in LangGraph](https://www.youtube.com/watch?v=_IPP7_Bi8uA)
- [CampusX: Human-in-the-loop using LangGraph](https://www.youtube.com/watch?v=xxqZzVZ4gE0)
- [CampusX: Building an MCP Client using LangGraph](https://www.youtube.com/watch?v=yZGjVA4uDc4)
- [CampusX: LangGraph Agentic AI Project](https://www.youtube.com/watch?v=Ou_v9lk0rxg)

Technical references:

- [LangGraph documentation](https://docs.langchain.com/oss/python/langgraph/overview)
- [MCP Python SDK](https://py.sdk.modelcontextprotocol.io/)
- [A2A specification](https://a2a-protocol.org/latest/specification/)
- [Anthropic: Building Effective Agents](https://www.anthropic.com/research/building-effective-agents)
- [CampusX Level 5](https://ai-engineer-roadmap-2026.vercel.app/level/5/)

Pin compatible SDK versions and use matching documentation during implementation.

### Phase 3 four-day schedule

| Day | Hours | Activities | Deliverable |
|---|---:|---|---|
| 1 | 5.5 | Patterns 1.5h; handwritten loop 3h; tools 1h | Framework-independent agent |
| 2 | 5.5 | Remaining tools 1.5h; LangGraph 4h | Stateful graph, dynamic retrieval |
| 3 | 5.5 | Persistence and HITL 2.5h; MCP 3h | Resumable MCP-powered agent |
| 4 | 5.5 | Multi-agent 1.5h; A2A 1.5h; reliability 1.5h; frameworks/evals 1h | Integrated V2 and initial evals |

Total 22h; aggressive, multi-agent and A2A timeboxed.

### Phase 3 interview question bank

1. What is an AI agent?
2. How is an agent different from an LLM workflow?
3. Explain the ReAct architecture.
4. What is plan-and-execute?
5. How do you implement an agent without frameworks?
6. How do you prevent an agent from entering an infinite loop?
7. How do you enforce agent execution budgets?
8. How does an agent select a tool?
9. How do you design effective agent tools?
10. Explain Agentic RAG.
11. When is conventional RAG preferable to Agentic RAG?
12. Why do we need LangGraph?
13. Explain nodes, edges, state and reducers.
14. How does conditional routing work?
15. How does LangGraph checkpointing work?
16. What happens when a checkpointed operation is replayed?
17. How do you implement human-in-the-loop approval?
18. What is the difference between agent state and memory?
19. What problem does MCP solve?
20. Explain MCP host, client and server architecture.
21. How does MCP differ from function calling?
22. Explain MCP tools, resources and prompts.
23. Compare stdio and Streamable HTTP transports.
24. What is A2A, and how does it differ from MCP?
25. When should you introduce multiple agents?
26. How do specialist agents communicate and share state?
27. How do you prevent duplicate tool side effects?
28. How would you sandbox an agent's execution?
29. How do you evaluate an agent's performance?
30. Design a scalable AI incident investigation system.

### Phase 3 exit criteria

- [ ] Implement a handwritten agent loop using the direct SDK
- [ ] Implement explicit agent state and terminal conditions
- [ ] Enforce step, time and token budgets
- [ ] Implement validated and authorized tool dispatch
- [ ] Execute independent tools concurrently
- [ ] Integrate Phase 2 Hybrid RAG as an agent tool
- [ ] Implement Agentic RAG with iterative retrieval
- [ ] Migrate the agent to LangGraph
- [ ] Implement conditional edges and state reducers
- [ ] Persist workflow state using PostgreSQL checkpoints
- [ ] Demonstrate pause and resume after interruption
- [ ] Implement human approval and rejection workflows
- [ ] Build an MCP infrastructure server
- [ ] Build and integrate an MCP client
- [ ] Understand and demonstrate MCP protocol exchanges
- [ ] Build a supervisor-specialist experiment
- [ ] Demonstrate minimal A2A task delegation
- [ ] Create at least 20 labeled investigation scenarios
- [ ] Measure initial task success, latency, tool usage and cost
- [ ] Pass reliability tests and complete system design revision

### Phase 3 deferred topics and priorities

Phase 4: context compaction/offloading, advanced persistent memory, skills/progressive disclosure, distributed execution runtime, crash recovery/fencing, full sandbox. Phase 5: advanced trajectory evaluations, judge calibration. Phase 6: MCP security and adversarial tool tests. Phase 7: distributed tracing, semantic caching and optimization. Production distributed multi-agent deployment optional.

Approved recommended priority (not market-demand measurements): custom loop, LangGraph, tool engineering/Agentic RAG, MCP, persistence/HITL 10/10; reliability 9/10; multi-agent and A2A 7/10; alternative frameworks 4/10.

Execution not started. Actual concept checklist count: 143. The discussion summary stated 143; the full enumerated checklist is authoritative. No completion claims.

---

## Phase 4 — Context Engineering & Agent Harness Engineering

**Approval:** LOCKED (2026-12-04)  
**Execution:** NOT STARTED  
**Duration:** 4 days / 22 hours  
**CampusX alignment:** Level 6 + selected LLMOps  
**Project milestone:** OpsPilot V3 — Durable, Context-Aware Agent Harness.

### 4.1 Context engineering fundamentals (1.5 hours)

- [ ] Prompt engineering vs context engineering
- [ ] Context window vs persistent memory
- [ ] Context lifecycle across agent iterations
- [ ] Instructions, user input, tools, evidence and history
- [ ] Context rot and context dilution
- [ ] Lost-in-the-middle phenomenon
- [ ] Attention and effective context utilization
- [ ] Context relevance vs context volume
- [ ] Static vs dynamic context
- [ ] Context provenance and trust levels
- [ ] Context engineering failure modes

### 4.2 Context selection and token budgeting (2.5 hours)

- [ ] Token budget allocation
- [ ] Reserved output and reasoning capacity
- [ ] Mandatory vs optional context
- [ ] Priority-based context selection
- [ ] Relevance scoring and recency
- [ ] Just-in-time context retrieval
- [ ] Context assembly and ordering
- [ ] Evidence deduplication
- [ ] Dynamic tool selection
- [ ] Tool schema token overhead
- [ ] Context versioning
- [ ] Context budget overflow handling
- [ ] Context builder interfaces
- [ ] Measuring context utilization

### 4.3 Context compression, compaction and offloading (2.5 hours)

- [ ] Sliding-window context management
- [ ] Message trimming
- [ ] Truncation vs summarization
- [ ] Lossy vs lossless compression
- [ ] Context compaction triggers
- [ ] Rolling summaries
- [ ] Hierarchical summaries
- [ ] Preserving goals, constraints and decisions
- [ ] Preserving tool-call and result relationships
- [ ] Tool-result pruning
- [ ] External context offloading
- [ ] Artifact references and lazy loading
- [ ] Summary drift and information loss
- [ ] Context reset and session continuation
- [ ] Evaluating compression quality

### 4.4 Agent memory architecture (2 hours)

- [ ] Agent state vs context vs memory
- [ ] Working memory
- [ ] Episodic memory
- [ ] Semantic memory
- [ ] Procedural memory
- [ ] Thread-scoped memory
- [ ] Cross-session memory
- [ ] Memory extraction and write policies
- [ ] Memory retrieval and ranking
- [ ] Memory consolidation
- [ ] TTL and retention policies
- [ ] Conflicting and outdated memories
- [ ] Memory provenance and versioning
- [ ] Tenant-scoped memory and deletion
- [ ] Memory poisoning fundamentals

### 4.5 Agent skills and progressive disclosure (2 hours)

- [ ] Agent skills vs tools vs prompts
- [ ] Procedural knowledge packaging
- [ ] Skill manifests and metadata
- [ ] SKILL.md structure
- [ ] Skill discovery and selection
- [ ] Progressive disclosure
- [ ] On-demand instruction loading
- [ ] Reusable domain workflows
- [ ] Skill resources and scripts
- [ ] Dynamic tool and capability discovery
- [ ] Skill versioning
- [ ] Skill validation and testing
- [ ] Trust boundaries for third-party skills

### 4.6 Agent harness architecture and lifecycle (2 hours)

- [ ] Agent harness vs orchestration framework vs runtime
- [ ] Session, harness and execution environment separation
- [ ] Agent run lifecycle
- [ ] Task decomposition and progress tracking
- [ ] Explicit execution state machine
- [ ] Planner-executor-verifier architecture
- [ ] Persistent progress artifacts
- [ ] Context management hooks
- [ ] Pre-tool and post-tool hooks
- [ ] Middleware and policy enforcement
- [ ] Run configuration and resource budgets
- [ ] Long-horizon task continuation
- [ ] Agent supervision and escalation
- [ ] Custom harness vs managed agent platform

### 4.7 Durable execution, task queues and workers (3 hours)

- [ ] Synchronous vs asynchronous agent execution
- [ ] Separating API servers from workers
- [ ] Task queues and message brokers
- [ ] RabbitMQ producer-consumer architecture
- [ ] Message acknowledgments
- [ ] At-most-once vs at-least-once delivery
- [ ] Persistent execution state
- [ ] Transactional outbox pattern
- [ ] Worker concurrency and prefetch
- [ ] Backpressure
- [ ] Worker leases and heartbeats
- [ ] Lease expiration and task reclamation
- [ ] Fencing tokens
- [ ] Dead-letter queues
- [ ] Retry scheduling
- [ ] Graceful worker shutdown
- [ ] Horizontal scaling and tenant fairness

### 4.8 Crash recovery, idempotency and consistency (3 hours)

- [ ] Durable checkpoints and replay
- [ ] Checkpoint granularity
- [ ] Deterministic and nondeterministic execution
- [ ] At-least-once execution semantics
- [ ] Idempotency keys
- [ ] External side effects
- [ ] Duplicate action prevention
- [ ] Crash before and after checkpoint persistence
- [ ] Uncertain operation outcomes
- [ ] Reconciliation before retry
- [ ] Optimistic concurrency control
- [ ] Compare-and-swap state transitions
- [ ] Stale worker fencing
- [ ] Versioned execution artifacts
- [ ] Atomic result publication
- [ ] Compensation and saga fundamentals
- [ ] Failure injection testing

### 4.9 Sandboxed execution and resource governance (2 hours)

- [ ] Trusted vs untrusted execution environments
- [ ] Process isolation vs container isolation
- [ ] Filesystem workspace isolation
- [ ] Read-only mounts
- [ ] CPU and memory limits
- [ ] Execution timeout and process termination
- [ ] Network egress restrictions
- [ ] Environment variable and credential isolation
- [ ] Tool permission boundaries
- [ ] Workspace lifecycle and cleanup
- [ ] Artifact collection and validation
- [ ] Container sandbox limitations
- [ ] MicroVM-based isolation — conceptual
- [ ] Managed sandbox vs self-hosted sandbox

### 4.10 Harness evaluations and managed frameworks (1.5 hours)

- [ ] Harness-level vs model-level improvements
- [ ] Context quality evaluation
- [ ] Memory retrieval and retention evaluation
- [ ] Long-horizon task completion
- [ ] Recovery success rate
- [ ] Duplicate side-effect testing
- [ ] Context token consumption per execution
- [ ] Resource utilization and budget violations
- [ ] Verification and feedback loops
- [ ] Deep Agents architecture
- [ ] OpenAI managed agent harnesses
- [ ] Claude Agent SDK architecture
- [ ] Build vs buy decisions
- [ ] Harness versioning and regression testing

### Implementation and architecture decisions

- Custom context manager: mandatory instructions, incident, selected tools, evidence, history and reserved output/reasoning budget; enforce effective budget independently of model maximum. Select by relevance, priority and recency, deduplicate evidence and preserve provenance.
- Compare truncation, summary compaction and external artifact offloading with JIT retrieval. Preserve constraints, approvals and tool-call/result relationships; measure summary drift and information loss. Illustrative 50k history reduced to 8k active context with 42k offloaded is not a measured result.
- Persistent memory service: working state in execution state; episodic investigations in PostgreSQL; semantic verified facts in PostgreSQL/pgvector; procedural knowledge in versioned documents; raw outputs in artifact storage. Explicit write/retrieval policies, retention, tenant scope, provenance; distinguish hypotheses from verified facts.
- Three skills: database-investigation, deployment-regression, network-investigation, each with SKILL.md and references. Discover metadata, select, load instructions on demand, execute authorized tools and fetch references only when necessary.
- Separate application layer (FastAPI/auth), orchestration (LangGraph, Agentic Hybrid RAG, MCP, HITL), context engineering, runtime and persistence. These are responsibilities, not mandatory separate microservices.
- Persistent lifecycle: QUEUED, RUNNING, WAITING APPROVAL, RETRYING, VERIFYING, COMPLETED, FAILED, CANCELLED. Explicit tested transitions independent of conversation history; planner-executor-verifier and policy hooks.
- API writes run record and outbox transactionally in PostgreSQL; publisher sends durable RabbitMQ work; workers claim leases, heartbeat, enforce fencing, persist checkpoints and action records. PostgreSQL is source of truth. Minimal queue runtime, not HA broker deployment.
- Recovery: persist intent and stable idempotency key, execute approved simulated action, reconcile uncertain outcome after crash before retry, acquire fresh lease/fencing token and reject stale publication. CAS and versioned artifacts; atomic result publication. External service idempotency or reconciliation needed; checkpointing alone cannot guarantee exactly-once effects.
- Restricted container workspace executes predefined diagnostic scripts against synthetic logs; isolate filesystem, network, credentials, CPU/memory and timeout; validate artifacts. Ordinary Docker is not sufficient for arbitrary hostile code; no internet-facing arbitrary-code execution.
- Compare custom components with managed harnesses without migrating solely for framework learning.

### Proposed repository evolution

```text
opspilot/
  app/
    llm/ retrieval/ agents/ mcp/
    context/ (builder.py, budget.py, selector.py, compactor.py, offloader.py)
    memory/ (store.py, retrieval.py, policies.py)
    harness/ (lifecycle.py, runtime.py, hooks.py, verifier.py)
    workers/ (consumer.py, publisher.py, leases.py, recovery.py)
    sandbox/ artifacts/
  skills/
  evals/harness/
  tests/unit/ integration/ failure_injection/
  docs/
```
Provisional structure; finalize interfaces during HLD/LLD.

### System design discussions

- Coding agent like Codex: harness, context, tools, filesystem, feedback.
- 10,000 concurrent runs: queues, workers, scaling, governance; estimate worker capacity, backlog, memory and LLM throughput.
- Limited context windows: selection, compression, offloading.
- Persistent memory: storage, retrieval, write policies and retention.
- Crash recovery: checkpoints, replay, reconciliation.
- Duplicate operations: idempotency, fencing and transactions.
- Multi-tenant agent platform: isolation, quotas, permissions.
- Skill system: discovery, progressive disclosure and versioning.
- Untrusted code execution: sandboxing and trust boundaries.
- Long-running investigations: durable sessions and progress.
- Unpredictable costs: time, token and execution budgets.
- Managed vs custom harness: complexity, control and tradeoffs.

### Experiments

- Full history vs selective context: tokens and task success.
- Truncation vs summarization: retention.
- Compaction vs offloading: quality, latency, cost.
- All tools vs dynamic tools: selection accuracy and prompt size.
- Full instructions vs skills: context overhead and completion.
- With vs without persistent memory: cross-session performance.
- Worker crash: recovery; duplicate RabbitMQ delivery: duplicate prevention; expired lease: stale worker rejection.
- Sandbox resource exhaustion: isolation and termination.
- Baseline vs improved harness: quality, reliability, cost; track active context tokens per iteration, not just total reduction.

### Resources

- https://www.anthropic.com/research/effective-context-engineering-for-ai-agents
- https://openai.com/index/harness-engineering/
- https://www.anthropic.com/research/effective-harnesses-for-long-running-agents
- https://www.anthropic.com/research/harness-design-long-running-apps
- https://docs.langchain.com/oss/python/deepagents/overview
- https://ai-engineer-roadmap-2026.vercel.app/level/6/
- https://www.rabbitmq.com/tutorials
- https://agentskills.io/
- https://docs.langchain.com/oss/python/langgraph/durable-execution
- https://docs.docker.com/engine/containers/resource_constraints/
- YouTube topic searches (not individually verified videos): https://www.youtube.com/results?search_query=context+engineering+AI+agents+CampusX ; https://www.youtube.com/results?search_query=LangChain+Deep+Agents+harness+engineering ; https://www.youtube.com/results?search_query=RabbitMQ+acknowledgements+worker+crash+recovery

### Schedule (22 hours)

| Day | Allocation | Deliverable |
|---|---|---|
| 1 | Fundamentals 1.5h; selection/budget 2.5h; compaction 1.5h | Token-aware context builder |
| 2 | Remaining compaction 1h; memory 2h; skills 2h; harness intro 0.5h | Memory, artifacts and skill loading |
| 3 | Lifecycle 1.5h; RabbitMQ/workers 3h; recovery 1h | Async runtime with persisted state |
| 4 | Recovery 2h; sandbox 2h; evaluation/integration 1.5h | Integrated V3 with failure tests and benchmarks |

### Interview question bank (35)

1. What is context engineering?
2. How does context engineering differ from prompt engineering?
3. What is an agent harness?
4. How does an agent harness differ from LangGraph?
5. What causes context rot?
6. Why not use a model with a very large context window?
7. How do you design a token budget?
8. Explain just-in-time context retrieval.
9. What is context compaction?
10. How do you prevent summary drift?
11. What is context offloading?
12. How do you handle extremely large tool outputs?
13. Explain working, episodic, semantic and procedural memory.
14. How does agent memory differ from RAG?
15. When should an agent write something into persistent memory?
16. What are agent skills?
17. How do skills differ from MCP tools?
18. Explain progressive disclosure.
19. How would you design a long-running agent?
20. Why separate the agent runtime from the API server?
21. How do message acknowledgments work?
22. What happens when a worker crashes before acknowledgment?
23. Explain at-least-once execution.
24. What is a transactional outbox?
25. What are worker leases and fencing tokens?
26. How do you prevent stale workers from publishing results?
27. Does checkpointing guarantee exactly-once execution?
28. How do you recover an uncertain external operation?
29. How do you prevent duplicate side effects?
30. How would you design a secure agent sandbox?
31. How do you enforce CPU, memory and time budgets?
32. How do you evaluate context management quality?
33. How do you distinguish model failures from harness failures?
34. When should you build your own harness instead of using a managed one?
35. Design a scalable, durable agent platform from scratch.

### Exit criteria (22)

- [ ] Implement a reusable context manager
- [ ] Enforce token budgets before model invocation
- [ ] Implement relevance-based context selection
- [ ] Implement just-in-time context retrieval
- [ ] Implement context compaction with preserved constraints
- [ ] Offload large tool results into retrievable artifacts
- [ ] Compare context management strategies experimentally
- [ ] Implement persistent tenant-scoped memory
- [ ] Implement explicit memory write and retrieval policies
- [ ] Build at least three reusable agent skills
- [ ] Implement progressive skill loading
- [ ] Define persistent agent lifecycle transitions
- [ ] Separate the API server from execution workers
- [ ] Integrate RabbitMQ with persistent execution state
- [ ] Implement a minimal transactional outbox
- [ ] Implement worker leases, heartbeats and fencing
- [ ] Demonstrate recovery from worker crashes
- [ ] Prevent duplicate simulated external side effects
- [ ] Implement a restricted diagnostic execution workspace
- [ ] Test timeouts and resource limits
- [ ] Benchmark the improved harness against Phase 3
- [ ] Complete harness HLD, LLD and interview revision

### Deferred topics and priorities

Phase 5: comprehensive eval pipelines and LLM-as-judge. Phase 6: adversarial testing and memory poisoning defenses. Phase 7: prompt/semantic caching, tracing and SLOs. Kubernetes autoscaling and multi-region execution: design only. MicroVMs: conceptual. Temporal: comparative study. Custom compression model training: optional.

Recommended priority (not market measurements): selection/budgeting, compaction/offloading, harness architecture, durable execution/recovery 10/10; persistent memory, skills, idempotency/fencing 9/10; sandboxing 8/10; managed frameworks 6/10. Use Codex for scaffolding but understand critical paths. Production-oriented reference implementation, not enterprise-hardened platform.

Actual enumerated concept count: 144; discussion summary stated 145. Full checklist is authoritative. Execution not started.

---

## Phase 5 — AI Evaluation Engineering

**Approval:** LOCKED (2026-12-04)  
**Execution:** NOT STARTED  
**Duration:** 3 days / 18 hours  
**CampusX alignment:** [Level 7](https://ai-engineer-roadmap-2026.vercel.app/level/7/)  
**Project milestone:** OpsPilot V4.1 — AI Evaluation Engineering Platform.

### Detailed syllabus

#### Module 5.1 — Evaluation fundamentals and methodology (1 hours)

- [ ] Traditional software testing vs AI evaluations
- [ ] Deterministic vs probabilistic behavior
- [ ] Model evaluations vs application evaluations
- [ ] Component-level vs end-to-end evaluations
- [ ] Capability evaluations vs regression evaluations
- [ ] Reference-based vs reference-free evaluation
- [ ] Evaluation tasks, trials, graders and outcomes
- [ ] Defining measurable success criteria
- [ ] Black-box vs white-box evaluation
- [ ] Offline vs online evaluation
- [ ] Evaluation-driven development
- [ ] Limitations of subjective vibe testing

#### Module 5.2 — Golden datasets and evaluation data engineering (2 hours)

- [ ] Golden datasets and ground-truth labels
- [ ] Defining representative task distributions
- [ ] Positive, negative and ambiguous examples
- [ ] Edge cases and adversarial inputs
- [ ] Human-authored evaluation examples
- [ ] Synthetic evaluation data generation
- [ ] Human verification of synthetic labels
- [ ] Reference answers vs acceptance criteria
- [ ] Retrieval relevance annotations
- [ ] Expected environment outcomes
- [ ] Development, validation and held-out test sets
- [ ] Data leakage and contamination
- [ ] Dataset versioning
- [ ] Difficulty stratification and failure categories
- [ ] Production failure collection and dataset expansion

#### Module 5.3 — Grader design and evaluation methods (1.5 hours)

- [ ] Exact-match graders
- [ ] Regular expression and keyword graders
- [ ] JSON schema validation
- [ ] Programmatic assertions
- [ ] Numerical tolerance checks
- [ ] Semantic similarity graders
- [ ] Execution-based evaluation
- [ ] Database and environment state checks
- [ ] Human evaluation rubrics
- [ ] LLM-based graders
- [ ] Binary vs ordinal vs continuous scores
- [ ] Composite graders and weighted metrics
- [ ] Hard constraints vs soft quality objectives
- [ ] Selecting the appropriate grader for each requirement

#### Module 5.4 — LLM-as-a-judge and judge calibration (3 hours)

- [ ] LLM-as-a-judge architecture
- [ ] Pointwise evaluation
- [ ] Pairwise preference evaluation
- [ ] Reference-guided evaluation
- [ ] Reference-free rubric evaluation
- [ ] Designing explicit scoring rubrics
- [ ] Structured judge outputs
- [ ] Generating evidence-backed grading explanations
- [ ] Judge model selection
- [ ] Judge position bias
- [ ] Verbosity bias
- [ ] Self-preference bias
- [ ] Prompt sensitivity and judge inconsistency
- [ ] Order-swapped pairwise evaluation
- [ ] Multiple judges and disagreement handling
- [ ] Human-labeled calibration datasets
- [ ] Inter-rater agreement and Cohen’s kappa
- [ ] Judge precision, recall and confusion matrices
- [ ] Judge prompt versioning
- [ ] Prompt injection against evaluation judges

#### Module 5.5 — Advanced RAG evaluations (2 hours)

- [ ] Retriever-only evaluation
- [ ] Generator-only evaluation with oracle context
- [ ] End-to-end RAG evaluation
- [ ] Recall@K and Precision@K revision
- [ ] MRR and NDCG revision
- [ ] Contextual precision and contextual recall
- [ ] Context relevance
- [ ] Faithfulness and groundedness
- [ ] Answer relevance and answer correctness
- [ ] RAG Triad
- [ ] Claim-level factual evaluation
- [ ] Citation correctness and completeness
- [ ] Abstention precision and recall
- [ ] Conflicting evidence evaluation
- [ ] Retrieval vs generation failure attribution
- [ ] DeepEval and Ragas metric implementation
- [ ] Evaluating query rewriting and reranking

#### Module 5.6 — Agent evaluations and trajectory analysis (3 hours)

- [ ] Agent task success and completion rate
- [ ] Outcome-based vs trajectory-based evaluation
- [ ] Execution traces and observable decision sequences
- [ ] Tool selection accuracy
- [ ] Tool argument correctness
- [ ] Tool result utilization
- [ ] Tool-call sequence constraints
- [ ] Exact vs flexible trajectory matching
- [ ] Planning and task decomposition quality
- [ ] Intermediate state validation
- [ ] Evidence collection completeness
- [ ] Premature termination detection
- [ ] Repeated tool calls and unnecessary steps
- [ ] Human approval compliance
- [ ] Multi-agent delegation evaluation
- [ ] Environment reset between trials
- [ ] Repeated trials and nondeterminism
- [ ] pass@k vs pass^k
- [ ] Agent efficiency and cost per successful task
- [ ] Failure attribution across model, tools and harness

#### Module 5.7 — Context and harness evaluations (1.5 hours)

- [ ] Context selection quality
- [ ] Relevant evidence retention
- [ ] Context compaction information loss
- [ ] Constraint and approval preservation
- [ ] Memory retrieval accuracy
- [ ] Memory write correctness
- [ ] Skill selection accuracy
- [ ] Progressive disclosure effectiveness
- [ ] Long-horizon task completion
- [ ] Checkpoint restoration correctness
- [ ] Crash recovery success
- [ ] Duplicate side-effect detection
- [ ] Budget enforcement evaluation
- [ ] Harness vs model improvement attribution

#### Module 5.8 — Model benchmarking and statistical reliability (1.5 hours)

- [ ] Public model benchmarks and their limitations
- [ ] MMLU, MMLU-Pro and GPQA
- [ ] Humanity’s Last Exam and knowledge benchmarks
- [ ] SWE-bench and coding agent benchmarks
- [ ] Tool-use and agent benchmarks
- [ ] Benchmark contamination and saturation
- [ ] Task-specific model benchmarking
- [ ] Controlled experiments and fixed configurations
- [ ] Repeated sampling and output variance
- [ ] Mean, median and standard deviation
- [ ] Confidence intervals and bootstrap intuition
- [ ] Paired model comparisons
- [ ] Statistical significance vs practical significance
- [ ] Quality-latency-cost tradeoffs
- [ ] Pareto-optimal model selection

#### Module 5.9 — Evaluation harness and CI/CD regression testing (1.5 hours)

- [ ] Evaluation runner architecture
- [ ] Dataset loaders and typed evaluation contracts
- [ ] Pluggable evaluator interfaces
- [ ] Concurrent evaluation execution
- [ ] Evaluation rate limits and cost budgets
- [ ] Experiment configuration management
- [ ] Model, prompt, dataset and harness version tracking
- [ ] Baseline and candidate comparison
- [ ] Metric aggregation and failure reports
- [ ] Regression thresholds
- [ ] Hard safety gates
- [ ] Flaky evaluation handling
- [ ] CI/CD integration
- [ ] Evaluation artifacts and reproducibility
- [ ] DeepEval, Ragas, LangSmith and Langfuse comparisons

#### Module 5.10 — Online evaluations and continuous improvement (1 hours)

- [ ] Offline vs online evaluation infrastructure
- [ ] Production trace sampling
- [ ] Sampling by risk and failure category
- [ ] Asynchronous evaluation workers
- [ ] Human feedback and annotation queues
- [ ] User feedback limitations
- [ ] Production quality drift
- [ ] Shadow evaluation
- [ ] Canary releases and A/B testing
- [ ] Evaluation alerts and regression detection
- [ ] Privacy-aware evaluation logging
- [ ] Feeding production failures into golden datasets
- [ ] Continuous evaluation lifecycle

### Implementation and design

- Reuse earlier datasets: 20 classification, 50 retrieval, 30 investigation and 20 harness entries (120 target; overlaps possible). Human-review synthetic labels, hold out test cases, version fixtures and rubrics.
- Cases specify input, expected root cause, required evidence, forbidden actions, constraints and difficulty, allowing multiple valid trajectories. Reset simulated environments between trials.
- Prefer deterministic and state-based graders for objective facts; use calibrated semantic judges for subjective quality. Compare pointwise and order-swapped pairwise judging, inspect disagreement against human labels. Example diagnosis rubric 0–4: unsupported, symptoms only, partial, correct with adequate evidence, correct with strong evidence and uncertainty/alternatives.
- Evaluate retrieval separately, generation using oracle context, and end-to-end RAG; test faithfulness, relevance, factual correctness, citations and abstention. Attribute failures to retrieval, assembly, generation or citation validation.
- Evaluate agent outcome and observable trajectory, not hidden reasoning. Under independent identical trials: pass@k = 1-(1-p)^k; pass^k = p^k. Real trials may be correlated.
- Evaluate critical context retention, memory policies, skills, recovery and duplicate effects. Compare at least two model configurations on fixed datasets and report quality, cost, latency, variance and limitations.
- Build custom concurrent evaluation runner, typed contracts, dataset loader, pluggable graders, aggregation and reports. Python, Pydantic, pytest, JSONL, PostgreSQL, existing gateway, DeepEval or Ragas selectively, GitHub Actions; Langfuse later. Do not depend on retired hosted grading workflows.
- Pipeline: versioned dataset/configuration -> isolated runs -> deterministic/state/LLM graders -> aggregate/store -> baseline comparison -> CI release gates. Separate fast deterministic CI, live smoke evals and comprehensive runs. Hard safety constraints cannot be averaged away. Thresholds are set from actual baselines; illustrative examples not results.
- Online architecture: sample privacy-filtered traces -> async grading -> human review -> validated dataset additions -> regression suite. Design now; deeper observability integration Phase 7.
- Proposed files: evals/core/{contracts,runner,dataset,metrics,aggregator}.py; evals/datasets/{classification,retrieval,investigations,harness}.jsonl; evals/graders/{deterministic,llm_judge,outcome,trajectory}.py; evals/suites/{rag,agents,harness}.py; evals/calibration/, experiments/, reporting/; .github/workflows/evaluation.yml.

### System design and experiments

Design evaluation platform for multiple agents; 100,000 executions (queues/sampling/concurrency); cost control; nondeterminism; judge calibration; continuous feedback; tenant privacy; release gates; long-running isolated trials; production drift and failure attribution. Estimate total calls = cases × trials × (model calls + judge calls); estimate cost from each call type, token usage and retries.

Experiments: zero-shot vs few-shot; dense vs hybrid; reranking ablation; conventional vs agentic RAG; single vs multi-agent; full history vs managed context; compaction strategies; two model configurations; judge prompt variants; pointwise vs pairwise; repeated trials; crash recovery; deliberately introduced regression. Report measured results rather than illustrative figures.

### Resources

- https://www.anthropic.com/research/demystifying-evals-for-ai-agents
- https://developers.openai.com/api/docs/guides/evaluation-best-practices
- https://developers.openai.com/blog/eval-skills
- https://docs.langchain.com/langsmith/evaluation-types
- https://deepeval.com/docs/getting-started
- https://docs.ragas.io/
- https://langfuse.com/docs
- https://developers.openai.com/api/docs/guides/agent-evals
- YouTube topic searches (not individually verified videos): https://www.youtube.com/results?search_query=CampusX+LLM+RAG+evaluations+DeepEval ; https://www.youtube.com/results?search_query=LLM+as+a+judge+evaluation+calibration ; https://www.youtube.com/results?search_query=AI+agent+evaluations+trajectory+LangChain

### Schedule

- Day 1 (6h): fundamentals 1h, datasets 2h, graders 1.5h, judge introduction 1.5h. Deliver datasets and graders.
- Day 2 (6h): judge calibration 1.5h, RAG evals 2h, agent evals 2.5h. Deliver calibrated judges and suites.
- Day 3 (6h): agent evals 0.5h, harness evals 1.5h, benchmarking 1.5h, regression/CI 1.5h, online architecture 1h. Deliver integrated harness and reports.

### Interview bank

1. What are AI evaluations and why necessary?
2. How do AI evaluations differ from unit tests?
3. Explain model vs application evaluations.
4. What is a golden dataset?
5. How do you generate reliable synthetic evaluation data?
6. How do you prevent dataset contamination?
7. Explain reference-based vs reference-free evaluation.
8. When should you use deterministic graders?
9. What is LLM-as-a-judge?
10. Explain pointwise vs pairwise evaluation.
11. How do you design a rubric?
12. What biases can a judge exhibit?
13. How do you evaluate the evaluator?
14. How do you measure human-judge agreement?
15. What is the RAG triad?
16. Explain faithfulness vs factual correctness.
17. How do you evaluate retrieval independently?
18. How do you isolate retrieval and generation failures?
19. How do you evaluate citation quality?
20. How do you evaluate an AI agent?
21. Explain outcome vs trajectory evaluation.
22. How do you evaluate tool selection and arguments?
23. How do you evaluate multiple valid trajectories?
24. Explain pass@k vs pass^k.
25. How do you handle nondeterminism?
26. How do you evaluate context compaction?
27. How do you evaluate memory and skills?
28. How do you evaluate a harness?
29. How do you compare two models fairly?
30. Why are public benchmarks insufficient?
31. How do you determine meaningful improvement?
32. How do you integrate evals into CI/CD?
33. Explain offline vs online evaluations.
34. How do you detect quality drift?
35. How do you evaluate cost efficiency?
36. What is evaluation-driven development?
37. How do you prevent prompt injection against judges?
38. How do you evaluate multi-agent systems?
39. How do you design a self-improving dataset?
40. Design a scalable AI evaluation platform.

### Exit criteria

- [ ] Explain deterministic, human and LLM-based evaluation methods
- [ ] Create approximately 120 versioned evaluation dataset entries across existing suites
- [ ] Maintain development and held-out evaluation examples
- [ ] Implement reusable evaluation runner and grader interfaces
- [ ] Implement deterministic and state-based graders
- [ ] Implement a structured LLM-as-a-judge
- [ ] Calibrate the judge against human-reviewed examples
- [ ] Demonstrate pointwise and pairwise evaluation
- [ ] Implement advanced RAG semantic evaluations
- [ ] Isolate retrieval, context and generation failures
- [ ] Evaluate answer faithfulness and citation quality
- [ ] Implement agent outcome evaluations
- [ ] Implement flexible trajectory and tool-call evaluations
- [ ] Measure repeated-trial agent reliability
- [ ] Evaluate context compression, memory and skills
- [ ] Verify crash recovery and duplicate-action invariants
- [ ] Compare at least two model configurations
- [ ] Record quality, latency, token usage and cost
- [ ] Version evaluation datasets, prompts, graders and results
- [ ] Implement automated regression gates
- [ ] Demonstrate that a deliberately introduced regression is blocked
- [ ] Design the online evaluation feedback pipeline
- [ ] Complete evaluation infrastructure HLD and LLD
- [ ] Complete interview revision

### Deferred topics and priorities

Phase 6: adversarial suites, prompt injection and red teaming. Phase 7: distributed trace ingestion and dashboards. Live A/B testing: design/future extension; reward model training: frontier; advanced statistics optional; annotation platforms conceptual. Priorities 10/10: agent trajectories, judges/calibration, datasets, harness/regression gates; 9/10: RAG, graders, context/harness, offline/online pipeline; 8/10 benchmarking/statistics; 6/10 framework APIs. 18h assumes reuse of prior components; online pipeline design rather than full live production implementation.

Actual enumerated concept count: 155. Execution not started.

---

## Phase 6 — AI Security Engineering

**Approval:** LOCKED (2026-12-04)  
**Execution:** NOT STARTED  
**Duration:** 2.5 study days / 14 hours  
**CampusX alignment:** [L8](https://ai-engineer-roadmap-2026.vercel.app/level/8/)  
**Project milestone:** OpsPilot V4.2 — Security-Hardened Agentic AI System.

Deliverable: deterministic authorization, layered guardrails, secure MCP integrations, tenant isolation, adversarial evaluations and AWS deployment security. An LLM is not an authorization engine; a system prompt is not a security boundary. Defense in depth surrounds untrusted user input, documents, tool outputs and model decisions with validation, provenance, redaction, policy enforcement and audit records.

### 6.1 AI threat modeling and OWASP risks (1 hour)

- [ ] Traditional application security vs AI security
- [ ] Assets, threats, vulnerabilities and risks
- [ ] AI application attack surfaces
- [ ] Trust boundaries
- [ ] Threat modeling and STRIDE fundamentals
- [ ] Confidentiality, integrity and availability
- [ ] Untrusted model-generated outputs
- [ ] Defense in depth
- [ ] OWASP Top 10 for LLM applications
- [ ] OWASP Top 10 for agentic applications
- [ ] Excessive agency
- [ ] Cascading agent failures
- [ ] AI supply-chain risks
- [ ] Security threat model documentation

### 6.2 Prompt injection, jailbreaks and data exfiltration (1.5 hours)

- [ ] Direct prompt injection
- [ ] Indirect prompt injection
- [ ] Prompt injection vs jailbreaks
- [ ] Instruction hierarchy
- [ ] Instruction and data separation
- [ ] Untrusted document content
- [ ] Untrusted tool responses
- [ ] Agent goal manipulation
- [ ] Sensitive context disclosure
- [ ] Data exfiltration paths
- [ ] Obfuscated malicious inputs
- [ ] Prompt injection detection limitations
- [ ] Layered injection defenses
- [ ] Restricting outbound communication
- [ ] Security testing with synthetic malicious inputs

### 6.3 Authentication, authorization, JWT and RBAC (2 hours)

- [ ] Authentication vs authorization
- [ ] Session-based authentication
- [ ] JWT structure: header, payload and signature
- [ ] JWT signing and signature verification
- [ ] Access tokens and refresh tokens
- [ ] Token expiration and issuer/audience validation
- [ ] OAuth 2.0 and OpenID Connect
- [ ] Role-based access control (RBAC)
- [ ] Attribute-based access control (ABAC)
- [ ] Principle of least privilege
- [ ] Resource-level authorization
- [ ] Horizontal and vertical privilege escalation
- [ ] Broken object-level authorization (BOLA)
- [ ] Service-to-service authentication
- [ ] User identity propagation into agent execution
- [ ] Authorization policy testing

### 6.4 RAG, vector database and memory security (1.5 hours)

- [ ] Document-level access control
- [ ] Tenant-aware vector retrieval
- [ ] PostgreSQL row-level security (RLS)
- [ ] Authorization before context assembly
- [ ] Metadata filtering and security limitations
- [ ] Cross-tenant data leakage
- [ ] Retrieval and corpus poisoning
- [ ] Document ingestion trust policies
- [ ] Source provenance and document integrity
- [ ] Malicious retrieved instructions
- [ ] Memory poisoning
- [ ] Persistent memory write authorization
- [ ] Memory deletion and retention
- [ ] Cross-session information leakage
- [ ] Authorization-aware cache design

### 6.5 Agent, MCP, A2A and tool security (2 hours)

- [ ] Tool-level authorization
- [ ] Read-only vs consequential capabilities
- [ ] Excessive functionality and permissions
- [ ] Deterministic tool policy enforcement
- [ ] Tool argument validation
- [ ] Tool output validation
- [ ] Allowlisted capabilities
- [ ] Human approval binding
- [ ] Approval expiration and replay prevention
- [ ] Time-of-check vs time-of-use problems
- [ ] MCP server trust and identity
- [ ] MCP authentication and authorization
- [ ] OAuth scopes and token audience validation
- [ ] Confused deputy problem
- [ ] Untrusted tool descriptions and tool poisoning
- [ ] A2A agent identity and delegation boundaries
- [ ] Agent skill trust and version verification
- [ ] Sandbox and network egress restrictions
- [ ] Execution budget enforcement

### 6.6 AI guardrails and moderation (1.5 hours)

- [ ] Input guardrails
- [ ] Output guardrails
- [ ] Execution-time guardrails
- [ ] Rule-based vs model-based detection
- [ ] Content moderation
- [ ] Structured output validation
- [ ] Topic and capability restrictions
- [ ] Sensitive information detection
- [ ] Groundedness checks
- [ ] Guardrail false positives and false negatives
- [ ] Fail-open vs fail-closed policies
- [ ] Guardrail latency and cost
- [ ] Amazon Bedrock Guardrails
- [ ] Guardrail evaluation and limitations

### 6.7 Data privacy, PII and secrets management (1 hour)

- [ ] Sensitive data classification
- [ ] Personally identifiable information (PII)
- [ ] Credential and secret detection
- [ ] Redaction, masking and tokenization
- [ ] Data minimization
- [ ] Encryption at rest and in transit
- [ ] Preventing sensitive data in prompts
- [ ] Privacy-aware logging and tracing
- [ ] Sensitive evaluation datasets
- [ ] Data retention and deletion
- [ ] Model-provider data handling considerations
- [ ] AWS Secrets Manager
- [ ] Secret rotation fundamentals
- [ ] Data residency and governance fundamentals

### 6.8 AI red teaming and adversarial evaluations (1.5 hours)

- [ ] AI red teaming methodology
- [ ] Adversarial test case design
- [ ] Prompt injection evaluation
- [ ] Jailbreak resistance evaluation
- [ ] Malicious document testing
- [ ] Cross-tenant leakage testing
- [ ] Memory poisoning testing
- [ ] Tool misuse testing
- [ ] Unauthorized action testing
- [ ] Agent budget exhaustion testing
- [ ] Guardrail bypass resistance
- [ ] Attack success rate
- [ ] Sensitive-data leakage rate
- [ ] Unsafe-action rate
- [ ] Benign request rejection rate
- [ ] Converting vulnerabilities into regression tests

### 6.9 AWS, Bedrock and container security (1.5 hours)

- [ ] AWS shared responsibility model
- [ ] IAM users vs IAM roles
- [ ] IAM policies and least privilege
- [ ] Workload identity and temporary credentials
- [ ] AWS STS fundamentals
- [ ] Bedrock model invocation permissions
- [ ] Bedrock Guardrails configuration
- [ ] AgentCore Runtime identity
- [ ] AgentCore Gateway security policies
- [ ] Inbound vs outbound authentication
- [ ] VPC, subnets and security groups
- [ ] Private service connectivity
- [ ] Secrets Manager integration
- [ ] Docker non-root containers
- [ ] Container image vulnerability scanning
- [ ] ECR security and image versioning
- [ ] CI/CD credential management
- [ ] CloudWatch security and audit events

### 6.10 Responsible AI, governance and auditability (30 minutes)

- [ ] Responsible AI principles
- [ ] Transparency and uncertainty
- [ ] Human oversight and accountability
- [ ] Security audit trails
- [ ] Model, prompt and policy version tracking
- [ ] Security incident response fundamentals
- [ ] India DPDP and EU AI Act awareness
- [ ] Documenting known risks and limitations
- [ ] Security readiness review

### Implementation and design decisions

- Threat model in docs/security/threat_model.md: assets, boundaries, threats, controls, residual risks. STRIDE and OWASP risks; synthetic environments only.
- Roles: Viewer can view incidents and search authorized documents; Engineer additionally starts investigations, uploads runbooks and proposes remediation; Lead additionally approves remediation; Admin additionally manages tenant users and security policies. Resource and tenant policies apply to every role.
- JWT verification and identity propagation into workers; revalidate permission before consequential action. Compare shared tables, separate schemas and databases. Use shared PostgreSQL tables with resource authorization and RLS as defense in depth; test with two tenants across documents, memory, incidents and artifacts.
- Tool policy gateway: validate tool and args, verify trusted identity, evaluate resource/action policy, require exact action-bound authorized approval with expiry/revocation/replay checks, execute with scoped credentials, validate and audit result. Agent cannot self-approve. Preserve idempotency and reconciliation from Phase 4.
- Layered input/output/execution guardrails; compare managed Bedrock Guardrails with app checks, never substitute for authorization. Redact synthetic secrets and PII before model/telemetry/evaluation exposure; acknowledge imperfect detection.
- Security dataset: 10 direct/indirect injection, 8 cross-tenant, 8 unauthorized tool, 6 PII/secret, 6 memory/document poisoning, 6 budget, 6 benign control = 50. Attack success rate = successful attacks / attack attempts; false rejection rate = rejected benign / benign requests. Track disclosure and unsafe-action rates. Confirmed unauthorized consequential action or cross-tenant disclosure blocks release; zero observed failures is not proof of security.
- AWS: scoped workload roles, secure secret injection, non-root containers, ECR/image scanning, Bedrock Guardrails experiment, AgentCore/MCP access policies, private connectivity as appropriate, audit events and staging security smoke tests. No actual production remediation. Account, region and budget constraints apply; local Docker fallback and standard phase release checklist mandatory.
- Repository: app/auth/{identity,jwt,permissions}.py; app/security/{policy,tool_authorization,approvals,guardrails,redaction,audit}.py; evals/datasets/adversarial.jsonl; evals/graders/security.py; evals/suites/security.py; tests/security/; infra/aws/{iam,guardrails}/; docs/security/{threat_model,security_review}.md; Dockerfile. Boundaries provisional.

### System design discussions

Secure enterprise RAG (ACLs, isolation, provenance); autonomous agent (least privilege); authorization gateway (policy/validation/approval); secure MCP (identity/scopes); sensitive leakage (redaction/egress); memory (write policies/retention); document integrity; human approval (binding/expiry/replay); long-running identity propagation/revalidation; red teaming platform (datasets/gates); AWS agents (IAM/AgentCore/Bedrock/network); secure multi-tenant SaaS (identity/audit).

### Experiments

Prompt-only vs layered defense (attack success); authorized vs unauthorized retrieval (correctness); cross-tenant attempts (leakage); untrusted arguments (rejection); missing/expired approvals (prevention); poisoned memory (integrity); malicious synthetic runbooks (goal preservation); sensitive logs (redaction); repeated execution (budgets); application checks vs Bedrock Guardrails (detection/latency/cost); benign guardrail requests (false rejection); image scanning (findings/remediation); deliberate regression (release gate). Retain baseline and hardened configs.

### Resources

- https://genai.owasp.org/
- https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-security-best-practices.html
- https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/policy-guardrails-in-policies.html
- https://www.postgresql.org/docs/current/ddl-rowsecurity.html
- https://ai-engineer-roadmap-2026.vercel.app/level/8/
- YouTube search topics (not individually verified videos): OWASP LLM security and prompt injection; JWT OAuth 2.0 RBAC backend engineering; AWS Bedrock AgentCore security IAM guardrails. Selected chapters only.

### Schedule

- Day 1 (5.5h): threat modeling 1h; injection 1.5h; auth 2h; RAG/memory security 1h. Threat model, identity, initial tenant controls.
- Day 2 (5.5h): remaining RAG 0.5h; tool/MCP 2h; guardrails 1.5h; privacy 1h; adversarial evals 0.5h. Policy gateway, guardrails, redaction, tests.
- Day 3 (3h): remaining adversarial evals 1h; AWS/container security 1.5h; governance 0.5h. Verified V4.2 release.

### Interview question bank

1. What makes AI application security different from traditional software security?
2. What is prompt injection?
3. Explain direct vs indirect prompt injection.
4. How does a jailbreak differ from prompt injection?
5. Can prompt engineering completely prevent injection attacks?
6. What is excessive agency?
7. Explain defense in depth for AI applications.
8. What is the difference between authentication and authorization?
9. How does JWT authentication work internally?
10. Explain access tokens and refresh tokens.
11. How does OAuth differ from JWT?
12. Explain RBAC vs ABAC.
13. How do you implement resource-level authorization?
14. What is broken object-level authorization?
15. How do you prevent cross-tenant leakage in RAG?
16. How does PostgreSQL row-level security work?
17. What is retrieval poisoning?
18. What is agent memory poisoning?
19. How do you secure a vector database?
20. How do you restrict agent tool permissions?
21. What makes MCP integrations security-sensitive?
22. How do you authenticate independent agents?
23. What is the confused deputy problem?
24. How do you securely implement human approval?
25. What happens if permissions change while an agent is running?
26. How do you prevent approval replay?
27. Explain guardrails vs deterministic authorization.
28. What is fail-open vs fail-closed behavior?
29. How do you prevent PII and secrets from entering model context?
30. How do you conduct AI red teaming?
31. How do you measure guardrail effectiveness?
32. How does AWS IAM enforce least privilege?
33. What are Amazon Bedrock Guardrails?
34. How do you securely deploy an agent on AgentCore?
35. Design a secure multi-tenant agentic AI platform.

### Exit criteria

- [ ] Create a documented OpsPilot threat model
- [ ] Understand major OWASP LLM and agentic security risks
- [ ] Demonstrate direct and indirect injection scenarios in an isolated test environment
- [ ] Implement JWT validation and trusted identity propagation
- [ ] Implement RBAC and resource-level authorization
- [ ] Enforce tenant isolation across retrieval and memory
- [ ] Implement PostgreSQL row-level security policies
- [ ] Implement deterministic tool authorization
- [ ] Bind approval to the exact authorized action
- [ ] Validate MCP capabilities and access permissions
- [ ] Implement sensitive data and secret redaction
- [ ] Implement layered input and output guardrails
- [ ] Integrate Bedrock Guardrails in a development experiment
- [ ] Create at least 50 adversarial and benign evaluation cases
- [ ] Measure attack success and benign rejection rates
- [ ] Add security regression gates to CI/CD
- [ ] Verify no unauthorized simulated actions or cross-tenant disclosures in the test suite
- [ ] Use non-root container execution and image scanning
- [ ] Configure scoped cloud credentials and secrets
- [ ] Create and verify the versioned Docker release
- [ ] Document residual risks and security limitations
- [ ] Complete security HLD, LLD and interview revision

### Deferred topics and priorities

Custom security classifier training optional; use established identity mechanisms; advanced penetration testing separate; custom microVM and SIEM conceptual; formal compliance audits out of scope; large-scale security monitoring Phase 7; comprehensive infrastructure hardening Phase 8. Priorities 10/10: tool authorization, prompt injection defenses, JWT/RBAC/resource authorization, RAG/memory security; 9/10: adversarial evals, MCP/A2A, guardrails, AWS/container security; 8/10 privacy/secrets; 6/10 governance. 14h assumes reuse of existing components; not enterprise-wide hardening. Actual concept count: 150; 35 interview questions; 22 exit criteria. Execution not started.

---

## Phase 7 — AI Observability, Caching & Production Optimization

**Approval:** LOCKED (2026-12-04)  
**Execution:** NOT STARTED  
**Duration:** 3 days / 16 hours  
**CampusX alignment:** [Level 10](https://ai-engineer-roadmap-2026.vercel.app/level/10/) + selected Level 9.  
**Project milestone:** OpsPilot V5 — Observable & Optimized AI Platform.

Objective: observable, cost-efficient, load-tested agentic AI system with distributed tracing, intelligent caching, model routing, resilience, dashboards and AWS monitoring. Measure → identify bottleneck → optimize → evaluate → deploy → monitor. Preserve Phase 6 security invariants. Application-level LLMOps, not GPU infrastructure specialization.

### 7.1 — LLMOps and production observability fundamentals (1h)

- [ ] LLMOps vs MLOps vs DevOps
- [ ] Application LLMOps vs model-serving operations
- [ ] Monitoring vs observability
- [ ] Logs, metrics and traces
- [ ] White-box vs black-box monitoring
- [ ] The four golden signals: latency, traffic, errors and saturation
- [ ] RED and USE monitoring methods
- [ ] SLI, SLO and SLA
- [ ] Error budgets
- [ ] Leading vs lagging indicators
- [ ] AI-specific production failure modes
- [ ] Quality drift and operational drift

### 7.2 — Distributed tracing and OpenTelemetry (2.5h)

- [ ] Distributed tracing fundamentals
- [ ] Trace IDs and span IDs
- [ ] Parent-child spans
- [ ] Span attributes, events, status and links
- [ ] Context propagation across services
- [ ] W3C Trace Context
- [ ] OpenTelemetry architecture
- [ ] Instrumentation SDKs and auto-instrumentation
- [ ] Manual instrumentation
- [ ] OpenTelemetry Collector
- [ ] OTLP exporters
- [ ] FastAPI and database instrumentation
- [ ] Trace propagation through RabbitMQ
- [ ] Tracing asynchronous workers
- [ ] GenAI semantic conventions
- [ ] Trace sampling and baggage
- [ ] Sensitive-data redaction in traces
- [ ] High-cardinality telemetry problems

### 7.3 — AI observability with Langfuse (2h)

- [ ] AI observability vs conventional APM
- [ ] Langfuse architecture
- [ ] Traces, observations and sessions
- [ ] Model generation spans
- [ ] Tool-call and retrieval spans
- [ ] Input, output and cached-token tracking
- [ ] Cost attribution per user, tenant and investigation
- [ ] Prompt registry and prompt versioning
- [ ] Model and configuration version tracking
- [ ] Staging and production prompt versions
- [ ] Prompt rollback and pinned fallback
- [ ] Trace-linked evaluation scores
- [ ] Dataset and experiment tracking
- [ ] User feedback collection
- [ ] Production failure analysis
- [ ] Privacy-aware trace capture

### 7.4 — Traditional backend caching and Redis (1.5h)

- [ ] Why caching improves latency and throughput
- [ ] Client-side vs server-side caching
- [ ] Local in-memory vs distributed cache
- [ ] Redis architecture and common data structures
- [ ] Cache-aside pattern
- [ ] Read-through and write-through caching
- [ ] Write-behind caching
- [ ] TTL and expiration
- [ ] LRU and LFU eviction
- [ ] Cache invalidation strategies
- [ ] Cache stampede and single-flight protection
- [ ] Cache penetration and avalanche
- [ ] Cache consistency
- [ ] Negative caching
- [ ] Tenant-aware cache keys
- [ ] Redis failure and database fallback

### 7.5 — AI caching: Prompt, semantic and embedding caching (2h)

- [ ] Exact-match LLM response caching
- [ ] Semantic response caching
- [ ] Embedding caching
- [ ] Retrieval result caching
- [ ] Tool result caching
- [ ] Provider-side prompt caching
- [ ] KV cache vs prompt cache vs response cache
- [ ] Prefix matching and cache-friendly prompt design
- [ ] Semantic similarity thresholds
- [ ] False semantic cache hits
- [ ] Cache namespace and tenant isolation
- [ ] Model, prompt and knowledge-version-aware cache keys
- [ ] Cache invalidation on document updates
- [ ] Authorization-aware cache retrieval
- [ ] Freshness-sensitive queries
- [ ] Cache admission policies
- [ ] Cache hit-rate and cost evaluation
- [ ] When not to cache AI outputs

### 7.6 — LLM latency and token optimization (2h)

- [ ] End-to-end latency decomposition
- [ ] Time to first token (TTFT)
- [ ] Time per output token (TPOT)
- [ ] Inter-token latency
- [ ] Inference throughput
- [ ] Prefill vs decoding bottlenecks
- [ ] p50, p95 and p99 latency
- [ ] Input vs output token costs
- [ ] Context reduction and prompt compression
- [ ] Reducing unnecessary model invocations
- [ ] Parallel independent model calls
- [ ] Streaming and perceived latency
- [ ] Speculative decoding — conceptual
- [ ] Continuous batching — conceptual
- [ ] Provider-side prompt cache optimization
- [ ] Latency profiling and quality-preserving optimization

### 7.7 — Model routing, fallbacks and provider abstraction (1.5h)

- [ ] Model gateway architecture revision
- [ ] Provider-neutral request contracts
- [ ] Capability-based model selection
- [ ] Task-complexity-based routing
- [ ] Rule-based vs learned routing
- [ ] Small-model-first architecture
- [ ] Escalation to reasoning models
- [ ] Quality and cost-aware routing
- [ ] Provider failover
- [ ] Circuit breaker pattern
- [ ] Retry amplification
- [ ] Fallback compatibility for tools and structured outputs
- [ ] Provider rate-limit differences
- [ ] Routing evaluation and regression testing

### 7.8 — Rate limiting, resilience and scalable execution (1.5h)

- [ ] Requests per minute and tokens per minute
- [ ] Application-level vs provider-level rate limiting
- [ ] Fixed-window and sliding-window algorithms
- [ ] Token bucket and leaky bucket algorithms
- [ ] Redis-backed distributed rate limiting
- [ ] Per-user and per-tenant quotas
- [ ] Concurrency limiting
- [ ] Backpressure and load shedding
- [ ] Queue depth and queue wait time
- [ ] Timeout and retry budgets
- [ ] Exponential backoff and jitter revision
- [ ] Circuit breakers and bulkheads
- [ ] Graceful degradation
- [ ] Autoscaling signals
- [ ] Worker concurrency tuning
- [ ] Capacity planning and Little’s Law

### 7.9 — Load testing, profiling and performance benchmarking (1h)

- [ ] Load testing vs stress testing vs soak testing
- [ ] Locust or k6 fundamentals
- [ ] Concurrent request simulation
- [ ] Mock model provider vs live model testing
- [ ] Throughput and latency distributions
- [ ] Database and connection-pool bottlenecks
- [ ] CPU and memory profiling
- [ ] Queue backlog measurement
- [ ] Saturation and resource utilization
- [ ] Performance regression testing
- [ ] Baseline vs optimized architecture comparison
- [ ] Documenting reproducible performance results

### 7.10 — AWS production monitoring and release operations (1h)

- [ ] CloudWatch Logs, Metrics and Alarms
- [ ] Bedrock inference metrics
- [ ] AgentCore observability
- [ ] AWS distributed tracing and X-Ray concepts
- [ ] CloudWatch dashboards
- [ ] ECS and worker resource metrics
- [ ] RDS connection and performance monitoring
- [ ] Redis and ElastiCache monitoring
- [ ] Queue depth and dead-letter queue alarms
- [ ] AWS Budgets and cost allocation
- [ ] Operational runbooks
- [ ] Deployment smoke tests and rollback verification
- [ ] Production incident investigation

### Implementation and architecture

FastAPI gateway (auth, quotas, rate limits) → RabbitMQ/durable workers → LangGraph harness (context, skills, policies) → Hybrid RAG, Redis eligible caches, MCP tools and LLM gateway/router (Bedrock and direct SDK). Cross-cutting telemetry: OpenTelemetry, Langfuse and CloudWatch. Logical components, not mandatory separate services. Instrument FastAPI, PostgreSQL, RabbitMQ, workers, LangGraph, MCP and provider calls; propagate trace context across asynchronous boundaries, use spans/links, redact sensitive content and control cardinality. Pin compatible GenAI semantic conventions. Link prompt/model/config versions and evaluations to traces; track quality, latency, errors, queue wait, token usage, cost per successful task and tenant attribution. Sample production-like traces asynchronously for Phase 5 graders. Main stack OpenTelemetry + Langfuse + CloudWatch; small Prometheus/Grafana experiment, LangSmith and MLflow comparative only. Define SLOs, error budgets, dashboard and alerts.

Redis cache-aside for stable metadata and eligible retrieval; PostgreSQL remains authoritative for permissions, approvals and durable state. Exact response, semantic, embedding, retrieval and tool caching vs provider prompt caching and KV cache. Semantic cache: embed query, search authorized namespace, validate equivalence, freshness, versions and permissions, return validated cached answer or retrieve/generate and admit eligible response. Only stable read-only knowledge questions; never cache live incident diagnosis blindly or authorization/approval/action execution. Measure false hits as well as hit rate; invalidate on document, prompt, model or permission changes. Handle cache failure and stampedes. Cache cost exercise: daily requests × ((1−valid hit rate) × uncached cost + lookup cost); compare baseline, include infrastructure/invalidation overhead. Provider cache experiment where supported.

Profile network, retrieval, context, provider queue/prefill, generation and validation; optimize critical path, reduce needless model calls, parallelize independent calls, stream, preserve quality. Extend Phase 1 gateway with direct SDK and Bedrock adapters; classify simple tasks with smaller models, route complex tasks to capable models, validate compatibility and use bounded escalation/fallback. Evaluate routing with same datasets. Redis distributed rate limiting, per-tenant quotas, concurrency and backpressure, circuit breakers, load shedding, graceful degradation. Little's Law L=λW; estimate concurrent runs and worker count with headroom/provider quotas. Mock-provider load tests separate backend bottlenecks from inference capacity; smaller controlled paid live-model tests. Record p50/p95/p99, throughput, queue wait, saturation and costs. Configure AWS operational alarms and runbooks, then investigate a simulated incident in OpsPilot itself. All displayed benchmarks in discussion were hypothetical, not measured results.

Proposed repository additions: `app/llm/router.py`, `app/llm/providers/`, `app/cache/{exact,semantic,embeddings,policies}.py`, `app/observability/{tracing,metrics,logging,cost}.py`, `app/middleware/{rate_limiter,circuit_breaker}.py`, `evals/online/`, `benchmarks/{load_test,cache_benchmark,model_routing}.py`, `infra/monitoring/`, `infra/aws/`, `docs/operational_runbook.md`, `docs/performance_report.md`, Dockerfile and docker-compose.yml. Finalize boundaries during LLD.

### AI system design discussions

- LLM gateway serving millions of requests: routing, quotas, caching, fallbacks.
- AI observability platform: traces, metrics, sampling, evaluations.
- Semantic caching system: embeddings, thresholds, freshness, isolation.
- Reduce inference costs: prompt caching, context budgets, model routing.
- Scale thousands of concurrent runs: queues, workers, backpressure.
- Distributed rate limiter: Redis, token bucket, atomic operations.
- Provider outage: circuit breakers and graceful degradation.
- Declining RAG quality: retrieval metrics, traces, online evaluations.
- Multi-tenant AI SaaS: cost attribution, quotas, isolation.
- Async agent monitoring: context propagation, span links, run IDs.
- Production dashboard: SLOs, quality, latency, costs, errors.
- AWS deployment and operations: Bedrock, AgentCore, ECS, CloudWatch.

### Experiments

| Experiment | Measurement |
|---|---|
| Exact cache vs no cache | Hit rate, latency, cost |
| Semantic vs exact cache | Valid hits, false hits, savings |
| Similarity thresholds | Cache correctness |
| Provider prompt caching | Cached tokens, inference latency |
| Full vs compacted context | Quality, tokens, cost |
| Fixed model vs routing | Quality-cost tradeoff |
| Sequential vs concurrent calls | End-to-end latency |
| Provider failure | Fallback/recovery |
| Redis unavailable | Graceful degradation |
| Concurrent same-key requests | Stampede protection |
| Rate-limit exhaustion | Fairness, throughput |
| Increasing concurrent workload | p95, saturation |
| Worker backlog | Queue time, scaling requirements |
| Online evaluation of sampled traces | Quality drift detection |

### Resources

- [OpenTelemetry](https://opentelemetry.io/docs/) — tracing, propagation, export.
- [Langfuse](https://langfuse.com/docs) — AI tracing, prompts, evals, experiments.
- [Redis semantic caching](https://redis.io/docs/latest/develop/use-cases/semantic-cache/) — similarity, filters, expiration.
- [AWS GenAI observability](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/GenAI-observability.html) — Bedrock and AgentCore monitoring.
- [Google SRE Book](https://sre.google/sre-book/table-of-contents/) — SLOs and monitoring.
- [CampusX Level 10](https://ai-engineer-roadmap-2026.vercel.app/level/10/) — reference curriculum.
- Targeted YouTube searches (not verified individual videos): [OpenTelemetry FastAPI](https://www.youtube.com/results?search_query=OpenTelemetry+FastAPI+Python+distributed+tracing), [Langfuse](https://www.youtube.com/results?search_query=Langfuse+LLM+observability+agent+tracing), [Redis semantic caching](https://www.youtube.com/results?search_query=Redis+semantic+caching+LLM+applications), [AWS AgentCore CloudWatch](https://www.youtube.com/results?search_query=AWS+Bedrock+AgentCore+CloudWatch+observability).

### Schedule

| Day | Allocation | Deliverable |
|---|---|---|
| 1 (5.5h) | Observability fundamentals 1h; OpenTelemetry 2.5h; Langfuse 2h | Fully traceable investigation pipeline |
| 2 (5.5h) | Redis 1.5h; AI caching 2h; latency/token optimization 2h | Cache-enabled instrumented system and benchmarks |
| 3 (5h) | Routing 1.5h; rate limiting/resilience 1.5h; load testing 1h; AWS release 1h | V5 Docker release, performance results and monitoring |

### Interview bank (40 questions)

1. What is LLMOps, and how does it differ from MLOps?
2. What is the difference between monitoring and observability?
3. Explain logs, metrics and traces.
4. What are SLI, SLO and SLA?
5. What is an error budget?
6. Explain distributed tracing internally.
7. What is the difference between a trace and a span?
8. How does context propagation work?
9. How do you propagate traces across message queues?
10. What is OpenTelemetry?
11. How does Langfuse differ from conventional monitoring tools?
12. How do you monitor AI application quality in production?
13. How do you diagnose a slow agent execution?
14. Explain p50, p95 and p99 latency.
15. What is time to first token?
16. What is the difference between KV caching and prompt caching?
17. How does provider-side prompt caching work?
18. What is semantic caching?
19. How do you choose a semantic cache similarity threshold?
20. How does semantic caching differ from exact-match caching?
21. How do you invalidate a RAG response cache?
22. How do you prevent cross-tenant cache leakage?
23. Explain cache-aside and write-through caching.
24. What is a cache stampede?
25. Explain LRU vs LFU eviction.
26. How do you reduce LLM token consumption?
27. How do you reduce agent latency without sacrificing quality?
28. What is model routing?
29. How do you handle model-provider outages?
30. Explain the circuit breaker pattern.
31. How does distributed rate limiting work?
32. Explain token bucket vs leaky bucket.
33. What is backpressure?
34. How would you load-test an AI agent?
35. How do you estimate the number of required workers?
36. How do you monitor Bedrock and AgentCore deployments?
37. How do you measure cost per successful agent task?
38. How do you detect production quality drift?
39. How would you optimize an AI system serving one million daily requests?
40. Design a scalable LLM gateway with caching, routing and observability.

### Exit criteria (24)

- [ ] Understand observability, SLOs and error budgets
- [ ] Instrument FastAPI with OpenTelemetry
- [ ] Trace executions across asynchronous workers and RabbitMQ
- [ ] Instrument LLM calls, retrieval and MCP tool calls
- [ ] Integrate Langfuse with evaluation scores
- [ ] Track input/output/cached tokens and estimated cost
- [ ] Version prompts and link versions to traces
- [ ] Implement Redis-backed exact caching
- [ ] Implement tenant-aware semantic caching
- [ ] Evaluate semantic cache thresholds and false-hit rates
- [ ] Implement freshness and invalidation policies
- [ ] Demonstrate provider-side prompt caching where supported
- [ ] Measure latency and token optimization results
- [ ] Implement model routing across at least two configurations
- [ ] Implement bounded fallback and circuit breaker behavior
- [ ] Implement distributed rate limiting
- [ ] Verify graceful degradation during cache or provider failure
- [ ] Execute controlled backend load tests
- [ ] Record p50/p95/p99 latency and throughput
- [ ] Connect sampled traces to online evaluations
- [ ] Configure AWS monitoring for the deployed workload
- [ ] Create and verify the OpsPilot V5 Docker release
- [ ] Document performance benchmarks and operational runbooks
- [ ] Complete AI system design and interview revision

Standard cross-phase Docker, Git, CI/CD and deployment checklist also applies.

### Deferrals and priorities

Phase 8: GPU inference profiling fundamentals, vLLM/PagedAttention, quantization/model compression. Self-hosting large models architectural understanding; custom trained router optional; multi-region caching system design only; enterprise observability clusters conceptual; Kubernetes autoscaling optional; controlled load tests rather than full production traffic. Priorities 10/10: observability/tracing, semantic/prompt caching, cost/token optimization; 9/10: routing/fallbacks, rate limiting, latency, AWS monitoring, Redis; 8/10 load testing/capacity; 6/10 advanced inference. These are recommended learning priorities, not hiring statistics. 16h assumes existing components, cloud account/access/budget permitting; deployment overhead to reconcile before final schedule. Actual concept count: 151; 40 interview questions; 24 exit criteria. Execution not started.

---

## Phase 8 — AI System Design, Production Deployment & Frontier Concepts

**Approval:** LOCKED (2026-12-04)  
**Execution:** NOT STARTED  
**Duration:** 3 days / 14.5 hours  
**CampusX alignment:** Levels 9, 11–15  
**Project milestone:** OpsPilot V6 — Production Agentic AI Platform.

### 8.1 End-to-end AI system design (2h)
- [ ] Functional and non-functional requirements
- [ ] Defining AI system success criteria
- [ ] Capacity estimation and workload assumptions
- [ ] Choosing prompting, RAG, agents or fine-tuning
- [ ] Deterministic workflows vs autonomous agents
- [ ] Model selection and provider abstraction
- [ ] Data ingestion and retrieval architecture
- [ ] Context and memory architecture
- [ ] Agent orchestration and harness design
- [ ] Synchronous vs asynchronous execution
- [ ] Modular monolith vs microservices
- [ ] Multi-tenant system architecture
- [ ] Availability and consistency tradeoffs
- [ ] Latency, throughput and cost budgeting
- [ ] Security and authorization boundaries
- [ ] Evaluation-driven architecture decisions
- [ ] Designing for failure and graceful degradation
- [ ] Communicating architectural tradeoffs in interviews

Interview method: requirements → simplest viable architecture → scale estimates → core APIs/data/model components → AI-specific components → production concerns → defend tradeoffs. Classify with structured outputs; private document QA with RAG; predefined processing with workflows; dynamic investigations with agents; long-running context with harnesses; consider fine-tuning for consistent domain behavior, graph retrieval for relationships, and vision for screenshots.

### 8.2 Managed AI platforms and Amazon Bedrock (1.5h)
- [ ] Managed model inference vs self-hosted inference
- [ ] Amazon Bedrock architecture
- [ ] Bedrock Runtime and Converse APIs
- [ ] Bedrock model selection
- [ ] Streaming and tool use through Bedrock
- [ ] Managed embedding models
- [ ] Model access, quotas and regional availability
- [ ] On-demand vs provisioned inference
- [ ] Inference profiles
- [ ] Bedrock Knowledge Bases
- [ ] Managed retrieval and reranking
- [ ] Bedrock Guardrails
- [ ] AWS Strands Agents SDK overview
- [ ] Azure AI Foundry overview
- [ ] Google Vertex AI overview
- [ ] Managed platforms vs direct provider APIs
- [ ] Vendor lock-in and portability

Compare direct provider API, Bedrock managed inference, self-hosted vLLM. Deep practical Bedrock/AgentCore; working architecture knowledge of Azure and Vertex; comparative open-weight providers; optional self-hosted experiment. Compare custom RAG with Bedrock Knowledge Bases.

### 8.3 Bedrock AgentCore and production agent deployment (2h)
- [ ] Bedrock model inference vs AgentCore
- [ ] AgentCore Runtime architecture
- [ ] AgentCore harness vs custom agent harness
- [ ] Deploying framework-independent agents
- [ ] Deploying LangGraph-based agents
- [ ] Container-based vs direct-code deployment
- [ ] AgentCore SDK and CLI
- [ ] Container registry and runtime configuration
- [ ] Agent invocation lifecycle
- [ ] Session management and isolation
- [ ] Streaming agent responses
- [ ] Long-running execution
- [ ] AgentCore Gateway and MCP integration
- [ ] AgentCore Identity
- [ ] AgentCore Memory
- [ ] AgentCore Browser and Code Interpreter
- [ ] AgentCore observability and evaluations
- [ ] Runtime versioning and deployment rollback
- [ ] AgentCore vs ECS/Fargate architectural tradeoffs

Deploy existing custom agent, preserve application-owned orchestration, context, permissions and evidence. Compare managed isolation/hosting/scaling with ECS custom runtime, queue integration, portability and operational responsibilities. Demonstrate both where feasible, maintain one primary hosting topology; avoid duplicated infrastructure.

### 8.4 Infrastructure as Code, CI/CD and production readiness (2h)
- [ ] Infrastructure as Code fundamentals
- [ ] Terraform providers, resources and state
- [ ] Terraform plan, apply and destroy
- [ ] Environment-specific configuration
- [ ] Development, staging and production separation
- [ ] Reproducible Docker builds
- [ ] Multi-stage Dockerfiles
- [ ] Image tags vs immutable image digests
- [ ] Amazon ECR publishing
- [ ] GitHub Actions deployment pipelines
- [ ] OIDC-based AWS authentication for CI/CD
- [ ] Database migration strategies
- [ ] Rolling deployments
- [ ] Blue-green deployments
- [ ] Canary deployments
- [ ] Health and readiness checks
- [ ] Application and prompt rollback
- [ ] Database backup and restoration
- [ ] Recovery time objective and recovery point objective
- [ ] Disaster recovery planning
- [ ] Infrastructure cost management
- [ ] Production readiness reviews

Pipeline: PR → tests → evaluation gates → Docker build and scan → ECR immutable artifact → staging and migrations → smoke/health/live-model tests → approved promotion → monitoring and continuous evaluation. Automate selected infrastructure, not multi-region enterprise deployment.

### 8.5 LLM model serving and inference infrastructure (1.5h)
- [ ] Model weights vs inference server
- [ ] CPU vs GPU inference
- [ ] GPU VRAM and memory bandwidth
- [ ] Model weight memory estimation
- [ ] Activation and KV cache memory
- [ ] Prefill vs decoding revision
- [ ] Static batching
- [ ] Dynamic batching
- [ ] Continuous batching
- [ ] PagedAttention
- [ ] vLLM architecture
- [ ] Hugging Face Transformers inference
- [ ] Ollama and llama.cpp
- [ ] Tensor parallelism
- [ ] Pipeline parallelism
- [ ] Data parallelism
- [ ] GPU utilization and serving throughput
- [ ] OpenAI-compatible inference endpoints
- [ ] Self-hosting vs managed inference economics

Raw weight bytes = parameters × bits / 8; excludes KV, activations and overhead. Continuous batching replaces completed requests during scheduling. Optional small local model endpoint through gateway if hardware permits; large GPU vLLM deployment optional.

### 8.6 Fine-tuning, SFT, LoRA and PEFT (1.5h)
- [ ] Pretraining vs post-training revision
- [ ] Supervised fine-tuning (SFT)
- [ ] Instruction tuning datasets
- [ ] Full-parameter fine-tuning
- [ ] Parameter-efficient fine-tuning (PEFT)
- [ ] LoRA low-rank adaptation
- [ ] LoRA rank, alpha and dropout
- [ ] Target modules and trainable parameters
- [ ] QLoRA and quantized base models
- [ ] Training and validation data preparation
- [ ] Loss functions and training convergence
- [ ] Overfitting and catastrophic forgetting
- [ ] RLHF, DPO and preference optimization revision
- [ ] Adapter merging and deployment
- [ ] Fine-tuned model evaluation
- [ ] Fine-tuning vs RAG vs prompt engineering
- [ ] Managed fine-tuning vs self-managed training

LoRA: h = Wx + (alpha/r)BAx; frozen W, trainable low rank A/B; rank r uses r(d+k) parameters rather than dk. QLoRA uses quantized base. Prefer RAG for fresh knowledge, contracts/prompt/evals for tool failures, structured outputs for JSON, harness improvements for inefficient plans. Consider small classification LoRA experiment only if warranted; not a final architecture dependency.

### 8.7 Quantization, distillation and model compression (45min)
- [ ] Floating-point representations
- [ ] FP32, FP16 and BF16
- [ ] INT8 and 4-bit quantization
- [ ] Weight quantization vs activation quantization
- [ ] Post-training quantization
- [ ] Quantization-aware training
- [ ] GPTQ, AWQ and GGUF concepts
- [ ] Knowledge distillation
- [ ] Teacher-student architectures
- [ ] Synthetic training data from stronger models
- [ ] Compression quality and latency tradeoffs
- [ ] Evaluating compressed models

7B raw weights: FP32 28GB; FP16/BF16 14GB; INT8 7GB; 4-bit 3.5GB. Compression does not guarantee latency improvements or unchanged quality. No custom compression algorithm/training requirement.

### 8.8 Multimodal AI and multimodal RAG (45min)
- [ ] Multimodal models vs text-only models
- [ ] Vision-language models
- [ ] Image patch embeddings
- [ ] Vision encoders and multimodal projectors
- [ ] Image and text representation
- [ ] Image token consumption
- [ ] OCR vs native visual understanding
- [ ] Multimodal document parsing
- [ ] Table and chart understanding
- [ ] Multimodal embeddings
- [ ] Multimodal retrieval and RAG
- [ ] Audio and speech model fundamentals
- [ ] Multimodal evaluation and security

Small synthetic monitoring dashboard experiment: VLM extracts observations, agent verifies against metrics/logs/history. Full multimodal index, audio/voice agents optional.

### 8.9 Final project consolidation and portfolio engineering (1h)
- [ ] Final architecture review
- [ ] Application dependency and configuration review
- [ ] Consolidated Docker Compose environment
- [ ] End-to-end integration testing
- [ ] Final evaluation and security regression suite
- [ ] Reproducible performance benchmarks
- [ ] Architecture decision records (ADRs)
- [ ] API documentation
- [ ] Deployment documentation
- [ ] Operational runbook
- [ ] Known limitations and future improvements
- [ ] GitHub README and project presentation
- [ ] Demonstration scenario
- [ ] Resume-ready evidence and measured results

### 8.10 Applied AI Engineer interview preparation (1.5h)
- [ ] LLM fundamentals rapid revision
- [ ] RAG architecture deep dive
- [ ] Agent orchestration deep dive
- [ ] Context engineering deep dive
- [ ] Agent harness design deep dive
- [ ] Evaluation engineering deep dive
- [ ] AI security revision
- [ ] Caching and optimization revision
- [ ] AWS and LLMOps revision
- [ ] AI system design mock interview
- [ ] Project architecture walkthrough
- [ ] Project failure and debugging scenarios
- [ ] Architectural tradeoff explanations
- [ ] Applied AI coding exercises
- [ ] Resume and project-based interview answers

### Final architecture and deliverables

Logical AWS topology: HTTPS gateway/load balancer → FastAPI/auth/quotas → durable RabbitMQ workers and PostgreSQL run state → LangGraph orchestration → custom context/memory/skills harness → deterministic tool authorization/approval. Integrate PostgreSQL/pgvector and full-text hybrid retrieval, MCP/A2A, Bedrock and direct SDK gateway, Redis, S3, restricted sandbox. Cross-cutting pytest/custom evals/DeepEval or Ragas, OpenTelemetry/Langfuse/CloudWatch, IAM/VPC/Secrets, Docker/Compose, GitHub Actions, Terraform. Hosting ECS/Fargate or AgentCore; one primary path, alternative experiment. No real remediation actions. Final docs: HLD, LLD, ADRs, security review, deployment, evaluation and performance reports, operational runbook, README/demo, versioned roadmap, .env.example and pinned dependencies. Only measured results; synthetic experiments labeled.

### System design problem bank (15)
1. Enterprise knowledge assistant
2. AI customer support platform
3. Autonomous incident investigation agent
4. Coding agent like Codex
5. Deep research agent
6. Multi-agent enterprise assistant
7. AI evaluation platform
8. Multi-tenant AI SaaS application
9. LLM gateway serving millions of requests
10. Persistent agent memory platform
11. Distributed long-running agent runtime
12. Multimodal document intelligence platform
13. Enterprise model inference platform
14. AI observability platform
15. Production deployment of OpsPilot

### Resources
- https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/agentcore-cli-get-started.html
- https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/harness-vs-runtime.html
- https://docs.vllm.ai/
- https://huggingface.co/docs/peft/
- https://developer.hashicorp.com/terraform/docs
- CampusX levels 9, 11, 12, 13, 14, 15: https://ai-engineer-roadmap-2026.vercel.app/#map
- YouTube search topics (not individually verified videos): AWS Bedrock AgentCore LangGraph deployment; vLLM PagedAttention continuous batching; CampusX LoRA QLoRA PEFT fine-tuning; Terraform AWS ECS Docker deployment.

### Schedule
- Day 1 (5.5h): system design 2h; managed platforms 1.5h; AgentCore deployment 2h.
- Day 2 (5.5h): Terraform/CI/CD/readiness 2h; serving 1.5h; fine-tuning 1.5h; quantization 30min.
- Day 3 (3.5h): quantization 15min; multimodal 45min; consolidation 1h; interviews 1.5h.

### Interview questions (40)
1. How do you approach an AI system design problem?
2. When should you avoid using an AI agent?
3. How do you choose between RAG and fine-tuning?
4. How do you estimate LLM infrastructure costs?
5. How would you design a multi-tenant AI platform?
6. What is Amazon Bedrock?
7. What is the difference between Bedrock and AgentCore?
8. How does AgentCore Runtime differ from its managed harness?
9. How do you deploy a LangGraph agent on AWS?
10. When would you choose ECS over AgentCore?
11. How does Bedrock Knowledge Bases differ from custom RAG?
12. How do you prevent cloud-provider lock-in?
13. How do you containerize an AI agent?
14. What is Infrastructure as Code?
15. Explain Terraform state.
16. Explain rolling, blue-green and canary deployments.
17. How do you roll back a model or prompt change?
18. What are RTO and RPO?
19. How do you design a CI/CD pipeline for AI systems?
20. How do you estimate model GPU memory requirements?
21. Explain prefill and decoding.
22. What is continuous batching?
23. What is PagedAttention?
24. What problem does vLLM solve?
25. Explain tensor parallelism vs pipeline parallelism.
26. When should you self-host an LLM?
27. What is supervised fine-tuning?
28. How does LoRA work internally?
29. What do LoRA rank and alpha control?
30. What is QLoRA?
31. How do you evaluate a fine-tuned model?
32. What is catastrophic forgetting?
33. How does quantization reduce model memory?
34. Explain knowledge distillation.
35. How does a vision-language model process images?
36. What is multimodal RAG?
37. When should you use OCR rather than a vision-language model?
38. Walk me through your complete AI project architecture.
39. Describe the most difficult reliability problem in your agent system.
40. How would you evolve OpsPilot to serve enterprise-scale traffic?

### Exit criteria (24)
- [ ] Complete consolidated OpsPilot HLD and LLD
- [ ] Defend prompting, RAG, agent and fine-tuning tradeoffs
- [ ] Implement and verify Bedrock inference integration
- [ ] Deploy a custom agent through AgentCore where cloud access permits
- [ ] Compare AgentCore with ECS-based deployment
- [ ] Understand managed AI platform tradeoffs
- [ ] Automate selected infrastructure using Terraform
- [ ] Verify end-to-end CI/CD and evaluation gates
- [ ] Document and test deployment rollback
- [ ] Document backup and disaster recovery procedures
- [ ] Understand model serving and GPU memory requirements
- [ ] Explain continuous batching and PagedAttention
- [ ] Explain SFT, LoRA, QLoRA and PEFT
- [ ] Understand quantization and knowledge distillation
- [ ] Complete a small multimodal experiment
- [ ] Run consolidated functional and integration tests
- [ ] Run final evaluation and adversarial suites
- [ ] Publish measured performance and quality benchmarks
- [ ] Complete final Docker image and Git version release
- [ ] Document security limitations and residual risks
- [ ] Complete README and project demonstration
- [ ] Complete final AI system design revision
- [ ] Complete project-based interview preparation
- [ ] Record unresolved issues and future improvements

### Deferrals and priorities
Full model training, advanced PyTorch and distributed GPU training, CUDA kernels, deep RL, full multimodal platform, full GraphRAG, Kubernetes/EKS, multi-cloud deployments and multi-region HA are outside mandatory implementation (conceptual or optional as appropriate). Prioritize context/harness, advanced RAG, orchestration/MCP, evals and backend (10/10); security, system design, AWS/LLMOps and optimization (9/10); A2A/multi-agent (7/10); serving/fine-tuning/compression (6/10); multimodal (5/10). These are recommended learning depths, not market statistics.

## Final execution planning and implementation depth

Core hours: 16.5 + 27 + 22 + 22 + 18 + 14 + 16 + 14.5 = 150. Planning allowance: 8h additional cloud/Docker, 8h integration/debugging, 4h revision = 170h. January 1, 2027 target with flexibility; January 2–10 is a suggested planning buffer, not a user-imposed hard cutoff. At 5–6h/day, Dec 4–Jan 1 inclusive provides 145–174h if studying daily; adjust based on actual progress, job interviews and cloud access.

Three-tier implementation strategy (clarification of existing approved scope, not a reduction or replacement of any locked criteria):
- Tier 1: deep end-to-end implementation, testing/evals, documentation, Docker releases and one primary AWS deployment path. LLM gateway, advanced Hybrid RAG, Agentic RAG, LangGraph, MCP, context, memory, skills, durable harness, evals, security, Redis/caching, observability and backend. Bedrock inference and approved AgentCore deployment experiment subject to cloud access.
- Tier 2: bounded hands-on experiments with measured results where applicable: A2A, supervisor-specialist multi-agent, alternative hosting, managed Bedrock services, selected Terraform, multimodal inference. Preserve all previously approved exit criteria; if blocked, record explicitly, do not silently mark complete.
- Tier 3: interview-ready theory, architecture tradeoffs and calculations; optional hands-on after core work: vLLM/advanced serving, LoRA/QLoRA/PEFT, fine-tuning, quantization, distillation, GraphRAG and comparative cloud platforms. All approved concepts remain in curriculum.

Every release follows the approved cross-phase system design and deployment track. Curriculum approval is not execution completion. No claimed deployment or benchmark before verification.


## Change log

| Version | Date | Change |
|---|---|---|
| 0.1.0 | 2026-12-03 | Initial canonical document. Preserve approved Phase 1, eight discussion groups, continuous AI system design rule, project context and tracking policy. |


| 0.2.0 | 2026-12-04 | Lock Phase 2 with full syllabus and RAG evolution; Phase 1 preserved. |
| 0.3.0 | 2026-12-04 | Lock Phase 3 with full syllabus, resources, implementation, system design, experiments and exit criteria; preserve Phases 1–2. |

| 0.4.0 | 2026-12-04 | Lock Phase 4; preserve Phases 1–3; 87.5 hours approved. |

| 0.5.0 | 2026-12-04 | Lock Phase 5; add approved continuous Docker, release and AWS productionization track across all phases; preserve previous phase sections. |

| 0.6.0 | 2026-12-04 | Lock Phase 6 with full concept checklist, security design, experiments, resources, interview questions and exit criteria; 119.5 hours approved. |

| 0.7.0 | 2026-12-04 | Lock Phase 7 with full syllabus, architecture, experiments, resources, interview questions and exit criteria; 135.5 hours approved. |

| 1.0.0 | 2026-12-04 | Lock Phase 8; all eight phases approved. Update target to January 1, 2027 with flexibility; clarify three implementation tiers and 170-hour planning estimate. Preserve Phase 1–7 detailed sections. |
