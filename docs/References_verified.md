# 参考文献核验 · 阶段3-Eurostat事故情形 Manuscript_draft_v0.1

> 核验日期：2026-12-23 ｜ 工具：`reference_verify`（18 条中 17 条 VERIFIED，0 CHECK；1 条官方统计解释网页由 `web_fetch` HTTP 200 直接核对）＋ `paper_get` / Crossref（核实作者、卷期页）＋ Eurostat 官方数据库（JSON-stat API 下载）
> 结果：18 条参考文献中 16 条 DOI 文献与 Jørgensen 2015（无 DOI，OpenAlex 有记录）共 17 条经 `reference_verify` 核验 VERIFIED，1 条 Eurostat Statistics Explained 官方网页经直接抓取核对（页面存在、数据提取 2025-11、含 2023 年 EU 致死事故 27.1%/15.4%/12.3% 与 18.5% 无原因信息）。

| # | 文献 | DOI / 链接 | 核验 |
|---|---|---|---|
| 1 | Takala J, Hämäläinen P, Sauni R, Nygård CH, Gagliardi D, Neupane S (2023) Global-, regional- and country-level estimates of the work-related burden of diseases and accidents in 2019. Scand J Work Environ Health 50, 73–82. | 10.5271/sjweh.4132 | VERIFIED |
| 2 | Eurostat. Accidents at work by sex, age, severity, NACE Rev. 2 activity and deviation, indicator hsw_ph3_06 [online database]. | 10.2908/HSW_PH3_06 | VERIFIED（官方数据源，表更新 2026-10-21，JSON-stat API 下载） |
| 3 | Eurostat. Accidents at work – statistics on causes and circumstances. Statistics Explained, data extracted in November 2025. | https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Accidents_at_work_-_statistics_on_causes_and_circumstances | 官方网页，web_fetch HTTP 200 核对（索引库不收录网页，非论文） |
| 4 | European Commission, Eurostat (2013) European Statistics on Accidents at Work (ESAW): summary methodology. Publications Office of the European Union, Luxembourg. | 10.2785/40882 | VERIFIED |
| 5 | Jørgensen K (2015) Serious work accidents and their causes – an analysis of data from Eurostat. Safety Science Monitor 19(2), Article 2. | （无 DOI；DTU Orbit 全文已读，PDF 存 阶段1 `_cache/jorgensen2015_dtu.pdf`） | VERIFIED（OpenAlex 记录） |
| 6 | Jacinto C, Guedes Soares C (2008) The added value of the new ESAW/Eurostat variables in accident analysis in the mining and quarrying industry. J Safety Res 39, 631–644. | 10.1016/j.jsr.2008.10.009 | VERIFIED |
| 7 | Molinero-Ruiz E, Pitarque S, Fondevila-McDonald Y, Martín-Bustamante M (2015) How reliable and valid is the coding of the variables of the European Statistics on Accidents at Work (ESAW)? A need to improve preventive public policies. Safety Science 79, 72–79. | 10.1016/j.ssci.2015.05.005 | VERIFIED |
| 8 | Carrillo-Castrillo JA, Rubio-Romero JC, Guadix J, Onieva L (2016) Identification of areas of intervention for public safety policies using multiple correspondence analysis. DYNA 83(196), 31–38. | 10.15446/dyna.v83n196.56606 | VERIFIED |
| 9 | Gústafsson L, Tómasson K (2011) Fatal occupational accidents in the Nordic countries 2003–2008. TemaNord 2011:501. | 10.6027/tn2011-501 | VERIFIED |
| 10 | Lombardi M, Fargnoli M, Parise G (2019) Risk profiling from the European Statistics on Accidents at Work (ESAW) accidents' databases: a case study in construction sites. Int J Environ Res Public Health 16, 4748. | 10.3390/ijerph16234748 | VERIFIED |
| 11 | Coelho DA (2020) Social, cultural and working conditions determinants of fatal and non-fatal occupational accidents in Europe. Sigurnost 62(3). | 10.31306/s.62.3.5 | VERIFIED |
| 12 | Fuentes-Bargues JL, Sánchez-Lite A, González-Gaya C, Artacho-Ramírez MÁ (2023) Descriptive analysis and a proposal for a predictive model of fatal occupational accidents in Spain. Heliyon 9, e22219. | 10.1016/j.heliyon.2023.e22219 | VERIFIED |
| 13 | Benavides FG, Benach J, Martínez JM, González S (2005) Description of fatal occupational injury rates in five selected European Union countries: Austria, Finland, France, Spain and Sweden. Safety Science 43, 497–502. | 10.1016/j.ssci.2005.04.005 | VERIFIED |
| 14 | Castaldo A, Germani AR, Marrocco A, Forti M, Salustri A (2023) Drivers and frictions of workplace accidents: an empirical investigation of cross-country European heterogeneity. Applied Economics 56, 2931–2946. | 10.1080/00036846.2023.2203458 | VERIFIED |
| 15 | Win KN, Trivedi A, Lai A, Hasylin H, Abdul-Mumin KH (2021) Non-fatal occupational accidents in Brunei Darussalam. Ind Health 59, 193–200. | 10.2486/indhealth.2020-0174 | VERIFIED · **Industrial Health 自引 1** |
| 16 | Riccò M, Vezzosi L, Balzarini F, Odone A, Signorelli C (2020) Air temperatures and occupational injuries in the construction industries: a report from Northern Italy (2000–2013). Ind Health 58, 182–192. | 10.2486/indhealth.2018-0268 | VERIFIED · **Industrial Health 自引 2** |
| 17 | Park J, Park JS, Jung Y, Na M, Jang J, Lee S, Kim Y (2026) Disparities in work-related fatal injuries between foreign and Korean workers. Ind Health. Epub ahead of print. | 10.2486/indhealth.2026-0087 | VERIFIED · **Industrial Health 自引 3** |
| 18 | von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP (2007) The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet 370, 1453–1457. | 10.1016/S0140-6736(07)61602-X | VERIFIED |

## 本刊自引检查（全局第 20 条）

- 拟投 Industrial Health，自引 3 条（编号 15、16、17），均为 Industrial Health 2020–2026 年真实文章，经 `reference_verify` 核实：≥2 且 ≤3，满足。
- 三条均与主题相关：文莱非致死职业事故（#15）对应事故统计的跨国描述；意大利北部建筑业职业伤害（#16）对应欧洲区域事故数据与报告差异；韩国劳动者致命职业伤害差异（#17）对应致死结局与工人群体。
- 正文引用与文献编号一一对应：首次出现顺序 1–18 与编号一致（`check_numbers_v01.py` 断言通过）。

## 核验说明

- 阶段 1 简报中的 Jacinto & Soares 2008 页码（631–640）、Molinero-Ruiz 2015 页码（65–71）、Carrillo-Castrillo 2016 页码（49–56）与本轮 Crossref 记录不一致，已按 Crossref 更正为 631–644、72–79、31–38；`reference_verify` 按更正后条目全部 VERIFIED。
- Coelho 2020 的 Crossref 页码字段异常（217–327），正文按卷期 62(3) 引用并给 DOI，不写页码。
- 阶段 1 已核验的 6 条 DOI 文献本轮随整表重新核验，无 CHECK、无 NOT FOUND；Eurostat hsw_ph3_06 数据集 DOI 返回 VERIFIED；Statistics Explained 网页不属索引库记录，已直接抓取页面原文核对官方数字与定义。
