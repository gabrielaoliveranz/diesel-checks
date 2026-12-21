"""Builds the small star-schema tables in data/ from the cleaned files of the
diesel-freight-nz project. Run once; the results are committed."""
import pandas as pd, sys
SRC = sys.argv[1]
iso = lambda s: pd.to_datetime(s, format="%d/%m/%Y").dt.strftime("%Y-%m-%d")

cal = pd.read_csv(f"{SRC}/calendar_month.csv")
dim_month = pd.DataFrame({"month_key": iso(cal.month), "year": cal.year, "quarter": cal.quarter,
    "month_label": cal.month_label, "phase": cal.phase,
    "in_comparison": cal.in_comparison, "method_note": cal.mbie_method_note.fillna("")})

t = pd.read_csv(f"{SRC}/tms_heavy_site_month.csv")
t = t[t.region == "Bay of Plenty"].copy()
t["month_key"] = iso(t.month)
n = t.groupby("site").month_key.nunique()
keep = n[n >= 20].index                      # sites with a long, steady record
t = t[t.site.isin(keep)]
t["site_reference"] = t.site.astype(str).str.zfill(8)   # NZTA codes have 8 characters, e.g. 00200166
dim_site = (t[["site_reference", "region"]].drop_duplicates().sort_values("site_reference"))
# The cleaned file can split one site-month over two rows (e.g. a site count under two
# descriptions). Grain is one row per site per month, so add the parts together.
fact_traffic = (t.groupby(["site_reference", "month_key"], as_index=False)
                 .agg(heavy_total=("heavy_total", "sum"), days_with_data=("days_with_data", "sum")))
fact_traffic["avg_daily_heavy"] = (fact_traffic.heavy_total / fact_traffic.days_with_data).round(2)
assert (fact_traffic.days_with_data <= 31).all()
fact_traffic = fact_traffic.sort_values(["site_reference", "month_key"])

d = pd.read_csv(f"{SRC}/diesel_monthly.csv")
fact_diesel = pd.DataFrame({"month_key": iso(d.month), "weeks": d.weeks, "retail_price_cl": d.retail_price_cl,
    "retail_peak_cl": d.retail_peak_cl, "importer_cost_cl": d.importer_cost_cl,
    "importer_margin_cl": d.importer_margin_cl, "status": d.status})

p = pd.read_csv(f"{SRC}/trade_port_month.csv")
ports = ["Tauranga Seaport", "Auckland Seaport", "Napier", "Wellington Seaport", "Christchurch Seaport (Lyttelton)"]
p = p[p.port.isin(ports)].copy(); p["month_key"] = iso(p.month)
dim_port = pd.DataFrame({"port_key": range(1, len(ports) + 1), "port_name": ports})
p = p.merge(dim_port, left_on="port", right_on="port_name")
fact_trade = p[["month_key", "port_key", "flow", "status", "value_nzd", "gross_weight", "lines"]] \
    .sort_values(["port_key", "flow", "month_key"])

w = pd.read_csv(f"{SRC}/diesel_weekly.csv")
w["week_ending"] = iso(w.week_ending)
w = w[["week_ending", "Week", "retail_price_cl", "status"]].rename(columns={"Week": "week_label"})

for name, df in dict(dim_month=dim_month, dim_site=dim_site, dim_port=dim_port, fact_traffic_month=fact_traffic,
                     fact_diesel_month=fact_diesel, fact_trade_port_month=fact_trade, diesel_weekly=w).items():
    df.to_csv(f"data/{name}.csv", index=False); print(name, len(df))
