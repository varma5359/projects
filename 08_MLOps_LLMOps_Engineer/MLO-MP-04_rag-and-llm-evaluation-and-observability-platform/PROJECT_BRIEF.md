# MLOPS-MP-01 — Reproducible ML Lifecycle with Git, DVC, DagsHub and MLflow

## 1. Project classification
- **Track:** Dedicated MLOps
- **Level:** Advanced
- **Simulated client:** Orbit Mobility Analytics (fictional)
- **Business function:** Data Science / ML Engineering
- **Project status:** Assignment specification only; no implementation or results are supplied by this document.

## 2. Client scenario
A machine learning team has several experiments but cannot reliably reproduce a model because data snapshots, parameters, code revisions and metrics are scattered. Build a reproducible lifecycle around one completed ML pipeline (recommended: MLP-MP-02 or MLP-MP-03). The main outcome is traceability and repeatable pipeline execution, not a new modelling problem.

## 3. Dataset and data contract
Reuse a documented dataset and pipeline from one of the preceding ML pipeline projects. Keep raw data out of Git; track it with DVC and a configured remote. Store credentials in environment variables/secrets. Use synthetic data for automated CI smoke tests.

## 4. Project objectives
- Build a modular, reusable workflow with clear input/output contracts.
- Make data and model decisions explicit and reproducible.
- Separate exploratory analysis from reusable application code.
- Validate each stage with automated tests and useful logs.
- Document assumptions, limitations and handover instructions.

## 5. Required workflow
1. Create a clean Git repository with environment/dependency files, .gitignore, configuration and branch/commit conventions.
2. Initialize DVC; track raw and processed datasets and configure a local remote first, then a DagsHub remote if credentials are available.
3. Define dvc.yaml stages with explicit deps, params, outs and metrics: ingest/validate → clean/features → train → evaluate → export.
4. Use params.yaml for dataset paths, split seed, preprocessing choices, model candidates and tuning configuration.
5. Connect MLflow Tracking to record experiment names, run IDs, parameters, metrics, tags and artifacts for every candidate model.
6. Link each run to Git commit, DVC data version/hash and configuration so a model result can be traced to exact inputs.
7. Demonstrate dvc status, dvc dag, dvc repro, dvc metrics show and experiment comparison; reproduce a prior run after changing one parameter.
8. Document DagsHub setup, remote authentication, experiment UI and limitations. Do not claim a remote integration unless authenticated and tested.

## 6. Suggested function-level design
`initialize_versioning(), track_dataset_with_dvc(), validate_dvc_remote(), define_pipeline_stages(), load_parameters(), run_pipeline_stage(), log_mlflow_run(), attach_lineage_metadata(), compare_experiments(), reproduce_selected_run(), validate_reproducibility().`

Functions should have one clear responsibility, typed inputs/outputs where practical, deterministic behaviour where possible, and actionable exceptions. Prefer function-based modules; introduce classes only when a library or a clear design need requires them.

## 7. Suggested repository structure
```
mlops-01-reproducible-lifecycle/
├── README.md
├── dvc.yaml
├── params.yaml
├── requirements.txt
├── .gitignore
├── .env.example
├── data/{raw,interim,processed}/
├── src/{data,features,models,utils}/
├── reports/metrics/
├── tests/{test_pipeline_contract.py,test_reproducibility.py}
├── .github/workflows/
│   └── pipeline-smoke.yml
└── docs/{versioning_strategy.md,dvc_setup.md,mlflow_tracking.md,dagshub_setup.md,lineage.md}
```

The tree is a starting architecture. Keep generated data, model binaries, secrets and runtime logs out of Git unless the documented versioning strategy explicitly requires them. Do not create empty placeholder modules merely to match the tree.

## 8. Validation and test requirements
Data hashes and version changes; missing DVC remote; missing params; stage dependency correctness; reproducibility after clean checkout; MLflow run metadata; secrets absent from Git; failed stage propagation.

Use Pytest with small synthetic fixtures and temporary directories. Tests must not modify source datasets. Include positive, negative, boundary and failure-path cases. Never report a test as passed unless it was executed.

## 9. Expected deliverables
Git history; DVC-tracked datasets; DVC pipeline graph; MLflow experiment dashboard/runs; DagsHub remote evidence if configured; reproducibility report; setup/runbook.

## 10. Evaluation and acceptance criteria
Pipeline success/failure, stage duration, dataset hash/version, run ID, model metrics and artifact lineage. Model-quality metrics are inherited from selected ML pipeline and must not be fabricated.

The project is accepted when:
- [ ] Data hashes and version changes
- [ ] missing DVC remote
- [ ] missing params
- [ ] stage dependency correctness
- [ ] reproducibility after clean checkout
- [ ] MLflow run metadata
- [ ] secrets absent from Git
- [ ] failed stage propagation
- [ ] A new developer can follow the README to recreate the workflow from a clean checkout.
- [ ] The report clearly separates measured results, proposed thresholds and known limitations.

## 11. Technology alignment
Git/GitHub, DVC, DagsHub, MLflow, Python, YAML, Pytest and logging. FastAPI/Docker are not required in this project.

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
