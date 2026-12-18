# DA-MP-04 — HR Workforce Composition and Attrition Insights

**Career role:** Data Analyst | **Difficulty:** Intermediate | **Tools:** SQL, Excel, Power BI | **Effort:** 10–12 guided hours

## 1. Company scenario
HarborPoint Services is a fictional organisation. HR leadership has a workforce snapshot containing employee attributes and exit status, but teams report inconsistent headcount and attrition figures. Leaders want a privacy-aware dashboard to understand workforce composition and identify patterns for further investigation.

The data is synthetic. The analysis must not be used to make individual employment decisions.

## 2. Business objective
Describe workforce composition by department, role and tenure band; calculate the number and share of records marked exited in the supplied snapshot; identify aggregate patterns that warrant follow-up; and explain what additional longitudinal data is needed for a valid period attrition rate.

## 3. Stakeholders and discovery
HR director: which aggregate questions matter? HR operations: what does each row and exit flag mean? Department leaders: which comparisons are useful? Data governance: which fields must be protected? BI team: what refresh date and definitions appear on the dashboard? Confirm snapshot date, population, exit-flag meaning, missing-value policy, tenure definition and privacy rules.

## 4. Scope and exclusions
**In scope:** synthetic snapshot import, quality checks, SQL group summaries, Excel reconciliation, aggregate Power BI dashboard and cautious insight memo.

**Out of scope:** predicting individual exits, ranking employees, employment recommendations, causal inference or labelling snapshot exit share as annual attrition.

## 5. Data grain and metric definitions
Expected grain: one row per employee in a single snapshot. Confirm actual source structure.

- Snapshot headcount = count of valid unique employee records in the defined population.
- Snapshot exits = count of records with exit flag true under the supplied definition.
- Snapshot exit share = snapshot exits ÷ snapshot headcount.

This is not a validated annual attrition rate. A period rate needs period-specific exits and an appropriate average headcount denominator over the same period. The snapshot may not contain hire/termination dates or history. Satisfaction is ordinal; do not assume equal distances without justification. Exclude employee identifiers from visuals, screenshots and exports.

## 6. Skill matrix
| Skill | Priority | Outcome |
|---|---|---|
| SQL import and data profiling | Core | Validate snapshot data |
| Aggregation and CASE | Core | Build group summaries |
| Metric/denominator design | Core | Avoid misleading rates |
| Excel reconciliation | Core | Independently check totals |
| Power BI modelling and DAX | Core | Create reusable measures |
| Dashboard interaction/design | Core | Communicate aggregate patterns |
| Privacy-aware reporting | Core | Protect employee-level information |
| Power Query | Supporting | Repeat preparation |
| Statistical inference | Stretch | Explore uncertainty when justified |

## 7. Guided modules
1. People analytics context and privacy.
2. Snapshot dataset, fields and row grain.
3. Quality checks: unique key, nulls, ranges and categories.
4. SQL headcount and exit summaries.
5. Metric interpretation and denominator design.
6. Excel reconciliation.
7. Power BI model and aggregate tables.
8. DAX measures for headcount, exits and snapshot exit share.
9. Dashboard pages: overview, department/role, tenure/experience.
10. Responsible findings, limitations and additional data needs.

## 8. Implementation requirements
Import the synthetic snapshot into MySQL. Validate row count, employee-key uniqueness, nulls, categories and numeric ranges. Define the population and denominator before querying. Calculate aggregate headcount and snapshot exit share by department, role and tenure band. Export only aggregate tables to Power BI. Create explicit DAX measures, build the three dashboard pages and reconcile Power BI totals to SQL and Excel. Remove identifiers from all visuals. Write findings and list the longitudinal fields needed to calculate period attrition.

## 9. Reference package structure
~~~text
DA-MP-04_HR_Attrition_Workforce_Analytics/
├── README.md
├── project.json
├── documentation/
│   ├── 00_business_case_and_overview.md
│   ├── 01_stakeholders_and_discovery.md
│   ├── 02_requirements_and_acceptance.md
│   ├── 03_data_dictionary_and_snapshot_grain.md
│   ├── 04_privacy_and_data_quality.md
│   ├── 05_metric_definitions_and_denominators.md
│   ├── 06_sql_analysis_design.md
│   ├── 07_power_bi_model_and_dax.md
│   ├── 08_dashboard_and_reconciliation.md
│   └── 09_findings_limitations_and_handover.md
├── data/raw/
├── data/reference/
├── source_code/sql/
├── source_code/excel/
├── source_code/power_bi/
├── reports/privacy_safe_insights.md
└── mentor/
    ├── learning_path.json
    ├── module_map.json
    └── mentor_instructions.md
~~~

## 10. Acceptance criteria
Snapshot grain is confirmed; key uniqueness and quality exceptions are reported; numerator/denominator are documented; snapshot share is not called annual attrition; SQL, Excel and Power BI reconcile; visuals are aggregate-only; group differences are interpreted cautiously; no individual risk score is created.

## 11. AI Mentor teaching contract
Teach the difference between headcount, snapshot exits, snapshot exit share and period attrition. Explain denominators before percentages. Use actual SQL and DAX. Reinforce privacy rules when asked for employee-level detail. Never infer causes or generate individual employment recommendations.

## 12. Interview and resume integrity
The learner must explain snapshot grain, denominator design, SQL aggregation, DAX, dashboard modelling and privacy. State that the data is synthetic and descriptive. Do not claim to predict attrition or improve retention.
