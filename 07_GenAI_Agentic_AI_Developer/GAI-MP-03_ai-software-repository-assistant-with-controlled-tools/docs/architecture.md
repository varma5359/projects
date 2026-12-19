# Architecture and workflow

LangChain provides prompt composition, structured task classification, model tool binding and final evidence-grounded synthesis. LangGraph owns typed state, explicit node transitions, bounded tool calls, checkpointing and human review interrupt/resume.

`START → classify → retrieve → (inspect | propose → review) → synthesize → END`.

State carries the task, typed task class, repository snapshot SHA, evidence, tool-call count, proposal and review decision. The MCP client starts an independent stdio server, discovers the read-only tools and invokes them. Repository files are chunked and indexed in a local SQLite vector store using deterministic feature-hash embeddings; no hosted embedding API is required. LangChain tools and MCP tool calls both pass through deterministic repository validation.

## Sequence
1. API validates a Pydantic task request and assigns a correlation ID.
2. LangChain returns a structured TaskPlan.
3. LangGraph retrieves evidence through a registered model tool call or the MCP client.
4. The repository service enforces path, file-size, output and test-target limits.
5. Patch tasks produce a diff proposal and pause at the review interrupt.
6. Reviewer decision resumes the workflow; no repository write is performed.

The in-memory checkpointer is for a local demo. Production requires durable checkpoint storage and authenticated reviewer identity.
