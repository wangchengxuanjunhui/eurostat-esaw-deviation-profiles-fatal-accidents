# Eurostat ESAW Phase III 事故情形数据可行性前置核查简报（round-006 候选 2）

> 生成时间：2026-12-23 ｜ 性质：阶段 1 前置数据核查，尚未做正式查新
> 核数脚本：`stage1_phase3_check.py` → `feasibility_phase3.json`（只读 Eurostat API，原始响应存 `_cache/`，未改任何稿件、台账或锁）

## 1. 数据核对

- 数据集（Eurostat TOC 实测）：
  - `hsw_ph3_01` Accidents at work by sex, age, severity, NACE Rev. 2 activity and workstation，2014–2024
  - `hsw_ph3_06` Accidents at work by sex, age, severity, NACE Rev. 2 activity and deviation，2014–2024
  - 其余 `hsw_ph3_02`–`05`、`07`–`09` 为 working environment / working process / physical activity / contact mode 及其 material agent，结构相同
- 维度（两份数据集相同）：freq(A)、wrkstat 5 类或 deviatn 10 类、severity（D_GE4 与 FAT）、nace_r2 24 类（TOTAL、A_C-N、A–U 大类）、sex（T、M、F、UNK）、age（TOTAL、Y_LT25、Y25-54、Y_GE55、UNK）、unit（NR 计数、RT_INC 发生率、PC 百分比）、geo 34 个（含 EU27_2020 与 EFTA）、time 2014–2024
- `hsw_ph3_01` 汇总口径（wrkstat=TOTAL、nace=TOTAL、sex=T、age=TOTAL）：
  - 有 FAT 计数（NR）的国家 31 个，且这 31 国同时有 FAT 的 RT_INC 与 PC
  - 2014–2018 年 31 国、2019–2024 年 30 国。各国年致死事故中位 39–52 起，无零值国家。31 国合计年致死事故 3938 起（2014）至 3451 起（2024）
- `hsw_ph3_06` 2023 年 FAT 分布：30 国有 TOTAL 且 DEV_1–DEV_9 全部有值。EU27 合计 3322 起，前三位为 DEV_4 失控 27.0%、DEV_5 滑倒绊倒坠落 15.6%、DEV_3 破裂崩裂塌落 12.5%，其余 DEV_9 9.6%、DEV_6 6.5%、DEV_8 3.9%、DEV_1 3.3%、DEV_7 2.0%、DEV_2 1.2%。30 国中首位偏差类型为 DEV_4 的有 16 国、DEV_5 5 国、DEV_3 4 国、DEV_8 2 国、其余各 1 国
- `hsw_ph3_01` 2023 年 FAT 按年龄：30 国 Y_LT25 与 Y_GE55 均有值。EU27 为 Y_LT25 151 起、Y25-54 1880 起、Y_GE55 1275 起、合计 3322 起
- 年龄分组比 `hsw_mi01` 粗（仅 三组），deviation 类别 9 类加 TOTAL，均可与国家、年份、行业交叉

## 2. 可行性判定

- 判定 **GO（有条件）**：数据覆盖与维度足以支撑「欧洲致死职业事故的偏差情形（deviation）跨国分布及其与年龄、行业交叉」的探索性生态描述，主口径用 NR 计数与 PC 份额，RT_INC 作敏感性附注
- 条件：
  - 各国年致死事故中位仅 40–52 起，9 类 deviation 的国家年cell 普遍很小，须按年份合并或多年汇总，设最低计数门槛并报告小计数敏感性
  - 年龄只有三组（<25、25–54、≥55），只能做粗年龄交互
  - RT_INC 的标准化定义与 flag（b/p）须读 ESAW 元数据与响应 status 再确认，本轮查询未返回 status 旗标
  - 阶段 1 须做正式查新，确认 Eurostat 官方报告未先给出同题跨国 deviation 对比，并确认与已投 8 篇（含 IH-2026-0589/0590/0591）不撞题

## 3. 下一步

阶段 1 正式查新（deviation / event sequence + fatal accidents + cross-country + Eurostat ESAW）并读 ESAW Phase III 元数据（deviatn 编码说明、flag 与 RT_INC 定义），通过后进阶段 2 建 `阶段2-Eurostat事故情形/`，落数据字典与分析计划
