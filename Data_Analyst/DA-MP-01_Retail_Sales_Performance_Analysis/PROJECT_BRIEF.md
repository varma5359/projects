# DA-MP-01 — Retail Sales Performance and Profitability Intelligence

**Career role:** Data Analyst | **Difficulty:** Beginner | **Tools:** Excel, Power Query, PivotTables | **Effort:** 8–10 guided hours

## 1. Company scenario
Northstar Retail is a fictional omnichannel retailer with stores and an online shop across several regions. Regional teams send weekly spreadsheets, but date formats, product attributes and discount treatment are inconsistent. Finance and commercial leaders cannot agree on net sales, gross profit or average order value. They need a reproducible weekly report before making pricing, product-mix and regional decisions.

The learner acts as a junior Data Analyst and creates an auditable Excel reporting solution. The scenario and data are simulated; they do not represent a real client.

## 2. Business objective
Create a workbook that converts transaction-level sales data into trusted KPIs, regional/product analysis and a concise management dashboard. Answer which regions, channels and categories contribute sales and profit; whether high-revenue products are also profitable; and where discounts, returns or data-quality issues require investigation.

## 3. Stakeholders and discovery
- Commercial director: which KPIs and reporting period support weekly trading decisions?
- Regional managers: which region/store/channel comparisons are meaningful?
- Finance analyst: how are net sales, cost, discounts and returns defined?
- Merchandising manager: which products/categories need review?
- Data owner: what does each row represent and how should corrections be recorded?

Clarify currency, timezone, return/cancellation policy, discount meaning, cost basis and reporting period. Record unanswered questions as assumptions.

## 4. Scope and exclusions
**In scope:** preserve raw data, profile quality, clean a separate table, define KPIs, analyse time/region/channel/category/product, build PivotTables and dashboard, reconcile totals and communicate findings.

**Out of scope:** forecasting, causal claims, automated pricing, inventory optimization and live system integration.

## 5. Data grain and KPI definitions
**Grain:** one row per sale line. Sale_ID identifies a line; Order_ID may repeat because an order can contain multiple lines. Never deduplicate by Order_ID.

Expected fields include sale ID, order ID, date, region, channel/store, product/category, units, unit price, unit cost, discount and status. Document actual supplied fields.

- Gross sales before discount = Units × Unit Price
- Net sales = Units × Unit Price × (1 − Discount Rate)
- COGS = Units × Unit Cost
- Gross profit = Net Sales − COGS
- Overall gross margin = Total Gross Profit ÷ Total Net Sales
- AOV = Net Sales ÷ distinct eligible orders

Do not average row-level margin percentages to calculate overall margin. Define treatment for cancelled and returned transactions; disclose if current cost is used for historical profit.

## 6. Skill matrix
| Skill | Priority | Outcome |
|---|---|---|
| Excel tables and structured references | Core | Maintainable analysis ranges |
| Data profiling and cleaning | Core | Detect invalid, missing and duplicate records |
| IF, SUMIFS, COUNTIFS, lookup functions | Core | Traceable calculations |
| PivotTables and PivotCharts | Core | Summarize business dimensions |
| KPI/metric definition | Core | Consistent calculations |
| Dashboard and data storytelling | Core | Communicate decisions |
| Power Query | Supporting | Repeatable cleaning |
| What-if/sensitivity analysis | Stretch | Explore discount/margin scenarios |

Mandatory skills must be checked against the TechPhile class notes; stretch skills remain optional.

## 7. Guided modules
1. Business context, stakeholders and decisions.
2. Dataset inspection, field meaning and row grain.
3. Data-quality profiling and exception identification.
4. Raw-data preservation, cleaning rules and quality log.
5. KPI calculations and business definitions.
6. Time, region, channel, category and product analysis.
7. PivotTables, charts and management dashboard.
8. Manual reconciliation, findings, recommendations and limitations.

## 8. Implementation requirements
Import the canonical source CSV into a raw sheet and preserve it unchanged. Build a data dictionary and separate clean table. Log every exclusion/correction with reason. Calculate KPIs, create monthly and dimensional PivotTables, and build a one-page dashboard with period, filters, units and metric definitions. Manually validate at least two sale lines and reconcile dashboard totals to the clean table. Prepare three evidence-backed findings, two recommendations, one limitation and one follow-up question.

## 9. Reference package structure
~~~text
DA-MP-01_Retail_Sales_Performance_Analysis/
├── README.md
├── project.json
├── documentation/
│   ├── 00_business_case_and_overview.md
│   ├── 01_stakeholders_and_discovery.md
│   ├── 02_requirements_and_acceptance.md
│   ├── 03_data_dictionary_and_grain.md
│   ├── 04_data_quality_and_cleaning.md
│   ├── 05_kpi_definitions.md
│   ├── 06_analysis_and_dashboard_design.md
│   ├── 07_validation_and_reconciliation.md
│   ├── 08_findings_and_recommendations.md
│   └── 09_limitations_and_handover.md
├── data/raw/
├── data/reference/
├── source_code/workbook/
├── reports/management_summary.md
└── mentor/
    ├── learning_path.json
    ├── module_map.json
    └── mentor_instructions.md
~~~

Use the canonical TechPhile Project 01 dataset/reference workbook. Do not create a competing copy or silently replace it.

## 10. Acceptance criteria
Raw data is unchanged; grain and status rules are explicit; cleaning decisions are logged; KPI formulas match definitions; totals reconcile; two records are manually recalculated; findings are supported by workbook outputs; limitations are visible.

## 11. AI Mentor teaching contract
Teach one module at a time. Explain the business reason, Excel feature, formula arguments and actual workbook fields. Demonstrate with a small example, then ask the learner to interpret the result. Never invent dataset results; cite the relevant sheet/table/range when possible.

## 12. Interview and resume integrity
The learner must explain grain, cleaning, KPI definitions, PivotTables, reconciliation and recommendations. Describe this as a simulated independent portfolio project, not employment, a real client engagement or verified commercial impact.
