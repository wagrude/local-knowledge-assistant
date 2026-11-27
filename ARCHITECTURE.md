# System Architecture

## 1. Architectural style

A modular monolith with clear service and adapter boundaries is the preferred first architecture. The frontend is a separate React application; the backend is a FastAPI application. Do not split into microservices for the first release.

## 2. High-level components

```text
┌──────────────────────────────────────┐
│ React + TypeScript + Vite Frontend   │
│ Uploads | Library | Chat | Citations │
└───────────────────┬──────────────────┘
                    │ HTTP / JSON
┌───────────────────▼──────────────────┐
│ FastAPI Backend                      │
│ Routes | Schemas | Auth boundary     │
├──────────────────────────────────────┤
│ Application Services                 │
│ Documents | Ingestion | Retrieval    │
│ Conversations | Answer Generation    │
├──────────────────────────────────────┤
│ Adapters                             │
│ PostgreSQL | Chroma | File Storage   │
│ Ollama | Optional Cloud Provider     │
└──────────────────────────────────────┘
                    ▲
                    │ persisted job records / status
┌───────────────────┴──────────────────┐
│ Background Worker                    │
│ Extract → Normalize → Chunk          │
│ → Embed → Upsert vectors → Complete  │
└──────────────────────────────────────┘
```

## 3. Component responsibilities

### Frontend

- Upload PDF, TXT, and Markdown files.
- Display document list and processing status.
- Provide conversation and question interface.
- Render answer citations and source metadata.
- Show the currently selected inference mode and any cloud-disclosure warning.
- Never call Ollama or databases directly; communicate with FastAPI.

### FastAPI API layer

- Validate request data and return consistent response schemas.
- Expose document, job-status, conversation, and question endpoints.
- Enforce upload validation and inference-mode selection.
- Delegate business logic to application services rather than embedding it in route handlers.

### Application services

- **Document service:** upload lifecycle, duplicate checks, listing, and deletion orchestration.
- **Extraction service:** PDF/TXT/Markdown parsing and source-location metadata.
- **Chunking service:** bounded chunk creation and overlap.
- **Embedding service:** Ollama embedding calls and embedding-model metadata.
- **Indexing service:** Chroma upsert/delete and idempotency.
- **Retrieval service:** question embedding and top-k vector search.
- **Answer service:** prompt construction, provider selection, answer generation, abstention behavior, and citation assembly.
- **Conversation service:** persist threads and messages.

### Persistence adapters

- **PostgreSQL:** document records, content hashes, ingestion jobs, conversations, messages, and application settings that are safe to persist.
- **ChromaDB:** chunk embeddings plus identifiers and filterable metadata.
- **Filesystem:** original uploaded files and, if required, normalized extraction artifacts. Use generated IDs for paths.
- **Ollama:** local embedding and local generation endpoints.
- **Cloud provider adapter:** optional generation provider; only invoked after explicit opt-in.

## 4. Document ingestion flow

1. Client submits a file to FastAPI.
2. API validates extension, file size, content type where practical, and readability constraints.
3. Backend streams/copies the file into controlled local storage under a generated document ID.
4. Backend calculates SHA-256 and checks for duplicate content in the single-user library.
5. Backend creates a document record and queued ingestion job in PostgreSQL.
6. Background worker claims the job and marks the document as processing.
7. Extractor reads the document. PDF extraction runs page by page; Markdown extraction retains heading context where feasible; TXT extraction records line/character positions where feasible.
8. Extracted text is normalized and checked for empty or unsupported content.
9. Chunker creates bounded chunks, initially targeting about 800 tokens with about 100 tokens overlap. These values are configurable and subject to evaluation.
10. Embedding service calls Ollama `nomic-embed-text`.
11. Indexing service upserts chunks and metadata into ChromaDB using deterministic IDs based on document version and chunk index.
12. Worker marks the document indexed and job completed.
13. If a stage fails, the job records a safe error category and retry state. A retry must be idempotent.

### Worker strategy

For the first release, use a separate worker process and a PostgreSQL-backed job table. This avoids requiring Redis before the core pipeline is proven and gives jobs persisted status across API restarts. Keep the job interface replaceable so a Redis-backed queue can be introduced later if measured throughput or scheduling needs justify it.

Do not rely on in-process FastAPI background tasks for the durable ingestion pipeline.

## 5. Question-answering flow

1. Frontend submits a question, conversation ID (if available), and explicit inference-mode selection.
2. Backend validates the selected mode. Local is the default.
3. Retrieval service embeds the question using the same embedding model used for indexing.
4. ChromaDB returns the initial top 5 chunks using cosine distance (lower distance means more similar).
5. Retrieval service filters or abstains based on a threshold calibrated from evaluation data; do not invent a threshold before testing.
6. Answer service builds a bounded prompt containing the question and retrieved passages with source IDs/metadata.
7. Selected generation provider produces an answer constrained to the supplied evidence.
8. Citation assembler maps cited source IDs back to retrieved chunks and validated document metadata.
9. Backend persists the user question, answer, provider mode, and citations if conversation persistence is enabled.
10. Frontend renders answer, citations, and a clear insufficient-evidence response when needed.

## 6. Local and cloud inference boundary

- Local Ollama is the default.
- Cloud inference is an explicit user selection, not a fallback.
- Before a cloud request, the UI must state that the question and retrieved text passages will be sent to the selected provider.
- Only the minimum retrieved context required for the answer is sent; source files are not uploaded wholesale by default.
- Provider credentials come from environment configuration and must not be returned to the frontend or written to logs.
- Provider failures must not cause an unannounced switch to another provider.
- Provider implementations sit behind a common interface (for example, `generate(request) -> response`).

## 7. Data model (initial logical entities)

- **Document:** ID, original filename, generated storage key, file type, SHA-256, size, status, created/updated timestamps, error summary, embedding-model name/version.
- **IngestionJob:** ID, document ID, status, attempt count, current stage, timestamps, safe error category/details.
- **Chunk:** canonical chunk ID, document ID, chunk index, text, source location metadata, content hash. The authoritative vector copy is in Chroma; relational storage may retain chunk metadata if needed for integrity and citation resolution.
- **Conversation:** ID, title, created/updated timestamps.
- **Message:** ID, conversation ID, role, content, provider mode, timestamps, citation references.

The concrete SQL schema and ORM choice are implementation tasks and must be reviewed before migrations are committed.

## 8. IDs, idempotency, and deletion

- Use generated UUIDs for documents, conversations, jobs, and messages.
- Use deterministic vector IDs for a document version and chunk index.
- Use SHA-256 over file bytes for duplicate detection within the single-user library.
- Indexing retries must upsert the same vector IDs rather than append duplicates.
- Deletion spans PostgreSQL, filesystem, and ChromaDB, which cannot share one transaction. Use a deletion state (for example, `deleting`), perform cleanup idempotently, and mark deletion complete only after cleanup succeeds. Failed cleanup must be visible and retryable.

## 9. Failure handling

| Failure | Expected behavior |
|---|---|
| Ollama unavailable during embedding | Mark job failed/retryable; retain source file and status; do not mark indexed. |
| Embedding fails partway | Retry idempotently; upsert deterministic IDs; clean incomplete vectors if necessary. |
| Unsupported or empty document | Mark failed with a clear reason; do not create searchable empty chunks. |
| Duplicate upload | Return the existing document or a clear duplicate result; do not index it twice. |
| User deletes while indexing | Mark cancellation/deletion requested; worker checks state before writing vectors; cleanup is retryable. |
| Chroma unavailable | Keep job recoverable; do not claim indexing succeeded. |
| Generation provider unavailable | Return an explicit error; do not silently change privacy mode/provider. |
| No relevant evidence | Abstain with a clear explanation and no unsupported answer. |

## 10. Security and privacy boundaries

- Treat uploaded documents as untrusted data, not executable instructions.
- Never execute code or macros from documents.
- Sanitize displayed filenames and escape rendered content.
- Prevent path traversal by using generated storage keys.
- Restrict CORS to configured frontend origins.
- Do not log full document contents, API keys, or full sensitive prompts by default.
- Keep upload data, Chroma persistence, database data, and `.env` out of Git.
- Cloud mode requires visible, explicit opt-in and minimum-context disclosure.

## 11. Architectural exclusions

No microservices, Kubernetes, distributed deployment, multi-tenant authorization, OCR, reranker, or advanced hybrid search in the initial release. Add complexity only when a concrete measured requirement justifies it.
