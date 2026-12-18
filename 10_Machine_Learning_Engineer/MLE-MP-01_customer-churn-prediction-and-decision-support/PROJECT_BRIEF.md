# MLE-MP-01 — Customer Churn Prediction and Decision Support

## MLE-MP-01 — Customer Churn Prediction and Decision Support

**Business problem:** Train churn models, calibrate risk scores and translate predictions into retention prioritization.

**Build and submit:** Leakage-safe split, feature pipeline, baselines, boosted models, calibration, threshold analysis and API. Include setup instructions, tests/evaluation, a short demo, limitations and an interview explanation.

**Resume evidence:** Report ROC-AUC/PR-AUC and recall at chosen precision; no invented saved-revenue claims. Quantify only results reproduced by the student.

## Delivery requirements

Treat this as a simulated company engagement. Document stakeholders, discovery questions, assumptions, scope, exclusions, functional/non-functional requirements, business rules and measurable acceptance criteria before implementation.

Use only technologies taught in the matching TechPhile career curriculum as mandatory requirements. Untaught technologies are optional stretch work.

## Recommended student workspace

```text
mle-mp-01/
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

Adapt the layout to the artifact; do not create empty folders. Model work should include dataset/model cards, leakage-safe evaluation, error analysis and reproducible inference. MLOps work should include versioned artifacts, CI/CD gates, monitoring, evaluation and operational evidence.

## Required delivery lifecycle

1. Discovery and stakeholder expectations.
2. Requirements baseline and traceability.
3. Architecture/data/model/service design and decision log.
4. Incremental end-to-end implementation.
5. Role-appropriate tests, evaluation, edge-case and security review.
6. Reproducible setup, observability/recovery notes and operational handover.
7. One controlled change request with impact analysis and regression evidence.
8. Stakeholder demo and interview explanation.

## Mentor review evidence boundary

Mentor reviews the submitted snapshot; it does not execute code, tests, SQL, notebooks or deployments and cannot visually inspect binary Excel/Power BI artifacts. Include text-based evidence, actual test/evaluation results and reproducible instructions. Do not claim a test ran unless it did.

## Resume integrity

This is an independent simulated portfolio project, not paid employment, a real client engagement or production deployment. Report only metrics personally generated and reproducible. Do not invent business impact, scale or performance.

## Implementation blueprint — leakage-safe churn scoring system

Define the prediction unit (customer/account), observation date, prediction window and churn event precisely. Build point-in-time features using only information available at the observation date; exclude post-churn signals, future invoices and label-derived fields. Create a chronological train/validation/test split and a simple majority/rule baseline. Compare regularized logistic regression with a tree/boosting model. Tune only on training/validation data, calibrate probabilities, then select a threshold using retention-team capacity and false-positive/false-negative costs.

Implement build_as_of_customer_features, create_temporal_splits, fit_preprocessing_pipeline, train_churn_baseline, train_candidate_models, calibrate_risk_scores, evaluate_threshold_capacity and score_customers. Persist preprocessing and model together; API/batch scoring must use identical feature transformations.

Test leakage probes, unseen categories, missing values, new customers, duplicate customer snapshots, class imbalance, probability calibration and train/serve parity. Report ROC-AUC, PR-AUC, calibration, recall/precision at review capacity and subgroup slices. Do not claim revenue saved without a real controlled intervention.

Evidence: label definition, feature availability matrix, split dates, baseline comparison, threshold decision table, error analysis, model artifact and inference demo.


Define the prediction unit (customer/account), observation date, prediction window and churn event precisely. Build point-in-time features using only information available at the observation date; exclude post-churn signals, future invoices and label-derived fields. Create a chronological train/validation/test split and a simple majority/rule baseline. Compare regularized logistic regression with a tree/boosting model. Tune only on training/validation data, calibrate probabilities, then select a threshold using retention-team capacity and false-positive/false-negative costs.

Implement build_as_of_customer_features, create_temporal_splits, fit_preprocessing_pipeline, train_churn_baseline, train_candidate_models, calibrate_risk_scores, evaluate_threshold_capacity and score_customers. Persist preprocessing and model together; API/batch scoring must use identical feature transformations.

Test leakage probes, unseen categories, missing values, new customers, duplicate snapshots, class imbalance, calibration and train/serve parity. Report ROC-AUC, PR-AUC, calibration, recall/precision at review capacity and subgroup slices. Do not claim revenue saved without a controlled intervention.

Evidence: label definition, feature availability matrix, split dates, baseline comparison, threshold decision table, error analysis, model artifact and inference demo.

## Experience pathway (0–3 years)

### 0–1 years — leakage-safe baseline
Define the prediction unit, label window and observation cutoff from the existing churn scenario. Prepare the stated dataset, inspect class balance and missingness, create a time-appropriate or otherwise justified split, train a simple baseline and explain the score and limitations. Keep intervention recommendations within the stated decision-support scope.

### 1–2 years — reproducible model delivery
Complete the documented feature pipeline, model comparison, validation, threshold selection and inference interface. Evaluate recall/precision, PR-AUC or other metrics already required by the brief, calibrate where appropriate, inspect subgroup errors and test the pipeline from raw inputs to scored output.

### 2–3 years — monitoring and decision quality
Within the same churn problem, improve data/model versioning, drift and performance monitoring, score explainability, privacy, batch/API reliability and retraining criteria. Document intervention capacity and the business cost of false positives/negatives; do not claim prevented churn without a measured experiment.

**Technology tiers:** Core = existing required Python/ML libraries and serving/data tools. Supporting = named experiment, testing and reporting utilities. Optional stretch = only tools explicitly marked optional in the brief.