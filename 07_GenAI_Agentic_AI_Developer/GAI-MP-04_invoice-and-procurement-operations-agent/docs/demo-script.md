# Demo script

1. Start the API and show `GET /health`.
2. Show MCP tool discovery with `python -m src.mcp_client.client`.
3. Submit `INV-1001.txt` as AP. Explain that extraction and reconciliation run, then the graph pauses.
4. Inspect the case evidence: invoice fields, PO/receipt references, confidence and variance list.
5. Resume as reviewer with an explicit approve decision. Show that a local payable draft is prepared and no payment is sent.
6. Submit `INV-1002-EXCEPTION.txt`. Explain the PO unit-price mismatch and the goods receipt quantity shortfall.
7. Reject the exception case and show that no payable draft is created.
8. Run `python evaluation/run_evaluation.py`; explain the deterministic metrics and the fact that OCR/live-model quality is not included.
9. Show the threat model and clarify that `X-Actor-Role` is a demo-only role claim, not production authentication.
