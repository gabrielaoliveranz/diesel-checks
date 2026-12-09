"""Draws model/erd.png: the star schema with crow's foot notation."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

INK, NAVY, SKY, PAPER, MUTED = "#0A1217", "#1A4A82", "#DCEAF8", "#FFFFFF", "#4A5055"
T = {  # name: (x, y, kind, [(column, tag)])
 "fact_traffic_month": (30, 30, "fact", [("site_reference", "PK FK"), ("month_key", "PK FK"), ("heavy_total", ""), ("days_with_data", ""), ("avg_daily_heavy", "")]),
 "dim_month": (440, 30, "dim", [("month_key", "PK"), ("year", ""), ("quarter", ""), ("month_label", ""), ("phase", ""), ("in_comparison", "")]),
 "fact_trade_port_month": (850, 30, "fact", [("month_key", "PK FK"), ("port_key", "PK FK"), ("flow", "PK"), ("value_nzd", ""), ("gross_weight", ""), ("status", "")]),
 "dim_site": (30, 330, "dim", [("site_reference", "PK"), ("region", "")]),
 "fact_diesel_month": (440, 330, "fact", [("month_key", "PK FK"), ("retail_price_cl", ""), ("retail_peak_cl", ""), ("importer_cost_cl", ""), ("status", "")]),
 "dim_port": (850, 330, "dim", [("port_key", "PK"), ("port_name", "")]),
}
W, RH, HH = 300, 26, 34
def box(n):
    x, y, k, cols = T[n]; return x, y, W, HH + RH * len(cols)
fig, ax = plt.subplots(figsize=(14, 8.4), dpi=150)
ax.set_xlim(0, 1180); ax.set_ylim(585, 0); ax.axis("off"); fig.patch.set_facecolor(PAPER)
for n, (x, y, k, cols) in T.items():
    _, _, w, h = box(n)
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=8", fc=PAPER, ec=INK, lw=1.6, zorder=2))
    ax.add_patch(FancyBboxPatch((x, y), w, HH, boxstyle="round,pad=0,rounding_size=8", fc=NAVY if k == "fact" else SKY, ec=INK, lw=1.6, zorder=3))
    ax.text(x + 14, y + HH / 2, n, va="center", ha="left", fontsize=11.5, weight="bold", family="DejaVu Sans Mono", color=PAPER if k == "fact" else INK, zorder=4)
    for i, (c, tag) in enumerate(cols):
        yy = y + HH + RH * i + RH / 2
        ax.text(x + 14, yy, c, va="center", fontsize=10.5, family="DejaVu Sans Mono", color=INK, zorder=4)
        if tag: ax.text(x + w - 12, yy, tag, va="center", ha="right", fontsize=9.5, weight="bold", color=NAVY, zorder=4)
def one(x, y, d):   # two bars = exactly one
    for off in (14, 22): ax.plot([x + d * off] * 2, [y - 8, y + 8], color=INK, lw=1.6, zorder=5)
def many(x, y, d):  # crow's foot
    ax.plot([x, x + d * 18], [y, y - 9], color=INK, lw=1.6, zorder=5); ax.plot([x, x + d * 18], [y, y + 9], color=INK, lw=1.6, zorder=5)
    ax.plot([x, x + d * 18], [y, y], color=INK, lw=1.6, zorder=5)
def link(a_pt, b_pt, horiz, label):
    (ax1, ay1), (bx1, by1) = a_pt, b_pt
    ax.plot([ax1, bx1], [ay1, by1], color=INK, lw=1.6, zorder=1)
    d1, d2 = ((1, -1) if horiz else (1, -1)) if False else (None, None)
# fact_traffic (many) <- dim_month (one): horizontal at y = 90
ax.plot([330, 440], [95, 95], color=INK, lw=1.6, zorder=1); many(330, 95, 1); one(440, 95, -1)
ax.text(385, 80, "many to one", ha="center", fontsize=9.5, color=MUTED)
# dim_month (one) -> fact_trade (many)
ax.plot([740, 850], [95, 95], color=INK, lw=1.6, zorder=1); one(740, 95, 1); many(850, 95, -1)
ax.text(795, 80, "one to many", ha="center", fontsize=9.5, color=MUTED)
# dim_site (one) above? dim_site below fact_traffic: vertical at x = 180
fy = box("fact_traffic_month"); y0 = fy[1] + fy[3]
ax.plot([180, 180], [y0, 330], color=INK, lw=1.6, zorder=1)
ax.plot([172, 188], [y0 + 14, y0 + 14], color=INK, lw=0); 
# many end at fact (top), one end at dim_site (bottom)
ax.plot([180, 171], [y0 + 18, y0], color=INK, lw=1.6, zorder=5); ax.plot([180, 189], [y0 + 18, y0], color=INK, lw=1.6, zorder=5)
for off in (300 - 14, 300 - 22): ax.plot([172, 188], [off + 30 - 30 + 0, off + 30 - 30 + 0], lw=0)
for yy in (318, 310): ax.plot([172, 188], [yy, yy], color=INK, lw=1.6, zorder=5)
ax.text(192, 255, "one site, many monthly rows", fontsize=9.5, color=MUTED)
# dim_month (one) -> fact_diesel (one): vertical at x = 590
dm = box("dim_month"); y1 = dm[1] + dm[3]
ax.plot([590, 590], [y1, 330], color=INK, lw=1.6, zorder=1)
for yy in (y1 + 10, y1 + 18): ax.plot([582, 598], [yy, yy], color=INK, lw=1.6, zorder=5)
for yy in (318, 310): ax.plot([582, 598], [yy, yy], color=INK, lw=1.6, zorder=5)
ax.text(602, 285, "one to one", fontsize=9.5, color=MUTED)
# dim_port (one) below fact_trade (many)
ft = box("fact_trade_port_month"); y2 = ft[1] + ft[3]
ax.plot([1000, 1000], [y2, 330], color=INK, lw=1.6, zorder=1)
ax.plot([1000, 991], [y2 + 18, y2], color=INK, lw=1.6, zorder=5); ax.plot([1000, 1009], [y2 + 18, y2], color=INK, lw=1.6, zorder=5)
for yy in (318, 310): ax.plot([992, 1008], [yy, yy], color=INK, lw=1.6, zorder=5)
ax.text(1012, 255, "one port, many rows", fontsize=9.5, color=MUTED)
# legend
ax.add_patch(FancyBboxPatch((30, 532), 16, 16, boxstyle="round,pad=0,rounding_size=3", fc=NAVY, ec=INK)); ax.text(54, 541, "fact table: the numbers (one row per site-month, month or port-month)", va="center", fontsize=10, color=INK)
ax.add_patch(FancyBboxPatch((690, 532), 16, 16, boxstyle="round,pad=0,rounding_size=3", fc=SKY, ec=INK)); ax.text(714, 541, "dimension table: who, when, where", va="center", fontsize=10, color=INK)
ax.text(30, 572, "PK = primary key (identifies a row).  FK = foreign key (must match a key in another table).  dim_month is shared by all three fact tables. Main columns shown.", fontsize=9.5, color=MUTED)
plt.savefig("model/erd.png", bbox_inches="tight", facecolor=PAPER); print("ok")
