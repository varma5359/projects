# GAI-MP-04 — Invoice and Procurement Operations Agent

Simulated Cedarline Procurement Operations workflow for invoice extraction, Pydantic validation, PO/receipt reconciliation, exception handling and human-approved local payable-draft preparation.

## Technology
- LangChain: model/provider adapter, prompt composition, structured extraction and read-only function tools.
- LangGraph: explicit extract → validate → reconcile → exception → review → finalize workflow with checkpoint and interrupt/resume.
- Function/tool calling: supplier and PO read-only tools selected by model, schema-validated and executed through an allowlist.
- MCP: independent stdio procurement server/client with runtime tool discovery and bounded calls.
- Pydantic: invoice, PO, receipt, variance and approval contracts.
- FastAPI: intake and reviewer endpoints.

## Quick start
Use Python 3.11/3.12, install with pip install -e ".[dev]", copy .env.example to .env, run pytest -q, then python -m src.mcp_client.client and uvicorn src.api.app:app --reload.

Submit POST /invoices/process with {"document_id":"INV-1001.txt"}. The graph pauses for review. Resume POST /invoices/{thread_id}/review with {"decision":"approve","reviewer_id":"finance-reviewer-01"} and X-Actor-Role: reviewer.

## Financial controls
No payment execution, ERP integration or supplier communication. Approval creates only an idempotent local payable draft. Every invoice requires human review. MCP tools are read-only. Document contents are untrusted.

## Limitations
Text fixtures and text-based PDFs are supported. PNG/JPEG input uses the optional pytesseract/Pillow adapter and requires the Tesseract system binary; image OCR accuracy has not been benchmarked. Live OpenAI extraction requires a key and has not been benchmarked. Demo role headers are not production authentication. The seed evaluation has three cases, not the 50+ acceptance set required by the brief. LangGraph checkpointing is in-memory for this demo.

See docs for discovery, architecture, threat model, tool registry, runbook and change request.
