# CR-01 — Supplier layout and tolerance change

A supplier changes invoice layout and Finance changes unit-price tolerance from 2% to 1.5%.

Impact: extraction prompt/schema regression, deterministic reconciliation configuration, evaluation fixtures and reviewer exception volume.

Approach: preserve the OCR/parser adapter boundary, add supplier fixture and extraction regression, change PRICE_TOLERANCE_PERCENT through environment config, and rerun extraction/reconciliation tests. Do not hard-code supplier layout into financial comparison code.

Approval boundary remains unchanged: every invoice requires reviewer approval; no model or tolerance update can initiate payment. Roll back by restoring prior prompt/config version and rerunning the versioned evaluation set.
