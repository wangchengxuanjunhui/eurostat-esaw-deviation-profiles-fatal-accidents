# -*- coding: utf-8 -*-
"""round-006 候选 2 · ESAW Phase III（hsw_ph3_01 / hsw_ph3_06）可行性前置核查。

只读 Eurostat API，不联网改任何稿件/台账/锁。
输出：feasibility_phase3.json + _cache/*.json
核查点：
  A. hsw_ph3_01（workstation）与 hsw_ph3_06（deviation）的维度、单位与地理覆盖；
  B. 致死（FAT）NR 计数按国家/年份的可用性（有值国家数、总量、零/缺失）；
  C. 2023 年 FAT 按 deviatn 分布的跨国覆盖；
  D. 2023 年 hsw_ph3_01 FAT 计数按年龄组的可用性。
"""
import json, urllib.request, urllib.parse, collections, statistics as st
from pathlib import Path

HERE = Path(__file__).resolve().parent
CACHE = HERE / "_cache"
OUT = HERE / "feasibility_phase3.json"
CACHE.mkdir(exist_ok=True)


def ea(ds, params, tag):
    q = {"format": "JSON", "lang": "EN"}
    q.update(params)
    url = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/%s?%s" % (
        ds, urllib.parse.urlencode(q, doseq=True))
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=75) as r:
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
        cats = d["dimension"][dim]["category"]
        idx = cats.get("index", {})
        if isinstance(idx, list):
            idx = {k: i for i, k in enumerate(idx)}
        rev[dim] = {i: n for n, i in idx.items()}
    rows = []
    for k, v in d.get("value", {}).items():
        pos = int(k)
        rec = {dim: rev[dim][pos // strides[dim] % sizes[ids.index(dim)]] for dim in ids}
        rows.append((rec, v))
    return rows


def labels_of(d, dim):
    return d["dimension"][dim]["category"].get("label", {})


def is_country(g):
    return len(g) == 2 and g.isalpha() and g.isupper()


def main():
    out = {"generated": "2026-12-23", "datasets": {}}

    # --- A. hsw_ph3_01 维度 + 单位 + 国家覆盖（severity=FAT/D_GE4, unit=NR/RT_INC/PC, sex=T, age=TOTAL, nace=TOTAL, wrkstat=TOTAL）
    d1 = ea("hsw_ph3_01", {
        "wrkstat": "TOTAL", "severity": ["FAT", "D_GE4"], "nace_r2": "TOTAL",
        "sex": "T", "age": "TOTAL", "unit": ["NR", "RT_INC", "PC"]}, "ph3_01_agg")
    out["datasets"]["hsw_ph3_01"] = {
        "id": d1["id"], "size": d1["size"],
        "units": sorted(labels_of(d1, "unit").items()),
        "nace_n": d1["size"][d1["id"].index("nace_r2")],
        "geos_total": d1["size"][d1["id"].index("geo")],
        "years": sorted({r["time"] for r, _ in unpack(d1)}),
    }
    rows1 = unpack(d1)
    # unit 可用性：按 geo 统计出现过哪些 unit（NR/RT_INC/PC 有值）
    units_by_geo = collections.defaultdict(set)
    fat_nr = collections.defaultdict(dict)   # geo -> time -> value
    dge4_nr = collections.defaultdict(dict)
    for r, v in rows1:
        g = r["geo"]
        if not is_country(g):
            continue
        units_by_geo[g].add((r["severity"], r["unit"]))
        if r["severity"] == "FAT" and r["unit"] == "NR":
            fat_nr[g][r["time"]] = float(v)
        if r["severity"] == "D_GE4" and r["unit"] == "NR":
            dge4_nr[g][r["time"]] = float(v)
    out["hsw_ph3_01"] = {
        "countries_with_FAT_NR": len(fat_nr),
        "countries_with_DGE4_NR": len(dge4_nr),
        "countries_with_FAT_RTINC": sum(1 for g, s in units_by_geo.items() if ("FAT", "RT_INC") in s),
        "countries_with_FAT_PC": sum(1 for g, s in units_by_geo.items() if ("FAT", "PC") in s),
        "by_year_FAT_NR": {},
    }
    for t in sorted({r["time"] for r, _ in rows1}):
        vals = [fat_nr[g][t] for g in fat_nr if t in fat_nr[g]]
        out["hsw_ph3_01"]["by_year_FAT_NR"][t] = {
            "n_countries": len(vals),
            "total_accidents": int(sum(vals)),
            "median": st.median(vals) if vals else None,
            "zero_countries": sum(1 for x in vals if x == 0),
        }

    # --- B. hsw_ph3_06 deviation：标签 + 2023 FAT 分布
    d6 = ea("hsw_ph3_06", {
        "deviatn": ["TOTAL", "DEV_1", "DEV_2", "DEV_3", "DEV_4", "DEV_5", "DEV_6", "DEV_7", "DEV_8", "DEV_9"],
        "severity": "FAT", "nace_r2": "TOTAL", "sex": "T", "age": "TOTAL",
        "unit": "NR", "time": "2023"}, "ph3_06_fat_2023")
    dev_labels = labels_of(d6, "deviatn")
    out["datasets"]["hsw_ph3_06"] = {
        "id": d6["id"], "size": d6["size"], "geos_total": d6["size"][d6["id"].index("geo")],
        "deviatn_labels": dev_labels,
    }
    rows6 = unpack(d6)
    by_geo = collections.defaultdict(dict)
    for r, v in rows6:
        by_geo[r["geo"]][r["deviatn"]] = float(v)
    eu = by_geo.get("EU27_2020", {})
    total_eu = eu.get("TOTAL", 0)
    out["hsw_ph3_06_2023_FAT"] = {
        "EU27_TOTAL": int(total_eu),
        "EU27_deviation_shares": {
            k: round(eu[k] / total_eu, 4) for k in sorted(eu) if k != "TOTAL" and total_eu
        },
        "countries_total_reported": sum(1 for g in by_geo if is_country(g)),
        "countries_with_complete_deviation": sum(
            1 for g in by_geo if is_country(g) and all(
                (g2 := by_geo[g]).get("DEV_%d" % i) is not None for i in range(1, 10))),
    }
    country_devs = {}
    for g in sorted(by_geo):
        if not is_country(g):
            continue
        t = by_geo[g].get("TOTAL")
        if not t:
            continue
        country_devs[g] = {
            "total": int(t),
            "top": max((("DEV_%d" % i, by_geo[g].get("DEV_%d" % i, 0)) for i in range(1, 10)),
                       key=lambda x: x[1])[0],
        }
    out["hsw_ph3_06_2023_FAT"]["country_top_deviation"] = country_devs
    top_counts = collections.Counter(v["top"] for v in country_devs.values())
    out["hsw_ph3_06_2023_FAT"]["top_deviation_hist"] = dict(top_counts)

    # --- C. 2023 hsw_ph3_01 FAT 按年龄组（NR）
    d1a = ea("hsw_ph3_01", {
        "wrkstat": "TOTAL", "severity": "FAT", "nace_r2": "TOTAL", "sex": "T",
        "age": ["Y_LT25", "Y25-54", "Y_GE55", "TOTAL"], "unit": "NR", "time": "2023"},
        "ph3_01_fat_age_2023")
    age_by_geo = collections.defaultdict(dict)
    for r, v in unpack(d1a):
        age_by_geo[r["geo"]][r["age"]] = float(v)
    out["hsw_ph3_01_2023_FAT_age"] = {
        "countries_with_Y_LT25": sum(1 for g in age_by_geo if is_country(g) and age_by_geo[g].get("Y_LT25") is not None),
        "countries_with_Y_GE55": sum(1 for g in age_by_geo if is_country(g) and age_by_geo[g].get("Y_GE55") is not None),
        "EU27": {k: age_by_geo.get("EU27_2020", {}).get(k) for k in ("Y_LT25", "Y25-54", "Y_GE55", "TOTAL")},
    }

    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k != "hsw_ph3_01" or True}, ensure_ascii=False, indent=2)[:4000])


if __name__ == "__main__":
    main()
