# FDE-MP-04 — Intelligent Document Intake and Approval Deployment

**Business problem:** Extract document fields, validate business rules and route uncertain cases for human review.

**Build and submit:** Extraction pipeline, confidence thresholds, validation, approval queue, audit log and held-out evaluation. Include setup instructions, tests/evaluation, a short demo, limitations and an interview explanation.

**Resume evidence:** Report field-level accuracy and safe exception routing on synthetic documents. Quantify only results reproduced by the student.

## 1. Project overview and engagement context

This is a simulated enterprise customer engagement. Document stakeholders, discovery questions, assumptions, scope, exclusions, functional/non-functional requirements, business rules and measurable acceptance criteria before implementation. Use synthetic, public or properly licensed data only.

## 2. Delivery requirements and technology tiers

Use only technologies taught in the matching TechPhile career curriculum as mandatory requirements. Untaught technologies are optional stretch work. The existing project-specific stack and interfaces remain authoritative.

- **Core:** technologies already explicitly required by this project and the matching curriculum.
- **Supporting:** tools already identified for testing, documentation, deployment, integration or evidence.
- **Optional stretch:** technologies or methods marked optional/advanced in the existing requirements; not required for the core completion.

## 3. Recommended project folder structure

```text
fde-mp-04/
├── README.md
├── docs/
│   ├── discovery-notes.md
│   ├── requirements.md
│   ├── architecture-or-process-design.md
│   ├── data-dictionary.md
│   ├── decision-log.md
│   ├── test-and-validation-report.md
│   ├── change-request.md
│   ├── deployment-and-runbook.md
│   └── final-handover.md
├── src/                 # role-appropriate implementation
├── data/                # synthetic/permitted data only
├── tests/               # tests or validation scripts
└── reports/             # outputs and evidence
```

Adapt the layout to the actual artifact; do not create empty folders merely to satisfy a template.

## 4. Required delivery lifecycle

1. Discovery and stakeholder expectations.
2. Requirements baseline and traceability.
3. Architecture/process/data design and decision log.
4. Incremental end-to-end implementation.
5. Role-appropriate tests, evaluation, edge-case and security review.
6. Reproducible setup, observability/recovery notes and operational handover.
7. One controlled change request with impact analysis and regression evidence.
8. Stakeholder demo and interview explanation.

## 5. Implementation workflow — deployed document workflow with human control

Conduct simulated discovery with operations, compliance and approvers. Map document types, required fields, validation rules, approval limits, retention and exception ownership. Integrate upload/storage adapter with OCR/extraction service, deterministic business validation and review queue. Store field provenance, confidence, document version and audit history. Approval state changes must be authorized; low-confidence or conflicting fields go to human review.

Implement `register_document`, `extract_document_fields`, `validate_business_rules`, `calculate_review_priority`, `create_exception_case`, `authorize_approval_transition`, `record_audit_event` and `export_case_status`.

## 6. Validation, acceptance and handover

Test unreadable scans, duplicate uploads, wrong document type, missing fields, extraction mismatch, unauthorized approver, expired link, storage outage, resubmission and concurrent approvals. Demonstrate tenant isolation and retention/deletion policy.

Acceptance evidence: discovery/requirements pack, process map, extraction contract, approval matrix, review queue, audit trail, UAT results, deployment/runbook and field-level quality measurements.

## 7. Experience-level implementation pathway (0–3 years)

- **0–1 years:** Process a small synthetic document set, extract the existing required fields, validate them and route uncertain records to a human.
- **1–2 years:** Complete the documented upload, extraction, approval queue, audit history, validation and held-out evaluation.
- **2–3 years:** Improve authorization, traceability, reliability, retention controls, monitoring and safe recovery within the existing approval workflow.

## 8. Mentor review evidence boundary

Mentor reviews the submitted snapshot; it does not execute code, tests, SQL, notebooks or deployments and cannot visually inspect binary Excel/Power BI artifacts. Include text-based evidence, actual test/evaluation results and reproducible instructions. Do not claim a test ran unless it did.

## 9. Resume integrity

This is an independent simulated portfolio project, not paid employment, a real client engagement or production deployment. Report only metrics personally generated and reproducible. Do not invent business impact, scale or performance.
