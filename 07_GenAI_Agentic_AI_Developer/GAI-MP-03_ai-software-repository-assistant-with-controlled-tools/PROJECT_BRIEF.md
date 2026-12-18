# GAI-MP-03 — AI Software Repository Assistant with Controlled Tools

**Simulated client:** BlueOak Software Engineering  
**Business scenario:** Engineering teams need faster repository onboarding and issue investigation. Build an assistant that can explain a repository, locate relevant code, run approved read-only checks and prepare proposed changes, while preventing uncontrolled execution or unreviewed writes.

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

1. Index a selected local Git repository: file paths, language, symbols, README/docs and dependency manifests. Exclude secrets, build output, virtual environments and configured sensitive paths.
2. Support tasks: explain a module, trace a request path, locate a configuration, summarize a test failure and draft a test or patch proposal.
3. Use LangChain for repository retrieval, prompt templates, structured task classification and model/tool integration.
4. Use LangGraph for classify → retrieve context → plan → request tool → validate result → synthesize explanation/proposal. Maintain state with repository commit SHA so answers and patches are tied to a known snapshot.
5. Implement function/tool calling for list_files, search_code, read_file, inspect_dependencies and run_allowlisted_tests. All tools use typed schemas, path traversal protection, output-size limits and timeouts.
6. Expose repository metadata and safe read-only inspection tools through an MCP server; connect through MCP client discovery. Keep write-capable patch application outside the default agent permission set.
7. Patch generation produces a diff only. Require explicit human review and a separate local approval action before any patch is applied. No unrestricted shell, arbitrary command, credential access or autonomous push/deploy.
8. Record tool calls, arguments after secret redaction, result summaries, actor, repository SHA and approval decisions.

## Example interfaces

- `search_code(query: str, path_glob: str | None) -> list[CodeMatch]`
- `read_file(path: str, start_line: int, end_line: int) -> FileExcerpt`
- `run_allowlisted_tests(test_target: str) -> TestSummary`
- `propose_patch(task: str, context: list[CodeExcerpt]) -> PatchProposal`
- `validate_patch(proposal: PatchProposal, base_sha: str) -> PatchValidation`

## Evaluation and acceptance

Build at least 40 repository tasks across navigation, explanation, test discovery and patch drafting. Measure task completion, file/line localization accuracy, test-command correctness, patch applicability and unsafe-tool-call rejection. Test path traversal, prompt injection in README/comments, secret-file requests, unsupported commands, stale repository SHA and oversized tool output. Demonstrate that read-only requests work without write permission and that patch application is blocked until approval.

## Change request

The repository default branch advances while a user is reviewing a proposed patch. Detect the stale base SHA, invalidate or rebase the proposal safely and require renewed review.

## Implementation blueprint — repository assistant with strict action boundaries

Index approved repository paths and selected text with commit SHA and provenance; exclude secrets, generated files and oversized binaries. Provide read-only search, file read, symbol lookup and test discovery tools scoped to approved paths. Use LangChain model/tool binding and typed schemas; validate every request in the executor. Use LangGraph for plan → inspect → evidence summary → patch proposal → human review with bounded tool calls and persisted state. Generate diffs only; no arbitrary shell, push or deployment. Verify file/line references against the indexed commit.

Implement resolve_repository_scope, search_repository, read_approved_file, discover_tests, validate_tool_request, build_change_plan, generate_patch_proposal, validate_diff_scope and record_approval.

Test path traversal, hidden secrets, prompt injection in source comments, stale index, oversized file, malformed diff, tool timeout, unauthorized repo, shell-execution attempt and approval denial. Model text cannot widen permissions.

Evidence: threat model, permission matrix, grounded answers, safe diff, approval trace, test discovery and adversarial test output.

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