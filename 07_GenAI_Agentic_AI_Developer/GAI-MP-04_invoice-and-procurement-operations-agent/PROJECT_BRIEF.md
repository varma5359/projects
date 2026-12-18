# GAI-MP-04 — Invoice and Procurement Operations Agent

**Simulated client:** Cedarline Procurement Operations  
**Business scenario:** A procurement team receives supplier invoices, purchase orders and goods-received records in inconsistent formats. Build an agentic workflow to extract fields, reconcile records, identify exceptions and prepare actions, without autonomously approving payments or changing financial records.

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

1. Accept synthetic PDF/image invoices, purchase-order records and goods-received records. Define schemas for supplier, invoice number/date, currency, line items, tax, total, PO reference and received quantity.
2. Use OCR/document parsing as a replaceable service; use LangChain structured extraction and Pydantic validation. Preserve source page and bounding/field evidence where available.
3. Use LangGraph to orchestrate intake → extraction → schema validation → supplier/PO lookup → line matching → tolerance checks → exception classification → human review → approved action preparation.
4. Implement function/tool calling for lookup_supplier, fetch_purchase_order, fetch_goods_receipt, calculate_invoice_variance and create_exception_case. Separate read-only tools from write/action tools.
5. Expose procurement lookup and case-management operations through MCP with typed schemas; connect via MCP client and enforce role scopes on each tool.
6. Define configurable tolerances for price, quantity, tax and currency; never silently auto-correct a mismatch. Duplicate invoice detection must consider supplier, invoice number, amount and date.
7. Require explicit human approval before creating/updating a payable or sending a supplier communication. Use idempotency keys for any approved write action; log before/after references and actor.
8. Provide exception queue, evidence bundle and audit trail. Handle partial extraction, missing PO, over/under delivery, duplicate invoice, currency mismatch and supplier mismatch.

## Example interfaces

- `extract_invoice(document_id: str) -> InvoiceExtraction`
- `fetch_purchase_order(po_number: str, supplier_id: str) -> PurchaseOrder`
- `match_invoice(invoice: InvoiceExtraction, po: PurchaseOrder, receipt: GoodsReceipt) -> MatchResult`
- `calculate_variance(invoice: InvoiceExtraction, reference: PurchaseOrder) -> list[Variance]`
- `prepare_approval_case(match: MatchResult) -> ApprovalCase`

## Evaluation and acceptance

Create at least 50 synthetic invoice cases including clean, low-quality scan, missing fields, duplicate, partial receipt, price variance, tax discrepancy and malicious embedded instruction. Measure field-level precision/recall, exact-match rate for totals, PO matching accuracy, exception recall, false approval rate and end-to-end processing time. Acceptance requires zero autonomous payment approvals in all test scenarios and proof that unauthorized users cannot invoke write tools.

## Change request

A supplier changes invoice layout and the finance team adjusts tolerance rules. Demonstrate schema/config adaptation, regression evaluation and preservation of the approval boundary.

## Implementation blueprint — extraction plus controlled procurement workflow

Prepare synthetic invoices, purchase orders and goods-received notes with ground-truth fields. Extract candidate fields with page/region provenance and confidence; separate OCR from LLM classification. Validate with typed schemas, vendor rules, currency precision and required-field policies. Reconcile invoice lines against PO and receipt quantities/prices using deterministic code. The LLM may explain exceptions but cannot authorize financial actions. Route mismatches, low confidence, duplicates and missing receipts to human review. Use LangGraph for extraction → validation → reconciliation → exception review → approval-ready summary with checkpoint/resume. Keep payable updates and supplier messages mocked.

Implement extract_invoice_fields, normalize_invoice, validate_invoice_schema, match_vendor, reconcile_po_receipt_invoice, classify_exception, create_review_case and build_approval_packet.

Test poor scans, missing tax fields, duplicate invoice, currency mismatch, partial receipt, overbilling, PO mismatch, document prompt injection, low confidence and repeated approval. No automatic payment or external supplier communication.

Evidence: ground-truth set, field precision/recall, reconciliation examples, exception queue, reviewer log, graph trace and security tests. Separate extraction accuracy from reconciliation correctness.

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