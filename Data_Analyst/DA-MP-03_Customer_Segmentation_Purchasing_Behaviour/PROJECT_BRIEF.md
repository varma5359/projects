# DA-MP-03 — Customer Segmentation and Purchasing Behaviour
## Client Assignment Documentation | Intermediate

**Client:** Mosaic Market (fictional)  
**Department:** Customer Retention and Marketing Analytics  
**Your role:** Junior Data Analyst  
**Primary tools:** Python, Pandas, NumPy, Jupyter Notebook, Matplotlib, Seaborn  
**Estimated guided learning:** 12–16 hours  
**Project type:** Customer Behaviour Analytics

---

# 1. Project Overview

## 1.1 What is this project?

Mosaic Market is a fictional direct-to-consumer retailer. The company has customer profile and transaction records, but its marketing team sends nearly the same campaign to every customer. The retention manager suspects that customers have different purchase patterns: some purchased recently, some purchase frequently, and others have not purchased for a long time.

The company wants a descriptive customer segmentation analysis. You are assigned as a junior Data Analyst. You will inspect the data, prepare transaction records, calculate Recency, Frequency and Monetary (RFM) features, define explainable customer groups and communicate what those groups may mean for future marketing activity.

## 1.2 Client request

> "Help us understand our customer base. Which customers have purchased recently? Which customers purchase frequently? Which groups account for a large share of historical sales? We want understandable segments that can help our team plan future retention experiments. Do not give us a black-box score that nobody can explain."

## 1.3 Decisions the analysis may support

- Which customer groups should the retention team investigate?
- Which groups have not purchased recently?
- Which groups contribute a large share of observed-period spend?
- Are there groups with low frequency but high monetary value?
- What additional experiment could test whether a targeted campaign changes behaviour?

Segmentation describes observed data. It does not prove that a campaign will improve retention.

---

# 2. Business Objectives

1. Understand the business meaning of customer and transaction records.
2. Confirm the grain of every source table.
3. Assess data quality and document cleaning decisions.
4. Prepare an analysis-ready transaction dataset using reusable Python functions.
5. Calculate customer-level Recency, Frequency and Monetary features.
6. Define transparent RFM segment rules and explain the thresholds.
7. Compare segment sizes and purchasing behaviour.
8. Visualize the findings and prepare an experiment proposal.
9. Explain limitations, especially observation-window and data-coverage limitations.

---

# 3. Stakeholders and Discovery Questions

| Stakeholder | Need | Questions |
|---|---|---|
| Retention Manager | Understand inactive and frequent groups | What action might each segment inform? |
| CRM Analyst | Plan future campaigns | Which communication channels are available? |
| E-Commerce Analyst | Define valid purchases | Which statuses and returns count as purchases? |
| Finance Analyst | Understand monetary value | Are discounts, refunds and tax included? |
| Data Owner | Explain customer history | Is the dataset complete for the full customer lifecycle? |
| Privacy Owner | Responsible customer analysis | Which fields must not be used for targeting? |

Clarify:
- What is the observation start and end date?
- What reference date should be used for Recency?
- Does one row represent an order, an order line or a payment event?
- Is there a unique order ID?
- How are cancelled and returned transactions represented?
- Is Monetary based on gross or net sales?
- Are customer IDs stable across source systems?
- Are customer records duplicated or merged?
- Are there any sensitive attributes that must be excluded?

Record assumptions where the client has not supplied an answer.

---

# 4. Scope and Exclusions

## In scope

- Dataset inspection and data profiling.
- Missing, duplicate and invalid-value analysis.
- Customer/transaction key validation.
- Data cleaning with Pandas.
- Customer-level feature engineering.
- RFM score and transparent segment assignment.
- Segment comparison and visualizations.
- Sensitivity analysis of thresholds.
- Evidence-based recommendations and a future experiment proposal.

## Out of scope

- Claiming causal retention improvement.
- Treating rule-based RFM as machine-learning clustering.
- Predictive customer lifetime value.
- Individual-level automated marketing decisions.
- Sensitive-attribute targeting.
- Deep learning or recommendation models.

Optional clustering is a stretch topic only if it is covered by the relevant TechPhile curriculum.

---

# 5. Dataset Design and Data Dictionary

## 5.1 Expected source files

### customers.csv — one row per customer

| Column | Meaning |
|---|---|
| customer_id | Stable customer identifier |
| signup_date | Registration date |
| city | Customer city, if available |
| acquisition_channel | Original acquisition source, if available |
| customer_type | Supplied customer type, if available |

### transactions.csv — confirm actual grain before analysis

| Column | Meaning |
|---|---|
| transaction_id | Unique transaction or line ID |
| order_id | Order/basket identifier, if available |
| customer_id | Customer reference |
| transaction_date | Purchase date |
| product_id | Product reference, if available |
| quantity | Units purchased |
| unit_price | Selling price per unit |
| discount_rate | Discount percentage, if supplied |
| transaction_status | Completed, cancelled, returned etc. |

If the actual file has different names, create a source mapping. Do not assume a missing Order_ID exists.

## 5.2 Grain rules

- Customer profile grain: one row per customer.
- Transaction grain: must be confirmed from the source.
- If a customer places an order with three products, there may be three transaction lines but only one order.
- Frequency must be called transaction frequency or distinct order frequency according to the actual available identifier.
- Never describe line count as order count.

## 5.3 Metric definitions

Choose a fixed reference date and record it.

- **Recency:** number of days between the customer's most recent eligible purchase and the reference date.
- **Frequency:** number of eligible distinct orders during the observation window. If no order_id exists, use a correctly labelled transaction count.
- **Monetary:** eligible net sales during the observation window.
- **Net line sales:** quantity × unit price less documented discount.
- **Customer contribution:** customer Monetary divided by total Monetary, if total Monetary is positive.

Use only client-approved completed transactions for primary RFM calculations. Report returns and cancellations separately.

---

# 6. Data Quality and Cleaning Requirements

Inspect:

- File existence, encoding, row count and column names.
- Duplicate customer IDs and transaction IDs.
- Missing customer IDs, transaction dates and purchase values.
- Invalid dates and dates outside the observation period.
- Negative quantities and prices.
- Invalid discount values.
- Unrecognized statuses.
- Transaction customer IDs that do not match the customer table.
- Customers with no eligible transactions.
- Transactions occurring after the selected reference date.

Preserve raw files unchanged. Every exclusion or correction must have a documented reason. Do not replace missing customer values with invented identifiers.

---

# 7. Required Python Project Structure

```text
DA-MP-03_Customer_Segmentation_Purchasing_Behaviour/
├── README.md
├── project.json
├── requirements.txt
├── .env.example
├── documentation/
│   ├── 00_client_brief_and_project_overview.md
│   ├── 01_stakeholders_and_discovery.md
│   ├── 02_business_requirements_brd.md
│   ├── 03_functional_requirements_frd.md
│   ├── 04_data_dictionary_and_grain.md
│   ├── 05_data_quality_and_cleaning_rules.md
│   ├── 06_rfm_metric_definitions.md
│   ├── 07_segment_rules_and_thresholds.md
│   ├── 08_analysis_and_visualization_requirements.md
│   ├── 09_validation_and_business_report.md
│   └── 10_limitations_and_handover.md
├── data/
│   ├── raw/
│   │   ├── customers.csv
│   │   └── transactions.csv
│   └── processed/
├── notebooks/
│   └── customer_segmentation_analysis.ipynb
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── data_quality.py
│   ├── data_cleaner.py
│   ├── feature_engineering.py
│   ├── rfm_analysis.py
│   └── visualization.py
├── reports/
│   ├── segment_insights.md
│   └── experiment_proposal.md
├── tests/
│   └── test_customer_metrics.py
└── mentor/
    ├── learning_path.json
    ├── module_map.json
    └── mentor_instructions.md
```

---

# 8. Required Functions and Their Responsibilities

The reference implementation should use the following function interfaces. Keep functions small and document their inputs and outputs.

| File | Function | Responsibility |
|---|---|---|
| data_loader.py | `load_customers(path)` | Load customer records |
| data_loader.py | `load_transactions(path)` | Load transaction records |
| data_quality.py | `profile_dataset(df)` | Return shape, types, nulls, duplicates and summaries |
| data_quality.py | `check_key_quality(df, key)` | Identify missing/duplicate keys |
| data_cleaner.py | `clean_customer_data(df)` | Apply documented customer-field rules |
| data_cleaner.py | `clean_transaction_data(df)` | Apply transaction cleaning rules |
| data_cleaner.py | `filter_eligible_transactions(df)` | Apply agreed purchase-status rules |
| feature_engineering.py | `calculate_net_sales(df)` | Calculate line-level net sales |
| feature_engineering.py | `build_customer_features(df, reference_date)` | Build customer-level RFM features |
| rfm_analysis.py | `assign_rfm_scores(df)` | Assign documented scores |
| rfm_analysis.py | `assign_customer_segments(df)` | Apply transparent segment rules |
| rfm_analysis.py | `summarize_segments(df)` | Summarize group size and behaviour |
| visualization.py | `plot_rfm_distributions(df)` | Plot feature distributions |
| visualization.py | `plot_segment_summary(df)` | Compare segment profiles |

The actual source code must define consistent argument names and return types. The Mentor should explain each function's input, transformation and output.

---

# 9. RFM Analysis Requirements

## 9.1 Recency

For each customer, find the latest eligible purchase date and calculate days to the fixed reference date. Lower recency means a more recent purchase.

## 9.2 Frequency

Count distinct eligible Order_ID values per customer. If Order_ID is unavailable, the report must explicitly state that transaction count is used as a proxy.

## 9.3 Monetary

Sum eligible net sales for each customer over the observed period. State how discounts, returns and refunds are treated.

## 9.4 Segment design

Create a transparent rule table. Example segment labels may include:

- Recent and frequent.
- High historical spend.
- Regular customers.
- New/recent customers.
- At-risk due to inactivity.
- Low observed activity.

These labels are illustrative. Define exact thresholds using the supplied data and document why they were selected. Do not present them as universal industry thresholds.

## 9.5 Sensitivity analysis

Show whether segment counts materially change when thresholds are adjusted. Identify very small segments and outliers. Explain that the chosen segmentation is a descriptive business rule, not a natural law.

---

# 10. Required Analysis and Business Questions

1. How many customer records are present?
2. How many customers have at least one eligible purchase?
3. What is the distribution of Recency?
4. Which customers/groups have the highest Frequency?
5. Which segments contribute the largest observed-period Monetary value?
6. What share of customers belongs to each segment?
7. Are high-spend customers also frequent?
8. Which groups have not purchased recently?
9. How do results change under alternative RFM thresholds?
10. What additional experiment could test whether a targeted intervention changes repeat purchase behaviour?

For every chart, write what the chart shows and why the client should care.

---

# 11. Required Visualizations

- Recency distribution.
- Frequency distribution.
- Monetary distribution, with skew/outliers considered.
- Customer count by segment.
- Monetary contribution by segment.
- Recency versus Monetary scatter plot or suitable alternative.
- Segment profile table showing median/mean metrics with clear definitions.

Use appropriate scales. If Monetary is highly skewed, explain any log transformation. Do not hide outliers without documenting the choice.

---

# 12. Validation Requirements

- Confirm source row counts.
- Confirm customer key uniqueness.
- Confirm transaction identifier uniqueness at the documented grain.
- Report unmatched customer IDs.
- Manually recalculate RFM for at least two sample customers.
- Confirm each eligible transaction contributes to the correct customer.
- Confirm segment counts sum to the number of eligible customers.
- Confirm Monetary segment totals reconcile with overall Monetary.
- Confirm reference date and observation window are fixed and documented.
- Test boundary cases: no purchase, one purchase, same-day purchase, returned order and missing date.

---

# 13. Client Report Requirements

Create `reports/segment_insights.md` with:

1. Executive summary.
2. Client question and analysis scope.
3. Source data and transaction grain.
4. Cleaning and quality issues.
5. Reference date and observation window.
6. RFM definitions and thresholds.
7. Segment sizes and profiles.
8. Key findings with chart/table evidence.
9. Recommended groups for further investigation.
10. Proposed controlled experiment.
11. Limitations and additional data needed.

Create `reports/experiment_proposal.md` to state the proposed audience, treatment, control, primary outcome, measurement window and risks. This is a proposal, not proof of campaign impact.

---

# 14. AI Mentor — Module-by-Module Learning Plan

| Module | Teaching topic | Artefact |
|---|---|---|
| 1 | Client problem and customer lifecycle | Client brief |
| 2 | Python/Jupyter workflow and source inspection | Notebook |
| 3 | Data quality, keys and missing values | data_quality.py |
| 4 | Cleaning and eligibility rules | data_cleaner.py |
| 5 | Pandas merge/groupby and transaction grain | Notebook |
| 6 | Net sales and reference date | feature_engineering.py |
| 7 | Recency, Frequency and Monetary | rfm_analysis.py |
| 8 | Segment rules and thresholds | Segment rule table |
| 9 | Visualization and business interpretation | visualization.py |
| 10 | Sensitivity, recommendations and limitations | Reports |

For every module, the Mentor must answer: **What is it? Why do we need it? What does the client expect? What data is needed? How do we implement it? What should the output look like? What decision can it support?**

The Mentor must explain the actual DataFrame columns, row counts and code. It must label toy examples clearly and must never invent segment counts or customer results.

---

# 15. Final Learning Outcome

The learner should be able to explain how customer and transaction data is prepared, how RFM metrics are calculated, why the reference date and transaction eligibility rules matter, how transparent segments are created, and why segmentation does not prove campaign effectiveness.

This is a simulated portfolio engagement using fictional business context and synthetic/licensed data. Do not claim a real retention improvement or actual client delivery.


# 15. Python Implementation Contract and Segmentation Governance

Implement the analysis as a reproducible Python package supported by a notebook. The notebook should explain the work; reusable transformations and calculations belong in `src/`.

## 15.1 Required functions

| Function | Responsibility | Expected output |
|---|---|---|
| `load_customer_data(path, config)` | Load customer and transaction sources | Source DataFrames and load metadata |
| `validate_source_keys(customers, transactions)` | Check identifiers, nulls and referential integrity | Validation report |
| `clean_customer_records(customers, rules)` | Normalize fields and quarantine invalid rows | Clean customers and rejected rows |
| `clean_transaction_records(transactions, rules)` | Parse dates, validate quantities/amounts and deduplicate | Clean transactions and rejected rows |
| `build_customer_features(transactions, as_of_date)` | Build RFM and purchase-behaviour features | One row per customer |
| `calculate_rfm_scores(features, score_config)` | Score recency, frequency and monetary value | Scored customer table |
| `assign_customer_segments(scored, segment_rules)` | Apply documented, configurable segment rules | Segment label and reason |
| `profile_segment_stability(features, config)` | Test sensitivity to date window and thresholds | Stability comparison |
| `summarize_segments(segmented)` | Calculate size, revenue, frequency and average value | Segment KPI table |
| `export_analysis_outputs(results, output_dir)` | Save tables, charts and metadata | Reproducible output package |

## 15.2 Feature and metric rules

- Define the analysis `as_of_date` explicitly; never use an implicit machine date for a reproducible run.
- Recency = days between the as-of date and the customer's latest eligible purchase.
- Frequency = distinct eligible order count, not transaction-line count.
- Monetary value = sum of eligible net order revenue after documented discounts/refunds.
- Aggregate transaction lines to order/customer grain before computing order frequency or AOV.
- Exclude cancelled orders and document treatment of partial/full refunds.
- Keep customer identifiers as identifiers, not numeric measures.

## 15.3 Segmentation requirements

Start with transparent RFM rules or quantile scoring. Document score direction, tie handling, minimum activity and segment definitions. If clustering is used as an extension, standardize appropriate features, justify the number of clusters, profile cluster characteristics and compare the result with the interpretable RFM baseline.

Do not label a segment "high value" based only on a model cluster number. Provide a business-readable profile and evidence for each label.

## 15.4 Reproducibility and validation

- Store thresholds, date window, column mappings and segment definitions in a configuration file.
- Preserve raw data; write rejected records with issue codes.
- Validate one-row-per-customer output and uniqueness of customer keys.
- Manually verify RFM for at least three sample customers.
- Test that changing `as_of_date` changes recency as expected.
- Compare segment totals with overall customer and revenue totals.
- Run sensitivity analysis for at least two date windows or score-threshold configurations.

Required deliverables: source profile, cleaned datasets, customer feature table, segment definitions, segment KPI report, charts, reproducible notebook, configuration and limitations memo.

## 16. Experience-level implementation pathway (0–3 years)

### 0–1 years — build the core assignment
Complete the existing business workflow in the order documented above. Start with the supplied/synthetic inputs, understand the grain and field definitions, implement the stated core calculations or process, and produce the required report/dashboard or analysis. Explain each KPI and denominator, record assumptions, and validate key outputs with small hand-checkable examples. Keep to the existing project scope and the technologies already designated as core.

### 1–2 years — deliver independently and validate end to end
Implement the complete stated requirements with reusable modules/queries, documented interfaces, repeatable execution, source-to-output reconciliation, automated or repeatable tests, and explicit handling of the edge cases already identified in this brief. Demonstrate that the outputs answer the client's questions and that another developer or analyst can reproduce them from the documented setup.

### 2–3 years — strengthen the same solution for operational use
Within the existing scope, improve maintainability, data-quality controls, access/privacy handling, performance, failure visibility, reproducibility and handover. Add monitoring, recovery, auditability or optimization only where relevant to the existing workflow. Document trade-offs and limitations. This level deepens engineering quality; it does not add new product features or make optional technologies mandatory.

### Technology tier rule
- **Core:** tools explicitly identified as primary, required or mandatory in this project brief.
- **Supporting:** tools already named for testing, documentation, local execution, reporting or integration.
- **Optional stretch:** items explicitly described as optional or advanced. They are not prerequisites for completing the core assignment.
- Do not introduce a new framework, service or platform merely to make the project appear more advanced. Where the brief does not prescribe a technology, record the implementation choice as an assumption and keep it compatible with the stated requirements.
