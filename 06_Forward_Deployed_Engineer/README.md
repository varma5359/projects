# Forward Deployed Engineer — Five Major Portfolio Projects

**Audience:** Freshers and candidates with 0–1 year of experience.  
**Suggested tools:** Python, FastAPI, SQL, APIs, LLM/RAG, Docker, cloud, observability, discovery

These are independent portfolio assignments. Students build, validate and explain their own work.

## FDE-MP-01 — Enterprise Customer Support Knowledge Solution

**Business problem:** Conduct simulated customer discovery and deliver a grounded assistant over support knowledge with human escalation.

**Build and submit:** Discovery notes, requirements, connectors, ingestion, retrieval evaluation, API/UI, deployment and handover. Include setup instructions, tests/evaluation, a short demo, limitations and an interview explanation.

**Resume evidence:** Show customer-needs-to-acceptance traceability and retrieval results; label the scenario simulated. Quantify only results reproduced by the student.

## FDE-MP-02 — Business Operations Workflow Integration

**Business problem:** Automate a customer workflow across CRM, ticketing and notifications with human approval.

**Build and submit:** Process discovery, API adapters, retries/idempotency, audit trail, exception queue, deployment and handover. Include setup instructions, tests/evaluation, a short demo, limitations and an interview explanation.

**Resume evidence:** Demonstrate end-to-end completion, failure recovery and measured simulated workflow timings. Quantify only results reproduced by the student.

## FDE-MP-03 — Enterprise Data Integration and Decision Support Deployment

**Business problem:** Connect operational sources and deliver a governed reporting dataset and decision-support view.

**Build and submit:** Source inventory, mappings, ETL, reconciliation, access controls, KPI definitions, deployment and runbook. Include setup instructions, tests/evaluation, a short demo, limitations and an interview explanation.

**Resume evidence:** Show source-to-target reconciliation and customer acceptance evidence. Quantify only results reproduced by the student.

## FDE-MP-04 — Intelligent Document Intake and Approval Deployment

**Business problem:** Extract document fields, validate business rules and route uncertain cases for human review.

**Build and submit:** Extraction pipeline, confidence thresholds, validation, approval queue, audit log and held-out evaluation. Include setup instructions, tests/evaluation, a short demo, limitations and an interview explanation.

**Resume evidence:** Report field-level accuracy and safe exception routing on synthetic documents. Quantify only results reproduced by the student.

## FDE-MP-05 — Field Service Operations Copilot and Integration

**Business problem:** Help field teams retrieve instructions, check parts and update work orders through controlled tools.

**Build and submit:** Workflow discovery, work-order API, retrieval, tool permissions, interface, observability and operational handover. Include setup instructions, tests/evaluation, a short demo, limitations and an interview explanation.

**Resume evidence:** Demonstrate workflows, tool reliability, permissions and user acceptance. Quantify only results reproduced by the student.


## Completion standard
A project is not resume-ready merely because a student followed a tutorial. The student must explain architecture, decisions, trade-offs, evaluation, failures and individual contribution.

## Trainer security
Do not store answer keys, completed reference solutions or confidential grading materials in this public repository. Keep Trainer Packs private with server-side authorization.

## Detailed project briefs

- [FDE-MP-01 — Enterprise Customer Support Knowledge Solution](FDE-MP-01_enterprise-customer-support-knowledge-solution/PROJECT_BRIEF.md)
- [FDE-MP-02 — Business Operations Workflow Integration](FDE-MP-02_business-operations-workflow-integration/PROJECT_BRIEF.md)
- [FDE-MP-03 — Enterprise Data Integration and Decision Support Deployment](FDE-MP-03_enterprise-data-integration-and-decision-support-deployment/PROJECT_BRIEF.md)
- [FDE-MP-04 — Intelligent Document Intake and Approval Deployment](FDE-MP-04_intelligent-document-intake-and-approval-deployment/PROJECT_BRIEF.md)
- [FDE-MP-05 — Field Service Operations Copilot and Integration](FDE-MP-05_field-service-operations-copilot-and-integration/PROJECT_BRIEF.md)

## Strong implementation standard — customer-facing solution delivery

FDE work is measured by turning an ambiguous customer problem into an accepted, supportable solution. It is not simply building an AI demo or deploying someone else's model.

- Start with discovery: stakeholder map, workflow observation, current-state pain points, constraints, success measures and explicit out-of-scope items.
- Convert findings into requirements, process maps, integration contracts, acceptance tests and a delivery plan.
- Build adapters around customer-like APIs/data sources; handle authentication, pagination, rate limits, retries, idempotency, schema mapping and partial failure.
- Keep customer data isolated by tenant, least-privilege access and auditable operations. Use synthetic data in portfolio work.
- Demonstrate deployment/release, configuration, secrets handling, health checks, logs/metrics, runbooks, support escalation and rollback.
- Include UAT, feedback triage, change requests, training/handover and measurable sign-off evidence.
- Design for constrained customer environments: local-first option, network restrictions, data residency, latency and limited compute.
- Report only measured results from the simulation. Never imply a real client engagement or claim production customer impact.

Role boundary: FDE owns discovery, solution architecture, integrations, deployment, adoption and customer handover. GenAI builds agent/RAG capabilities; Backend builds reusable product APIs; Data Engineer builds data platforms. FDE may integrate these components but must demonstrate the customer delivery layer.

Experience progression: 0–1 year delivers a bounded integration with clear requirements and acceptance tests; 1–2 years handles multiple systems, auth, failure recovery and UAT; 2–3 years leads a complex rollout with security, observability, change management, support and trade-off decisions.
