"""Regenerate every chart used in the README from data/zomato_data.csv.

Run from the repository root:  python src/generate_charts.py
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "images"
OUT.mkdir(exist_ok=True)

RED, GREY, DARK = "#E23744", "#C9CCD1", "#1C1C1C"
plt.rcParams.update({
    "figure.dpi": 150, "savefig.dpi": 150, "savefig.bbox": "tight",
    "font.family": "DejaVu Sans", "axes.spines.top": False,
    "axes.spines.right": False, "axes.edgecolor": "#888", "axes.titleweight": "bold",
    "axes.titlesize": 13, "axes.titlelocation": "left", "text.color": DARK,
    "axes.labelcolor": DARK, "xtick.color": DARK, "ytick.color": DARK,
})

# ---------- load & clean (same steps as the notebook) ----------
df = pd.read_csv(ROOT / "data" / "zomato_data.csv")
df.columns = [c.lower() for c in df.columns]
df = df.rename(columns={"approx_cost(for two people)": "approx_cost"})
df["rate"] = df["rate"].astype(str).str.split("/").str[0].astype(float)
TYPE = "listed_in(type)"
df[TYPE] = df[TYPE].replace({"other": "Other"})


def bars(series, title, fname, fmt="{:,.0f}", highlight="Dining", xlabel=None, horizontal=False):
    series = series.sort_values(ascending=horizontal)
    colors = [RED if k == highlight else GREY for k in series.index]
    fig, ax = plt.subplots(figsize=(7, 4))
    if horizontal:
        ax.barh(series.index, series.values, color=colors)
        for y, v in enumerate(series.values):
            ax.text(v + series.max() * 0.01, y, fmt.format(v), va="center")
        ax.set_xlim(0, series.max() * 1.15)
    else:
        ax.bar(series.index, series.values, color=colors, width=0.6)
        for x, v in enumerate(series.values):
            ax.text(x, v + series.max() * 0.015, fmt.format(v), ha="center")
        ax.set_ylim(0, series.max() * 1.12)
    ax.set_title(title)
    if xlabel:
        (ax.set_xlabel if horizontal else ax.set_ylabel)(xlabel)
    fig.savefig(OUT / fname)
    plt.close(fig)


# Q1 votes by type
bars(df.groupby(TYPE)["votes"].sum().sort_values(ascending=False),
     "Dining draws the most votes of any restaurant type", "q1_votes_by_type.png")
# Q2 table booking
tb = df["book_table"].value_counts()
fig, ax = plt.subplots(figsize=(7, 2.6))
vals = [tb.get("No", 0), tb.get("Yes", 0)]
ax.barh(["No table booking", "Table booking"], vals, color=[GREY, RED])
for y, v in enumerate(vals):
    ax.text(v + 2, y, f"{v} ({v / len(df):.1%})", va="center")
ax.set_xlim(0, 170)
ax.set_title("Only a small share of restaurants offer table booking")
fig.savefig(OUT / "q2_table_booking.png"); plt.close(fig)
# Q3 top 5 by votes
top = df.nlargest(5, "votes").reset_index(drop=True)
labels = [f"{n} ({t})" for n, t in zip(top["restaurant name"], top[TYPE])]
fig, ax = plt.subplots(figsize=(7.5, 3.8))
ax.barh(labels[::-1], top["votes"][::-1], color=[GREY, GREY, GREY, RED, RED])
for y, v in enumerate(top["votes"][::-1]):
    ax.text(v + 60, y, f"{v:,}", va="center")
ax.set_xlim(0, top["votes"].max() * 1.15)
ax.set_title("Top 5 restaurants by votes")
fig.savefig(OUT / "q3_top5_votes.png"); plt.close(fig)
# Q4 rating vs votes
r = df["rate"].corr(df["votes"])
fig, ax = plt.subplots(figsize=(7, 4.2))
ax.scatter(df["rate"], df["votes"], color=RED, alpha=0.7, edgecolor="white", s=45)
ax.set_xlabel("Rating"); ax.set_ylabel("Votes")
ax.set_title(f"Higher ratings go with more votes, loosely (r = {r:.2f})")
fig.savefig(OUT / "q4_rating_vs_votes.png"); plt.close(fig)
# Q5 avg rating
bars(df.groupby(TYPE)["rate"].mean(), "Dining has the lowest average rating",
     "q5_avg_rating_by_type.png", fmt="{:.2f}", xlabel="Average rating (out of 5)")
# Q6 count by type
bars(df[TYPE].value_counts(), "Dining is by far the most common restaurant type",
     "q6_restaurants_by_type.png", xlabel="Number of restaurants")
# Q7 histogram
fig, ax = plt.subplots(figsize=(7, 4))
counts, edges = np.histogram(df["rate"], bins=10)
cols = [RED if (lo >= 3.19 and hi <= 4.21) else GREY for lo, hi in zip(edges[:-1], edges[1:])]
ax.bar(edges[:-1], counts, width=np.diff(edges), align="edge", color=cols, edgecolor="white")
for lo, w, c in zip(edges[:-1], np.diff(edges), counts):
    ax.text(lo + w / 2, c + 0.4, int(c), ha="center")
ax.set_xlabel("Rating"); ax.set_ylabel("Restaurants")
ax.set_title("Most restaurants are rated between 3.2 and 4.2")
fig.savefig(OUT / "q7_rating_distribution.png"); plt.close(fig)
# Q8 avg cost
bars(df.groupby(TYPE)["approx_cost"].mean().sort_values(ascending=False),
     "Buffet is the dearest type, Dining the cheapest", "q8_avg_cost_by_type.png",
     xlabel="Average approx. cost for two")
# Q9 boxplot
fig, ax = plt.subplots(figsize=(6, 4.2))
data = [df.loc[df["online_order"] == k, "rate"] for k in ("Yes", "No")]
bp = ax.boxplot(data, tick_labels=["Online ordering", "No online ordering"], patch_artist=True,
                medianprops={"color": DARK, "linewidth": 2})
for patch, c in zip(bp["boxes"], (RED, GREY)):
    patch.set_facecolor(c)
ax.set_ylabel("Rating"); ax.set_title("Online-ordering restaurants rate higher")
fig.savefig(OUT / "q9_rating_by_online_order.png"); plt.close(fig)
# Q10 ordering mode by type
ct = pd.crosstab(df[TYPE], df["online_order"]).loc[["Dining", "Cafes", "Other", "Buffet"]]
fig, ax = plt.subplots(figsize=(7, 4)); x = np.arange(len(ct)); w = 0.36
b1 = ax.bar(x - w / 2, ct["No"], w, color=GREY, label="Offline only")
b2 = ax.bar(x + w / 2, ct["Yes"], w, color=RED, label="Online ordering")
ax.bar_label(b1); ax.bar_label(b2)
ax.set_xticks(x, ct.index); ax.set_ylabel("Restaurants"); ax.legend(frameon=False)
ax.set_title("Dining is the only type that leans offline")
fig.savefig(OUT / "q10_order_mode_by_type.png"); plt.close(fig)

print("saved", len(list(OUT.glob("*.png"))), "charts to", OUT)
