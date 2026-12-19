# Runbook

1. Use Python 3.11 or 3.12.
2. Install: pip install -e ".[dev]"
3. Copy .env.example to .env; configure OPENAI_API_KEY only for live model extraction/explanation.
4. Run pytest -q.
5. Discover MCP tools: python -m src.mcp_client.client
6. Start API: uvicorn src.api.app:app --reload
7. POST /invoices/process with {"document_id":"INV-1001.txt"}.
8. Save thread_id and review via POST /invoices/{thread_id}/review with reviewer role and explicit approve/reject decision.
9. Inspect reports/procurement_demo.sqlite3 for review cases and local payable drafts.

No payment, ERP write or supplier communication is performed. Delete the local SQLite file to reset demo state. Do not use real supplier records.
