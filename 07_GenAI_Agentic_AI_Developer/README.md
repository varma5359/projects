# GenAI / Agentic AI Engineer — Five Industry-Style Portfolio Assignments

**Audience:** Freshers and early-career developers building practical GenAI and agent engineering capability.  
**Core stack across this role:** Python, LangChain, LangGraph, LLM function/tool calling, MCP (Model Context Protocol), Pydantic, evaluation and observability. FastAPI and Streamlit may be used where useful.

These are five independent simulated enterprise assignments. They are not five chatbot tutorials: each has a distinct business workflow, architecture, tool boundary and evaluation problem.

## Required technology responsibilities

| Technology | Required use |
|---|---|
| LangChain | LLM/provider abstraction, prompt composition, structured output, retrievers and tool interfaces |
| LangGraph | Explicit stateful orchestration, nodes/edges, conditional routing, retries, checkpointing and human-in-the-loop |
| Function/tool calling | Typed, validated model-requested tool invocation with controlled results and error handling |
| MCP | A real MCP server/client boundary for capability discovery and tool/resource invocation |
| Pydantic | Input/output contracts and validation |
| Evaluation/observability | Reproducible quality, safety, reliability, latency and token-cost evidence |

Do not simply list these packages in requirements. Each project brief defines where they must be used and what evidence must be submitted. A simple direct function call may be used inside deterministic business logic, but the agent's model-mediated tool use must demonstrate tool-call selection, schema validation, execution and result hand-back.

## Project portfolio

### GAI-MP-01 — Enterprise Multi-Document RAG Knowledge Assistant
Permission-aware document ingestion and hybrid retrieval, grounded answers, citations, LangGraph abstention flow and MCP document search tools.

**Distinct competency:** RAG engineering, retrieval evaluation, document permissions and grounded response quality.

### GAI-MP-02 — Multi-Agent Research and Evidence Synthesis System
Specialist research workflow for planning, source discovery, evidence extraction, claim verification and human-approved report drafting.

**Distinct competency:** Multi-agent orchestration, evidence provenance, source quality and checkpointed human review.

### GAI-MP-03 — AI Software Repository Assistant with Controlled Tools
Repository navigation and explanation, safe read-only inspection, test discovery and reviewed patch proposals.

**Distinct competency:** Developer tooling, repository retrieval, least-privilege tools and safe patch workflow.

### GAI-MP-04 — Invoice and Procurement Operations Agent
Structured invoice extraction, PO/receipt reconciliation, exception handling and human-approved action preparation.

**Distinct competency:** Document-to-workflow automation, deterministic validation, financial controls and auditability.

### GAI-MP-05 — MCP-Based Enterprise Tool Integration Assistant
Runtime discovery and orchestration across ticketing, directory and knowledge/calendar MCP servers.

**Distinct competency:** MCP interoperability, dynamic tool discovery, authorization at server boundaries and multi-tool reliability.

## Recommended implementation sequence

1. GAI-MP-01 establishes LangChain, RAG, tool calling and a basic LangGraph state machine.
2. GAI-MP-02 develops multi-agent coordination, evidence handling and human-in-the-loop checkpoints.
3. GAI-MP-03 applies controlled tools to a software repository and introduces strict read/write boundaries.
4. GAI-MP-04 applies agents to a business process with deterministic reconciliation and consequential-action approval.
5. GAI-MP-05 deepens MCP interoperability with multiple servers, dynamic capability discovery and authorization.

Each project can still be completed independently; this sequence is a learning progression, not a dependency.

## Completion and resume standard

A project is not resume-ready merely because a tutorial was followed or a project brief was completed. The learner must implement it, explain architecture and trade-offs, show actual tool-call traces and LangGraph state transitions, run the documented tests/evaluations, and report only reproducible results. These are simulated portfolio projects, not paid employment or proof of production deployment.

## Detailed project briefs

- [GAI-MP-01 — Enterprise Multi-Document RAG Knowledge Assistant](GAI-MP-01_enterprise-multi-document-rag-knowledge-assistant/PROJECT_BRIEF.md)
- [GAI-MP-02 — Multi-Agent Research and Evidence Synthesis System](GAI-MP-02_multi-agent-research-and-evidence-synthesis-system/PROJECT_BRIEF.md)
- [GAI-MP-03 — AI Software Repository Assistant with Controlled Tools](GAI-MP-03_ai-software-repository-assistant-with-controlled-tools/PROJECT_BRIEF.md)
- [GAI-MP-04 — Invoice and Procurement Operations Agent](GAI-MP-04_invoice-and-procurement-operations-agent/PROJECT_BRIEF.md)
- [GAI-MP-05 — MCP-Based Enterprise Tool Integration Assistant](GAI-MP-05_mcp-based-enterprise-tool-integration-assistant/PROJECT_BRIEF.md)

## Strong implementation standard

The deliverable is a working LLM-powered application or bounded agent workflow, not a prompt-only demo.

- Use a provider/model abstraction, environment-based secrets, .env.example and deterministic mock mode for tests.
- Use LangChain for model integration, prompt templates, structured outputs and tool interfaces where appropriate.
- Use LangGraph for stateful workflows requiring routing, checkpointing, pause/resume, retries or human approval; do not force simple chains into graphs.
- Use MCP client/server for standard external tool boundaries. MCP discovery does not grant authorization.
- Tool calls require typed schemas, server-side validation, allowlists, identity/permission checks and timeouts.
- Treat user input, retrieved documents, tool output and model output as untrusted; enforce security in application code.
- Version evaluation datasets and test quality, grounding, citations, abstention, safety and adversarial cases.
- Trace prompt/model version, request ID, tokens, latency, retries and tool outcomes while redacting secrets.

Reference execution: User Request → Application Policy/Validation → LangGraph Workflow → LangChain Chat Model (LLM) → Tool-Call Decision → Local Tool or MCP Client/Server → Validated Tool Result → Graph State Update → LLM Response → Output Validation → Final Answer. The LLM proposes; application code authorizes and executes. Human approval is required for consequential side effects.

Experience progression: 0–1 year builds one bounded model use case and safe tool; 1–2 years adds RAG/multi-step workflow, checkpointing and access controls; 2–3 years demonstrates robust orchestration, MCP, adversarial tests, observability, cost controls and release evaluation. Paid APIs/cloud services remain optional.
