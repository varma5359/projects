# DA-MP-02 — E-Commerce Customer, Orders and Revenue Intelligence

**Level:** Beginner–Intermediate | **Tools:** MySQL 8+, SQL | **Effort:** 8–10 hours

## Scenario and objective
An online retailer wants to understand order value, repeat purchasing, product/category revenue and fulfilment outcomes. Data is split across customers, products, orders and order items. Build a relational SQL analysis without double-counting.

## Tasks
1. Create customers, products, orders and order_items tables with suitable types, PKs and FKs.
2. Import supplied CSVs; validate keys, nulls and orphan references.
3. State each table's grain. An order may have multiple order-item rows.
4. Join tables while preserving order-line grain.
5. Calculate line Net Sales = quantity × unit price × (1 − discount).
6. Define completed-order policy; report Delivered, Shipped, Cancelled and Returned distinctly.
7. Produce monthly revenue, distinct order count, units and AOV.
8. Rank products/categories by revenue and estimated gross profit.
9. Calculate customer completed-order count and historical spend; classify one-time/repeat customers.
10. Use CTEs and window functions: ROW_NUMBER, RANK, DENSE_RANK and LAG.
11. Create at least three reusable views/analytical queries and validate totals.
12. Write findings, recommendations and limitations.

## Guardrails
Count distinct order IDs, not item rows. Aggregate line measures before other one-to-many joins. Historical spend is not predictive CLV. If current product cost is used for historical profit, disclose that assumption.

## Deliverables
Schema/import SQL, validation queries, analytical SQL/views, KPI result tables, findings report and career reflection. Synthetic data is not real business impact.