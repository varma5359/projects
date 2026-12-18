# DS-MP-01 — Retail Pricing and Promotion Effectiveness Study

**Simulated client:** Northstar Retail Group  
**Industry:** Multi-category retail  
**Level:** Beginner-to-intermediate, with optional advanced extensions  
**Project type:** End-to-end applied Data Science investigation  
**Data policy:** Synthetic or appropriately licensed/public data only; never commit personal, confidential or regulated records.

## 1. Client scenario

Northstar operates 40 fictional stores and an online channel. Category managers run discounts, coupons and seasonal campaigns, but decisions rely on isolated sales totals. The business needs a repeatable analysis of price, promotion, units, revenue and margin to understand which promotions are associated with commercially useful outcomes and where controlled experiments are needed.

This is a fictional portfolio engagement, not paid employment, a real client engagement or a production deployment.

## 2. Business objective

Convert a business question into a defined analytical dataset, validated methodology, defensible findings and a practical decision recommendation. Demonstrate why the method is appropriate, what uncertainty remains and what the business should do next—not just charts or a model.

## 3. Stakeholders and discovery

Primary stakeholders: business sponsor, domain/operations manager, data owner, Data Science lead and decision-maker. Record answers to at least these discovery questions before implementation:

1. Which categories and channels have the highest baseline demand and gross margin?
2. How do promoted and non-promoted periods differ after accounting for product and season?
3. Which discount bands are associated with unit lift, and do they preserve margin?
4. Do results vary by category, store cluster, channel or season?
5. Which comparisons have inadequate sample sizes?
6. What controlled experiments should be run next?

Also document the sponsor's decision, reporting cadence, access constraints, success measures, assumptions, exclusions and sign-off owner.

## 4. Scope

**In scope:** problem framing; requirements and acceptance criteria; data inventory/dictionary; quality assessment; reproducible preparation; exploratory and statistical analysis; validation; visual communication; evidence-backed findings; report and handover.

**Out of scope:** confidential real client data; unsupported causal claims; unnecessary cloud/MLOps/deep-learning infrastructure; unsupported production-readiness or business-impact claims. Advanced tools are optional unless verified as taught in the TechPhile Data Science curriculum.

## 5. Data specification

Use documented synthetic data generation or public/permitted sources. These minimum tables define the analytical contract; add fields only with a documented reason.

| `sales.csv` | `transaction_id`, `date`, `store_id`, `channel`, `product_id`, `units`, `unit_price`, `discount_amount`, `net_sales`, `unit_cost` |
| `products.csv` | `product_id`, `category`, `brand_tier`, `launch_date`, `active_flag` |
| `promotions.csv` | `promotion_id`, `product_id`, `store_id`, `channel`, `start_date`, `end_date`, `promotion_type`, `planned_discount_pct` |
| `calendar.csv` | `date`, `week`, `month`, `quarter`, `holiday_flag`, `season` |

### Data quality and modelling rules
- Preserve immutable raw inputs and write processed data separately.
- Record row counts, unique keys, missingness, duplicates, invalid values and join coverage before/after transformations.
- Declare grain and primary/foreign keys for every table. Check join cardinality to prevent duplicated facts and inflated measures.
- Maintain a dictionary with type, definition, unit, allowed values, null meaning and derivation.
- Make date ranges, eligibility/cohort rules and exclusions explicit; never silently drop records.

## 6. Required analytical methodology

- Define grain as product × store/channel × day; document aggregation from transaction rows.
- Profile missingness, duplicates, invalid dates, negative units, invalid discounts and orphan keys.
- Derive discount percentage, gross margin, promotion exposure and weekly demand; define formulas.
- Perform EDA by category, channel, store cluster and time.
- Compare groups using confidence intervals and suitable tests; check skew, sample size, repeated observations and confounding.
- Regression or stratification is optional where taught; document assumptions and diagnostics.
- Treat elasticity and promotion lift as association unless a credible experimental/quasi-experimental design supports causality.
- Propose a next experiment with hypothesis, treatment/control, randomization unit, primary metric, guardrails and power rationale.

Every statistical result must state population, sample size, estimate, uncertainty and assumptions. A p-value alone is not a business conclusion. Separate descriptive findings, statistical associations and causal conclusions.

## 7. Required deliverables

- Business discovery notes, scope, assumptions and acceptance criteria.
- Data dictionary, source-to-field mapping, quality report and reproducible cleaning pipeline.
- EDA and statistical analysis notebooks with diagnostics.
- Reusable analysis modules and documented function contracts.
- Margin-aware promotion effectiveness report with uncertainty and segment findings.
- Optional Streamlit decision dashboard; notebook/report is acceptable if dashboard adds little value.
- Experiment recommendation memo and stakeholder handover.

## 8. Required Python function interfaces

Implement these reusable functions in Python modules. Typed parameters may be added, but preserve names and documented return behavior for consistent review.

| `load_retail_data(data_dir)` | Load source files and validate required columns. |
| `validate_retail_data(tables)` | Return structured quality findings; never silently discard rows. |
| `prepare_daily_product_sales(tables)` | Aggregate to declared grain and join dimensions safely. |
| `calculate_promotion_metrics(df)` | Add discount, net sales, gross margin and promotion exposure. |
| `compare_promotion_groups(df, group_cols)` | Return sample sizes, estimates, confidence intervals and test metadata. |
| `build_category_summary(df)` | Produce category/channel summary with denominators. |
| `save_analysis_outputs(results, output_dir)` | Persist reproducible outputs. |

Functions need docstrings, input/output expectations and deterministic behavior where possible. Separate data access, validation, statistical calculations and presentation. Notebooks should orchestrate and explain analysis rather than contain the entire application in one unstructured script.

## 9. Recommended project structure

```text
retail_pricing_study/
├── README.md
├── requirements.txt
├── data/{raw,processed,sample}/
├── notebooks/01_data_quality.ipynb
├── notebooks/02_exploratory_analysis.ipynb
├── notebooks/03_promotion_effectiveness.ipynb
├── src/{data_loader,validation,feature_engineering,statistics,reporting}.py
├── app/                  # optional Streamlit dashboard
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

- [ ] Synthetic source data and generation assumptions are documented.
- [ ] Grain and join cardinalities are explicit; no join inflates sales or margin.
- [ ] Revenue, discount and gross margin reconcile to source totals within stated tolerances.
- [ ] Comparisons include sample sizes, confidence intervals and caveats.
- [ ] No causal lift or elasticity claim is made from uncontrolled observational data.
- [ ] Filters recalculate metrics for the selected population and show denominators.
- [ ] Report includes practical recommendations, risks and a proposed controlled experiment.
- [ ] Pipeline reproduces from a clean environment.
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
