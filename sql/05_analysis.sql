-- One question the model answers: did heavy traffic fall when diesel got dearer?
-- Like for like: only sites with data in every month of Jan to Oct, in both 2025 and 2026.
-- Both facts join to the same month dimension, so they line up without a many-to-many join.
WITH window AS (
  SELECT m.month_key, m.year
  FROM dim_month m
  WHERE m.year IN (2025, 2026) AND CAST(substr(m.month_key, 6, 2) AS INTEGER) <= 10
),
complete_sites AS (
  SELECT f.site_reference
  FROM fact_traffic_month f JOIN window w ON w.month_key = f.month_key
  GROUP BY f.site_reference
  HAVING COUNT(*) = 20                       -- 10 months x 2 years
)
SELECT w.year,
       COUNT(DISTINCT t.site_reference)                          AS sites,
       ROUND(SUM(t.heavy_total) / SUM(t.days_with_data), 0)      AS heavy_vehicles_per_day,   -- weighted: total / days, not an average of averages
       ROUND((SELECT AVG(d.retail_price_cl)
              FROM fact_diesel_month d JOIN window w2 ON w2.month_key = d.month_key
              WHERE w2.year = w.year), 1)                        AS avg_diesel_c_per_litre
FROM window w
JOIN fact_traffic_month t ON t.month_key = w.month_key
WHERE t.site_reference IN (SELECT site_reference FROM complete_sites)
GROUP BY w.year
ORDER BY w.year;
