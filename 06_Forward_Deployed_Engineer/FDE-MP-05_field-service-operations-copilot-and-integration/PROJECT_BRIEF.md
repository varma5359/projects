# FDE-MP-05 — Field Service Operations Copilot and Integration

## FDE-MP-05 — Field Service Operations Copilot and Integration

**Business problem:** Help field teams retrieve instructions, check parts and update work orders through controlled tools.

**Build and submit:** Workflow discovery, work-order API, retrieval, tool permissions, interface, observability and operational handover. Include setup instructions, tests/evaluation, a short demo, limitations and an interview explanation.

**Resume evidence:** Demonstrate workflows, tool reliability, permissions and user acceptance. Quantify only results reproduced by the student.

## Delivery requirements

Treat this as a simulated company engagement. Document stakeholders, discovery questions, assumptions, scope, exclusions, functional/non-functional requirements, business rules and measurable acceptance criteria before implementation.

Use only technologies taught in the matching TechPhile career curriculum as mandatory requirements. Untaught technologies are optional stretch work.

## Recommended student workspace

```text
fde-mp-05/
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

## Implementation blueprint — field operations integration and adoption

Simulate dispatchers, technicians and operations managers. Map work-order lifecycle, technician identity, asset manuals, parts availability, offline/low-connectivity conditions and escalation policies. Integrate mock work-order, inventory and knowledge APIs. Provide a field-facing interface that retrieves instructions, checks part availability and proposes work-order updates; require confirmation and authorization before writes. Support sync status, conflict resolution and audit history.

Implement get_assigned_work_orders, retrieve_asset_instructions, check_part_availability, validate_technician_scope, propose_work_order_update, confirm_and_submit_update, queue_offline_action and reconcile_offline_changes.

Test expired tokens, technician access to another region, inventory outage, stale manual, duplicate work-order update, offline edits, conflicting updates, retry after uncertain response and unsafe instruction. Model output cannot override safety procedures or technician authorization.

Evidence: stakeholder map, workflow diagram, integration contracts, permission matrix, offline/conflict demo, UAT feedback, rollout/training plan, operational dashboard and support handover.
