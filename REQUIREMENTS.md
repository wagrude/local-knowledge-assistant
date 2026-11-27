# Product and Engineering Requirements

## 1. Scope

This document defines the first portfolio release of Local Knowledge Assistant. Requirements are labelled **MUST**, **SHOULD**, or **LATER**.

## 2. Functional requirements

### Document management

- **FR-001 — Supported formats (MUST):** accept PDF, TXT, and Markdown (`.md`) files.
- **FR-002 — Validation (MUST):** validate extension, detected content type where practical, file readability, and configurable upload-size limit before processing.
- **FR-003 — Safe filenames (MUST):** generate internal storage identifiers; never use an untrusted filename directly as a filesystem path.
- **FR-004 — Upload status (MUST):** expose queued, processing, indexed, and failed states with a user-readable failure reason.
- **FR-005 — Duplicate detection (MUST):** calculate a SHA-256 content hash and detect duplicate content in the single-user library.
- **FR-006 — Delete document (MUST):** delete document metadata, source file, and associated vector records. The operation must be retryable and must not silently leave stale searchable chunks.
- **FR-007 — Document listing (MUST):** show filename, type, upload time, processing status, and indexing/error information.
- **FR-008 — OCR (LATER):** detect image-only/scanned PDFs and explain that OCR is unsupported in the first release. Do not silently index an empty document.

### Ingestion and indexing

- **FR-009 — PDF extraction (MUST):** extract text page by page and retain page numbers.
- **FR-010 — TXT extraction (MUST):** decode text safely, detect decoding failures, and retain line or character offsets where feasible.
- **FR-011 — Markdown extraction (MUST):** extract text while retaining heading/section context where feasible.
- **FR-012 — Normalization (MUST):** normalize whitespace and empty content without destroying meaningful paragraph or heading boundaries.
- **FR-013 — Chunking (MUST):** split extracted content into bounded chunks with configurable size and overlap. Initial tuning target: approximately 800 tokens per chunk and 100 tokens overlap; validate with evaluation data.
- **FR-014 — Chunk metadata (MUST):** retain document ID, chunk ID/index, filename, file type, and source location (PDF page; Markdown heading; TXT line/character range where available).
- **FR-015 — Embeddings (MUST):** generate vector embeddings using Ollama `nomic-embed-text` by default.
- **FR-016 — Idempotent indexing (MUST):** retries must not create duplicate chunk/vector records for the same document version.
- **FR-017 — Processing failures (MUST):** record stage, safe error message, and retry eligibility for ingestion failures.

### Retrieval and answering

- **FR-018 — Semantic retrieval (MUST):** embed the user's question and retrieve the initial top 5 relevant chunks using ChromaDB cosine distance.
- **FR-019 — Retrieval metadata (MUST):** return the chunk text and source metadata needed to construct citations.
- **FR-020 — Grounded generation (MUST):** provide retrieved passages to the selected generation model and instruct it to answer only from that context.
- **FR-021 — Abstention (MUST):** when retrieved evidence is missing or insufficient, return a clear “not found in your documents” style response rather than inventing an answer.
- **FR-022 — Citations (MUST):** show filename and PDF page number for PDF sources; show the best available heading or line/character location for TXT and Markdown.
- **FR-023 — Citation traceability (MUST):** each citation must reference a chunk actually retrieved for that answer.
- **FR-024 — Retrieval controls (SHOULD):** keep top-k and similarity settings configurable. Calibrate any minimum relevance threshold using the evaluation set rather than hard-coding an arbitrary value.
- **FR-025 — Reranking (LATER):** add a reranker only if evaluation shows a meaningful retrieval-quality problem.
- **FR-026 — Hybrid search (LATER):** consider lexical + vector retrieval after measuring baseline semantic retrieval.

### Conversations and interface

- **FR-027 — Web application (MUST):** provide a React + TypeScript web interface.
- **FR-028 — Upload interface (MUST):** allow supported files to be uploaded and show their processing states.
- **FR-029 — Ask questions (MUST):** allow the user to submit a question against the indexed local library.
- **FR-030 — Answer display (MUST):** display the answer and its source citations.
- **FR-031 — Conversation persistence (SHOULD):** persist conversation threads and messages in PostgreSQL for the single local user.
- **FR-032 — Citation inspection (SHOULD):** allow a user to inspect source details and, where possible, open the relevant page or source file.
- **FR-033 — Multiple users (LATER):** accounts, access control between users, and shared workspaces are not part of the first release.

### Inference and privacy

- **FR-034 — Local default (MUST):** local Ollama inference is the default generation route.
- **FR-035 — Explicit cloud opt-in (MUST):** cloud inference must never be invoked silently. The user must select it and be informed that selected prompt/context data leaves the machine.
- **FR-036 — Minimum disclosure (MUST):** send only the question and the retrieved passages needed for the selected answer; do not upload entire source files by default.
- **FR-037 — Provider abstraction (SHOULD):** define a common generation-provider interface so local and cloud generation can be selected without rewriting the RAG pipeline.
- **FR-038 — Secrets (MUST):** cloud API keys must be supplied through environment variables or a local secret mechanism, never committed to source control or stored in plaintext application tables.
- **FR-039 — Provider failure (MUST):** report provider unavailability clearly and do not silently switch from local to cloud or cloud to local if that would violate the user's privacy choice.

## 3. Non-functional requirements

- **NFR-001 — Privacy:** local mode must keep document content, embeddings, questions, and generated answers on the local machine, except for calls explicitly required to the local Ollama service.
- **NFR-002 — Security:** validate uploads, prevent path traversal, keep secrets out of logs, and do not execute uploaded content.
- **NFR-003 — Reliability:** ingestion jobs must expose their status and be safe to retry.
- **NFR-004 — Consistency:** document deletion must clean up relational metadata, source files, and vector records; partial failures must be detectable and retryable.
- **NFR-005 — Maintainability:** separate API routes, business services, provider adapters, and persistence adapters.
- **NFR-006 — Testability:** core extraction, chunking, embedding orchestration, retrieval, and citation assembly must be testable independently of the web UI.
- **NFR-007 — Observability:** log key processing stages, durations, counts, and failure categories without logging full document text, secrets, or unnecessary personal data.
- **NFR-008 — Reproducibility:** pin project dependencies and document the local setup and Docker Compose procedure.
- **NFR-009 — Responsiveness:** long document processing must not block normal API request handling; it must run as background work.
- **NFR-010 — Accessibility/usability:** provide clear loading, empty, success, and error states; do not rely only on color to communicate status.

## 4. Initial limits to determine through testing

The following values are intentionally not fixed until baseline testing:

- Maximum upload size and maximum number of files per batch.
- Maximum extracted characters/tokens per document.
- Concurrent ingestion job count.
- Target p50/p95 upload-processing and question-answer latency.
- Minimum retrieval relevance threshold.
- Evaluation-set quality thresholds.

Set conservative configurable defaults during implementation and document the measured hardware baseline.

## 5. Out of scope for first release

OCR, DOCX/PPTX, browser search, fine-tuning, autonomous external actions, multi-user authentication, public cloud hosting, advanced reranking, and hybrid lexical/vector search.
