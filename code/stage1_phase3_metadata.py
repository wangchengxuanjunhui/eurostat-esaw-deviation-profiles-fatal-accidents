# -*- coding: utf-8 -*-
"""round-006 候选 2 · ESAW Phase III（hsw_ph3_06 deviation）元数据与口径核查。

只读 Eurostat API，缓存原始 JSON 到 _cache/。输出 metadata_phase3.json。
核查：
  1. deviatn 类别完整清单（确认无 UNK 类别；TOTAL − ΣDEV_1..9 = 未指明偏差）；
  2. 2023 各国 FAT/D_GE4 的未指明份额（implicit unknown share）分布；
  3. 2014–2024 各国年 unknown 份额与 b/p 旗标；
  4. RT_INC 在各 nace_r2 上的可得性（标准化率只适用于哪些 NACE 口径）；
  5. 与 hsw_ph3_06 数据 DOI / 更新时间。
"""
import json, urllib.request, urllib.parse, collections, statistics as st
from pathlib import Path

HERE = Path(__file__).resolve().parent
CACHE = HERE / "_cache"
OUT = HERE / "metadata_phase3.json"
CACHE.mkdir(exist_ok=True)

DEV = ["TOTAL"] + ["DEV_%d" % i for i in range(1, 10)]


def ea(ds, params, tag):
    q = {"format": "JSON", "lang": "EN"}
    q.update(params)
    url = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/%s?%s" % (
        ds, urllib.parse.urlencode(q, doseq=True))
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=90) as r:
        raw = r.read()
    (CACHE / (tag + ".json")).write_bytes(raw)
    return json.loads(raw.decode("utf-8"))


def unpack(d):
    ids = d["id"]; sizes = d["size"]
    strides = {}
    s = 1
    for dim in reversed(ids):
        strides[dim] = s
        s *= sizes[ids.index(dim)]
    rev = {}
    for dim in ids:
        cat = d["dimension"][dim]["category"]
        idx = cat.get("index", {})
        if isinstance(idx, list):
            idx = {k: i for i, k in enumerate(idx)}
        rev[dim] = {i: n for n, i in idx.items()}
    rows = []
    for k, v in d.get("value", {}).items():
        pos = int(k)
        rec = {dim: rev[dim][pos // strides[dim] % sizes[ids.index(dim)]] for dim in ids}
        rows.append((rec, v))
    return rows


def is_country(g):
    return len(g) == 2 and g.isalpha() and g.isupper()


def main():
    out = {"generated": "2026-12-23", "source": "Eurostat dissemination API (read-only)"}
    # 1. hsw_ph3_06 全部年份、全部 deviatn、FAT NR, nace TOTAL, sex T, age TOTAL
    d = ea("hsw_ph3_06", {
        "deviatn": DEV, "severity": "FAT", "nace_r2": "TOTAL", "sex": "T",
        "age": "TOTAL", "unit": "NR"}, "ph3_06_fat_nr_all")
    out["dataset"] = {
        "id": d.get("extension", {}).get("id"),
        "label": d.get("label"),
        "updated": d.get("updated"),
        "doi": "10.2908/HSW_PH3_06",
        "id_order": d["id"],
        "sizes": d["size"],
        "deviatn_labels": d["dimension"]["deviatn"]["category"].get("label", {}),
    }
    rows = unpack(d)
    # unknown per geo-year
    by = collections.defaultdict(dict)
    for r, v in rows:
        if is_country(r["geo"]):
            by[r["geo"]].setdefault(r["time"], {})[r["deviatn"]] = float(v)
    unk = {}
    for g, years in by.items():
        for t, dd in years.items():
            tot = dd.get("TOTAL")
            known = sum(dd.get("DEV_%d" % i, 0.0) for i in range(1, 10))
            if tot is not None and tot > 0:
                unk.setdefault(t, {})[g] = {
                    "total": tot, "known": known,
                    "unknown": round(tot - known, 6),
                    "unknown_share": round((tot - known) / tot, 4),
                }
    out["unknown_share_by_year"] = {}
    for t in sorted(unk):
        vals = [v["unknown_share"] for v in unk[t].values()]
        out["unknown_share_by_year"][t] = {
            "n_countries": len(vals),
            "median": round(st.median(vals), 4),
            "min": round(min(vals), 4), "max": round(max(vals), 4),
            "n_gt_10pct": sum(1 for x in vals if x > 0.10),
            "n_gt_25pct": sum(1 for x in vals if x > 0.25),
            "n_gt_50pct": sum(1 for x in vals if x > 0.50),
            "top5": sorted(vals, reverse=True)[:5],
        }
    out["unknown_2023_by_country"] = dict(sorted(unk.get("2023", {}).items()))
    # flags
    stt = d.get("status") or {}
    flag_years = collections.Counter()
    flag_cells = []
    for k, f in stt.items():
        pos = int(k)
        ids = d["id"]; sizes = d["size"]
        strides = {}
        s = 1
        for dim in reversed(ids):
            strides[dim] = s
            s *= sizes[ids.index(dim)]
        rev = {}
        for dim in ids:
            cat = d["dimension"][dim]["category"]
            idx = cat.get("index", {})
            if isinstance(idx, list):
                idx = {k2: i for i, k2 in enumerate(idx)}
            rev[dim] = {i: n for n, i in idx.items()}
        rec = {dim: rev[dim][pos // strides[dim] % sizes[ids.index(dim)]] for dim in ids}
        flag_years[(rec["time"], f)] += 1
        if len(flag_cells) < 60:
            flag_cells.append({"geo": rec["geo"], "time": rec["time"], "deviatn": rec["deviatn"], "flag": f})
    out["flags_ph3_06_fat_nr"] = {
        "total_flagged_cells": len(stt),
        "by_year_flag": {"%s_%s" % k: v for k, v in sorted(flag_years.items())},
        "sample": flag_cells,
    }
    # 2. RT_INC / PC availability and nace coverage: hsw_ph3_06, 2023, FAT, EU27 + DE, all nace
    d2 = ea("hsw_ph3_06", {
        "deviatn": ["TOTAL", "DEV_4"], "severity": "FAT", "nace_r2": ["TOTAL", "A_C-N"],
        "sex": "T", "age": "TOTAL", "unit": ["NR", "RT_INC", "PC"], "geo": ["EU27_2020", "DE"], "time": "2023"},
        "ph3_06_units_nace_2023")
    out["units_nace_2023"] = {}
    for r, v in unpack(d2):
        out["units_nace_2023"].setdefault("%s|%s|%s" % (r["geo"], r["nace_r2"], r["unit"]), {})[r["deviatn"]] = v
    # 3. nace dimension values available when RT_INC requested for DE 2023
    d3 = ea("hsw_ph3_06", {
        "deviatn": "TOTAL", "severity": "FAT", "sex": "T", "age": "TOTAL",
        "unit": "RT_INC", "geo": "DE", "time": "2023"}, "ph3_06_rtinc_nace_de")
    out["rtinc_nace_values_present"] = {
        "size": d3["size"],
        "nace_labels": d3["dimension"]["nace_r2"]["category"].get("label", {}),
        "n_values": len(d3.get("value", {})),
    }
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    slim = {k: out[k] for k in ("dataset", "unknown_share_by_year", "units_nace_2023", "rtinc_nace_values_present", "flags_ph3_06_fat_nr")}
    print(json.dumps(slim, ensure_ascii=False, indent=1)[:6000])
    print("unknown_2023_top:", sorted(((v["unknown_share"], g, int(v["total"])) for g, v in out["unknown_2023_by_country"].items()), reverse=True)[:10])


if __name__ == "__main__":
    main()
