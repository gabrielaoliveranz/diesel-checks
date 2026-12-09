-- Check 1: duplicates. Every site should appear once per month.
-- Expected result: 0 rows. Any row returned is a duplicated reading.
SELECT site_reference, month_key, COUNT(*) AS copies
FROM fact_traffic_month
GROUP BY site_reference, month_key
HAVING COUNT(*) > 1;
