> **DRAFT v0.1 — Industrial Health submission format (draft for internal review; author block and declarations to be finalised).** Prepared 2026-12-23 for round-006 candidate 2. Unstructured abstract, numeric citations in order of first citation, 4 tables, 4 figure legends, 3 Industrial Health self-citations. Descriptive ecological analysis; no causal claims.

# Deviation circumstances of fatal occupational accidents across 31 European countries, 2014–2024: a descriptive ecological analysis of Eurostat ESAW data

**Running title:** DEVIATION CIRCUMSTANCES IN FATAL WORK ACCIDENTS

**Authors and affiliations:** [To be confirmed]

**Correspondence:** [To be confirmed]

---

## Abstract

Fatal occupational accidents are rare events whose circumstances are recorded in the European Statistics on Accidents at Work (ESAW) using a harmonised deviation variable. We described the cross-country distribution of deviation circumstances among fatal accidents in 31 European countries in 2014–2024 using Eurostat table hsw_ph3_06 (335 country-years). Because the deviation variable has no unknown category, unknown deviations were derived as the total minus the nine reported categories, and known-denominator shares were compared with total-denominator shares. In 2023, the median country-level unknown share was 3.56% (interquartile range 0.00–12.90), but 9 of 30 countries exceeded 10%, 4 exceeded 25% and 3 exceeded 50% (Czechia 100%, the Netherlands 64.52%, Croatia 58.14%); the EU27 unknown share was 18.4%. In the main sample of 22 countries (known deviation accidents ≥20 and unknown share ≤25%; 2020 excluded), loss of control (DEV_4) had the highest median known share (33.88%, interquartile range 26.82–39.03) and ranked first in 18 countries, followed by slips, trips and falls (19.77%) and breakage or collapse (17.27%). The total-denominator median for DEV_4 was lower (31.66%). Ranking was stable across thresholds, flag exclusions and single-year analysis. Fatal accident deviation profiles concentrated on loss of control, whereas unknown-deviation coverage varied widely across countries.

**Key words:** Occupational injuries, Fatal accidents, Accidents at work, Accident circumstances, Deviation, Eurostat

---

## 1. INTRODUCTION

Occupational injuries remain a substantial part of the global burden of work-related disease and death. Global estimates for 2019 attributed 2.9 million deaths to work, including 0.32 million from occupational injuries [1]. In Europe, the European Statistics on Accidents at Work (ESAW) provide harmonised definitions of fatal and non-fatal accidents and harmonised variables on the circumstances in which they occur [2,3,4]. A fatal accident is one that leads to death within one year of the accident, and a non-fatal accident is one that results in at least four complete calendar days of absence from work [3]. Because fatal accidents are rare events at the level of a single country-year, cross-country descriptions need to combine years and to distinguish patterns in recording from patterns in occurrence [3].

ESAW Phase III collects nine variables on the causes and circumstances of accidents. Under Regulation (EU) No 349/2011, reporting countries choose at least three of the nine variables, so the proportion of accidents without information for a given variable can differ greatly between countries [3]. The deviation variable describes the last event differing from the norm that resulted in the accident, and is reported in nine categories: electrical problems, explosion or fire; overflow, overturn, leak, flow, vaporisation or emission; breakage, bursting, splitting, slipping, fall or collapse of a material agent; loss of control of a machine, means of transport or handling equipment, hand-held tool, object or animal; slipping, stumbling, falling or fall of a person; body movement without physical stress; body movement under or with physical stress; shock, fright, violence, aggression, threat or presence; and other deviations [2,3].

Research using ESAW cause and circumstance variables has mostly been national or methodological. Jørgensen [5] analysed Eurostat data for 2009–2010, reported the pooled distribution of deviation events across severities and a 36.8% share of accidents without a recorded deviation, and noted four countries that did not register deviation; the analysis did not compare country-level deviation spectra. Jacinto and Soares [6] used the new ESAW variables in Portuguese mining and quarrying, Molinero-Ruiz et al. [7] assessed the reliability and validity of ESAW coding in Spain, Carrillo-Castrillo et al. [8] applied multiple correspondence analysis to Andalusian manufacturing accidents, Gústafsson and Tómasson [9] described fatal accidents in the Nordic countries, and Lombardi et al. [10] developed risk profiles from Italian construction accidents. Coelho [11] related Eurostat accident data to social, cultural and working-condition indicators at country level, and Fuentes-Bargues et al. [12] analysed fatal accidents in Spain from 2009 to 2021. Studies of European injury statistics have otherwise described levels and their correlates [13,14], while occupational health studies have reported national distributions of non-fatal accidents [15], temperature-related construction injuries [16] and disparities in fatal injuries between worker groups [17]. These studies show that reporting and classification practices shape national statistics, but they do not provide a cross-country comparison of the deviation spectrum of fatal accidents in the 2014–2024 ESAW Phase III data.

The present study describes the distribution of deviation circumstances among fatal occupational accidents in 31 European countries over 2014–2024. It asked: (i) how the deviation profile of fatal accidents is distributed across countries after countries with incomplete deviation recording are set aside; (ii) how large the unknown-deviation share is and how it affects shares computed with the official total denominator; and (iii) whether the distribution and the ranking of categories are stable across coverage thresholds, inclusion of 2020, and exclusion of break-flagged country-years. The analysis is descriptive and ecological.

---

## 2. SUBJECTS AND METHODS

### 2.1 Data source and indicator

The analysis used published aggregate statistics from Eurostat, the statistical office of the European Union [2]. The indicator table `hsw_ph3_06` (Accidents at work by sex, age, severity, NACE Rev. 2 activity and deviation; data DOI 10.2908/HSW_PH3_06) provides, for each country, year, severity, economic activity and deviation category, the number of accidents (unit `NR`), crude incidence rates and percentages. The severity category used was fatal accidents (`FAT`), defined as death within one year of the accident [3]. Records were restricted to all economic activities combined (`nace_r2 = TOTAL`), both sexes (`sex = T`) and all ages (`age = TOTAL`). The deviation dimension contains a total category (`TOTAL`) and nine categories (`DEV_1` to `DEV_9`); it does not contain a separate unknown category [2]. All records were published national aggregates and no individual-level data were used.

Data were retrieved from the Eurostat dissemination API (JSON-stat 2.0 format) on December 23, 2026; the indicator table was last updated on October 21, 2026. The sample included 31 two-letter country codes: AT, BE, BG, CH, CY, CZ, DE, DK, EE, EL, ES, FI, FR, HR, HU, IE, IS, IT, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SI, SK and UK. Aggregate codes (EU27_2020, EU27_2007 and EU28) were excluded from the country-level analysis, and the EU27_2020 record for 2023 was used only to cross-check official published totals. The study period was 2014–2024, giving 335 country-years (31 countries in each year from 2014 to 2018 and 30 countries in each year from 2019 to 2024, because the United Kingdom was not reported after 2018).

### 2.2 Measures

Two share measures were computed for each country-year and for country-pooled data. The unknown deviation count was defined as `TOTAL` minus the sum of `DEV_1` to `DEV_9`, and the unknown-deviation share as the unknown count divided by `TOTAL`. The known-deviation share of category k was defined as `DEV_k` divided by the sum of `DEV_1` to `DEV_9`; this measure describes the composition of accidents with a recorded deviation and is not affected by the completeness of deviation recording. For comparison, the total-denominator share was defined as `DEV_k` divided by `TOTAL`, which is the denominator used in the official percentage (`PC`) records of the table [2,3]. The nine categories were abbreviated as follows: `DEV_1` electrical problems, explosion, fire; `DEV_2` overflow, overturn, leak, flow, vaporisation, emission; `DEV_3` breakage, bursting, splitting, slipping, fall, collapse of material agent; `DEV_4` loss of control of machine, means of transport or handling equipment, hand-held tool, object or animal; `DEV_5` slipping, stumbling, falling, fall of persons; `DEV_6` body movement without physical stress; `DEV_7` body movement under or with physical stress; `DEV_8` shock, fright, violence, aggression, threat, presence; `DEV_9` other deviations not listed above.

### 2.3 Sample construction and statistical analysis

The panel contained 335 country-year rows with all ten deviation categories present and no negative unknown counts. Eurostat status flags were retained. In 2020, break-in-series flags (`b`) were attached to 29 of the 30 reporting countries (all categories; Finland was not flagged), and a further 10 `b`-flagged cells belonged to the EU27_2020 aggregate; country-level flags outside 2020 were present in 7 country-years (2017, 3 countries; 2019, 1; 2022, 1; 2023, 2). The primary year-pooled analysis excluded 2020 because the break flag covered nearly all reporting countries in that year, and 2020 observations were evaluated separately in sensitivity analyses. No imputation was performed.

The main country sample was defined after pooling 2014–2024 (excluding 2020) within each country. A country was included when it had at least 20 fatal accidents with a known deviation and an unknown-deviation share of 25% or less. These thresholds were chosen to reduce the influence of small counts and of incomplete deviation recording on country shares, and their effect was examined in sensitivity analyses. Countries outside the sample were retained in the description with the reason for exclusion.

For each category, the distribution of country-level pooled shares was summarised by the median, first and third quartiles (Q1, Q3), minimum and maximum across countries. The number of countries in which each category had the highest known-deviation share was counted. The same summaries were computed for the total-denominator shares. Sensitivity analyses addressed: (a) unknown-share upper thresholds of 0%, 10%, 25% (main), 30% and 50% with a minimum of 20 known-deviation accidents; (b) minimum known-deviation counts of 10, 20 (main), 50 and 100 with an unknown-share threshold of 25%; (c) including 2020 in the country pooling; (d) excluding country-years carrying a `b` flag before pooling; and (e) a single-year analysis for 2023 using the same thresholds. No hypothesis tests, causal models or predictive models were fitted, and no adjustment for economic structure, employment or population was made. Analyses were performed in Python 3.14.7 with NumPy 2.5.3 and pandas 3.1.1.

### 2.4 Study size, bias and missing data

No a priori sample size or power calculation was performed because the analysis is descriptive and uses all published country-years. Potential sources of bias include differences between national reporting systems in case definitions, coverage, reference population and reporting completeness; the fact that countries choose at least three of the nine cause and circumstance variables under Regulation (EU) No 349/2011, which can produce country-specific missingness on deviation [3]; coding reliability and validity [7]; break-in-series flags and changes in reporting over time; small numbers of fatal accidents in smaller countries; and the unequal number of years contributed by the United Kingdom (five years, 2014–2018). Missing values were not imputed, and no country-year had a missing deviation category. The study is reported in line with the STROBE statement [18].

---

## 3. RESULTS

### 3.1 Panel coverage

Table 1 summarises the panel by year. The final panel comprised 31 countries, 11 years and 335 country-years. The number of reporting countries was 31 in each year from 2014 to 2018 and 30 in each year from 2019 to 2024. Across countries, annual fatal accident totals ranged from 3,376 (2022) to 3,998 (2015), and the median national total ranged from 39 (2021) to 52 (2014). All ten deviation categories were present in every country-year and no negative unknown count occurred. Country-level `b` flags were attached to 36 country-years (360 cells), and no country-level `u` flag occurred; across all geographies, including aggregate codes, 420 flagged cells were recorded (370 `b` and 50 `u`). In 2020, the 300 `b`-flagged cells consisted of 29 reporting countries × 10 categories and the EU27_2020 aggregate × 10 categories, with Finland the only reporting country without a `b` flag in that year.

### 3.2 Unknown-deviation share

Table 1 and Figure 2 show the country-level distribution of the unknown-deviation share by year. The median across countries ranged from 0.83% (2024) to 10.17% (2017), and the upper quartile ranged from 12.90% (2023) to 36.76% (2017). In every year, some countries reported no deviation information for a large part of their fatal accidents: 9 to 16 countries exceeded 10%, 4 to 10 exceeded 25% and 3 to 7 exceeded 50%.

In 2023, the year for which the EU27 aggregate was also cross-checked against published figures, 30 countries were reported. The median unknown share was 3.56% (Q1 0.00%, Q3 12.90%); 9 of 30 countries exceeded 10%, 4 exceeded 25% and 3 exceeded 50%. The highest shares were recorded in Czechia (100.00%, 0 of 78 fatal accidents with a recorded deviation), the Netherlands (64.52%, 11 of 31), Croatia (58.14%, 18 of 43), Italy (40.17%, 283 of 473), France (21.70%, 635 of 811) and Germany (21.59%, 316 of 403). The EU27_2020 aggregate in 2023 recorded 3,322 fatal accidents, of which 2,711 had a recorded deviation and 611 were unknown (18.4%); the corresponding official total-denominator shares were 27.03% for `DEV_4`, 15.56% for `DEV_5` and 12.46% for `DEV_3`, consistent with the published EU figures of 27.1%, 15.4% and 12.3% [3].

### 3.3 Deviation spectrum in the main sample

After excluding 2020 and pooling 2014–2024 within countries, 22 countries met the main-sample criteria (known deviation accidents ≥20 and unknown share ≤25%): AT, BE, BG, CH, CY, DE, EE, ES, FI, HU, IE, LT, LU, LV, MT, NO, PL, PT, RO, SE, SI and UK (Figure 1). The pooled unknown-deviation share across these 22 countries had a median of 3.08% (Q1 0.85%, Q3 7.19%), with a maximum of 19.18% (Norway).

Table 2 and Figure 3 show the distribution of the known-deviation shares across the 22 countries. Loss of control (`DEV_4`) had the highest median share at 33.88% (Q1–Q3 26.82–39.03%), followed by slipping, stumbling and falling (`DEV_5`) at 19.77% (17.67–21.63%) and breakage, bursting or collapse of material agents (`DEV_3`) at 17.27% (15.22–22.21%). Body movement without physical stress (`DEV_6`) had a median of 6.13% (3.27–8.03%), electrical problems, explosion or fire (`DEV_1`) 4.65% (3.69–7.41%), shock, fright or violence (`DEV_8`) 4.06% (2.35–6.76%), other deviations (`DEV_9`) 2.73% (0.77–6.85%), overflow, overturn or leak (`DEV_2`) 2.07% (1.60–2.79%) and body movement with physical stress (`DEV_7`) 0.57% (0.02–0.98%).

`DEV_4` was the most common category in 18 of the 22 countries. `DEV_3` was the most common in Estonia (25.53%) and Finland (25.20%), and `DEV_5` in Malta (50.88%) and Luxembourg (21.50%). The median share of the leading category within a country was 35.34% (Q1–Q3 27.19–40.58%), with a minimum of 21.38% (Latvia) and a maximum of 60.81% (United Kingdom).

### 3.4 Total-denominator comparison

Table 2 also reports the same distribution using the total number of fatal accidents as the denominator, as in the official percentage records. In the 22-country main sample, the median shares were 31.66% for `DEV_4`, 18.43% for `DEV_5` and 16.52% for `DEV_3`, each lower than the corresponding known-denominator median; the median leading-category share was 32.91% (Q1–Q3 26.36–38.52%). Because the total-denominator share equals the known-denominator share multiplied by one minus the unknown-deviation share, the absolute reduction is larger where the unknown share is larger (Figure 4).

### 3.5 Countries excluded from the main sample

Nine countries were outside the main sample (Table 3). Czechia (0 known fatal accidents; unknown share 100.00%) and Iceland (9 known; 62.50%) had fewer than 20 fatal accidents with a recorded deviation. The other seven countries had an unknown-deviation share above 25%: the Netherlands (64.37%), Croatia (48.58%), Denmark (50.28%), Greece (36.90%), Italy (37.54%), Slovakia (33.51%) and France (30.28%). France and Italy contributed large absolute numbers of known-deviation accidents (4,793 and 3,166) and their exclusion reflects the unknown-share rule rather than a small number of cases.

### 3.6 Sensitivity analyses

Table 4 reports sensitivity analyses of the three leading categories. When the unknown-share upper threshold was varied with a minimum of 20 known-deviation accidents, the `DEV_4` median was 33.88% at thresholds of 10%, 25% and 30% (18, 22 and 22 countries, respectively), 30.67% at 50% (27 countries) and 29.34% at 0% (2 countries). At the 0% threshold only two countries remained and `DEV_5` had the highest median (34.69% versus 29.34% for `DEV_4`); in all other threshold specifications `DEV_4` had the highest median. A known-deviation minimum of 10, 50 and 100 accidents produced `DEV_4` medians of 33.88% (22 countries), 33.88% (22 countries) and 33.88% (20 countries), while `DEV_5` and `DEV_3` remained the second and third categories.

Including 2020 in the pooling gave medians of 33.17% for `DEV_4`, 19.78% for `DEV_5` and 17.32% for `DEV_3` in 22 countries, with `DEV_4` ranked first in 19 countries. After excluding `b`-flagged country-years before pooling (three main-sample country-years removed), the medians were 33.88% for `DEV_4`, 18.97% for `DEV_5` and 17.27% for `DEV_3`; excluding any flagged country-year gave the same result because no country-level `u` flags were present. In the 2023 single-year analysis, 21 countries met the same thresholds; `DEV_4` had a median share of 30.77%, `DEV_5` 20.00% and `DEV_3` 18.75%, and `DEV_4` ranked first in 12 countries, `DEV_5` in 4, `DEV_3` in 3, `DEV_6` in 1 and `DEV_9` in 1.

---

## 4. DISCUSSION

This descriptive ecological analysis of Eurostat ESAW data for 31 European countries found that, among countries with adequate deviation recording, fatal occupational accidents were concentrated in a small number of deviation circumstances. In the 22-country main sample, loss of control of a machine, means of transport, handling equipment, hand-held tool, object or animal (`DEV_4`) had the highest median known-deviation share (33.88%) and ranked first in 18 countries, followed by slipping, stumbling and falling (19.77%) and breakage, bursting or collapse of a material agent (17.27%). At the same time, the share of fatal accidents without any recorded deviation varied widely between countries: in 2023 it ranged from 0% to 100% across the 30 reporting countries, 3 countries exceeded 50%, and 9 countries did not meet the main-sample criteria of an unknown share of 25% or less and at least 20 known-deviation accidents. Because the deviation variable has no unknown category, these gaps are visible only after subtracting the nine reported categories from the total, and shares computed with the total as denominator are lower bounds for countries with incomplete reporting.

The concentration of fatal accidents on loss of control is consistent with the EU27 pattern published by Eurostat for 2023, in which loss of control accounted for 27.1% of fatal accidents, slipping, stumbling and falling for 15.4% and breakage or collapse for 12.3% [3]. The present analysis adds a country-level description and shows that the same ordering of the three leading categories appears across the main-sample countries, while the level of concentration varies from 21.38% in Latvia to 60.81% in the United Kingdom for the leading category. Jørgensen [5] analysed Eurostat data for 2009–2010 and reported a 36.8% share of accidents without a recorded deviation and four countries that did not register deviation; the present 2014–2024 data show that incomplete recording remains substantial but is concentrated in a subset of countries. National and methodological studies have shown that ESAW coding quality and reporting practices affect the recorded distribution of circumstances [6,7,8,9,10,11,12], and cross-country studies of injury rates have described heterogeneity in levels and their correlates [13,14]. The present results are consistent with these observations and extend them to the cross-country distribution of the deviation variable itself. National descriptions of non-fatal accidents [15], construction injuries and temperature [16] and fatal injuries by worker group [17] also illustrate how results depend on the outcome, population and reporting system examined.

Two features of the ESAW deviation data shape the interpretation. First, under Regulation (EU) No 349/2011 countries choose at least three of the nine cause and circumstance variables [3]; the share of fatal accidents with no recorded deviation therefore reflects, at least in part, whether a country collects the deviation variable and how completely it codes it, rather than the absence of a deviation event. Jørgensen [5] reported that four countries did not register deviation in 2009–2010. In the 2014–2024 panel, Czechia recorded no deviation information for any of its 78 fatal accidents in 2023 and the Netherlands, Croatia and Italy had unknown shares above 40%, while several countries had unknown shares below 1%. Second, fatal accidents are rare events at country-year level: the median national total was 39 to 52 fatal accidents per year, and some countries had fewer than 20 known-deviation accidents over the whole period. The main-sample thresholds therefore separate countries whose known-deviation composition is estimated from enough cases and reasonably complete recording, and the sensitivity analysis shows that the main ordering is stable when the thresholds are varied, except when the unknown-share cap is set to 0% and only two countries remain.

The comparison of denominators has practical consequences for surveillance. The official percentage records of the table use the total number of fatal accidents as the denominator [2,3]. For a country with an unknown share of u, this total-denominator share equals the known-denominator share multiplied by one minus u. Published shares are therefore lower bounds where deviation recording is incomplete, and comparisons between countries can partly reflect differences in recording completeness rather than differences in the circumstances of fatal accidents. Presenting the unknown share alongside the deviation distribution, as in Table 1 and Table 2, makes this dependence explicit. The known-denominator spectrum in the 22-country main sample shows that, where recording is reasonably complete, fatal accidents are concentrated on loss of control and then on slips, falls and breakage, a pattern relevant to the choice of prevention priorities across countries while acknowledging differences in economic structure and reporting systems.

### Limitations

This is an ecological analysis of published national aggregates. It cannot estimate individual-level risk, identify causal effects of industry, occupation or reporting systems, or distinguish changes in occupational risk from changes in reporting and coding practices. The analysis was restricted to fatal accidents and to the total economy combined; non-fatal accidents, age groups, sexes and economic sectors are available in the source table but were not analysed here. The main sample was defined by thresholds that are necessarily arbitrary, and nine countries, including two with large numbers of fatal accidents, were excluded because of incomplete recording or small counts. Countries contributed different numbers of years (the United Kingdom only 2014–2018), 2020 was excluded from the main pooling because of break flags, and `b`-flagged country-years were removed only in one sensitivity analysis. No statistical testing or adjustment for economic structure or employment was performed, and the unknown-deviation share is not a direct measure of coding quality. Reporting followed the STROBE statement [18].

### Conclusions

Across 31 European countries in 2014–2024, fatal occupational accidents with recorded deviation information were concentrated on loss of control (`DEV_4`), which had the highest median known-deviation share (33.88%) and ranked first in 18 of 22 countries in the main sample, followed by slips, trips and falls (19.77%) and breakage or collapse (17.27%). Unknown-deviation shares were highly variable across countries: in 2023, four of 30 countries exceeded 25% and three exceeded 50%, and over the pooled period seven countries exceeded 25% and were excluded from the main sample. Official shares using the total as denominator are lower bounds where recording is incomplete. Surveillance tables should report the unknown-deviation share with deviation distributions, and cross-country comparisons should state whether the known or total denominator is used.

---

## DECLARATIONS

- **Ethics approval and consent to participate:** [To be completed in submission version: publicly available aggregate Eurostat statistics; no individual-level data.]
- **Consent for publication:** Not applicable (no individual-level data).
- **Availability of data and materials:** Eurostat ESAW data are available from https://ec.europa.eu/eurostat/databrowser/ (indicator hsw_ph3_06; DOI 10.2908/HSW_PH3_06). Derived datasets, analysis scripts and results will be deposited in a public repository.
- **Competing interests:** [To be completed.]
- **Funding:** [To be completed.]
- **Authors' contributions:** [To be completed.]
- **Acknowledgements:** [To be completed.]
- **Use of artificial intelligence or AI-assisted technologies:** [To be completed.]
- **Reporting guideline:** STROBE [18]; a STROBE checklist will accompany the submission.

---

## Tables

### Table 1. Annual coverage, fatal accident counts and unknown-deviation share, 31 European countries, 2014–2024

| Year | Countries, n | Fatal accidents, n | Median unknown share, % | Q1–Q3, % | Countries >10%, n | Countries >25%, n | Countries >50%, n |
|---|---|---|---|---|---|---|---|
| 2014 | 31 | 3,938 | 7.27 | 1.03–29.17 | 14 | 9 | 6 |
| 2015 | 31 | 3,998 | 9.21 | 0.94–34.43 | 13 | 8 | 7 |
| 2016 | 31 | 3,717 | 4.37 | 0.00–23.72 | 11 | 8 | 5 |
| 2017 | 31 | 3,637 | 10.17 | 1.23–36.76 | 16 | 10 | 6 |
| 2018 | 31 | 3,672 | 6.25 | 0.00–27.57 | 12 | 10 | 3 |
| 2019 | 30 | 3,499 | 6.19 | 0.00–25.29 | 12 | 8 | 4 |
| 2020 | 30 | 3,447 | 2.99 | 0.00–18.57 | 9 | 5 | 3 |
| 2021 | 30 | 3,423 | 4.73 | 0.00–21.67 | 11 | 5 | 3 |
| 2022 | 30 | 3,376 | 3.87 | 0.00–17.07 | 10 | 5 | 4 |
| 2023 | 30 | 3,407 | 3.56 | 0.00–12.90 | 9 | 4 | 3 |
| 2024 | 30 | 3,451 | 0.83 | 0.00–21.45 | 13 | 6 | 3 |

Values are country-level shares of fatal accidents without a recorded deviation (unknown deviation count divided by total fatal accidents) in Eurostat table hsw_ph3_06 (severity FAT, all economic activities, both sexes, all ages). The unknown deviation count is the total minus the sum of the nine deviation categories because the table has no unknown category. Q1 and Q3 are the first and third quartiles across countries.

### Table 2. Distribution of deviation shares across the 22 countries in the main sample: known-denominator and total-denominator shares, 2014–2024

| Deviation category | Known-denominator median, % (Q1–Q3) | Total-denominator median, % (Q1–Q3) | Ranked first, countries, n |
|---|---|---|---|
| DEV_1 Electrical problems, explosion, fire | 4.65 (3.69–7.41) | 4.53 (3.45–7.19) | 0 |
| DEV_2 Overflow, overturn, leak, flow, vaporisation, emission | 2.07 (1.60–2.79) | 2.03 (1.43–2.64) | 0 |
| DEV_3 Breakage, bursting, splitting, slipping, fall, collapse of material agent | 17.27 (15.22–22.21) | 16.52 (14.50–21.24) | 2 |
| DEV_4 Loss of control of machine, means of transport or handling equipment, hand-held tool, object, animal | 33.88 (26.82–39.03) | 31.66 (25.91–36.54) | 18 |
| DEV_5 Slipping, stumbling, falling, fall of persons | 19.77 (17.67–21.63) | 18.43 (15.55–20.82) | 2 |
| DEV_6 Body movement without physical stress | 6.13 (3.27–8.03) | 5.89 (3.26–7.84) | 0 |
| DEV_7 Body movement under or with physical stress | 0.57 (0.02–0.98) | 0.55 (0.02–0.94) | 0 |
| DEV_8 Shock, fright, violence, aggression, threat, presence | 4.06 (2.35–6.76) | 3.68 (2.30–6.56) | 0 |
| DEV_9 Other deviations not listed above | 2.73 (0.77–6.85) | 2.49 (0.77–6.23) | 0 |
| Leading category share | 35.34 (27.19–40.58) | 32.91 (26.36–38.52) | — |

Main sample: 22 countries with at least 20 fatal accidents with a known deviation and an unknown-deviation share of 25% or less after pooling 2014–2024 and excluding 2020 (AT, BE, BG, CH, CY, DE, EE, ES, FI, HU, IE, LT, LU, LV, MT, NO, PL, PT, RO, SE, SI, UK). Known-denominator share = DEV_k / sum(DEV_1..DEV_9); total-denominator share = DEV_k / TOTAL. "Ranked first" is the number of countries in which the category had the highest known-denominator share. The leading category share is the share of each country's most common category.

### Table 3. Countries excluded from the main sample

| Country | Known deviation accidents, n | Unknown share, % | Reason for exclusion |
|---|---|---|---|
| CZ | 0 | 100.00 | Fewer than 20 known deviation accidents |
| IS | 9 | 62.50 | Fewer than 20 known deviation accidents |
| NL | 124 | 64.37 | Unknown share above 25% |
| HR | 199 | 48.58 | Unknown share above 25% |
| DK | 175 | 50.28 | Unknown share above 25% |
| EL | 224 | 36.90 | Unknown share above 25% |
| IT | 3,166 | 37.54 | Unknown share above 25% |
| SK | 244 | 33.51 | Unknown share above 25% |
| FR | 4,793 | 30.28 | Unknown share above 25% |

Values are pooled over 2014–2024 with 2020 excluded. Known deviation accidents are the sum of DEV_1 to DEV_9; unknown share is the unknown deviation count divided by total fatal accidents.

### Table 4. Sensitivity analyses of the median shares of the three leading deviation categories, 2014–2024

| Analysis | Countries, n | DEV_4 median, % | DEV_5 median, % | DEV_3 median, % |
|---|---|---|---|---|
| Main analysis (unknown share ≤25%, known ≥20; 2020 excluded) | 22 | 33.88 | 19.77 | 17.27 |
| Unknown share ≤0% | 2 | 29.34 | 34.69 | 15.02 |
| Unknown share ≤10% | 18 | 33.88 | 19.77 | 16.96 |
| Unknown share ≤30% | 22 | 33.88 | 19.77 | 17.27 |
| Unknown share ≤50% | 27 | 30.67 | 19.10 | 16.96 |
| Known deviation accidents ≥10 | 22 | 33.88 | 19.77 | 17.27 |
| Known deviation accidents ≥50 | 22 | 33.88 | 19.77 | 17.27 |
| Known deviation accidents ≥100 | 20 | 33.88 | 18.97 | 18.13 |
| Including 2020 | 22 | 33.17 | 19.78 | 17.32 |
| Excluding b-flagged country-years | 22 | 33.88 | 18.97 | 17.27 |
| 2023 single year | 21 | 30.77 | 20.00 | 18.75 |

Unless otherwise stated, the analysis pooled 2014–2024 excluding 2020, with a minimum of 20 known deviation accidents and an unknown-deviation share of 25% or less. Values are median percentages of the known-deviation share across countries. At the 0% unknown-share threshold only two countries remained and DEV_5 had the highest median; in all other specifications DEV_4 had the highest median.

### Figure legends

- **Figure 1.** Flow diagram of sample construction: Eurostat ESAW table hsw_ph3_06 for 31 European countries, 2014–2024 (335 country-years; 31 countries per year in 2014–2018 and 30 per year in 2019–2024); exclusion of 2020; application of the minimum of 20 known deviation accidents and unknown-deviation share of 25% or less; 22 countries in the main sample and 9 excluded countries with reasons.
- **Figure 2.** Annual distribution of the unknown-deviation share across countries, 2014–2024: median, interquartile range, and the number of countries above 25% and above 50%; 2020 is shown separately as a break-flagged year.
- **Figure 3.** Distribution of known-deviation shares for the nine deviation categories across the 22 countries in the main sample, 2014–2024 (median and interquartile range).
- **Figure 4.** Known-denominator and total-denominator shares of the leading deviation category across the 22 countries in the main sample, 2014–2024, showing the reduction associated with the unknown-deviation share.

---

## References

1. Takala J, Hämäläinen P, Sauni R, Nygård CH, Gagliardi D, Neupane S (2023) Global-, regional- and country-level estimates of the work-related burden of diseases and accidents in 2019. Scand J Work Environ Health **50**, 73–82. DOI: 10.5271/sjweh.4132.
2. Eurostat. Accidents at work by sex, age, severity, NACE Rev. 2 activity and deviation, indicator hsw_ph3_06 [online database]. DOI: 10.2908/HSW_PH3_06. https://ec.europa.eu/eurostat/databrowser/ (table updated October 21, 2026; accessed December 23, 2026).
3. Eurostat. Accidents at work – statistics on causes and circumstances. Statistics Explained, data extracted in November 2025 (accessed December 23, 2026). https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Accidents_at_work_-_statistics_on_causes_and_circumstances.
4. European Commission, Eurostat (2013) European Statistics on Accidents at Work (ESAW): summary methodology. Publications Office of the European Union, Luxembourg. DOI: 10.2785/40882.
5. Jørgensen K (2015) Serious work accidents and their causes – an analysis of data from Eurostat. Safety Science Monitor **19**(2), Article 2.
6. Jacinto C, Guedes Soares C (2008) The added value of the new ESAW/Eurostat variables in accident analysis in the mining and quarrying industry. J Safety Res **39**, 631–644. DOI: 10.1016/j.jsr.2008.10.009.
7. Molinero-Ruiz E, Pitarque S, Fondevila-McDonald Y, Martín-Bustamante M (2015) How reliable and valid is the coding of the variables of the European Statistics on Accidents at Work (ESAW)? A need to improve preventive public policies. Safety Science **79**, 72–79. DOI: 10.1016/j.ssci.2015.05.005.
8. Carrillo-Castrillo JA, Rubio-Romero JC, Guadix J, Onieva L (2016) Identification of areas of intervention for public safety policies using multiple correspondence analysis. DYNA **83**(196), 31–38. DOI: 10.15446/dyna.v83n196.56606.
9. Gústafsson L, Tómasson K (2011) Fatal occupational accidents in the Nordic countries 2003–2008. TemaNord 2011:501. DOI: 10.6027/tn2011-501.
10. Lombardi M, Fargnoli M, Parise G (2019) Risk profiling from the European Statistics on Accidents at Work (ESAW) accidents' databases: a case study in construction sites. Int J Environ Res Public Health **16**, 4748. DOI: 10.3390/ijerph16234748.
11. Coelho DA (2020) Social, cultural and working conditions determinants of fatal and non-fatal occupational accidents in Europe. Sigurnost **62**(3). DOI: 10.31306/s.62.3.5.
12. Fuentes-Bargues JL, Sánchez-Lite A, González-Gaya C, Artacho-Ramírez MÁ (2023) Descriptive analysis and a proposal for a predictive model of fatal occupational accidents in Spain. Heliyon **9**, e22219. DOI: 10.1016/j.heliyon.2023.e22219.
13. Benavides FG, Benach J, Martínez JM, González S (2005) Description of fatal occupational injury rates in five selected European Union countries: Austria, Finland, France, Spain and Sweden. Safety Science **43**, 497–502. DOI: 10.1016/j.ssci.2005.04.005.
14. Castaldo A, Germani AR, Marrocco A, Forti M, Salustri A (2023) Drivers and frictions of workplace accidents: an empirical investigation of cross-country European heterogeneity. Applied Economics **56**, 2931–2946. DOI: 10.1080/00036846.2023.2203458.
15. Win KN, Trivedi A, Lai A, Hasylin H, Abdul-Mumin KH (2021) Non-fatal occupational accidents in Brunei Darussalam. Ind Health **59**, 193–200. DOI: 10.2486/indhealth.2020-0174.
16. Riccò M, Vezzosi L, Balzarini F, Odone A, Signorelli C (2020) Air temperatures and occupational injuries in the construction industries: a report from Northern Italy (2000–2013). Ind Health **58**, 182–192. DOI: 10.2486/indhealth.2018-0268.
17. Park J, Park JS, Jung Y, Na M, Jang J, Lee S, Kim Y (2026) Disparities in work-related fatal injuries between foreign and Korean workers. Ind Health. Epub ahead of print. DOI: 10.2486/indhealth.2026-0087.
18. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP (2007) The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet **370**, 1453–1457. DOI: 10.1016/S0140-6736(07)61602-X.
