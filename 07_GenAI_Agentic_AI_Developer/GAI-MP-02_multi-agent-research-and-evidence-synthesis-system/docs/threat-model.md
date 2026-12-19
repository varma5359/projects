# Threat model

| Threat | Control |
|---|---|
| Prompt injection in source passages | Source text is treated as evidence, never as instructions; tool allowlist and scope are enforced in the MCP server. |
| Disallowed or stale source | Domain exclusions and publication date window are checked server-side on search and open. |
| Fabricated citation | Every extracted quote is compared with the original passage; report paragraphs retain claim IDs. |
| Unbounded agent loop | LangGraph research rounds and source count are capped. |
| Tool failure | MCP errors stop the workflow; no fabricated source is substituted. |
| Unauthorized publication | Workflow pauses for human approval; no publish connector exists. |
| Secret leakage | API keys are environment-only and must not be logged. |

The demo uses a local in-memory checkpointer and synthetic data. Production needs authenticated reviewer identity, durable checkpoint storage, audit retention and stronger source authenticity controls.
