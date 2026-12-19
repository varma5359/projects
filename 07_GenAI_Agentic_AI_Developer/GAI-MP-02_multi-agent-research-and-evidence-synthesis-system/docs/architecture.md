# Architecture and workflow

The planner converts a validated brief into bounded search queries. The researcher calls the separately runnable MCP source server through an MCP client; the server enforces allowed domains, excluded domains and publication dates. The evidence extractor creates claim records with exact quotes and source IDs. The verifier checks each quote against the original passage. The synthesizer drafts only from supported claims. LangGraph interrupts at human review and resumes from its checkpoint after approve, reject or request_more.

```mermaid
flowchart TD
 A[Research brief] --> B[Planner]
 B --> C[Researcher]
 C --> D[MCP source registry]
 D --> E[Evidence extractor]
 E --> F[Claim verifier]
 F --> G[Report synthesizer]
 G --> H{Human review interrupt}
 H -->|Approve| I[Approved draft]
 H -->|Request more within budget| C
 H -->|Reject| J[Rejected draft]
```

The source registry is synthetic and read-only. Human review is required before the report status can become approved.
