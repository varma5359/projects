# DA-MP-02 — E-Commerce Customer, Orders and Revenue Intelligence
## Client Assignment Documentation | Beginner to Intermediate

**Client:** CartSpring Online (fictional)  
**Department:** E-Commerce, Finance and Customer Analytics  
**Your role:** Junior SQL Data Analyst  
**Primary tools:** MySQL 8+, SQL, MySQL Workbench or equivalent  
**Estimated guided learning:** 10–14 hours  
**Project type:** Relational Data Analysis and Business Reporting

---

# 1. Project Overview

## 1.1 What is this project?

CartSpring is an online retailer. Customers browse products, place orders, purchase multiple items in one order and receive shipments. The company's information is stored in separate customer, product, order and order-item tables.

The Head of E-Commerce wants a reliable monthly business report. Current reports disagree because some analysts count order-item rows as orders, some joins multiply revenue, and cancelled or returned orders are treated differently.

You are assigned as a junior SQL Data Analyst. You must understand the relational data model, validate the data, write reusable SQL queries and explain the business results.

## 1.2 Client request

> "We need to understand how our online store is performing. Show us monthly sales, order volume, product performance and customer purchase behaviour. Please make sure that revenue is not counted twice when an order contains multiple products. Explain which orders count as completed sales."

## 1.3 Business decisions supported

The client wants to understand:
- How many valid orders were placed and completed?
- What is the net sales value for the reporting period?
- Which categories and products contribute the most sales?
- Which customers have placed repeat completed orders?
- How do cancellations and returns affect the reported performance?
- Which products or customer groups deserve further investigation?

The analysis is descriptive. It does not predict customer lifetime value or prove why a customer purchased.

---

# 2. Business Objectives

1. Understand the entities and relationships in the e-commerce database.
2. Confirm the grain and unique key of every table.
3. Import source data without losing identifiers or date information.
4. identify missing keys, duplicate records, invalid values and orphan references.
5. Apply explicit order-status and refund rules.
6. Calculate monthly revenue, distinct orders, units, AOV and product/category performance.
7. Analyse customer purchase frequency and historical spend.
8. Create reusable SQL views or documented query files.
9. Reconcile detailed line calculations with order-level and monthly summaries.
10. Present findings and limitations in a client-ready report.

---

# 3. Stakeholders and Discovery

| Stakeholder | Information needed | Questions |
|---|---|---|
| Head of E-Commerce | Monthly store performance | Which dates define the reporting period? |
| Finance Analyst | Revenue and refund rules | Which order statuses count as recognized sales? |
| Merchandising Manager | Product/category performance | Are product categories current or historical? |
| CRM Analyst | Repeat customer behaviour | What counts as a repeat purchase? |
| Data Engineer | Source structure | What are the primary keys and refresh rules? |

Before writing final SQL, record answers or assumptions for:
- Does one row in `orders` represent one customer order?
- Does one row in `order_items` represent one SKU line in an order?
- Can one order have multiple items?
- Is `order_id` unique in orders and repeated in order_items?
- Is discount stored as a percentage or amount?
- Are shipping charges included in revenue?
- How are cancelled, returned, refunded and partially refunded orders represented?
- Is the analysis based on order date, payment date or delivery date?
- What currency and timezone are used?

---

# 4. Scope and Exclusions

## In scope

- MySQL schema creation or inspection.
- CSV import and row-count reconciliation.
- Primary-key, foreign-key and data-quality checks.
- SQL filtering, sorting, joins, aggregations, CASE, CTEs and window functions.
- Status-aware revenue calculations.
- Customer, product, category and monthly analysis.
- Reusable views and documented queries.
- Validation and business reporting.

## Out of scope

- Payment gateway integration.
- Production database administration.
- Customer churn or CLV prediction.
- Recommendation systems.
- Marketing attribution not present in the source.
- Automated customer contact or discount decisions.

---

# 5. Database Design and Table Grain

The reference implementation should use four logical entities.

| Table | Grain | Primary key | Important relationships |
|---|---|---|---|
| customers | One row per customer | customer_id | One customer has many orders |
| products | One row per product/SKU | product_id | One product appears in many order lines |
| orders | One row per order | order_id | Many orders belong to one customer |
| order_items | One row per product line within an order | order_item_id | Many lines belong to one order |

## 5.1 Required fields

### customers
| Column | Meaning |
|---|---|
| customer_id | Unique customer identifier |
| signup_date | Date customer registered |
| city | Customer city |
| state | Customer state/region |
| customer_segment | Supplied customer classification, if available |

### products
| Column | Meaning |
|---|---|
| product_id | Unique SKU/product identifier |
| product_name | Product display name |
| category | Product category |
| unit_cost | Unit cost, if supplied |
| active_flag | Whether product is active, if supplied |

### orders
| Column | Meaning |
|---|---|
| order_id | Unique order identifier |
| customer_id | Customer who placed the order |
| order_date | Date order was placed |
| order_status | Pending, shipped, delivered, cancelled, returned etc. |
| payment_status | Payment state, if supplied |
| shipping_fee | Shipping amount, if supplied |

### order_items
| Column | Meaning |
|---|---|
| order_item_id | Unique order-line identifier |
| order_id | Parent order |
| product_id | Product on the line |
| quantity | Units on the line |
| unit_price | Selling price per unit |
| discount_rate | Discount percentage or documented discount amount |

If supplied files use different fields, create a source-to-target mapping document. Do not invent missing refund or payment fields.

---

# 6. Business Rules and Metric Definitions

## 6.1 Revenue rules

For an eligible order line:

`line_gross_amount = quantity * unit_price`

If discount is a rate:

`line_discount_amount = line_gross_amount * discount_rate`

`line_net_sales = line_gross_amount - line_discount_amount`

If discount is supplied as a currency amount, use that documented meaning instead. Never treat a discount amount as a percentage.

## 6.2 Required KPIs

| KPI | Definition |
|---|---|
| Total orders | Count of distinct eligible order_id |
| Completed orders | Distinct orders with client-approved completed status |
| Cancelled orders | Distinct orders with cancelled status |
| Returned orders | Distinct orders marked returned, if available |
| Net sales | Sum of eligible order-line net sales under documented status/refund policy |
| Units sold | Sum of eligible quantities |
| AOV | Net sales ÷ distinct eligible orders |
| Product revenue | Sum of eligible line net sales by product |
| Category revenue | Sum of eligible line net sales by category |
| Repeat customers | Customers with at least two eligible distinct orders |
| Historical customer spend | Sum of eligible net sales per customer in the observed period |

Do not call historical spend "Customer Lifetime Value". It is only the spend visible in the supplied observation window.

## 6.3 Critical join rule

Never join order-level shipping fees directly to all order-item rows and then sum the fee. If an order has three item lines, the order-level shipping fee can be repeated three times. Aggregate each source to a compatible grain before joining.

---

# 7. Data Quality Requirements

Create documented SQL checks for:

- Duplicate customer_id, product_id, order_id and order_item_id.
- Missing primary keys.
- Orders with no matching customer.
- Order items with no matching order or product.
- Negative or zero quantities.
- Negative prices, costs or shipping fees.
- Invalid discount values.
- Invalid or future dates.
- Unrecognized order statuses.
- Orders with no order lines.
- Multiple product rows with conflicting product identifiers.

Keep an exception query or table. Do not silently delete records. State which issues are corrected, excluded, retained or referred to the client.

---

# 8. Required SQL Query Catalogue

Create individual SQL files using the names below.

| File | Required analysis |
|---|---|
| `01_schema_and_table_profile.sql` | Tables, columns, row counts and grain checks |
| `02_primary_foreign_key_checks.sql` | Duplicate keys and orphan references |
| `03_order_status_summary.sql` | Counts by order status |
| `04_monthly_sales_performance.sql` | Monthly net sales, orders and units |
| `05_product_performance.sql` | Product revenue and quantity ranking |
| `06_category_performance.sql` | Category revenue and order contribution |
| `07_customer_purchase_summary.sql` | Orders and historical spend per customer |
| `08_repeat_customer_analysis.sql` | Customers with two or more completed orders |
| `09_order_value_analysis.sql` | Order totals and AOV distribution |
| `10_reconciliation_checks.sql` | Detail-to-summary total comparisons |

## 8.1 Required SQL concepts

Use and explain:
- SELECT, DISTINCT, WHERE and ORDER BY.
- COUNT, SUM, AVG, MIN and MAX.
- GROUP BY and HAVING.
- CASE and NULL handling.
- INNER JOIN and LEFT JOIN.
- Common Table Expressions (CTEs).
- Subqueries.
- Window functions such as ROW_NUMBER, RANK, DENSE_RANK and LAG where relevant.
- Views for reusable business logic.

Every query must include a short comment explaining the business question it answers.

---

# 9. Required Project Folder Structure

```text
DA-MP-02_Ecommerce_Customer_Order_Revenue_Intelligence/
├── README.md
├── project.json
├── requirements/
│   ├── BRD.md
│   └── FRD.md
├── documentation/
│   ├── 00_client_brief_and_project_overview.md
│   ├── 01_stakeholders_and_discovery.md
│   ├── 02_database_design_and_relationships.md
│   ├── 03_data_dictionary_and_grain.md
│   ├── 04_business_rules_and_kpis.md
│   ├── 05_data_quality_and_validation.md
│   ├── 06_sql_query_catalogue.md
│   ├── 07_reconciliation_and_results.md
│   ├── 08_business_findings_and_recommendations.md
│   └── 09_limitations_and_handover.md
├── data/
│   ├── raw/
│   └── reference/
├── source_code/
│   ├── schema/
│   ├── import/
│   ├── validation/
│   ├── analysis/
│   └── views/
├── reports/
│   └── client_analysis_report.md
└── mentor/
    ├── learning_path.json
    ├── module_map.json
    └── mentor_instructions.md
```

---

# 10. Required Client Report

The final report must include:

1. Executive summary.
2. Business questions and assumptions.
3. Database structure and table grain.
4. Data-quality results and unresolved exceptions.
5. Order-status definitions.
6. Monthly sales and order summary.
7. Product/category findings.
8. Customer repeat-purchase findings.
9. Reconciliation evidence.
10. Business recommendations and limitations.

Every result must be traceable to a named SQL query or view.

---

# 11. Validation and Reconciliation

1. Confirm imported row counts against source files.
2. Confirm primary keys are unique.
3. Confirm orphan foreign keys are reported.
4. Manually calculate at least two order totals from their item rows.
5. Compare sum of eligible line sales with monthly revenue.
6. Compare distinct order count with the order table, not order-item row count.
7. Confirm order-level fees are not multiplied by item joins.
8. Confirm status and refund policies are consistently applied.
9. Run all query files in the documented MySQL version.
10. Record unresolved data issues.

---

# 12. AI Mentor — Guided Learning Plan

| Module | What the Mentor teaches | Project files |
|---|---|---|
| 1. Client context | E-commerce workflow and decisions | Client brief, BRD |
| 2. Database fundamentals | Entities, PK/FK and table grain | Schema |
| 3. Data import | CSV import and source reconciliation | Import scripts |
| 4. Data quality | Duplicates, nulls and orphan records | Validation SQL |
| 5. SQL basics | SELECT, WHERE, ORDER BY and aggregates | Query files |
| 6. Joins | Relationships and join fan-out | Analysis queries |
| 7. Business metrics | Revenue, orders, units and AOV | KPI queries |
| 8. Customer analysis | Repeat purchases and historical spend | Customer queries |
| 9. Advanced SQL | CTEs and window functions | Ranking/trend queries |
| 10. Client communication | Reconciliation, findings and limitations | Client report |

For every module, explain: **What is it? Why do we need it? What does the client expect? What data is required? How is it implemented? What should the output look like? What decision can it support?**

The Mentor must use the actual table and column names. Before explaining a JOIN, explain the grain of both tables and demonstrate how duplicate rows can be created.

---

# 13. Final Learning Outcome

The learner should be able to explain how an e-commerce business stores customers, orders, products and order lines; how relational joins work; why grain matters; how to calculate status-aware revenue; how to use CTEs and window functions; and how to validate SQL results before presenting them.

This is a simulated portfolio engagement using fictional company context and synthetic/licensed data. Do not describe CartSpring as a real client or claim production business impact.


# 15. SQL Implementation Contract and Reusable Reporting Layer

Build a repeatable SQL reporting layer. Use the supplied relational source tables and document any schema mapping before writing analytical queries.

## 15.1 Required database objects

| Object | Grain | Purpose |
|---|---|---|
| `stg_customers` | One row per customer source record | Standardized customer attributes and key checks |
| `stg_products` | One row per product | Product/category validation |
| `stg_orders` | One row per order | Status, date and customer validation |
| `stg_order_items` | One row per order-item line | Quantity, unit price, discount and line value checks |
| `vw_order_item_revenue` | One row per order-item line | Line-level gross, discount and net revenue |
| `vw_order_revenue` | One row per order | Aggregated order value and eligible status |
| `vw_customer_order_summary` | One row per customer | Orders, spend, first/last order and frequency |
| `vw_monthly_commercial_kpis` | One row per month | Orders, customers, units, revenue and AOV |
| `vw_product_performance` | One row per product | Units, net revenue and product contribution |

## 15.2 Required SQL query files

- `01_schema_and_grain_audit.sql`
- `02_primary_key_foreign_key_checks.sql`
- `03_null_duplicate_and_domain_checks.sql`
- `04_order_item_revenue.sql`
- `05_order_level_revenue.sql`
- `06_monthly_kpis.sql`
- `07_customer_purchase_summary.sql`
- `08_product_category_performance.sql`
- `09_order_status_and_refund_analysis.sql`
- `10_reconciliation_and_edge_case_tests.sql`

Every query must state its output grain, business question, date filter and eligibility rules in comments.

## 15.3 Join and revenue safeguards

- Aggregate order-item lines to one row per order before joining order-level metrics to customers or order headers.
- Never sum an order-header total after joining it to multiple order-item rows.
- Keep cancelled, pending, completed and refunded statuses distinct until the agreed business rule is applied.
- Treat refunds as separate financial adjustments unless the source explicitly stores net-of-refund revenue.
- Use `COUNT(DISTINCT order_id)` for order counts and define whether customer counts include only purchasers.
- Use left-join anti-checks to identify orphan customer, product and order-item keys.

## 15.4 Required validation cases

Include query-based checks for: an order with multiple items, an order with a zero/discounted line, a cancelled order, a refunded order, a customer with repeat orders, an order with a missing product key and an order containing duplicate item identifiers.

Deliver a query catalogue, data dictionary, schema/grain diagram, KPI result tables, reconciliation report and a concise business findings memo. SQL output must be reproducible for a stated reporting period; do not embed observed result values in the brief.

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
