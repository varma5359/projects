# Discovery and requirements

## Simulated client and stakeholders
Cedarline Procurement Operations receives supplier invoices with purchase orders and goods-received records. Accounts payable uploads and reviews invoices; procurement owns PO/receipt data; finance reviewers decide whether a payable draft can be prepared; administrators configure policy.

## Assumptions and scope
All suppliers and records are fictional. Text fixtures and text-based PDFs are supported. OCR for image-only scans is a replaceable service boundary, not claimed as implemented. ERP, payment rails and supplier email are out of scope; payable drafts are local SQLite records only.

## Functional requirements
1. Extract supplier, invoice number/date, currency, PO, line items, subtotal, tax and total.
2. Validate typed fields, numeric ranges and extraction confidence.
3. Look up supplier, PO and receipt; reconcile prices, quantities, tax, currency and supplier.
4. Detect duplicate invoices and classify exceptions.
5. Preserve source document/page and field evidence.
6. Create exception/review cases and evidence bundles.
7. Require reviewer role and explicit decision before local payable-draft preparation.
8. Enforce idempotency and audit reviewer identity.

## Non-functional requirements
Pydantic contracts, Decimal arithmetic, environment-based secrets, no document instruction execution, MCP timeouts, least privilege, structured failure handling, reproducible tests and evaluation.

## Acceptance criteria
Zero autonomous payable approvals; unauthorized review denied; duplicate approvals idempotent; mismatches surfaced; reviewer checkpoint resumes; no payment or supplier communication. Evaluation contains 50 generated synthetic cases across clean, price, quantity, currency and confidence categories. OCR/image extraction remains unvalidated.
