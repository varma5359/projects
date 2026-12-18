# DS-MP-05 — Customer Lifetime Value and Retention Economics Analytics Pipeline

**Simulated client:** Orbit Subscription Services  
**Industry:** Subscription commerce and customer analytics  
**Level:** Intermediate, with advanced extensions clearly marked  
**Project type:** End-to-end Data Science investigation with automated multi-source preparation  
**Data policy:** Synthetic or appropriately licensed/public data only. Use synthetic customer identifiers; never commit personal records.

## 1. Client scenario

Orbit is a fictional subscription business receiving customer, subscription, invoice, payment and product-usage exports from separate systems. The exports are not consistent: column names change between releases, timestamps use different formats, some monetary values are strings, customer IDs have formatting differences, cancelled subscriptions appear in later snapshots, and payment events may be duplicated or arrive late.

Leadership cannot reliably compare customer cohorts, recurring revenue, repeat purchases, retention and lifetime value because analysts manually repair every new export. Build a reusable data preparation and analysis system that handles changing source schemas safely and produces traceable customer-lifecycle datasets.

This is not a churn-classification project. The focus is customer economics, cohort analysis, retention measurement and defensible estimation—not building a production recommendation or churn model.

This is an independent simulated portfolio project, not paid employment or a real client engagement.

## 2. Business objective

Create a configuration-driven pipeline that ingests changing customer and transaction datasets, profiles and validates them, applies documented cleaning and reconciliation rules, and builds analysis-ready customer and monthly cohort tables.

Use the trusted outputs to answer:
- Which acquisition cohorts retain paying customers over time?
- How do repeat purchase/subscription patterns vary by segment?
- What is the distribution of observed customer revenue and contribution margin?
- How sensitive are lifetime value estimates to observation windows, refunds, costs and censoring?
- Which retention patterns merit further investigation?

## 3. Stakeholders and discovery

Stakeholders: subscription business lead, finance analyst, customer operations manager, product analyst, data owner and data science reviewer.

Clarify:
1. What is a customer, subscription, active month, renewal, cancellation and reactivation?
2. What is the grain and key of each source system?
3. Are invoices, payments, refunds and credits separate events?
4. Which event timestamp is authoritative: created, effective, paid or ingested?
5. How should duplicate payment notifications and late refunds be reconciled?
6. What currency, tax, discount and revenue-recognition assumptions apply?
7. How are incomplete observation windows and right-censored cohorts handled?
8. What minimum cohort size is required before reporting segment results?

Record business definitions, owners, exclusions, privacy rules and sign-off.

## 4. Scope and boundaries

**In scope:** multi-source ingestion; dynamic schema mapping; profiling; validation; customer ID normalization; timestamp and currency checks; duplicate/event reconciliation; safe cleaning; quarantine; cohort and revenue modelling; retention and CLV analysis; tests; reporting and handover.

**Out of scope:** production churn prediction, individualized pricing, customer targeting, automated marketing actions, payment processing, personal data and unsupported causal claims.

## 5. Source data contract

Use synthetic datasets with a documented generator or public/permitted data. Define source grain and stable keys.

| Input | Minimum canonical fields | Grain / key |
|---|---|---|
| `customers.csv` | `customer_id`, `signup_timestamp`, `acquisition_channel`, `country_group`, `customer_type` | One customer; `customer_id` |
| `subscriptions.csv` | `subscription_id`, `customer_id`, `plan_id`, `start_timestamp`, `end_timestamp`, `subscription_status`, `billing_frequency` | One subscription period; `subscription_id` |
| `billing_events.csv` | `event_id`, `invoice_id`, `customer_id`, `event_type`, `event_timestamp`, `amount`, `currency`, `status` | One billing event; `event_id` |
| `product_usage.csv` | `usage_event_id`, `customer_id`, `event_timestamp`, `activity_type`, `quantity` | One usage event; `usage_event_id` |
| `plan_reference.csv` | `plan_id`, `plan_name`, `list_price`, `currency`, `effective_from`, `effective_to` | One plan/version period |

## 6. Dynamic dataset and automated cleaning requirements

Support provider-specific aliases such as `client_id`, `customer_key` → `customer_id`; `created_at`, `event_date` → the appropriate canonical timestamp only when source configuration identifies its meaning.

Required pipeline behavior:
- Normalize headers and map aliases through version-controlled source configuration.
- Profile every input dynamically: types, nulls, uniqueness, cardinality, numeric ranges, date coverage, category drift and duplicate candidates.
- Validate required fields, types, keys, foreign keys, allowed event types, currencies and effective-date rules.
- Normalize identifiers conservatively (trim whitespace, preserve leading zeros where identifiers are strings); do not merge customers based on fuzzy name matching.
- Parse timestamps with explicit timezone assumptions and preserve original values for audit.
- Parse monetary strings, decimal separators and currency codes using source-specific rules. Never combine currencies without a documented conversion source/date.
- Treat refunds, chargebacks, credits and failed payments as distinct event types; do not count every positive invoice as realized revenue.
- Deduplicate only using stable event identifiers and a documented conflict policy. Conflicting duplicate IDs are quarantined.
- Reconcile subscription snapshots and billing events; do not infer cancellation from a missing row.
- Handle late events and revised exports using event time, ingestion time and batch identity.
- Distinguish true zero, missing, not applicable and unknown. Never fill unknown revenue or usage with zero without a documented semantic rule.
- Keep new optional columns in a raw/extended layer and report schema drift. Missing required fields or ambiguous mappings must stop the affected source.
- Quarantine invalid rows with source, batch, row/event ID, failed rule and reason. No silent drops.

## 7. Automated pipeline stages

1. Discover source files and create batch manifest, hashes and source metadata.
2. Load immutable raw exports using source-specific parser settings.
3. Normalize aliases, identifiers, timestamps, currencies and canonical types.
4. Profile every source and compare schema snapshots to prior accepted versions.
5. Validate contracts, keys, event types, ranges and referential integrity.
6. Clean only according to explicit configuration; attach quality flags and provenance.
7. Quarantine invalid/conflicting events with rule-level explanations.
8. Reconcile billing events, refunds, subscriptions and customer references.
9. Build customer-month, subscription-period and cohort fact tables at explicit grains.
10. Calculate retention, revenue and observed-value metrics; generate a run report.
11. Publish only after critical gates and reconciliation pass; fail with actionable messages otherwise.

## 8. Required Data Science analysis

- Define cohort entry, active paying customer, retained customer, churned subscription, reactivation, gross revenue, refunds, net revenue and contribution margin.
- Build monthly acquisition cohorts and retention tables with correct denominators and incomplete-period handling.
- Calculate repeat purchase/subscription rates and revenue distribution by pre-defined segments.
- Distinguish recognized/collected revenue from invoice value; document refunds, discounts, tax and currency treatment.
- Estimate observed customer value over fixed windows; if estimating future CLV, state assumptions, validate against held-out historical cohorts and present sensitivity ranges.
- Use survival analysis only as an optional stretch unless taught; explain censoring if used.
- Compare segments with sample sizes, confidence intervals and effect sizes; avoid causal claims from observational data.
- Perform sensitivity analysis for refunds, costs, observation windows and cohort eligibility.
- Do not build or imply a churn prediction model; that belongs to a separate predictive ML project.

## 9. Required Python interfaces

| Function | Responsibility |
|---|---|
| `discover_customer_data_sources(data_dir, config)` | Find files and record batch/source metadata. |
| `normalize_customer_schema(df, source_name, mapping_config)` | Map aliases deterministically. |
| `profile_customer_dataset(df, source_name)` | Produce dynamic column and quality profiles. |
| `validate_customer_contract(df, source_name, schema_config)` | Validate required fields, types and domain rules. |
| `normalize_customer_identifiers(df, id_config)` | Apply safe identifier normalization. |
| `clean_billing_events(df, cleaning_config)` | Parse amounts and flag invalid/ambiguous events. |
| `reconcile_billing_events(events_df, reconciliation_config)` | Resolve duplicates, refunds and event consistency. |
| `quarantine_customer_records(df, validation_report)` | Preserve invalid rows and reasons. |
| `build_customer_month_facts(customers, subscriptions, billing, usage)` | Build grain-correct analytical tables. |
| `calculate_cohort_retention(customer_month_df)` | Return cohort denominators and retention. |
| `estimate_customer_value(customer_month_df, assumptions)` | Return observed value and optional scenario estimates. |
| `run_customer_analytics_pipeline(data_dir, config_path, output_dir)` | Run the complete workflow with logs and reconciliation. |

## 10. Recommended implementation structure

```text
customer_lifetime_value_analytics/
├── README.md
├── requirements.txt
├── config/{schemas,source_mappings,cleaning_rules,metric_rules}/
├── data/{raw,sample,processed,quarantine}/
├── docs/{data-dictionary,metric-definitions,revenue-policy,cohort-methodology}.md
├── notebooks/01_data_quality_and_reconciliation.ipynb
├── notebooks/02_cohort_retention.ipynb
├── notebooks/03_customer_value_analysis.ipynb
├── src/
│   ├── ingestion.py
│   ├── schema_mapping.py
│   ├── profiling.py
│   ├── cleaning.py
│   ├── validation.py
│   ├── billing_reconciliation.py
│   ├── customer_facts.py
│   ├── cohort_analysis.py
│   ├── customer_value.py
│   ├── pipeline.py
│   └── reporting.py
├── logs/
├── reports/
├── tests/{unit,integration,fixtures}/
└── outputs/
```

## 11. Technology and developer expectations

**Core:** Python, Pandas, NumPy, Jupyter, Matplotlib/Seaborn, SciPy/statistics, logging, pathlib, YAML/JSON configuration and pytest.  
**Optional:** SQL database, Parquet, Pydantic, Streamlit or orchestration only if taught or labeled stretch.

Implement modular, reusable functions with type hints, docstrings, deterministic behavior, explicit exceptions, structured logs and configurable rules. Keep notebooks for exploration and explanation; keep reusable pipeline logic in modules.

## 12. Validation and test plan

Test:
- Header aliases, column order changes, optional new columns, missing required fields and ambiguous mappings.
- Mixed date/time formats, timezone assumptions, decimal separators, currency mismatches and invalid numeric strings.
- Identifier whitespace/leading zeros, duplicate customers and foreign-key failures.
- Duplicate billing events, conflicting IDs, late refunds, failed payments and subscription state transitions.
- Missing versus zero revenue/usage; no silent imputation.
- Join cardinality, customer-month grain, cohort denominators and revenue reconciliation.
- Incomplete cohorts, small groups, zero denominators, refunds exceeding charges and negative net revenue.
- Idempotent reruns and input/accepted/quarantined/duplicate count reconciliation.
- Hand-calculated cohort retention and observed customer value examples.

Record actual commands/results. Do not claim tests passed unless run.

## 13. Deliverables and acceptance criteria

- [ ] Source contracts, field dictionary, aliases and metric/revenue definitions.
- [ ] Dynamic profiling and schema-drift report for every input batch.
- [ ] Configurable automated cleaning, validation and quarantine pipeline.
- [ ] Batch lineage, structured logs, event reconciliation and idempotent reruns.
- [ ] Customer-month and cohort datasets with explicit grains and join checks.
- [ ] Retention, revenue and customer-value analysis with uncertainty and caveats.
- [ ] Sensitivity analysis and stakeholder decision memo.
- [ ] Unit/integration tests for schema changes, event edge cases and calculations.
- [ ] README with setup, configuration, commands, sample outputs and troubleshooting.
- [ ] Handover explains quality failures, data limitations and rerun/recovery steps.

## 14. Controlled change request

The billing provider renames `customer_id`, introduces a new `credit_note` event, changes amount formatting and sends a refund after the original monthly close. Update source configuration and event rules; do not hard-code a one-off patch. Demonstrate schema-drift detection, safe parsing, late-event reconciliation, corrected cohort metrics and a regression report.

## 15. Interview and resume evidence

Be prepared to explain source contracts, schema drift, dynamic profiling, customer identity rules, revenue reconciliation, event-time versus ingestion-time, cohort denominators, censoring, observed versus projected CLV and why observational retention differences are not causal effects.

Describe this as an independent customer analytics pipeline built against a fictional subscription scenario. Do not claim employment at Orbit, real customer impact or production deployment. Resume metrics must come from your own reproducible implementation.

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
