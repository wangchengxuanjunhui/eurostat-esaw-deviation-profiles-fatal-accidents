# 阶段 2 · 数据字典：Eurostat ESAW 欧洲致死职业事故偏差情形面板（2014–2024）

> 2026-12-23 ｜ round-006 候选 2 ｜ 离线构建自阶段 1 缓存 `_cache/ph3_06_fat_nr_all.json`（Eurostat dissemination API 原始只读响应，本轮未重新联网）
> 脚本：`build_deviation_panel.py` → `deviation_panel_country_year.csv`、`results_stage2.json`

## 1. 数据来源与口径

- 数据集：Eurostat ESAW Phase III `hsw_ph3_06`（Accidents at work by sex, age, severity, NACE Rev. 2 activity and deviation），数据 DOI `10.2908/HSW_PH3_06`，更新时间 2026-10-21，参考期 2014–2024。
- 筛选维度：`deviatn` 取 TOTAL 与 DEV_1–DEV_9 共 10 类，`severity=FAT`（致死，事故后 1 年内死亡），`nace_r2=TOTAL`，`sex=T`，`age=TOTAL`，`unit=NR`（计数），`geo` 取两字母国家代码，`time` 为 2014–2024。
- `deviatn` 维度没有独立的 UNK 类别。未指明偏差（implicit unknown）为 `TOTAL − Σ DEV_1..9`，未指明份额为 `未指明数 / TOTAL`。
- 已知偏差内份额：`share_k_known = DEV_k / Σ DEV_1..9`，仅在已知偏差合计大于 0 时计算。
- 官方口径份额：`share_k_total = DEV_k / TOTAL`，与 Eurostat 官方 PC 单位同分母，作为对照保留。
- 发布状态旗标：`b` 表示时间序列断点，`u` 表示低可靠性。面板按国家年汇总任一单元格是否带旗标。

## 2. 面板规模

- `deviation_panel_country_year.csv` 共 335 行，维度为国家 × 年份，覆盖 31 个国家代码、11 个年份（2014–2024）。
- 国家年份分布：2014–2018 年每年 31 国，2019–2024 年每年 30 国（英国缺 2019–2024 年）。
- 覆盖国家：AT BE BG CH CY CZ DE DK EE EL ES FI FR HR HU IE IS IT LT LU LV MT NL NO PL PT RO SE SI SK UK。
- 每行 10 个 deviatn 类别齐全，无缺失单元格，无负的未指明数。

## 3. 字段说明

| 字段 | 类型 | 说明 |
|---|---|---|
| geo | 字符 | 两字母国家代码 |
| year | 整数 | 年份，2014–2024 |
| total_n | 整数 | TOTAL 致死事故计数（含未指明偏差） |
| dev_1_n 至 dev_9_n | 整数 | DEV_1 至 DEV_9 各类偏差的致死事故计数 |
| known_n | 整数 | 已知偏差合计，DEV_1 至 DEV_9 之和 |
| unknown_n | 整数 | 未指明偏差计数，TOTAL 减 known_n |
| unknown_share | 数值 | 未指明份额，unknown_n / total_n |
| share_1_known 至 share_9_known | 数值 | 已知偏差内份额，DEV_k / known_n，known_n 为 0 时为空 |
| share_1_total 至 share_9_total | 数值 | 官方口径份额，DEV_k / total_n |
| flag_b | 0/1 | 该国家年任一 deviatn 单元格带 `b` 断点旗标 |
| flag_u | 0/1 | 该国家年任一 deviatn 单元格带 `u` 低可靠性旗标 |
| flag_any | 0/1 | flag_b 或 flag_u 为 1 |
| in_main_sample | 0/1 | 该国是否进入主样本（剔 2020 合并后 known_n ≥ 20 且 unknown_share ≤ 25%） |

## 4. 缺失与旗标实测

- 全 geo（含 EU27_2020、EU27_2007、EU28 三个聚合代码）带旗标单元格共 420 个：`b` 370 个、`u` 50 个，无 `p` 旗标。
- 国家层面：`b` 共 360 个单元格，`u` 为 0 个（50 个 `u` 全部落在 EU27_2007 与 EU28 两个聚合代码上，EU27_2007 30 个、EU28 20 个，年份为 2014、2018、2019）。
- 2020 年 `b` 旗标 300 个单元格按 geo 拆分为 29 个国家 × 10 类 = 290 个加 EU27_2020 × 10 类 = 10 个。FI 是 2020 年唯一没有 `b` 旗标的报送国家。阶段 1 简报所述“2020 年 30 国 × 10 类共 300 个单元格全部带 b”经本阶段按 geo 分拆后修正为上述表述，面板仍将 2020 年整体处理为断点年并在主分析剔除。
- 国家层面 `b` 年度分布（单元格数）：2017 年 30（3 国）、2019 年 10（1 国）、2020 年 290（29 国）、2022 年 10（1 国）、2023 年 20（2 国，EL 与 NO）。带 `b` 的国家年共 36 个。

## 5. 与阶段 1 的一致性

`build_deviation_panel.py` 内置 20 项断言，把面板复算的 EU27 2023 总计（3,322）、未指明份额（0.184）、DEV_3/DEV_4/DEV_5 官方份额、2023 年国家数（30）、未指明份额中位（0.0356）、CZ/NL/HR 的 2023 未指明份额、全 geo 旗标总数（420）与 2020 年 `b` 旗标数（300）、国家层面 `b` 总数（360）与 `u` 总数（0）、2020 年唯一无 `b` 国家（FI）、面板行数（335）与国家数（31）逐项比对，全部通过。
