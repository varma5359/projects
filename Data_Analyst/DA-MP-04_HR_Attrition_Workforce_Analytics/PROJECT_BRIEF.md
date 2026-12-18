# DA-MP-04 — HR Workforce Composition and Attrition Insights
## Client Assignment Documentation | Intermediate

**Client:** HarborPoint Services (fictional)  
**Department:** Human Resources and People Analytics  
**Your role:** Junior People/Data Analyst  
**Primary tools:** MySQL, SQL, Excel, Power BI, Power Query and DAX  
**Estimated guided learning:** 12–16 hours  
**Project type:** Workforce Reporting and Responsible People Analytics  
**Data note:** Use synthetic employee data only. Do not use this analysis to make decisions about individual employees.

---

# 1. Project Overview

## 1.1 What is this project?

HarborPoint Services is a fictional organisation with teams across several departments. HR leadership receives workforce spreadsheets from different teams. The spreadsheets contain employee attributes and an exit indicator, but the definitions are not consistent.

The HR Director wants a clear view of workforce composition and exit patterns. You are assigned as a junior People Analyst. Your task is to validate the supplied snapshot, define the metrics correctly, summarize the information with SQL, reconcile the results in Excel and build a privacy-aware Power BI dashboard.

## 1.2 Client request

> "We need a trustworthy overview of our workforce. Show the current headcount represented in the file, how many records are marked as exited, and how the snapshot differs by department, job role and tenure group. Make the definitions clear. Do not expose employee-level details in the dashboard."

## 1.3 Important interpretation warning

A single employee snapshot with an exit flag can support a **snapshot exit share**. It does not automatically support a valid monthly or annual attrition rate.

A period attrition rate requires period-specific exits and an appropriate average headcount denominator for that same period. Do not label snapshot exit share as annual attrition.

---

# 2. Business Objectives

1. Understand the workforce data and its snapshot date.
2. Confirm that each row represents one employee record.
3. Validate employee identifiers, categories, dates and numeric ranges.
4. Calculate headcount and snapshot exit metrics using explicit denominators.
5. Compare aggregate workforce composition by department, role and tenure band.
6. Reconcile SQL results with Excel calculations.
7. Build a Power BI data model and dashboard using aggregate information only.
8. Explain patterns carefully without claiming causes or predicting individual exits.
9. Identify what additional historical data HR would need for period attrition reporting.

---

# 3. Stakeholders and Discovery Questions

| Stakeholder | Need | Questions |
|---|---|---|
| HR Director | Workforce overview | Which population is included in the snapshot? |
| HR Operations | Accurate employee records | What does the exit flag mean and when was it captured? |
| Department Leaders | Aggregate department comparison | Which department hierarchy should be shown? |
| Finance | Headcount consistency | Which employee categories are included/excluded? |
| Data Governance | Privacy and access | Which fields must never appear in published visuals? |
| BI Team | Dashboard refresh | What is the snapshot date and refresh process? |

Confirm:
- Snapshot date.
- Whether active and former employees are both included.
- Meaning and allowed values of the exit flag.
- Whether contractors/interns are included.
- Whether employee IDs are unique.
- How missing department/job-role values should be handled.
- Whether tenure is supplied or must be derived.
- Whether dates are available to calculate period-specific exits.
- Minimum group size/privacy suppression policy for small groups.

Record unresolved questions as assumptions.

---

# 4. Scope and Exclusions

## In scope

- Synthetic workforce snapshot analysis.
- SQL import and data-quality checks.
- Headcount and snapshot exit summaries.
- Department, role and tenure-band analysis.
- Excel reconciliation.
- Power BI modelling and DAX measures.
- Aggregate-only dashboard.
- Responsible findings and data-gap recommendations.

## Out of scope

- Individual employee risk scores.
- Predicting which employee may leave.
- Ranking managers or employees.
- Automated hiring, promotion or termination decisions.
- Causal claims about why employees leave.
- Annual attrition calculations without appropriate period data.
- Publishing personally identifiable employee information.

---

# 5. Dataset Design and Data Dictionary

## 5.1 Expected dataset

Expected file: `employee_workforce_snapshot.csv`

**Expected grain:** one row per employee in one defined snapshot.

| Column | Meaning | Validation |
|---|---|---|
| employee_id | Unique employee reference | Required, unique; never publish |
| department | Department name | Standardized category |
| job_role | Role/title group | Standardized category |
| location | Office/location group | Controlled category |
| hire_date | Employment start date | Valid date, not after snapshot |
| tenure_years | Tenure at snapshot, if supplied | Non-negative; reconcile if derivable |
| employment_status | Active/exited/etc. | Allowed values documented |
| exit_flag | Whether the record is marked exited | Boolean or mapped category |
| age_band | Age group, if supplied | Use only if approved and necessary |
| satisfaction_score | Supplied ordinal measure, if present | Valid range and meaning documented |

The exact fields depend on the approved synthetic dataset. Do not create fields or infer values that are not present.

## 5.2 Data dictionary

Document field meaning, type, example, allowed values, missing-value handling, privacy classification and whether the field is used in a visual or calculation.

Employee_ID must remain in the restricted source layer only. Use aggregated data for dashboard pages and exports.

---

# 6. Business Rules and KPI Definitions

| Metric | Definition |
|---|---|
| Snapshot headcount | Count of valid unique employee records in the defined snapshot population |
| Snapshot exits | Count of records marked exited under the supplied exit-flag definition |
| Snapshot exit share | Snapshot exits ÷ snapshot headcount |
| Active snapshot records | Count of records marked active under the supplied status definition |
| Average tenure | Average tenure among the explicitly stated population |
| Department headcount | Unique employee count by department |
| Department snapshot exit share | Exited records in department ÷ all included records in department |

### Rules

1. State the snapshot date and population.
2. State the numerator and denominator for every percentage.
3. Do not call snapshot exit share annual attrition.
4. Do not compare groups with very small counts without privacy and reliability caveats.
5. Treat satisfaction as an ordinal score unless the data definition justifies a stronger interpretation.
6. Do not infer that department, manager, age or satisfaction caused an exit.
7. Do not publish employee IDs or employee-level rows.

---

# 7. Data Quality Requirements

Check:

- Duplicate or missing employee IDs.
- Missing department or job-role values.
- Unrecognized employment status and exit-flag values.
- Hire dates after snapshot date.
- Negative tenure.
- Implausible numeric values.
- Conflicts between exit_flag and employment_status.
- Missing snapshot date or inconsistent snapshot dates.
- Small groups that may reveal individuals.

Maintain a data-quality log with issue, row count, handling decision and business impact. Keep raw data unchanged.

---

# 8. Required SQL Analysis

Create the following query files:

| SQL file | Purpose |
|---|---|
| `01_workforce_profile.sql` | Row counts, columns and snapshot profile |
| `02_employee_key_quality.sql` | Missing and duplicate employee IDs |
| `03_status_reconciliation.sql` | Employment status versus exit flag |
| `04_snapshot_headcount.sql` | Defined population headcount |
| `05_snapshot_exit_summary.sql` | Exited records and snapshot exit share |
| `06_department_summary.sql` | Headcount and snapshot exit share by department |
| `07_role_summary.sql` | Aggregate role comparison |
| `08_tenure_band_analysis.sql` | Aggregate tenure distribution |
| `09_data_quality_exceptions.sql` | Invalid and conflicting records |
| `10_dashboard_aggregate_tables.sql` | Privacy-safe summary tables for Power BI |

Use COUNT(DISTINCT employee_id) where appropriate. Do not use row count as headcount until uniqueness has been established.

---

# 9. Excel Reconciliation Requirements

Create an Excel workbook with:

- `Read_Me`
- `Raw_Data` (restricted synthetic source)
- `Data_Dictionary`
- `Data_Quality_Log`
- `SQL_Results`
- `Reconciliation`
- `Metric_Definitions`

Recalculate headcount, exits and snapshot exit share independently. Compare Excel results with SQL. Document any difference and its cause. Do not distribute the raw employee-level sheet as a public dashboard artefact.

---

# 10. Power BI Dashboard Requirements

Create aggregate-only pages.

## Page 1 — Workforce Overview
- Snapshot date.
- Snapshot headcount.
- Snapshot exits.
- Snapshot exit share.
- Workforce distribution by department.

## Page 2 — Department and Role Composition
- Headcount by department.
- Role distribution.
- Aggregate snapshot exit share by department/role, subject to minimum group-size rules.

## Page 3 — Tenure and Workforce Profile
- Tenure-band distribution.
- Aggregate tenure comparison.
- Optional approved demographic group summaries only when privacy rules permit.

All visuals must:
- Display the snapshot date.
- Use clear metric definitions.
- Suppress or combine small groups according to the agreed privacy rule.
- Avoid employee names, IDs and row-level drill-through.
- Avoid red/green labels that imply individual performance judgements.

---

# 11. Required Project Folder Structure

```text
DA-MP-04_HR_Attrition_Workforce_Analytics/
├── README.md
├── project.json
├── documentation/
│   ├── 00_client_brief_and_project_overview.md
│   ├── 01_stakeholders_and_discovery.md
│   ├── 02_business_requirements_brd.md
│   ├── 03_functional_requirements_frd.md
│   ├── 04_data_dictionary_and_snapshot_grain.md
│   ├── 05_privacy_and_data_quality_rules.md
│   ├── 06_kpi_definitions_and_denominators.md
│   ├── 07_sql_analysis_requirements.md
│   ├── 08_power_bi_model_and_dashboard.md
│   ├── 09_validation_and_reconciliation.md
│   └── 10_findings_limitations_and_handover.md
├── data/
│   ├── raw/
│   └── reference/
├── source_code/
│   ├── sql/
│   ├── excel/
│   └── power_bi/
├── reports/
│   └── privacy_safe_people_analytics_report.md
└── mentor/
    ├── learning_path.json
    ├── module_map.json
    └── mentor_instructions.md
```

Power BI files may be binary. The reference package must also include a text explanation of the model, measures, page design and validation so the Mentor can teach the implementation.

---

# 12. Validation and Reconciliation

1. Confirm snapshot date and included population.
2. Confirm employee ID uniqueness before counting headcount.
3. Reconcile raw row count, valid unique IDs and excluded records.
4. Compare exit_flag with employment_status.
5. Manually recalculate headcount and snapshot exit share.
6. Reconcile SQL aggregates with Excel.
7. Reconcile Power BI measures with SQL aggregate tables.
8. Verify no employee identifiers appear in report pages or exported summaries.
9. Confirm small-group suppression.
10. Record why a period attrition rate cannot be calculated if history is unavailable.

---

# 13. Client Report Requirements

Create `reports/privacy_safe_people_analytics_report.md` with:

1. Executive summary.
2. Snapshot date and population definition.
3. Data source, grain and data dictionary.
4. Data-quality findings.
5. Headcount and snapshot exit definitions.
6. Department, role and tenure summaries.
7. Dashboard explanation.
8. Reconciliation evidence.
9. Cautious observations and follow-up questions.
10. Limitations and additional data required for period attrition.

For each finding, state the observed pattern, supporting aggregate, possible business relevance and what HR should investigate. Do not claim causation.

---

# 14. AI Mentor — Module-by-Module Teaching Plan

| Module | Mentor teaching topic | Project artefact |
|---|---|---|
| 1 | HR business context and responsible analytics | Client brief |
| 2 | Snapshot grain and data dictionary | Data dictionary |
| 3 | Privacy and data-quality checks | Quality log |
| 4 | SQL filtering and aggregation | SQL files |
| 5 | Headcount, exits and denominator logic | KPI queries |
| 6 | Department/role/tenure analysis | Aggregate tables |
| 7 | Excel reconciliation | Reconciliation workbook |
| 8 | Power BI model and DAX measures | Power BI model |
| 9 | Dashboard design and privacy | Dashboard pages |
| 10 | Findings, limitations and client handover | Final report |

For each module, explain: **What is it? Why do we need it? What does the client expect? What data is needed? How do we implement it? What should the output look like? What decision can it support?**

The Mentor must reinforce the difference between snapshot exit share and period attrition. It must not expose employee-level information or create individual risk scores.

---

# 15. Final Learning Outcome

The learner should be able to explain how to prepare a workforce snapshot, validate employee records, define headcount and exit metrics, use SQL to create aggregate tables, reconcile results in Excel, build a Power BI dashboard and communicate findings responsibly.

This is a simulated project using synthetic employee data. It is not an actual HR engagement, a validated attrition study or a tool for making employment decisions.


# 15. Workforce Analytics Implementation Contract and Responsible Reporting

This project is a workforce reporting assignment, not an employee-level prediction or automated HR decision system. Use synthetic or properly licensed data and report only at a level that protects privacy.

## 15.1 Required SQL analysis layer

Create reusable views or query modules with explicit snapshot and period semantics:

| Object | Grain | Purpose |
|---|---|---|
| `vw_employee_snapshot` | One row per employee at snapshot date | Current workforce composition |
| `vw_active_headcount_by_period` | Department × period | Opening/closing active headcount |
| `vw_exits_by_period` | Department × period | Exit counts by effective exit date |
| `vw_attrition_by_department` | Department × reporting period | Period exits and stated denominator |
| `vw_workforce_demographics` | Approved reporting group × snapshot | Aggregate workforce mix |
| `vw_tenure_bands` | Approved tenure band × department | Tenure distribution |
| `vw_data_quality_exceptions` | Exception type | Invalid dates, duplicate IDs and missing fields |

Required SQL files:
- `01_snapshot_and_grain_profile.sql`
- `02_employee_key_and_status_checks.sql`
- `03_headcount_snapshot.sql`
- `04_exits_by_effective_date.sql`
- `05_attrition_rate_by_period.sql`
- `06_department_and_tenure_analysis.sql`
- `07_data_quality_and_reconciliation.sql`

## 15.2 Metric definitions

- Snapshot headcount = distinct employees whose employment status is active on the snapshot date.
- Period exits = distinct employees whose effective exit date falls within the reporting period and meet the agreed exit definition.
- Period attrition rate must state its denominator. Prefer period exits divided by average headcount when opening and closing headcount are available; otherwise disclose the approved proxy.
- Snapshot exit share = exited employees in a static dataset divided by all records in that dataset. It is not a period attrition rate.
- Tenure must be calculated using a defined reference date and documented handling for active versus exited employees.

## 15.3 Power BI measures and report pages

Create measures with documented names and definitions, such as `Active Headcount`, `Period Exits`, `Average Headcount`, `Period Attrition Rate`, `Snapshot Exit Share` and `Average Tenure`. Measures must respect the selected date and approved dimension filters.

Recommended pages:
1. Workforce Snapshot.
2. Hiring and Exit Movement.
3. Department and Tenure Analysis.
4. Data Quality and Metric Definitions.

## 15.4 Privacy, fairness and validation

- Suppress or combine small groups using a documented minimum reporting threshold approved for the exercise.
- Do not expose employee names, contact details or row-level sensitive attributes in dashboard exports.
- Avoid causal statements about why employees leave unless supported by an appropriate study.
- Do not rank managers or protected groups based on small samples.
- Validate headcount against distinct employee IDs and reconcile exits to effective dates.
- Test date slicers, department filters, blank dates and duplicate employee records.
- Document missing context, selection bias and limitations of the supplied snapshot.

Deliver a data dictionary, SQL query pack, KPI glossary, Power BI report specification, data-quality log and evidence-based workforce insights memo.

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
