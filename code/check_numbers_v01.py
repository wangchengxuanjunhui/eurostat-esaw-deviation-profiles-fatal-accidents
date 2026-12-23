# -*- coding: utf-8 -*-
"""Validate key numbers, abstract length and citation order in Manuscript_draft_v0.1.md against stage-2 results_stage2.json."""
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent
RES = json.loads((BASE.parent / "阶段2-Eurostat事故情形" / "results_stage2.json").read_text(encoding="utf-8"))
TXT = (BASE / "Manuscript_draft_v0.1.md").read_text(encoding="utf-8")

fails = []
warns = []


def close(a, b, tol=0.005):
    return abs(float(a) - float(b)) <= tol


def chk(label, src, stated, tol):
    if not close(src, stated, tol):
        fails.append("%s: results_stage2.json=%s vs draft=%s" % (label, src, stated))


# --- Abstract word count (<= 200) ---
m = re.search(r"## Abstract\n\n(.*?)\n\n\*\*Key words", TXT, re.S)
abstract = m.group(1)
n_words = len(abstract.split())
print("abstract words:", n_words)
if n_words > 200:
    fails.append("abstract too long: %d" % n_words)

# --- Panel coverage (Table 1) ---
p = RES["panel"]
chk("panel n_rows", p["n_rows"], 335, 0)
chk("panel n_countries", p["n_countries"], 31, 0)
year_counts = {str(y): v["n_countries"] for y, v in p["by_year"].items()}
year_totals = {str(y): v["total_n"] for y, v in p["by_year"].items()}
year_medians = {str(y): v["median_country_total"] for y, v in p["by_year"].items()}
for yr in range(2014, 2025):
    s = str(yr)
    expected_n = 31 if yr <= 2018 else 30
    if year_counts[s] != expected_n:
        fails.append("year %s n_countries %s != %s" % (s, year_counts[s], expected_n))
for yr, val in {"2014": 3938, "2015": 3998, "2016": 3717, "2017": 3637, "2018": 3672, "2019": 3499,
                "2020": 3447, "2021": 3423, "2022": 3376, "2023": 3407, "2024": 3451}.items():
    chk("year total %s" % yr, year_totals[yr], val, 0)
for yr, val in {"2014": 52, "2015": 49, "2016": 45, "2017": 43, "2018": 45, "2019": 40, "2020": 41,
                "2021": 39, "2022": 40.5, "2023": 45, "2024": 40}.items():
    chk("year median country total %s" % yr, year_medians[yr], val, 0)

# --- Flags ---
chk("country-years flag_b", p["n_country_years_flag_b"], 36, 0)
chk("country b cells total", p["country_b_cells_total"], 360, 0)
chk("country-years flag_u", p["n_country_years_flag_u"], 0, 0)
chk("all-geo b cells", p["all_geo_b_cells_total"], 370, 0)
chk("all-geo u cells", p["all_geo_u_cells_total"], 50, 0)
chk("all-geo p cells", p["all_geo_p_cells_total"], 0, 0)
chk("2020 country b cells", p["b_cells_by_year_country"]["2020"], 290, 0)
if p["y2020_countries_without_b"] != ["FI"]:
    fails.append("2020 country without b != FI: %s" % p["y2020_countries_without_b"])
if p["n_country_years_flag_b"] - 29 != 7:
    fails.append("b-flagged country-years outside 2020 != 7")

# --- Unknown share by year (Table 1) ---
unk_decl = {
    "2014": (7.27, 1.03, 29.17, 14, 9, 6),
    "2015": (9.21, 0.94, 34.43, 13, 8, 7),
    "2016": (4.37, 0.00, 23.72, 11, 8, 5),
    "2017": (10.17, 1.23, 36.76, 16, 10, 6),
    "2018": (6.25, 0.00, 27.57, 12, 10, 3),
    "2019": (6.19, 0.00, 25.29, 12, 8, 4),
    "2020": (2.99, 0.00, 18.57, 9, 5, 3),
    "2021": (4.73, 0.00, 21.67, 11, 5, 3),
    "2022": (3.87, 0.00, 17.07, 10, 5, 4),
    "2023": (3.56, 0.00, 12.90, 9, 4, 3),
    "2024": (0.83, 0.00, 21.45, 13, 6, 3),
}
for yr, (med, q1, q3, g10, g25, g50) in unk_decl.items():
    u = RES["unknown_share_by_year"][yr]
    chk("unknown %s median" % yr, u["median"] * 100, med, 0.006)
    chk("unknown %s q1" % yr, u["q1"] * 100, q1, 0.006)
    chk("unknown %s q3" % yr, u["q3"] * 100, q3, 0.006)
    chk("unknown %s gt10" % yr, u["n_gt_10pct"], g10, 0)
    chk("unknown %s gt25" % yr, u["n_gt_25pct"], g25, 0)
    chk("unknown %s gt50" % yr, u["n_gt_50pct"], g50, 0)

# --- 2023 country detail and EU27 ---
u23 = RES["unknown_2023_by_country"]
for c, (total, known, share) in {"CZ": (78, 0, 100.00), "NL": (31, 11, 64.52), "HR": (43, 18, 58.14),
                                 "IT": (473, 283, 40.17), "FR": (811, 635, 21.70),
                                 "DE": (403, 316, 21.59)}.items():
    chk("2023 %s total" % c, u23[c]["total"], total, 0)
    chk("2023 %s known" % c, u23[c]["known"], known, 0)
    chk("2023 %s unknown share" % c, u23[c]["unknown_share"] * 100, share, 0.006)
e = RES["eu27_2023"]
chk("EU27 total", e["TOTAL"], 3322, 0)
chk("EU27 known", e["known"], 2711, 0)
chk("EU27 unknown share", e["unknown_share"] * 100, 18.4, 0.06)
for cat, val in {"DEV_4": 27.03, "DEV_5": 15.56, "DEV_3": 12.46}.items():
    chk("EU27 share %s" % cat, e["shares_total"][cat] * 100, val, 0.006)

# --- Main sample (Table 2) ---
ms = RES["merged_ex2020_main"]
chk("main n countries", ms["n_countries"], 22, 0)
chk("main unknown median", ms["unknown_share"]["median"] * 100, 3.08, 0.006)
chk("main unknown q1", ms["unknown_share"]["q1"] * 100, 0.85, 0.006)
chk("main unknown q3", ms["unknown_share"]["q3"] * 100, 7.19, 0.006)
chk("main unknown max", ms["unknown_share"]["max"] * 100, 19.18, 0.006)
known_decl = {
    "DEV_1": (4.65, 3.69, 7.41), "DEV_2": (2.07, 1.60, 2.79), "DEV_3": (17.27, 15.22, 22.21),
    "DEV_4": (33.88, 26.82, 39.03), "DEV_5": (19.77, 17.67, 21.63), "DEV_6": (6.13, 3.27, 8.03),
    "DEV_7": (0.57, 0.02, 0.98), "DEV_8": (4.06, 2.35, 6.76), "DEV_9": (2.73, 0.77, 6.85),
}
total_decl = {
    "DEV_1": (4.53, 3.45, 7.19), "DEV_2": (2.03, 1.43, 2.64), "DEV_3": (16.52, 14.50, 21.24),
    "DEV_4": (31.66, 25.91, 36.54), "DEV_5": (18.43, 15.55, 20.82), "DEV_6": (5.89, 3.26, 7.84),
    "DEV_7": (0.55, 0.02, 0.94), "DEV_8": (3.68, 2.30, 6.56), "DEV_9": (2.49, 0.77, 6.23),
}
for cat, (med, q1, q3) in known_decl.items():
    s = ms["share_known"][cat]
    chk("known %s median" % cat, s["median"] * 100, med, 0.006)
    chk("known %s q1" % cat, s["q1"] * 100, q1, 0.006)
    chk("known %s q3" % cat, s["q3"] * 100, q3, 0.006)
for cat, (med, q1, q3) in total_decl.items():
    s = ms["share_total"][cat]
    chk("total %s median" % cat, s["median"] * 100, med, 0.006)
    chk("total %s q1" % cat, s["q1"] * 100, q1, 0.006)
    chk("total %s q3" % cat, s["q3"] * 100, q3, 0.006)
chk("top share known median", ms["top_share_known"]["median"] * 100, 35.34, 0.006)
chk("top share known q1", ms["top_share_known"]["q1"] * 100, 27.19, 0.006)
chk("top share known q3", ms["top_share_known"]["q3"] * 100, 40.58, 0.006)
chk("top share total median", ms["top_share_total"]["median"] * 100, 32.91, 0.006)
chk("top share total q1", ms["top_share_total"]["q1"] * 100, 26.36, 0.006)
chk("top share total q3", ms["top_share_total"]["q3"] * 100, 38.52, 0.006)
for cat, n in {"DEV_4": 18, "DEV_3": 2, "DEV_5": 2}.items():
    chk("top dev count %s" % cat, ms["top_dev_counts"].get(cat, 0), n, 0)
for c, cat, share in (("EE", "DEV_3", 25.53), ("FI", "DEV_3", 25.20), ("MT", "DEV_5", 50.88),
                      ("LU", "DEV_5", 21.50), ("LV", "DEV_4", 21.38), ("UK", "DEV_4", 60.81)):
    chk("country top %s dev" % c, ms["country_top"][c]["top_dev"] == cat, 1, 0)
    chk("country top %s share" % c, ms["country_top"][c]["top_share_known"] * 100, share, 0.006)
chk("main countries count", len(ms["countries"]), 22, 0)
chk("main excluded count", len(ms["excluded_countries"]), 9, 0)

# --- Excluded countries (Table 3) ---
excl_decl = {"CZ": (0, 100.00), "IS": (9, 62.50), "NL": (124, 64.37), "HR": (199, 48.58),
             "DK": (175, 50.28), "EL": (224, 36.90), "IT": (3166, 37.54), "SK": (244, 33.51),
             "FR": (4793, 30.28)}
for c, (known, share) in excl_decl.items():
    chk("excluded %s known" % c, ms["country_top"][c]["known_n"], known, 0)
    chk("excluded %s unknown" % c, ms["country_top"][c]["unknown_share"] * 100, share, 0.006)

# --- Sensitivity (Table 4) ---
ts = RES["threshold_sensitivity"]
unk_spec = {"0.00": (2, 29.34, 34.69, 15.02), "0.10": (18, 33.88, 19.77, 16.96),
            "0.25": (22, 33.88, 19.77, 17.27), "0.30": (22, 33.88, 19.77, 17.27),
            "0.50": (27, 30.67, 19.10, 16.96)}
for key, (n, d4, d5, d3) in unk_spec.items():
    x = ts["unknown_share_max"][key]
    chk("thr unk %s n" % key, x["n_countries"], n, 0)
    for cat, val in (("DEV_4", d4), ("DEV_5", d5), ("DEV_3", d3)):
        chk("thr unk %s %s" % (key, cat), x["share_known_median"][cat] * 100, val, 0.006)
km_spec = {"10": 22, "20": 22, "50": 22, "100": 20}
for key, n in km_spec.items():
    x = ts["known_min"][key]
    chk("thr known %s n" % key, x["n_countries"], n, 0)
    chk("thr known %s DEV_4" % key, x["share_known_median"]["DEV_4"] * 100, 33.88, 0.006)
    if key == "100":
        chk("thr known 100 DEV_5", x["share_known_median"]["DEV_5"] * 100, 18.97, 0.006)
        chk("thr known 100 DEV_3", x["share_known_median"]["DEV_3"] * 100, 18.13, 0.006)
    else:
        chk("thr known %s DEV_5" % key, x["share_known_median"]["DEV_5"] * 100, 19.77, 0.006)
        chk("thr known %s DEV_3" % key, x["share_known_median"]["DEV_3"] * 100, 17.27, 0.006)
fs = RES["flag_sensitivity"]["excl_2020_drop_flag_b"]
chk("flag drop n", fs["n_countries"], 22, 0)
for cat, val in (("DEV_4", 33.88), ("DEV_5", 18.97), ("DEV_3", 17.27)):
    chk("flag drop %s" % cat, fs["share_known_median"][cat] * 100, val, 0.006)
mw = RES["merged_with2020_main"]
chk("with2020 n", mw["n_countries"], 22, 0)
for cat, val in (("DEV_4", 33.17), ("DEV_5", 19.78), ("DEV_3", 17.32)):
    chk("with2020 %s" % cat, mw["share_known"][cat]["median"] * 100, val, 0.006)
for cat, n in {"DEV_4": 19, "DEV_3": 2, "DEV_5": 1}.items():
    chk("with2020 top %s" % cat, mw["top_dev_counts"].get(cat, 0), n, 0)
s23 = RES["single_2023_main"]
chk("single2023 n", s23["n_countries"], 21, 0)
for cat, val in (("DEV_4", 30.77), ("DEV_5", 20.00), ("DEV_3", 18.75)):
    chk("single2023 %s" % cat, s23["share_known_median"][cat] * 100, val, 0.006)
for cat, n in {"DEV_4": 12, "DEV_5": 4, "DEV_3": 3, "DEV_6": 1, "DEV_9": 1}.items():
    chk("single2023 top %s" % cat, s23["top_dev_counts"].get(cat, 0), n, 0)

# --- Citation first-appearance order 1..18 ---
body = TXT.split("## References")[0]
cites = re.findall(r"\[(\d+(?:\s*[,–\-]\s*\d+)*)\]", body)
seen = []
for group in cites:
    for part in re.split(r"\s*,\s*", group):
        part = part.strip()
        if "–" in part or "-" in part:
            a, b = re.split(r"[–\-]", part)
            nums = range(int(a), int(b) + 1)
        else:
            nums = [int(part)]
        for n in nums:
            if n not in seen:
                seen.append(n)
print("citation first-appearance order:", seen)
if seen != list(range(1, 19)):
    fails.append("citation order mismatch: %s" % seen)

# --- Self-citations ---
refs_block = TXT.split("## References")[1]
for title in ("Non-fatal occupational accidents in Brunei Darussalam",
              "Air temperatures and occupational injuries in the construction industries",
              "Disparities in work-related fatal injuries between foreign and Korean workers"):
    if title not in refs_block:
        fails.append("missing Industrial Health self-citation: %s" % title)
if refs_block.count("Ind Health") < 3:
    fails.append("fewer than 3 Industrial Health references in reference list")

# --- Key printed values present in draft ---
must = ["335", "31", "2014–2024", "3,376", "3,998", "39", "52", "0.83", "10.17", "3.56",
        "100.00", "64.52", "58.14", "40.17", "21.70", "21.59", "3,322", "2,711", "611", "18.4",
        "27.03", "15.56", "12.46", "22", "3.08", "19.18", "33.88", "26.82–39.03", "19.77",
        "17.27", "18", "35.34", "21.38", "60.81", "31.66", "18.43", "16.52", "32.91",
        "64.37", "48.58", "50.28", "36.90", "37.54", "33.51", "30.28", "4,793", "3,166",
        "29.34", "30.67", "34.69", "33.17", "30.77", "20.00", "18.75"]
for s in must:
    if s not in TXT:
        fails.append("value string not found in draft: %s" % s)

print("FAILS:", len(fails))
for f in fails:
    print(" -", f)
print("WARNS:", len(warns))
raise SystemExit(1 if fails else 0)
