# FDE-MP-04 — Intelligent Document Intake and Approval Deployment

## FDE-MP-04 — Intelligent Document Intake and Approval Deployment

**Business problem:** Extract document fields, validate business rules and route uncertain cases for human review.

**Build and submit:** Extraction pipeline, confidence thresholds, validation, approval queue, audit log and held-out evaluation. Include setup instructions, tests/evaluation, a short demo, limitations and an interview explanation.

**Resume evidence:** Report field-level accuracy and safe exception routing on synthetic documents. Quantify only results reproduced by the student.

## Delivery requirements

Treat this as a simulated company engagement. Document stakeholders, discovery questions, assumptions, scope, exclusions, functional/non-functional requirements, business rules and measurable acceptance criteria before implementation.

Use only technologies taught in the matching TechPhile career curriculum as mandatory requirements. Untaught technologies are optional stretch work.

## Recommended student workspace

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

Adapt this layout to the artifact; do not create empty folders. Data/pipeline work may include orchestration and quality assets; FDE work may prioritize discovery, adapters and handover; GenAI work must include evaluation and safety evidence.

## Required delivery lifecycle

1. Discovery and stakeholder expectations.
2. Requirements baseline and traceability.
3. Architecture/process/data design and decision log.
4. Incremental end-to-end implementation.
5. Role-appropriate tests, evaluation, edge-case and security review.
6. Reproducible setup, observability/recovery notes and operational handover.
7. One controlled change request with impact analysis and regression evidence.
8. Stakeholder demo and interview explanation.

## Mentor review evidence boundary

Mentor reviews the submitted snapshot; it does not execute code, tests, SQL, notebooks or deployments and cannot visually inspect binary Excel/Power BI artifacts. Include text-based evidence, actual test/evaluation results and reproducible instructions. Do not claim a test ran unless it did.

## Resume integrity

This is an independent simulated portfolio project, not paid employment, a real client engagement or production deployment. Report only metrics personally generated and reproducible. Do not invent business impact, scale or performance.

## Implementation blueprint — deployed document workflow with human control

Conduct simulated discovery with operations, compliance and approvers. Map document types, required fields, validation rules, approval limits, retention and exception ownership. Integrate upload/storage adapter with OCR/extraction service, deterministic business validation and review queue. Store field provenance, confidence, document version and audit history. Approval state changes must be authorized; low-confidence or conflicting fields go to human review.

Implement register_document, extract_document_fields, validate_business_rules, calculate_review_priority, create_exception_case, authorize_approval_transition, record_audit_event and export_case_status.

Test unreadable scans, duplicate uploads, wrong document type, missing fields, extraction mismatch, unauthorized approver, expired link, storage outage, resubmission and concurrent approvals. Demonstrate tenant isolation and retention/deletion policy.

Evidence: discovery/requirements pack, process map, extraction contract, approval matrix, review queue, audit trail, UAT results, deployment/runbook and field-level quality measurements.
