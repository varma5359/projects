# MLOPS-MP-03 — Production ML Monitoring, Drift Detection and Controlled Retraining Operations

**Track:** Dedicated MLOps  
**Level:** Advanced — three-year-experience simulation  
**Simulated organization:** Northstar Supply Network (fictional)  
**Project status:** Detailed assignment brief; no production system or measured outcome is provided.

## 1. Business scenario

Northstar uses a demand prediction model to support inventory planning. The model can continue returning predictions even when input distributions change, upstream data breaks, prediction latency rises or actual outcomes reveal deteriorating performance. The team currently reviews model quality only when a business user reports a problem.

Build an operational monitoring and model maintenance system that detects data quality failures, input/prediction drift, delayed performance degradation and service reliability issues. Define alert severity, investigation steps, retraining criteria, approval and rollback.

The project must simulate the complete operational lifecycle using synthetic or permitted data. It must not claim actual production traffic or business impact.

## 2. Architecture

Pinned model/API (from project 2) → prediction event log → input/prediction quality checks → drift and service metrics → alert rules → incident workflow → offline evaluation/retraining candidate → approval → controlled model release.

Use a batch simulation if streaming infrastructure is not part of the curriculum. The essential learning objective is monitoring and operations, not adopting a large platform for its own sake.

## 3. Monitoring layers

### A. Data quality and schema
Monitor missingness, type changes, category novelty, range violations, duplicate rate, freshness, row volume and feature contract version. A failed critical schema check should block scoring or quarantine the batch according to policy.

### B. Drift and prediction behavior
Compare reference/training distributions with current windows using appropriate numerical/categorical methods. Document sample-size sensitivity, thresholds and false-alarm risks. Track prediction distribution and business segment coverage. Drift is an investigation signal, not proof that model performance has degraded.

### C. Delayed model performance
When labels arrive, calculate task-appropriate metrics on a rolling window and compare against approved baseline/guardrails. Handle delayed, missing and biased labels explicitly. Track segment-level performance only where sample sizes and privacy policy permit.

### D. Service reliability
Track request volume, error rate, p50/p95 latency, timeout rate, readiness, model version and resource usage available in the local environment. Define proposed SLOs, alert thresholds and measurement windows; measure actual test behavior.

### E. Model and data lineage
Every prediction event must be traceable to model version, feature schema, request/batch ID and timestamp without storing sensitive raw payloads unnecessarily.

## 4. Incident and retraining policy

Define severity levels and runbooks:
- schema/data incident: stop or quarantine invalid inputs, contact data owner, repair source and replay safely;
- drift alert: investigate source/process changes and compare reference windows;
- quality regression: validate labels, slices and evaluation protocol; consider rollback;
- service incident: inspect readiness, logs and dependencies; restore previous stable version;
- retraining request: create a candidate only after data/label quality gates pass.

Retraining must never happen automatically solely because a drift metric crossed a threshold. Candidate models must pass the same evaluation, bias/segment checks and release approval as project 2. Keep last-known-good model available.

## 5. Required interfaces

| Function | Responsibility |
|---|---|
| `ingest_prediction_events(path)` | Load prediction metadata and outcomes safely. |
| `validate_monitoring_schema(events, contract)` | Validate event and feature contract. |
| `calculate_data_quality_metrics(window)` | Compute completeness, freshness and validity metrics. |
| `calculate_feature_drift(reference, current, config)` | Compare feature distributions with suitable tests. |
| `calculate_prediction_drift(reference, current, config)` | Detect prediction-distribution shifts. |
| `evaluate_delayed_labels(predictions, labels, metric_config)` | Join outcomes and calculate rolling performance. |
| `calculate_service_metrics(request_logs)` | Calculate latency/error/volume measures. |
| `evaluate_alert_rules(metrics, alert_config)` | Create severity-tagged alert events. |
| `open_incident(alert, incident_policy)` | Create incident record and assign owner. |
| `evaluate_retraining_trigger(evidence, policy)` | Require multiple evidence conditions and human approval. |
| `build_retraining_candidate(data_version, config)` | Run approved offline training workflow. |
| `compare_candidate_to_champion(candidate, champion)` | Evaluate against model and operational guardrails. |
| `publish_monitoring_report(window)` | Produce traceable operational report. |

## 6. Suggested repository structure

```text
mlops_monitoring_operations/
├── README.md
├── requirements.txt
├── configs/{monitoring,drift,alerts,retraining}.yaml
├── data/{reference,current,labels}/
├── src/
│   ├── ingestion.py
│   ├── data_quality.py
│   ├── drift.py
│   ├── performance.py
│   ├── service_metrics.py
│   ├── alerting.py
│   ├── incidents.py
│   ├── retraining.py
│   └── reporting.py
├── simulation/{generate_windows.py,inject_incidents.py}
├── reports/{monitoring,drift,incidents,retraining}/
├── tests/{unit,integration,scenario}/
└── docs/{metric-policy,alert-matrix,incident-runbooks,retraining-policy}.md
```

## 7. Technology

**Required:** Python, Pandas/NumPy, model evaluation metrics, logging, pytest, configuration and visualization.  
**Optional:** Evidently or equivalent drift tooling, Prometheus/Grafana, MLflow integration, FastAPI service metrics, Docker and orchestration. Include a simple local implementation so external monitoring services are not required.

## 8. Test and chaos scenarios

Simulate schema drift, missing feature spike, category explosion, stale batch, duplicate events, delayed labels, abrupt prediction shift, gradual performance degradation, latency spike, API error spike, unavailable metrics sink, false-positive drift alert and candidate model regression. Verify alert severity, incident ownership, safe scoring behavior, no automatic retrain on drift alone and rollback to the champion.

## 9. Deliverables and acceptance

- [ ] Monitoring architecture and metric dictionary.
- [ ] Data-quality, feature/prediction drift and delayed-performance calculations.
- [ ] Service health/latency/error dashboard or reproducible report.
- [ ] Configurable alert rules and severity matrix.
- [ ] Incident records, investigation notes and runbooks.
- [ ] Retraining policy with explicit human approval.
- [ ] Candidate-versus-champion evaluation and rollback evidence.
- [ ] Scenario tests, synthetic incident generator and measured results.
- [ ] Setup, monitoring, escalation and recovery documentation.

**Acceptance:** Injected data/service/model incidents produce the expected alerts; false alarms and limitations are documented; a drift alert alone does not trigger retraining; and a regressed candidate cannot replace the champion.

## 10. Change request simulation

A supplier changes an upstream category and a new data source causes a gradual feature-distribution shift. Detect the schema change, assess whether the drift is expected, investigate delayed labels, open an incident, build a candidate only after data checks, compare against champion and document an approved or rejected release.

## 11. Three-year-experience interview evidence

Explain monitoring layers, drift metrics and limitations, delayed ground truth, alert tuning, incident severity, retraining governance, champion/challenger evaluation, rollback and why drift is not the same as model failure. Show injected scenarios, alert outputs and actual test evidence.

**Portfolio integrity:** Simulated operational maturity is not equivalent to three years employed in MLOps. Describe the project honestly and use only measured implementation results.

## Implementation blueprint — serving, monitoring and controlled retraining

Serve a versioned model through an API with input validation, model metadata, health/readiness and request IDs. Monitor service health, input quality, prediction distributions and model quality when labels arrive. Establish baseline windows and drift methods for numeric/categorical features; explain that drift is not proof of model degradation. Simulate delayed labels and distinguish data drift, concept drift and service failure. Trigger a retraining candidate through a controlled workflow, compare champion/challenger on the same frozen evaluation protocol, require approval and retain rollback artifact.

Implement validate_prediction_request, serve_prediction, record_prediction_event, calculate_service_metrics, calculate_feature_drift, join_delayed_labels, evaluate_challenger and promote_or_rollback_model. Include version IDs in prediction records.

Test malformed input, unknown category, missing feature, timeout, high latency, traffic spike, feature drift, delayed labels, false alert, degraded challenger and rollback. Include alert severity, owner and runbook.

Evidence: API tests, drift report, service metrics, delayed-label evaluation, incident timeline, candidate comparison and rollback proof. Label proposed thresholds versus measured results.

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