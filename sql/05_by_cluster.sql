-- B2: Which clusters have the worst late rate inside each city?
WITH cluster_stats AS (
    SELECT
        city,
        cluster,
        COUNT(*) AS orders,
        SUM(CASE WHEN delivery_minutes > 10 THEN 1 ELSE 0 END) AS late_orders
    FROM orders_clean
    WHERE status = 'delivered'
    GROUP BY city, cluster
)
SELECT
    city,
    cluster,
    orders,
    late_orders,
    ROUND(100.0 * (orders - late_orders) / orders, 2) AS compliance,
    DENSE_RANK() OVER (PARTITION BY city ORDER BY 1.0 * late_orders / orders DESC) AS worst_rank
FROM cluster_stats
ORDER BY city, worst_rank;