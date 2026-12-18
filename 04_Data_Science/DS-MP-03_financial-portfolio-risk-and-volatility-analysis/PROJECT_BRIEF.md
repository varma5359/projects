# DS-MP-03 — Financial Portfolio Risk and Volatility Analysis

**Simulated client:** Cedar Peak Asset Research  
**Industry:** Financial analytics / portfolio risk  
**Level:** Beginner-to-intermediate, with optional advanced extensions  
**Project type:** End-to-end applied Data Science investigation  
**Data policy:** Synthetic or appropriately licensed/public data only; never commit personal, confidential or regulated records.

## 1. Client scenario

Cedar Peak is a fictional research team preparing historical risk summaries for a model portfolio. Analysts need reproducible views of asset returns, volatility, drawdowns, correlations and portfolio-level risk under explicit assumptions. This is historical and educational, not investment advice or a buy/sell recommendation.

This is a fictional portfolio engagement, not paid employment, a real client engagement or a production deployment.

## 2. Business objective

Convert a business question into a defined analytical dataset, validated methodology, defensible findings and a practical decision recommendation. Demonstrate why the method is appropriate, what uncertainty remains and what the business should do next—not just charts or a model.

## 3. Stakeholders and discovery

Primary stakeholders: business sponsor, domain/operations manager, data owner, Data Science lead and decision-maker. Record answers to at least these discovery questions before implementation:

1. What are the return and volatility characteristics of each asset?
2. How do cumulative returns and maximum drawdowns differ?
3. How do correlations vary across full and rolling windows?
4. How does a weighted portfolio compare with individual holdings?
5. How sensitive are metrics to observation windows and weighting assumptions?
6. What limitations make historical metrics unsuitable as standalone forecasts?

Also document the sponsor's decision, reporting cadence, access constraints, success measures, assumptions, exclusions and sign-off owner.

## 4. Scope

**In scope:** problem framing; requirements and acceptance criteria; data inventory/dictionary; quality assessment; reproducible preparation; exploratory and statistical analysis; validation; visual communication; evidence-backed findings; report and handover.

**Out of scope:** confidential real client data; unsupported causal claims; unnecessary cloud/MLOps/deep-learning infrastructure; unsupported production-readiness or business-impact claims. Advanced tools are optional unless verified as taught in the TechPhile Data Science curriculum.

## 5. Data specification

Use documented synthetic data generation or public/permitted sources. These minimum tables define the analytical contract; add fields only with a documented reason.

| `prices.csv` | `date`, `asset_id`, `adjusted_close`, `currency`, `source_name` |
| `assets.csv` | `asset_id`, `asset_name`, `asset_class`, `sector_or_region` |
| `portfolio_weights.csv` | `portfolio_id`, `asset_id`, `weight`, `effective_from`, `effective_to` |
| `market_calendar.csv` | `date`, `market_open_flag`, `holiday_flag` |

### Data quality and modelling rules
- Preserve immutable raw inputs and write processed data separately.
- Record row counts, unique keys, missingness, duplicates, invalid values and join coverage before/after transformations.
- Declare grain and primary/foreign keys for every table. Check join cardinality to prevent duplicated facts and inflated measures.
- Maintain a dictionary with type, definition, unit, allowed values, null meaning and derivation.
- Make date ranges, eligibility/cohort rules and exclusions explicit; never silently drop records.

## 6. Required analytical methodology

- Use public historical data with source/license recorded or clearly labeled synthetic data; preserve raw inputs and retrieval dates.
- Define currency, market calendar, date range, adjusted prices, missing trading days and asset inclusion rules.
- Calculate simple/log returns, cumulative growth, annualized and rolling volatility, drawdowns and maximum drawdown.
- Align return observations before correlation; report pairwise sample sizes and missing-data effects.
- Calculate portfolio returns using explicit weights; state fixed/rebalanced assumptions and validate weight totals.
- Run sensitivity analysis for window length, annualization convention and weight assumptions.
- Discuss non-normality, fat tails, regime shifts, survivorship/look-ahead bias, fees, liquidity and currency.
- VaR/CVaR may be optional stretch if taught; label method and assumptions.

Every statistical result must state population, sample size, estimate, uncertainty and assumptions. A p-value alone is not a business conclusion. Separate descriptive findings, statistical associations and causal conclusions.

## 7. Required deliverables

- Data provenance, license, asset universe and portfolio assumptions.
- Price-data quality report and reproducible return pipeline.
- Notebook with distributions, rolling risk, drawdowns, correlations and portfolio analysis.
- Metric reference sheet with formulas and annualization conventions.
- Sensitivity analysis and historical-risk report.
- Executive summary with caveats and no investment recommendation.
- Reproducible run instructions and handover.

## 8. Required Python function interfaces

Implement these reusable functions in Python modules. Typed parameters may be added, but preserve names and documented return behavior for consistent review.

| `load_price_data(data_dir)` | Load prices, asset metadata and weights. |
| `validate_price_series(prices_df)` | Check dates, duplicates, positive prices, gaps and coverage. |
| `calculate_asset_returns(prices_df, method='simple')` | Calculate aligned simple or log returns. |
| `calculate_risk_metrics(returns_df, annualization_days)` | Calculate volatility and documented risk statistics. |
| `calculate_drawdowns(returns_df)` | Return cumulative wealth, running peak and drawdown. |
| `calculate_portfolio_returns(returns_df, weights_df)` | Apply stated weights/rebalancing assumptions. |
| `build_correlation_analysis(returns_df, window=None)` | Return correlations and pairwise sample counts. |
| `export_risk_report(results, output_dir)` | Save tables, charts and report inputs. |

Functions need docstrings, input/output expectations and deterministic behavior where possible. Separate data access, validation, statistical calculations and presentation. Notebooks should orchestrate and explain analysis rather than contain the entire application in one unstructured script.

## 9. Recommended project structure

```text
portfolio_risk_analysis/
├── README.md
├── requirements.txt
├── data/{raw,processed,sample}/
├── docs/{data-provenance,metric-definitions,portfolio-assumptions}.md
├── notebooks/01_data_quality.ipynb
├── notebooks/02_asset_risk.ipynb
├── notebooks/03_portfolio_risk.ipynb
├── src/{data_loader,returns,risk_metrics,portfolio,reporting}.py
├── reports/
├── tests/
└── outputs/
```

Adapt only when justified; do not create empty folders. Keep large raw data out of version control and provide a small synthetic sample or generator for reproducibility.

## 10. Technology stack

**Core:** Python, Pandas, NumPy, Jupyter Notebook, Matplotlib/Seaborn, SciPy/statistics and pytest or equivalent validation.  
**Optional presentation:** Streamlit for an interactive analytical summary where useful and covered by the role curriculum. A notebook and report are sufficient when a dashboard adds little value.  
**Optional stretch:** Additional statistical modelling/deployment tools only when labeled optional.

Use concepts and tools taught in the matching TechPhile Data Science curriculum. Do not make an untaught tool a mandatory dependency.

## 11. Validation and testing

Include reproducible checks for required columns/types/keys/allowed values; missingness and duplicate handling; invalid dates/ranges and referential integrity; analytical grain and join cardinality; hand-calculated examples for core metrics/statistics; empty groups, zero denominators, small samples and missing periods; and reproducibility of generated datasets and outputs.

Record actual command, environment, date and result. Do not claim tests passed unless executed. Include expected-versus-actual checks for key calculations.

## 12. Acceptance criteria

- [ ] Source/license, retrieval date, currency and date coverage are recorded.
- [ ] Return calculations are checked against hand-calculated examples and do not use future prices.
- [ ] Missing dates and asset alignment are handled explicitly.
- [ ] Volatility annualization, return type, drawdown and rebalancing assumptions are documented.
- [ ] Portfolio weights are validated and returns reconcile to a known example.
- [ ] Correlations include sample sizes and are not interpreted as causation.
- [ ] Sensitivity analysis and limitations are included; no future-performance claim or investment recommendation.
- [ ] Notebook and outputs reproduce.
- [ ] README explains business problem, setup, data provenance, run commands, outputs, findings, limitations and next steps.
- [ ] A stakeholder can understand the recommendation without reading the notebook line by line.
- [ ] A reviewer can reproduce the analysis from documented inputs and commands.
- [ ] Resume claims are limited to personally completed and verifiable work.

## 13. Controlled change request

After baseline analysis, document one realistic stakeholder change (for example, a new segment, revised reporting window or additional guardrail). Assess impact on data, assumptions, code, tests and conclusions. Preserve the baseline result and record regression evidence.

## 14. Final stakeholder handover

Provide executive summary, decision requested, key findings with uncertainty, limitations, recommended next action, reproducibility instructions and open questions. Explain what evidence would change the conclusion. Include a short demonstration and prepare to defend data preparation, method selection, assumptions, validation and trade-offs in an interview.

## 15. Mentor review evidence boundary

A mentor can review submitted files and written evidence but cannot assume code, notebooks, tests or dashboards have executed correctly. Include actual logs, result tables, screenshots where useful and reproducible commands. Binary dashboards need exported evidence and written explanation.

## 16. Resume integrity

This is an independent simulated portfolio project. Never present the fictional organization as an employer or real client. Do not invent sample sizes, significance, model performance, savings or business outcomes. Report only results from your own reproducible implementation.
