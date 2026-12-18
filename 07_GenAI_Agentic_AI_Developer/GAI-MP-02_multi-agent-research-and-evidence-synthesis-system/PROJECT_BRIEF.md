# GAI-MP-02 — Multi-Agent Research and Evidence Synthesis System

**Simulated client:** Northstar Market Intelligence  
**Business scenario:** Analysts spend hours collecting sources, extracting claims, comparing evidence and preparing research briefs. Build a bounded research workflow that gathers permitted sources, tracks provenance, checks claims and drafts an evidence-backed report for human review.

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

1. Accept a research brief with question, geography, date window, permitted domains/source types, exclusions and required report sections.
2. Define specialist responsibilities: planner, source researcher, evidence extractor, claim verifier and report synthesizer. Agents must not duplicate each other's responsibilities.
3. Use LangChain for model adapters, structured prompts, output schemas and research-tool bindings.
4. Use LangGraph to orchestrate explicit state: plan → retrieve sources → extract claims → verify claims → assess coverage → draft → human review. Add conditional loops only for missing evidence and enforce a maximum research budget/iteration count.
5. Implement tool calling for search_sources, open_source, extract_claims, compare_claims and calculate_source_coverage. Record source URL, title, publisher, publication date, access date and exact supporting passage reference.
6. Expose source registry and approved internal research tools through an MCP server; use an MCP client in the workflow to discover and invoke tools. Clearly separate public-source tools from internal data tools.
7. Add a human approval interrupt before report publication/export. A reviewer can approve, request more evidence or reject; preserve checkpoint state and resume the graph after review.

## Example interfaces

- `create_research_plan(brief: ResearchBrief) -> ResearchPlan`
- `search_sources(query: str, allowed_domains: list[str], date_from: date, date_to: date) -> list[SourceRecord]`
- `extract_claims(source: SourceRecord) -> list[EvidenceClaim]`
- `verify_claim(claim: EvidenceClaim, corroborating_sources: list[SourceRecord]) -> ClaimAssessment`
- `synthesize_report(state: ResearchState) -> DraftReport`

## Evaluation and acceptance

Prepare at least 30 research briefs with gold source sets and expected claims. Measure source coverage, claim support precision, unsupported-claim rate, citation validity, contradiction detection, reviewer edit/rejection rate and cost per completed brief. Include stale-source, contradictory-source, empty-results, tool-timeout and malicious-page tests. Every factual paragraph in the draft must link to evidence; unsupported claims must be labelled or omitted.

## Change request

A stakeholder narrows the allowed source domains and requires a newer publication window. Demonstrate how the plan, tool policy, cached evidence and evaluation set change, with no use of disallowed sources.

## Implementation blueprint — bounded research with provenance

Define request scope, allowed sources, freshness rules, output schema and stop conditions. Create LangGraph state for task, plan, source registry, evidence, unresolved claims, budget, step count and review status. Validate a bounded plan before execution. Research tools gather evidence with source ID/URL, retrieval time and publication date. Extract claims, verify support and contradictions, route high-impact uncertainty to a human checkpoint, then synthesize only accepted evidence with claim-level citations.

Implement validate_research_request, create_research_plan, collect_source_evidence, extract_claims, verify_claim_support, route_for_human_review, synthesize_cited_report and enforce_workflow_budget. Distinguish model suggestions from trusted tool observations.

Test source outage, duplicates, conflicting dates, fabricated citation attempts, empty evidence, malicious webpage instructions, exceeded budgets, verifier disagreement and interrupted workflow resume. Stop or request review rather than inventing evidence.

Evidence: graph/state diagram, checkpoint/resume walkthrough, evidence ledger, freshness policy, claim-verification examples, review record and citation/unsupported-claim metrics.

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