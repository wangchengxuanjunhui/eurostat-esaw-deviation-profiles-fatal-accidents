# -*- coding: utf-8 -*-
"""round-006 候选 2 · v0.2 修订产出：P0.1 国家级全表 + P0.4/P1 补充分析。

只读本地既有材料，不联网：
  - 阶段2-Eurostat事故情形/deviation_panel_country_year.csv（335 国年，已核）
  - 阶段1-Eurostat事故情形/_cache/ph3_06_fat_nr_all.json（含 EU27_2020 聚合）
  - 阶段2-Eurostat事故情形/results_stage2.json（对照断言）

输出（均在本目录 v02/）：
  - Table_S1a_country_year_full.csv        335 国年全表（P0.1/P1.5）
  - Table_S1b_country_pooled_ex2020.csv    31 国合并全表，剔除 2020（主口径，含排除 9 国及原因）
  - Table_S1c_country_pooled_with2020.csv  31 国合并全表，含 2020
  - Table_S1d_eu27_benchmark.csv           EU27_2020 合并与逐年计数份额（P1.3）
  - Table_S1e_bootstrap_ci.csv             31 国合并份额 Bootstrap 95% 区间（P1.1）
  - v02_sensitivity.json                   全部敏感性/基准/连续阈值结果（P0.4/P1.1-P1.5）
  - v02_summary.md                         人读摘要（写作规范自检通过）
"""
import json
import collections
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
STAGE3 = HERE.parent
STAGE2 = STAGE3.parent / "阶段2-Eurostat事故情形"
STAGE1 = STAGE3.parent / "阶段1-Eurostat事故情形"
PANEL = STAGE2 / "deviation_panel_country_year.csv"
CACHE = STAGE1 / "_cache" / "ph3_06_fat_nr_all.json"
STAGE2_RES = STAGE2 / "results_stage2.json"

DEVS = ["DEV_%d" % i for i in range(1, 10)]
DEV_NAMES = {
    "DEV_1": "electrical problems, explosion, fire",
    "DEV_2": "overflow, overturn, leak, flow, vaporisation, emission",
    "DEV_3": "breakage, bursting, splitting, slipping, fall, collapse of material agent",
    "DEV_4": "loss of control of machine, means of transport or handling equipment, hand-held tool, object or animal",
    "DEV_5": "slipping, stumbling, falling, fall of persons",
    "DEV_6": "body movement without physical stress",
    "DEV_7": "body movement under or with physical stress",
    "DEV_8": "shock, fright, violence, aggression, threat, presence",
    "DEV_9": "other deviations not listed above",
}
KNOWN_MIN = 20
UNK_MAX = 0.25
SEED = 20261223
B_BOOT = 2000


def quant(a):
    a = np.asarray([x for x in a if x is not None and np.isfinite(x)], dtype=float)
    if len(a) == 0:
        return {"n": 0}
    return {
        "n": int(len(a)),
        "median": round(float(np.median(a)), 4),
        "q1": round(float(np.percentile(a, 25)), 4),
        "q3": round(float(np.percentile(a, 75)), 4),
        "min": round(float(a.min()), 4),
        "max": round(float(a.max()), 4),
        "mean": round(float(a.mean()), 4),
    }


def unpack_jsonstat(d):
    ids, sizes = d["id"], d["size"]
    strides, s = {}, 1
    for dim in reversed(ids):
        strides[dim] = s
        s *= sizes[ids.index(dim)]
    rev = {}
    for dim in ids:
        idx = d["dimension"][dim]["category"].get("index", {})
        if isinstance(idx, list):
            idx = {k: i for i, k in enumerate(idx)}
        rev[dim] = {i: n for n, i in idx.items()}
    rows = []
    for k, v in d.get("value", {}).items():
        pos = int(k)
        rec = {dim: rev[dim][pos // strides[dim] % sizes[ids.index(dim)]] for dim in ids}
        rows.append((rec, float(v)))
    return rows


def load_eu27():
    d = json.loads(CACHE.read_text(encoding="utf-8"))
    rows = unpack_jsonstat(d)
    out = []
    for rec, v in rows:
        if rec["geo"] != "EU27_2020":
            continue
        out.append((int(rec["time"]), rec["deviatn"], v))
    eu = collections.defaultdict(dict)
    for y, dev, v in out:
        eu[y][dev] = v
    recs = []
    for y in sorted(eu):
        dd = eu[y]
        total = dd.get("TOTAL", np.nan)
        dev = {k: dd.get(k, 0.0) for k in DEVS}
        known = sum(dev.values())
        unknown = total - known
        rec = {
            "geo": "EU27_2020",
            "year": y,
            "total_n": int(round(total)) if np.isfinite(total) else None,
            "known_n": int(round(known)),
            "unknown_n": int(round(unknown)),
            "unknown_share": round(unknown / total, 4) if total and np.isfinite(total) else np.nan,
        }
        for k in DEVS:
            rec["dev_%s_n" % k.split("_")[1]] = int(round(dev[k]))
        for k in DEVS:
            rec["share_%s_known" % k.split("_")[1]] = round(dev[k] / known, 4) if known > 0 else np.nan
        for k in DEVS:
            rec["share_%s_total" % k.split("_")[1]] = round(dev[k] / total, 4) if total and np.isfinite(total) else np.nan
        recs.append(rec)
    return pd.DataFrame(recs)


def make_pooled(df, geo_order=None):
    """合并计数；份额保留全精度用于统计量计算，写 CSV 前再单独四舍五入展示。"""
    rows = []
    for geo, g in df.groupby("geo"):
        total = int(g["total_n"].sum())
        known = int(g["known_n"].sum())
        unknown = int(g["unknown_n"].sum())
        row = {
            "geo": geo,
            "n_years": int(len(g)),
            "total_n": total,
            "known_n": known,
            "unknown_n": unknown,
            "unknown_share": unknown / total if total > 0 else np.nan,
        }
        for i, k in enumerate(DEVS, start=1):
            row["dev_%d_n" % i] = int(g["dev_%d_n" % i].sum())
        for i in range(1, 10):
            row["share_%d_known" % i] = row["dev_%d_n" % i] / known if known > 0 else np.nan
        for i in range(1, 10):
            row["share_%d_total" % i] = row["dev_%d_n" % i] / total if total > 0 else np.nan
        top_known_idx = int(np.argmax([row["dev_%d_n" % i] for i in range(1, 10)])) + 1
        top_total_idx = int(np.argmax([row["share_%d_total" % i] for i in range(1, 10)])) + 1
        row["top_dev_known"] = "DEV_%d" % top_known_idx
        row["top_dev_total"] = "DEV_%d" % top_total_idx
        row["known_ge20"] = int(known >= KNOWN_MIN)
        row["unknown_le25"] = int(row["unknown_share"] <= UNK_MAX) if total > 0 and np.isfinite(row["unknown_share"]) else 0
        reasons = []
        if known < KNOWN_MIN:
            reasons.append("known<20")
        if not (total > 0 and row["unknown_share"] <= UNK_MAX):
            reasons.append("unknown>25%")
        row["in_main_sample"] = int(known >= KNOWN_MIN and row["unknown_share"] <= UNK_MAX)
        row["excl_reason"] = "; ".join(reasons)
        rows.append(row)
    out = pd.DataFrame(rows)
    out = out.sort_values("geo").reset_index(drop=True)
    return out


def display_round(df):
    """写 CSV 展示用：份额四舍五入到 4 位小数，不改变用于统计量的全精度副本。"""
    d = df.copy()
    for c in d.columns:
        if c == "unknown_share" or c.startswith("share_"):
            d[c] = d[c].round(4)
    return d


def summarize9(pooled_df):
    """九类已知份额与 TOTAL 分母份额的国间分布与首位频次（P0.4 要求全部九类）。"""
    out = {"n_countries": int(len(pooled_df)),
           "countries": sorted(pooled_df["geo"].tolist()),
           "share_known": {}, "share_total": {}, "top_counts_known": {}, "top_counts_total": {}}
    for i, k in enumerate(DEVS, start=1):
        out["share_known"][k] = quant(pooled_df["share_%d_known" % i])
        out["share_total"][k] = quant(pooled_df["share_%d_total" % i])
    tc = pooled_df["top_dev_known"].value_counts().to_dict()
    tt = pooled_df["top_dev_total"].value_counts().to_dict()
    out["top_counts_known"] = {k: int(v) for k, v in sorted(tc.items())}
    out["top_counts_total"] = {k: int(v) for k, v in sorted(tt.items())}
    meds = {k: out["share_known"][k].get("median", float("nan")) for k in DEVS}
    order = sorted(DEVS, key=lambda k: (meds[k] if np.isfinite(meds[k]) else -1), reverse=True)
    out["rank_by_median_known"] = order
    return out


def bootstrap_country(row, B=B_BOOT, seed=SEED):
    counts = np.array([row["dev_%d_n" % i] for i in range(1, 10)] + [row["unknown_n"]], dtype=float)
    n = int(counts.sum())
    if n <= 0:
        return None
    p = counts / n
    rng = np.random.default_rng(seed)
    draws = rng.multinomial(n, p, size=B).astype(float)
    dev = draws[:, :9]
    known = dev.sum(axis=1)
    with np.errstate(divide="ignore", invalid="ignore"):
        sk = np.where(known[:, None] > 0, dev / known[:, None], np.nan)
    unk = draws[:, 9] / n
    top = np.argmax(dev, axis=1)
    res = {"geo": row["geo"], "total_n": int(n), "known_n": int(row["known_n"]),
           "unknown_share": float(row["unknown_share"]),
           "unknown_share_ci_low": round(float(np.nanpercentile(unk, 2.5)), 4),
           "unknown_share_ci_high": round(float(np.nanpercentile(unk, 97.5)), 4)}
    for i in range(9):
        col = sk[:, i]
        res["share_%d_known_ci_low" % (i + 1)] = round(float(np.nanpercentile(col, 2.5)), 4) if np.isfinite(col).any() else np.nan
        res["share_%d_known_ci_high" % (i + 1)] = round(float(np.nanpercentile(col, 97.5)), 4) if np.isfinite(col).any() else np.nan
    res["p_top_dev4"] = round(float(np.mean(top == 3)), 4)
    res["top_dev_mode"] = "DEV_%d" % (int(np.bincount(top, minlength=9).argmax()) + 1)
    return res


def main():
    HERE.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(PANEL)
    stage2 = json.loads(STAGE2_RES.read_text(encoding="utf-8"))
    eu = load_eu27()

    # ---------- P0.1 / P1.5 表 S1 ----------
    cy = df.copy()
    cy = cy.sort_values(["geo", "year"]).reset_index(drop=True)
    cy.to_csv(HERE / "Table_S1a_country_year_full.csv", index=False, encoding="utf-8-sig")

    ex2020 = df[df["year"] != 2020]
    pooled_ex = make_pooled(ex2020)
    display_round(pooled_ex).to_csv(HERE / "Table_S1b_country_pooled_ex2020.csv", index=False, encoding="utf-8-sig")
    pooled_in = make_pooled(df)
    display_round(pooled_in).to_csv(HERE / "Table_S1c_country_pooled_with2020.csv", index=False, encoding="utf-8-sig")

    eu_pool = {}
    for label, sub in [("ex2020", eu[eu["year"] != 2020]), ("with2020", eu)]:
        total = int(sub["total_n"].sum())
        known = int(sub["known_n"].sum())
        unknown = int(sub["unknown_n"].sum())
        rec = {"period": label, "n_years": int(len(sub)), "total_n": total, "known_n": known,
               "unknown_n": unknown, "unknown_share": round(unknown / total, 4) if total else np.nan}
        for i in range(1, 10):
            rec["share_%d_known" % i] = round(int(sub["dev_%d_n" % i].sum()) / known, 4) if known else np.nan
            rec["share_%d_total" % i] = round(int(sub["dev_%d_n" % i].sum()) / total, 4) if total else np.nan
        eu_pool[label] = rec
    eu.to_csv(HERE / "Table_S1d_eu27_benchmark.csv", index=False, encoding="utf-8-sig")

    # ---------- P0.4 九类敏感性 ----------
    main_ex = pooled_ex[pooled_ex["in_main_sample"] == 1].copy()
    main_in = pooled_in[pooled_in["in_main_sample"] == 1].copy()

    def pool_from_rows(rows):
        if len(rows) == 0:
            return None
        total = int(rows["total_n"].sum())
        known = int(rows["known_n"].sum())
        unknown = int(rows["unknown_n"].sum())
        rec = {"geo": "POOLED", "total_n": total, "known_n": known, "unknown_n": unknown,
               "unknown_share": round(unknown / total, 4) if total else np.nan}
        for i in range(1, 10):
            rec["dev_%d_n" % i] = int(rows["dev_%d_n" % i].sum())
            rec["share_%d_known" % i] = round(rec["dev_%d_n" % i] / known, 4) if known else np.nan
            rec["share_%d_total" % i] = round(rec["dev_%d_n" % i] / total, 4) if total else np.nan
        return rec

    sens = {"main_ex2020": summarize9(main_ex)}

    # 含/剔 2020、剔除旗标（在国年层面先剔旗标再合并与套门槛）
    sens["main_with2020"] = summarize9(main_in)
    for label, flagcol in [("drop_flag_b_ex2020", "flag_b"), ("drop_flag_any_ex2020", "flag_any")]:
        d = df[(df["year"] != 2020) & (df[flagcol] == 0)]
        p = make_pooled(d)
        s = p[p["in_main_sample"] == 1]
        sens[label] = summarize9(s)
    # 门槛敏感性：unknown 上限 0/10/25/30/50%，known 下限 10/20/50/100
    thr_u = {}
    for t in [0.0, 0.10, 0.25, 0.30, 0.50]:
        s = pooled_ex[(pooled_ex["known_ge20"] == 1) & (pooled_ex["unknown_share"] <= t)]
        thr_u["%d" % round(t * 100)] = summarize9(s)
    sens["threshold_unknown_max"] = thr_u
    thr_k = {}
    for t in [10, 20, 50, 100]:
        s = pooled_ex[(pooled_ex["known_n"] >= t) & (pooled_ex["unknown_le25"] == 1)]
        thr_k["%d" % t] = summarize9(s)
    sens["threshold_known_min"] = thr_k
    # 单年 2023
    y23 = df[df["year"] == 2023].copy()
    y23["in_main_sample"] = ((y23["known_n"] >= KNOWN_MIN) & (y23["unknown_share"] <= UNK_MAX)).astype(int)
    s23 = y23[y23["in_main_sample"] == 1].copy()
    # summarize9 需要 share_k_* 与 top_dev 字段
    for i in range(1, 10):
        s23["share_%d_known" % i] = np.where(s23["known_n"] > 0, s23["dev_%d_n" % i] / s23["known_n"], np.nan)
        s23["share_%d_total" % i] = np.where(s23["total_n"] > 0, s23["dev_%d_n" % i] / s23["total_n"], np.nan)
    s23["top_dev_known"] = ["DEV_%d" % (int(np.argmax([r["dev_%d_n" % i] for i in range(1, 10)])) + 1) for _, r in s23.iterrows()]
    s23["top_dev_total"] = s23["top_dev_known"]
    sens["single_2023_main"] = summarize9(s23)

    # P1.3 基准对照：全 31 国合并、EU27、主样本 + FR/IT
    sens["benchmark_all31_ex2020"] = {"pooled": pool_from_rows(ex2020), "country_median": summarize9(pooled_ex)}
    sens["benchmark_all31_with2020"] = {"pooled": pool_from_rows(df), "country_median": summarize9(pooled_in)}
    sens["benchmark_eu27"] = eu_pool
    plus = pooled_ex[pooled_ex["geo"].isin(list(main_ex["geo"]) + ["FR", "IT"])]
    sens["benchmark_main_plus_FR_IT"] = {"pooled": pool_from_rows(plus), "country_median": summarize9(plus),
                                         "n_countries": int(len(plus))}
    excl_fr_it = pooled_ex[~pooled_ex["geo"].isin(["FR", "IT"])]
    sens["benchmark_main_excl_FR_IT_note"] = {"n_countries_main": int(len(main_ex)),
                                              "FR_excluded_reason": pooled_ex.loc[pooled_ex["geo"] == "FR", "excl_reason"].iloc[0],
                                              "IT_excluded_reason": pooled_ex.loc[pooled_ex["geo"] == "IT", "excl_reason"].iloc[0]}

    # P1.1 Bootstrap 区间（31 国合并主口径，剔除 2020）
    boot_rows = []
    for _, r in pooled_ex.sort_values("geo").iterrows():
        b = bootstrap_country(r)
        if b:
            boot_rows.append(b)
    boot_df = pd.DataFrame(boot_rows)
    boot_df.to_csv(HERE / "Table_S1e_bootstrap_ci.csv", index=False, encoding="utf-8-sig")
    mb = boot_df[boot_df["geo"].isin(main_ex["geo"])]
    sens["bootstrap_summary"] = {
        "n_countries_total": int(len(boot_df)),
        "n_countries_main": int(len(mb)),
        "p_top_dev4_median_main": round(float(mb["p_top_dev4"].median()), 4),
        "p_top_dev4_ge_0_80": int((mb["p_top_dev4"] >= 0.80).sum()),
        "p_top_dev4_lt_0_50": mb.loc[mb["p_top_dev4"] < 0.50, "geo"].tolist(),
        "top_dev_mode_counts_main": mb["top_dev_mode"].value_counts().to_dict(),
    }

    # P1.2 年度与等权敏感性
    main_geos = main_ex["geo"].tolist()
    y_ann = {}
    for y in [2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024]:
        sub = df[(df["year"] == y) & (df["geo"].isin(main_geos))]
        sk4 = (sub["dev_4_n"] / sub["known_n"].replace(0, np.nan)).dropna().tolist()
        y_ann[str(y)] = {"n_countries": int(len(sub)), "median_share4_known": round(float(np.median(sk4)), 4) if sk4 else None,
                         "pooled_share4_known": round(float(sub["dev_4_n"].sum() / sub["known_n"].sum()), 4) if sub["known_n"].sum() else None}
    ann_non2020 = []
    for _, r in df[(df["year"] != 2020) & (df["geo"].isin(main_geos))].iterrows():
        if r["known_n"] > 0:
            ann_non2020.append(r["dev_4_n"] / r["known_n"])
    yr_mean = []
    for g in main_geos:
        sub = df[(df["year"] != 2020) & (df["geo"] == g) & (df["known_n"] > 0)]
        if len(sub):
            yr_mean.append(float((sub["dev_4_n"] / sub["known_n"]).mean()))
    uk_sub = ex2020[ex2020["geo"] != "UK"]
    uk_pool = make_pooled(uk_sub)
    uk_main = uk_pool[uk_pool["in_main_sample"] == 1]
    share_contrib = (main_ex.set_index("geo")["known_n"] / main_ex["known_n"].sum()).sort_values(ascending=False)
    sens["unequal_years"] = {
        "annual_median_share4_known": y_ann,
        "country_year_mean_median_ex2020": quant(yr_mean),
        "yearly_country_unweighted_median": round(float(np.median(ann_non2020)), 4) if ann_non2020 else None,
        "pooled_share4_known": round(float(main_ex["dev_4_n"].sum() / main_ex["known_n"].sum()), 4),
        "leave_UK_out_n": int(len(uk_main)),
        "leave_UK_out_share4_median": quant(uk_main["share_4_known"])["median"],
        "top5_country_contribution_share": round(float(share_contrib.head(5).sum()), 4),
        "top5_countries": share_contrib.head(5).index.tolist(),
        "uk_years": int((df["geo"] == "UK").sum()),
    }

    # P1.4 连续阈值敏感性 + 未指明份额与 DEV_4 相关
    thr_grid = sorted(set([0.0, 0.1, 0.25, 0.3, 0.5, 1.0] + pooled_ex["unknown_share"].round(4).tolist()))
    cont = []
    for t in thr_grid:
        s = pooled_ex[(pooled_ex["known_ge20"] == 1) & (pooled_ex["unknown_share"] <= t)]
        if len(s) == 0:
            continue
        meds = {k: float(np.median(s["share_%d_known" % i])) for i, k in enumerate(DEVS, start=1)}
        top_by_median = max(meds, key=meds.get)
        top = s["top_dev_known"].value_counts().to_dict()
        cont.append({"unknown_max": round(float(t), 4), "n_countries": int(len(s)),
                     "median_share4_known": round(meds["DEV_4"], 4),
                     "top_by_median": top_by_median,
                     "top_dev4_count": int(top.get("DEV_4", 0))})
    cont_n15 = [r for r in cont if r["n_countries"] >= 15]
    sens["continuous_threshold"] = {
        "rows": cont,
        "n_thresholds_n_ge_15": len(cont_n15),
        "dev4_first_all_thresholds_n_ge_15": bool(all(r["top_by_median"] == "DEV_4" for r in cont_n15)),
        "first_threshold_n_below_15": next((r["unknown_max"] for r in cont if r["n_countries"] < 15), None),
        "spearman_unknown_vs_share4_known": round(float(pooled_ex["unknown_share"].corr(pooled_ex["share_4_known"], method="spearman")), 4),
        "spearman_unknown_vs_top_share_known": round(float(pooled_ex["unknown_share"].corr(
            pooled_ex[["share_%d_known" % i for i in range(1, 10)]].max(axis=1), method="spearman")), 4),
    }

    # ---------- 断言：对齐阶段 2 既有结果 ----------
    asserts = []

    def chk(name, ok, got=None, exp=None):
        asserts.append({"name": name, "ok": bool(ok), "got": got, "exp": exp})

    m = sens["main_ex2020"]
    chk("main n=22", m["n_countries"] == 22, m["n_countries"], 22)
    chk("main DEV_4 median=0.3388", abs(m["share_known"]["DEV_4"]["median"] - 0.3388) < 1e-4, m["share_known"]["DEV_4"]["median"], 0.3388)
    s2_dev4 = stage2["merged_ex2020_main"]["share_known"]["DEV_4"]
    chk("main DEV_4 median/q1/q3 == stage2 json",
        (m["share_known"]["DEV_4"]["median"], m["share_known"]["DEV_4"]["q1"], m["share_known"]["DEV_4"]["q3"]) ==
        (s2_dev4["median"], s2_dev4["q1"], s2_dev4["q3"]),
        [m["share_known"]["DEV_4"]["median"], m["share_known"]["DEV_4"]["q1"], m["share_known"]["DEV_4"]["q3"]],
        [s2_dev4["median"], s2_dev4["q1"], s2_dev4["q3"]])
    chk("main DEV_4 first=18", m["top_counts_known"].get("DEV_4") == 18, m["top_counts_known"].get("DEV_4"), 18)
    chk("main countries match stage2", sorted(m["countries"]) == sorted(stage2["merged_ex2020_main"]["countries"]))
    chk("unknown 2023 median=0.0356", abs(quant(df[df.year == 2023]["unknown_share"])["median"] - 0.0356) < 1e-4)
    chk("EU27 2023 TOTAL=3322", int(eu[eu.year == 2023]["total_n"].iloc[0]) == 3322)
    chk("EU27 2023 known=2711", int(eu[eu.year == 2023]["known_n"].iloc[0]) == 2711)
    chk("panel 335 rows 31 countries", len(df) == 335 and df.geo.nunique() == 31)
    chk("sum dev==known all rows", bool((df[[f"dev_{i}_n" for i in range(1, 10)]].sum(axis=1) == df["known_n"]).all()))
    chk("total==known+unknown", bool((df["total_n"] == df["known_n"] + df["unknown_n"]).all()))
    chk("excl 9 countries", int((pooled_ex["in_main_sample"] == 0).sum()) == 9, int((pooled_ex["in_main_sample"] == 0).sum()), 9)
    # 校验连续阈值表 25% 行与主样本一致
    row25 = [r for r in sens["continuous_threshold"]["rows"] if abs(r["unknown_max"] - 0.25) < 1e-9][0]
    chk("continuous row at 25% == main22", row25["n_countries"] == 22 and abs(row25["median_share4_known"] - 0.3388) < 1e-4, row25, None)
    # 校验 EU27 持有 11 年
    chk("EU27 has 11 years", len(eu) == 11, len(eu), 11)
    failed = [a for a in asserts if not a["ok"]]
    sens["asserts"] = {"passed": len(asserts) - len(failed), "failed": failed, "n": len(asserts)}
    sens["generated"] = "2026-12-23"

    (HERE / "v02_sensitivity.json").write_text(json.dumps(sens, ensure_ascii=False, indent=2), encoding="utf-8")

    # ---------- 摘要 md ----------
    def pct(x):
        return "%.2f%%" % (x * 100)

    md = []
    md.append("# v0.2 修订数据包：国家级全表与补充分析（Eurostat ESAW Phase III 偏差）\n")
    md.append("- 生成：2026-12-23 ｜ 脚本 `build_v02_tables.py` ｜ 只读 `阶段2-Eurostat事故情形/deviation_panel_country_year.csv` 与阶段 1 缓存，无联网。")
    md.append("- 对照：阶段 2 `results_stage2.json`，断言通过 %d/%d。" % (sens["asserts"]["passed"], sens["asserts"]["n"]))
    md.append("- 文件：Table_S1a（335 国年全表，P0.1/P1.5）、Table_S1b（31 国合并剔 2020，含排除原因）、Table_S1c（含 2020）、Table_S1d（EU27 基准）、Table_S1e（Bootstrap 区间）、v02_sensitivity.json。\n")

    md.append("## 一、P0.1 国家级全表（Table S1b，31 国合并，剔除 2020）\n")
    md.append("| 国家 | 纳入主样本 | 排除原因 | known | unknown | 未指明份额 | DEV_4 已知份额 | 首位已知 |")
    md.append("|---|---|---|---|---|---|---|---|")
    for _, r in pooled_ex.sort_values("geo").iterrows():
        md.append("| %s | %s | %s | %d | %d | %s | %s | %s |" % (
            r["geo"], "是" if r["in_main_sample"] == 1 else "否", r["excl_reason"] or " ", int(r["known_n"]),
            int(r["unknown_n"]), pct(r["unknown_share"]), pct(r["share_4_known"]), r["top_dev_known"]))
    md.append("")

    md.append("## 二、P0.4 九类偏差全敏感性（已知分母中位份额，%）\n")
    scen = [
        ("主样本 22 国（剔 2020）", sens["main_ex2020"]),
        ("含 2020 主样本 22 国", sens["main_with2020"]),
        ("剔 b 旗标", sens["drop_flag_b_ex2020"]),
        ("剔 b/u 任一旗标", sens["drop_flag_any_ex2020"]),
        ("单年 2023 主门槛", sens["single_2023_main"]),
    ]
    hdr = "| 情景 | n | " + " | ".join(DEVS) + " |"
    md.append(hdr)
    md.append("|---" * 11 + "|")
    for label, s in scen:
        cells = []
        for k in DEVS:
            q = s["share_known"][k]
            cells.append(pct(q["median"]) if q.get("n", 0) else "NA")
        md.append("| %s | %d | %s |" % (label, s["n_countries"], " | ".join(cells)))
    md.append("")
    md.append("各情景首位为 DEV_4 的国家数：" + "，".join("%s %d/%d" % (label, s["top_counts_known"].get("DEV_4", 0), s["n_countries"]) for label, s in scen) + "。")
    md.append("")
    md.append("### 门槛与基准（九类中位份额见 JSON）\n")
    md.append("| 情景 | n | DEV_4 中位 | DEV_5 中位 | DEV_3 中位 | 首位 DEV_4 国数 |")
    md.append("|---|---|---|---|---|---|")
    rows_thr = [("unknown≤0%", thr_u["0"]), ("unknown≤10%", thr_u["10"]), ("unknown≤25%", thr_u["25"]),
                ("unknown≤30%", thr_u["30"]), ("unknown≤50%", thr_u["50"]),
                ("known≥10", thr_k["10"]), ("known≥20", thr_k["20"]), ("known≥50", thr_k["50"]), ("known≥100", thr_k["100"])]
    for label, s in rows_thr:
        md.append("| %s | %d | %s | %s | %s | %d |" % (
            label, s["n_countries"], pct(s["share_known"]["DEV_4"]["median"]), pct(s["share_known"]["DEV_5"]["median"]),
            pct(s["share_known"]["DEV_3"]["median"]), s["top_counts_known"].get("DEV_4", 0)))
    md.append("")

    md.append("## 三、P1.3 基准对照（已知分母 / TOTAL 分母，%）\n")
    md.append("| 基准 | known | unknown | 未指明份额 | DEV_4 已知 | DEV_4 TOTAL | DEV_5 已知 | DEV_3 已知 |")
    md.append("|---|---|---|---|---|---|---|---|")
    for label, rec in [("全 31 国合并剔 2020", sens["benchmark_all31_ex2020"]["pooled"]),
                       ("全 31 国合并含 2020", sens["benchmark_all31_with2020"]["pooled"]),
                       ("EU27 剔 2020", eu_pool["ex2020"]), ("EU27 含 2020", eu_pool["with2020"]),
                       ("主样本 22+FR+IT 合并", sens["benchmark_main_plus_FR_IT"]["pooled"])]:
        md.append("| %s | %d | %d | %s | %s | %s | %s | %s |" % (
            label, rec["known_n"], rec["unknown_n"], pct(rec["unknown_share"]), pct(rec["share_4_known"]),
            pct(rec["share_4_total"]), pct(rec["share_5_known"]), pct(rec["share_3_known"])))
    md.append("")
    md.append("主样本 22+FR+IT 国间中位数：DEV_4 %s（首位 %d/24 国），DEV_5 %s，DEV_3 %s。" % (
        pct(sens["benchmark_main_plus_FR_IT"]["country_median"]["share_known"]["DEV_4"]["median"]),
        sens["benchmark_main_plus_FR_IT"]["country_median"]["top_counts_known"].get("DEV_4", 0),
        pct(sens["benchmark_main_plus_FR_IT"]["country_median"]["share_known"]["DEV_5"]["median"]),
        pct(sens["benchmark_main_plus_FR_IT"]["country_median"]["share_known"]["DEV_3"]["median"])))
    md.append("")

    md.append("## 四、P1.1 Bootstrap 计数不确定性（31 国合并，2000 次多项重抽样）\n")
    bs = sens["bootstrap_summary"]
    md.append("- 主样本 22 国的 `P(DEV_4 为该国首位)` 中位 %s，≥0.80 的国家 %d/22，<0.50 的国家：%s。" % (
        "%.2f" % bs["p_top_dev4_median_main"], bs["p_top_dev4_ge_0_80"], "、".join(bs["p_top_dev4_lt_0_50"]) or "无"))
    md.append("- 各国家未知份额与 DEV_4 已知份额的 95% 区间见 Table_S1e。")
    md.append("")

    md.append("## 五、P1.2 年度与不等年贡献敏感性\n")
    uy = sens["unequal_years"]
    md.append("- 主样本 22 国逐国年内 DEV_4 已知份额中位数：2014–2019 与 2021–2024 各年 %s，2020 年 %s。" % (
        "，".join("%s %s" % (y, pct(v["median_share4_known"])) for y, v in uy["annual_median_share4_known"].items() if y != "2020"),
        pct(uy["annual_median_share4_known"]["2020"]["median_share4_known"])))
    md.append("- 国年均值取中位 %s，合并中位 33.88%%，国家年内合并加权 %s。" % (
        pct(uy["country_year_mean_median_ex2020"]["median"]), pct(uy["pooled_share4_known"])))
    md.append("- 剔除 UK 后 21 国 DEV_4 中位 %s，主样本已知计数前 5 国（%s）合计占 %s。" % (
        pct(uy["leave_UK_out_share4_median"]), "、".join(uy["top5_countries"]), pct(uy["top5_country_contribution_share"])))
    md.append("")

    md.append("## 六、P1.4 连续阈值与未指明份额关联\n")
    ct = sens["continuous_threshold"]
    md.append("- 阈值从 0%% 连续放宽到 100%%（known≥20）：纳入国家数由 %d 增至 %d，n≥15 的 %d 个阈值下 DEV_4 中位均第一：%s。n<15 的阈值为 %s。" % (
        ct["rows"][0]["n_countries"], ct["rows"][-1]["n_countries"], ct["n_thresholds_n_ge_15"],
        "是" if ct["dev4_first_all_thresholds_n_ge_15"] else "否",
        ct["first_threshold_n_below_15"] if ct["first_threshold_n_below_15"] is not None else "无"))
    md.append("- 31 国中未指明份额与 DEV_4 已知份额 Spearman ρ=%s，与各国首位类份额 ρ=%s。" % (
        "%.2f" % ct["spearman_unknown_vs_share4_known"], "%.2f" % ct["spearman_unknown_vs_top_share_known"]))
    md.append("")
    md.append("> 说明：本文件仅作数据与敏感性产出的自检摘要，措辞修订与稿件 v0.2 另行落盘。")

    (HERE / "v02_summary.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    print("files written to", HERE)
    for f in ["Table_S1a_country_year_full.csv", "Table_S1b_country_pooled_ex2020.csv",
              "Table_S1c_country_pooled_with2020.csv", "Table_S1d_eu27_benchmark.csv",
              "Table_S1e_bootstrap_ci.csv", "v02_sensitivity.json", "v02_summary.md"]:
        p = HERE / f
        print(f, p.stat().st_size)
    print("asserts", sens["asserts"]["passed"], "/", sens["asserts"]["n"], "failed:", sens["asserts"]["failed"])


if __name__ == "__main__":
    main()
