# Development Roadmap

## Delivery approach

Build the application as small vertical slices. Each phase must have working behavior, tests, and a clear exit condition before the next phase begins. The roadmap is outcome-based; dates and estimates will be added after the first implementation baseline.

## Phase 0 — Project specification and environment baseline

**Status:** Documentation being established.

- Approve project scope and architecture.
- Commit project Markdown documentation.
- Verify Python 3.12 and Ollama environment.
- Create reproducible dependency manifest and `.env.example`.
- Establish Git conventions and test/lint commands.

**Exit criteria:** documentation reviewed by Claude; clean baseline commit; environment setup reproducible from instructions.

## Phase 1 — Backend and persistence skeleton

- Define configuration and logging.
- Set up FastAPI application and health endpoint.
- Configure PostgreSQL schema and migrations.
- Configure ChromaDB persistence and collection settings.
- Define storage, embedding, and generation provider interfaces.
- Add unit-test and API-test scaffolding.

**Exit criteria:** application starts locally; health checks report dependency status; database migrations run; tests execute from a clean environment.

## Phase 2 — Document upload and extraction

- Implement safe upload validation and filesystem storage.
- Add document metadata and SHA-256 duplicate detection.
- Extract PDF text page by page.
- Extract TXT and Markdown text while retaining source-location metadata.
- Detect unsupported/scanned/empty PDF content and report it clearly.
- Add document listing and deletion lifecycle.

**Exit criteria:** valid samples of all three formats can be uploaded, inspected, listed, and deleted; invalid files fail safely; tests verify metadata and duplicate behavior.

## Phase 3 — Durable ingestion, chunking, and embeddings

- Add PostgreSQL-backed ingestion job records and a separate worker process.
- Implement configurable chunking with initial 800-token/100-token-overlap target.
- Preserve document and source-location metadata per chunk.
- Generate embeddings through Ollama `nomic-embed-text`.
- Upsert deterministic chunk IDs into ChromaDB.
- Add retry and idempotency handling.

**Exit criteria:** uploaded documents reach indexed status; job state survives API restart; retry does not create duplicate vectors; worker failures are visible and recoverable.

## Phase 4 — Semantic retrieval

- Embed a question with the same embedding model.
- Query ChromaDB using cosine distance and initial top-k of 5.
- Return relevant chunk text and citation metadata.
- Build a small retrieval evaluation dataset.
- Measure retrieval quality and latency; tune chunk size/top-k/threshold from evidence.

**Exit criteria:** semantic retrieval returns expected supporting passages on the evaluation set; no arbitrary threshold is used without measurement.

## Phase 5 — Grounded RAG answers

- Benchmark local generation candidates.
- Implement local generation provider.
- Construct evidence-grounded prompts.
- Implement insufficient-evidence abstention.
- Assemble citations only from retrieved chunks.
- Add answer-generation and citation tests.

**Exit criteria:** application answers supported questions with traceable citations and abstains on unsupported questions in the evaluation set.

## Phase 6 — Web application and conversations

- Build React + TypeScript + Vite application.
- Implement document library and upload status UI.
- Implement chat/conversation interface.
- Display citations and source metadata.
- Persist conversations/messages if retained in MVP scope.
- Add provider-mode selector and cloud disclosure UX.

**Exit criteria:** user can upload, wait for indexing, ask a question, read a cited answer, and inspect source details through the web UI.

## Phase 7 — Hybrid inference and hardening

- Add one cloud generation adapter after selecting a provider.
- Enforce explicit opt-in and minimum-context disclosure.
- Add provider failure handling with no silent fallback.
- Improve input validation, logging, deletion recovery, and resource limits.
- Add integration/evaluation tests and frontend tests.

**Exit criteria:** local mode works without cloud credentials; cloud mode works only after explicit selection; privacy behavior is tested and documented.

## Phase 8 — Portfolio release

- Add Dockerfiles and Docker Compose.
- Add clean setup instructions and `.env.example`.
- Add screenshots/demo data that contain no private material.
- Publish architecture diagram and design decisions.
- Report measured evaluation results and known limitations.
- Run a final dependency/security/configuration review.

**Exit criteria:** another developer can follow the README to run the app; tests pass; demo works; known limitations and measured performance are documented.

## Deferred follow-ups

OCR, multi-user authentication, collections/workspaces, reranking, hybrid search, Redis queue, additional file types, and hosted deployment are separate future milestones. They are not prerequisites for the first portfolio release.
