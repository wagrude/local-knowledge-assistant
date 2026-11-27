# Engineering Backlog

Use the statuses `TODO`, `IN_PROGRESS`, `BLOCKED`, and `DONE`. A task is complete only when its acceptance criteria and tests are satisfied. Do not mark a task done because code was generated.

## Milestone M0 — Specification and repository hygiene

| ID | Priority | Task | Acceptance criteria | Status |
|---|---|---|---|---|
| DOC-01 | P0 | Add and review all project Markdown documents | Documents agree on scope, stack, privacy, architecture, and exclusions | TODO |
| DOC-02 | P0 | Review documents with Claude | Review findings recorded; accepted changes reflected in docs | TODO |
| ENV-01 | P0 | Pin direct Python dependencies | Reproducible install works in Python 3.12 clean environment | TODO |
| ENV-02 | P0 | Add `.env.example` and verify `.gitignore` | No secrets, uploads, Chroma data, or DB data tracked | TODO |
| ENV-03 | P1 | Add lint/test commands | Ruff and pytest can be run consistently | TODO |

## Milestone M1 — Application skeleton

| ID | Priority | Task | Acceptance criteria | Status |
|---|---|---|---|---|
| BE-01 | P0 | Create FastAPI app factory and health route | API starts and health route returns expected status | TODO |
| BE-02 | P0 | Add configuration and structured logging | Settings load from environment; secrets and document text are not logged | TODO |
| DB-01 | P0 | Configure PostgreSQL and migrations | Schema can be created/upgraded from a clean database | TODO |
| DB-02 | P0 | Configure ChromaDB adapter | Persistent collection created with cosine distance and model metadata | TODO |
| TEST-01 | P0 | Establish pytest and API test scaffolding | Test suite runs from documented command | TODO |

## Milestone M2 — Document management and extraction

| ID | Priority | Task | Acceptance criteria | Status |
|---|---|---|---|---|
| DOCS-01 | P0 | Implement safe upload validation | Unsupported, oversized, or unreadable files are rejected with useful errors | TODO |
| DOCS-02 | P0 | Store original files using generated IDs | User filename cannot cause path traversal or overwrite another file | TODO |
| DOCS-03 | P0 | Implement SHA-256 duplicate detection | Same bytes uploaded twice are detected within the library | TODO |
| DOCS-04 | P0 | Implement page-aware PDF extraction | Text and correct page numbers are returned for text-based PDF fixtures | TODO |
| DOCS-05 | P0 | Implement TXT extraction | Decoding errors are handled; source offsets/line metadata retained where feasible | TODO |
| DOCS-06 | P0 | Implement Markdown extraction | Text and heading context retained where feasible | TODO |
| DOCS-07 | P0 | Implement document list and deletion lifecycle | Source file, DB metadata, and vectors are removed; partial cleanup is retryable | TODO |
| TEST-02 | P0 | Add extraction and upload tests | Fixtures cover valid, empty, malformed, duplicate, and unsupported files | TODO |

## Milestone M3 — Ingestion and embedding

| ID | Priority | Task | Acceptance criteria | Status |
|---|---|---|---|---|
| JOB-01 | P0 | Add persistent ingestion-job records | Job stage, status, attempts, and error category persist in PostgreSQL | TODO |
| JOB-02 | P0 | Implement separate worker process | Worker claims and processes queued jobs independently of API requests | TODO |
| CHUNK-01 | P0 | Implement configurable chunking | Size/overlap configurable; source metadata preserved; boundary tests pass | TODO |
| EMB-01 | P0 | Implement Ollama embedding adapter | Batch text produces expected vector dimensions; provider errors handled | TODO |
| VEC-01 | P0 | Upsert deterministic vectors into ChromaDB | Repeated job execution does not create duplicate chunks | TODO |
| JOB-03 | P0 | Implement retry/idempotency | Interrupted/retried job reaches consistent indexed state | TODO |

## Milestone M4 — Retrieval and evaluation

| ID | Priority | Task | Acceptance criteria | Status |
|---|---|---|---|---|
| RET-01 | P0 | Implement question embedding and top-5 retrieval | Returns chunk text, distance, and source metadata | TODO |
| RET-02 | P0 | Build retrieval evaluation dataset | Questions map to expected supporting documents/chunks | TODO |
| RET-03 | P1 | Measure and tune chunking/top-k | Decisions are supported by recorded evaluation results | TODO |
| RET-04 | P1 | Calibrate insufficient-evidence behavior | Threshold/abstention behavior tested against supported and unsupported queries | TODO |

## Milestone M5 — RAG generation

| ID | Priority | Task | Acceptance criteria | Status |
|---|---|---|---|---|
| LLM-01 | P0 | Benchmark local generation candidates | Model selected using grounded-answer, abstention, citation, latency, and memory results | TODO |
| LLM-02 | P0 | Implement local generation adapter | Uses Ollama with bounded evidence context and handles unavailable model | TODO |
| RAG-01 | P0 | Implement evidence-grounded prompt and response contract | Model is instructed to use supplied evidence and distinguish unknowns | TODO |
| RAG-02 | P0 | Implement citation assembly | Citations resolve only to retrieved chunks and correct source locations | TODO |
| RAG-03 | P0 | Add answer-grounding evaluation | Supported and unsupported test cases produce acceptable behavior | TODO |

## Milestone M6 — Web UI and conversations

| ID | Priority | Task | Acceptance criteria | Status |
|---|---|---|---|---|
| FE-01 | P0 | Set up React + TypeScript + Vite | Frontend builds and runs with configured API base URL | TODO |
| FE-02 | P0 | Build document library and upload UI | Status, errors, and document metadata are visible | TODO |
| FE-03 | P0 | Build chat UI | User can ask a question and see an answer | TODO |
| FE-04 | P0 | Render citations/source details | PDF pages and text-file location metadata are visible | TODO |
| CHAT-01 | P1 | Persist conversations/messages | Threads and messages survive application restart | TODO |
| FE-05 | P0 | Add local/cloud mode selector and disclosure | Cloud cannot be called without explicit selection and disclosure | TODO |
| TEST-03 | P1 | Add frontend tests | Key upload, status, chat, and citation interactions are tested | TODO |

## Milestone M7 — Hybrid inference and release

| ID | Priority | Task | Acceptance criteria | Status |
|---|---|---|---|---|
| CLOUD-01 | P1 | Select cloud provider | Selection documented with cost, privacy, and API requirements | TODO |
| CLOUD-02 | P1 | Implement provider adapter | Common interface; secrets remain server-side; failures are explicit | TODO |
| CLOUD-03 | P0 | Test privacy-mode boundaries | No silent cloud fallback; only necessary context is sent | TODO |
| OPS-01 | P0 | Add Docker Compose | App, DB, vector store, and worker start with documented command | TODO |
| OPS-02 | P0 | Add setup and troubleshooting documentation | Fresh setup can be followed by another developer | TODO |
| OPS-03 | P1 | Add demo dataset and screenshots | Demo contains no private documents or secrets | TODO |
| RELEASE-01 | P0 | Run full tests and document evaluation results | Tests pass; retrieval/answer metrics and limitations are reported | TODO |

## Working agreement

- A task should be small enough to review and test independently.
- Claude may propose changes, but the project owner approves architectural changes.
- Ollama-generated code is untrusted until reviewed and tested.
- Keep pull requests/commits focused on one task or cohesive set of tasks.
- Update this backlog when scope or status changes.
