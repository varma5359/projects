# MLP-MP-02 — Multi-Algorithm Model Training, Tuning and Evaluation Pipeline

## 1. Project classification
- **Track:** Machine Learning Pipeline
- **Level:** Intermediate to advanced
- **Simulated client:** Cedar Peak Property Analytics (fictional)
- **Business function:** Data Science / ML Engineering
- **Project status:** Assignment specification only; no implementation or results are supplied by this document.

## 2. Client scenario
The analytics team has prepared a reliable modelling table but trains one model at a time in separate notebooks. There is no consistent experiment comparison, tuning strategy or documented model-selection decision. Build a configurable pipeline that trains several regression algorithms under the same evaluation protocol.

## 3. Dataset and data contract
Use a permitted public or synthetic property valuation dataset. Define the target (sale_price) and prediction-time features using the actual dataset schema. Exclude identifiers and post-sale fields. Document missingness, outliers, skew, category cardinality and any temporal or geographic split requirement.

## 4. Project objectives
- Build a modular, reusable workflow with clear input/output contracts.
- Make data and model decisions explicit and reproducible.
- Separate exploratory analysis from reusable application code.
- Validate each stage with automated tests and useful logs.
- Document assumptions, limitations and handover instructions.

## 5. Required workflow
1. Load the validated modelling table and verify feature/target schema.
2. Create train/test split before any fitted preprocessing. If data has time or group dependencies, use time-aware or group-aware splitting instead of random splitting.
3. Build one reusable ColumnTransformer for numeric and categorical features, embedded inside each estimator Pipeline.
4. Train at least four regression candidates: LinearRegression or Ridge, DecisionTreeRegressor, RandomForestRegressor and HistGradientBoostingRegressor.
5. Run GridSearchCV for each candidate with the same appropriate CV folds and scoring metric; keep test data untouched until final selection.
6. Log each run's algorithm, parameter grid, best parameters, CV RMSE, MAE, R², duration and model artifact to MLflow.
7. Compare candidates in a single ranked report. Select using validation/CV RMSE, with MAE and R² as supporting measures; explain complexity and error trade-offs.
8. Evaluate the chosen pipeline once on the holdout test set; inspect residuals and segment errors.
9. Serialize the complete preprocessing-plus-model pipeline with Joblib and record its schema, version and training metadata.

## 6. Suggested function-level design
`load_training_data(), validate_feature_target_contract(), create_split_strategy(), build_preprocessing_pipeline(), get_model_candidates(), build_parameter_grids(), train_candidate(), tune_candidate_with_grid_search(), evaluate_regression_model(), compare_model_runs(), select_candidate(), save_model_pipeline(), load_model_pipeline(), generate_model_report().`

Functions should have one clear responsibility, typed inputs/outputs where practical, deterministic behaviour where possible, and actionable exceptions. Prefer function-based modules; introduce classes only when a library or a clear design need requires them.

## 7. Suggested repository structure
```
mlp-02-multi-model-training/
├── README.md
├── params.yaml
├── requirements.txt
├── configs/{data.yaml,models.yaml,metrics.yaml}
├── data/{raw,processed}/
├── src/
│   ├── data/{load.py,validate.py}
│   ├── features/preprocessing.py
│   ├── models/{registry.py,train.py,tune.py,evaluate.py,select.py,predict.py}
│   └── utils/{config.py,logging_config.py}
├── artifacts/models/
├── reports/{experiments,residuals}/
├── tests/{test_split.py,test_training.py,test_evaluation.py,test_serialization.py}
└── docs/{model_selection.md,experiment_protocol.md,model_card.md}
```

The tree is a starting architecture. Keep generated data, model binaries, secrets and runtime logs out of Git unless the documented versioning strategy explicitly requires them. Do not create empty placeholder modules merely to match the tree.

## 8. Validation and test requirements
Identical folds across candidates; no preprocessing fit before split; no test-set tuning; metric calculation; parameter-grid validity; failed candidate handling; deterministic seeds; model save/load parity; prediction schema.

Use Pytest with small synthetic fixtures and temporary directories. Tests must not modify source datasets. Include positive, negative, boundary and failure-path cases. Never report a test as passed unless it was executed.

## 9. Expected deliverables
Model comparison matrix; MLflow experiment runs; tuned parameters; residual analysis; selected model artifact; model card; test report and reproducible commands.

## 10. Evaluation and acceptance criteria
RMSE primary; MAE and R² supporting. Also report cross-validation mean and variability, test metrics, fit duration and segment error. State units and split protocol.

The project is accepted when:
- [ ] Identical folds across candidates
- [ ] no preprocessing fit before split
- [ ] no test-set tuning
- [ ] metric calculation
- [ ] parameter-grid validity
- [ ] failed candidate handling
- [ ] deterministic seeds
- [ ] model save/load parity
- [ ] prediction schema
- [ ] A new developer can follow the README to recreate the workflow from a clean checkout.
- [ ] The report clearly separates measured results, proposed thresholds and known limitations.

## 11. Technology alignment
Python, Pandas, NumPy, Scikit-learn, GridSearchCV, MLflow Tracking, Joblib, Matplotlib/Seaborn, Pytest, Git and logging. DVC optional.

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
