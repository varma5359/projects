# Runbook

## Setup
Use Python 3.11 or 3.12. Create a virtual environment, install `pip install -e ".[dev]"`, copy `.env.example` to `.env` and set `REPOSITORY_ROOT`. A model API key is optional; offline mode supports deterministic classification.

## Run
`uvicorn src.api.app:app --reload`

Endpoints: `GET /health`, `POST /assistant/tasks`, `POST /assistant/tasks/{thread_id}/review`.

## Validate
- `python -m compileall src tests`
- `pytest -q`
- `python evaluation/run_evaluation.py`
- `python -m src.mcp_client.client`

## Safe operation
Run tests only in a trusted disposable checkout. Inspect the repository SHA and cited evidence. Never provide credentials. Patch output is a proposal; inspect and apply manually outside this assistant only after independent review. A stale SHA requires a regenerated proposal and renewed approval.
