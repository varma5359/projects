USE ecommerce_analysis;

-- 1. Inspect table counts and status distribution.
SELECT 'customers' AS table_name, COUNT(*) AS row_count FROM customers
UNION ALL SELECT 'products', COUNT(*) FROM products
UNION ALL SELECT 'orders', COUNT(*) FROM orders
UNION ALL SELECT 'order_items', COUNT(*) FROM order_items;

-- 2. TODO: Build a line-level revenue query.
-- Suggested line calculation: quantity * unit_price * (1 - discount_pct).

-- 3. TODO: Compare order counts by status and month.
-- 4. TODO: Calculate category revenue without multiplying order-level values.
-- 5. TODO: Rank customers by delivered-order spend using a window function.
-- 6. TODO: Use a CTE to calculate monthly revenue and month-over-month change.

-- Reminder: order_items is at line grain; orders is at order grain.
