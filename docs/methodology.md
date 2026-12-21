# Methodology

How the answer in this project was reached, in the order the work was done. Each choice that changes a number is in the [decisions log](decisions.md). The columns are in the [data dictionary](data-dictionary.md).

## The question

Heavy traffic at Bay of Plenty count sites: did it change between 2025 and 2026, while the diesel price changed? The question is about change at the same sites over the same months. It does not ask what caused the change.

## Steps

| Step | What was done | Where to look |
|---|---|---|
| 1. Get the data | Three public sources: weekly diesel prices (MBIE), heavy-vehicle counts at count sites (NZTA) and imports and exports by port (Stats NZ) | [data-sources.md](data-sources.md) |
| 2. Narrow it down | Bay of Plenty sites only, and only sites with at least 20 months of data | Decisions 1 and 2 |
| 3. Fix the grain | One row per site per month. A site-month that appeared twice was merged, not kept twice | Decision 3 |
| 4. Match the time scale | Diesel is weekly and traffic is monthly, so the weekly prices were averaged to one row per month | Decisions 5 and 6 |
| 5. Build the model | A star schema: dimensions say who, when and where, facts hold the numbers | [data-model.md](data-model.md), `model/erd.png` |
| 6. Check before trusting | Duplicates, gaps, impossible values, orphan keys, sanity checks, what one row is, extremes and values far from the rest | `sql/01` to `sql/04`, `sql/06` to `sql/09`, decisions 12 to 14 |
| 7. Answer the question | A like-for-like comparison: only sites with data in every month, January to October, in both years | `sql/05_analysis.sql`, decision 7 |
| 8. Chart it | One message per chart, direct labels, a colour-blind safe pair of colours | `charts/`, decision 10 |

## What the checks found

- No duplicate site-months and no impossible values after the merge in step 3.
- 22 missing site-months. They were listed and left empty, not filled in (decision 4).
- No orphan keys. The row count was 565 before and after the join.
- The median is 897 heavy vehicles per day and the mean is 1,157, so a few very busy sites pull the average up.
- One row is one site in one month (565 rows, 565 combinations). In the daily NZTA file some readings repeat, so no total is quoted from it (decision 14).
- 26 site-months, all from site 00200166, are far from the rest. They were kept because they are real (decision 12).

## The answer, and how far to trust it

For the 9 sites with data in every month, diesel was about 45% dearer in 2026 than in 2025, and heavy traffic was about 2% lower. That is a sample of count sites. It says something about these sites, not about all of New Zealand, and two years show a pattern, not a cause.

## What could still be wrong

- The last months of the fuel and trade data are provisional and can be revised.
- Traffic counts show change at count sites. They are not total traffic.
