# Architecture and workflow

## Component architecture

```mermaid
flowchart TD
    A[AP analyst] --> B[FastAPI intake]
    B --> C[LangGraph state]
    C --> D[Document adapter: text / PDF / OCR]
    D --> E[LangChain structured extraction]
    E --> F[Pydantic validation]
    F --> G[MCP client]
    G --> H[Procurement MCP server]
    H --> I[Supplier / PO / receipt data]
    G --> J[Deterministic Decimal reconciliation]
    I --> J
    J --> K[Evidence-backed case creation]
    K --> L[LangGraph reviewer interrupt]
    L -->|Reject| M[Rejected case]
    L -->|Approve| N[Local payable draft]
    N --> O[Audit trail]
    M --> O
```

## Sequence diagram

```mermaid
sequenceDiagram
    participant AP as AP analyst
    participant API as FastAPI
    participant LG as LangGraph
    participant LC as LangChain
    participant MCP as MCP client/server
    participant DB as Local SQLite
    participant R as Finance reviewer
    AP->>API: Submit document ID
    API->>LG: Start thread + correlation ID
    LG->>LC: Extract invoice into Pydantic schema
    LC-->>LG: Structured invoice + evidence
    LG->>MCP: Discover/call supplier, PO and receipt tools
    MCP-->>LG: Validated procurement records
    LG->>MCP: Calculate variance + create review case
    MCP->>DB: Persist idempotent case
    LG-->>API: Pause at reviewer interrupt
    API-->>R: Evidence bundle + exception summary
    R->>API: Approve or reject
    API->>LG: Resume checkpoint
    alt Approved
        LG->>DB: Insert local payable draft (unique key)
    else Rejected
        LG->>DB: Mark case rejected
    end
    LG-->>API: Final status + audit reference
```

## State graph

- `extract`: read the requested document and extract typed invoice fields.
- `validate`: validate required fields, currency, ranges and source-page bounds.
- `reconcile`: call MCP lookups and deterministic variance calculation; convert missing references/timeouts into review exceptions.
- `exception`: explain deterministic findings and create an idempotent evidence-backed case through MCP.
- `review`: pause with LangGraph `interrupt`.
- `finalize`: after authorized reviewer resume, reject or create a local payable draft.

## Reliability and security

MCP discovery and calls have a bounded timeout. Tool errors fail closed into a procurement lookup exception where possible. No write tool is retried automatically. The in-memory LangGraph checkpointer is suitable only for a local demo; production needs durable checkpoints, trusted identity, encrypted storage, retention policy and a monitored deployment.
