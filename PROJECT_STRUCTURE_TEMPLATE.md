# Project Structure Template

Adapt this structure to the artifact. Do not create empty folders merely to match a checklist.

```text
<project-id>/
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
├── src/          # application, pipeline or analysis code
├── data/         # synthetic/licensed/permitted data only
├── tests/        # automated checks or validation scripts
├── reports/      # reports and generated evidence
└── .env.example  # placeholders only; never commit secrets
```

## Document contents
- README: problem, scope, prerequisites, setup, run instructions, expected output and limitations.
- Discovery: stakeholders, questions, answers, assumptions and unresolved decisions.
- Requirements: numbered functional/non-functional requirements, business rules, acceptance criteria and traceability.
- Design: architecture/process/data flow, interfaces, decisions and trade-offs.
- Data dictionary: source, grain, field meaning, type, allowed values and sensitivity.
- Decision log: context, options, decision, reason and consequences.
- Validation: method, environment, expected/actual result, evidence and unresolved gap.
- Change request: request, reason, impact, decision, changes and regression evidence.
- Runbook: configuration, startup, health/quality checks, failures, recovery and safe stop.
- Handover: deliverables, demo, actual results, limitations and next steps.

## Role-specific adaptation
- Business Analyst: process models, BRD/FRD, user stories, KPI dictionary, traceability and UAT.
- Backend Developer: application source, API contract, schema/migrations, auth, automated tests and API docs.
- Data Analyst/Data Science: notebooks or analysis scripts, data-quality log, metric definitions, reproducible tables/charts and report.
- Data Engineer: ingestion/transformation jobs, data contracts, orchestration, reconciliation tests and runbook.
- FDE: discovery pack, integration adapters, customer workflow, acceptance evidence and handover.
- GenAI/Agentic AI: prompts/schemas, retrieval/tool tests, evaluation set, traces, safety controls and human-review path.
- MLOps/LLMOps: versioned pipelines/artifacts, CI/CD workflow, monitoring, evaluation gates and incident playbooks.
- AI/ML Engineer: dataset/model cards, training/inference pipeline, leakage-safe evaluation, error analysis and serving notes.

## Evidence rules
Record the exact method, environment, inputs, expected and actual results, pass/fail and follow-up. Never claim a test was run unless it was run. Screenshots and filenames alone are not proof. Never commit credentials, real personal data or private customer information.
