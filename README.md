# diesel-checks

Small SQL checks and a star-schema model that catch duplicate, missing and impossible readings in New Zealand diesel price, heavy traffic and port trade data.

![Diesel price index against heavy traffic, Bay of Plenty](charts/03_diesel_vs_traffic_index.png)

## What this is

A practice project from the Data Guide course, written for a made-up client: Bay Freight Ltd, a family trucking company in Tauranga that wants to understand its diesel costs before renegotiating delivery contracts. The client and the letter are invented. The data is real and public. It is a small, checked slice of the bigger case study [diesel-freight-nz](https://github.com/gabrielaoliveranz/diesel-freight-nz) (a work in progress). Everything runs on your laptop with Python and SQLite.

It shows three habits that employers look for:

1. **Check the data before you trust it** (duplicates, gaps, impossible values).
2. **Model it so joins cannot lie** (a star schema with keys and clear relationships).
3. **Chart one message at a time**, with the chart type chosen for the question.

## What the client asked

Bay Freight Ltd asked six questions. Short answers, with where to check each one:

1. **Can we trust the data?** Mostly yes. After merging one duplicate site-month, the checks found 0 duplicates, 0 impossible values and 0 orphan keys, and 22 gaps (missing months inside a site's record), which are reported and not filled in. Two cautions: the last months of the fuel and trade data are provisional, and traffic counts show change at count sites, not total traffic. See `sql/01_duplicates.sql` to `sql/04_model_checks.sql` and `docs/decisions.md`.
2. **How has the price of diesel moved, month by month, from January 2024?** From January 2024 to February 2026 it stayed between 179.5 and 217.0 NZ cents per litre. In March 2026 it jumped to 261.2 and peaked at 365.9 in April 2026, 77% above January 2024. The November 2026 figure (311.0) is provisional. See `charts/01_diesel_price_trend.png`.
3. **Which Bay of Plenty state highway sites carry the most heavy vehicles per day?** Site 00200166, with about 2,978 heavy vehicles per day (December 2025 to November 2026, count sites with 9 or more months of data). Next are 02900034 (about 2,325) and 02900019 (about 2,108). See `charts/02_sites_ranked.png`.
4. **Do diesel prices and heavy traffic move together?** Not at these sites. Diesel rose about 45% between 2025 and 2026 while heavy traffic was about 2% lower (see "One answer from the model" below and `charts/03_diesel_vs_traffic_index.png`). Month by month, diesel jumps from March 2026 while heavy traffic at the same sites stays close to its January 2024 level. Heavy vehicles per day are total vehicles divided by total days with data. This compares two series. It does not show what caused either one.
5. **How have imports through the Port of Tauranga changed (same months, NZ dollars)?** Import value from January to July was about NZ$6.6 billion in 2026 against NZ$5.6 billion in 2025, about 16% higher. This is value, not volume, and it is not adjusted for price changes. See `charts/04_tauranga_imports.png`.

6. **What would you do next?** Ask for a fuel-price clause, collect Bay Freight's own data and check again later:

   - **Act now:** ask for a fuel-price clause in the delivery contracts, tied to the published weekly diesel price, because diesel moved far more than heavy traffic.
   - **Collect first:** add Bay Freight's own litres and invoices. Public prices show the market, not the company's own costs.
   - **Check later:** the last months of fuel data are provisional, so run the numbers again when they are final.

## What is inside

| Folder | What it holds |
|---|---|
| `data/` | The tables of the model as CSV files, plus the weekly diesel prices |
| `sql/` | The schema (`00`), four checks (`01` to `04`), one analysis query (`05`), sanity checks (`06`) and three checks of what the numbers look like (`07` to `09`) |
| `model/` | `erd.png`, the diagram of the star schema |
| `charts/` | Four charts, each titled with its message |
| `scripts/` | Python that rebuilds the data, the database, the diagram and the charts |
| `docs/` | The methodology, the data model explained, a data dictionary, the decisions log and the data sources |

## The model in one picture

![Star schema: three fact tables sharing one month dimension](model/erd.png)

Read the diagram as: **dimensions say who, when and where; facts hold the numbers.** Full explanation in [docs/data-model.md](docs/data-model.md).

## How to run it

You need Python 3. From the project folder:

```powershell
python scripts/build_db.py
```

This builds `data/diesel_checks.db` (Git ignores it), loads the CSV files and runs every check. To redraw the diagram and charts you also need `pip install -r requirements.txt`, then `python scripts/make_erd.py` and `python scripts/make_charts.py`. The CSV files in `data/` are already included. To rebuild them from the cleaned files of diesel-freight-nz, run `python scripts/build_data.py path/to/diesel-freight-nz/data/clean`.

Database names: `data/diesel_checks.db` holds only the model in `data/*.csv` (one row per site per month, per month and per port). If you also load the raw daily traffic file into a database, give it another name, for example `data/daily_traffic.db`, so the two are never mixed. Git ignores both.

## What the checks found

| Check | File | Result on this data |
|---|---|---|
| Duplicate site-months | `sql/01_duplicates.sql` | 0 rows. One duplicate in the cleaned source (site 00200132, June 2025, split over two rows) was merged first, see decision 3 in the decisions log |
| Missing months inside a site's record | `sql/02_missing.sql` | 22 gaps across the sites. Reported, not filled in |
| Impossible values | `sql/03_impossible.sql` | 0 rows |
| Orphan keys and join safety | `sql/04_model_checks.sql` | 0 orphans. Row count 565 before and after the join |
| Sanity checks: mean against median, what a count counts, dates in range, fair ranking | `sql/06_sanity_checks.sql` | Median 897 against mean 1,157 heavy vehicles per day: a few very busy sites pull the average up. 565 rows, 17 sites, 35 months |
| What one row is | `sql/07_one_row.sql` | 565 rows and 565 site-month combinations: one row per site per month. In the daily NZTA file some readings repeat, see decision 14 |
| Extreme values | `sql/08_extremes.sql` | The 5 largest values are all site 00200166 (3,323 to 3,635 heavy vehicles per day). The 5 smallest are all site 03600014 (158 to 186) |
| Values far from the rest | `sql/09_far_values.sql` | 26 site-months above 2,814 heavy vehicles per day, all from site 00200166. Kept, see decision 12. No zero months |

## One answer from the model

Like for like (the 9 Bay of Plenty count sites with data in every month, January to October, in both years):

| Year | Sites | Heavy vehicles per day | Diesel, NZ cents per litre |
|---|---|---|---|
| 2025 | 9 | 1,250 | 188.9 |
| 2026 | 9 | 1,226 | 273.3 |

Diesel was about 45% dearer, and heavy traffic at these sites was about 2% lower. Counts are a sample of sites, so this says something about these sites, not all of New Zealand.

## Limits

- Traffic counts show change at count sites. They are not total traffic.
- The last months of the fuel and trade data are provisional and can be revised (shown hatched in chart 4).

## Licence

Code and documents: MIT, see `LICENSE`. Data keeps its publishers' licences (Creative Commons Attribution, with the credit and the changes we made) listed in [docs/data-sources.md](docs/data-sources.md).

Built by Gabriela Olivera, [gabrielaolivera.nz](https://gabrielaolivera.nz).
