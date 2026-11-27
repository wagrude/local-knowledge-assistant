# Technology Stack and Rationale

## 1. Approved stack

| Area | Technology | Role | Status |
|---|---|---|---|
| Frontend | React | UI components and state-driven interface | Approved |
| Frontend language | TypeScript | Types for components and API contracts | Approved |
| Frontend tooling | Vite | Development server and frontend build | Approved |
| Backend | Python 3.12 | Application and AI orchestration | Approved |
| API framework | FastAPI | HTTP API and validation integration | Approved |
| Metadata database | PostgreSQL | Documents, jobs, conversations, messages | Approved |
| Vector database | ChromaDB | Embedding storage and similarity search | Approved |
| File storage | Local filesystem | Original uploaded files | Approved |
| Embedding runtime | Ollama | Local embedding endpoint | Approved |
| Embedding model | `nomic-embed-text` | 768-dimensional vectors in current environment | Approved for initial baseline |
| Generation runtime | Ollama | Default local generation | Approved |
| Generation model | To be benchmarked | Answer generation | Open decision |
| Cloud generation | Provider adapter | Optional explicitly selected cloud mode | Architecture approved; vendor open |
| PDF extraction | PyMuPDF | Page-aware PDF text extraction | Approved |
| Tests | pytest | Python unit/integration tests | Approved |
| API tests | FastAPI TestClient | Route and API behavior tests | Approved |
| Frontend tests | Vitest | Frontend unit/component tests | Approved |
| Code quality | Ruff | Python linting/formatting | Proposed; pin configuration during setup |
| Packaging/deployment | Docker + Docker Compose | Reproducible local services | Approved |

## 2. Why this stack

- **React + TypeScript + Vite:** provides a practical web interface with typed API integration without introducing a full-stack framework before the backend contract is stable.
- **FastAPI:** integrates naturally with Python AI libraries and supports typed request/response schemas.
- **PostgreSQL:** stores relational application state, lifecycle records, conversations, and durable worker jobs.
- **ChromaDB:** provides a focused vector-search layer for document chunks.
- **Filesystem:** avoids putting large original files into relational rows; storage access will be behind an interface so object storage can be considered later.
- **Ollama:** supports local model inference without requiring paid API usage for the default path.
- **PyMuPDF:** gives page-aware extraction needed for PDF citations.

## 3. Model strategy

### Embeddings

Use `nomic-embed-text` as the initial embedding model. The project owner's local Ollama environment has already returned 768-dimensional vectors from this model.

Store the embedding model identifier and version/configuration with index metadata. If the embedding model changes, vectors must be re-embedded; do not mix vectors of different models/dimensions in the same collection.

### Generation

Do not assume that the strongest coding model is the best document-answering model. Benchmark installed candidates (currently `devstral-small-2` and `qwen3-coder:30b`) on a fixed set of document questions. If neither produces sufficiently grounded answers at acceptable latency/memory use, test an instruction-following model that fits the available hardware.

The model-selection benchmark should assess:

- correct answers supported by supplied passages;
- refusal/abstention when evidence is absent;
- citation/source adherence;
- instruction following and structured output reliability;
- latency and memory use on the owner's machine.

### Cloud generation

The provider vendor is deliberately not selected yet. Implement a provider interface first. Select a vendor only after the local RAG path and privacy behavior are working and the user has a concrete reason to use cloud inference.

## 4. Supporting libraries to evaluate during implementation

These are not all installation commitments; choose and pin only when the related milestone is reached:

- PostgreSQL driver and migration tooling (for example, `psycopg` plus Alembic).
- SQLAlchemy 2.x or another explicit persistence approach.
- HTTP client for provider adapters (Ollama SDK already installed; `httpx` is available transitively but should be declared directly if application code imports it).
- Frontend API client and schema strategy.
- Token counting utility compatible with the selected embedding/chunking strategy.

Do not let transitive dependencies become undeclared direct dependencies.

## 5. Deliberately not selected now

- MongoDB: not needed for this relational metadata and conversation workload.
- Redis: not required for the first worker implementation; revisit if measured throughput, scheduling, or retry requirements justify a dedicated queue.
- LangChain/LangGraph: not required for the first RAG pipeline. Start with transparent Python services and add a framework only if it solves a demonstrated orchestration problem.
- Pinecone/Weaviate: ChromaDB is sufficient for the local first release.
- Next.js: Vite + React is enough for the chosen frontend; no need to add SSR complexity.
- OCR package: deferred until scanned-PDF support is approved.
