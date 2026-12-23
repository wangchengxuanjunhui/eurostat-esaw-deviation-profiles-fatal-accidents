# -*- coding: utf-8 -*-
"""round-006 候选 2 · 阶段 2：Eurostat ESAW 事故偏差情形（hsw_ph3_06）国家年面板与首轮跨国分布。

只读阶段 1 缓存（_cache/ph3_06_fat_nr_all.json），不联网。
主口径（按阶段 1 简报第 6 节收窄）：
  1) 已知偏差内份额 share_k = DEV_k / Σ DEV_1..9（剔除未指明偏差的隐性未知）；
  2) 未指明份额 unknown_share = 1 − ΣDEV / TOTAL，逐国逐年单列；
  3) 国家多年合并（2014–2024，主口径剔 2020 年，含 2020 作敏感性）；
     主样本纳入门槛：已知偏差致死事故合计 >= 20 例且未指明份额 <= 25%；
     门槛 0/10/30/50%（未知）与 10/50/100（已知计数）作敏感性；
  4) 以 TOTAL 为分母的官方口径对照；
  5) 旗标（b/u）国家年统计与剔除敏感性；
  6) 与阶段 1 feasibility/metadata 的重叠指标做断言交叉核对。
输出：deviation_panel_country_year.csv、results_stage2.json。
"""
import json, collections
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
STAGE1 = HERE.parent / "阶段1-Eurostat事故情形"
CACHE_F = STAGE1 / "_cache" / "ph3_06_fat_nr_all.json"
FEAS = STAGE1 / "feasibility_phase3.json"
META = STAGE1 / "metadata_phase3.json"
OUT_CSV = HERE / "deviation_panel_country_year.csv"
OUT_JSON = HERE / "results_stage2.json"

DEVS = ["DEV_%d" % i for i in range(1, 10)]
YEARS = list(range(2014, 2025))
MAIN_KNOWN_MIN = 20
MAIN_UNK_MAX = 0.25


def unpack(d):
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
    flags = []
    for k, f in (d.get("status") or {}).items():
        pos = int(k)
        rec = {dim: rev[dim][pos // strides[dim] % sizes[ids.index(dim)]] for dim in ids}
        flags.append((rec, f))
    return rows, flags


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


def main():
    d = json.loads(CACHE_F.read_text(encoding="utf-8"))
    vrows, flags = unpack(d)
    ids = d["id"]

    panel = {}
    flag_by_geo_year = collections.defaultdict(set)
    flag_all = collections.Counter()
    country_flag_cells = collections.Counter()
    for rec, v in vrows:
        g = rec["geo"]
        if not (len(g) == 2 and g.isalpha() and g.isupper()):
            continue
        y = int(rec["time"])
        panel.setdefault((g, y), {})[rec["deviatn"]] = v
    for rec, f in flags:
        g, y = rec["geo"], int(rec["time"])
        chars = [ch for ch in str(f) if ch in ("b", "u")]
        for ch in chars:
            flag_all[(y, ch)] += 1
        if not (len(g) == 2 and g.isalpha() and g.isupper()):
            continue
        flag_by_geo_year[(g, y)].update(chars)
        for ch in chars:
            country_flag_cells[(y, ch)] += 1
    n_p = sum(1 for (_, f) in flag_all if f == "p")

    recs = []
    for (g, y) in sorted(panel):
        dd = panel[(g, y)]
        if "TOTAL" not in dd:
            continue
        total = float(dd["TOTAL"])
        dev = {k: float(dd.get(k, 0.0)) for k in DEVS}
        known = sum(dev.values())
        unknown = total - known
        fs = flag_by_geo_year.get((g, y), set())
        row = {
            "geo": g, "year": y,
            "total_n": int(round(total)),
            "known_n": int(round(known)),
            "unknown_n": int(round(unknown)),
            "unknown_share": round(unknown / total, 4) if total > 0 else np.nan,
            "flag_b": int("b" in fs),
            "flag_u": int("u" in fs),
        }
        for k in DEVS:
            row["dev_%s_n" % k.split("_")[1]] = int(round(dev[k]))
        for k in DEVS:
            row["share_%s_known" % k.split("_")[1]] = (
                round(dev[k] / known, 4) if known > 0 else np.nan
            )
        for k in DEVS:
            row["share_%s_total" % k.split("_")[1]] = (
                round(dev[k] / total, 4) if total > 0 else np.nan
            )
        recs.append(row)
    df = pd.DataFrame(recs)
    df["flag_any"] = ((df["flag_b"] == 1) | (df["flag_u"] == 1)).astype(int)

    def merged(df_sub):
        """按 geo 合并多年：返回 total/known/unknown_share 与九类 known-share / total-share。"""
        g = df_sub.groupby("geo")
        m = g[["total_n", "known_n"] + ["dev_%d_n" % i for i in range(1, 10)]].sum()
        m["unknown_n"] = m["total_n"] - m["known_n"]
        m["unknown_share"] = m["unknown_n"] / m["total_n"]
        for i in range(1, 10):
            m["share_known_%d" % i] = m["dev_%d_n" % i] / m["known_n"]
            m["share_total_%d" % i] = m["dev_%d_n" % i] / m["total_n"]
        return m

    def dist_from_merged(m, mask):
        mm = m[mask]
        out = {
            "n_countries": int(len(mm)),
            "unknown_share": quant(mm["unknown_share"].tolist()),
            "share_known": {},
            "share_total": {},
        }
        for i in range(1, 10):
            out["share_known"]["DEV_%d" % i] = quant(mm["share_known_%d" % i].tolist())
            out["share_total"]["DEV_%d" % i] = quant(mm["share_total_%d" % i].tolist())
        top = mm[["share_known_%d" % i for i in range(1, 10)]].idxmax(axis=1)
        top = top.str.replace("share_known_", "DEV_", regex=False)
        out["top_dev_counts"] = dict(collections.Counter(top.tolist()))
        tops = mm[["share_known_%d" % i for i in range(1, 10)]].max(axis=1)
        out["top_share_known"] = quant(tops.tolist())
        tops_t = mm[["share_total_%d" % i for i in range(1, 10)]].max(axis=1)
        out["top_share_total"] = quant(tops_t.tolist())
        return out

    # ---- 逐国合并：主口径剔 2020 ----
    df_ex20 = df[df["year"] != 2020]
    m_ex = merged(df_ex20)
    m_in = merged(df)
    main_mask = (m_ex["known_n"] >= MAIN_KNOWN_MIN) & (m_ex["unknown_share"] <= MAIN_UNK_MAX)
    df["in_main_sample"] = df["geo"].map(main_mask).astype(int)
    df = df.sort_values(["geo", "year"]).reset_index(drop=True)
    df.to_csv(OUT_CSV, index=False, encoding="utf-8-sig")

    res = {"generated": "2026-12-23", "dataset": "hsw_ph3_06", "severity": "FAT",
           "nace_r2": "TOTAL", "sex": "T", "age": "TOTAL", "unit": "NR"}

    # ---- 面板概况 ----
    by_year = {}
    for y in YEARS:
        sub = df[df["year"] == y]
        by_year[str(y)] = {
            "n_countries": int(sub["geo"].nunique()),
            "total_n": int(sub["total_n"].sum()),
            "median_country_total": float(sub["total_n"].median()),
            "n_flag_b": int(sub["flag_b"].sum()),
            "n_flag_u": int(sub["flag_u"].sum()),
            "n_flag_any": int(sub["flag_any"].sum()),
        }
    b_cells_country = {str(y): int(v) for y, v in sorted(
        (y, c) for (y, ch), c in country_flag_cells.items() if ch == "b")}
    u_cells_country = {str(y): int(v) for y, v in sorted(
        (y, c) for (y, ch), c in country_flag_cells.items() if ch == "u")}
    res["panel"] = {
        "n_rows": int(len(df)),
        "n_countries": int(df["geo"].nunique()),
        "years": YEARS,
        "by_year": by_year,
        "n_country_years_flag_b": int(df["flag_b"].sum()),
        "n_country_years_flag_u": int(df["flag_u"].sum()),
        "b_cells_by_year_country": b_cells_country,
        "u_cells_by_year_country": u_cells_country,
        "country_b_cells_total": int(sum(b_cells_country.values())),
        "country_u_cells_total": int(sum(u_cells_country.values())),
        "all_geo_b_cells_total": int(sum(c for (y, ch), c in flag_all.items() if ch == "b")),
        "all_geo_u_cells_total": int(sum(c for (y, ch), c in flag_all.items() if ch == "u")),
        "all_geo_p_cells_total": int(n_p),
        "all_geo_flags_by_year_flag": {
            "%d_%s" % (y, ch): int(c) for (y, ch), c in sorted(flag_all.items())},
    }
    # 2020 年 b 旗标：拆成 29 国 + EU27_2020 聚合，FI 当年无 b
    s2020 = df[df["year"] == 2020]
    res["panel"]["y2020_countries_with_b"] = sorted(
        s2020.loc[s2020["flag_b"] == 1, "geo"].tolist())
    res["panel"]["y2020_countries_without_b"] = sorted(
        s2020.loc[s2020["flag_b"] == 0, "geo"].tolist())

    # ---- 逐年未指明份额分布 ----
    unk_by_year = {}
    for y in YEARS:
        sub = df[df["year"] == y]
        u = sub["unknown_share"].astype(float).tolist()
        unk_by_year[str(y)] = {
            "n_countries": len(u),
            "median": round(float(np.median(u)), 4),
            "q1": round(float(np.percentile(u, 25)), 4),
            "q3": round(float(np.percentile(u, 75)), 4),
            "min": round(float(min(u)), 4),
            "max": round(float(max(u)), 4),
            "n_gt_10pct": int(sum(1 for x in u if x > 0.10)),
            "n_gt_25pct": int(sum(1 for x in u if x > 0.25)),
            "n_gt_50pct": int(sum(1 for x in u if x > 0.50)),
        }
    res["unknown_share_by_year"] = unk_by_year

    # ---- 2023 单年各国未指明份额表 ----
    s2023 = df[df["year"] == 2023].set_index("geo")
    res["unknown_2023_by_country"] = {
        g: {"total": int(s2023.loc[g, "total_n"]),
            "known": int(s2023.loc[g, "known_n"]),
            "unknown": int(s2023.loc[g, "unknown_n"]),
            "unknown_share": float(s2023.loc[g, "unknown_share"])}
        for g in sorted(s2023.index)
    }

    # ---- 主分析：剔 2020 合并主样本 ----
    res["merged_ex2020_main"] = dist_from_merged(m_ex, main_mask)
    res["merged_ex2020_main"]["criteria"] = {
        "exclude_year": 2020, "known_min": MAIN_KNOWN_MIN, "unknown_share_max": MAIN_UNK_MAX}
    res["merged_ex2020_main"]["countries"] = sorted(m_ex[main_mask].index.tolist())
    res["merged_ex2020_main"]["excluded_countries"] = sorted(m_ex[~main_mask].index.tolist())
    country_top = {}
    for g in m_ex.index:
        kn = int(m_ex.loc[g, "known_n"])
        if kn <= 0:
            country_top[g] = {"known_n": 0,
                              "unknown_share": round(float(m_ex.loc[g, "unknown_share"]), 4),
                              "top_dev": None, "top_share_known": None, "top_share_total": None}
            continue
        sk = [float(m_ex.loc[g, "share_known_%d" % i]) for i in range(1, 10)]
        st = [float(m_ex.loc[g, "share_total_%d" % i]) for i in range(1, 10)]
        country_top[g] = {
            "known_n": kn,
            "unknown_share": round(float(m_ex.loc[g, "unknown_share"]), 4),
            "top_dev": "DEV_%d" % (1 + int(np.argmax(sk))),
            "top_share_known": round(max(sk), 4),
            "top_share_total": round(max(st), 4),
        }
    res["merged_ex2020_main"]["country_top"] = country_top

    # ---- 含 2020 合并 ----
    mask_in = (m_in["known_n"] >= MAIN_KNOWN_MIN) & (m_in["unknown_share"] <= MAIN_UNK_MAX)
    res["merged_with2020_main"] = dist_from_merged(m_in, mask_in)
    res["merged_with2020_main"]["countries"] = sorted(m_in[mask_in].index.tolist())

    # ---- 门槛敏感性（均在剔 2020 合并样本上） ----
    sens = {"unknown_share_max": {}, "known_min": {}}
    for thr in [0.0, 0.10, 0.25, 0.30, 0.50]:
        mm = m_ex[(m_ex["known_n"] >= MAIN_KNOWN_MIN) & (m_ex["unknown_share"] <= thr)]
        sens["unknown_share_max"]["%.2f" % thr] = {
            "n_countries": int(len(mm)),
            "share_known_median": {
                "DEV_%d" % i: round(float(mm["share_known_%d" % i].median()), 4)
                for i in range(1, 10)} if len(mm) else {},
            "unknown_share_median": round(float(mm["unknown_share"].median()), 4) if len(mm) else None,
        }
    for thr in [10, 20, 50, 100]:
        mm = m_ex[(m_ex["known_n"] >= thr) & (m_ex["unknown_share"] <= MAIN_UNK_MAX)]
        sens["known_min"][str(thr)] = {
            "n_countries": int(len(mm)),
            "share_known_median": {
                "DEV_%d" % i: round(float(mm["share_known_%d" % i].median()), 4)
                for i in range(1, 10)} if len(mm) else {},
            "unknown_share_median": round(float(mm["unknown_share"].median()), 4) if len(mm) else None,
        }
    res["threshold_sensitivity"] = sens

    # ---- 旗标剔除敏感性（剔 2020 基础上） ----
    fsens = {}
    for tag, sub in [
        ("excl_2020_drop_flag_b", df_ex20[df_ex20["flag_b"] == 0]),
        ("excl_2020_drop_flag_any", df_ex20[df_ex20["flag_any"] == 0]),
    ]:
        mm_all = merged(sub)
        mm = mm_all[(mm_all["known_n"] >= MAIN_KNOWN_MIN) & (mm_all["unknown_share"] <= MAIN_UNK_MAX)]
        fsens[tag] = {
            "n_countries": int(len(mm)),
            "share_known_median": {
                "DEV_%d" % i: round(float(mm["share_known_%d" % i].median()), 4)
                for i in range(1, 10)} if len(mm) else {},
            "countries": sorted(mm.index.tolist()),
        }
    res["flag_sensitivity"] = fsens

    # ---- 2023 单年主门槛样本 ----
    s23 = s2023.copy()
    mask23 = (s23["known_n"] >= MAIN_KNOWN_MIN) & (s23["unknown_share"] <= MAIN_UNK_MAX)
    s23m = s23[mask23]
    out23 = {
        "n_countries": int(len(s23m)),
        "countries": sorted(s23m.index.tolist()),
        "share_known_median": {
            "DEV_%d" % i: round(float(s23m["share_%d_known" % i].median()), 4)
            for i in range(1, 10)} if len(s23m) else {},
    }
    top23 = s23m[["share_%d_known" % i for i in range(1, 10)]].idxmax(axis=1)
    top23 = top23.str.replace("share_", "DEV_", regex=False).str.replace("_known", "", regex=False)
    out23["top_dev_counts"] = dict(collections.Counter(top23.tolist()))
    res["single_2023_main"] = out23

    # ---- EU27 2023 官方口径核对 ----
    meta = json.loads(META.read_text(encoding="utf-8"))
    feas = json.loads(FEAS.read_text(encoding="utf-8"))
    eu = {}
    for rec, v in vrows:
        if rec["geo"] == "EU27_2020" and rec["time"] == "2023":
            eu[rec["deviatn"]] = float(v)
    eu_tot = eu.get("TOTAL", 0.0)
    eu_shares = {k: round(eu.get(k, 0.0) / eu_tot, 4) for k in DEVS}
    res["eu27_2023"] = {"TOTAL": int(eu_tot),
                        "known": int(sum(eu.get(k, 0.0) for k in DEVS)),
                        "unknown_share": round(1 - sum(eu.get(k, 0.0) for k in DEVS) / eu_tot, 4),
                        "shares_total": eu_shares}

    # ---- 交叉断言（与阶段 1） ----
    checks = []

    def chk(name, cond):
        checks.append({"name": name, "ok": bool(cond)})

    chk("EU27 2023 FAT TOTAL = 3322", int(eu_tot) == 3322)
    chk("EU27 2023 unknown share = 0.184", abs(res["eu27_2023"]["unknown_share"] - 0.184) <= 0.002)
    for k in ["DEV_3", "DEV_4", "DEV_5"]:
        chk("EU27 2023 %s share matches feasibility" % k,
            abs(eu_shares[k] - feas["hsw_ph3_06_2023_FAT"]["EU27_deviation_shares"][k]) <= 0.0002)
    chk("2023 countries = 30", int((df["year"] == 2023).sum()) == 30)
    chk("unknown 2023 median = 0.0356 (metadata)",
        abs(unk_by_year["2023"]["median"] - meta["unknown_share_by_year"]["2023"]["median"]) <= 0.0002)
    chk("unknown 2023 CZ = 1.0", abs(res["unknown_2023_by_country"]["CZ"]["unknown_share"] - 1.0) < 1e-9)
    chk("unknown 2023 NL = 0.6452",
        abs(res["unknown_2023_by_country"]["NL"]["unknown_share"] - 0.6452) <= 0.0002)
    chk("unknown 2023 HR = 0.5814",
        abs(res["unknown_2023_by_country"]["HR"]["unknown_share"] - 0.5814) <= 0.0002)
    chk("2020 b flags = 300 (all geo, incl EU27_2020)",
        res["panel"]["all_geo_flags_by_year_flag"].get("2020_b") == 300)
    chk("total flagged cells = 420 (all geo)",
        res["panel"]["all_geo_b_cells_total"] + res["panel"]["all_geo_u_cells_total"] == 420)
    chk("country-level b cells total = 360",
        res["panel"]["country_b_cells_total"] == 360)
    chk("country-level u cells total = 0",
        res["panel"]["country_u_cells_total"] == 0)
    chk("2020 country b = 290 (29 countries), FI is the only country without b",
        res["panel"]["b_cells_by_year_country"].get("2020") == 290
        and res["panel"]["y2020_countries_without_b"] == ["FI"])
    chk("335 country-year rows", len(df) == 335)
    chk("31 countries", int(df["geo"].nunique()) == 31)
    chk("no negative unknown", int((df["unknown_n"] < 0).sum()) == 0)
    chk("main sample non-empty and <= 31", 0 < int(main_mask.sum()) <= 31)
    chk("all main-sample countries have unknown_share <= 0.25",
        bool((m_ex.loc[main_mask, "unknown_share"] <= MAIN_UNK_MAX).all()))

    res["asserts"] = {"n": len(checks), "failed": [c["name"] for c in checks if not c["ok"]],
                      "passed": sum(1 for c in checks if c["ok"]), "items": checks}

    OUT_JSON.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")

    # ---- 控制台摘要 ----
    summary = {
        "panel_rows": res["panel"]["n_rows"],
        "main_n": res["merged_ex2020_main"]["n_countries"],
        "main_countries": res["merged_ex2020_main"]["countries"],
        "main_excluded": res["merged_ex2020_main"]["excluded_countries"],
        "main_share_known_median": {
            k: v["median"] for k, v in res["merged_ex2020_main"]["share_known"].items()},
        "main_share_total_median": {
            k: v["median"] for k, v in res["merged_ex2020_main"]["share_total"].items()},
        "main_top_dev_counts": res["merged_ex2020_main"]["top_dev_counts"],
        "main_unknown_median": res["merged_ex2020_main"]["unknown_share"]["median"],
        "with2020_n": res["merged_with2020_main"]["n_countries"],
        "single2023_n": res["single_2023_main"]["n_countries"],
        "single2023_med": res["single_2023_main"]["share_known_median"],
        "unknown_2023": {k: v for k, v in unk_by_year["2023"].items()},
        "thresholds": {
            "unknown_share_max": {k: v["n_countries"] for k, v in sens["unknown_share_max"].items()},
            "known_min": {k: v["n_countries"] for k, v in sens["known_min"].items()},
        },
        "flag_sens_n": {k: v["n_countries"] for k, v in fsens.items()},
        "asserts": {"n": res["asserts"]["n"], "passed": res["asserts"]["passed"],
                    "failed": res["asserts"]["failed"]},
    }
    print(json.dumps(summary, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
