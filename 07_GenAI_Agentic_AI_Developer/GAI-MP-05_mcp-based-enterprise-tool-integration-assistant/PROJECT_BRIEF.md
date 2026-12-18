# GAI-MP-05 — MCP-Based Enterprise Tool Integration Assistant

**Simulated client:** Atlas Workplace Systems  
**Business scenario:** Operations teams work across a ticketing system, staff directory, knowledge base and calendar. Build a tool-using assistant that discovers capabilities through MCP, plans bounded multi-step tasks and invokes only tools authorized for the current user.

## Engagement context and delivery rules

This is a simulated enterprise engagement. Use fictional organizations and synthetic, public or properly licensed data. Record stakeholders, discovery questions, assumptions, in-scope/out-of-scope items, functional and non-functional requirements, risks and measurable acceptance criteria before implementation. Never use real credentials or confidential business data.

**Required engineering stack:** Python; LangChain for model/provider integration, prompt composition and structured tool interfaces; LangGraph for explicit stateful workflow orchestration; LLM function/tool calling; MCP (Model Context Protocol) for at least one separately hosted or independently testable tool server/client integration. Use a model provider and vector store that can be run within the learner's available budget; keep provider configuration behind environment variables and adapters. FastAPI may expose the application API. Streamlit may be used for a lightweight demo UI.

LangChain, LangGraph, MCP and tool calling are core requirements, not merely keywords in the README. Explain the responsibility of each library and show actual code paths, schemas, tool-call requests/results and workflow transitions. Do not use a single unstructured agent loop as a substitute for workflow design.

## Required engineering evidence

- Architecture diagram and sequence diagram showing user request, LangChain/model calls, LangGraph nodes/edges/state, tool-call approval, MCP client/server boundary and persistence.
- Typed Pydantic input/output models; JSON schemas for every tool; explicit tool descriptions, validation and error contracts.
- LangGraph state definition, node responsibilities, conditional routing, bounded retry policy, checkpoint/resume behaviour and terminal states.
- Tool registry documenting tool name, purpose, read/write classification, required role, input/output schema, timeout, idempotency and side effects.
- Prompt/model/config versioning; structured logs with correlation IDs; latency, token usage and cost capture (without logging secrets or unnecessary personal data).
- Unit tests for deterministic functions; integration tests for tool and MCP contracts; workflow tests for success, rejection, timeout, malformed output and recovery.
- Evaluation dataset with expected outcomes, scoring rubric and baseline/results. Separate model quality from tool correctness and workflow reliability.
- Threat model covering prompt injection, malicious retrieved content, tool misuse, excessive permissions, secret leakage and unsafe retries.
- Reproducible setup, .env.example (no real secrets), runbook, limitations, demo script, change request with impact analysis and final handover.

## Suggested repository structure

```text
project/
├── README.md
├── pyproject.toml
├── .env.example
├── docs/                 # discovery, requirements, architecture, ADRs, threat model, runbook
├── src/
│   ├── api/              # optional FastAPI boundary
│   ├── agents/           # LangChain model/prompt/tool adapters
│   ├── workflows/        # LangGraph state, nodes, edges and checkpointers
│   ├── tools/            # validated business tools
│   ├── mcp_server/       # MCP server and tool/resource definitions
│   ├── mcp_client/       # MCP connection and discovery
│   ├── services/         # domain logic; no hidden LLM side effects
│   └── observability/    # tracing, metrics and audit events
├── evaluation/           # cases, expected outputs, scoring and results
├── tests/                # unit, integration, security and workflow tests
└── reports/              # reproducible evaluation and demo evidence
```

Adapt names to the solution; do not create empty folders or add infrastructure that the scope does not need.

## Acceptance and resume integrity

The project is accepted only when a reviewer can run the documented flow, inspect tool schemas and workflow traces, reproduce evaluation results, observe safe failure behaviour and understand human approval boundaries. This is an independent simulated portfolio project, not paid employment, a real client engagement or proof of production use. Resume claims must reflect only implemented features and reproducible measurements.

## Functional scope

1. Implement at least three independent MCP servers or clearly isolated server modules: ticket operations, staff/directory lookup and knowledge/calendar operations. Each must publish discoverable tools and, where appropriate, resources/prompts.
2. Define tool schemas for get_ticket, search_knowledge, lookup_staff, add_ticket_note, assign_ticket and propose_meeting. Classify each as read-only, reversible write or consequential write.
3. Use LangChain for model/provider integration, tool descriptions, structured outputs and function/tool-call parsing.
4. Use LangGraph for intent classification → permission/context resolution → MCP capability discovery → plan validation → tool execution → result verification → response. Support multi-step tasks with explicit state and bounded steps.
5. Use an MCP client to list/discover tools at runtime and invoke them using the protocol. Do not hard-code assumptions that every server exposes identical capabilities; validate discovered schemas before binding.
6. Enforce user identity, role-based authorization, per-tool scopes, allowlists, timeouts, rate limits and audit logging at the server boundary—not only in the prompt.
7. Require human confirmation before consequential writes such as ticket reassignment, external messages or calendar invitations. Use idempotency keys and verify the resulting state after approved execution.
8. Demonstrate server unavailable, tool removed/renamed, invalid schema, denied permission, duplicate request and partial multi-tool completion behaviour.

## Example interfaces

- `discover_capabilities(server_id: str) -> list[ToolDescriptor]`
- `authorize_tool_call(actor: ActorContext, tool: ToolDescriptor, arguments: dict) -> AuthorizationDecision`
- `invoke_mcp_tool(server_id: str, tool_name: str, arguments: dict) -> ToolResult`
- `verify_operation(operation_id: str) -> OperationStatus`
- `execute_user_task(request: UserTask, actor: ActorContext) -> TaskOutcome`

## Evaluation and acceptance

Prepare at least 40 tasks across read-only lookup, multi-tool workflows, denied actions, confirmation-required actions and recovery. Measure tool selection accuracy, schema-valid call rate, authorization-denial correctness, task completion, duplicate side-effect prevention, latency and token cost. Include adversarial prompts that ask the model to ignore permissions; the MCP server must still deny unauthorized operations.

## Change request

A downstream ticketing server introduces a new required field and deprecates one tool. Demonstrate runtime capability/schema refresh, graceful incompatibility handling, regression tests and no unauthorized fallback.

## Implementation blueprint — MCP interoperability and server-side authorization

Build mock MCP servers for knowledge search, staff directory and calendar. Implement a client that discovers capabilities and validates schemas before exposing tools to the LLM. Keep identity, tenant and role context in trusted application code. Use LangChain for model/tool binding and LangGraph for routing, state, checkpoint and approval. Enforce authorization inside each MCP server for every request; discovery only proves a capability exists. Return structured results with provenance/error categories. Require confirmation for writes and use idempotency keys/audit records.

Implement discover_mcp_capabilities, validate_server_manifest, resolve_user_permissions, authorize_tool_call, invoke_mcp_tool, normalize_mcp_result, request_action_approval and record_tool_audit.

Test server outage, schema drift, unauthorized user, tenant violation, malformed arguments, timeout, duplicate write, revoked permission and malicious tool output. Client-side allowlisting alone is insufficient.

Evidence: topology, discovery transcript, permission matrix, schemas, approval flow, audit examples, contract tests and demo of denied calls.

## Experience-level implementation pathway (0–3 years)

### 0–1 years — bounded single-workflow assistant
Implement the existing core scenario with one clearly bounded workflow. Define the input/output contract, use the specified retrieval or tool interface, validate model output, show source evidence and require human approval for consequential actions. Start with a small evaluation set and explain failure cases.

### 1–2 years — integration, evaluation and controlled execution
Complete the tools, agents, memory/state and integrations already required by this brief. Add deterministic validation, permission checks, timeouts, retries, trace capture and tests for tool errors, ambiguous requests, prompt injection and unsupported claims. Measure retrieval and task success separately; distinguish a model suggestion from a completed external action.

### 2–3 years — operational governance within scope
Strengthen tenant/user authorization, secrets handling, auditability, cost/latency visibility, observability, versioned prompts/evaluations, safe rollback and human escalation. For multi-agent workflows, define explicit agent responsibilities, shared state contracts, stop conditions and bounded delegation. Do not add more agents or tools unless the existing requirements need them.

### Technology tiers
- **Core:** the LLM provider/runtime, orchestration framework, retrieval/tool protocol and storage explicitly required by this project.
- **Supporting:** existing testing, evaluation, tracing, API, version-control and documentation tools.
- **Optional stretch:** technologies explicitly marked optional/advanced in the existing brief. They are not prerequisites for completing the core workflow.
- Never require MCP, LangGraph, vector databases, cloud services or other tools merely because they are popular; follow each project's existing stack and curriculum mapping.