# eurostat-esaw-deviation-profiles-fatal-accidents

Analysis code and derived results for a descriptive ecological analysis of the distribution of recorded deviations (event circumstances) in fatal occupational accidents across 31 European countries, 2014–2024, using public Eurostat ESAW Phase III data.

## Study summary

- Data: Eurostat table "Accidents at work by sex, age, severity, type of deviation and NACE Rev. 2 activity" (`hsw_ph3_06`; DOI `10.2908/HSW_PH3_06`; fatal accidents `FAT`, unit `NR`, NACE Rev. 2 `TOTAL`, sex `T`, age `TOTAL`, all ten `deviatn` categories `TOTAL` and `DEV_1`–`DEV_9`), retrieved from the Eurostat dissemination API (JSON-stat 2.0) on 23 December 2026; the dataset carries a data timestamp of 21 October 2026. Coverage check used the companion table `hsw_ph3_01` (workstation) for the same retrieval date.
- Period and sample: 31 European countries, 2014–2024, 335 country-years (the United Kingdom contributes 2014–2018 only). 2020 is excluded from the main pooled analysis because 29 of 30 reporting countries carried a break-in-series (`b`) flag that year.
- Measures: country-year counts of fatal accidents by recorded deviation (`DEV_1`–`DEV_9`); the unallocated residual is `TOTAL` minus the sum of the nine deviation categories, expressed as the unknown-deviation share. Deviation shares are reported with two denominators: the sum of known deviations (`known`) and `TOTAL` (the official Eurostat percentage denominator). The main cross-country sample requires at least 20 known-deviation events and an unknown-deviation share of at most 25% in the pooled country data (excluding 2020).
- Main results: in 2023 the unknown-deviation share across 30 countries had a median of 3.56% (Q1–Q3 0–12.90%); 9 of 30 countries exceeded 10%, 4 exceeded 25%, and 3 exceeded 50% (Czechia 100%, Netherlands 64.52%, Croatia 58.14%). In the 22-country main sample (excluding 2020), the median known-denominator share was 33.88% (IQR 26.82–39.03) for `DEV_4` (loss of control of machine, means of transport or handling equipment, hand-held tool, object or animal), 19.77% for `DEV_5` (slipping, stumbling and falling, fall of persons) and 17.27% for `DEV_3` (breakage, bursting, splitting, slipping, fall, collapse of material agent); `DEV_4` was the leading recorded deviation in 18 of 22 countries. With the `TOTAL` denominator the median `DEV_4` share was 31.66%.
- Sensitivity: the ordering persisted across unknown-share thresholds of 10%, 25%, 30% and 50% and minimum known counts of 10, 20, 50 and 100; including 2020 (22 countries) gave a median `DEV_4` share of 33.17% with `DEV_4` leading in 19 of 22; the single year 2023 (21 countries) gave 30.77%. Only an unknown-share cap of 0% (two remaining countries) reversed the ordering (`DEV_5` 34.69% versus `DEV_4` 29.34%).
- Revision analyses (v0.2 data pack): nine-category sensitivity across all scenarios; pooled benchmarks (31 countries excluding 2020: `DEV_4` 36.18% known, 29.00% total; EU27 excluding 2020: 34.88% known, 27.63% total; 22 main-sample countries plus France and Italy, 24 countries: 36.78% known, 30.91% total with country median 33.88%); multinomial bootstrap intervals (2,000 resamples; probability that `DEV_4` is a country's leading category: median 1.00, at least 0.80 in 16 of 22 countries, below 0.50 in EE, FI, LU, LV and MT); annual and unequal-contribution checks (annual median `DEV_4` known share 28.07%–35.45%, 32.94% excluding the United Kingdom, top five countries by known count 62.17%); continuous unknown-share threshold sweep; rank correlation between unknown share and `DEV_4` share (Spearman −0.49).
- The analysis is descriptive and ecological; no causal claims and no significance testing. In the derived residual, an unallocated event cannot be distinguished from a true zero in `DEV_1`–`DEV_9`, so known-denominator shares may also be affected by partial under-recording; the unknown-deviation share is not a direct measure of coding quality.

## Repository contents

- `code/stage1_phase3_check.py` — stage-1 Eurostat API download and coverage/feasibility checks (`hsw_ph3_01`, `hsw_ph3_06`); writes `data_cache/` and `results/feasibility_phase3.json`.
- `code/stage1_phase3_metadata.py` — metadata checks, unknown-share by year and flags; writes `data_cache/ph3_06_fat_nr_all.json` and `results/metadata_phase3.json`.
- `code/build_deviation_panel.py` — builds the country-year deviation panel from the cached JSON-stat responses and runs the Stage 2 analyses; writes `results/deviation_panel_country_year.csv` and `results/results_stage2.json`.
- `code/build_v02_tables.py` — v0.2 revision data pack in response to the adversarial review: country-level full tables (`Table_S1a`–`Table_S1e`), nine-category sensitivity, pooled benchmarks, bootstrap intervals, annual and unequal-year-contribution checks, continuous threshold sweep.
- `code/make_figures.py` — Figures 1–4 (600 dpi PNG/TIF) and `figures/figure_sources.json`.
- `code/check_numbers_v01.py` — assertions confirming manuscript v0.1 numbers against the Stage 2 results file.
- `results/` — feasibility and metadata JSON, the country-year panel CSV, Stage 2 results JSON, the five v0.2 Table S1 CSV files and `v02_sensitivity.json`.
- `figures/` — Figures 1–4 (600 dpi PNG), figure captions and `figure_sources.json`.
- `docs/` — API query log (`api_queries.md`), stage-1 feasibility and search briefs, data dictionary, analysis plan, results summary, adversarial self-review, v0.2 summary, numbers traceability, verified references and gate checks.
- `data_cache/` — raw Eurostat JSON-stat responses used by stages 1–2 (`hsw_ph3_06` fatal deviation counts, plus `hsw_ph3_01` coverage checks).
- `manuscript/Manuscript_draft_v0.1.md` — manuscript draft (Industrial Health format).

## Reproducing

1. Run `python code/stage1_phase3_check.py` and `python code/stage1_phase3_metadata.py` to retrieve the Eurostat tables from the dissemination API (or use the cached JSON-stat files in `data_cache/`).
2. Run `python code/build_deviation_panel.py` to rebuild the country-year panel and `results_stage2.json`.
3. Run `python code/build_v02_tables.py`, `python code/make_figures.py` and `python code/check_numbers_v01.py`.

Stage 2 and later scripts read the stage-1 cache from the original project directory layout (`阶段1-Eurostat事故情形/_cache`); adjust the path constants at the top of a script if you clone the repository elsewhere.

## Data availability

Eurostat tables `hsw_ph3_06` and `hsw_ph3_01` are publicly available from the Eurostat Data Browser (https://ec.europa.eu/eurostat/databrowser/) and the Eurostat dissemination API; exact request URLs, dataset identifiers and requested/retrieved dates are recorded in `docs/api_queries.md`. This repository contains aggregate derived data, analysis code, results, figures and documentation only; no individual-level data are included.

## Contact

Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China. ORCID: 0009-0002-9609-2968.
