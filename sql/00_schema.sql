-- Star schema for diesel-checks (SQLite).
-- Dimensions say WHO / WHEN / WHERE. Facts hold the numbers.
-- PRIMARY KEY = the column (or columns) that identify one row.
-- FOREIGN KEY = a column that must match a primary key in another table.
PRAGMA foreign_keys = ON;

CREATE TABLE dim_month (
  month_key     TEXT PRIMARY KEY,            -- first day of the month, e.g. 2026-03-01
  year          INTEGER NOT NULL,
  quarter       TEXT NOT NULL,
  month_label   TEXT NOT NULL,
  phase         TEXT NOT NULL,               -- Before shock / Shock period
  in_comparison TEXT NOT NULL,
  method_note   TEXT
);

CREATE TABLE dim_site (
  site_reference TEXT PRIMARY KEY,           -- text on purpose: codes are labels, not numbers
  region         TEXT NOT NULL
);

CREATE TABLE dim_port (
  port_key  INTEGER PRIMARY KEY,
  port_name TEXT NOT NULL UNIQUE
);

-- Grain: one row per count site per month (heavy vehicles).
CREATE TABLE fact_traffic_month (
  site_reference  TEXT NOT NULL REFERENCES dim_site(site_reference),
  month_key       TEXT NOT NULL REFERENCES dim_month(month_key),
  heavy_total     REAL NOT NULL,
  days_with_data  INTEGER NOT NULL,
  avg_daily_heavy REAL NOT NULL,
  PRIMARY KEY (site_reference, month_key)    -- two columns together: no duplicate site-month
);

-- Grain: one row per month (monthly mean of the weekly MBIE prices, NZ cents per litre).
CREATE TABLE fact_diesel_month (
  month_key          TEXT PRIMARY KEY REFERENCES dim_month(month_key),
  weeks              INTEGER NOT NULL,
  retail_price_cl    REAL NOT NULL,
  retail_peak_cl     REAL NOT NULL,
  importer_cost_cl   REAL NOT NULL,
  importer_margin_cl REAL NOT NULL,
  status             TEXT NOT NULL           -- Final / Provisional
);

-- Grain: one row per port per month per flow (Imports / Exports).
CREATE TABLE fact_trade_port_month (
  month_key    TEXT    NOT NULL REFERENCES dim_month(month_key),
  port_key     INTEGER NOT NULL REFERENCES dim_port(port_key),
  flow         TEXT    NOT NULL,
  status       TEXT    NOT NULL,
  value_nzd    REAL    NOT NULL,
  gross_weight REAL    NOT NULL,
  lines        INTEGER NOT NULL,
  PRIMARY KEY (month_key, port_key, flow)
);
