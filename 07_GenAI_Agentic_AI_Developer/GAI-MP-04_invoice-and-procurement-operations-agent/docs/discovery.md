# Discovery and requirements

## Simulated client and stakeholders

Cedarline Procurement Operations receives supplier invoices with purchase orders and goods-received records. Accounts payable submits invoices; procurement owns PO/receipt data; finance reviewers decide whether a payable draft can be prepared; administrators configure policy.

## Assumptions and scope

All suppliers and records are fictional. The demo supports text fixtures, text-based PDFs and optional PNG/JPEG OCR through a replaceable adapter. ERP, payment rails and supplier email are out of scope. Payable drafts are local SQLite records only. Every invoice requires a human review, including clean matches.

## Functional requirements

1. Extract supplier, invoice number/date, currency, PO reference, line items, subtotal, tax and total.
2. Preserve source document, page and available OCR region evidence.
3. Validate typed fields, ISO currency shape, numeric ranges and extraction confidence.
4. Look up supplier, PO and receipt through MCP; reconcile prices, quantities, tax, currency and supplier.
5. Detect duplicate invoices using supplier, invoice number, amount and date.
6. Classify missing PO/receipt, partial receipt, overbilling, price/tax variance, currency mismatch, supplier mismatch, duplicate and low-confidence exceptions.
7. Create auditable review cases and evidence bundles.
8. Require reviewer role and explicit decision before local payable-draft preparation.
9. Enforce idempotency and record reviewer identity and decision.

## Non-functional requirements

Pydantic contracts, Decimal arithmetic, environment-based secrets, no document instruction execution, MCP timeouts, least privilege, structured failures, correlation IDs, model token/latency telemetry, optional configured cost estimates, reproducible tests and evaluation.

## Acceptance criteria

- Zero autonomous payment approvals; no payment/ERP/supplier-message tools are exposed.
- Unauthorized review and exception-case tool calls are denied by demo role checks.
- Duplicate approvals are idempotent; mismatches are surfaced.
- Reviewer checkpoint pauses and resumes.
- At least 50 synthetic cases cover clean, low-quality/low-confidence, missing fields, duplicate, partial receipt, price variance, tax discrepancy, currency mismatch, supplier mismatch and malicious embedded instructions.
- OCR and live model quality are reported separately from deterministic fixture results.
