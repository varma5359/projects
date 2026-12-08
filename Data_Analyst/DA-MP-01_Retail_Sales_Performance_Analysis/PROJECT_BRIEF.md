# DA-MP-01 — Retail Sales Performance Analysis

**Level:** Beginner | **Tool:** Excel | **Effort:** 6–8 hours

## Scenario
A fictional multi-region retailer needs reliable sales, gross-profit, product and regional analysis. The existing TechPhile project dataset includes deliberate data-quality issues.

## Objective
Build an auditable Excel workbook that preserves raw data, documents cleaning decisions, calculates KPIs, compares regions/products and communicates recommendations.

## Tasks
1. Import CSV; preserve raw sheet unchanged.
2. Identify row grain. Sale_ID identifies a sale line; Order_ID may repeat because an order can contain multiple lines. Never deduplicate by Order_ID.
3. Profile missing values, duplicate Sale_IDs, invalid dates, quantities, prices, discounts and costs.
4. Create a separate clean table and quality log; explain each exclusion/correction.
5. Calculate Net Sales, COGS and Gross Profit at line level.
6. Calculate Net Sales, Gross Profit, overall Gross Margin, units, distinct valid orders and AOV.
7. Build regional/product PivotTables and a one-page dashboard.
8. Manually validate at least two rows and reconcile totals.
9. Write three evidence-backed findings, two recommendations, one limitation and one follow-up question.

## KPI definitions
- Net Sales = Units × Unit Price × (1 − Discount)
- COGS = Units × Unit Cost
- Gross Profit = Net Sales − COGS
- Overall Gross Margin = Total Gross Profit ÷ Total Net Sales
- AOV = Total Net Sales ÷ distinct valid orders

## Deliverables
Completed XLSX (raw + clean sheets), quality log, KPI/PivotTable analysis, dashboard, findings report and career reflection. Use only verified metrics from your workbook. Synthetic data is not real-company impact.

**Integration:** Use the existing TechPhile Project 01 student pack, CSV and Trainer Pack as authoritative. Do not replace the existing dataset.