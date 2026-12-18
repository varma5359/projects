# MLP-MP-03 — End-to-End Customer Loan Risk Prediction Pipeline

## 1. Project classification
- **Track:** Machine Learning Pipeline
- **Level:** Intermediate to advanced
- **Simulated client:** Meridian Lending Insights (fictional)
- **Business function:** Data Science / ML Engineering
- **Project status:** Assignment specification only; no implementation or results are supplied by this document.

## 2. Client scenario
A lending analytics team needs a repeatable model development workflow, not a notebook demonstration. Raw application data must be validated, cleaned, transformed, used to train and compare multiple classifiers, and converted into a prediction-ready artifact. The output is a decision-support score only; it must not make automated lending decisions.

## 3. Dataset and data contract
Use a synthetic loan application dataset or an appropriately licensed public credit-risk dataset. Define the target and prediction moment before selecting features. Exclude post-decision fields, identifiers and any variables that reveal the outcome. Document class imbalance, missingness, protected/sensitive fields and limitations. Do not use real applicant data.

## 4. Project objectives
- Build a modular, reusable workflow with clear input/output contracts.
- Make data and model decisions explicit and reproducible.
- Separate exploratory analysis from reusable application code.
- Validate each stage with automated tests and useful logs.
- Document assumptions, limitations and handover instructions.

## 5. Required workflow
1. Define prediction objective, target label, decision point, positive class and cost of false positives/false negatives.
2. Ingest raw data and run schema, domain-range, duplicate, missingness and target-label checks.
3. Apply documented cleaning rules and create a leakage-safe train/validation/test strategy; use stratification and group/time constraints where relevant.
4. Build feature preprocessing with ColumnTransformer and Scikit-learn Pipeline; fit imputers, encoders and scalers only within training folds.
5. Train LogisticRegression, DecisionTreeClassifier, RandomForestClassifier and HistGradientBoostingClassifier or justified alternatives.
6. Use cross-validation and GridSearchCV for candidate tuning. Track precision, recall, F1, ROC-AUC and PR-AUC; inspect confusion matrix and threshold trade-offs.
7. Compare models and select using a business-aligned metric/threshold. Do not select by accuracy alone, especially with imbalanced classes.
8. Evaluate the selected pipeline on untouched test data, conduct subgroup/error analysis where lawful and meaningful, and document limitations.
9. Save the full preprocessing-plus-model pipeline, inference schema and model card; provide a batch prediction function and sample scored output.

## 6. Suggested function-level design
`ingest_applications(), validate_application_schema(), clean_application_data(), audit_target_and_leakage(), create_stratified_split(), build_feature_pipeline(), get_classifier_candidates(), tune_classifiers(), evaluate_classifier(), evaluate_thresholds(), compare_subgroups(), select_model(), export_model_bundle(), predict_batch().`

Functions should have one clear responsibility, typed inputs/outputs where practical, deterministic behaviour where possible, and actionable exceptions. Prefer function-based modules; introduce classes only when a library or a clear design need requires them.

## 7. Suggested repository structure
```
mlp-03-loan-risk-prediction/
├── README.md
├── params.yaml
├── requirements.txt
├── configs/{data.yaml,features.yaml,models.yaml}
├── data/{raw,interim,processed}/
├── src/
│   ├── data/{ingest.py,validate.py,clean.py}
│   ├── features/{preprocess.py,build_features.py}
│   ├── models/{registry.py,train.py,tune.py,evaluate.py,thresholds.py,predict.py}
│   └── utils/{config.py,logger.py}
├── artifacts/
├── reports/{data_quality,model_evaluation,subgroup_analysis}/
├── tests/{test_data.py,test_leakage.py,test_features.py,test_models.py,test_prediction.py}
└── docs/{data_dictionary.md,model_card.md,risk_and_limitations.md}
```

The tree is a starting architecture. Keep generated data, model binaries, secrets and runtime logs out of Git unless the documented versioning strategy explicitly requires them. Do not create empty placeholder modules merely to match the tree.

## 8. Validation and test requirements
Target leakage scan; invalid application values; class imbalance; stratification; preprocessing leakage; probability output range; threshold boundary; unseen category; model serialization; subgroup sample-size caveats.

Use Pytest with small synthetic fixtures and temporary directories. Tests must not modify source datasets. Include positive, negative, boundary and failure-path cases. Never report a test as passed unless it was executed.

## 9. Expected deliverables
Data contract; cleaning report; feature pipeline; at least three trained classifiers; experiment comparison; threshold analysis; selected model bundle; batch prediction output; model card; limitations report.

## 10. Evaluation and acceptance criteria
Precision, recall, F1, ROC-AUC and PR-AUC; confusion matrix; threshold-specific confusion costs. Include calibration review if probabilities are presented as risk estimates.

The project is accepted when:
- [ ] Target leakage scan
- [ ] invalid application values
- [ ] class imbalance
- [ ] stratification
- [ ] preprocessing leakage
- [ ] probability output range
- [ ] threshold boundary
- [ ] unseen category
- [ ] model serialization
- [ ] subgroup sample-size caveats
- [ ] A new developer can follow the README to recreate the workflow from a clean checkout.
- [ ] The report clearly separates measured results, proposed thresholds and known limitations.

## 11. Technology alignment
Python, Pandas, NumPy, Scikit-learn, GridSearchCV, MLflow (for experiment records), Joblib, Pytest, logging, Git. Advanced fairness libraries are optional only if taught and justified.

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
