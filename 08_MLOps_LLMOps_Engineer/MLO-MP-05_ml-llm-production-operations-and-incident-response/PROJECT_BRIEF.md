# MLOPS-MP-02 — Automated ML CI/CD, Model API Deployment and Production Monitoring

## 1. Project classification
- **Track:** Dedicated MLOps
- **Level:** Advanced
- **Simulated client:** BluePeak Retail Intelligence (fictional)
- **Business function:** Data Science / ML Engineering
- **Project status:** Assignment specification only; no implementation or results are supplied by this document.

## 2. Client scenario
A model has been trained and versioned, but releases are manual. Changes can break the API, introduce an incompatible feature schema or degrade model quality without being detected. Build an automated quality-gated delivery workflow that validates code and model artifacts, packages a prediction API and supports controlled promotion and rollback.

## 3. Dataset and data contract
Use the approved model bundle from MLP-MP-02 or MLP-MP-03 and a synthetic API test dataset. Define the inference request schema, expected feature version, model version and sample monitoring fixtures. Never include production customer data or secrets in CI.

## 4. Project objectives
- Build a modular, reusable workflow with clear input/output contracts.
- Make data and model decisions explicit and reproducible.
- Separate exploratory analysis from reusable application code.
- Validate each stage with automated tests and useful logs.
- Document assumptions, limitations and handover instructions.

## 5. Required workflow
1. Define release architecture and API contract: /health, /ready, /model-info and /predict; specify request/response/error schemas and model metadata.
2. Build FastAPI inference service that loads the complete preprocessing-plus-model artifact once, validates inputs with Pydantic and returns prediction, optional probability, model_version and request_id.
3. Create Pytest unit, integration and API tests for valid/invalid payloads, missing artifact, incompatible schema, model load and prediction response.
4. Create GitHub Actions workflow for dependency install, lint/type/import checks, unit tests, API tests and a small synthetic pipeline smoke test on pull requests.
5. Build a Docker image with pinned dependencies and non-secret configuration. Scan/validate image build and run container smoke tests.
6. Define quality gates: all required tests pass, schema compatibility holds, model evaluation does not breach documented regression tolerance, and artifact metadata is present.
7. Demonstrate a release workflow using versioned model artifacts: candidate → validation → approved release. Keep previous known-good version available for rollback.
8. Instrument structured Python logs and service metrics: request count, error rate, latency, model version, prediction failures and data/schema validation failures. Avoid logging sensitive request payloads.
9. Simulate a failed release, API error spike or model quality regression; document alert, triage, rollback and post-incident review.

## 6. Suggested function-level design
`load_model_bundle(), validate_inference_schema(), create_prediction_app(), health_check(), readiness_check(), predict_request(), log_request_context(), run_quality_gates(), build_container(), deploy_candidate(), verify_release(), rollback_model_version(), generate_operations_report().`

Functions should have one clear responsibility, typed inputs/outputs where practical, deterministic behaviour where possible, and actionable exceptions. Prefer function-based modules; introduce classes only when a library or a clear design need requires them.

## 7. Suggested repository structure
```
mlops-02-automated-ml-delivery/
├── README.md
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .env.example
├── api/{main.py,schemas.py,model_loader.py}
├── src/{inference.py,logging_config.py,release_checks.py}
├── models/
│   └── README.md          # document artifact retrieval; do not commit secrets
├── tests/{test_api.py,test_schema.py,test_model_loader.py,test_health.py}
├── scripts/{smoke_test.py,rollback_demo.py}
├── .github/workflows/{ci.yml,release.yml}
├── reports/{test_results,release_validation}/
└── docs/{api_contract.md,quality_gates.md,monitoring.md,rollback_runbook.md,incident_report.md}
```

The tree is a starting architecture. Keep generated data, model binaries, secrets and runtime logs out of Git unless the documented versioning strategy explicitly requires them. Do not create empty placeholder modules merely to match the tree.

## 8. Validation and test requirements
API contract and schema compatibility; model artifact absent/corrupt; failed tests block release; container startup; secrets scanning; health vs readiness; latency/error measurement; rollback restores previous version.

Use Pytest with small synthetic fixtures and temporary directories. Tests must not modify source datasets. Include positive, negative, boundary and failure-path cases. Never report a test as passed unless it was executed.

## 9. Expected deliverables
FastAPI service; Docker image; CI workflow; release quality gates; Pytest report; logs/metrics report; release and rollback demonstration; incident runbook; reproducible local execution guide.

## 10. Evaluation and acceptance criteria
Test pass rate; build outcome; release gate outcome; API p50/p95 latency under documented test conditions; request error rate; readiness; model version; rollback duration. Mark targets as proposed and results as measured only after execution.

The project is accepted when:
- [ ] API contract and schema compatibility
- [ ] model artifact absent/corrupt
- [ ] failed tests block release
- [ ] container startup
- [ ] secrets scanning
- [ ] health vs readiness
- [ ] latency/error measurement
- [ ] rollback restores previous version
- [ ] A new developer can follow the README to recreate the workflow from a clean checkout.
- [ ] The report clearly separates measured results, proposed thresholds and known limitations.

## 11. Technology alignment
Python, FastAPI, Pydantic, Pytest, Git/GitHub Actions, Docker, logging, MLflow/DVC artifact references. Cloud deployment and external monitoring products are optional, not assumed.

Use only technologies actually covered by the relevant TechPhile role curriculum as mandatory. Anything not taught in the role syllabus must be labelled optional/stretch and must not block project completion.

## 12. Security, ethics and data governance
- Use public data with permitted terms or synthetic data; record provenance and licence.
- Never commit credentials, personal data or private client datasets.
- Do not infer causal relationships from predictive associations.
- Document model limitations, failure modes and intended/non-intended use.
- Keep predictions advisory in this simulated scenario; do not imply real client deployment or business impact.

## 13. Change request simulation
The client requests a new input field or a changed data-quality rule after the initial release. Record the request, impact on schema/features/model/API/tests, compatibility implications, estimate and approval decision before implementation.

## 14. Stakeholder handover
Present the architecture, data contract, pipeline execution, validation evidence, known limitations, operational ownership and next-step recommendations. Include a short demo script and interview explanation covering the business problem, technical decisions, trade-offs and what you personally implemented.

## 15. Resume and portfolio integrity
Describe this as a simulated portfolio project. State the actual tools and components implemented. Do not claim employment, production traffic, real client outcomes, model performance or deployment unless independently completed and evidenced.
