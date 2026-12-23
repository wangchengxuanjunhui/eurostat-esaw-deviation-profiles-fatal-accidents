# round-006 候选 2 · 阶段 1 正式查新与元数据简报：欧洲致死职业事故的偏差情形（Eurostat ESAW `hsw_ph3_06`）

> 2026-12-23｜数据源：Eurostat ESAW Phase III `hsw_ph3_06`（只读 dissemination API，原始 JSON-stat 缓存在 `_cache/`）
> 脚本：`stage1_phase3_metadata.py` → `metadata_phase3.json`，`stage1_phase3_check.py` → `feasibility_phase3.json`
> 结论：**CONDITIONAL PASS**，进入阶段 2，按本简报的未指明份额与旗标约束收窄设计

## 1. 结论

沿用 Eurostat ESAW Phase III 偏差变量（deviation）的 2014–2024 年 30 国致死事故数据，做「偏差情形跨国分布」的探索性生态描述是可行的，且正式查新未检出同题同行评议论文。两个新发现必须写进阶段 2 设计：第一，`hsw_ph3_06` 的 `deviatn` 维度没有独立的未知类别，**未指明偏差落在 TOTAL 与九个 DEV 类别之和的差额里**，2023 年 EU27 致死事故该差额为 18.4%，各国从 0% 到 100% 差异极大，第二，2020 年 30 国 × 10 类共 300 个单元格全部带 `b`（时间序列断点）旗标。阶段 2 主口径须改为「已知偏差内份额」，单独报告未指明份额并设纳入门槛，2020 年另做敏感性。

## 2. 变量与元数据核对

- **数据集与版本**：`hsw_ph3_06` Accidents at work by sex, age, severity, NACE Rev. 2 activity and deviation，数据 DOI `10.2908/HSW_PH3_06`，更新时间 2026-10-21，参考期 2014–2024，34 个 geo（含 EU27_2020 与 EFTA 三国），`freq=A`。
- **维度**：`deviatn`（TOTAL + DEV_1–DEV_9 共 10 类）、`severity`（D_GE4 与 FAT）、`nace_r2`（TOTAL、A_C-N、A–U 各节与 UNK，共 24 类）、`sex`（T、M、F、UNK）、`age`（TOTAL、Y_LT25、Y25-54、Y_GE55、UNK）、`unit`（NR 计数、RT_INC 发生率、PC 百分比）、`geo`、`time`。
- **deviation 定义**（Eurostat Statistics Explained《Accidents at work - statistics on causes and circumstances》，2026-12-15 版，数据 2025-11 提取）：事故原因是「导致事故的最后一个偏离正常过程的事件」（the last event differing from the norm that resulted in an accident），偏差变量与接触方式、工作环境等合计 9 个原因情形变量，按欧盟 349/2011 号条例各国只需报送其中至少 3 个，因此各国对 deviation 的覆盖并不完整。该文给出的 2023 年 EU27 致死事故首位原因为「失控」27.1%、其次「滑倒绊倒坠落」15.4%、「物料破裂崩解」12.3%。
- **deviatn 九类标签**（响应内原文）：DEV_1 电气问题爆炸火灾，DEV_2 溢出、翻倒、泄漏、流动、汽化、排放，DEV_3 物料破裂、崩裂、开裂、滑落、倒塌，DEV_4 机器、运输或搬运设备、手持工具、物体、动物失控（全部或部分），DEV_5 滑倒、绊倒、人员坠落，DEV_6 无体力负荷的身体动作（多致外部损伤），DEV_7 有体力负荷或体力负荷下的身体动作（多致内部损伤），DEV_8 休克、惊恐、暴力、攻击、威胁、在场，DEV_9 未列出的其他偏差。

## 3. 未指明偏差（implicit unknown）是主要口径陷阱

- `deviatn` 维度**没有 UNK 类别**。以 EU27 2023 年 FAT 为例：TOTAL = 3,322，DEV_1–DEV_9 合计 = 2,711，差额 611 = 未指明偏差，占 18.4%，与官方文章「18.5% 无原因信息」一致。
- 官方 PC 单位以 TOTAL（含未指明）为分母。EU27 2023 FAT：DEV_4 为 898/3,322 = 27.03%（官方文章 27.1%），DEV_5 为 517/3,322 = 15.56%（15.4%），DEV_3 为 414/3,322 = 12.46%（12.3%），三处交叉核验一致。也就是说官方发表的份额是**下界**，结构性缺口国家被系统性压低。
- 各国未指明份额差异极大（2023 年 FAT, NR）：CZ 100.0%（78 例中 0 例有偏差）、NL 64.5%（31 例）、HR 58.1%（43 例）、IT 40.2%（473 例）、FR 21.7%（811 例）、DE 21.6%（403 例）、BE 14.9%、SK 13.0%、DK 12.5%、IE 10.0%，其余 20 国 ≤10% 其中 12 国为 0，中位 3.6%，9 国 >10%，4 国 >25%，3 国 >50%。2014–2024 各年格局相近：每年 3–7 国 >50%，4–10 国 >25%。
- 因此阶段 2 主指标必须定义为「**已知偏差事故中的类别份额**」：`share_k = DEV_k / Σ_{i=1..9} DEV_i`，同时逐国报告未指明份额 `1 − ΣDEV_i / TOTAL`，并设国家年纳入门槛（建议主样本：已知偏差致死事故合计 ≥20 例且未指明份额 ≤25%，另做门槛 0/10/30% 与 ≤50% 敏感性，另报以 TOTAL 为分母的官方口径对照）。核数脚本与附表须保留 TOTAL、已知合计、未指明数与份额四列。

## 4. 旗标、单位与可得性

- **旗标**（`hsw_ph3_06` FAT NR 2014–2024 全量，共 420 个带旗标单元格）：`b`（断点）2017 年 30、2019 年 10、2020 年 300（30 国 × 10 个 deviatn 类别全部）、2022 年 10、2023 年 20（EL 与 NO 的 10 个类别全部），`u`（低可靠性）2014 年 10、2018 年 20、2019 年 20。2023 年 FAT 的 20 个 `b` 落在 EL 与 NO 全部单元格，含 TOTAL。2020 年整体断点，时间趋势类描述应剔除 2020 或单列，断点国家年（EL/NO 2023、2017/2019/2022 相关国年）须在附标注并做剔除敏感性。未出现 `p` 旗标。
- **单位**：`NR` = Number 计数，`RT_INC` = Incidence rate（粗发生率，每 10 万就业人员，**不是**标准化率，标准化率 `RT_SINC` 仅在 `hsw_mi01` 等旧表提供，`hsw_ph3_06` 没有），`PC` = Percentage（以 TOTAL 为分母）。RT_INC 在 24 个 NACE 类别中 23 个有值（DE 2023 FAT TOTAL 0.71，A_C-N 0.92，各 NACE 节 0–6.33）。标准化率只适用于 NACE A、C–N 汇总口径，不能用于单节或偏差类别，因此主口径用 NR 与份额，RT_INC 仅作敏感性附注，且必须说明行业结构不同造成的不可比。
- **计数规模**：2023 年 30 国致死事故国家中位 40–52 起（阶段 1 前置核查已记），9 类偏差的国家年 cell 普遍很小，单年单国份额极不稳定。阶段 2 须多年合并（2014–2024，至多按 2014–2018、2019–2024 或剔 2020 后三段）并设最低计数门槛，报告小计数敏感性（如国家合计 <50 例时的份额不稳定）。
- **交叉可用性**：`hsw_ph3_01`（workstation）与 `hsw_ph3_06`（deviation）同构，2023 年 30 国 FAT 计数按三年龄组均有值，`nace_r2` 可做 A_C-N 或 5 个选定节，`sex` 可做 M/F 敏感性。

## 5. 正式查新（2026-12-23）

- 检索：`paper_search` 五组检索式（OpenAlex / Crossref / Europe PMC，Semantic Scholar 返回限流未计入）：① occupational fatal accidents deviation event sequence cross-country Europe Eurostat ESAW，② Eurostat ESAW accident at work deviating event codes distribution fatal injuries，③ "deviation" occupational accidents Europe comparison countries fatal event sequence ESAW variables，④ European statistics on accidents at work ESAW phase III variables deviation workstation working process European comparison，⑤ occupational accident event sequence deviation cross-national comparison fatal accidents Europe。
- **未检出**以 Eurostat ESAW 做致死职业事故偏差情形（deviation）跨国分布比较的同行评议论文。
- 最近邻研究及差异：
  - Jørgensen 2015（Safety Science Monitor 19(2)，DTU Orbit 全文已读）：用 Eurostat 2009–2010 年 28 国数据（DK533 特别请求）分析偏差与接触方式×严重度的欧洲合并分布，报告 36.8% 事故未指明偏差、4 国（DK/FR/NL/NO）不登记 deviation，只做欧洲合并与少数国家严重度比，**未做逐国偏差谱比较**，且年份为 Phase II 数据（2009–2010），与 Phase III 2014–2024 的 30 国面板不重叠。
  - Jacinto & Soares 2008（J Safety Res 39:631–640）：用 ESAW 新变量分析葡萄牙采矿采石业，单一国家单一行业。
  - Lombardi, Fargnoli, Parise 2019（IJERPH 16:4748）：意大利建筑工地 ESAW 数据库风险画像，单一国家。
  - Molinero-Ruiz et al. 2015（Safety Science 79:65–71）：西班牙 ESAW 编码信度与效度，方法学而非跨国分布。
  - Carrillo-Castrillo et al. 2016（DYNA 83(196):49–56）：西班牙事故多重对应分析，单国方法学。
  - Gústafsson & Tómasson 2011（TemaNord 2011:501）：北欧五国 2003–2008 致死事故，区域小样本，非全欧偏差谱。
  - Coelho 2020（Sigurnost 62(3)）：用 Eurostat 2014 年数据做社会文化工作条件决定因素相关，非偏差情形分布。
  - Fuentes Bargues et al. 2023（Heliyon 9:e22219）：西班牙致死事故描述与预测模型，单国。
- 官方产品核对：Eurostat Statistics Explained 文章 2026-12-15 版给出了 EU27 层面 deviation 份额（27.1%/15.4%/12.3%）与个别行业（distributive trades）的有限国家比较，但**未提供全经济口径的逐国偏差谱及其离散度/离群国家**，该文也未用「已知偏差」作分母，披露的未知份额 18.5%。本文定位须明确为对官方描述性产品的补充性跨国生态描述，不称「首次」。
- **引用核验**：`reference_verify` 6 条 VERIFIED（Jacinto & Soares 2008, 10.1016/j.jsr.2008.10.009，Molinero-Ruiz 2015, 10.1016/j.ssci.2015.05.005，Carrillo-Castrillo 2016, 10.15446/dyna.v83n196.56606，Gústafsson & Tómasson 2011, 10.6027/tn2011-501，Coelho 2020, 10.31306/s.62.3.5，Fuentes Bargues 2023, 10.1016/j.heliyon.2023.e22219），Targoutzidis 2022（10.23880/eoij-16000297）标 CHECK（题名与登记记录不一致），本轮不列为正式引用。Jørgensen 2015 无 DOI（DTU Orbit 全文已取），按机构库记录引用。前几轮已核验且可复用的 Industrial Health 本刊自引：Win 2021（10.2486/indhealth.2020-0174）、Riccò 2020（10.2486/indhealth.2018-0268）、Park 2026（10.2486/indhealth.2026-0087）。
- 判定：**查新 CONDITIONAL PASS**，进阶段 2。

## 6. 阶段 2 设计要点与限制

1. 主指标：已知偏差内 9 类份额（`DEV_k / ΣDEV_1..9`），按国家多年合并（2014–2024，剔 2020 主口径或单列），报告各国首位偏差类型、首位份额、离散度（份额的国间中位与 IQR）与未指明份额。另报以 TOTAL 为分母的官方口径同数值对照。
2. 次指标：致死 FAT 与非致死 D_GE4 的偏差谱差异（按国家或合并），NACE 分层只用 A_C-N 或 5 个选定节（不对 24 节全展开），年龄只用三组（Y_LT25、Y25-54、Y_GE55）作粗交互。
3. 纳入门槛：国家合计已知偏差致死事故 ≥20 例且未指明份额 ≤25% 为主样本，门槛 0/10/30% 与 ≤50% 为敏感性，报告各门槛下纳入国家数与结果方向。2020 年、`b`/`u` 旗标国家年单列或剔除。
4. 生态学定位：偏差编码依赖各国报送完整性与编码质量（Molinero-Ruiz 2015 已示编码信度问题），国别差异可能反映报告制度差异，结论只描述分布形态，不做因果推断，不把编码差异直接解释为真实风险差异。
5. 目标刊：Industrial Health（SCIE，JCR Q3/Q4（2025，二手），中科院医学 4 区（2025，X-MOL），非 Top，IF 1.6（2025，X-MOL），全 OA 不收版面费，来源：期刊登记表 2026-12-21 核），与在投 IH-2026-0589/0590/0591 同数据源但问题维度不同，阶段 3 补 2–3 条本刊自引。

## 7. 本轮未做与下一步

- 未改任何稿件、表、图、台账、投稿锁，未推飞书（阶段中间成果按手册不推）。
- 下一步：新建 `阶段2-Eurostat事故情形/`，落数据字典与分析计划，建 `deviation_panel_country_year.csv`（TOTAL、DEV_1–9、已知合计、未指明份额、旗标），并出首轮跨国分布与未指明份额核查。
