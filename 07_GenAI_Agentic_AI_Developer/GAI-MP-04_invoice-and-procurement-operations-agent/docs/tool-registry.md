# Tool registry

| Tool | Purpose | Access | Role | Input/output | Timeout | Side effect |
|---|---|---|---|---|---|---|
| lookup_supplier_mcp | Supplier lookup | Read | AP/reviewer | supplier_id → supplier | 15s | None |
| fetch_purchase_order_mcp | PO lookup | Read | AP/reviewer | po_number, supplier_id → PO | 15s | None |
| fetch_goods_receipt_mcp | Receipt lookup | Read | AP/reviewer | po_number, supplier_id → receipt | 15s | None |
| calculate_invoice_variance_mcp | Deterministic reconciliation | Read/compute | AP/reviewer | invoice, PO, receipt → variances | 15s | None |
| create_exception_case | Store review evidence | Write | Workflow | invoice and match → case | local | SQLite case |
| prepare_payable_draft | Prepare draft after approval | Write | Reviewer/admin | case and idempotency key → draft | local | SQLite draft only |

No MCP tool can approve or pay an invoice. Production authorization must derive roles from trusted identity claims; demo headers are not authentication.
