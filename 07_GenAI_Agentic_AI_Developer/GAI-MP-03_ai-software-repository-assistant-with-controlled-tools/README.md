# AI Software Repository Assistant with Controlled Tools

A portfolio implementation for the fictional BlueOak Software Engineering team. It helps a developer understand a repository, find code, inspect dependencies, discover tests and draft a patch proposal without granting the model unrestricted execution or write access.

## Workflow

`User request → LangChain classification/tool interface → LangGraph classify → retrieve → plan → inspect → validate → synthesize`. LangGraph stores the repository snapshot SHA in state and pauses before any proposed change can be applied. The MCP server is a separate stdio process; the MCP client discovers its read-only tools. Repository chunks are stored locally in SQLite using deterministic feature-hash vectors, so retrieval needs no paid embedding API. The model never receives a shell tool.

## Quick start

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
uvicorn src.api.app:app --reload
```

Set `REPOSITORY_ROOT` to the local repository to inspect. `OPENAI_API_KEY` is optional: without it, deterministic offline classification and proposal templates are used. API endpoints: `POST /assistant/tasks`, `POST /assistant/tasks/{thread_id}/review`, and `GET /health`. The demo `X-Actor-Role` header accepts developer, maintainer or reviewer; it is a role simulation, not production authentication.

## Controlled tools

- Read-only: `index_repository`, `list_files`, `search_code`, `semantic_search_code`, `read_file`, `inspect_dependencies`, `discover_tests`.
- Controlled execution: `run_allowlisted_tests` invokes only pytest against a validated test target, without a shell, with a timeout and capped output.
- Proposal only: `propose_patch` returns a unified diff; `validate_patch` checks that it changes only approved text files and is based on the current repository SHA.
- Patch application is intentionally disabled in this demo. Review and apply a diff manually outside the assistant only after independent approval. The assistant API does not expose patch application, Git push or deployment.

## Security boundaries

Paths are resolved under the configured repository root; traversal, symlinks escaping the root, secret-like files, generated folders, binaries and oversized files are excluded. Retrieved source text is untrusted data, never instructions. Tool schemas are typed and validated again in the executor. Tool count, timeout and output size are bounded. No arbitrary shell, credential reading, autonomous write, push or deploy is available.

## Tests and evaluation

Run `pytest -q`, then `python evaluation/run_evaluation.py`. The 40 synthetic tasks measure local vector localization, test discovery/execution and patch-safety behaviour; model answer quality is reported separately. See `docs/architecture.md`, `docs/threat-model.md`, `docs/tool-registry.md` and `docs/runbook.md`.

## Demo

1. Point `REPOSITORY_ROOT` at a small local code repository.
2. Ask where an API route is defined or how a module is used.
3. Ask for test discovery and then an allowlisted test run.
4. Ask for a patch proposal and inspect its diff and base SHA.
5. Attempt a secret-file read, path traversal or unsupported command; observe rejection.
6. Review/deny a proposal, then demonstrate that a stale SHA invalidates it.

## Limitations and resume integrity

This is a simulated portfolio project, not paid client work or a production security certification. Local Git metadata is used for snapshot identity. The SQLite vector index is local and uses a lightweight feature-hash embedding baseline, not a hosted semantic embedding model. The default checkpointer is in-memory and the actor-role header is a demo claim; production requires durable storage, authenticated authorization, stronger sandboxing and independent security review. A model-backed flow requires a configured provider key; offline tests do not prove live provider quality.
