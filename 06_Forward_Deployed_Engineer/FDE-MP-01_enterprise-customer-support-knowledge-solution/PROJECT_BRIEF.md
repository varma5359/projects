# FDE-MP-01 — Enterprise Customer Support Knowledge Solution

## FDE-MP-01 — Enterprise Customer Support Knowledge Solution

**Business problem:** Conduct simulated customer discovery and deliver a grounded assistant over support knowledge with human escalation.

**Build and submit:** Discovery notes, requirements, connectors, ingestion, retrieval evaluation, API/UI, deployment and handover. Include setup instructions, tests/evaluation, a short demo, limitations and an interview explanation.

**Resume evidence:** Show customer-needs-to-acceptance traceability and retrieval results; label the scenario simulated. Quantify only results reproduced by the student.

## Delivery requirements

Treat this as a simulated company engagement. Document stakeholders, discovery questions, assumptions, scope, exclusions, functional/non-functional requirements, business rules and measurable acceptance criteria before implementation.

Use only technologies taught in the matching TechPhile career curriculum as mandatory requirements. Untaught technologies are optional stretch work.

## Recommended student workspace

```text
fde-mp-01/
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

## Implementation blueprint — discovery-to-acceptance customer delivery

Simulate a customer engagement with support leaders, agents and IT/security. Capture current workflow, knowledge sources, access groups, response-time expectations, escalation rules and prohibited data. Convert findings into requirements traceability and acceptance scenarios. Integrate mock ticketing and knowledge APIs through adapters; implement tenant-aware ingestion/search, grounded answer display and agent escalation. Respect source permissions and abstain when evidence is missing.

Implement run_discovery_workshop, map_support_workflow, define_acceptance_criteria, connect_knowledge_source, connect_ticketing_api, enforce_tenant_access, create_escalation_case and generate_handover_pack.

Test API pagination/rate limits, stale articles, permission changes, tenant leakage, unsupported questions, ticket API outage, duplicate escalation and knowledge-source deletion. Conduct UAT with scripted agent personas and record feedback/change decisions.

Evidence: discovery notes, AS-IS/TO-BE flow, requirements traceability, integration contracts, acceptance results, deployment/runbook, UAT sign-off simulation and measured retrieval/escalation performance. Do not present as a real client deployment.
