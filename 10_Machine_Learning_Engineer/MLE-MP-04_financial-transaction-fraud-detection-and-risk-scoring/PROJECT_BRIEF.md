# MLE-MP-04 — Financial Transaction Fraud Detection and Risk Scoring

## MLE-MP-04 — Financial Transaction Fraud Detection and Risk Scoring

**Business problem:** Build a fraud-risk model under class imbalance and evaluate operational alert thresholds.

**Build and submit:** Leakage-safe features, temporal split, PR-AUC, precision/recall at review capacity, calibration and explanations. Include setup instructions, tests/evaluation, a short demo, limitations and an interview explanation.

**Resume evidence:** Report alert precision at defined capacity; use permitted data and avoid bank-deployment claims. Quantify only results reproduced by the student.

## Delivery requirements

Treat this as a simulated company engagement. Document stakeholders, discovery questions, assumptions, scope, exclusions, functional/non-functional requirements, business rules and measurable acceptance criteria before implementation.

Use only technologies taught in the matching TechPhile career curriculum as mandatory requirements. Untaught technologies are optional stretch work.

## Recommended student workspace

```text
mle-mp-04/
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

## Implementation blueprint — imbalanced, time-aware fraud risk model

Define transaction scoring time, fraud label maturity window and what information is available at authorization time. Use chronological splits and group related entities where necessary to prevent identity leakage. Compare rule-based and simple linear baselines with tree/boosting candidates. Apply imbalance methods only within training folds. Evaluate PR-AUC, precision/recall at a fixed review capacity, recall at a controlled false-positive rate, calibration and expected review workload. Select thresholds using an explicit analyst capacity and asymmetric cost model.

Implement validate_transaction_events, build_point_in_time_features, create_temporal_entity_splits, train_fraud_baselines, tune_imbalance_strategy, calibrate_fraud_scores, evaluate_alert_capacity and score_transaction_batch.

Test delayed labels, duplicate transactions, unseen merchants, extreme amounts, missing device fields, concept drift, class imbalance and leakage from post-authorization chargeback fields. Keep sensitive identifiers protected and avoid presenting model scores as proof of fraud.

Evidence: label maturity policy, feature timing map, split design, PR curve, threshold/capacity table, false-positive case review, calibration, batch/API scoring and limitations.

## Implementation blueprint — imbalanced, time-aware fraud risk model

Define transaction scoring time, fraud label maturity window and information available at authorization time. Use chronological splits and group related entities where necessary to prevent identity leakage. Compare rule-based and simple linear baselines with tree/boosting candidates. Apply imbalance methods only within training folds. Evaluate PR-AUC, precision/recall at fixed review capacity, recall at controlled false-positive rate, calibration and expected review workload. Select thresholds using analyst capacity and asymmetric cost.

Implement validate_transaction_events, build_point_in_time_features, create_temporal_entity_splits, train_fraud_baselines, tune_imbalance_strategy, calibrate_fraud_scores, evaluate_alert_capacity and score_transaction_batch.

Test delayed labels, duplicate transactions, unseen merchants, extreme amounts, missing device fields, concept drift, class imbalance and leakage from post-authorization chargeback fields. Protect sensitive identifiers and never present model scores as proof of fraud.

Evidence: label maturity policy, feature timing map, split design, PR curve, threshold/capacity table, false-positive review, calibration, batch/API scoring and limitations.
