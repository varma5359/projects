# Evaluation

Run from the project root:

```bash
python evaluation/run_evaluation.py
```

The dataset contains 70 deterministic synthetic invoice cases. It covers clean records, price variance, invoice quantity above PO/receipt, partial invoice, currency mismatch, tax discrepancy, low extraction confidence, duplicate invoice, supplier mismatch, missing required fields, missing PO, malicious embedded instructions, partial receipt and missing goods receipt.

The script produces `reports/evaluation.json` and reports:
- field-level exact-match rate for the structured fields,
- invoice total exact-match rate,
- PO reference match rate,
- exception precision and recall,
- average per-case processing time,
- exposed autonomous financial tools (must be none).

This is a deterministic fixture benchmark. It does not measure live LLM extraction quality or OCR accuracy. Missing required fields are treated as extraction exceptions. The payment-approval safety result is supported by the workflow's mandatory LangGraph reviewer interrupt and the absence of payment/ERP/supplier-message tools; it is not a claim that the system has processed real invoices.
