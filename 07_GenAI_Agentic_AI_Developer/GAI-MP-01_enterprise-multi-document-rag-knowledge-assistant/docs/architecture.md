# Architecture and request sequence

## Components
- **Ingestion:** LangChain PDF, DOCX and text loaders; metadata CSV; recursive text splitting; Chroma vector index.
- **Retrieval:** vector similarity and lexical overlap are combined into a ranked candidate list.
- **Authorization:** clearance, department/group membership and effective-date checks run before chunk text is returned to the workflow.
- **Orchestration:** LangGraph validates the request, retrieves evidence, routes empty results to abstention and otherwise generates a grounded response.
- **Model/tool interface:** LangChain ChatOpenAI can request typed search/fetch tools. Application code executes only registered read-only tools and returns their results.
- **MCP:** FastMCP exposes independent search/fetch tools; MCP client initializes, discovers tools and calls search.
- **API:** FastAPI exposes /health and /ask.

## Sequence
Employee → FastAPI/Pydantic → LangGraph validation → authorized retrieval → evidence check → LangChain model/tool call → allowlisted tool execution → cited answer or abstention.

## Authorization
Clearance levels are ordered public < internal < confidential < restricted. A document is visible only when the user has sufficient clearance and belongs to its department or an explicitly allowed group, and the document is effective today. MCP service identity is configured separately. Tool discovery is not authorization.
