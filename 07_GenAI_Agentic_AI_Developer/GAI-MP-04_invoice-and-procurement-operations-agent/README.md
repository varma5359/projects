# GAI-MP-04 — Invoice and Procurement Operations Agent

A simulated Cedarline Procurement Operations workflow for invoice extraction, Pydantic validation, purchase-order and goods-receipt reconciliation, exception handling and human-approved local payable-draft preparation.

## Business workflow

1. AP submits a synthetic invoice document.
2. The document adapter reads text, PDF text or optional image OCR and preserves page/region evidence where available.
3. LangChain performs structured extraction when an OpenAI key is configured; deterministic fixture extraction supports offline development.
4. Pydantic validates the invoice and procurement contracts.
5. LangGraph calls role-scoped MCP tools to look up supplier, PO and goods receipt, then runs deterministic Decimal reconciliation.
6. The workflow creates an evidence-backed exception/review case and pauses for a reviewer.
7. A reviewer rejects the case or approves preparation of a local payable draft. No payment, ERP update or supplier message is sent.

## Technology responsibilities

- **LangChain:** provider adapter, versioned prompts, structured extraction and typed read-only function tools.
- **LangGraph:** explicit extract → validate → reconcile → case → reviewer interrupt → finalize state graph, with checkpoint/resume.
- **Tool calling:** typed supplier and PO lookup tools; deterministic workflow actions are not delegated to the LLM.
- **MCP:** separate stdio server/client, runtime discovery, input schemas, role-scoped supplier/PO/receipt/reconciliation and exception-case tools.
- **Pydantic + Decimal:** strict data contracts and financial calculations.
- **FastAPI:** invoice intake and reviewer API.
- **SQLite:** local case and payable-draft persistence with unique idempotency keys.

## Quick start

Use Python 3.11 or 3.12.

```bash
pip install -e ".[dev]"
cp .env.example .env
pytest -q
python -m src.mcp_client.client
uvicorn src.api.app:app --reload
```

Submit:

```bash
curl -X POST http://127.0.0.1:8000/invoices/process \
  -H "Content-Type: application/json" \
  -H "X-Actor-Role: ap" \
  -d '{"document_id":"INV-1001.txt"}'
```

The response contains a LangGraph thread ID and a reviewer interrupt. Resume with the returned thread ID:

```bash
curl -X POST http://127.0.0.1:8000/invoices/THREAD_ID/review \
  -H "Content-Type: application/json" \
  -H "X-Actor-Role: reviewer" \
  -d '{"decision":"approve","reviewer_id":"finance-reviewer-01"}'
```

The approval creates only a local SQLite payable draft. A rejection creates no payable draft.

## Evaluation

Run `python evaluation/run_evaluation.py`. The deterministic benchmark contains 70 synthetic cases across clean invoices, price variance, invoice overbilling, partial invoice, currency mismatch, tax discrepancy, low confidence, duplicates, supplier mismatch, missing fields, missing PO, malicious document instructions, partial receipt and missing receipt. It reports field exact match, invoice-total exact match, PO-reference match, exception precision/recall and average case processing time. The script exits non-zero if any expected outcome differs.

## Security and financial controls

- Every invoice pauses for a reviewer; no automatic approval.
- No payment, ERP write or supplier communication tool exists.
- MCP server enforces demo role scopes; the `X-Actor-Role` header is a local simulation, not production authentication.
- Document contents and model/tool outputs are untrusted.
- Read-only lookups and deterministic reconciliation are separated from case creation.
- Payable draft preparation uses a unique idempotency key and a transactional reviewer decision.
- No automatic retry of financial writes.

## Limitations

Text fixtures and text-based PDFs are supported. PNG/JPEG OCR requires the optional Python packages and a separately installed Tesseract binary. OCR region evidence is stored, but OCR and live model extraction have not been benchmarked against a labelled image/PDF dataset. OpenAI model integration is optional and requires a key. LangGraph uses an in-memory checkpointer for this demo. The demo role header is not suitable for production. SQLite payable drafts are not connected to an ERP or payment provider.

See `docs/` for discovery, architecture and sequence diagrams, tool registry, threat model, runbook, change request and ADR.
