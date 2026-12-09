"""Draws the four charts in charts/. One message per chart, titled with that message.
Colours: navy + sky blue + one orange accent, readable for colour-vision difficulties."""
import pandas as pd, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, matplotlib.dates as mdates
INK, NAVY, SKY, ORANGE, MUTED, GRID = "#0A1217", "#1A4A82", "#4FC3FF", "#C2410C", "#4A5055", "#D9DDE0"
plt.rcParams.update({"font.family": "DejaVu Sans", "axes.edgecolor": INK, "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK, "figure.dpi": 150})
dm = pd.read_csv("data/dim_month.csv", parse_dates=["month_key"])
dd = pd.read_csv("data/fact_diesel_month.csv", parse_dates=["month_key"])
tr = pd.read_csv("data/fact_traffic_month.csv", dtype={"site_reference": str}, parse_dates=["month_key"])
tp = pd.read_csv("data/fact_trade_port_month.csv", parse_dates=["month_key"])
pt = pd.read_csv("data/dim_port.csv")
SRC = "Sources: MBIE weekly fuel prices (CC BY 4.0), NZTA TMS traffic counts, Stats NZ overseas merchandise trade (CC BY 4.0). Shortened for learning."
def frame(ax, title, sub, ylab=None, dates=True):
    if dates: ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %y")); ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=(1, 4, 7, 10)))
    ax.set_title(title, loc="left", fontsize=15, weight="bold", color=INK, pad=26)
    ax.text(0, 1.03, sub, transform=ax.transAxes, fontsize=10.5, color=MUTED)
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.grid(axis="y", color=GRID, lw=0.8); ax.set_axisbelow(True)
    if ylab: ax.set_ylabel(ylab, fontsize=10.5)
def done(fig, name):
    fig.text(0.01, 0.005, SRC, fontsize=7.5, color=MUTED); fig.savefig(f"charts/{name}.png", bbox_inches="tight", facecolor="white"); plt.close(fig)

# 1. Line: a trend over time -> a line chart
fig, ax = plt.subplots(figsize=(9, 4.8))
ax.plot(dd.month_key, dd.retail_price_cl, color=NAVY, lw=2.6)
shock = dm[dm.phase == "Shock period"].month_key.min()
ax.axvspan(shock, dd.month_key.max(), color=SKY, alpha=0.18, lw=0); ax.text(shock, 158, "  Shock period", color=NAVY, fontsize=10, weight="bold", va="bottom")
first, last = dd.iloc[0], dd.iloc[-1]
for r, dx in ((first, 0), (last, 0)):
    ax.scatter(r.month_key, r.retail_price_cl, color=ORANGE, zorder=5, s=36)
    ax.annotate(f"{r.retail_price_cl:.0f} c/L", (r.month_key, r.retail_price_cl), textcoords="offset points", xytext=(8, 12) if r is first else (-12, -34), ha="left" if r is first else "right", fontsize=10.5, weight="bold", color=ORANGE)
frame(ax, "Diesel at the pump rose sharply in 2026", "Monthly average retail price, NZ cents per litre", "NZ cents per litre"); ax.set_ylim(150, None)
done(fig, "01_diesel_price_trend")

# 2. Ranking: compare sites -> sorted horizontal bars
last12 = tr[tr.month_key >= "2025-12-01"]; keep = last12.groupby("site_reference").month_key.nunique(); keep = keep[keep >= 9].index
s = last12[last12.site_reference.isin(keep)].groupby("site_reference").avg_daily_heavy.mean().sort_values()
fig, ax = plt.subplots(figsize=(9, 5.2))
bars = ax.barh(s.index, s.values, color=[ORANGE if v == s.max() else NAVY for v in s.values], height=0.7)
for b, v in zip(bars, s.values): ax.text(v + 12, b.get_y() + b.get_height() / 2, f"{v:,.0f}", va="center", fontsize=10, color=INK)
frame(ax, f"One site carries the most heavy vehicles: site {s.idxmax()}", "Average heavy vehicles per day, Dec 2025 to Nov 2026, count sites with 9+ months of data", None, dates=False)
ax.grid(axis="y", visible=False); ax.grid(axis="x", color=GRID, lw=0.8); ax.set_xlabel("Heavy vehicles per day (average)", fontsize=10.5); ax.set_ylabel("Site reference (text code)", fontsize=10.5)
done(fig, "02_sites_ranked")

# 3. Two measures, one scale: index both to Jan 2024 = 100, like-for-like sites only
full = tr.groupby("site_reference").month_key.nunique(); full = full[full == tr.month_key.nunique()].index
lf = tr[tr.site_reference.isin(full)].groupby("month_key").avg_daily_heavy.mean()
d = dd.set_index("month_key").retail_price_cl; both = pd.concat([d / d.iloc[0] * 100, lf / lf.iloc[0] * 100], axis=1, keys=["diesel", "traffic"]).dropna()
fig, ax = plt.subplots(figsize=(9, 4.8))
ax.plot(both.index, both.diesel, color=ORANGE, lw=2.6); ax.plot(both.index, both.traffic, color=NAVY, lw=2.6)
ax.text(both.index[-1], both.diesel.iloc[-1], f"  Diesel price {both.diesel.iloc[-1]:.0f}", color=ORANGE, weight="bold", va="center", fontsize=10.5)
ax.text(both.index[-1], both.traffic.iloc[-1], f"  Heavy traffic {both.traffic.iloc[-1]:.0f}", color=NAVY, weight="bold", va="center", fontsize=10.5)
ax.axhline(100, color=MUTED, lw=1, ls="--"); ax.set_xlim(None, both.index[-1] + pd.Timedelta(days=140))
frame(ax, f"Diesel peaked {both.diesel.max()-100:.0f}% above Jan 2024; heavy traffic stayed in its usual range", f"Index, Jan 2024 = 100. Traffic uses the {len(full)} Bay of Plenty sites with data in every month", "Index (Jan 2024 = 100)")
done(fig, "03_diesel_vs_traffic_index")

# 4. Bars over time with provisional months hatched
x = tp[(tp.port_key == pt.loc[pt.port_name == "Tauranga Seaport", "port_key"].iloc[0]) & (tp.flow == "Imports")].sort_values("month_key")
fig, ax = plt.subplots(figsize=(9, 4.8))
for _, r in x.iterrows():
    ax.bar(r.month_key, r.value_nzd / 1e6, width=22, color=SKY if r.status == "Provisional" else NAVY, hatch="//" if r.status == "Provisional" else None, edgecolor=NAVY, lw=0.8)
frame(ax, "Tauranga Seaport import value, month by month", "Value of imports in NZ$ million. Hatched bars are provisional and may be revised", "NZ$ million")
done(fig, "04_tauranga_imports")
print("charts done", len(full), "like-for-like sites")
