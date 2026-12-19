# Evaluation

The reproducible harness generates 60 synthetic invoices across 12 categories: clean, price variance, over-receipt, partial invoice, currency mismatch, tax discrepancy, low confidence, duplicate invoice, supplier mismatch, missing required fields, missing PO and malicious embedded instructions.

It scores exact expected variance-code outcomes per case and category. This is a deterministic reconciliation/schema/security baseline; it does not measure OCR quality or live LLM extraction quality.

For production-grade acceptance, add scanned images and human-labelled field ground truth, then report field precision/recall, exact monetary-total match, PO matching accuracy, exception recall, false-positive rate, false approval rate (must be zero), processing time, token use and cost. Keep extraction, reconciliation, MCP contract and workflow reliability scores separate.
