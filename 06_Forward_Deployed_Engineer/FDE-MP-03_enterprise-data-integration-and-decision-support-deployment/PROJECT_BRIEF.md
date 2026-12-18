# FDE-MP-03 — Enterprise Data Integration and Decision Support Deployment

**Business problem:** Connect operational sources and deliver a governed reporting dataset and decision-support view.

**Build and submit:** Source inventory, mappings, ETL, reconciliation, access controls, KPI definitions, deployment and runbook. Include setup instructions, tests/evaluation, a short demo, limitations and an interview explanation.

**Resume evidence:** Show source-to-target reconciliation and customer acceptance evidence. Quantify only results reproduced by the student.

## 1. Project overview and engagement context

This is a simulated enterprise customer engagement. Document stakeholders, discovery questions, assumptions, scope, exclusions, functional/non-functional requirements, business rules and measurable acceptance criteria before implementation. Use synthetic, public or properly licensed data only.

## 2. Delivery requirements and technology tiers

Use only technologies taught in the matching TechPhile career curriculum as mandatory requirements. Untaught technologies are optional stretch work. The existing project-specific stack and interfaces remain authoritative.

- **Core:** technologies already explicitly required by this project and the matching curriculum.
- **Supporting:** tools already identified for testing, documentation, deployment, integration or evidence.
- **Optional stretch:** technologies or methods marked optional/advanced in the existing requirements; not required for the core completion.

## 3. Recommended project folder structure

```text
fde-mp-03/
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

## 5. Implementation workflow — customer data integration and reporting rollout

Inventory customer-like operational sources and owners. Agree on business definitions, source grain, refresh cadence, data sensitivity and access roles. Build adapters and a staged integration pipeline with source-to-target mappings, validation, reconciliation and tenant-aware access. Publish a governed reporting dataset and decision-support view with KPI definitions and freshness indicators. Make deployment configuration environment-specific without code edits.

Implement `inventory_source`, `validate_connection`, `extract_source_page`, `map_customer_fields`, `standardize_records`, `reconcile_source_target`, `publish_reporting_dataset` and `check_data_freshness`.

## 6. Validation, acceptance and handover

Test source schema drift, duplicate records, late updates, missing identifiers, timezone/currency mismatches, API pagination, partial load, access denial and stale dashboard data. Reconcile counts and key financial/operational totals before acceptance.

Acceptance evidence: source inventory, mapping specification, data-flow diagram, KPI dictionary, reconciliation report, role/access matrix, deployment checklist, UAT sign-off and support runbook.

## 7. Experience-level implementation pathway (0–3 years)

- **0–1 years:** Integrate one representative source, map and validate fields, publish a small governed dataset and explain its grain and KPIs.
- **1–2 years:** Complete the documented sources, transformations, access controls, reconciliation, repeatable runs and UAT checks.
- **2–3 years:** Improve schema-drift handling, lineage, freshness monitoring, recovery, least-privilege access and operational handover within the same integration scope.

## 8. Mentor review evidence boundary

Mentor reviews the submitted snapshot; it does not execute code, tests, SQL, notebooks or deployments and cannot visually inspect binary Excel/Power BI artifacts. Include text-based evidence, actual test/evaluation results and reproducible instructions. Do not claim a test ran unless it did.

## 9. Resume integrity

This is an independent simulated portfolio project, not paid employment, a real client engagement or production deployment. Report only metrics personally generated and reproducible. Do not invent business impact, scale or performance.
