# DA-MP-05 — Marketing Campaign Performance and A/B Experiment Analysis
## Client Assignment Documentation | Intermediate to Advanced

**Client:** BrightCart Digital (fictional)  
**Department:** Growth Marketing and Product Analytics  
**Your role:** Junior Marketing Data Analyst  
**Primary tools:** MySQL, SQL, Python, Pandas, statistics, Power BI  
**Estimated guided learning:** 14–18 hours  
**Project type:** Campaign Analytics, Funnel Analysis and Experiment Evaluation

---

# 1. Project Overview

## 1.1 What is this project?

BrightCart Digital is a fictional online retailer that runs paid search, social media, email and referral campaigns. The marketing team receives campaign spend reports, website event exports, order data and a small A/B experiment dataset.

The Growth Manager has noticed that weekly campaign reports disagree. Some reports count page views as sessions, some count order lines as orders, and campaign spend is repeated when event-level data is joined. The team also wants to know whether a landing-page change improved conversion.

You are assigned as a junior Marketing Data Analyst. You must create consistent campaign and funnel metrics, evaluate the experiment using an appropriate statistical method and explain what can and cannot be concluded.

## 1.2 Client request

> "Show us which campaigns bring traffic and completed orders, where customers leave the funnel, and how campaign spend compares with attributed revenue. We also ran a landing-page A/B test. Tell us whether the test provides convincing evidence of a conversion difference and what we should do next."

## 1.3 Decisions the analysis may support

- Which campaigns/channels should be investigated for budget efficiency?
- At which funnel stage is the largest drop-off observed?
- Which campaign metrics are descriptive versus causal?
- Does the A/B test show a meaningful and statistically supported difference?
- Is the experiment reliable enough to inform a rollout decision?
- What additional data or experiment design improvement is required?

Attributed ROAS does not prove incremental causal return. A p-value alone does not establish business importance.

---

# 2. Business Objectives

1. Understand campaign, event, session, order and experiment data sources.
2. Document the grain and join keys of each source.
3. Validate timestamps, identifiers, event types and campaign mapping.
4. Build funnel metrics with explicit numerators and denominators.
5. Calculate campaign spend, attributed revenue and descriptive ROAS without duplicating spend.
6. Inspect A/B assignment and outcome quality.
7. State experiment hypotheses and the randomization unit.
8. Calculate conversion rates, effect size and uncertainty using a suitable method.
9. Build a Power BI dashboard and a decision memo.
10. Explain limitations and recommended next steps.

---

# 3. Stakeholders and Discovery Questions

| Stakeholder | Need | Questions |
|---|---|---|
| Growth Manager | Campaign performance | What decision will the report support? |
| Performance Marketer | Spend and channel results | At what grain is spend recorded? |
| Product Manager | Landing-page experiment | What changed between variants? |
| Experiment Owner | Valid test interpretation | What is the randomization unit? |
| Finance Analyst | Revenue definition | Are refunds and cancellations removed? |
| Data Engineer | Event pipeline | Are event IDs and timestamps reliable? |

Clarify:
- Does one row represent an impression, click, event, session, order or order line?
- Is campaign spend recorded per campaign, channel, day or ad?
- How is a session identified?
- What is the funnel sequence?
- What is the attribution model and window?
- Which order statuses count as completed?
- Is revenue gross or net of discounts/refunds?
- What is the A/B randomization unit: user, session or another entity?
- Can the same user appear in both variants?
- What is the primary experiment outcome?
- Was the test run for a pre-defined period?
- Were users exposed to multiple variants?

Record assumptions and unresolved questions.

---

# 4. Scope and Exclusions

## In scope

- Source-table profiling and grain documentation.
- SQL data-quality and relationship checks.
- Funnel-stage definitions and conversion metrics.
- Campaign spend/revenue aggregation.
- Descriptive ROAS with attribution caveats.
- Python experiment analysis.
- Assignment and data-quality diagnostics.
- Confidence intervals, effect size and suitable hypothesis test.
- Power BI dashboard and decision memo.

## Out of scope

- Claiming causal incremental ROAS from observational attribution.
- Declaring a winning experiment solely because p < 0.05.
- Treating non-significance as proof that variants are identical.
- Automated budget allocation.
- Multi-touch attribution modelling unless explicitly supplied and taught.
- Production experimentation platform implementation.

---

# 5. Data Sources and Table Grain

The reference project may use the following source tables. Confirm actual available columns and document any mapping.

| Source | Expected grain | Purpose |
|---|---|---|
| campaigns | One row per campaign | Campaign name, channel, start/end dates |
| campaign_spend | Campaign × channel × date or agreed period | Marketing spend |
| exposures | One row per impression/exposure event | Reach/exposure |
| sessions | One row per session | Website visits |
| events | One row per tracked event | Funnel actions |
| orders | One row per order | Completed order and revenue |
| experiment_assignments | One row per randomized unit/assignment | Variant assignment |
| experiment_outcomes | One row per unit or outcome event | Conversion outcome |

## 5.1 Example field definitions

| Column | Meaning |
|---|---|
| campaign_id | Campaign identifier |
| channel | Paid search, social, email, referral etc. |
| event_id | Unique tracked event |
| user_id | Pseudonymous user identifier |
| session_id | Session identifier |
| event_timestamp | Time event occurred |
| event_name | Page view, product view, add to cart, checkout, purchase |
| order_id | Order identifier |
| order_status | Completed, cancelled, refunded etc. |
| revenue_amount | Revenue under documented definition |
| spend_amount | Campaign spend at its recorded grain |
| experiment_id | Experiment identifier |
| variant | Control or treatment |
| assigned_at | Assignment timestamp |
| converted_flag | Whether the primary outcome occurred |

Do not assume every table has every field. A data dictionary must describe the actual supplied schema.

---

# 6. Critical Grain and Join Rules

This project contains several different grains. Joining all tables directly can multiply rows and inflate totals.

Examples:
- One campaign has many spend records.
- One user has many sessions.
- One session has many events.
- One order may have multiple order-item lines.
- One user should normally have one assignment per experiment if user-level randomization is used.

Before combining data:
1. State the grain of each table.
2. Identify the unique key and relationship.
3. Aggregate each source to the target reporting grain.
4. Join only compatible aggregates.
5. Reconcile totals before and after joins.

**Spend rule:** campaign spend must not be repeated for every impression, event, session or order. Aggregate spend to campaign/channel/period before joining to campaign-level results.

---

# 7. Business Rules and KPI Definitions

| KPI | Definition |
|---|---|
| Impressions/exposures | Count of eligible exposure events |
| Sessions | Count of distinct valid session_id |
| Click-through rate | Eligible clicks ÷ eligible impressions, if both are supplied |
| Add-to-cart rate | Sessions/users reaching add-to-cart ÷ stated session/user denominator |
| Checkout rate | Sessions/users reaching checkout ÷ stated denominator |
| Purchase conversion rate | Distinct completed orders or converted units ÷ stated eligible denominator |
| Completed revenue | Revenue from client-approved completed order statuses, adjusted for documented refunds |
| Campaign spend | Sum of spend at its original grain |
| ROAS | Attributed revenue ÷ spend, with attribution model/window stated |
| Experiment conversion rate | Converted randomized units ÷ eligible assigned units |
| Absolute lift | Treatment conversion rate − control conversion rate |
| Relative lift | Absolute lift ÷ control conversion rate, if control rate is non-zero |

For every rate, state whether the denominator is users, sessions, exposures or orders. These are not interchangeable.

---

# 8. Required SQL Query Catalogue

Create individual SQL files:

| File | Required work |
|---|---|
| `01_source_profile_and_grain.sql` | Table sizes, key checks and grain review |
| `02_event_quality_checks.sql` | Missing IDs, invalid timestamps and event names |
| `03_campaign_spend_summary.sql` | Spend by campaign/channel/period |
| `04_funnel_stage_summary.sql` | Eligible users/sessions by funnel stage |
| `05_campaign_conversion_summary.sql` | Campaign traffic and completed orders |
| `06_campaign_revenue_roas.sql` | Attributed revenue and descriptive ROAS |
| `07_experiment_assignment_checks.sql` | Variant counts, duplicate assignments and sample ratio |
| `08_experiment_outcome_extract.sql` | Eligible assignments and conversion outcomes |
| `09_reconciliation_checks.sql` | Spend, event, order and aggregate comparisons |

Every query must include comments that explain the business question and the grain of its output.

---

# 9. Python Experiment Analysis Requirements

Create `notebooks/ab_test_analysis.ipynb` and reusable functions in `src/experiment_analysis.py`.

Required functions:

| Function | Responsibility |
|---|---|
| `load_experiment_data(path)` | Load the approved experiment extract |
| `validate_assignments(df)` | Check IDs, variants and duplicate assignment |
| `summarize_variants(df)` | Calculate eligible units and conversions |
| `calculate_conversion_rate(df)` | Calculate rate with explicit denominator |
| `calculate_absolute_lift(summary)` | Treatment minus control |
| `calculate_relative_lift(summary)` | Relative change when defined |
| `calculate_confidence_interval(summary)` | Estimate uncertainty using a suitable method |
| `run_proportion_test(summary)` | Run a justified two-proportion test |
| `check_experiment_assumptions(df)` | Report relevant assignment/data risks |

## 9.1 Experiment specification

Before interpreting results, document:
- Experiment question.
- Control and treatment definitions.
- Randomization unit.
- Primary outcome.
- Eligible population.
- Measurement window.
- Null and alternative hypotheses.
- Significance level selected before analysis.
- Exclusion rules.
- Known experiment risks.

## 9.2 Diagnostics

Check:
- Duplicate or missing assignment IDs.
- Sample ratio mismatch.
- Users appearing in multiple variants.
- Exposure occurring before assignment.
- Missing outcome events.
- Cross-variant contamination.
- Whether the outcome is binary and units are independent.
- Whether multiple outcomes/tests were explored.

Report effect size and confidence interval alongside the test result. Explain practical importance separately from statistical significance.

---

# 10. Power BI Dashboard Requirements

Create four pages:

## Page 1 — Campaign Overview
- Reporting period.
- Total spend.
- Attributed completed revenue.
- Descriptive ROAS.
- Sessions and completed orders.
- Campaign/channel comparison.

## Page 2 — Funnel Analysis
- Eligible users or sessions by stage.
- Stage conversion rates with denominators.
- Drop-off between stages.
- Date/channel filters.

## Page 3 — Channel Economics
- Spend by channel.
- Attributed revenue.
- Descriptive ROAS.
- Completed orders and average order value where available.

## Page 4 — Experiment Summary
- Experiment name and period.
- Eligible control/treatment units.
- Conversion rate by variant.
- Absolute and relative lift.
- Confidence interval and test summary.
- Assumptions and diagnostics.

Dashboard labels must clearly distinguish attributed performance from causal experiment results.

---

# 11. Required Project Folder Structure

```text
DA-MP-05_Marketing_Campaign_Experiment_Analysis/
├── README.md
├── project.json
├── requirements.txt
├── documentation/
│   ├── 00_client_brief_and_project_overview.md
│   ├── 01_stakeholders_and_discovery.md
│   ├── 02_business_requirements_brd.md
│   ├── 03_functional_requirements_frd.md
│   ├── 04_source_tables_and_event_grain.md
│   ├── 05_data_dictionary_and_join_rules.md
│   ├── 06_funnel_and_campaign_kpis.md
│   ├── 07_attribution_and_roas_limitations.md
│   ├── 08_experiment_design_and_hypotheses.md
│   ├── 09_statistical_analysis_and_diagnostics.md
│   ├── 10_dashboard_requirements.md
│   └── 11_client_report_and_handover.md
├── data/
│   ├── raw/
│   └── reference/
├── source_code/
│   ├── sql/
│   ├── notebooks/
│   │   └── ab_test_analysis.ipynb
│   ├── src/
│   │   └── experiment_analysis.py
│   └── power_bi/
├── tests/
│   └── test_experiment_metrics.py
├── reports/
│   ├── campaign_performance_report.md
│   └── experiment_decision_memo.md
└── mentor/
    ├── learning_path.json
    ├── module_map.json
    └── mentor_instructions.md
```

---

# 12. Validation and Reconciliation

1. Confirm source-table row counts and grain.
2. Check uniqueness of event, session, order and assignment identifiers.
3. Confirm campaign spend is not duplicated after joins.
4. Reconcile completed order count with the orders source.
5. Manually calculate at least two funnel rates from sample records.
6. Confirm each rate's denominator.
7. Confirm the experiment randomization unit.
8. Check sample ratio and duplicate assignments.
9. Recalculate control and treatment conversion rates manually.
10. Confirm reported lift and confidence interval match the analysis output.
11. Record all assumptions and data-quality exclusions.

---

# 13. Client Deliverables and Decision Memo

The reference package must contain:

- Campaign performance report.
- Funnel metric table.
- Channel economics table.
- Experiment analysis notebook.
- Power BI dashboard.
- Experiment decision memo.
- Data dictionary and query catalogue.

The decision memo must contain:

1. Business question.
2. Experiment design and randomization unit.
3. Eligible sample sizes.
4. Control and treatment conversion rates.
5. Absolute/relative effect.
6. Confidence interval and test result.
7. Diagnostics and assumptions.
8. Business relevance.
9. Recommendation: rollout, continue testing, redesign or inconclusive.
10. Limitations and next steps.

Never recommend rollout solely because a p-value is below a threshold.

---

# 14. AI Mentor — Module-by-Module Teaching Plan

| Module | Mentor teaching topic | Project artefact |
|---|---|---|
| 1 | Client growth problem | Client brief |
| 2 | Source tables and event grain | Data dictionary |
| 3 | Data quality and join risks | SQL quality checks |
| 4 | Funnel stages and denominator logic | Funnel queries |
| 5 | Campaign spend and revenue | Campaign SQL |
| 6 | Attribution and ROAS caveats | Economics report |
| 7 | Experiment design and randomization | Experiment specification |
| 8 | Conversion rates, lift and uncertainty | Python notebook |
| 9 | Diagnostics and interpretation | Experiment report |
| 10 | Power BI and client decision memo | Dashboard and memo |

For every module, the Mentor must explain: **What is it? Why do we need it? What does the client expect? What data is required? How do we implement it? What should the output look like? What decision can it support?**

The Mentor must teach join grain before campaign metrics, and experiment assumptions before statistical interpretation. It must never fabricate results.

---

# 15. Final Learning Outcome

The learner should be able to explain how campaign data is structured, how funnel metrics are defined, how to avoid join fan-out, how attributed ROAS differs from incremental return, and how to interpret an A/B experiment using effect size and uncertainty.

This is a simulated portfolio engagement with fictional business context and synthetic/licensed data. Do not claim real campaign savings, actual client work or proven conversion lift.


# 15. Reusable Campaign Analytics and Experiment Decision Contract

Keep descriptive campaign reporting separate from causal experiment analysis. The project must not present attributed revenue or ROAS as incremental impact.

## 15.1 Required SQL reporting objects

| Object | Grain | Responsibility |
|---|---|---|
| `vw_campaign_spend_daily` | Campaign × channel × date | Spend at source grain |
| `vw_eligible_exposures` | One row per valid exposure | Deduplicated exposure events |
| `vw_session_funnel` | One row per session | Ordered funnel-stage flags |
| `vw_completed_order_revenue` | One row per order | Eligible revenue and refund treatment |
| `vw_campaign_performance` | Campaign × channel × reporting period | Spend, attributed revenue and descriptive ROAS |
| `vw_experiment_assignment` | Experiment × randomized unit | One eligible assignment per unit |
| `vw_experiment_outcome` | Experiment × randomized unit | Primary outcome within measurement window |

## 15.2 Required Python function contracts

| Function | Responsibility |
|---|---|
| `load_experiment_data(path, config)` | Load assignment and outcome data with metadata |
| `validate_experiment_design(df, config)` | Validate unit, variants, eligibility and window |
| `check_assignment_integrity(df)` | Detect duplicates, missing units and cross-variant assignment |
| `check_sample_ratio_mismatch(counts, allocation)` | Compare observed assignment with planned allocation |
| `build_unit_level_outcomes(assignments, events, config)` | Produce one row per randomized unit |
| `summarize_experiment_groups(unit_outcomes)` | Calculate group denominators and conversions |
| `calculate_effect_sizes(summary)` | Absolute and relative lift with defined direction |
| `calculate_uncertainty(summary, method)` | Confidence interval for the selected metric |
| `run_predeclared_test(summary, config)` | Run the test selected before reading outcomes |
| `generate_experiment_decision(summary, diagnostics)` | Produce a decision-support report, not an automatic rollout |
| `reconcile_campaign_finance(spend, orders, attribution)` | Reconcile source-grain spend and attributed revenue |

## 15.3 Mandatory analytical safeguards

- Declare randomization unit, primary outcome, allocation ratio, eligibility, measurement window, exclusion rules and analysis method before outcome analysis.
- Enforce one assignment per randomized unit per experiment unless the design explicitly specifies otherwise.
- Build one outcome record per randomized unit; do not treat multiple events as independent conversions.
- Check sample-ratio mismatch, missing outcomes, exposure-before-assignment and cross-variant contamination.
- Report group denominators, conversion rates, absolute effect, relative effect and confidence interval.
- Address multiple testing and peeking where relevant; distinguish statistical significance from practical significance.
- For campaign reporting, aggregate spend at its recorded grain before joining to traffic or order aggregates.
- Label ROAS as attributed/descriptive and state the attribution window/model.

## 15.4 Decision memo acceptance

The memo must state whether evidence supports rollout, continued testing, redesign or an inconclusive result. A p-value alone is not a decision. Include assumptions, diagnostics, uncertainty, business relevance and limitations. Do not invent campaign savings or claim that an observational association proves causality.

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
