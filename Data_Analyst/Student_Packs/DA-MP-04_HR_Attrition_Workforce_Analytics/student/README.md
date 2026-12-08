# DA-MP-04 — HR Attrition and Workforce Analytics

**Primary tools:** MySQL, Excel, Power BI  
**Goal:** Explore workforce patterns and build a privacy-aware HR decision-support report.

## Business situation
An HR team wants to understand workforce composition and the distribution of employee exits across departments, tenure bands and job levels. The analysis should help leaders ask better questions about retention without overstating what a snapshot dataset can prove.

## Included data
- `data/employees.csv`: one row per synthetic employee record.

## Required deliverables
1. Data-quality and metric-definition note.
2. SQL analysis with at least 10 business questions.
3. Excel summary or validation workbook.
4. Power BI report with overview, department and tenure views.
5. Findings, recommendations and limitations.

## Tasks
- Profile the data and check identifiers, missing fields and valid categories.
- Define headcount, active employees and exited employees.
- Compare exit distribution across department, tenure band, job level and satisfaction.
- Build a small number of meaningful visuals with filters.
- Write recommendations as questions or actions for HR leaders to investigate.

## Guardrails
- This is a cross-sectional synthetic snapshot, not a complete employee event history.
- Do not call the share of records marked as exited an annual attrition rate.
- Do not claim that a field caused an employee to leave.
- Do not publish employee-level identifiers or tiny groups that could expose individuals.
