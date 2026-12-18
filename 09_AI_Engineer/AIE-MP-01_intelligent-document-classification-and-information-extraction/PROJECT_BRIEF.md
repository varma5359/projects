# AIE-MP-01 — Intelligent Document Classification and Information Extraction

## AIE-MP-01 — Intelligent Document Classification and Information Extraction

**Business problem:** Classify business documents and extract structured fields with confidence and validation.

**Build and submit:** Dataset curation, NLP/transformer baseline, extraction schema, evaluation, error analysis, API and human review. Include setup instructions, tests/evaluation, a short demo, limitations and an interview explanation.

**Resume evidence:** Report held-out precision/recall/F1 and field-level accuracy using licensed or synthetic documents. Quantify only results reproduced by the student.

## Delivery requirements

Treat this as a simulated company engagement. Document stakeholders, discovery questions, assumptions, scope, exclusions, functional/non-functional requirements, business rules and measurable acceptance criteria before implementation.

Use only technologies taught in the matching TechPhile career curriculum as mandatory requirements. Untaught technologies are optional stretch work.

## Recommended student workspace

```text
aie-mp-01/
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

Adapt the layout to the artifact; do not create empty folders. Model work should include dataset/model cards, leakage-safe evaluation, error analysis and reproducible inference. MLOps work should include versioned artifacts, CI/CD gates, monitoring, evaluation and operational evidence.

## Required delivery lifecycle

1. Discovery and stakeholder expectations.
2. Requirements baseline and traceability.
3. Architecture/data/model/service design and decision log.
4. Incremental end-to-end implementation.
5. Role-appropriate tests, evaluation, edge-case and security review.
6. Reproducible setup, observability/recovery notes and operational handover.
7. One controlled change request with impact analysis and regression evidence.
8. Stakeholder demo and interview explanation.

## Mentor review evidence boundary

Mentor reviews the submitted snapshot; it does not execute code, tests, SQL, notebooks or deployments and cannot visually inspect binary Excel/Power BI artifacts. Include text-based evidence, actual test/evaluation results and reproducible instructions. Do not claim a test ran unless it did.

## Resume integrity

This is an independent simulated portfolio project, not paid employment, a real client engagement or production deployment. Report only metrics personally generated and reproducible. Do not invent business impact, scale or performance.

## Implementation blueprint — document AI with field-level quality controls

Create a synthetic or licensed corpus of invoices, purchase orders and forms with document-level labels and field-level ground truth. Split by source/template/vendor so near-duplicate layouts do not leak across train and test. Build document-type classification baseline, then compare OCR + layout-aware extraction or a suitable pretrained document model. Normalize fields into a versioned Pydantic schema; preserve page/region provenance and confidence. Apply deterministic business validation after model extraction and route uncertain/conflicting fields to review.

Implement ingest_document, render_or_ocr_pages, classify_document, extract_candidate_fields, normalize_field_values, validate_document_schema, calculate_field_confidence and create_human_review_case.

Evaluate document macro-F1, field exact match, per-field precision/recall, numeric/date normalization and confidence-risk curves. Test rotated/blurred scans, unseen templates, missing pages, handwriting if in scope, duplicate documents, OCR failure and adversarial embedded instructions. Do not let extracted text trigger external actions.

Evidence: dataset card, split policy, baseline/model comparison, field-level report, error gallery, review threshold analysis, API contract and privacy/licensing notes.

## Implementation blueprint — document AI with field-level quality controls

Create a synthetic or licensed corpus of invoices, purchase orders and forms with document-level labels and field-level ground truth. Split by source/template/vendor so near-duplicate layouts do not leak across train and test. Build document-type classification baseline, then compare OCR + layout-aware extraction or a suitable pretrained document model. Normalize fields into a versioned Pydantic schema; preserve page/region provenance and confidence. Apply deterministic business validation after model extraction and route uncertain/conflicting fields to review.

Implement ingest_document, render_or_ocr_pages, classify_document, extract_candidate_fields, normalize_field_values, validate_document_schema, calculate_field_confidence and create_human_review_case.

Evaluate document macro-F1, field exact match, per-field precision/recall, numeric/date normalization and confidence-risk curves. Test rotated/blurred scans, unseen templates, missing pages, duplicate documents, OCR failure and adversarial embedded instructions. Extracted text must never trigger external actions.

Evidence: dataset card, split policy, baseline/model comparison, field-level report, error gallery, review threshold analysis, API contract and privacy/licensing notes.
