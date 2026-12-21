# Data dictionary

One row per column. The unit is part of the meaning, so it is written down.

## dim_month (one row per calendar month)

| Column | Meaning | Unit |
|---|---|---|
| month_key | First day of the month. The primary key. Sorts in time order | Date, YYYY-MM-DD |
| year | Calendar year | Year |
| quarter | Quarter of the year | Q1 to Q4 |
| month_label | Short name for charts and tables. Display only, never sort by it | Text, for example Mar-26 |
| phase | Before the fuel price shock, or during it | Before shock / Shock period |
| in_comparison | Whether the month is in the like-for-like comparison | Yes / No |
| method_note | Note when the month needs a caution | Text |

## dim_site (one row per traffic count site)

| Column | Meaning | Unit |
|---|---|---|
| site_reference | NZTA code of the count site, 8 characters (for example 00200166). The primary key. Stored as text so leading zeros survive | Text |
| region | NZTA region of the site | Text |

## dim_port (one row per seaport)

| Column | Meaning | Unit |
|---|---|---|
| port_key | Our own number for the port. The primary key | Number |
| port_name | Name of the seaport | Text |

## fact_traffic_month (one row per site per month)

| Column | Meaning | Unit |
|---|---|---|
| site_reference | Foreign key to dim_site | Text |
| month_key | Foreign key to dim_month | Date |
| heavy_total | Heavy vehicles counted in the month | Vehicles |
| days_with_data | Days in the month with a count | Days |
| avg_daily_heavy | heavy_total divided by days_with_data | Vehicles per day |

## fact_diesel_month (one row per month)

| Column | Meaning | Unit |
|---|---|---|
| month_key | Primary key and foreign key to dim_month | Date |
| weeks | Weekly prices that went into the month | Weeks |
| retail_price_cl | Mean of the weekly adjusted retail price | NZ cents per litre |
| retail_peak_cl | Highest weekly retail price in the month | NZ cents per litre |
| importer_cost_cl | Mean importer cost | NZ cents per litre |
| importer_margin_cl | Mean importer margin | NZ cents per litre |
| status | Provisional if any week in the month is provisional | Final / Provisional |

## fact_trade_port_month (one row per port, month and flow)

| Column | Meaning | Unit |
|---|---|---|
| month_key | Foreign key to dim_month | Date |
| port_key | Foreign key to dim_port | Number |
| flow | Direction of the goods | Imports / Exports |
| status | Final or provisional, as published | Text |
| value_nzd | Value of the goods (imports CIF, exports FOB) | NZ dollars |
| gross_weight | Gross weight of the goods, as published by Stats NZ. The unit is being confirmed in the Stats NZ dictionary | Not confirmed yet |
| lines | Number of trade lines summed | Count |
