# Architecture Decision Record (ADR) Log

This file records why important choices were made. Change a decision by adding a new entry; do not silently rewrite history.

## Accepted decisions

### ADR-001 — Build a portfolio-grade local knowledge assistant

**Status:** Accepted

**Decision:** Build a portfolio-grade application rather than a throwaway tutorial or a production SaaS platform.

**Reason:** The project should demonstrate product thinking and engineering quality: reliable ingestion, retrieval, grounded answers, citations, testing, and deployment.

### ADR-002 — Local-first with explicit hybrid inference

**Status:** Accepted

**Decision:** Local Ollama inference is the default. Cloud inference is optional and requires an explicit user choice and disclosure.

**Reason:** Local use avoids mandatory API costs and keeps private documents on the machine by default. Hybrid capability can improve answer quality when the user knowingly chooses it.

**Consequence:** No silent provider fallback. Cloud requests send only the question and retrieved passages needed for the answer, not full source files by default.

### ADR-003 — React + TypeScript + Vite frontend

**Status:** Accepted

**Decision:** Use React, TypeScript, and Vite for the web interface.

**Reason:** Provides a conventional typed frontend without introducing SSR/full-stack framework complexity.

### ADR-004 — Python + FastAPI backend

**Status:** Accepted

**Decision:** Use Python 3.12 and FastAPI.

**Reason:** Fits the local AI ecosystem and provides typed HTTP APIs.

### ADR-005 — PostgreSQL for application data and ChromaDB for vectors

**Status:** Accepted

**Decision:** Use PostgreSQL for document/job/conversation metadata and ChromaDB for vector search.

**Reason:** The data has relational lifecycle and integrity needs, while embeddings need vector similarity search. Keeping responsibilities separate is explicit and understandable.

### ADR-006 — Store source files on local filesystem behind an abstraction

**Status:** Accepted

**Decision:** Store original documents on local disk using generated internal IDs. Access them through a storage interface.

**Reason:** Simple local operation and a future path to object storage without coupling business logic to filesystem paths.

### ADR-007 — Ollama and nomic-embed-text for initial embeddings

**Status:** Accepted for initial baseline

**Decision:** Use Ollama `nomic-embed-text` to embed document chunks and questions.

**Reason:** It is already running in the owner's environment and has successfully returned 768-dimensional embeddings.

**Consequence:** Record the embedding model identifier. Re-embedding is required if the model changes; do not mix incompatible vector spaces.

### ADR-008 — Benchmark the generation model before selection

**Status:** Accepted

**Decision:** Do not choose a generation model solely because it is installed or performs well at coding. Benchmark candidates on grounded question answering, abstention, citations, latency, and memory.

**Reason:** Coding quality and document-answering quality are different tasks.

### ADR-009 — Modular monolith before microservices

**Status:** Accepted

**Decision:** Keep one backend application with modular services and adapters. Use a separate worker process for ingestion, but do not split the product into microservices.

**Reason:** The current scale and learning goal do not justify distributed service complexity.

### ADR-010 — PostgreSQL-backed worker jobs initially

**Status:** Accepted

**Decision:** Use a persistent job table and a separate worker process for document ingestion. Reconsider Redis only after measured need.

**Reason:** Processing must survive API restarts and expose status/retry state, without introducing Redis before it is necessary.

### ADR-011 — No OCR in the first release

**Status:** Accepted for first release

**Decision:** Support text-based PDFs and detect/report scanned or empty PDFs. Defer OCR.

**Reason:** OCR introduces additional dependencies and quality evaluation; it is not required to validate the initial RAG product.

### ADR-012 — Single-user local application initially

**Status:** Accepted for first release

**Decision:** Do not implement multi-user authentication or team workspaces initially.

**Reason:** The application is first intended for one local user. Keep document ownership boundaries clear enough to enable future isolation.

### ADR-013 — Top-5 cosine retrieval baseline

**Status:** Accepted as initial baseline

**Decision:** Begin with ChromaDB cosine retrieval and top-k 5.

**Reason:** A simple baseline is measurable and easy to debug. Tune only after evaluation.

### ADR-014 — Grounded answers with traceable citations and abstention

**Status:** Accepted

**Decision:** Answers must be based on retrieved passages, cite actual retrieved sources, and abstain when evidence is insufficient.

**Reason:** Trustworthiness is a core product behavior, not a cosmetic feature.

## Open decisions — resolve during the relevant milestone

| ID | Open decision | When to resolve |
|---|---|---|
| OPEN-01 | Which local generation model is best for grounded Q&A on the owner's hardware? | Before RAG generation milestone |
| OPEN-02 | Which cloud provider, if any, should be supported first? | Before hybrid inference milestone |
| OPEN-03 | Exact maximum upload size and batch count | Before upload endpoint is finalized |
| OPEN-04 | SQLAlchemy/ORM and migration implementation details | During persistence skeleton |
| OPEN-05 | Exact token-counting/chunking implementation | During chunking milestone |
| OPEN-06 | Retrieval score threshold and evaluation targets | After retrieval benchmark exists |
| OPEN-07 | Whether conversation persistence is included in the first UI release or immediately after it | Before chat schema/UI implementation |
| OPEN-08 | Exact frontend component library and visual design system | During frontend setup |

## Change process

For every proposed architecture change, record: context, options considered, decision, reason, consequences, and the milestone in which it takes effect. Update `ARCHITECTURE.md`, `TECH_STACK.md`, `REQUIREMENTS.md`, and `TASKS.md` when a decision changes their content.
