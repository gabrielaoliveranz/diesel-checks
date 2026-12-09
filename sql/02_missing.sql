-- Check 2: missing readings. Find site-months with no data inside a site's own record.
-- Expected result: rows are gaps to explain in the README, not silently ignore.
WITH span AS (
  SELECT site_reference, MIN(month_key) AS first_month, MAX(month_key) AS last_month
  FROM fact_traffic_month GROUP BY site_reference
)
SELECT s.site_reference, m.month_key AS missing_month
FROM span s
JOIN dim_month m ON m.month_key BETWEEN s.first_month AND s.last_month
LEFT JOIN fact_traffic_month f
  ON f.site_reference = s.site_reference AND f.month_key = m.month_key
WHERE f.site_reference IS NULL
ORDER BY s.site_reference, m.month_key;
