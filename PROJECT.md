# Project Definition — Local Knowledge Assistant

## 1. Summary

Local Knowledge Assistant is a local-first, hybrid web application for querying a user's own documents. A user uploads PDF, TXT, or Markdown files, the system extracts and indexes their text, and the user asks natural-language questions. The system retrieves relevant passages and produces an answer with source citations.

## 2. Problem statement

Useful information is often scattered across lecture notes, manuals, technical documentation, and personal files. Keyword search can miss relevant passages when the wording of a question differs from the wording in a document. Reading multiple documents manually is slow, and a generic language model may invent details or answer without evidence.

The application addresses this by combining semantic retrieval with grounded language-model generation and traceable citations.

## 3. Target user and initial usage

**Initial user:** one individual using the application on their own machine.

**Primary scenario:** upload a collection of study or technical documents, ask a question, receive a concise answer supported by snippets and source locations, and open the cited source document to verify the answer.

Multi-user accounts, public sharing, and team workspaces are outside the first release.

## 4. Product goals

1. Ingest PDF, TXT, and Markdown documents reliably.
2. Preserve enough source metadata to cite PDF page numbers and text-file locations.
3. Search semantically rather than relying only on exact keyword overlap.
4. Generate answers grounded in retrieved passages.
5. Clearly communicate when source material is insufficient.
6. Keep the default processing and inference path local.
7. Offer cloud inference only as an explicit, informed opt-in.
8. Provide a clean web interface for uploads, processing status, conversations, and citations.
9. Demonstrate professional engineering practices: tests, error handling, observability, evaluation, and reproducible deployment.

## 5. Non-goals for the first release

- OCR for scanned/image-only PDFs.
- Multi-user authentication, roles, or team collaboration.
- Public document sharing or a hosted SaaS service.
- Training or fine-tuning foundation models.
- Autonomous agents that can take external actions.
- Web search or unrestricted internet retrieval.
- Advanced reranking or hybrid keyword/vector retrieval in the first retrieval implementation.
- Support for arbitrary file types such as DOCX, PPTX, HTML, or images.

These can be reconsidered after the first release is stable.

## 6. Product experience

A successful first-release flow:

1. The user opens the web application.
2. The user uploads one or more supported documents.
3. The application validates each file and creates a processing record.
4. A background worker extracts text, creates chunks, generates embeddings, and stores vectors and metadata.
5. The UI shows queued, processing, indexed, or failed status.
6. The user opens or creates a conversation and asks a question.
7. The system retrieves relevant chunks from the user's indexed documents.
8. The selected inference provider generates an answer using those chunks as context.
9. The UI displays the answer and citations (filename plus page number for PDF; available section/line information for text files).
10. The user can inspect a citation and delete a document when it is no longer needed.

## 7. Success criteria

The project is considered ready for a portfolio demonstration when:

- PDF, TXT, and Markdown uploads work for valid text-based files.
- Unsupported or unreadable files fail with a clear status and useful error.
- Duplicate content is detected within the single-user library.
- A document can be indexed, searched, queried, and deleted without leaving orphaned vector records.
- Answers include citations that resolve to the correct source metadata.
- When retrieval finds no adequate supporting material, the system abstains instead of fabricating an answer.
- Core backend logic has unit and integration tests.
- A small, versioned evaluation set reports retrieval and answer-grounding results.
- The application can be started locally using documented Docker Compose instructions.
- No private document, API key, or local database data is accidentally committed to Git.

Specific latency, file-size, and quality thresholds will be set after measuring the baseline on the development machine; they must not be invented before measurement.

## 8. Constraints and assumptions

- The owner currently develops on Linux.
- Python 3.12 is the project Python baseline.
- Ollama is available locally.
- `nomic-embed-text` currently produces 768-dimensional embeddings in the owner's environment.
- The generation model has not yet been selected; candidate models will be benchmarked on a small, fixed question set.
- The initial application is a single-user local installation, but its internal boundaries should avoid hard-coding assumptions that make later multi-user support impossible.
