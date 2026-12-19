# Evaluation
The reproducible harness generates 50 synthetic invoices: 10 clean, 10 price-variance, 10 over-receipt, 10 currency-mismatch and 10 low-confidence cases. It reports exact expected variance-code matches by case and category.
This validates deterministic reconciliation only. It does not measure OCR quality or live LLM extraction quality. Expand with scanned documents and human-labelled field ground truth before claiming OCR/LLM precision and recall.
Required production-facing measures remain field precision/recall, exact monetary-total match, PO matching accuracy, exception recall, false-positive rate, false approval rate (zero), processing time, token use and cost. Keep extraction, reconciliation, MCP contract and workflow reliability scores separate.
