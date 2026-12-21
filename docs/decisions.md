# Decisions log

Every choice that changes a number is written down here, with the reason.

| # | Decision | Why |
|---|---|---|
| 1 | Keep Bay of Plenty traffic sites only | Keeps the practice project small and local. The full national set is in diesel-freight-nz |
| 2 | Keep sites with at least 20 months of data | Sites with a few scattered months cannot be compared over time |
| 3 | Merge a split site-month: site 00200132, June 2025 appeared twice (6 days and 1 day). Totals and days were added, and the daily average recalculated (716.36 per day) | Grain is one row per site per month. Keeping both rows would count the site twice in joins |
| 4 | Do not fill the 22 missing site-months | Inventing readings would hide a real gap. The gaps are listed by `sql/02_missing.sql` |
| 5 | Monthly diesel price is the mean of the weekly prices | MBIE publishes weekly. The traffic is monthly. One row per month joins cleanly |
| 6 | A month is Provisional if any week in it is provisional | The safest label: the number can still change |
| 7 | Compare only sites with data in every month (like for like) | Comparing different sites in different months mixes up place and time |
| 8 | Trade: five seaports only (Tauranga, Auckland, Napier, Wellington, Lyttelton) | Enough to compare, small enough to read |
| 9 | Site codes stored as text, with all 8 characters (for example 00200166) | They are labels. Numbers lose leading zeros and invite meaningless sums |
| 10 | Charts: one message per chart, direct labels, a colour-blind safe pair (navy and orange) | Readers should not need a legend or a decoder |
| 11 | Per-day figures are total vehicles divided by total days, not an average of monthly averages | Months have different numbers of days. Averaging averages gives a short month the same weight as a full one |
