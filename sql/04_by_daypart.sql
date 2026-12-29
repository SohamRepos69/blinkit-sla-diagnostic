-- B1: Which part of the day has the most late orders?
SELECT
    CASE
        WHEN CAST(STRFTIME('%H', order_ts) AS INTEGER) <= 10 THEN '1 Morning'
        WHEN CAST(STRFTIME('%H', order_ts) AS INTEGER) <= 14 THEN '2 Midday'
        WHEN CAST(STRFTIME('%H', order_ts) AS INTEGER) <= 18 THEN '3 Afternoon'
        WHEN CAST(STRFTIME('%H', order_ts) AS INTEGER) <= 21 THEN '4 Evening'
        ELSE '5 Night'
    END AS day_part,
    COUNT(*) AS orders,
    SUM(CASE WHEN delivery_minutes > 10 THEN 1 ELSE 0 END) AS late_orders,
    ROUND(100.0 * SUM(CASE WHEN delivery_minutes <= 10 THEN 1 ELSE 0 END) / COUNT(*), 2) AS compliance
FROM orders_clean
WHERE status = 'delivered'
GROUP BY day_part;