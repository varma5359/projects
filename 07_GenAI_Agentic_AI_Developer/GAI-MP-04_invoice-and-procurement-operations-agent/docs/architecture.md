# Architecture

flowchart: AP analyst → FastAPI → LangGraph → document reader → LangChain structured extraction → Pydantic validation → MCP client → procurement MCP server → deterministic reconciliation → exception case → reviewer interrupt/resume → local payable draft or rejection.

LangChain handles provider integration, prompt composition, structured extraction and model-requested read-only tools. LangGraph owns explicit state transitions and checkpointed human review. Python Decimal rules own financial comparisons. MCP exposes supplier, PO, receipt and reconciliation tools through a separate stdio process. Pydantic validates every domain contract.

## Workflow states
- extract: read text or text-based PDF and extract invoice fields.
- validate: enforce schema and confidence.
- reconcile: discover/call MCP supplier, PO and receipt tools, then compare deterministic values.
- exception: prepare evidence bundle and explain mismatches.
- review: pause for explicit reviewer decision.
- finalize: rejection or idempotent local payable draft.

## Failure handling
Malformed extraction, missing document, missing PO, tool timeout or invalid MCP response fails closed. No write tool is automatically retried. The in-memory checkpointer is demo-only; production requires durable storage and authenticated reviewer identity.
