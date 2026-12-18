# DA-MP-03 — Customer Segmentation and Purchasing Behaviour

**Career role:** Data Analyst | **Difficulty:** Intermediate | **Tools:** Python, Jupyter, Pandas, NumPy, Matplotlib/Seaborn | **Effort:** 10–12 guided hours

## 1. Company scenario
Mosaic Market is a fictional direct-to-consumer retailer. Its retention team sends the same campaign to every customer, despite large differences in purchase recency, frequency and spend. The team wants an evidence-based view of purchasing patterns to inform more relevant retention experiments.

The learner acts as a Data Analyst, cleans customer and transaction data, creates customer-level features and defines explainable RFM segments. Segmentation alone does not prove retention improvement.

## 2. Business objective
Determine how recently and frequently customers purchase, how much they spend in the observed period, which groups are new/recent/frequent/inactive/high-spend, and which groups merit further investigation or a controlled campaign experiment.

## 3. Stakeholders and discovery
Retention manager: what actions could segments inform? Marketing analyst: what outcome could a later campaign test measure? Commerce manager: which transactions count as purchases? Data owner: are transaction IDs unique and how are returns/cancellations represented? Privacy owner: which attributes are appropriate? Document reference date, transaction policy, grain, currency, history window and missing data.

## 4. Scope and exclusions
**In scope:** profiling, cleaning, joins, feature engineering, RFM calculation, transparent segment rules, visualizations and recommendations for future testing.

**Out of scope:** causal retention claims, treating rule-based RFM as ML clustering, sensitive-attribute targeting or predictive CLV claims.

## 5. Data model and metric definitions
Expected sources: customer profile (one row/customer) and transactions (one row/transaction line unless source documentation says otherwise). Validate transaction IDs, customer keys, dates, quantities, prices, discounts and statuses. Use eligible completed transactions for primary metrics; report returns/cancellations separately.

Net sales = quantity × unit price × (1 − discount rate). Choose a fixed reference date. At customer grain:
- Recency: days from last eligible purchase to reference date.
- Frequency: eligible transaction-line count in this dataset. If no basket/order ID exists, do not call this distinct order frequency.
- Monetary: eligible net sales over the observed period.

RFM thresholds are dataset-relative, not universal labels.

## 6. Skill matrix
| Skill | Priority | Outcome |
|---|---|---|
| Python/Jupyter | Core | Reproducible analysis |
| Pandas loading, inspect, merge, groupby | Core | Prepare and aggregate data |
| Missing/duplicate/invalid handling | Core | Quality-aware dataset |
| Date feature engineering | Core | Correct recency calculation |
| NumPy/vectorized calculations | Supporting | Efficient transformations |
| Visualization/distribution analysis | Core | Explain behaviour |
| RFM rule design | Core | Interpretable segments |
| Clustering (e.g. K-Means) | Stretch | Explore model-based segments with scaling/evaluation |
| Notebook storytelling | Core | Communicate findings and caveats |

Clustering is optional unless explicitly taught in the TechPhile curriculum.

## 7. Guided modules
1. Retention business context and analysis questions.
2. Notebook workflow and dataset inspection.
3. Data-quality profiling and cleaning.
4. Customer/transaction joins and unmatched-key analysis.
5. Purchase eligibility and net-sales definitions.
6. Reference date and RFM feature engineering.
7. Transparent segment rules and threshold rationale.
8. Segment profiles, distributions and visualizations.
9. Findings, recommendations and experiment proposal.
10. Sensitivity analysis and limitations.

## 8. Implementation requirements
Keep source files unchanged. Build a reproducible notebook with explanatory Markdown. Record cleaning decisions and unmatched keys. Calculate eligible net sales and customer-level RFM. Implement segment rules in a documented function/table. Produce segment counts and recency/frequency/monetary profiles. Investigate outliers and small groups. Write three findings, two possible actions, one experiment proposal and limitations. If optional clustering is explored, scale features, justify method selection and evaluate it; never label rule-based RFM as ML clustering.

## 9. Reference package structure
~~~text
DA-MP-03_Customer_Segmentation_Purchasing_Behaviour/
├── README.md
├── project.json
├── documentation/
│   ├── 00_business_case_and_overview.md
│   ├── 01_stakeholders_and_discovery.md
│   ├── 02_requirements_and_acceptance.md
│   ├── 03_data_dictionary_and_grain.md
│   ├── 04_data_quality_and_cleaning.md
│   ├── 05_rfm_metric_definitions.md
│   ├── 06_segment_rules_and_sensitivity.md
│   ├── 07_analysis_and_visualization.md
│   ├── 08_findings_and_experiment_proposal.md
│   └── 09_limitations_and_handover.md
├── data/raw/
├── data/reference/
├── source_code/notebooks/
├── source_code/src/
├── source_code/outputs/
├── tests/test_metric_logic.py
├── reports/segment_insights.md
└── mentor/
    ├── learning_path.json
    ├── module_map.json
    └── mentor_instructions.md
~~~

## 10. Acceptance criteria
Grain is documented; cleaning and unmatched keys are recorded; only eligible transactions contribute; reference date and thresholds are explicit; frequency is not mislabeled as baskets/orders; segment totals reconcile; charts support findings; no unsupported causal claims are made.

## 11. AI Mentor teaching contract
Use actual notebook fields. Explain each Pandas transformation and shape/grain before and after joins. Teach RFM with a small worked example, then interpret the real output. Ask why reference date and eligibility rules matter. Clearly label illustrative examples and never fabricate counts.

## 12. Interview and resume integrity
The learner must explain cleaning, joins, feature engineering, RFM, segment thresholds and limitations. Do not claim retention or revenue lift without a measured experiment. Describe this as a simulated independent portfolio project.
