# FDE-MP-02 — Business Operations Workflow Integration

## FDE-MP-02 — Business Operations Workflow Integration

**Business problem:** Automate a customer workflow across CRM, ticketing and notifications with human approval.

**Build and submit:** Process discovery, API adapters, retries/idempotency, audit trail, exception queue, deployment and handover. Include setup instructions, tests/evaluation, a short demo, limitations and an interview explanation.

**Resume evidence:** Demonstrate end-to-end completion, failure recovery and measured simulated workflow timings. Quantify only results reproduced by the student.

## Delivery requirements

Treat this as a simulated company engagement. Document stakeholders, discovery questions, assumptions, scope, exclusions, functional/non-functional requirements, business rules and measurable acceptance criteria before implementation.

Use only technologies taught in the matching TechPhile career curriculum as mandatory requirements. Untaught technologies are optional stretch work.

## Recommended student workspace

```text
fde-mp-02/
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

## Implementation blueprint — cross-system workflow integration

Map a process across mock CRM, ticketing and notification systems. Define canonical customer/case identifiers, state transitions, ownership, SLA clocks and permitted side effects. Implement orchestration with adapters for each external API, durable workflow state, idempotency keys, bounded retries, dead-letter/exception queue and reconciliation. Keep human approval before consequential updates or outbound messages. Provide an operator view for stalled and failed cases.

Implement normalize_incoming_case, validate_transition, upsert_crm_record, create_ticket, schedule_notification, persist_workflow_checkpoint, retry_or_escalate and reconcile_system_state.

Test partial success (CRM succeeded/ticket failed), timeout after remote write, duplicate webhook, out-of-order events, expired credentials, rate limit, retry exhaustion, manual correction and replay. Prove retries cannot create duplicate tickets or notifications.

Evidence: process map, sequence diagram, API contracts, state machine, idempotency design, exception queue, recovery transcript, UAT scripts and measured end-to-end workflow timings.
