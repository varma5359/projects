# DA-MP-02 — E-Commerce Customer, Orders and Revenue Intelligence

**Primary tool:** MySQL 8  
**Goal:** Build a small relational model and answer commercial questions with reliable SQL.

## Business situation
An online retailer wants a consistent view of customers, products, orders and order lines. Analysts have been producing inconsistent revenue totals because they join tables without understanding their grain.

## Included data
- `data/customers.csv`: one row per customer.
- `data/products.csv`: one row per product.
- `data/orders.csv`: one row per order.
- `data/order_items.csv`: one row per product line within an order.

All records are synthetic. The files are deliberately separate to make relational joins and grain explicit.

## Required deliverables
1. SQL schema with primary and foreign keys.
2. Data-loading steps and validation queries.
3. At least 12 business queries, including revenue by month, category, product and customer.
4. One query using a CTE and one using a window function.
5. A short business findings report with assumptions and limitations.

## Tasks
- Create the four related tables.
- Import the CSV files and validate row counts and key uniqueness.
- Explore order status and decide which statuses belong in each metric.
- Calculate line revenue from quantity and unit price, accounting for line discount.
- Compare order-level and line-level metrics without double-counting.
- Rank customers and products using an explicitly defined metric.
- Explain the difference between order count, item count and customer count.

## Important SQL guardrails
- Joining orders to order_items creates multiple rows per order. Use the correct grain for every KPI.
- Never sum an order-level amount after joining it to multiple item rows unless you first aggregate to one row per order.
- State whether cancelled and returned orders are included.
- Do not label gross merchandise value as recognised revenue unless the business definition supports it.
