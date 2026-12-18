# FDE-MP-02 — Business Operations Workflow Integration

**Business problem:** Automate a customer workflow across CRM, ticketing and notifications with human approval.

**Build and submit:** Process discovery, API adapters, retries/idempotency, audit trail, exception queue, deployment and handover. Include setup instructions, tests/evaluation, a short demo, limitations and an interview explanation.

**Resume evidence:** Demonstrate end-to-end completion, failure recovery and measured simulated workflow timings. Quantify only results reproduced by the student.

## 1. Project overview and engagement context

This is a simulated enterprise customer engagement. Document stakeholders, discovery questions, assumptions, scope, exclusions, functional/non-functional requirements, business rules and measurable acceptance criteria before implementation. Use synthetic, public or properly licensed data only.

## 2. Delivery requirements and technology tiers

Use only technologies taught in the matching TechPhile career curriculum as mandatory requirements. Untaught technologies are optional stretch work. The existing project-specific stack and interfaces remain authoritative.

- **Core:** technologies already explicitly required by this project and the matching curriculum.
- **Supporting:** tools already identified for testing, documentation, deployment, integration or evidence.
- **Optional stretch:** technologies or methods marked optional/advanced in the existing requirements; not required for the core completion.

## 3. Recommended project folder structure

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

## 5. Implementation workflow — cross-system workflow integration

Map a process across mock CRM, ticketing and notification systems. Define canonical customer/case identifiers, state transitions, ownership, SLA clocks and permitted side effects. Implement orchestration with adapters for each external API, durable workflow state, idempotency keys, bounded retries, dead-letter/exception queue and reconciliation. Keep human approval before consequential updates or outbound messages. Provide an operator view for stalled and failed cases.

Implement `normalize_incoming_case`, `validate_transition`, `upsert_crm_record`, `create_ticket`, `schedule_notification`, `persist_workflow_checkpoint`, `retry_or_escalate` and `reconcile_system_state`.

## 6. Validation, acceptance and handover

Test partial success (CRM succeeded/ticket failed), timeout after remote write, duplicate webhook, out-of-order events, expired credentials, rate limit, retry exhaustion, manual correction and replay. Prove retries cannot create duplicate tickets or notifications.

Acceptance evidence: process map, sequence diagram, API contracts, state machine, idempotency design, exception queue, recovery transcript, UAT scripts and measured end-to-end workflow timings.

## 7. Experience-level implementation pathway (0–3 years)

- **0–1 years:** Implement the documented happy path across the named mock systems, with clear states and a human approval step.
- **1–2 years:** Add the specified adapters, durable checkpoints, retries, idempotency, exception handling, reconciliation and automated tests.
- **2–3 years:** Strengthen recovery after uncertain remote writes, auditability, observability, access control and operational handover without expanding the workflow scope.

## 8. Mentor review evidence boundary

Mentor reviews the submitted snapshot; it does not execute code, tests, SQL, notebooks or deployments and cannot visually inspect binary Excel/Power BI artifacts. Include text-based evidence, actual test/evaluation results and reproducible instructions. Do not claim a test ran unless it did.

## 9. Resume integrity

This is an independent simulated portfolio project, not paid employment, a real client engagement or production deployment. Report only metrics personally generated and reproducible. Do not invent business impact, scale or performance.
