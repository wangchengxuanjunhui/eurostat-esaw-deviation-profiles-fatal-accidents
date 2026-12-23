# Eurostat API query log (ESAW Phase III, `hsw_ph3_06` / `hsw_ph3_01`)

- Provider: Eurostat dissemination API, statistics 1.0, JSON-stat 2.0 (`format=JSON&lang=EN`).
- Base URL: `https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/<dataset>?<params>`
- Dataset metadata as returned with each response:
  - `hsw_ph3_06` — "Accidents at work by sex, age, severity and type of deviation and NACE Rev. 2 activity"; DOI `10.2908/HSW_PH3_06`; data timestamp `2026-10-21T23:00:00+0200`; DS version 52.0; structure version 1.0.
  - `hsw_ph3_01` — "Accidents at work by sex, age, severity and workstation"; DOI `10.2908/HSW_PH3_01`; data timestamp `2026-10-21T23:00:00+0200`.
- Retrieval date for all responses: 2026-12-23 (UTC).
- Raw responses are stored verbatim under `data_cache/` and `阶段1-Eurostat事故情形/_cache/` in the project working tree.

## Requests

### 1. Main panel — `hsw_ph3_06`, all deviation categories, fatal accidents, all years (cache: `data_cache/ph3_06_fat_nr_all.json`)

```
https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/hsw_ph3_06?format=JSON&lang=EN&deviatn=TOTAL&deviatn=DEV_1&deviatn=DEV_2&deviatn=DEV_3&deviatn=DEV_4&deviatn=DEV_5&deviatn=DEV_6&deviatn=DEV_7&deviatn=DEV_8&deviatn=DEV_9&severity=FAT&nace_r2=TOTAL&sex=T&age=TOTAL&unit=NR
```

- Dimensions returned: `freq(1) × deviatn(10) × severity(1) × nace_r2(1) × sex(1) × age(1) × unit(1) × geo(34) × time(11)`.
- Years: 2014–2024; `geo` includes 31 countries plus the EU27 aggregate and other aggregate codes.
- Unit: `NR` (number of accidents).

### 2. Fatal deviations in 2023, all countries (cache: `data_cache/ph3_06_fat_2023.json`)

```
https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/hsw_ph3_06?format=JSON&lang=EN&deviatn=TOTAL&deviatn=DEV_1&deviatn=DEV_2&deviatn=DEV_3&deviatn=DEV_4&deviatn=DEV_5&deviatn=DEV_6&deviatn=DEV_7&deviatn=DEV_8&deviatn=DEV_9&severity=FAT&nace_r2=TOTAL&sex=T&age=TOTAL&unit=NR&time=2023
```

### 3. Coverage check — `hsw_ph3_01`, fatal and non-fatal, all units, all years (cache: `data_cache/ph3_01_agg.json`)

```
https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/hsw_ph3_01?format=JSON&lang=EN&wrkstat=TOTAL&severity=FAT&severity=D_GE4&nace_r2=TOTAL&sex=T&age=TOTAL&unit=NR&unit=RT_INC&unit=PC
```

### 4. Coverage check — `hsw_ph3_01`, fatal accidents by age group, 2023 (cache: `data_cache/ph3_01_fat_age_2023.json`)

```
https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/hsw_ph3_01?format=JSON&lang=EN&wrkstat=TOTAL&severity=FAT&nace_r2=TOTAL&sex=T&age=Y_LT25&age=Y25-54&age=Y_GE55&age=TOTAL&unit=NR&time=2023
```

### 5. Unit/NACE coverage check — `hsw_ph3_06`, EU27 and Germany, 2023 (cache: `data_cache/ph3_06_units_nace_2023.json`)

```
https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/hsw_ph3_06?format=JSON&lang=EN&deviatn=TOTAL&deviatn=DEV_4&severity=FAT&nace_r2=TOTAL&nace_r2=A_C-N&sex=T&age=TOTAL&unit=NR&unit=RT_INC&unit=PC&geo=EU27_2020&geo=DE&time=2023
```

### 6. RT_INC availability check — `hsw_ph3_06`, Germany 2023 (cache: `data_cache/ph3_06_rtinc_nace_de.json`)

```
https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/hsw_ph3_06?format=JSON&lang=EN&deviatn=TOTAL&severity=FAT&sex=T&age=TOTAL&unit=RT_INC&geo=DE&time=2023
```

## Notes

- JSON-stat 2.0 responses use `value` indexed by flat index against `size`; dimensional order is given by `id`. Status flags (`b` = break in time series, `u` = low reliability) are in `status`.
- The `deviatn` classification has no separate unknown category: the unallocated residual is `TOTAL` minus the sum of `DEV_1`–`DEV_9`. Eurostat percentages (`PC`) use `TOTAL` as the denominator.
- The derived analysis frame (31 countries, 2014–2024, 335 country-years) and all shares are calculated from the cached item 1 response only; items 2–6 are coverage and definition checks.
