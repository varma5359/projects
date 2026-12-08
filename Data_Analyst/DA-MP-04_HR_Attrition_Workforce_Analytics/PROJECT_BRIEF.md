# DA-MP-04 — HR Attrition and Workforce Analytics

**Level:** Intermediate | **Tools:** SQL, Excel, Power BI | **Effort:** 8–10 hours

## Scenario and objective
A fictional organisation wants to understand workforce composition and employee exits. Prepare and validate workforce data in SQL, check metrics in Excel and build a privacy-aware aggregate Power BI dashboard.

## Tasks
1. Import employee snapshot CSV into MySQL; validate row count, unique employee key, nulls and ranges.
2. Define snapshot headcount, attrition count and attrition share before querying.
3. Calculate department/job-role headcount and attrition share.
4. Create tenure bands and compare attrition share.
5. Compare overtime and satisfaction groups descriptively.
6. Export aggregate tables to Power BI.
7. Create explicit DAX measures for employee count, attrition count and attrition share.
8. Build Workforce Overview, Department & Role, and Tenure & Experience pages.
9. Exclude employee identifiers from visuals, screenshots and exports.
10. Write evidence-backed findings and recommendations for further investigation.

## Guardrails
The case is a synthetic cross-sectional snapshot, not longitudinal history. It lacks hire/termination dates and period-specific average headcount; do not label snapshot attrition share as a validated annual attrition rate. Group differences do not prove causes. Satisfaction is ordinal. Do not use this exercise to make employment decisions.

## Deliverables
SQL queries, metric definitions, Excel validation workbook, Power BI dashboard, findings report, limitations and career reflection.