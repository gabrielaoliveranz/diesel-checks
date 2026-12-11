# diesel-checks

Small SQL checks and a star-schema model that catch duplicate, missing and impossible readings in New Zealand diesel price, heavy traffic and port trade data.

![Diesel price index against heavy traffic, Bay of Plenty](charts/03_diesel_vs_traffic_index.png)

## What this is

A practice project from the Data Guide course. It is a small, checked slice of the bigger case study [diesel-freight-nz](https://github.com/gabrielaoliveranz/diesel-freight-nz) (a work in progress). Everything runs on your laptop with Python and SQLite.

It shows three habits that employers look for:

1. **Check the data before you trust it** (duplicates, gaps, impossible values).
2. **Model it so joins cannot lie** (a star schema with keys and clear relationships).
3. **Chart one message at a time**, with the chart type chosen for the question.

## What is inside

| Folder | What it holds |
|---|---|
| `data/` | The tables of the model as CSV files, plus the weekly diesel prices |
| `sql/` | The schema (`00`), four checks (`01` to `04`), one analysis query (`05`) and sanity checks (`06`) |
| `model/` | `erd.png`, the diagram of the star schema |
| `charts/` | Four charts, each titled with its message |
| `scripts/` | Python that rebuilds the data, the database, the diagram and the charts |
| `docs/` | The methodology, the data model explained, a data dictionary, the decision log and the data sources |

## The model in one picture

![Star schema: three fact tables sharing one month dimension](model/erd.png)

Read the diagram as: **dimensions say who, when and where; facts hold the numbers.** Full explanation in [docs/data-model.md](docs/data-model.md).

## How to run it

You need Python 3. From the project folder:

```powershell
python scripts/build_db.py
```

This builds `diesel_checks.db`, loads the CSV files and runs every check. To redraw the diagram and charts you also need `pip install -r requirements.txt`, then `python scripts/make_erd.py` and `python scripts/make_charts.py`. The CSV files in `data/` are already included. To rebuild them from the cleaned files of diesel-freight-nz, run `python scripts/build_data.py path/to/diesel-freight-nz/data/clean`.

## What the checks found

| Check | File | Result on this data |
|---|---|---|
| Duplicate site-months | `sql/01_duplicates.sql` | 0 rows. One duplicate in the cleaned source (site 200132, June 2025, split over two rows) was merged first, see the decision log |
| Missing months inside a site's record | `sql/02_missing.sql` | 22 gaps across the sites. Reported, not filled in |
| Impossible values | `sql/03_impossible.sql` | 0 rows |
| Orphan keys and join safety | `sql/04_model_checks.sql` | 0 orphans. Row count 565 before and after the join |
| Sanity checks: mean against median, what a count counts, dates in range, fair ranking | `sql/06_sanity_checks.sql` | Median 897 against mean 1,157 heavy vehicles per day: a few very busy sites pull the average up. 565 rows, 17 sites, 35 months |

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
- The NZTA licence is being confirmed. Do not reuse the traffic data commercially until that is settled. See [docs/data-sources.md](docs/data-sources.md).

## Licence

Code and documents: MIT, see `LICENSE`. Data keeps its publishers' licences, listed in [docs/data-sources.md](docs/data-sources.md).

Built by Gabriela Olivera, [gabrielaolivera.nz](https://gabrielaolivera.nz).
