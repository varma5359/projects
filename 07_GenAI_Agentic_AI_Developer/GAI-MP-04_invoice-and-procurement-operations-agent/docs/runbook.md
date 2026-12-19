# Runbook

1. Use Python 3.11 or 3.12.
2. Install: `pip install -e ".[dev]"`.
3. Copy `.env.example` to `.env`. Set `OPENAI_API_KEY` only when testing live structured extraction and explanation.
4. Run `pytest -q`.
5. Run `python evaluation/run_evaluation.py` and inspect `reports/evaluation.json`.
6. Discover MCP tools: `python -m src.mcp_client.client`.
7. Start API: `uvicorn src.api.app:app --reload`.
8. Submit `POST /invoices/process` with `{"document_id":"INV-1001.txt"}` and header `X-Actor-Role: ap`.
9. Save `thread_id`; inspect the interrupt evidence bundle and exception reasons.
10. Resume with `POST /invoices/{thread_id}/review`, JSON `{"decision":"approve","reviewer_id":"finance-reviewer-01"}`, and header `X-Actor-Role: reviewer`.
11. Inspect `reports/procurement_demo.sqlite3` for cases and local payable drafts.

No payment, ERP write or supplier communication is performed. Delete the local SQLite file to reset demo state. Do not use real supplier records. The demo role header is not production authentication.
