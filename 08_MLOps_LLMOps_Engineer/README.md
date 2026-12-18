# MLOps Engineer — Five Industry-Style Projects

This role contains **three Machine Learning pipeline projects and two dedicated MLOps projects**. The first three teach robust data preparation and model development. The final two operationalise those ML workflows through versioning, reproducibility, CI/CD, API delivery and monitoring.

## Project map

| Order | ID | Project | Track | Main learning outcome |
|---:|---|---|---|---|
| 1 | MLP-MP-01 | Customer Churn Data Cleaning and Preprocessing Pipeline | Machine Learning Pipeline | Strong validation, cleaning, transformations and leakage-safe preprocessing |
| 2 | MLP-MP-02 | Multi-Algorithm Model Training, Tuning and Evaluation Pipeline | Machine Learning Pipeline | Train, tune and compare multiple regression models consistently |
| 3 | MLP-MP-03 | End-to-End Customer Loan Risk Prediction Pipeline | Machine Learning Pipeline | Integrate cleaning, features, multi-model classification and prediction |
| 4 | MLOPS-MP-01 | Reproducible ML Lifecycle with Git, DVC, DagsHub and MLflow | Dedicated MLOps | Data/code/model lineage, pipeline reproduction and experiment tracking |
| 5 | MLOPS-MP-02 | Automated ML CI/CD, Model API Deployment and Production Monitoring | Dedicated MLOps | Automated testing, quality gates, FastAPI, Docker, release and rollback |

## Recommended learning sequence

1. Complete MLP-MP-01 first. It establishes reliable data quality and preprocessing practices.
2. Complete MLP-MP-02 next. It establishes multi-algorithm training, hyperparameter tuning and model selection.
3. Complete MLP-MP-03 as an integrated classification pipeline with realistic leakage, imbalance and threshold considerations.
4. Use one completed ML project as the input to MLOPS-MP-01. Do not rebuild the model from scratch just to demonstrate DVC/MLflow.
5. Use the versioned model artifact from the earlier projects in MLOPS-MP-02 to implement automated release and serving.

## Track boundaries

- **Machine Learning pipeline projects (1–3):** data ingestion, profiling, cleaning, preprocessing, feature engineering, training, tuning, evaluation and model artifact creation. These projects may use MLflow for experiment records, but MLOps infrastructure is not their main objective.
- **Dedicated MLOps projects (4–5):** lifecycle reproducibility, DVC/DagsHub, MLflow lineage, CI/CD, FastAPI model serving, Docker, logging, quality gates, monitoring, release and rollback.

## Shared engineering standards

- Use modular, function-based Python code and clear folder responsibilities.
- Keep data contracts, configuration, code, tests and reports separate.
- Use Scikit-learn Pipeline and ColumnTransformer for leakage-safe transformations.
- Use train/validation/test strategy appropriate to the data; never tune on the final test set.
- Use Pytest, meaningful logs, pinned dependencies and documented setup commands.
- Use synthetic or permitted public data. Never commit secrets or private records.
- Mark tools outside the taught curriculum as optional/stretch.
- Do not claim production deployment or business outcomes unless actually completed and verified.

## Important distinction

These are detailed **project assignment briefs**, not completed implementations. Each repository folder must be populated with code, data access instructions, tests and evidence as the learner completes the project.
