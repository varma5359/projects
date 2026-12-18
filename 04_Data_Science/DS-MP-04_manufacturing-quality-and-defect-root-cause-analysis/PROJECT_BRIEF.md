# DS-MP-04 — Manufacturing Quality Intelligence and Automated Data Preparation Pipeline

**Simulated client:** Apex Components Manufacturing  
**Industry:** Industrial operations and quality analytics  
**Level:** Intermediate, with optional advanced extensions  
**Project type:** End-to-end Data Science investigation and reusable multi-source cleaning pipeline  
**Data policy:** Synthetic or public/permitted industrial data only. Never use confidential plant/operator records.

## 1. Client scenario

Apex is a fictional manufacturer operating multiple production lines. Daily files arrive from inspection stations, machine sensors and production systems. Different lines use inconsistent column names, measurement units, timestamps and defect labels. Some batches contain duplicate events, missing measurements, impossible values and late-arriving records.

Quality analysts spend too much time repairing files before they can investigate yield, scrap, defect patterns and process variation. Build a reusable pipeline that adapts to configured source variations, cleans valid records, quarantines unreliable observations and generates a traceable quality dataset for analysis.

This is a simulated portfolio engagement—not employment, a real client project or a live industrial control system.

## 2. Business objective

Deliver a developer-quality data science workflow that ingests changing production datasets, profiles every incoming batch, applies configurable cleaning and validation, and creates trusted analytical tables. Use those tables to identify quality patterns and formulate root-cause hypotheses for engineering review.

The pipeline must make uncertainty visible. Correlation is not proof of root cause, and the project must never recommend automatic machine-setting changes.

## 3. Stakeholders and discovery

Stakeholders: plant quality manager, production manager, process engineer, machine-data owner, inspection lead and data science reviewer.

Discovery questions:
1. What is the grain of production runs, inspected units, sensor readings and defect events?
2. Which system owns each identifier and timestamp?
3. What units and acceptable ranges apply to each measurement?
4. How are rework, scrap, repeated inspections and retests represented?
5. Which missing readings mean sensor outage versus not applicable?
6. What delay is expected for late inspection and sensor events?
7. Which quality indicators require a minimum denominator before comparison?
8. What findings need controlled engineering experiments before action?

Document assumptions, unit conversions, process context, ownership, data retention and sign-off rules.

## 4. Scope

**In scope:** ingestion of multiple source files; configurable schemas; dynamic profiling; unit and timestamp normalization; automated cleaning; duplicate and late-event handling; quarantine; reconciliation; quality metrics; statistical comparisons; root-cause hypothesis register; tests and handover.

**Out of scope:** real-time machine control, predictive maintenance model deployment, confidential employee monitoring, automated process changes and unsupported causal claims.

## 5. Source data contract

Use a documented synthetic generator or public/permitted industrial dataset. Each table must have an explicit grain and key.

| Input | Minimum fields | Grain / key |
|---|---|---|
| `production_runs.csv` | `run_id`, `production_timestamp`, `line_id`, `machine_id`, `shift_id`, `product_id`, `batch_id`, `units_started`, `units_inspected`, `units_passed_first_time`, `units_reworked`, `units_scrapped` | One production run; `run_id` |
| `inspection_events.csv` | `inspection_id`, `run_id`, `unit_id`, `inspection_timestamp`, `defect_flag`, `defect_code`, `measurement_a`, `measurement_b` | One inspection event; `inspection_id` |
| `sensor_readings.csv` | `reading_id`, `machine_id`, `event_timestamp`, `sensor_name`, `reading_value`, `unit` | One sensor reading; `reading_id` |
| `reference_data.csv` | `machine_id`, `line_id`, `product_id`, `defect_code`, `standard_unit`, `valid_min`, `valid_max` | Reference entity/rule rows; documented composite keys |

## 6. Dynamic dataset and cleaning requirements

Different source files may rename columns (e.g. `machine`, `machine_code`, `equipment_id`), change column order, use different date formats, or express the same measurement in approved units. Build a configuration-driven canonical mapping and unit registry.

Required behavior:
- Normalize headers and whitespace, then apply explicit aliases from YAML/JSON configuration.
- Profile all columns dynamically: inferred type, null count/rate, distinct values, duplicate candidates, min/max, quantiles, invalid categories and parse failures.
- Validate required columns, keys, allowed categories, timestamp ranges, unit compatibility and referential integrity.
- Convert known units only through explicit conversion rules; unknown units fail validation and are quarantined.
- Parse timestamps with configured timezone rules; preserve original timestamp and normalized UTC/local representation where appropriate.
- Remove exact duplicate event IDs only when the duplicate policy confirms identical payloads. Conflicting duplicate IDs must be quarantined.
- Do not replace missing sensor readings with zero. Distinguish not-applicable, sensor outage and unknown. Any imputation for analysis must be explicit, bounded, flagged and justified.
- Apply range checks from product/machine reference data. Flag outliers for review; never silently clip/delete process extremes.
- Handle late-arriving events using event time and ingestion time. Reprocessing a batch must not double-count events.
- Retain unknown optional fields in the raw/extended layer and report schema drift. Unknown required semantics stop the affected dataset.
- Quarantine invalid records with source file, batch ID, event ID, original row, failed rule and reason.

No generic "drop all nulls" or "remove all outliers" cleaning is allowed.

## 7. Automated pipeline stages

1. Discover batch files and create a run manifest with hashes and source metadata.
2. Load source data while preserving immutable raw inputs.
3. Normalize aliases, timestamps, units and canonical types.
4. Profile datasets and compare schema snapshots with the last accepted version.
5. Run schema, domain, key, referential and temporal validation.
6. Apply configured safe cleaning and add quality flags.
7. Split accepted and quarantined records with complete lineage.
8. Deduplicate/reconcile event streams using stable IDs and documented late-event policy.
9. Build analytical tables at declared grains (run-level, unit-level and sensor-window-level).
10. Calculate quality metrics and generate a run-quality report.
11. Publish outputs only if critical quality gates pass; otherwise stop with an actionable report.

## 8. Data science analysis

- Define first-pass yield, defect rate, rework rate, scrap rate and denominator rules.
- Reconcile production counts; do not mix run-level and unit-level measures.
- Build defect Pareto by product, line, machine and shift, including sample counts.
- Analyze time trends and process distributions; justify any control chart and subgroup definition.
- Compare process measurements between conforming and defective observations using suitable tests, effect sizes and confidence intervals.
- Investigate missingness patterns and sensor outage periods as potential sources of bias.
- Maintain a root-cause hypothesis register with evidence, alternative explanations, confidence and a proposed controlled validation experiment.
- Do not infer causation from observational data or claim process capability without specification limits and measurement-system evidence.

## 9. Required Python interfaces

| Function | Responsibility |
|---|---|
| `discover_production_batches(data_dir, config)` | Discover batch files and record lineage metadata. |
| `normalize_source_schema(df, source_name, schema_config)` | Map provider-specific headers to canonical fields. |
| `profile_quality_dataset(df, dataset_name)` | Produce dynamic profiling metrics. |
| `normalize_measurement_units(df, unit_config)` | Convert only known, approved units. |
| `validate_production_schema(df, schema_config)` | Validate required fields, types and domain rules. |
| `clean_inspection_events(df, cleaning_config)` | Apply safe cleaning and quality flags. |
| `clean_sensor_readings(df, range_config)` | Validate sensor ranges and preserve outlier flags. |
| `quarantine_invalid_records(df, validation_report)` | Store rejected rows with rule-level reasons. |
| `build_quality_fact_tables(runs, inspections, readings)` | Create tables with explicit grains and joins. |
| `reconcile_production_metrics(fact_tables)` | Check count and join reconciliation. |
| `calculate_quality_metrics(fact_tables)` | Return yield, defect, rework and scrap measures. |
| `run_quality_pipeline(data_dir, config_path, output_dir)` | Orchestrate a logged, repeatable run. |

## 10. Recommended implementation structure

```text
manufacturing_quality_intelligence/
├── README.md
├── requirements.txt
├── config/{schemas,aliases,units,quality_rules}/
├── data/{raw,sample,processed,quarantine}/
├── docs/{data-dictionary,unit-registry,metric-definitions,root-cause-register}.md
├── notebooks/01_data_quality_review.ipynb
├── notebooks/02_quality_analysis.ipynb
├── notebooks/03_root_cause_investigation.ipynb
├── src/
│   ├── ingestion.py
│   ├── schema_mapping.py
│   ├── profiling.py
│   ├── unit_conversion.py
│   ├── cleaning.py
│   ├── validation.py
│   ├── quarantine.py
│   ├── quality_metrics.py
│   ├── pipeline.py
│   └── reporting.py
├── logs/
├── reports/
├── tests/{unit,integration,fixtures}/
└── outputs/
```

## 11. Technology stack and developer practices

**Core:** Python, Pandas, NumPy, Jupyter, Matplotlib/Seaborn, SciPy/statistics, logging, pathlib, YAML/JSON configuration and pytest.  
**Optional:** Pydantic, Parquet, Streamlit or schedulers only if covered by the curriculum or labeled stretch.

Use small cohesive modules, type hints, docstrings, structured log messages, deterministic transformations, configuration validation and explicit exceptions. Keep notebook code focused on exploration and communication; reusable logic belongs in `src/`.

## 12. Validation and tests

Test:
- Column aliases, reordered columns, optional additions, missing required fields and schema changes.
- Known/unknown units, mixed timestamp formats, timezone boundaries and malformed records.
- Exact duplicates, conflicting event IDs, late-arriving events and idempotent reprocessing.
- Missing sensor values, sensor outages, out-of-range readings and legitimate extreme values.
- Referential integrity, invalid defect codes, impossible counts and join-cardinality inflation.
- Accepted + quarantined + duplicate counts reconcile to input counts.
- Hand-calculated yield/defect rates and statistical edge cases (small groups, empty groups, zero denominator).
- Reproducibility from the synthetic generator and documented configuration.

Record actual test commands and results; do not claim execution without evidence.

## 13. Deliverables and acceptance criteria

- [ ] Multi-source schema contracts, alias map, unit registry and data dictionary.
- [ ] Dynamic profiling and schema-drift report for each source batch.
- [ ] Automated, configuration-driven cleaning and validation pipeline.
- [ ] Quarantine output with original values and precise rejection reasons.
- [ ] Run manifest, structured logs, reconciliation and safe rerun behavior.
- [ ] Grain-correct analytical tables and documented KPI calculations.
- [ ] Quality analysis, statistical evidence and root-cause hypothesis register.
- [ ] Unit/integration tests for schema, unit, time, duplicate and data-quality edge cases.
- [ ] README with setup, configuration, run commands, sample results and recovery steps.
- [ ] Stakeholder handover with risks, assumptions and recommended next experiment.

## 14. Controlled change request

A new production line begins sending temperature in Fahrenheit, renames `machine_id` to `equipment_code`, and sends a subset of inspection events late. Update configuration—not hard-coded cleaning logic—then demonstrate unit conversion, schema-drift review, late-event reconciliation and idempotent reruns. Preserve the original batch and include regression evidence.

## 15. Interview and resume evidence

Be ready to discuss canonical schemas, data contracts, dynamic profiling, unit conversion, event-time handling, quarantine design, data grain, join cardinality, imputation decisions and why an observed association is not necessarily a root cause.

Present this as an independent project using a fictional manufacturing scenario. Do not claim Apex employment, a real plant deployment, defect reduction or operational savings unless independently measured in your own reproducible implementation.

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
