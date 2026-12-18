# DA-MP-01 — Retail Sales Performance and Profitability Intelligence
## Client Assignment Documentation | Beginner to Intermediate

**Client:** Northstar Retail Group (fictional)  
**Department:** Commercial Finance and Retail Operations  
**Your role:** Junior Data Analyst  
**Primary tools:** Microsoft Excel, Excel Tables, formulas, PivotTables, PivotCharts, Power Query  
**Estimated guided learning:** 8–12 hours  
**Project type:** Business Analytics and Reporting  
**Data note:** This is a simulated portfolio engagement. Use the canonical TechPhile Project 01 dataset/reference workbook where applicable. Do not replace it with an incompatible dataset.

---

# 1. Project Overview

## 1.1 What is this project?

Northstar Retail Group operates physical stores and an online sales channel. The company sells products across several categories and regions. Every week, store operations and the e-commerce team export transaction reports. The commercial director receives several spreadsheets, but the figures do not always agree.

You have been assigned as a junior Data Analyst. Your responsibility is to understand the sales data, prepare a reliable analysis workbook, calculate agreed business KPIs, build a management dashboard and explain what the numbers mean.

This is not simply an exercise in creating charts. The client expects a workbook that helps managers answer business questions and decide what they should investigate next.

## 1.2 Why does the client need this project?

The company currently faces these problems:

1. Regional managers report sales using different date ranges.
2. Some reports use order count while others count individual product lines.
3. Discounts and returns are not treated consistently.
4. Management can see revenue but cannot easily compare revenue with product cost and gross profit.
5. Large sales numbers sometimes hide low-margin products.
6. Weekly reporting takes too long because analysts repeat manual formatting and calculations.

The company wants one consistent reporting process.

## 1.3 Client request

The Commercial Director has asked:

> "Give us one reliable weekly sales report. We need to know how much we sold, how much profit we generated, which regions and product categories are performing, and where discounts or returns may be affecting profitability. Please make the report easy for a regional manager to understand without asking an analyst to explain every chart."

## 1.4 What should the business be able to decide?

After reviewing the workbook, a manager should be able to answer:

- Which regions and channels contribute the most net sales?
- Which product categories generate the most gross profit?
- Are high-revenue products also profitable?
- Which products have high discounts or return activity?
- How are sales and profit changing month by month?
- Which areas should management investigate in the next review?

The analysis must show evidence. Do not invent a reason for a trend simply because a chart shows a difference.

---

# 2. Business Objectives

The project has the following objectives:

1. Establish a consistent definition of sales, orders, discounts, returns, cost and gross profit.
2. Preserve the original transaction data and create a separate analysis-ready table.
3. Identify missing, duplicate, invalid and inconsistent records.
4. Calculate sales and profitability KPIs using documented formulas.
5. Compare performance by date, region, channel, category and product.
6. Build an interactive Excel dashboard using PivotTables, PivotCharts and slicers where supported.
7. Reconcile dashboard totals with the cleaned transaction table.
8. Prepare a short management summary with evidence-backed findings and practical recommendations.

---

# 3. Client Stakeholders and Discovery Questions

Before starting the analysis, understand who will use it and what they mean by each metric.

| Stakeholder | What they need | Questions to clarify |
|---|---|---|
| Commercial Director | Overall sales and profit performance | Which KPIs are reviewed weekly? |
| Finance Analyst | Trusted financial calculations | Are prices tax-inclusive? How are returns and discounts recorded? |
| Regional Manager | Regional/store comparison | Which region and store hierarchy should be used? |
| Merchandising Manager | Product and category performance | Are product categories standardized? |
| E-commerce Manager | Online channel performance | How are cancelled and returned online orders represented? |
| Data Owner | Source-data explanation | What does one row represent? Which ID is unique? |

## 3.1 Questions that must be resolved

Document the answer or record an explicit assumption for each question:

- Is one row a complete order or one product line within an order?
- Can an order contain multiple products?
- Is the sale ID unique for every line?
- Does the discount field contain a percentage or a currency amount?
- Is unit cost available for the same period as the sale?
- Are cancelled orders included in the source?
- Are returned items represented as negative quantities, separate rows or a status?
- Which currency is used?
- What is the reporting period and business timezone?

**Important:** Do not calculate average order value by dividing sales by the number of transaction lines. Use distinct eligible Order_ID values.

---

# 4. Project Scope

## 4.1 Included in this assignment

- Understand the business problem and metric definitions.
- Inspect the supplied workbook/CSV and document its structure.
- Preserve the original raw data.
- Profile and clean a separate working table.
- Record data-quality issues and cleaning decisions.
- Calculate sales, order, discount, return and profitability KPIs.
- Analyse performance across business dimensions.
- Build PivotTables, PivotCharts and a dashboard.
- Reconcile calculations and write a management summary.
- Explain limitations and next steps.

## 4.2 Not included

- Sales forecasting or machine-learning models.
- Automated pricing recommendations.
- Live connection to the retailer's ERP or point-of-sale system.
- Automated inventory replenishment.
- Claims that a discount caused a change in sales without an experiment.
- Financial accounting or tax certification.

---

# 5. Data Requirements and Dataset Design

## 5.1 Expected source

Use the canonical TechPhile Project 01 dataset/reference workbook. If a separate CSV is supplied for this assignment, treat it as the source extract and do not edit it directly.

**Expected grain:** one row per sale line. An order may contain multiple lines.

## 5.2 Expected fields

| Column | Meaning | Expected type | Example / rule |
|---|---|---|---|
| Sale_ID | Unique transaction-line identifier | Text | Must be unique |
| Order_ID | Customer order identifier | Text | May repeat across product lines |
| Order_Date | Date the order was placed | Date | Must be a valid date |
| Customer_ID | Customer reference | Text | May repeat |
| Region | Sales region | Text | Standardized category |
| Store_ID | Store reference | Text | May be blank for online orders |
| Channel | Store or online channel | Text | Standardized category |
| Product_ID | Product identifier | Text | Must map to product |
| Product_Name | Display name | Text | Trim extra spaces |
| Category | Product category | Text | Standardized category |
| Quantity | Number of units sold | Whole number | Positive for eligible sales |
| Unit_Price | Selling price per unit | Decimal | Non-negative |
| Unit_Cost | Cost per unit | Decimal | Non-negative |
| Discount_Rate | Discount percentage | Decimal | Confirm whether 0.10 means 10% |
| Order_Status | Order/return status | Text | Apply documented eligibility rules |

If the actual canonical source uses different column names, create a documented mapping. Do not silently rename fields without recording the mapping.

## 5.3 Data dictionary

Create `documentation/data_dictionary.md` or an equivalent workbook sheet. For every actual field, document its business meaning, data type, example, allowed values, null policy and whether it is used in a KPI.

## 5.4 Data-quality problems to investigate

Check for:

- Duplicate Sale_ID values.
- Missing Order_ID, Order_Date, Product_ID or Region.
- Invalid dates or dates outside the agreed reporting period.
- Negative or zero quantities.
- Negative prices or costs.
- Discount values outside the accepted range.
- Inconsistent channel, region, category or status spelling.
- Product IDs that do not match the product reference.
- Returned/cancelled transactions included in sales totals incorrectly.

Do not delete a row just because it looks unusual. First determine whether it is an error, a valid return, a correction or a legitimate business exception.

---

# 6. Business Rules and KPI Definitions

All KPIs must use the same definitions in formulas, PivotTables and dashboard labels.

| KPI | Definition |
|---|---|
| Gross sales before discount | Quantity × Unit_Price |
| Discount amount | Gross sales before discount × Discount_Rate |
| Net sales | Gross sales before discount − Discount amount |
| Cost of goods sold (COGS) | Quantity × Unit_Cost |
| Gross profit | Net sales − COGS |
| Gross margin % | Total gross profit ÷ Total net sales |
| Total units sold | Sum of eligible Quantity |
| Total orders | Distinct count of eligible Order_ID |
| Average order value (AOV) | Eligible net sales ÷ distinct eligible orders |
| Return rate | Returned eligible units or orders ÷ the matching sales denominator; state which |
| Discount rate | Total discount amount ÷ gross sales before discount |

### Rules

1. Calculate overall gross margin from total profit divided by total net sales. Do not average row-level margin percentages.
2. Distinguish an order from a sale line.
3. State whether cancelled orders are excluded.
4. State how returned items affect net sales, units and profit.
5. If historical unit cost is unavailable, disclose that current cost is being used as a proxy.
6. If the return policy cannot be determined from the data, show returns separately and record the limitation.
7. Do not call gross profit "net profit"; operating expenses may not be included.

---

# 7. Required Excel Workbook Structure

Use clear sheet names so another analyst can understand the workbook.

| Sheet | Purpose |
|---|---|
| `Read_Me` | Workbook purpose, refresh steps and metric notes |
| `Raw_Data` | Unmodified source data or a source connection |
| `Data_Dictionary` | Field definitions and source mapping |
| `Data_Quality_Log` | Issue, affected field, decision and row count |
| `Clean_Data` | Analysis-ready transaction table |
| `KPI_Calculations` | Formula-driven business metrics |
| `Pivot_Analysis` | PivotTables for business dimensions |
| `Dashboard` | Management-facing summary |
| `Management_Summary` | Findings, recommendations and limitations |

Do not put all calculations directly into dashboard cells. Keep the source, preparation, analysis and presentation layers understandable.

---

# 8. Required Analysis and Business Questions

## 8.1 Overall performance

Calculate total gross sales, discount amount, net sales, COGS, gross profit, gross margin, units sold, distinct orders and AOV.

**Business question:** Is the business generating sales and gross profit, and are the two moving in the same direction?

## 8.2 Monthly trend

Group eligible sales by month. Show net sales, gross profit, gross margin and order count.

**Business question:** Which months show meaningful changes that management should investigate?

## 8.3 Regional performance

Compare net sales, gross profit, margin and orders by region.

**Business question:** Which regions contribute the most sales and which contribute the most profit? Are those the same regions?

## 8.4 Channel performance

Compare store and online channels using consistent metrics.

**Business question:** Does one channel have a different sales mix, average order value or margin profile?

## 8.5 Product and category performance

Rank products and categories by net sales and gross profit. Identify high-sales/low-margin items and products with high discount or return activity.

**Business question:** Which products should merchandising review? Do not automatically recommend discontinuation from one metric alone.

## 8.6 Discount and return analysis

Compare discount levels and return indicators by category, product and channel where data supports it.

**Business question:** Where should Finance or Merchandising investigate discount and return policies?

---

# 9. Dashboard Requirements

Create one management-facing dashboard with:

- Reporting period and last-refresh note.
- KPI cards: Net Sales, Gross Profit, Gross Margin, Orders, AOV and Units Sold.
- Monthly net sales and gross-profit trend.
- Regional performance comparison.
- Channel comparison.
- Category/product profitability view.
- Discount and return indicators.
- Slicers or filters for month, region, channel and category where supported.

Every chart must have a meaningful title, labelled units, readable categories and a clear business purpose. Avoid 3D charts and decorative visuals that do not answer a question.

---

# 10. Validation and Reconciliation

The reference workbook must demonstrate that the calculations are trustworthy.

1. Recalculate at least two transaction lines manually.
2. Confirm Sale_ID uniqueness or document exceptions.
3. Reconcile raw row count to cleaned row count and explain exclusions.
4. Reconcile total net sales in the KPI sheet with the cleaned table.
5. Reconcile PivotTable totals with the KPI sheet.
6. Confirm the distinct order count is not a line count.
7. Confirm returned and cancelled records follow the documented policy.
8. Refresh the workbook and verify that formulas and PivotTables update.
9. Check that dashboard filters affect all intended visuals.
10. Record unresolved issues in the limitations section.

---

# 11. Required Management Report

Create `reports/management_summary.md` or the equivalent workbook section with:

1. Executive summary.
2. Business problem and decisions requested.
3. Data period, row grain and data sources.
4. Data-quality issues and cleaning decisions.
5. KPI definitions and final values.
6. Three to five evidence-backed findings.
7. Two or more practical recommendations.
8. Limitations and assumptions.
9. Follow-up questions for the client.

Use this explanation pattern for every finding:

**What happened? → What evidence supports it? → Why does it matter? → What should the business investigate or do next?**

Do not invent percentages, savings or business impact. Use values calculated from the supplied data.

---

# 12. Reference Project Folder Structure

```text
DA-MP-01_Retail_Sales_Performance_Analysis/
├── README.md
├── project.json
├── documentation/
│   ├── 00_client_brief_and_project_overview.md
│   ├── 01_stakeholders_and_discovery.md
│   ├── 02_business_requirements_brd.md
│   ├── 03_functional_requirements_frd.md
│   ├── 04_data_dictionary_and_source_mapping.md
│   ├── 05_data_quality_and_business_rules.md
│   ├── 06_kpi_definitions.md
│   ├── 07_analysis_and_dashboard_requirements.md
│   ├── 08_validation_and_reconciliation.md
│   ├── 09_management_report_and_handover.md
│   └── 10_glossary_and_faq.md
├── data/
│   ├── raw/
│   └── reference/
├── source_code/
│   └── workbook/
├── reports/
│   └── management_summary.md
└── mentor/
    ├── learning_path.json
    ├── module_map.json
    └── mentor_instructions.md
```

The reference implementation should contain the actual workbook and supporting files. Do not add empty folders merely to match this diagram.

---

# 13. AI Mentor — Module-by-Module Teaching Plan

| Module | Mentor must teach | Project artefact to open |
|---|---|---|
| 1. Client context | Retail business, stakeholders and decisions | Client brief |
| 2. Data understanding | Row grain, columns and identifiers | Raw_Data and Data_Dictionary |
| 3. Data quality | Missing values, duplicates and invalid values | Data_Quality_Log |
| 4. Cleaning | Safe preparation and raw-data preservation | Clean_Data |
| 5. KPI logic | Sales, discounts, COGS, profit and margin | KPI_Calculations |
| 6. Business analysis | Monthly, regional, channel and product analysis | Pivot_Analysis |
| 7. Dashboard | Visual selection, filters and layout | Dashboard |
| 8. Validation | Manual checks and reconciliation | KPI and Pivot sheets |
| 9. Client handover | Findings, recommendations and limitations | Management_Summary |

For every module, the Mentor must explain: **What is it? Why do we need it? What does the client expect? What data is required? How do we perform it? What should the output look like? What business decision can it support?**

The Mentor must use the actual workbook and documentation. It must not invent workbook results or claim that a student has completed work that has not been inspected.

---

# 14. What the Learner Should Understand at the End

The learner should be able to explain how a retail reporting request becomes a structured analysis, how source transactions are cleaned, why order grain matters, how sales and profitability metrics are calculated, how PivotTables and dashboards support decisions, and how findings are communicated to a manager.

**Expected project explanation:**  
"I analysed a simulated retailer's transaction data. I confirmed the transaction grain and KPI definitions with the business context, preserved the source data, documented quality issues, prepared a clean analysis table, calculated sales and profitability metrics, compared performance across regions/channels/products, built an Excel dashboard, reconciled the results and prepared evidence-based recommendations."

This is a simulated independent portfolio project. Do not describe Northstar Retail as an actual employer or client, and do not claim real commercial impact.


# 15. Implementation Contract and Reusable Power Query Design

The workbook must be refreshable and auditable. Implement the preparation layer with named Power Query queries/functions rather than repeating transformations manually in separate sheets.

## 15.1 Required Power Query functions

| Function / query | Input | Output and responsibility |
|---|---|---|
| `fxNormalizeText(value)` | Any scalar text value | Trimmed, normalized text; preserve nulls and original raw columns |
| `fxParseBusinessDate(value, culture)` | Source date value and explicit culture | Valid date or a logged parse failure; never silently coerce ambiguous dates |
| `fxValidateSaleLine(record)` | One source sale-line record | Record-level validation flags and issue codes |
| `fxMapOrderEligibility(status, return_flag)` | Status and return indicator | Explicit eligible-sale / cancelled / returned / pending classification |
| `fxCalculateSaleLineMetrics(record)` | Validated sale-line record | Gross sales, discount amount, net sales, COGS and gross profit |
| `fxBuildDataQualityLog(table)` | Staged source table | Issue code, field, affected row count and sample identifiers |
| `fxReconcileSales(raw, clean)` | Raw and prepared tables | Row-count, quantity and monetary reconciliation summary |

Use Power Query function parameters and mapping tables for status/category/channel normalization. Do not hard-code a single store list or reporting period into transformation steps.

## 15.2 Required query layers

1. `qRawSales`: source connection; no destructive edits.
2. `qStagedSales`: column mapping, data types and normalized values.
3. `qValidSales`: records passing mandatory checks.
4. `qRejectedSales`: rejected records with reason codes and source identifiers.
5. `qSalesMetrics`: validated line-level financial calculations.
6. `qDataQualitySummary`: issue counts and reconciliation measures.
7. `qKPIByMonth`, `qKPIByRegion`, `qKPIByChannel`, `qKPIByProduct`: grouped analysis outputs.

## 15.3 Calculation contract

- Calculate line net sales as quantity × unit price less the line discount amount. If the source stores discount as a rate, convert it using a documented rate convention; if it stores a currency amount, do not multiply it by price again.
- Apply returns using the source's actual return representation. If return rows are separate, link them to the original sale line and report gross sales, returns and net sales separately.
- Never treat a cancelled order as a completed sale.
- Calculate order count using distinct eligible Order_ID, not row count.
- Calculate AOV from net sales divided by distinct eligible orders.
- Use total gross profit / total net sales for overall margin.

## 15.4 Expected outputs and acceptance checks

- A refreshable workbook with raw, staged, clean, rejected, KPI, pivot and dashboard layers.
- A data-quality log with issue codes and row counts.
- A KPI definition sheet with formula, grain, inclusion rules and owner.
- A reconciliation table proving source-to-clean row counts and net-sales totals.
- A refresh test using a newly appended source row; the prepared table, PivotTables and dashboard must update without editing formulas manually.

The project is incomplete if the dashboard is attractive but the transformations cannot be refreshed, traced or reconciled.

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
