# Local Knowledge Assistant

A local-first, hybrid AI document assistant that lets a user upload PDF, TXT, and Markdown files, search their content semantically, and ask questions with answers grounded in the uploaded sources.

## Project status

**Status:** Planning and specification approved; implementation has not started.

This repository is being built as a portfolio-grade software engineering project. The first release prioritizes a reliable document-ingestion and retrieval pipeline, grounded answers, clear source citations, tests, and reproducible deployment.

## Product principles

- **Local-first:** document extraction, embeddings, vector search, and default generation run locally.
- **Explicit hybrid mode:** cloud inference is optional and must be deliberately selected. The application must disclose what context will leave the machine before sending it.
- **Grounded answers:** answer from retrieved document passages, cite the source, and say when the available material does not support an answer.
- **Inspectable engineering:** processing status, errors, logs, tests, and evaluation results should be visible and reproducible.
- **Incremental delivery:** implement and validate one vertical slice at a time; do not generate the whole application in one shot.

## Approved initial stack

| Layer | Choice |
|---|---|
| Frontend | React + TypeScript + Vite |
| Backend | Python 3.12 + FastAPI |
| Metadata and application data | PostgreSQL |
| Vector search | ChromaDB |
| Original files | Local filesystem, behind a storage abstraction |
| Embeddings | Ollama with `nomic-embed-text` |
| Default generation | Local Ollama model, selected after benchmarking |
| Optional cloud generation | Provider adapter; provider to be selected later |
| Tests | pytest, FastAPI TestClient, Vitest |
| Quality | Ruff; formatting/lint rules to be pinned in the implementation phase |
| Local deployment | Docker Compose |

## Repository documentation

- [`PROJECT.md`](PROJECT.md) — problem, users, goals, scope, and success criteria.
- [`REQUIREMENTS.md`](REQUIREMENTS.md) — functional and non-functional requirements.
- [`ARCHITECTURE.md`](ARCHITECTURE.md) — components, data flow, storage, and failure handling.
- [`TECH_STACK.md`](TECH_STACK.md) — technology choices and alternatives.
- [`ROADMAP.md`](ROADMAP.md) — implementation phases and exit criteria.
- [`TASKS.md`](TASKS.md) — actionable engineering backlog.
- [`DECISIONS.md`](DECISIONS.md) — accepted decisions and open decisions.
- [`AI_WORKFLOW.md`](AI_WORKFLOW.md) — collaboration workflow for ChatGPT, Claude, Ollama, and the project owner.

## Development environment

The current development environment has been verified by the project owner:

- Python 3.12.16 in a Conda environment named `knowledge-assistant`.
- Ollama installed and responding locally.
- `nomic-embed-text` installed and returning 768-dimensional embeddings.
- Python packages FastAPI, Uvicorn, ChromaDB, PyMuPDF, Ollama SDK, python-dotenv, and Pydantic installed in the `knowledge-assistant` environment.

Activate the environment before running project commands:

```bash
conda activate knowledge-assistant
cd ~/projects/local-knowledge-assistant
```

The application has not yet been implemented, so there is no application run command at this stage. Dependency versions and a reproducible lock/requirements file will be committed during the environment-baseline task.

## Target repository layout

```text
local-knowledge-assistant/
├── app/
│   ├── api/                 # FastAPI routes and request/response schemas
│   ├── core/                # Configuration, logging, shared dependencies
│   ├── services/            # Ingestion, chunking, embeddings, retrieval, RAG
│   ├── db/                  # PostgreSQL and Chroma adapters
│   └── workers/             # Background document-processing worker
├── frontend/                # React + TypeScript + Vite application
├── data/
│   ├── uploads/             # Local source files; never commit
│   └── chroma/              # Local Chroma persistence; never commit
├── tests/
│   ├── unit/
│   ├── integration/
│   └── evaluation/
├── docs/                    # Optional detailed design notes added later
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
└── [project documentation files]
```

The layout is a target, not a claim that all directories or modules already exist.

## Privacy warning

Do not commit `.env`, API keys, uploaded documents, Chroma persistence data, database dumps, or user chat data. Cloud inference must remain opt-in and must send only the minimum required context.
