-- Check 6: sanity checks. Run these before you trust or quote a number.

-- 6a. Mean next to median. A big gap means a few very busy sites pull the average up.
-- The median here takes the middle row, which is exact with an odd number of rows (565).
-- With an even number of rows, take the mean of the two middle values.
SELECT ROUND(AVG(avg_daily_heavy), 0) AS mean_per_day,
       (SELECT ROUND(avg_daily_heavy, 0) FROM fact_traffic_month
        ORDER BY avg_daily_heavy
        LIMIT 1 OFFSET (SELECT COUNT(*) FROM fact_traffic_month) / 2) AS median_per_day
FROM fact_traffic_month;

-- 6b. What is each count counting? Rows are not sites, and sites are not months.
SELECT COUNT(*) AS rows_in_table,
       COUNT(DISTINCT site_reference) AS sites,
       COUNT(DISTINCT month_key) AS months
FROM fact_traffic_month;

-- 6c. Dates inside the study period. Expected: no month outside dim_month.
SELECT MIN(month_key) AS first_month,
       MAX(month_key) AS last_month,
       SUM(month_key NOT IN (SELECT month_key FROM dim_month)) AS months_outside_dim_month
FROM fact_traffic_month;

-- 6d. Rank sites fairly: weighted per day, only sites with at least 20 months, ties kept.
SELECT RANK() OVER (ORDER BY SUM(heavy_total) / SUM(days_with_data) DESC) AS rank,
       site_reference,
       COUNT(*) AS months,
       ROUND(SUM(heavy_total) / SUM(days_with_data), 0) AS heavy_per_day
FROM fact_traffic_month
GROUP BY site_reference
HAVING COUNT(*) >= 20
ORDER BY rank;
