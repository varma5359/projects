# DE-MP-01 — Multi-Source Retail Data Engineering Platform

## DE-MP-01 — Multi-Source Retail Data Engineering Platform

**Business problem and build:** Ingest CSV, REST API and relational sources; validate and publish warehouse tables. Deliver incremental ingestion, schema contracts, layered storage, dimensional model, orchestration and reconciliation.

**Resume evidence and guardrail:** Evidence: repeatable pipelines, data contracts and recovery steps.

**Required submission:** Working artifact; setup and execution README; relevant data/API/process definitions; reproducible tests or validation; findings/design decisions; limitations; short demo; interview explanation. Resume claims must be supported by the student's own verified results.

## Delivery requirements

Treat this as a simulated company engagement. Document stakeholders, discovery questions, assumptions, scope, exclusions, functional/non-functional requirements, business rules and measurable acceptance criteria before implementation.

Use only technologies taught in the matching TechPhile career curriculum as mandatory requirements. Untaught technologies are optional stretch work.

## Recommended student workspace

```text
de-mp-01/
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
