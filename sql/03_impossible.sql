-- Check 3: impossible values.
-- Expected result: 0 rows.
SELECT 'negative traffic' AS problem, site_reference AS item, month_key AS month, heavy_total AS value
FROM fact_traffic_month WHERE heavy_total < 0
UNION ALL
SELECT 'more days than the month has', site_reference, month_key, days_with_data
FROM fact_traffic_month WHERE days_with_data > 31
UNION ALL
SELECT 'average does not match total / days', site_reference, month_key, avg_daily_heavy
FROM fact_traffic_month
WHERE ABS(heavy_total / days_with_data - avg_daily_heavy) > 0.05
UNION ALL
SELECT 'diesel price outside 100 to 450 c/L', 'diesel', month_key, retail_price_cl
FROM fact_diesel_month WHERE retail_price_cl NOT BETWEEN 100 AND 450;
