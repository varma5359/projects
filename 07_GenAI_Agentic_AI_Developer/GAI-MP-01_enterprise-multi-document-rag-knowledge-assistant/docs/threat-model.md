# Threat model

| Threat | Control |
|---|---|
| Prompt injection in retrieved text | Retrieved passages are untrusted evidence; no retrieved instructions are executed. |
| Unauthorized retrieval | Clearance, department/group and effective-date checks run before text is returned to the model or MCP caller. |
| Tool misuse | Only typed, registered read-only search/fetch tools are exposed; no arbitrary shell, write or network tool. |
| Stale policy | Version and effective dates are indexed; expired/future documents are excluded. |
| Secret leakage | Keys are read from environment and never placed in prompts. |
| Vector-store outage | API returns a generic service error; it does not fall back to unfiltered data. |
| Unsupported answer | Empty evidence routes to abstention; citations are constructed from retrieved chunks. |

## Residual risks
Local hash embeddings are not semantic and are a development fallback only. Hosted model output requires evaluation and human review before operational use. Production needs authenticated identity propagation, tenant isolation, encrypted storage, audit retention and monitored index refresh.
