-- Check 7: what is one row? Count the rows and the different site and month combinations.
-- If the two numbers match, each row is one site in one month (the grain of this table).
-- In the daily NZTA file some readings repeat (decision 14), but this table counts days, so each site-month appears once.
SELECT COUNT(*) AS rows_in_table,
       COUNT(DISTINCT site_reference || '|' || month_key) AS site_month_combinations
FROM fact_traffic_month;
