# MLOPS-MP-02 — Automated ML CI/CD, Model API Delivery and Safe Release Platform

**Track:** Dedicated MLOps  
**Level:** Advanced — three-year-experience simulation  
**Simulated organization:** BluePeak Retail Intelligence (fictional)  
**Project status:** Detailed assignment brief; implementation and production evidence must be created by the learner.

## 1. Business scenario

BluePeak has a validated forecasting/classification model, but deployments are manual. Code changes can break the inference contract; an incompatible artifact can be released; tests may pass locally but fail in the target container; and rollback requires engineers to rebuild an earlier version.

Build an automated delivery system that tests code and model compatibility, packages a model inference service, validates release candidates, and promotes approved versions with a reversible deployment process.

## 2. Scope and architecture

GitHub pull request → CI checks → model/artifact contract checks → Docker build → candidate deployment → smoke/acceptance checks → approval gate → release → health verification → rollback if needed.

Use FastAPI for the model API. Docker and GitHub Actions are mandatory core tools. Cloud deployment may be an optional extension; a local Docker Compose or equivalent deployment target must support the full core demonstration.

Do not retrain a model inside every API request. Load a pinned model artifact once at service startup and record its model version and digest.

## 3. API and artifact contract

Required endpoints:
- `GET /health`: process is alive.
- `GET /ready`: model artifact loaded and service can accept predictions.
- `GET /model-info`: model name/version, artifact digest and feature schema version.
- `POST /predict`: validated request and structured prediction response.

Define Pydantic request/response models, request ID, model version, timestamps, error codes and schema compatibility rules. Specify batch size limits, input validation, timeout and error behavior. Do not expose sensitive feature values in logs.

## 4. CI workflow

On pull requests:
1. install pinned dependencies;
2. run formatting/lint/type/import checks;
3. run unit and contract tests;
4. run API integration tests using a small synthetic model fixture;
5. validate model metadata, signature and artifact checksum;
6. build Docker image;
7. run container smoke tests;
8. scan for accidentally committed secrets and unsafe dependency changes;
9. publish a build summary with commit, image tag and test evidence.

A failed mandatory gate must prevent promotion. Keep CI synthetic and deterministic; do not download private production data or use credentials in pull-request jobs.

## 5. Release workflow

- Build immutable image tags linked to Git commit and release version.
- Resolve a specific approved model artifact; never load `latest` implicitly.
- Verify artifact digest and feature schema compatibility before startup.
- Separate candidate, staging and production-like configuration.
- Run readiness, smoke, contract and bounded load checks.
- Require manual approval for production-like promotion.
- Keep the previous known-good image/model bundle and a documented rollback command.
- Demonstrate failed release and recovery; record who approved and why.

A local two-version deployment simulation is sufficient. Canary/blue-green deployment is an optional advanced extension, not a mandatory cloud dependency.

## 6. Operations and observability

Instrument structured logs and metrics:
- request count and outcome;
- p50/p95 latency under documented load;
- validation and prediction errors;
- model/image version;
- readiness failures and artifact load duration.

Do not log credentials, personal information or complete prediction payloads. Define service objectives as proposed targets, measure actual local test behavior, and clearly distinguish targets from observed results.

## 7. Required interfaces

| Function | Responsibility |
|---|---|
| `load_release_manifest(path)` | Load immutable image/model release metadata. |
| `verify_artifact_digest(path, expected_hash)` | Verify artifact integrity. |
| `validate_model_schema(model, request_schema)` | Check feature compatibility. |
| `create_inference_app(model_bundle)` | Build API around a pinned artifact. |
| `health_status()` / `readiness_status()` | Separate liveness from model readiness. |
| `predict(payload, request_context)` | Validate and execute prediction. |
| `run_ci_quality_gates(commit_sha)` | Execute required checks and aggregate outcomes. |
| `build_release_image(commit_sha, model_version)` | Build immutable deployment image. |
| `verify_candidate_release(candidate)` | Run smoke/contract checks before promotion. |
| `promote_release(candidate, approval)` | Promote only approved candidate. |
| `rollback_release(previous_version, reason)` | Restore last known-good release. |
| `generate_release_evidence(release_id)` | Produce traceable release report. |

## 8. Suggested repository structure

```text
mlops_ci_cd_platform/
├── README.md
├── pyproject.toml
├── Dockerfile
├── compose.yaml
├── .dockerignore
├── .env.example
├── api/{main.py,schemas.py,model_loader.py,errors.py}
├── src/{release_manifest.py,artifact_validation.py,quality_gates.py,telemetry.py}
├── configs/{local,staging,production-like}.yaml
├── models/README.md
├── scripts/{build.sh,smoke_test.py,promote.py,rollback.py}
├── tests/{unit,contract,integration}/
├── .github/workflows/{pull-request.yml,release.yml}
├── reports/{ci,release,load-test}/
└── docs/{api-contract,release-policy,rollback-runbook,incident-template}.md
```

## 9. Technology

**Required:** Python, FastAPI, Pydantic, Pytest, Git/GitHub Actions, Docker, structured logging and model artifact metadata.  
**Optional:** MLflow/DVC integration from project 1, container scanning tools, cloud registry, Kubernetes and canary deployment. Do not make optional cloud services a blocker.

## 10. Security and reliability requirements

- Non-root container, pinned base image/dependencies and minimal runtime packages.
- Secrets injected at runtime; no credentials in Docker layers or Git history.
- Input size/type/range validation and safe error responses.
- Startup failure if model artifact or schema is incompatible.
- Bounded timeouts and clear failure behavior.
- No silent model fallback; rollback must be explicit and auditable.
- Separate liveness from readiness and test both.

## 11. Validation scenarios

Invalid payload, missing/corrupt artifact, schema mismatch, dependency failure, failed test gate, image build failure, secret detection, startup timeout, unhealthy readiness, high error rate, incompatible model release and rollback failure. Test that a failed gate cannot call the promotion function.

## 12. Deliverables and acceptance

- [ ] Versioned FastAPI inference API and documented OpenAPI contract.
- [ ] Docker image and reproducible local deployment.
- [ ] GitHub Actions CI and release workflows.
- [ ] Artifact digest/schema verification.
- [ ] Quality gates that block failed releases.
- [ ] Candidate/staging/production-like promotion evidence.
- [ ] Structured logs and measured API latency/error report.
- [ ] Failed-release and rollback demonstration.
- [ ] Security checklist, test results and operational runbook.

**Acceptance:** A pull request automatically runs required checks; an approved artifact can be packaged and deployed; incompatible or failing candidates are blocked; and a previous known-good version can be restored using documented steps.

## 13. Change request simulation

A newly trained model changes a categorical feature set and breaks backward compatibility. Update the model schema/version, add migration or compatibility handling where safe, prove the old API contract is not silently misinterpreted, run CI, block the incompatible candidate, and demonstrate the approved rollout/rollback path.

## 14. Three-year-experience interview evidence

Be ready to explain CI/CD design, immutable artifacts, release gates, Docker hardening, FastAPI inference contracts, readiness versus liveness, model/schema compatibility, promotion approvals, rollback strategy and production incident response. Bring actual workflow runs, image tags, test reports and measured latency from your own implementation.

**Portfolio integrity:** This is an enterprise-style simulation, not evidence of three years of employment or a real production release. Never invent traffic, uptime, latency, savings or deployment claims.

## Implementation blueprint — automated release gates and safe deployment

Build a deterministic training/evaluation pipeline and GitHub Actions stages for linting, unit tests, data contracts, training smoke test, model evaluation, dependency/security checks and image build. Define promotion thresholds for predictive quality and relevant class/business metrics against an approved baseline. Package the model behind a versioned FastAPI contract with validation, model metadata and health/readiness endpoints. Build immutable Docker tags tied to commit/model identifiers. Deploy locally to test, run contract/smoke checks, promote only after approval and demonstrate rollback. Preserve metrics, checksums, test reports and release manifest as CI artifacts.

Implement validate_training_data, run_training_smoke_test, evaluate_release_candidate, build_model_artifact, create_release_manifest, deploy_candidate, run_post_deploy_checks and rollback_release. Keep credentials out of source and logs.

Fail intentionally on schema change, metric regression, test failure, vulnerable dependency, invalid signature, unhealthy endpoint and failed smoke test. Prove blocked candidates cannot promote and rollback restores the prior version.

Evidence: workflow YAML, successful/failed run logs, model comparison, API contract, image metadata, release manifest, rollback transcript and scan output.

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