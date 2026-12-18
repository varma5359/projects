# FDE-MP-01 — Enterprise Customer Support Knowledge Solution

**Business problem:** Conduct simulated customer discovery and deliver a grounded assistant over support knowledge with human escalation.

**Build and submit:** Discovery notes, requirements, connectors, ingestion, retrieval evaluation, API/UI, deployment and handover. Include setup instructions, tests/evaluation, a short demo, limitations and an interview explanation.

**Resume evidence:** Show customer-needs-to-acceptance traceability and retrieval results; label the scenario simulated. Quantify only results reproduced by the student.

## 1. Project overview and engagement context

This is a simulated enterprise customer engagement. Document stakeholders, discovery questions, assumptions, scope, exclusions, functional/non-functional requirements, business rules and measurable acceptance criteria before implementation. Use synthetic, public or properly licensed data only.

## 2. Delivery requirements and technology tiers

Use only technologies taught in the matching TechPhile career curriculum as mandatory requirements. Untaught technologies are optional stretch work. The existing project-specific stack and interfaces remain authoritative.

- **Core:** technologies already explicitly required by this project and the matching curriculum.
- **Supporting:** tools already identified for testing, documentation, deployment, integration or evidence.
- **Optional stretch:** technologies or methods marked optional/advanced in the existing requirements; not required for the core completion.

## 3. Recommended project folder structure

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

## 5. Implementation workflow — discovery-to-acceptance customer delivery

Simulate discovery with support leaders, agents and IT/security. Capture current workflow, knowledge sources, access groups, response-time expectations, escalation rules and prohibited data. Convert findings into traceable requirements and acceptance scenarios. Integrate mock ticketing and knowledge APIs through adapters; implement tenant-aware ingestion/search, grounded answer display and agent escalation. Respect source permissions and abstain when evidence is missing.

Implement `run_discovery_workshop`, `map_support_workflow`, `define_acceptance_criteria`, `connect_knowledge_source`, `connect_ticketing_api`, `enforce_tenant_access`, `create_escalation_case` and `generate_handover_pack`.

## 6. Validation, acceptance and handover

Test API pagination/rate limits, stale articles, permission changes, tenant leakage, unsupported questions, ticket API outage, duplicate escalation and knowledge-source deletion. Conduct UAT with scripted agent personas and record feedback/change decisions.

Acceptance evidence: discovery notes, AS-IS/TO-BE flow, requirements traceability, integration contracts, acceptance results, deployment/runbook, UAT sign-off simulation and measured retrieval/escalation performance.

## 7. Experience-level implementation pathway (0–3 years)

- **0–1 years:** Complete one knowledge source, one support workflow, basic grounded retrieval and a clear human escalation path. Explain the user need, data source, answer evidence and limitations.
- **1–2 years:** Complete the documented connectors, tenant/access checks, API/UI workflow, repeatable evaluation, failure handling and UAT evidence.
- **2–3 years:** Improve permission-change handling, observability, recovery, auditability, performance and deployment handover within the same workflow. Do not add unrelated product features.

## 8. Mentor review evidence boundary

Mentor reviews the submitted snapshot; it does not execute code, tests, SQL, notebooks or deployments and cannot visually inspect binary Excel/Power BI artifacts. Include text-based evidence, actual test/evaluation results and reproducible instructions. Do not claim a test ran unless it did.

## 9. Resume integrity

This is an independent simulated portfolio project, not paid employment, a real client engagement or production deployment. Report only metrics personally generated and reproducible. Do not invent business impact, scale or performance.
