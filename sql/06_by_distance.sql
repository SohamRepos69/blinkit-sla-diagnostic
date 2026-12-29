-- E3 (X1): Is delivery distance a bottleneck, with and without Whitefield?
SELECT
    CASE
        WHEN distance_km < 1.0 THEN '1 Under 1.0 km'
        WHEN distance_km <= 1.5 THEN '2 1.0 to 1.5 km'
        ELSE '3 Over 1.5 km'
    END AS distance,
    COUNT(*) AS orders,
    ROUND(100.0 * SUM(CASE WHEN delivery_minutes <= 10 THEN 1 ELSE 0 END) / COUNT(*), 2) AS compliance,
    SUM(CASE WHEN cluster <> 'Whitefield' THEN 1 ELSE 0 END) AS orders_no_wf,
    ROUND(100.0 * SUM(CASE WHEN cluster <> 'Whitefield' AND delivery_minutes <= 10 THEN 1 ELSE 0 END)
        / SUM(CASE WHEN cluster <> 'Whitefield' THEN 1 ELSE 0 END), 2) AS compliance_no_wf
FROM orders_clean
WHERE status = 'delivered'
GROUP BY distance;