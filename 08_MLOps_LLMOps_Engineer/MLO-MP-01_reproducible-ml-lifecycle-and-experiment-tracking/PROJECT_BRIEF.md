# MLP-MP-01 — Customer Churn Data Cleaning and Preprocessing Pipeline

## 1. Project classification
- **Track:** Machine Learning Pipeline
- **Level:** Intermediate
- **Simulated client:** Northstar Telecom Services (fictional)
- **Business function:** Data Science / ML Engineering
- **Project status:** Assignment specification only; no implementation or results are supplied by this document.

## 2. Client scenario
Customer churn analysis currently depends on inconsistent notebook cleaning. Different analysts handle blanks, duplicates, data types and categorical values differently, so downstream model results are not comparable. Build a reusable, testable data preparation pipeline that produces a validated modelling dataset and a transparent quality report.

## 3. Dataset and data contract
IBM Telco Customer Churn public dataset or synthetic equivalent. Target: Churn. customerID is an identifier, not a predictive feature. Confirm exact source columns and licence before use. Expected quality cases include blank TotalCharges, inconsistent whitespace, duplicate customer rows, categorical spelling variants, missing values and class imbalance.

## 4. Project objectives
- Build a modular, reusable workflow with clear input/output contracts.
- Make data and model decisions explicit and reproducible.
- Separate exploratory analysis from reusable application code.
- Validate each stage with automated tests and useful logs.
- Document assumptions, limitations and handover instructions.

## 5. Required workflow
1. Inspect source file and record source, version, row count, columns, dtypes and target distribution.
2. Validate required columns, unique identifier rules, target labels, numeric ranges and unexpected categories.
3. Standardise column names and whitespace; convert TotalCharges to numeric using coercion plus an exception report.
4. Profile missing values and duplicates. Define explicit retain/remove/resolve rules; never silently drop rows.
5. Separate identifier and target from predictors. Split data before fitting learned transformations.
6. Build a ColumnTransformer: numeric imputation and scaling; categorical imputation and OneHotEncoder(handle_unknown='ignore').
7. Package all learned transformations in a Scikit-learn Pipeline to prevent leakage during cross-validation.
8. Export cleaned data only when appropriate, plus a machine-readable quality report and a fitted preprocessing artifact.

## 6. Suggested function-level design
`load_dataset(), inspect_schema(), validate_required_columns(), standardize_column_names(), normalize_text_values(), convert_numeric_columns(), profile_missing_values(), detect_duplicates(), apply_duplicate_policy(), validate_target(), split_features_target(), split_train_test(), build_preprocessor(), fit_transform_training_data(), transform_holdout_data(), generate_quality_report().`

Functions should have one clear responsibility, typed inputs/outputs where practical, deterministic behaviour where possible, and actionable exceptions. Prefer function-based modules; introduce classes only when a library or a clear design need requires them.

## 7. Suggested repository structure
```
mlp-01-data-preparation/
├── README.md
├── requirements.txt
├── configs/data.yaml
├── data/{raw,interim,processed}/
├── notebooks/01_data_profiling.ipynb
├── src/
│   ├── data/{load.py,validate.py,clean.py}
│   ├── features/{preprocess.py,build_features.py}
│   └── utils/{config.py,logger.py}
├── reports/{data_quality,figures}/
├── tests/{test_validation.py,test_cleaning.py,test_preprocessing.py}
└── docs/{data_dictionary.md,cleaning_decisions.md,pipeline_design.md}
```

The tree is a starting architecture. Keep generated data, model binaries, secrets and runtime logs out of Git unless the documented versioning strategy explicitly requires them. Do not create empty placeholder modules merely to match the tree.

## 8. Validation and test requirements
Schema mismatch, missing required columns, malformed numeric values, duplicate IDs, unseen categories, all-null columns, empty input, target leakage, train/holdout separation and repeatability.

Use Pytest with small synthetic fixtures and temporary directories. Tests must not modify source datasets. Include positive, negative, boundary and failure-path cases. Never report a test as passed unless it was executed.

## 9. Expected deliverables
Source data profile; data dictionary; cleaning decision log; reusable cleaning/preprocessing package; cleaned train/validation/test outputs; fitted preprocessing pipeline; quality report; tests and reproducible README.

## 10. Evaluation and acceptance criteria
Rows received/retained/rejected; duplicate count; missingness by column; invalid-value counts; category cardinality; target distribution before/after split. Do not invent quality thresholds; propose them with the simulated data owner.

The project is accepted when:
- [ ] Schema mismatch, missing required columns, malformed numeric values, duplicate IDs, unseen categories, all-null columns, empty input, target leakage, train/holdout separation and repeatability
- [ ] A new developer can follow the README to recreate the workflow from a clean checkout.
- [ ] The report clearly separates measured results, proposed thresholds and known limitations.

## 11. Technology alignment
Python, Pandas, NumPy, Scikit-learn Pipeline/ColumnTransformer, Matplotlib/Seaborn, Pytest, Git and Python logging. DVC/MLflow are optional extensions, not the main learning objective.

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
