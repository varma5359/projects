# DA-MP-01 — Retail Sales Performance Analysis

**Primary tool:** Microsoft Excel  
**Level:** Fresher / beginner  
**Goal:** Turn retail transaction-line data into a reliable sales and profitability report.

## Business situation
A multi-region retailer wants to understand sales, units, discounts and gross profit across products, stores and regions. The management team needs a workbook that makes the performance differences visible and supports practical decisions.

## Start here
Use the existing Retail Sales Performance Analysis student dataset and project workspace already used by TechPhile.ai. Do not create a second competing copy of that dataset. If you are working from this standalone repository, obtain the current student dataset from the TechPhile project workspace before starting.

## Required deliverables
1. A documented raw-to-cleaning process.
2. An Excel workbook with a clean analysis table and transparent formulas.
3. KPI summary: net sales, units sold, order count, gross profit, gross margin and average order value.
4. Product, region and time-based analysis.
5. A management dashboard with clear labels, filters and readable charts.
6. A one-page findings and recommendations report.

## Tasks
- Inspect the data grain. A row represents a sales line, not necessarily a complete order.
- Check blanks, invalid quantities, duplicate line IDs, date values and numeric types.
- Preserve the raw source and explain every cleaning rule.
- Create calculated columns for net sales, cost of goods sold and gross profit.
- Use PivotTables or equivalent summaries to compare product, category, region and month.
- Build a dashboard with a small number of decision-useful visuals.
- Validate totals against the cleaned detail table.

## Guardrails
- Do not deduplicate using Order_ID: an order may contain multiple product lines.
- Do not treat a repeated order ID as a duplicate sale line.
- Do not hide data-quality exclusions; record them in a cleaning log.
- Use weighted gross margin (total profit divided by total net sales), not an average of row-level margin percentages.

## Starter workbook
Run `python starter/build_workbook.py --input path/to/sales_data.csv --output retail_analysis_template.xlsx` after obtaining the CSV from TechPhile. The script creates a workbook with an imported-data sheet, a cleaning-log sheet and an analysis checklist; it does not solve the analysis.
