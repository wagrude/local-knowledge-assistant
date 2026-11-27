# AI-Assisted Engineering Workflow

## 1. Roles

### ChatGPT — project mentor and planning partner

Use ChatGPT to:

- clarify the user problem and expected behavior;
- break goals into small tasks and acceptance criteria;
- explain concepts and trade-offs in plain language;
- maintain continuity with the project documentation;
- identify missing requirements and contradictions;
- help interpret test results and decide the next task.

ChatGPT should not automatically write every implementation module. Code generation is delegated to Claude or Ollama unless the project owner explicitly requests code from ChatGPT.

### Claude Free — senior engineer and reviewer

Use Claude for:

- reviewing requirements and architecture documents;
- challenging design choices and identifying missing failure cases;
- implementing a difficult or cohesive module when delegated;
- reviewing Ollama-generated code;
- diagnosing complex bugs from minimal reproducible examples;
- reviewing tests, edge cases, and performance risks.

Claude Free is used manually through its supported interface. Do not assume unlimited usage, persistent repository access, or Claude Code access on the Free plan. Keep tasks focused and provide only the relevant files and documentation.

### Ollama — local junior developer and local inference runtime

Use Ollama for:

- implementing small, well-specified modules;
- generating boilerplate and straightforward tests;
- explaining local code;
- simple refactoring and documentation drafts;
- running the application's local embedding and generation models.

Ollama output is untrusted until it is reviewed, run, and tested. The coding model and the application's document-answering model may be different models; choose them for their respective tasks.

### Project owner — final decision-maker

The owner:

- approves requirements and architecture;
- runs commands and verifies results;
- understands each module at the responsibility/interface level;
- reviews test failures and makes final merge decisions;
- owns credentials, local documents, and privacy choices.

## 2. Standard feature workflow

1. **Define:** ChatGPT helps convert the idea into a task with scope and acceptance criteria.
2. **Design:** Claude reviews the design and points out missing cases. The owner approves the design.
3. **Delegate:** Give Ollama a small implementation task with the approved interfaces, relevant documentation, and test expectations. Use Claude for complex modules where its reasoning is more valuable.
4. **Inspect:** Review the diff. Check that only intended files changed and no dependencies or architecture were added without approval.
5. **Test:** Run unit and integration tests locally. Do not trust generated claims that tests pass; inspect actual output.
6. **Review:** Ask Claude to review the implementation and tests, especially for persistence, concurrency, security, and failure handling.
7. **Accept:** The owner accepts or requests changes. Commit only tested, understood changes.
8. **Record:** Update `TASKS.md` and decision/documentation files when behavior or architecture changes.

## 3. Prompt contract for implementation tasks

Every coding task given to Claude or Ollama should include:

- project context and the relevant document excerpts;
- the exact task and explicit non-goals;
- files/modules it may change;
- existing interfaces and technology constraints;
- acceptance criteria;
- required tests and edge cases;
- instruction not to add dependencies or change architecture without asking;
- expected output: summary, changed files, commands to run, and known limitations.

## 4. Review checklist

- Does the implementation meet the requirement and acceptance criteria?
- Does it follow documented architecture and boundaries?
- Are errors and invalid inputs handled?
- Are retries and duplicate operations safe where applicable?
- Are source metadata and citations preserved?
- Are secrets and document contents kept out of logs and Git?
- Are tests meaningful and do they actually pass?
- Are dependencies justified and declared directly?
- Is the code understandable enough for the owner to explain its module responsibility and data flow?

## 5. Context management

- Keep the Markdown documents as the source of truth.
- Provide Claude/Ollama only the relevant files, not an entire repository dump for every task.
- After a major milestone, create a short progress summary with completed tasks, changed decisions, current test status, and next task.
- Do not let an AI-generated summary override actual code, test output, or accepted architecture decisions.

## 6. Git discipline

- Work on a focused branch for a feature or milestone.
- Inspect `git diff` before staging.
- Never commit `.env`, API keys, private documents, local database files, or Chroma persistence.
- Use meaningful commit messages.
- Keep generated code changes small enough to review.

## 7. Non-negotiable rule

AI tools accelerate implementation; they do not own correctness. The project owner accepts code only after inspecting its behavior and verifying tests.
