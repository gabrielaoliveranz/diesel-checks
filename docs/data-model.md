# The data model, in plain words

## Why not one big table?

A single wide table that repeats the site name, region and month details on every row is easy to start and easy to break. Change one spelling and you have to change it in thousands of places. Join it to another table on the wrong column and numbers get counted twice, with no error message.

A **star schema** splits the data into two kinds of table:

- **Dimension tables** describe things: a site, a month, a port. One row per thing, with a key that identifies it.
- **Fact tables** hold the measurements: how many heavy vehicles, what the price was, what the imports were worth. Each row points to the dimensions it belongs to.

Keeping each fact in one place is called **normalisation**. The site's region is stored once in `dim_site`, not on every traffic row.

## Keys and relationships

- A **primary key (PK)** identifies one row. In `dim_site` it is `site_reference`. In `fact_traffic_month` it is two columns together, `site_reference` and `month_key`, so one site cannot appear twice in the same month.
- A **foreign key (FK)** is a column that must match a primary key somewhere else. `fact_traffic_month.site_reference` must exist in `dim_site`.
- A **one-to-many** relationship means one row on one side matches many on the other: one site has many monthly rows. This is the normal shape between a dimension and a fact.
- **One-to-one** here: one month has one monthly diesel price row.
- We avoid **many-to-many** joins. They multiply rows. Both facts reach each other through the shared `dim_month`.

Site codes are stored as **text**, because they are labels. Numbers would drop leading zeros and invite sums that mean nothing.

## The tables

| Table | Type | Grain (one row is...) | Primary key |
|---|---|---|---|
| `dim_month` | Dimension | one calendar month | `month_key` |
| `dim_site` | Dimension | one traffic count site | `site_reference` |
| `dim_port` | Dimension | one port | `port_key` |
| `fact_traffic_month` | Fact | one site in one month (heavy vehicles) | `site_reference`, `month_key` |
| `fact_diesel_month` | Fact | one month (monthly mean of weekly prices) | `month_key` |
| `fact_trade_port_month` | Fact | one port, one month, one flow | `month_key`, `port_key`, `flow` |

`diesel_weekly.csv` is not part of the model. It is the weekly source from which the monthly diesel fact is built, and it shows why grain matters: weekly prices and monthly traffic only join after the prices are averaged to one row per month.

## Same diagram as text

GitHub draws this one for you:

```mermaid
erDiagram
    dim_site ||--o{ fact_traffic_month : "has readings"
    dim_month ||--o{ fact_traffic_month : "has readings"
    dim_month ||--|| fact_diesel_month : "has a price"
    dim_month ||--o{ fact_trade_port_month : "has trade"
    dim_port ||--o{ fact_trade_port_month : "has trade"
    dim_site {
        text site_reference PK
        text region
    }
    dim_month {
        text month_key PK
        int year
    }
    dim_port {
        int port_key PK
        text port_name
    }
    fact_traffic_month {
        text site_reference PK
        text month_key PK
        real heavy_total
        int days_with_data
        real avg_daily_heavy
    }
    fact_diesel_month {
        text month_key PK
        real retail_price_cl
    }
    fact_trade_port_month {
        text month_key PK
        int port_key PK
        text flow PK
        real value_nzd
    }
```
