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
| 12 | Keep the 26 site-months above the upper limit of 2,814 heavy vehicles per day (Q3 + 1.5 x IQR, quartiles worked out with the inclusive method). All 26 come from one site, 00200166 | One very busy site, not a mistake: its 35 monthly figures run from 2,392 to 3,635 per day and every other site stays below the limit. Nothing was deleted. See `sql/09_far_values.sql` |
| 13 | Keep the 5 zero readings in the daily NZTA file used in lesson 2.1 (heavy vehicles, Bay of Plenty, 1 January to 31 March 2026): site 00210180 lane 2 on 20 and 21 January, and site 02900019 lane 3, direction 2, on 23, 24 and 25 January. Do not fill or delete them. Open question: real zeros, a closed lane or a sensor that was off? | A zero is not far from the rest, but it may be a gap in the data. The monthly table has no zero month (the smallest value is 158.26 per day). Idea to check: look for road works or closures on those dates |
| 14 | Readings repeat in that daily file: 5,948 rows hold only 3,334 different site, lane, direction and date combinations, with the same value but a different OBJECTID. They were not removed there, and why the source repeats them is an open question. Do not quote a total of trafficCount from that file | Adding the repeats gives 3,051,889 against 1,719,304 when each reading counts once, about 1.8 times too much. Check on this model: for the three busiest sites in January to March 2026 the monthly tables give 2,939, 2,388 and 2,185 heavy vehicles per day, the same as counting each reading once, so the monthly figures do not count the repeats twice. See `sql/07_one_row.sql` |
