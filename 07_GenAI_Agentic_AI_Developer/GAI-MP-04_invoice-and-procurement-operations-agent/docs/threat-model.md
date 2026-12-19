# Threat model

| Threat | Control |
|---|---|
| Prompt injection in invoice | Treat document text as untrusted; no arbitrary tool, URL or shell access |
| Malicious tool output | Pydantic validation and deterministic business rules |
| Unauthorized payable preparation | Reviewer/admin API and workflow role check |
| Duplicate/replayed approval | Stable idempotency key, unique database constraint, terminal state check |
| Secret leakage | Environment-only keys, no secrets in fixtures or logs |
| Poor OCR/model output | Required schema, confidence threshold, evidence and human review |
| Unsafe retry | No automatic retry of financial writes |
| Financial mismatch | Decimal arithmetic and explicit variance codes |
| Excessive permissions | MCP read-only tools; payable draft only behind reviewer checkpoint |
