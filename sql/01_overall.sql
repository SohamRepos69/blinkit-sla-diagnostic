-- A3: What is the overall SLA compliance?
SELECT
    COUNT(*) AS orders,
    ROUND(100.0 * SUM(CASE WHEN delivery_minutes <= 10 THEN 1 ELSE 0 END) / COUNT(*), 2) AS compliance
FROM orders_clean
WHERE status = 'delivered';