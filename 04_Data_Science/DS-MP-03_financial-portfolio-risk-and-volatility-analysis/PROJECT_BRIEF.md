# DS-MP-03 — Dynamic Financial Market Risk Analytics and Data Quality Pipeline

**Simulated client:** Cedar Peak Asset Research  
**Industry:** Financial research and portfolio analytics  
**Level:** Intermediate, with advanced extensions clearly marked  
**Project type:** End-to-end Data Science investigation with a reusable, configuration-driven data preparation pipeline  
**Data policy:** Synthetic or appropriately licensed/public market data only. No credentials, private brokerage records or investment recommendations.

## 1. Client scenario

Cedar Peak is a fictional research team receiving daily market data from multiple permitted providers. Each provider may deliver different file formats, naming conventions, date formats, missing-value markers, asset identifiers and update schedules. Analysts currently repair files manually, creating inconsistent results and delayed risk reports.

The team needs a repeatable Python workflow that can ingest a new daily batch, identify its structure, validate it against configurable data contracts, clean known quality issues safely, quarantine records that cannot be repaired, and produce an auditable analytical dataset for risk investigation.

This is an independent simulated portfolio project—not paid employment, a real client engagement or a production financial service.

## 2. Business objective and decision

Build a reusable pipeline that turns changing source files into a trustworthy market-risk dataset. Use the resulting dataset to investigate returns, volatility, drawdowns, correlation and portfolio exposure under explicit assumptions.

The deliverable is not merely a notebook. It must demonstrate software-engineering practices: modular code, configuration, logging, deterministic transformations, clear exceptions, tests, reproducible runs and stakeholder-ready outputs.

## 3. Stakeholders and discovery

Stakeholders: research lead, portfolio analyst, market-data owner, data quality analyst and compliance reviewer.

Resolve and document:
1. Which providers, instruments, currencies, time zones and market calendars are in scope?
2. What is the grain of each input and what uniquely identifies an observation?
3. Which provider-specific column names map to canonical fields?
4. Which missing values can be repaired, which require quarantine and which are valid by definition?
5. How should late corrections, duplicate deliveries and revised historical files be handled?
6. What freshness, coverage and reconciliation thresholds must pass before analysis?
7. Which risk metrics are descriptive only and what assumptions govern them?

Record decisions, exclusions, data access, reporting cadence, owner and sign-off criteria.

## 4. Scope and boundaries

**In scope:** multi-file ingestion; configurable schema mapping; dynamic profiling; validation; safe cleaning; quarantine; lineage; reproducible returns and risk analysis; sensitivity analysis; tests; reporting and handover.

**Out of scope:** trading signals, buy/sell recommendations, automated investment decisions, brokerage integration, real-money execution, unsupported forecasts and mandatory cloud/MLOps platforms.

## 5. Input data contract

Use documented public/permitted data or a deterministic synthetic-data generator. Support CSV initially; JSON/Parquet may be optional extensions if taught.

| Input | Minimum canonical fields | Grain / key |
|---|---|---|
| `market_prices` | `observation_date`, `asset_id`, `adjusted_close`, `currency`, `provider` | One asset per market date; `asset_id + observation_date` |
| `asset_reference` | `asset_id`, `asset_name`, `asset_class`, `currency`, `exchange` | One row per asset; `asset_id` |
| `portfolio_weights` | `portfolio_id`, `asset_id`, `weight`, `effective_from`, `effective_to` | One asset allocation per effective period |
| `market_calendar` | `exchange`, `calendar_date`, `is_trading_day` | One exchange/date |

### Dynamic schema support

The pipeline must not hard-code a single provider's exact header names. Maintain a versioned mapping configuration, for example:

- `trade_date`, `Date`, `timestamp` → `observation_date`
- `ticker`, `symbol`, `instrument_code` → `asset_id`
- `adj_close`, `adjustedClose` → `adjusted_close`

Normalize whitespace, case and harmless punctuation before applying explicit aliases. Mapping must be deterministic and logged. If two source columns map to the same canonical field, stop that file with a clear schema-conflict error. Required fields missing after mapping must fail validation or enter a documented quarantine path; never guess a meaning.

## 6. Required automated data preparation pipeline

Implement the stages as separate, reusable functions:

1. **Discover and ingest:** identify supported files, source, batch ID, file hash, arrival time and parser options. Never overwrite raw input.
2. **Normalize headers:** trim whitespace, standardize case and apply configured aliases.
3. **Profile dynamically:** report row/column counts, inferred types, null percentage, distinct count, duplicate candidates, min/max, unexpected categories and parse failures for every column.
4. **Validate contract:** check required/optional columns, types, keys, allowed ranges, date coverage, currency and referential integrity.
5. **Clean safely:** parse dates and numeric strings; standardize known null tokens; trim text; normalize identifiers; remove only exact duplicate records under a documented key; validate positive prices; retain legitimate zero/negative values only where domain rules permit.
6. **Handle missingness:** distinguish provider gaps, non-trading days, unknown values and invalid records. Do not blindly forward-fill prices across long gaps or across assets. Any permitted fill must be limited, configurable and flagged with an imputation indicator.
7. **Handle outliers:** flag suspicious price jumps and impossible values; compare against configurable domain thresholds. Do not silently delete genuine market movements.
8. **Quarantine:** write invalid rows with source file, batch ID, row number, failed rule and reason. Preserve original values for review.
9. **Reconcile and publish:** compare input, accepted, rejected and duplicate counts; verify unique keys and expected coverage; write versioned processed output only when critical gates pass.
10. **Analyze:** calculate returns, rolling volatility, cumulative returns, drawdown, correlation and weighted portfolio metrics using the validated output.

### Dynamic-data rules

- New optional columns are profiled and retained in a raw/extended layer; they are not silently added to analytical calculations.
- Missing required columns, incompatible types, key collisions or ambiguous aliases fail fast.
- Type inference is advisory; canonical types come from the contract.
- Schema changes are recorded with old/new schema snapshots and a review-required status.
- Cleaning thresholds, aliases, null tokens, date formats and accepted currencies live in configuration, not scattered through code.
- Re-running the same batch must not duplicate output; use batch identity and deterministic keys.
- Every transformation records input/output row counts and rejected-row counts.

## 7. Analytical methodology

- Calculate simple/log returns only after sorting and validating each asset's time series.
- Ensure no return uses a future observation; document first-row null handling.
- Calculate cumulative growth, rolling/annualized volatility, drawdown and maximum drawdown.
- Align dates before correlation and report pairwise sample counts.
- Apply portfolio weights using explicit effective dates and fixed/rebalanced assumptions; validate weight totals.
- Run sensitivity analysis for lookback windows, missing-data policy and portfolio weights.
- Discuss currency, fees, liquidity, survivorship/look-ahead bias, market regimes and the limits of historical risk measures.
- VaR/CVaR are optional stretch only; document method and assumptions if attempted.

Do not describe historical association as a forecast or a portfolio metric as investment advice.

## 8. Required Python interfaces

| Function | Responsibility |
|---|---|
| `discover_input_files(data_dir, config)` | Discover supported files and assign stable batch metadata. |
| `load_source_file(file_path, source_config)` | Read a source without mutating raw data. |
| `normalize_column_names(df, column_mapping)` | Apply deterministic header normalization and aliases. |
| `profile_dataset(df, dataset_name)` | Return dynamic column-level profiling and quality metrics. |
| `validate_schema(df, schema_config)` | Return structured errors/warnings against the contract. |
| `clean_market_data(df, cleaning_config)` | Apply approved, configurable transformations and flags. |
| `split_valid_and_quarantined(df, validation_results)` | Preserve invalid rows and rule-level reasons. |
| `reconcile_pipeline_run(run_metadata, input_df, valid_df, rejected_df)` | Produce row-count and key reconciliation. |
| `build_market_returns(prices_df, method='simple')` | Create time-safe return observations. |
| `calculate_portfolio_risk(returns_df, weights_df, config)` | Calculate documented portfolio metrics. |
| `run_market_data_pipeline(data_dir, config_path, output_dir)` | Orchestrate one complete, logged run. |

Return structured results (dataframes plus a run report or typed result object); avoid hidden global state. Raise actionable exceptions for fatal contract violations.

## 9. Recommended implementation structure

```text
financial_risk_pipeline/
├── README.md
├── requirements.txt
├── config/
│   ├── schemas/
│   ├── column_mappings/
│   └── cleaning_rules.yaml
├── data/{raw,sample,processed,quarantine}/
├── docs/{data-dictionary,provider-contracts,metric-definitions,decisions}.md
├── notebooks/01_pipeline_review.ipynb
├── notebooks/02_risk_investigation.ipynb
├── src/
│   ├── ingestion.py
│   ├── schema.py
│   ├── profiling.py
│   ├── cleaning.py
│   ├── validation.py
│   ├── reconciliation.py
│   ├── risk_metrics.py
│   ├── pipeline.py
│   └── reporting.py
├── logs/
├── reports/
├── tests/{unit,integration,fixtures}/
└── outputs/
```

Keep raw data immutable. Do not commit large datasets, secrets or licensed data. Include a small synthetic sample and generator.

## 10. Technology and engineering expectations

**Core:** Python, Pandas, NumPy, Jupyter, Matplotlib/Seaborn, SciPy/statistics, pathlib, logging, YAML/JSON configuration and pytest.  
**Optional:** Parquet, Pydantic, Streamlit or orchestration tools only when covered by the curriculum or explicitly treated as stretch.

Use modules and functions rather than a single notebook script. Include type hints, docstrings, structured logging, configuration validation, clear exceptions, deterministic output paths and dependency pinning.

## 11. Validation and test plan

Include tests for:
- Different header aliases and column order; optional new columns; missing required columns; ambiguous aliases and unexpected types.
- Empty files, malformed rows, mixed date formats, currency inconsistencies and invalid numeric values.
- Exact duplicates, conflicting duplicate keys, missing prices, non-trading days and long gaps.
- Outlier flags without deleting genuine price movements.
- Referential integrity, unique asset/date keys, weight totals and date-effective joins.
- Idempotent reruns, quarantine traceability and input = accepted + rejected + duplicates reconciliation.
- Hand-calculated returns, volatility and drawdown examples; empty/small samples and zero denominators.
- Reproducible synthetic data generation and stable outputs.

Record actual commands and results. Do not claim tests passed unless they were executed.

## 12. Deliverables and acceptance criteria

- [ ] Source inventory, data dictionary, schema contracts and provider mapping configuration.
- [ ] Dynamic profiling report for every incoming dataset.
- [ ] Automated cleaning pipeline with configurable rules and no silent row loss.
- [ ] Quarantine files with source and rule-level failure reasons.
- [ ] Batch-level lineage, logs, reconciliation and idempotent rerun evidence.
- [ ] Risk-analysis notebook/report based only on validated data.
- [ ] Sensitivity analysis, metric definitions and limitations.
- [ ] Unit/integration tests for schema drift, quality edge cases and analytical calculations.
- [ ] README with setup, configuration, run commands, sample output and troubleshooting.
- [ ] Stakeholder handover that explains quality gates and what happens when a source changes.

## 13. Controlled change request

A provider introduces a renamed date field and a new optional adjusted-volume column while changing its date format. Update the mapping/configuration, preserve the original raw batch, demonstrate a schema-diff report, rerun safely and show that risk metrics are unchanged except where the new valid data legitimately changes coverage. Include regression evidence.

## 14. Interview and resume evidence

Be prepared to explain schema drift, dynamic profiling, safe imputation, quarantine versus deletion, idempotency, data lineage, validation gates, time-series leakage and why a pipeline must fail safely.

Describe this as an independently built financial analytics pipeline using a fictional scenario. Never claim employment at Cedar Peak, investment results, real client savings or production usage. Report only metrics generated by your own implementation.

## 1. Experience-level implementation pathway (0–3 years)

### 0–1 years — complete the analytical baseline
Understand the client question, observation unit, source fields and outcome definition. Profile and clean the supplied/synthetic data, conduct the stated exploratory analysis, build the required descriptive or baseline analytical method, and communicate findings with limitations. For sensitive domains, keep outputs descriptive and within the non-clinical/non-advisory boundaries stated above.

### 1–2 years — make the analysis reproducible
Separate preparation, feature construction, analysis and reporting into reusable steps. Use the validation strategy appropriate to the data (for example, time-aware or group-aware splits where the brief requires them), compare against a defensible baseline, quantify uncertainty, inspect errors and document sensitivity to assumptions. Reconcile important totals and rerun the workflow from a clean environment.

### 2–3 years — improve analytical robustness
Within the same problem scope, strengthen data lineage, reproducibility, statistical validity, robustness checks, subgroup/error analysis, privacy controls and operational handover. Explain limitations, uncertainty and decision risk. Add monitoring or automation only where the existing brief requires an operational pipeline; do not turn an analysis project into a new product.

### Technology tier rule
- **Core:** languages, libraries, analytical methods and storage/visualization tools explicitly marked required or primary in this brief.
- **Supporting:** named tools for notebooks, version control, tests, reports and reproducible execution.
- **Optional stretch:** techniques or platforms explicitly marked optional/advanced; these are not required for the baseline result.
- Do not add a new model family, cloud platform or orchestration framework unless it is already part of the stated scope.
