-- SQL starter. Import campaigns, exposures and orders first.
-- Aggregate each event table to campaign grain before joining campaign spend.
WITH exposure_summary AS (
    SELECT campaign_id, COUNT(*) AS exposure_events,
           COUNT(DISTINCT user_id) AS exposed_users, SUM(clicked) AS clicks
    FROM exposures GROUP BY campaign_id
),
order_summary AS (
    SELECT campaign_id, COUNT(*) AS attributed_orders,
           COUNT(DISTINCT user_id) AS converting_users,
           SUM(order_value_inr) AS attributed_revenue
    FROM orders GROUP BY campaign_id
)
SELECT c.campaign_id, c.campaign_name, c.channel, c.spend_inr,
       e.exposure_events, e.exposed_users, e.clicks,
       o.attributed_orders, o.converting_users, o.attributed_revenue
FROM campaigns c
LEFT JOIN exposure_summary e ON e.campaign_id = c.campaign_id
LEFT JOIN order_summary o ON o.campaign_id = c.campaign_id;
-- TODO: calculate CPA and ROAS with NULLIF and explicit zero-denominator handling.
-- TODO: define the experiment unit and build a separate experiment analysis table.
