-- Check 9: which values are far from the rest of avg_daily_heavy?
-- Rule, written down: far from the rest = above Q3 + 1.5 x IQR or below Q1 - 1.5 x IQR.
-- Quartiles worked out in Python with statistics.quantiles(values, n=4, method="inclusive"):
-- Q1 679.18, Q3 1533.24, IQR 854.06, so the limits are -601.91 and 2814.33.
-- Nothing is deleted here. The rows are listed so a person can decide if they are real (decision 12).

-- How many rows are beyond the limits
SELECT COUNT(*) AS rows_beyond_limits
FROM fact_traffic_month
WHERE avg_daily_heavy > 2814.33 OR avg_daily_heavy < -601.91;

-- Which sites they come from
SELECT site_reference, COUNT(*) AS rows_beyond_limits
FROM fact_traffic_month
WHERE avg_daily_heavy > 2814.33 OR avg_daily_heavy < -601.91
GROUP BY site_reference
ORDER BY rows_beyond_limits DESC;

-- Zeros are shown separately: a zero is not far from the rest, but it may be a gap in the data
SELECT COUNT(*) AS zeros
FROM fact_traffic_month
WHERE avg_daily_heavy = 0;
