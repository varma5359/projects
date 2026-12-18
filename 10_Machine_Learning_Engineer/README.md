# Machine Learning Engineer — Five Major Portfolio Projects

**Audience:** Freshers and candidates with 0–1 year of experience.  
**Suggested tools:** Python, Scikit-learn, XGBoost, PyTorch, feature engineering, MLflow, FastAPI, Docker

These are independent portfolio assignments. Students build, validate and explain their own work.

## MLE-MP-01 — Customer Churn Prediction and Decision Support

**Business problem:** Train churn models, calibrate risk scores and translate predictions into retention prioritization.

**Build and submit:** Leakage-safe split, feature pipeline, baselines, boosted models, calibration, threshold analysis and API. Include setup instructions, tests/evaluation, a short demo, limitations and an interview explanation.

**Resume evidence:** Report ROC-AUC/PR-AUC and recall at chosen precision; no invented saved-revenue claims. Quantify only results reproduced by the student.

## MLE-MP-02 — Retail Demand Forecasting and Inventory Planning

**Business problem:** Forecast SKU demand across horizons and translate uncertainty into inventory planning signals.

**Build and submit:** Time-based validation, seasonal baselines, forecasting models, backtesting and forecast service. Include setup instructions, tests/evaluation, a short demo, limitations and an interview explanation.

**Resume evidence:** Compare MAE/WAPE with naive baselines and explain horizon-specific errors. Quantify only results reproduced by the student.

## MLE-MP-03 — E-Commerce Product Recommendation Model

**Business problem:** Compare popularity, content-based and collaborative filtering recommenders for user-item interactions.

**Build and submit:** Temporal split, candidate generation, ranking, Recall@K/NDCG, cold-start handling and service. Include setup instructions, tests/evaluation, a short demo, limitations and an interview explanation.

**Resume evidence:** Show offline ranking improvements over baseline; no online-lift claims without experiment. Quantify only results reproduced by the student.

## MLE-MP-04 — Financial Transaction Fraud Detection and Risk Scoring

**Business problem:** Build a fraud-risk model under class imbalance and evaluate operational alert thresholds.

**Build and submit:** Leakage-safe features, temporal split, PR-AUC, precision/recall at review capacity, calibration and explanations. Include setup instructions, tests/evaluation, a short demo, limitations and an interview explanation.

**Resume evidence:** Report alert precision at defined capacity; use permitted data and avoid bank-deployment claims. Quantify only results reproduced by the student.

## MLE-MP-05 — Predictive Maintenance and Equipment Failure Model

**Business problem:** Predict equipment failure from sensor windows and estimate useful warning lead time.

**Build and submit:** Windowed features, anomaly/classification baseline, temporal validation, lead-time metrics and inference pipeline. Include setup instructions, tests/evaluation, a short demo, limitations and an interview explanation.

**Resume evidence:** Report recall at a defined false-alarm rate and warning lead time; distinguish prediction from diagnosis. Quantify only results reproduced by the student.


## Completion standard
A project is not resume-ready merely because a student followed a tutorial. The student must explain architecture, decisions, trade-offs, evaluation, failures and individual contribution.

## Trainer security
Do not store answer keys, completed reference solutions or confidential grading materials in this public repository. Keep Trainer Packs private with server-side authorization.

## Detailed project briefs

- [MLE-MP-01 — Customer Churn Prediction and Decision Support](MLE-MP-01_customer-churn-prediction-and-decision-support/PROJECT_BRIEF.md)
- [MLE-MP-02 — Retail Demand Forecasting and Inventory Planning](MLE-MP-02_retail-demand-forecasting-and-inventory-planning/PROJECT_BRIEF.md)
- [MLE-MP-03 — E-Commerce Product Recommendation Model](MLE-MP-03_e-commerce-product-recommendation-model/PROJECT_BRIEF.md)
- [MLE-MP-04 — Financial Transaction Fraud Detection and Risk Scoring](MLE-MP-04_financial-transaction-fraud-detection-and-risk-scoring/PROJECT_BRIEF.md)
- [MLE-MP-05 — Predictive Maintenance and Equipment Failure Model](MLE-MP-05_predictive-maintenance-and-equipment-failure-model/PROJECT_BRIEF.md)

## Strong implementation standard — model engineering, not just model notebooks

Each assignment must be a reproducible ML system with a defensible evaluation protocol and an executable inference path.

- Start with a business decision, prediction unit, label definition, prediction horizon, action threshold and cost of false positives/negatives.
- Build data validation and feature pipelines as reusable modules; fit preprocessing only on training data and persist the fitted pipeline with the model.
- Establish a simple baseline before advanced models. Compare candidates on the same leakage-safe split and report uncertainty/slices, not just one headline score.
- Track code/data/config versions, random seeds, environment, feature definitions, model artifact and evaluation report.
- Package batch or API inference with schema validation, model version, reproducible preprocessing and clear error handling.
- Include tests for leakage, temporal boundaries, edge cases, reproducibility and inference/training parity.
- Demonstrate model limitations, fairness/privacy considerations where relevant, monitoring signals and retraining triggers.
- Use public licensed or synthetic datasets. Report measured metrics and hardware/runtime; never invent online lift, business savings or production deployment.

Role boundary: ML Engineer owns dataset-to-feature-to-model engineering, algorithm selection, training, evaluation, packaging and model behavior. MLOps owns lifecycle operations, CI/CD, registry promotion, monitoring and rollback. Data Science focuses on analysis and insight; avoid turning these projects into dashboard-only exercises.

Experience progression: 0–1 year builds a clean baseline-to-model pipeline and inference demo; 1–2 years adds robust features, tuning, calibration, temporal validation and API/batch serving; 2–3 years handles scale/latency, advanced evaluation, failure analysis, model monitoring signals and trade-offs with reproducible evidence.
