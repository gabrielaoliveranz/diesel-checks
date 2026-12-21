-- Check 8: look at the extremes before trusting an average.
-- The 5 largest values of avg_daily_heavy, with their site and month.
SELECT site_reference, month_key, avg_daily_heavy
FROM fact_traffic_month
ORDER BY avg_daily_heavy DESC
LIMIT 5;

-- The 5 smallest values.
SELECT site_reference, month_key, avg_daily_heavy
FROM fact_traffic_month
ORDER BY avg_daily_heavy ASC
LIMIT 5;
