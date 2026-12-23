# 门禁核验 · 阶段3-Eurostat事故情形 Manuscript_draft_v0.1

> 日期：2026-12-23 ｜ 稿件：`Manuscript_draft_v0.1.md`（DRAFT，未投稿）
> 性质：阶段 3 初稿 v0.1 的机械门禁与数字核对记录；Figure 1–4、Gate B 对抗自审、STROBE 清单、公开仓库、排版 review copy 与投稿留待下一轮。

## 结果

| 门禁 | 结果 | 说明 |
|---|---|---|
| writing_check | 通过 | 引号 0、破折号 0、分号 0、省略号 0、AI 腔 0（字数 31,558） |
| writing-gate | PASS | AI 率 48.3（low），防御性 1、AI 腔 0，0 阻断 0 警告 |
| gate_text（submission-gate 门C） | FAIL 0 / WARN 0 | 可交付 |
| check_numbers_v01.py | FAILS 0 | 摘要 197 词（≤200），引文首次出现顺序 1–18 连续，表 1–4 与正文关键数字全部对 `results_stage2.json` 断言通过 |
| reference_verify | 17 VERIFIED + 1 官方网页核对 | 16 条 DOI 文献 + Jørgensen 2015 全部 VERIFIED，0 CHECK；Eurostat Statistics Explained 官方网页经 `web_fetch` HTTP 200 核对 |
| Industrial Health 自引 | 3 条（#15, #16, #17） | 均经 reference_verify 核实，满足全局第 20 条（≥2 且 ≤3） |
| 跨厂商多模型交叉审核 | 本轮未重复调用 | 上一轮（年龄梯度 v0.1）`multi_model_ask.py` 5 分钟超时已记录并取消；按“不无限重试”留待下一轮 Gate B 对抗自审（deepseek-v4-pro）统一做 |
| Gate B 对抗自审 | 已完成（Major revision） | deepseek-v4-pro，四问已答；P0 4 项（国家级全表、代码即时公开、分母解释更正、九类敏感性）、P1 5 项、P2 5 项；详见 `对抗自审_v01.md` 与 `gateB_raw_reply.txt`（15,596 tokens） |

## 口径清单（人工核对项）

- 数据源 Eurostat ESAW Phase III `hsw_ph3_06`，severity=FAT，`nace_r2=TOTAL`，`sex=T`，`age=TOTAL`，unit=NR；2014–2024，31 国，335 国年（2014–2018 年 31 国；2019–2024 年 30 国，UK 缺 2019–2024）。
- `deviatn` 无 UNK 类别：未指明偏差 = TOTAL − ΣDEV_1..9；主指标为已知偏差内份额（DEV_k / ΣDEV），另报 TOTAL 分母官方口径。
- 2020 年为断点年（29/30 报送国家 b 旗标，FI 唯一无 b；EU27_2020 另有 10 个 b 格），主分析剔除 2020，含 2020 作敏感性。
- 主样本门槛：国家合并已知致死 ≥20 例且未指明份额 ≤25% → 22 国；9 国被排除（表 3）。
- 敏感性：未指明上限 0/10/25/30/50%；已知下限 10/20/50/100；含 2020；剔 b 旗标国家年（主样本内 DE 2017、ES 2019、NO 2023）；2023 单年。0% 上限仅余 2 国时 DEV_5 34.69% 高于 DEV_4 29.34%，其余口径 DEV_4 中位均第一。
- 阶段 2 文字“旗标敏感性 2023 年 NO 被剔”只点名一国；本阶段按面板 CSV 核对为主样本内 3 个国家年（DE 2017、ES 2019、NO 2023），已在结果与溯源表写明。

## 图件核验

- Figure 1–4 已绘制并逐张目检（`figures/`，600 dpi PNG+TIFF；见 `Numbers_traceability.md` 第 7 节与 `figures/figure_sources.json`）。

## 尚待完成
- Gate B 对抗自审（deepseek-v4-pro，四问）并按意见修订 v0.2。
- STROBE 清单、公开仓库、投稿版与 Industrial Health 排版 review copy、门 A 逐页目检与投稿。
- 作者块与 DECLARATIONS 在 v0.1 为占位，将于投稿版补齐。
