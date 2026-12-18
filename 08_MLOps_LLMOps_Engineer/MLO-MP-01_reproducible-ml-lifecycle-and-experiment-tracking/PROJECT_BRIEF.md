# MLOPS-MP-01 — Enterprise ML Lifecycle, Data/Model Versioning and Reproducible Training Platform

**Track:** Dedicated MLOps  
**Level:** Advanced — designed to demonstrate responsibilities commonly expected of an engineer with approximately three years of practical MLOps exposure  
**Simulated organization:** Orbit Mobility Analytics (fictional)  
**Project status:** Detailed implementation brief; no code, execution evidence or production results are supplied by this document.

## 1. Business scenario

Orbit's data science team develops demand and service-risk models, but training runs are difficult to reproduce. Dataset snapshots live in shared folders, parameters are copied between notebooks, model files are overwritten, and experiment metrics cannot always be traced to the code revision that produced them. A model can be promoted without a complete record of its training data, preprocessing configuration or approval.

Build a controlled ML lifecycle platform that makes each training run reproducible and traceable from source data to registered model artifact. The project is about lifecycle engineering—not inventing a new predictive model.

This is a fictional enterprise simulation, not employment or a real customer deployment.

## 2. Outcomes and non-goals

**Outcomes**
- Version data, code, configuration and model artifacts independently but link them through run metadata.
- Express training as deterministic, dependency-aware pipeline stages.
- Track experiments and register approved model versions.
- Reproduce a selected run from a clean checkout.
- Promote artifacts through explicit development, staging and production-like states with approval evidence.

**Not the objective:** cloud platform administration, Kubernetes, online serving or model-quality research. Serving and operational monitoring are covered by separate projects.

## 3. Reference architecture

Git/GitHub stores source and configuration. DVC tracks data/artifact versions and defines the pipeline DAG. A local DVC remote is mandatory; DagsHub or object storage may be an optional remote. MLflow tracks experiments and model metadata. A small registry manifest records lifecycle stage, approval, owner and artifact digest.

Architecture flow:

`Source snapshot → DVC pipeline → validation/features → train/evaluate → MLflow run → candidate artifact → approval → versioned registry`

Use a prior independently implemented ML pipeline as the workload. If none exists, provide a small deterministic synthetic training example solely to exercise lifecycle mechanics.

## 4. Required components

### A. Repository and environment controls
- Git branching and pull-request conventions, tagged releases and meaningful commit history.
- Pinned dependencies, reproducible environment setup, `.gitignore`, `.env.example` and secret-safe configuration.
- Separate development parameters from release parameters.
- Record Python/library versions and platform information for each run.

### B. Dataset and artifact versioning
- DVC tracking for raw/processed data and selected model outputs.
- Stable dataset identity, checksum/hash, source/licence, creation timestamp and schema version.
- Local remote setup and verification; optional DagsHub remote with documented authentication.
- Never commit large/private data or credentials.
- Demonstrate dataset update, checkout of an earlier version and integrity verification.

### C. Reproducible pipeline
Define `dvc.yaml` stages with explicit `deps`, `params`, `outs`, `metrics` and deterministic outputs:
1. ingest and contract validation;
2. cleaning and feature preparation;
3. train;
4. evaluate and compare to baseline;
5. package candidate model and metadata.

Use `params.yaml` for data version/path, split strategy, seed, feature configuration and training settings. A stage must rerun only when a declared dependency changes.

### D. Experiment tracking and model registry
Track MLflow run ID, experiment, parameters, metrics, tags, artifacts, Git commit, DVC data hash and config hash. Store model signature/input schema and artifact digest. Implement a small registry lifecycle (candidate → validated → approved → archived) with who/when/reason metadata. Do not imply MLflow registry capabilities that are unavailable in the chosen backend; document any local manifest implementation.

### E. Reproduction and release evidence
- Reproduce a prior run from a clean checkout and the same data/config versions.
- Compare metrics within a documented numeric tolerance; explain nondeterminism from libraries/hardware where applicable.
- Demonstrate rollback to a prior dataset/config/model version.
- Produce a lineage report linking model version to source, commit, parameters, run and evaluation.

## 5. Required interfaces

| Function | Responsibility |
|---|---|
| `load_project_config(path)` | Load and validate typed pipeline configuration. |
| `resolve_data_version(dataset_ref)` | Resolve and verify the requested data snapshot. |
| `validate_dataset_manifest(manifest)` | Verify source, schema, hash and licence metadata. |
| `run_pipeline_stage(stage_name, config)` | Execute one stage with explicit inputs/outputs. |
| `collect_environment_metadata()` | Capture dependency/runtime versions. |
| `log_experiment_run(params, metrics, lineage)` | Log MLflow run and lineage fields. |
| `validate_model_artifact(path, expected_schema)` | Check artifact integrity and inference signature. |
| `register_candidate_model(run_id, artifact, metadata)` | Create immutable candidate version record. |
| `approve_model_version(version, approver, rationale)` | Record explicit promotion approval. |
| `reproduce_run(run_id)` | Resolve historical inputs/config and execute again. |
| `build_lineage_report(model_version)` | Produce end-to-end traceability evidence. |

Keep functions cohesive, typed where practical, idempotent where appropriate and explicit about failures. Do not hide pipeline state in notebook globals.

## 6. Suggested repository structure

```text
mlops_lifecycle_platform/
├── README.md
├── pyproject.toml
├── dvc.yaml
├── params.yaml
├── .env.example
├── configs/{dev,staging,release}.yaml
├── data/{raw,interim,processed}/
├── src/
│   ├── config/
│   ├── data/
│   ├── features/
│   ├── training/
│   ├── evaluation/
│   ├── tracking/
│   ├── registry/
│   └── lineage/
├── artifacts/
├── reports/{experiments,lineage,reproducibility}/
├── tests/{unit,integration,contract}/
└── docs/{architecture,versioning,registry-policy,reproduction-runbook}.md
```

## 7. Technology

**Required:** Python, Git/GitHub, DVC, MLflow Tracking, YAML, Pandas/Scikit-learn as needed, Pytest, logging and environment/dependency management.  
**Optional:** DagsHub remote, object storage, containerized reproducibility. Any external service must have a local alternative and must not require paid access to complete core acceptance.

## 8. Reliability, security and governance

- Fail if a required data hash, configuration or model artifact is unavailable.
- Never silently fall back to latest data or latest model.
- Prevent secrets from entering Git, logs, artifacts or run parameters.
- Define retention and access policy for datasets and model artifacts.
- Record approval identity and rationale; do not allow an unapproved candidate to be marked production.
- Separate reproducibility failures from model-quality failures.

## 9. Test and failure scenarios

Test missing DVC remote, corrupt/missing artifact, changed dataset hash, undeclared dependency, missing parameter, invalid schema, failed pipeline stage, MLflow unavailable, duplicate registry version, unauthorized promotion and reproduction mismatch. Include integration tests with temporary directories and synthetic data.

## 10. Deliverables and acceptance

- [ ] Architecture diagram and lifecycle state model.
- [ ] DVC-tracked sample dataset and working pipeline DAG.
- [ ] MLflow experiment runs with complete lineage metadata.
- [ ] Immutable candidate artifact and registry lifecycle record.
- [ ] Reproduction report from clean checkout.
- [ ] Dataset/model rollback demonstration.
- [ ] Secret-safe configuration and dependency lock/pinning.
- [ ] Unit/integration tests and actual execution logs.
- [ ] Setup guide, data/model governance policy and operational runbook.

**Acceptance:** another developer can check out a specified Git commit, retrieve the exact dataset version, execute the pipeline, reproduce the recorded run within stated tolerance and trace a model artifact back to its inputs and approval.

## 11. Change request simulation

A source dataset is corrected and the team requests a retrain. Demonstrate a new immutable data version, changed DVC stages, a new MLflow run, side-by-side comparison with the currently approved model and an approval decision. The previous model must remain recoverable until the new candidate is approved.

## 12. Three-year-experience interview evidence

Explain data/model lineage, artifact immutability, reproducibility limits, DVC DAG design, experiment tracking, model promotion policy, dependency pinning, secret management and how you diagnose a run that cannot be reproduced. Show actual run IDs, hashes, commit IDs and test logs from your implementation.

**Portfolio integrity:** This project simulates mid-level MLOps responsibilities. It does not create three years of employment history. Describe it as an independently implemented enterprise-style portfolio project and claim only verified capabilities/results.

## Implementation blueprint — reproducibility and artifact lineage

Create a dataset manifest with source, version, checksum, license, schema, target, split strategy and preprocessing version. Version data pointers/pipeline stages with DVC or a documented local equivalent. Implement deterministic preprocessing and leakage-safe splits. Train at least two candidates using configuration-driven parameters and a fixed evaluation protocol. Track parameters, metrics, code commit, data version, environment, seed and artifact checksum in MLflow. Register the selected candidate with model card, limitations, validation report and approval state. Reproduce from a clean checkout and compare within declared tolerances.

Implement validate_dataset_manifest, build_features, check_split_leakage, train_candidate, evaluate_candidate, log_experiment_lineage, register_model_candidate and verify_reproducibility. Block registration when lineage or evaluation metadata is missing.

Test changed checksum, missing data object, incompatible schema, leakage, missing metric, failed training, seed variation and unreviewed promotion.

Evidence: DVC output, MLflow comparison, registry state, clean-checkout reproduction, validation report and candidate rationale.

## Experience-level implementation pathway (0–3 years)

### 0–1 years — reproducible baseline operations
Reproduce the existing training, evaluation or LLM application workflow from documented inputs. Track code/configuration/data/model versions, run the stated checks and capture logs and outputs. Demonstrate one clean successful run and explain the artifact lineage.

### 1–2 years — automated validation and release workflow
Complete the specified pipeline, interfaces, release gates, tests, model/application packaging and deployment or monitoring stages. Test invalid data, failed jobs, dependency/configuration errors, health-check failures and rollback/recovery paths. Keep staging and production-like environments clearly separated where the brief defines them.

### 2–3 years — reliability, governance and incident readiness
Within the same service or lifecycle, improve access control, secrets management, observability, SLO/alert interpretation, capacity/cost visibility, incident runbooks, safe rollback, lineage and controlled retraining/re-evaluation. Demonstrate failure detection and recovery using evidence, not assumed production results.

### Technology tiers
- **Core:** the versioning, experiment tracking, CI/CD, serving, monitoring or LLMOps components explicitly required by this project.
- **Supporting:** existing testing, packaging, logging, reporting and documentation tools.
- **Optional stretch:** only tools identified as optional/advanced in the brief.
- Do not add Kubernetes, cloud infrastructure, model registries, orchestration engines or observability products as mandatory requirements unless the project already specifies them.