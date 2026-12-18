# MLE-MP-02 — Retail Demand Forecasting and Inventory Planning

## MLE-MP-02 — Retail Demand Forecasting and Inventory Planning

**Business problem:** Forecast SKU demand across horizons and translate uncertainty into inventory planning signals.

**Build and submit:** Time-based validation, seasonal baselines, forecasting models, backtesting and forecast service. Include setup instructions, tests/evaluation, a short demo, limitations and an interview explanation.

**Resume evidence:** Compare MAE/WAPE with naive baselines and explain horizon-specific errors. Quantify only results reproduced by the student.

## Delivery requirements

Treat this as a simulated company engagement. Document stakeholders, discovery questions, assumptions, scope, exclusions, functional/non-functional requirements, business rules and measurable acceptance criteria before implementation.

Use only technologies taught in the matching TechPhile career curriculum as mandatory requirements. Untaught technologies are optional stretch work.

## Recommended student workspace

```text
mle-mp-02/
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

## Implementation blueprint — SKU-level forecasting with honest backtesting

Define demand grain (SKU × location × day/week), target, forecast horizons, stockout/censoring assumptions, promotions and calendar effects. Build a calendar-complete panel and document zero-sales versus missing data. Compare naive, seasonal-naive and moving-average baselines before statistical/ML candidates. Use rolling-origin backtesting with no random shuffle; tune using historical folds only. Report horizon- and segment-level MAE/WAPE/bias and prediction-interval coverage. Convert forecasts into reorder signals using explicit lead time, safety stock and service-level assumptions; keep business rules separate from model output.

Implement build_demand_panel, validate_calendar_coverage, create_rolling_folds, build_lag_features, train_forecast_candidates, backtest_by_horizon, estimate_prediction_intervals and calculate_reorder_signal.

Test new SKU cold start, sparse/intermittent demand, missing dates, stockout periods, promotion spikes, returns/negative quantities, changing lead times and future-data leakage. Compare model results to seasonal-naive baseline and report under-forecast/over-forecast costs separately.

Evidence: panel contract, fold timeline, baseline/model table, horizon error slices, residual analysis, forecast intervals, reorder simulation and reproducible forecast output.


Define demand grain (SKU × location × day/week), target, forecast horizons, stockout/censoring assumptions, promotions and calendar effects. Build a calendar-complete panel and document zero-sales versus missing data. Compare naive, seasonal-naive and moving-average baselines before statistical/ML candidates. Use rolling-origin backtesting with no random shuffle; tune using historical folds only. Report horizon- and segment-level MAE/WAPE/bias and prediction-interval coverage. Convert forecasts into reorder signals using explicit lead time, safety stock and service-level assumptions; keep business rules separate from model output.

Implement build_demand_panel, validate_calendar_coverage, create_rolling_folds, build_lag_features, train_forecast_candidates, backtest_by_horizon, estimate_prediction_intervals and calculate_reorder_signal.

Test new SKU cold start, sparse demand, missing dates, stockout periods, promotion spikes, returns, changing lead times and future-data leakage. Compare results to seasonal-naive baseline and report under-forecast/over-forecast costs separately.

Evidence: panel contract, fold timeline, baseline/model table, horizon error slices, residual analysis, forecast intervals, reorder simulation and reproducible output.

## Experience pathway (0–3 years)

### 0–1 years — valid forecasting baseline
Define the forecast grain (such as item/location/time period), forecast horizon and target. Prepare chronological data, create a naive baseline and the specified model, and evaluate using a time-ordered holdout. Explain how the forecast supports inventory planning without treating it as a guaranteed demand value.

### 1–2 years — robust backtesting
Complete the documented feature generation, rolling/temporal validation, model comparison, forecast output and planning logic. Test new/missing SKUs, sparse histories, stockout periods, promotions/holidays where present and zero/negative values. Report error by horizon and relevant segments.

### 2–3 years — operational forecasting quality
Within the same planning workflow, improve reproducible backfills, forecast monitoring, data freshness, model versioning, runtime and exception handling. Document forecast bias, uncertainty and planner override/review. Do not introduce new supply-chain capabilities outside the brief.

**Technology tiers:** Core = the existing required Python/forecasting stack and data formats. Supporting = listed validation, experiment and reporting tools. Optional stretch = only explicitly optional optimization or deployment tools.