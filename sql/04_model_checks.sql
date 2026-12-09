-- Check 4: the model itself.
-- 4a. Orphans: facts whose key has no row in the dimension. Expected: 0 rows.
SELECT 'traffic -> dim_site' AS link, COUNT(*) AS orphans
FROM fact_traffic_month f LEFT JOIN dim_site d USING (site_reference) WHERE d.site_reference IS NULL
UNION ALL
SELECT 'traffic -> dim_month', COUNT(*)
FROM fact_traffic_month f LEFT JOIN dim_month d USING (month_key) WHERE d.month_key IS NULL
UNION ALL
SELECT 'diesel -> dim_month', COUNT(*)
FROM fact_diesel_month f LEFT JOIN dim_month d USING (month_key) WHERE d.month_key IS NULL
UNION ALL
SELECT 'trade -> dim_port', COUNT(*)
FROM fact_trade_port_month f LEFT JOIN dim_port d USING (port_key) WHERE d.port_key IS NULL;

-- 4b. Join safety: joining traffic to the month dimension must not change the row count.
SELECT (SELECT COUNT(*) FROM fact_traffic_month) AS rows_before,
       (SELECT COUNT(*) FROM fact_traffic_month f JOIN dim_month m USING (month_key)) AS rows_after;
