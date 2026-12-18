# GAI-MP-01 — Enterprise Multi-Document RAG Knowledge Assistant

**Simulated client:** Meridian Industrial Services  
**Business scenario:** Employees waste time locating current procedures, maintenance manuals, safety policies and approved operating instructions spread across PDFs, DOCX files and versioned knowledge pages. Build a permission-aware assistant that answers with traceable evidence and refuses unsupported answers.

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

1. Ingest a controlled corpus containing policy PDFs, SOP DOCX files, FAQ pages and metadata CSV. Define document_id, title, source_uri, department, classification, version, effective_from, effective_to and owner.
2. Parse, normalize and chunk documents with configurable chunk size/overlap; preserve page/section/source offsets and document version.
3. Build embeddings and a hybrid retrieval path (keyword + vector); apply department/classification filters before retrieved content reaches the model.
4. Use LangChain loaders, text splitters, retrievers, prompt templates and structured output parsing. Define a typed answer with answer, citations, confidence rationale and abstain flag.
5. Use LangGraph nodes for query validation → identity/context resolution → retrieval → evidence sufficiency check → answer generation → citation validation → final response. Route to clarification or abstention when evidence is insufficient.
6. Implement function/tool calling for search_documents, fetch_document_section and get_document_version. Expose at least search/fetch through a read-only MCP server and consume it through an MCP client.
7. Add document-level authorization tests, stale-version handling, citation/page verification and prompt-injection tests using hostile text embedded in retrieved documents.

## Example interfaces

- `search_documents(query: str, department: str, classification_max: str, top_k: int) -> list[RetrievedChunk]`
- `fetch_document_section(document_id: str, version: str, section_id: str) -> SourceSection`
- `validate_citations(answer: AnswerDraft, evidence: list[RetrievedChunk]) -> CitationValidation`
- `answer_question(request: QuestionRequest) -> GroundedAnswer`

## Evaluation and acceptance

Create at least 50 representative questions: direct lookup, multi-document synthesis, conflicting versions, unauthorized source, no-answer and adversarial prompt cases. Report Recall@k, MRR or nDCG for retrieval, citation precision, answer faithfulness, abstention correctness and p50/p95 latency. Include a test proving a user cannot retrieve a restricted department's content even when they ask for it explicitly. Do not treat a fluent answer as a correct answer.

## Change request

A policy owner changes a document's effective date and supersedes its previous version. Demonstrate re-indexing/invalidation, auditability and regression evaluation without mixing old and current evidence.

## Implementation blueprint — measurable, permission-aware RAG

Create a versioned PDF/DOCX/Markdown corpus with document ID, version, owner, access groups and effective date. Extract text with page/section provenance; quarantine unreadable files. Apply configurable chunking with stable IDs and version metadata. Evaluate lexical and vector retrieval separately, then hybrid retrieval/reranking. Enforce document authorization before context reaches the LLM. Generate cited answers only from retrieved evidence and abstain on insufficient/conflicting evidence.

Implement ingest_document, extract_with_provenance, chunk_document, index_chunks, retrieve_authorized_chunks, rerank_candidates, build_grounded_prompt, validate_citations and evaluate_rag_case with typed document/chunk/query/answer models.

Test corrupt/scanned PDFs, duplicate versions, stale policies, conflicting sources, empty retrieval, document prompt injection, unauthorized groups, broken citations, unsupported questions and vector-store outage. Documents cannot grant themselves access or override system policy.

Evidence: corpus manifest, extraction/chunk examples, lexical/vector/hybrid comparison, authorization tests, citations, abstention demo and labelled evaluation report.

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