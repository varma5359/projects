# DA-MP-02 — E-Commerce Customer, Orders and Revenue Intelligence

**Career role:** Data Analyst | **Difficulty:** Beginner–Intermediate | **Tools:** MySQL 8+, SQL | **Effort:** 10–12 guided hours

## 1. Company scenario
CartSpring is a fictional online retailer. Customer, product, order and order-item exports come from separate systems. The head of commerce needs reliable revenue, order, product and repeat-customer reporting. Existing reports disagree because analysts join different table grains, count item rows as orders and mix shipped, delivered, cancelled and returned transactions.

## 2. Business objective
Create a documented SQL analysis that answers how orders and revenue change over time, which products/categories contribute revenue and estimated gross profit, what proportion of customers place repeat completed orders, and how fulfilment status changes the reported picture. Historical spend is not predictive customer lifetime value; descriptive comparisons do not prove causation.

## 3. Stakeholders and discovery
- Head of commerce: which metrics are used in business reviews?
- Finance: which statuses count as completed sales and how are refunds handled?
- Merchandising: which products/categories need investigation?
- CRM: how should repeat customers be defined?
- Data engineering: what are source keys, table grains and refresh rules?

Document dates, currency, timezone, discount semantics, status policy, refund treatment and cost assumptions.

## 4. Scope and exclusions
**In scope:** relational schema understanding, CSV import, data-quality checks, joins, aggregations, CTEs, window functions, reusable views/queries and insight communication.

**Out of scope:** predictive CLV, recommendation modelling, live payment processing and causal claims.

## 5. Data model and grain
Expected entities: customers (one row/customer), products (one row/SKU), orders (one row/order), order_items (one row/product line/order). Create/document PKs and FKs. An order can have multiple item rows. Calculate line revenue at item grain, then aggregate before joining another one-to-many table.

Net sales per line = quantity × unit price × (1 − discount rate). Define eligible statuses for completed-order metrics. Report Delivered, Shipped, Cancelled and Returned distinctly where available. If current product cost is used for historical profit, disclose that limitation.

## 6. Skill matrix
| Skill | Priority | Outcome |
|---|---|---|
| Relational tables, PK/FK | Core | Understand entities and relationships |
| SELECT, WHERE, ORDER BY | Core | Retrieve and filter data |
| JOIN and aggregation | Core | Combine data without double-counting |
| GROUP BY, HAVING, CASE, NULL | Core | Apply business rules |
| CTEs and subqueries | Supporting | Organize analysis |
| Window functions | Supporting | Rank and compare activity |
| Views and reusable queries | Supporting | Reuse trusted logic |
| Index/query-plan awareness | Stretch | Understand performance trade-offs |

Check mandatory skills against the role's actual class notes.

## 7. Guided modules
1. Business questions and metric definitions.
2. Schema, entities and table grain.
3. CSV import and data-quality profiling.
4. SQL filtering, sorting and aggregation.
5. Relational joins and fan-out prevention.
6. Revenue, distinct-order, units and AOV calculations.
7. Customer purchase-frequency and historical-spend analysis.
8. CTEs and window functions: ROW_NUMBER, RANK, DENSE_RANK, LAG.
9. Reusable views and reconciliation.
10. Findings, recommendations and limitations.

## 8. Implementation requirements
Create customers, products, orders and order_items tables with appropriate types and constraints. Import supplied CSVs and record row counts. Write checks for duplicate keys, nulls, invalid values and orphan references. Document table grain. Build status-aware revenue and order summaries; monthly revenue, distinct completed orders, units and AOV; product/category rankings; and customer-level completed-order counts and historical spend. Create at least three reusable views or named analytical queries. Reconcile totals from line to summary grain.

## 9. Reference package structure
~~~text
DA-MP-02_Ecommerce_Customer_Order_Revenue_Intelligence/
├── README.md
├── project.json
├── documentation/
│   ├── 00_business_case_and_overview.md
│   ├── 01_stakeholders_and_discovery.md
│   ├── 02_requirements_and_acceptance.md
│   ├── 03_entity_relationships_and_grain.md
│   ├── 04_data_dictionary_and_status_rules.md
│   ├── 05_sql_analysis_design.md
│   ├── 06_kpi_definitions.md
│   ├── 07_validation_and_reconciliation.md
│   ├── 08_findings_and_recommendations.md
│   └── 09_limitations_and_handover.md
├── data/raw/
├── data/reference/
├── source_code/
│   ├── schema/
│   ├── import/
│   ├── validation/
│   ├── analysis/
│   └── views/
├── reports/result_tables/
└── mentor/
    ├── learning_path.json
    ├── module_map.json
    └── mentor_instructions.md
~~~

## 10. Acceptance criteria
PK/FK relationships and grain are documented; imported counts reconcile; quality exceptions are reported; line calculations preserve item grain; distinct order counts use order IDs; status/refund policy is explicit; customer/product summaries reconcile; SQL runs in the documented environment.

## 11. AI Mentor teaching contract
Teach against the actual schema. Before explaining a query, identify its input tables and row grain. Explain every JOIN, filter, aggregation and window function. Demonstrate fan-out with sample rows and show how to prevent it. Never invent query results.

## 12. Interview and resume integrity
The learner must explain table grain, joins, fan-out prevention, status-aware revenue, window functions and validation. Do not call historical spend predictive CLV. This is a simulated portfolio analysis, not a real retailer engagement.
