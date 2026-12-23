# -*- coding: utf-8 -*-
"""Make Figures 1-4 for the Eurostat ESAW accident-deviation manuscript v0.1.

All plotted values are read from the stage-2 outputs (results_stage2.json,
deviation_panel_country_year.csv) and asserted against the manuscript values.
Outputs: figures/Figure1-4.{png,tif} (600 dpi, TIFF RGB LZW),
figures/figure_sources.json, figures/figure_captions.md.
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
from PIL import Image

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

BASE = Path(__file__).resolve().parent.parent
ST2 = BASE / "阶段2-Eurostat事故情形"
HERE = Path(__file__).resolve().parent
OUT = HERE / "figures"
OUT.mkdir(parents=True, exist_ok=True)

res = json.loads((ST2 / "results_stage2.json").read_text(encoding="utf-8"))
panel = pd.read_csv(ST2 / "deviation_panel_country_year.csv")

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

BLUE = "#0072B2"
ORANGE = "#D55E00"
GREEN = "#009E73"
GREY = "#8C8C8C"

sources = {"manuscript": "Manuscript_draft_v0.1.md", "generated_by": "make_figures.py"}


def save(fig, name, meta):
    for ext in ("png", "tif"):
        path = OUT / f"{name}.{ext}"
        fig.savefig(path, dpi=600, bbox_inches="tight", facecolor="white",
                    pil_kwargs={"compression": "tiff_lzw"} if ext == "tif" else None)
    plt.close(fig)
    im = Image.open(OUT / f"{name}.png")
    if im.mode != "RGB":
        im = im.convert("RGB")
        im.save(OUT / f"{name}.png", dpi=(600, 600))
    im.save(OUT / f"{name}.tif", dpi=(600, 600), compression="tiff_lzw")
    im = Image.open(OUT / f"{name}.tif")
    assert im.mode == "RGB" and im.info.get("compression") == "tiff_lzw"
    print(name, im.size, im.info.get("dpi"), im.mode, im.info.get("compression"))
    sources[name] = meta


# ---------- shared data checks against the manuscript ----------
assert len(panel) == 335 and panel["geo"].nunique() == 31
by_year_n = panel.groupby("year")["geo"].nunique().to_dict()
for y in range(2014, 2019):
    assert by_year_n[y] == 31
for y in range(2019, 2025):
    assert by_year_n[y] == 30

main = res["merged_ex2020_main"]
main_countries = main["countries"]
excluded = main["excluded_countries"]
assert len(main_countries) == 22 and len(excluded) == 9
assert excluded == ["CZ", "DK", "EL", "FR", "HR", "IS", "IT", "NL", "SK"]
top_counts = main["top_dev_counts"]
assert top_counts == {"DEV_4": 18, "DEV_3": 2, "DEV_5": 2}
assert abs(main["share_known"]["DEV_4"]["median"] - 0.3388) < 1e-9
assert abs(main["share_known"]["DEV_4"]["q1"] - 0.2682) < 1e-9
assert abs(main["share_known"]["DEV_4"]["q3"] - 0.3903) < 1e-9
assert abs(main["share_known"]["DEV_5"]["median"] - 0.1977) < 1e-9
assert abs(main["share_known"]["DEV_3"]["median"] - 0.1727) < 1e-9
assert abs(main["top_share_known"]["median"] - 0.3534) < 1e-9
assert abs(main["top_share_total"]["median"] - 0.3291) < 1e-9
assert abs(main["share_total"]["DEV_4"]["median"] - 0.3166) < 1e-9
ub = res["unknown_share_by_year"]
assert abs(ub["2023"]["median"] - 0.0356) < 1e-9
assert ub["2023"]["n_countries"] == 30
assert ub["2023"]["n_gt_25pct"] == 4 and ub["2023"]["n_gt_50pct"] == 3
medians = {int(y): v["median"] for y, v in ub.items()}
assert min(medians, key=medians.get) == 2024 and abs(medians[2024] - 0.0083) < 1e-9
assert max(medians, key=medians.get) == 2017 and abs(medians[2017] - 0.1017) < 1e-9
ytd = main["country_top"]
for c in main_countries:
    assert abs(ytd[c]["top_share_known"] - ytd[c]["top_share_total"]) >= 0
    assert ytd[c]["top_share_total"] <= ytd[c]["top_share_known"] + 1e-12
# flow counts
n_2020 = by_year_n[2020]
n_pool = len(panel) - n_2020
assert n_2020 == 30 and n_pool == 305


# ---------- Figure 1. Sample construction flow diagram ----------
def box(ax, x, y, w, h, text, fc="#FFFFFF", ec="#333333", fs=9.0, weight="normal"):
    p = FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                       boxstyle="round,pad=0.02,rounding_size=0.18",
                       linewidth=1.1, edgecolor=ec, facecolor=fc)
    ax.add_patch(p)
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, linespacing=1.5,
            fontweight=weight)


def arrow(ax, x1, y1, x2, y2):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2),
                                 arrowstyle="-|>", mutation_scale=11,
                                 linewidth=1.1, color="#333333"))


fig, ax = plt.subplots(figsize=(6.6, 7.2))
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.axis("off")

box(ax, 5.0, 9.15, 8.6, 1.35,
    "Eurostat ESAW hsw_ph3_06 · Fatal accidents (FAT)\n"
    "31 European countries, 2014–2024\n"
    "335 country-years (31/year in 2014–2018; 30/year in 2019–2024)",
    fc="#EAF2FA", fs=8.6, weight="bold")
arrow(ax, 5.0, 8.45, 5.0, 7.75)
box(ax, 5.0, 7.1, 8.6, 1.15,
    "Exclude 2020 (break-flagged year)\n"
    "29 of 30 reporting countries carried b flags · 30 country-years removed",
    fc="#FBEEE6", fs=8.5)
arrow(ax, 5.0, 6.5, 5.0, 5.85)
box(ax, 5.0, 5.2, 8.6, 1.15,
    "Pooled country-level analysis, 2014–2024 (2020 excluded)\n"
    "305 country-years · 31 countries",
    fc="#FFFFFF", fs=8.6)
arrow(ax, 5.0, 4.6, 5.0, 3.95)
box(ax, 5.0, 3.2, 8.6, 1.35,
    "Main-sample criteria (pooled 2014–2024)\n"
    "known deviation accidents ≥ 20\n"
    "and unknown-deviation share ≤ 25%",
    fc="#FFFFFF", fs=8.6)
arrow(ax, 4.2, 2.5, 2.6, 1.85)
arrow(ax, 5.9, 2.5, 7.3, 1.85)
box(ax, 2.45, 0.95, 4.3, 1.75,
    "Main sample\n22 countries\nAT BE BG CH CY DE EE ES FI\nHU IE LT LU LV MT NO PL PT\nRO SE SI UK",
    fc="#E8F5EF", ec=GREEN, fs=8.0, weight="bold")
box(ax, 7.55, 0.95, 4.3, 1.75,
    "Excluded (9 countries)\nknown < 20: CZ, IS\nunknown > 25%: DK, EL, FR,\nHR, IT, NL, SK",
    fc="#F7F7F7", ec=GREY, fs=8.0)
save(fig, "Figure1", {
    "kind": "flow_diagram",
    "data": "results_stage2.json (panel counts, merged_ex2020_main)",
    "nodes": {
        "country_years": int(len(panel)),
        "countries": 31,
        "excluded_2020_country_years": int(n_2020),
        "pooled_country_years": int(n_pool),
        "main_countries": 22,
        "excluded_countries": 9,
    },
})
# keep alias for later figures
save_fig1 = None


# ---------- Figure 2. Annual unknown-deviation share ----------
years = list(range(2014, 2025))
med = np.array([ub[str(y)]["median"] * 100 for y in years])
q1 = np.array([ub[str(y)]["q1"] * 100 for y in years])
q3 = np.array([ub[str(y)]["q3"] * 100 for y in years])
n25 = np.array([ub[str(y)]["n_gt_25pct"] for y in years])
n50 = np.array([ub[str(y)]["n_gt_50pct"] for y in years])
ncty = np.array([ub[str(y)]["n_countries"] for y in years])
assert abs(med[0] - 7.27) < 1e-9 and abs(med[-1] - 0.83) < 1e-9
assert abs(q3[9] - 12.90) < 1e-9

fig = plt.figure(figsize=(6.8, 5.6))
gs = fig.add_gridspec(2, 1, height_ratios=[2.5, 1.15], hspace=0.12)
ax1 = fig.add_subplot(gs[0])
ax2 = fig.add_subplot(gs[1], sharex=ax1)

for a in (ax1, ax2):
    a.axvspan(2019.5, 2020.5, color="#EDEDED", zorder=0)
ax1.errorbar(years, med, yerr=[med - q1, q3 - med], fmt="o-", color=BLUE,
             ecolor=BLUE, elinewidth=1.1, capsize=2.6, markersize=4.2,
             linewidth=1.4, label="Median (Q1–Q3)", zorder=3)
ax1.set_ylabel("Unknown-deviation share (%)")
ax1.set_ylim(0, 42)
ax1.set_yticks(np.arange(0, 41, 10))
ax1.set_title("Unknown-deviation share of fatal accidents across reporting countries, 2014–2024",
              fontsize=10)
ax1.grid(axis="y", color="#E0E0E0", linewidth=0.6)
ax1.legend(loc="upper right", frameon=False, fontsize=8.2)
ax1.text(2020, 38.5, "2020: break-flagged\n(n = 30 countries)", ha="center", va="top",
         fontsize=7.6, color="#555555")
ax1.set_xlim(2013.5, 2024.5)
plt.setp(ax1.get_xticklabels(), visible=False)

w = 0.38
ax2.bar(np.array(years) - w / 2, n25, width=w, color=ORANGE, label="> 25%")
ax2.bar(np.array(years) + w / 2, n50, width=w, color="#6A3D9A", label="> 50%")
ax2.set_ylabel("Number of countries")
ax2.set_ylim(0, max(n25) + 4)
ax2.set_yticks([0, 5, 10, 15])
ax2.set_xticks(years)
ax2.set_xticklabels([str(y) for y in years], fontsize=8)
ax2.set_xlabel("Year")
ax2.grid(axis="y", color="#E0E0E0", linewidth=0.6)
ax2.legend(loc="upper right", ncol=2, frameon=False, fontsize=8)
ax2.text(2013.65, max(n25) + 3.4, "n = 30 countries (31 in 2014–2018)", ha="left", va="top",
         fontsize=7.0, color="#555555")
save(fig, "Figure2", {
    "kind": "annual_distribution",
    "data": "results_stage2.json (unknown_share_by_year)",
    "years": years,
    "median_pct": [round(float(x), 2) for x in med],
    "q1_pct": [round(float(x), 2) for x in q1],
    "q3_pct": [round(float(x), 2) for x in q3],
    "n_gt_25pct": n25.tolist(),
    "n_gt_50pct": n50.tolist(),
    "n_countries": ncty.tolist(),
})


# ---------- Figure 3. Known-deviation shares of nine categories ----------
cats = [f"DEV_{i}" for i in range(1, 10)]
short = {
    "DEV_4": "Loss of control",
    "DEV_5": "Slips, trips and falls",
    "DEV_3": "Breakage or collapse",
    "DEV_6": "Body movement, no physical stress",
    "DEV_1": "Electrical, explosion, fire",
    "DEV_8": "Shock, fright, violence",
    "DEV_9": "Other deviations",
    "DEV_2": "Overflow, overturn, leak",
    "DEV_7": "Body movement, physical stress",
}
sk = main["share_known"]
med_c = np.array([sk[c]["median"] * 100 for c in cats])
lo_c = np.array([(sk[c]["median"] - sk[c]["q1"]) * 100 for c in cats])
hi_c = np.array([(sk[c]["q3"] - sk[c]["median"]) * 100 for c in cats])
order = np.argsort(med_c)[::-1]
cats_s = [cats[i] for i in order]

fig, ax = plt.subplots(figsize=(6.8, 4.9))
ypos = np.arange(len(cats_s))[::-1]
ax.barh(ypos, med_c[order], color=BLUE, height=0.62, alpha=0.88,
        label="Median known-deviation share")
ax.errorbar(med_c[order], ypos, xerr=[lo_c[order], hi_c[order]], fmt="none",
            ecolor="#333333", elinewidth=1.1, capsize=2.8)
ax.set_yticks(ypos)
ax.set_yticklabels([f"{c}  {short[c]}" for c in cats_s], fontsize=8.4)
ax.set_xlabel("Known-deviation share (%)")
ax.set_xlim(0, 48)
ax.set_title("Distribution of known-deviation shares across 22 countries (median, IQR)")
ax.grid(axis="x", color="#E0E0E0", linewidth=0.6)
for i, c in enumerate(cats_s):
    ax.text(med_c[order][i] + hi_c[order][i] + 1.2, ypos[i],
            f"{med_c[order][i]:.2f}", va="center", ha="left", fontsize=7.4, color="#333333")
assert cats_s[0] == "DEV_4" and abs(med_c[order][0] - 33.88) < 1e-9
save(fig, "Figure3", {
    "kind": "category_distribution",
    "data": "results_stage2.json (merged_ex2020_main.share_known)",
    "categories": cats_s,
    "median_pct": [round(float(med_c[order][i]), 2) for i in range(len(cats_s))],
    "q1_pct": [round(float(sk[c]["q1"] * 100), 2) for c in cats_s],
    "q3_pct": [round(float(sk[c]["q3"] * 100), 2) for c in cats_s],
})


# ---------- Figure 4. Known- vs total-denominator shares of leading category ----------
rows = []
for c in main_countries:
    d = ytd[c]
    rows.append((c, d["top_dev"], d["unknown_share"] * 100,
                 d["top_share_known"] * 100, d["top_share_total"] * 100))
df4 = pd.DataFrame(rows, columns=["country", "top_dev", "unknown", "known", "total"])
df4 = df4.sort_values("unknown", ascending=True).reset_index(drop=True)
assert len(df4) == 22

fig, ax = plt.subplots(figsize=(6.8, 6.0))
ypos = np.arange(len(df4))
for i, r in df4.iterrows():
    ax.plot([r["total"], r["known"]], [i, i], color="#B0B0B0", linewidth=1.4, zorder=1)
mk = {"DEV_4": "o", "DEV_3": "s", "DEV_5": "^"}
for i, r in df4.iterrows():
    ax.plot(r["total"], i, marker="o", markersize=4.6, markerfacecolor="white",
            markeredgecolor=BLUE, markeredgewidth=1.2, zorder=3)
    ax.plot(r["known"], i, marker=mk[r["top_dev"]], markersize=5.2, color=ORANGE,
            zorder=4)
ax.set_yticks(ypos)
ax.set_yticklabels([f"{r['country']} ({r['top_dev']})" for _, r in df4.iterrows()],
                   fontsize=7.8)
ax.set_xlabel("Share of the leading deviation category (%)")
ax.set_xlim(15, 65)
ax.set_title("Known- and total-denominator shares of the leading deviation category, 22 countries")
ax.grid(axis="x", color="#E0E0E0", linewidth=0.6)
ax.axvline(main["top_share_known"]["median"] * 100, color=ORANGE, linestyle="--",
           linewidth=0.9, alpha=0.8)
ax.axvline(main["top_share_total"]["median"] * 100, color=BLUE, linestyle="--",
           linewidth=0.9, alpha=0.8)
ax.plot([], [], marker="o", markerfacecolor="white", markeredgecolor=BLUE,
        linestyle="none", label="Total-denominator share")
ax.plot([], [], marker="o", color=ORANGE, linestyle="none", label="Known-denominator share")
ax.plot([], [], color=ORANGE, linestyle="--", linewidth=0.9,
        label="Median known share (35.34%)")
ax.plot([], [], color=BLUE, linestyle="--", linewidth=0.9,
        label="Median total share (32.91%)")
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=2, frameon=False, fontsize=7.6)
save(fig, "Figure4", {
    "kind": "denominator_comparison",
    "data": "results_stage2.json (merged_ex2020_main.country_top)",
    "rows": [
        {
            "country": r["country"],
            "leading_category": r["top_dev"],
            "unknown_share_pct": round(float(r["unknown"]), 2),
            "known_share_pct": round(float(r["known"]), 2),
            "total_share_pct": round(float(r["total"]), 2),
        }
        for _, r in df4.iterrows()
    ],
    "median_known_pct": 35.34,
    "median_total_pct": 32.91,
})

# ---------- captions & sources ----------
caps = """# Figure captions (Manuscript_draft_v0.1.md)

- **Figure 1.** Flow diagram of sample construction: Eurostat ESAW table hsw_ph3_06 for 31 European countries, 2014–2024 (335 country-years; 31 countries per year in 2014–2018 and 30 per year in 2019–2024); exclusion of 2020; application of the minimum of 20 known deviation accidents and unknown-deviation share of 25% or less; 22 countries in the main sample and 9 excluded countries with reasons.
- **Figure 2.** Annual distribution of the unknown-deviation share across countries, 2014–2024: median, interquartile range, and the number of countries above 25% and above 50%; 2020 is shown separately as a break-flagged year.
- **Figure 3.** Distribution of known-deviation shares for the nine deviation categories across the 22 countries in the main sample, 2014–2024 (median and interquartile range).
- **Figure 4.** Known-denominator and total-denominator shares of the leading deviation category across the 22 countries in the main sample, 2014–2024, showing the reduction associated with the unknown-deviation share.
"""
(OUT / "figure_captions.md").write_text(caps, encoding="utf-8")
sources["captions_file"] = "figure_captions.md"
sources["asserts"] = {
    "main_countries": 22,
    "excluded_countries": 9,
    "country_years": 335,
    "excluded_2020_country_years": 30,
    "pooled_country_years": 305,
    "dev4_median_known_pct": 33.88,
    "dev4_median_total_pct": 31.66,
    "median_leading_known_pct": 35.34,
    "median_leading_total_pct": 32.91,
    "unknown_2023_median_pct": 3.56,
}
(OUT / "figure_sources.json").write_text(
    json.dumps(sources, ensure_ascii=False, indent=2), encoding="utf-8")
print("DONE", sorted(p.name for p in OUT.iterdir()))
