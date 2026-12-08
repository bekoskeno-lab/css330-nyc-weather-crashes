# CSS 330 results

New York City, 2022–2024. All source rows and columns are included. Values with more than four decimal places are rounded for display. An em dash marks a blank source cell.

- [Adjusted model estimates](#adjusted-model-estimates)
- [Yearly weather summary](#yearly-weather-summary)
- [Weekday comparison](#weekday-comparison)
- [Pearson correlation](#pearson-correlation)
- [Data quality audit](#data-quality-audit)
- [Daily citywide data](#daily-citywide-data)

## Adjusted model estimates

Source: `adjusted_effects.csv`. 12 rows.

| scenario | outcome | threshold mm | difference per day | ci95 low | ci95 high | matched days | wet days | dry days | matched strata | month clusters |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Threshold sensitivity | crashes | 0.1 | 3.0178 | -2.8682 | 8.9039 | 712 | 310 | 402 | 185 | 36 |
| Primary | crashes | 1.0 | 4.1808 | -2.7508 | 11.1123 | 627 | 262 | 365 | 171 | 35 |
| Threshold sensitivity | crashes | 5.0 | 9.1446 | -0.0515 | 18.3407 | 419 | 165 | 254 | 121 | 35 |
| Exclude 2022 | crashes | 1.0 | 4.9812 | -3.2589 | 13.2212 | 412 | 176 | 236 | 114 | 23 |
| Exclude 2023 | crashes | 1.0 | 3.1072 | -5.3478 | 11.5622 | 426 | 177 | 249 | 116 | 23 |
| Exclude 2024 | crashes | 1.0 | 4.4856 | -4.4714 | 13.4425 | 416 | 171 | 245 | 112 | 24 |
| Threshold sensitivity | injury_crashes | 0.1 | 1.3155 | -2.7843 | 5.4152 | 712 | 310 | 402 | 185 | 36 |
| Primary | injury_crashes | 1.0 | 2.5245 | -2.2242 | 7.2732 | 627 | 262 | 365 | 171 | 35 |
| Threshold sensitivity | injury_crashes | 5.0 | 5.8974 | -0.061 | 11.8559 | 419 | 165 | 254 | 121 | 35 |
| Exclude 2022 | injury_crashes | 1.0 | 2.4328 | -2.4624 | 7.3279 | 412 | 176 | 236 | 114 | 23 |
| Exclude 2023 | injury_crashes | 1.0 | 2.532 | -3.5183 | 8.5823 | 426 | 177 | 249 | 116 | 23 |
| Exclude 2024 | injury_crashes | 1.0 | 2.6095 | -3.9012 | 9.1202 | 416 | 171 | 245 | 112 | 24 |

## Yearly weather summary

Source: `summary_by_year_and_weather.csv`. 6 rows.

| year | weather group | days | crashes | mean crashes | median crashes | sd crashes | mean injury crashes on complete days |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2022 | Dry | 212 | 60481 | 285.2877 | 287.0 | 36.2197 | 107.434 |
| 2022 | Precipitation ≥1 mm | 92 | 26419 | 287.163 | 286.5 | 30.6989 | 110.2174 |
| 2023 | Dry | 199 | 52655 | 264.598 | 266.0 | 34.4061 | 110.6583 |
| 2023 | Precipitation ≥1 mm | 93 | 25178 | 270.7312 | 270.0 | 29.3969 | 113.6129 |
| 2024 | Dry | 197 | 49363 | 250.5736 | 248.0 | 30.6656 | 110.7411 |
| 2024 | Precipitation ≥1 mm | 93 | 23627 | 254.0538 | 257.0 | 28.1789 | 111.4194 |

## Weekday comparison

Source: `weekday_pivot.csv`. 7 rows.

| weekday order | weekday | Dry | Precipitation ≥1 mm |
| --- | --- | --- | --- |
| 1 | Monday | 259.3614 | 272.25 |
| 2 | Tuesday | 265.506 | 271.3056 |
| 3 | Wednesday | 267.5938 | 265.75 |
| 4 | Thursday | 273.25 | 273.9574 |
| 5 | Friday | 292.2841 | 291.7907 |
| 6 | Saturday | 264.5581 | 265.7209 |
| 7 | Sunday | 246.75 | 249.027 |

## Pearson correlation

Source: `pearson_correlation.csv`. 2 rows.

| Variable | precipitation mm | crashes |
| --- | --- | --- |
| precipitation_mm | 1.0 | 0.103 |
| crashes | 0.103 | 1.0 |

## Data quality audit

Source: `quality_audit.json`. 11 rows.

| Metric | Value |
| --- | --- |
| raw_collision_rows | 291813 |
| exact_duplicates_removed | 0 |
| unknown_injury_records | 0 |
| raw_weather_rows | 1096 |
| prcp_quality_flagged_rows | 0 |
| snow_quality_flagged_rows | 0 |
| days_by_weather / Dry | 608 |
| days_by_weather / Precipitation ≥1 mm | 278 |
| days_by_weather / Trace or under 1 mm | 154 |
| days_by_weather / Snowfall | 56 |
| missing_weather_dates | 0 |

## Daily citywide data

Source: `daily_citywide.csv`. 1,096 rows.

| date | crashes | injury crashes | injury status missing | precipitation mm | trace precipitation | snowfall mm | trace snowfall | year | month | year month | weekday | weekday order | weather group |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2022-01-01 | 283 | 102 | 0 | 20.1 | False | 0.0 | False | 2022 | 1 | 2022-01 | Saturday | 6 | Precipitation ≥1 mm |
| 2022-01-02 | 180 | 56 | 0 | 1.0 | False | 0.0 | False | 2022 | 1 | 2022-01 | Sunday | 7 | Precipitation ≥1 mm |
| 2022-01-03 | 208 | 54 | 0 | 0.0 | False | 0.0 | False | 2022 | 1 | 2022-01 | Monday | 1 | Dry |
| 2022-01-04 | 255 | 84 | 0 | 0.0 | False | 0.0 | False | 2022 | 1 | 2022-01 | Tuesday | 2 | Dry |
| 2022-01-05 | 306 | 116 | 0 | 5.8 | False | 0.0 | False | 2022 | 1 | 2022-01 | Wednesday | 3 | Precipitation ≥1 mm |
| 2022-01-06 | 233 | 78 | 0 | 0.0 | False | 0.0 | False | 2022 | 1 | 2022-01 | Thursday | 4 | Dry |
| 2022-01-07 | 296 | 74 | 0 | 9.7 | False | 147.0 | False | 2022 | 1 | 2022-01 | Friday | 5 | Snowfall |
| 2022-01-08 | 236 | 68 | 0 | 0.0 | False | 0.0 | False | 2022 | 1 | 2022-01 | Saturday | 6 | Dry |
| 2022-01-09 | 234 | 90 | 0 | 2.5 | False | 0.0 | False | 2022 | 1 | 2022-01 | Sunday | 7 | Precipitation ≥1 mm |
| 2022-01-10 | 265 | 90 | 0 | 0.0 | False | 0.0 | False | 2022 | 1 | 2022-01 | Monday | 1 | Dry |
| 2022-01-11 | 257 | 80 | 0 | 0.0 | True | 0.0 | True | 2022 | 1 | 2022-01 | Tuesday | 2 | Snowfall |
| 2022-01-12 | 250 | 90 | 0 | 0.0 | False | 0.0 | False | 2022 | 1 | 2022-01 | Wednesday | 3 | Dry |
| 2022-01-13 | 268 | 94 | 0 | 0.0 | False | 0.0 | False | 2022 | 1 | 2022-01 | Thursday | 4 | Dry |
| 2022-01-14 | 289 | 88 | 0 | 0.0 | False | 0.0 | False | 2022 | 1 | 2022-01 | Friday | 5 | Dry |
| 2022-01-15 | 236 | 68 | 0 | 0.0 | False | 0.0 | False | 2022 | 1 | 2022-01 | Saturday | 6 | Dry |
| 2022-01-16 | 266 | 72 | 0 | 9.4 | False | 20.0 | False | 2022 | 1 | 2022-01 | Sunday | 7 | Snowfall |
| 2022-01-17 | 204 | 56 | 0 | 29.5 | False | 0.0 | True | 2022 | 1 | 2022-01 | Monday | 1 | Snowfall |
| 2022-01-18 | 258 | 70 | 0 | 0.0 | False | 0.0 | False | 2022 | 1 | 2022-01 | Tuesday | 2 | Dry |
| 2022-01-19 | 255 | 76 | 0 | 0.0 | False | 0.0 | False | 2022 | 1 | 2022-01 | Wednesday | 3 | Dry |
| 2022-01-20 | 246 | 86 | 0 | 7.6 | False | 0.0 | True | 2022 | 1 | 2022-01 | Thursday | 4 | Snowfall |
| 2022-01-21 | 288 | 80 | 0 | 0.0 | False | 0.0 | False | 2022 | 1 | 2022-01 | Friday | 5 | Dry |
| 2022-01-22 | 267 | 77 | 0 | 0.0 | False | 0.0 | False | 2022 | 1 | 2022-01 | Saturday | 6 | Dry |
| 2022-01-23 | 229 | 77 | 0 | 0.5 | False | 5.0 | False | 2022 | 1 | 2022-01 | Sunday | 7 | Snowfall |
| 2022-01-24 | 238 | 80 | 0 | 0.0 | True | 0.0 | True | 2022 | 1 | 2022-01 | Monday | 1 | Snowfall |
| 2022-01-25 | 235 | 83 | 0 | 0.0 | False | 0.0 | False | 2022 | 1 | 2022-01 | Tuesday | 2 | Dry |
| 2022-01-26 | 266 | 89 | 0 | 0.0 | False | 0.0 | False | 2022 | 1 | 2022-01 | Wednesday | 3 | Dry |
| 2022-01-27 | 272 | 98 | 0 | 0.0 | False | 0.0 | False | 2022 | 1 | 2022-01 | Thursday | 4 | Dry |
| 2022-01-28 | 283 | 82 | 0 | 3.3 | False | 30.0 | False | 2022 | 1 | 2022-01 | Friday | 5 | Snowfall |
| 2022-01-29 | 276 | 51 | 0 | 19.6 | False | 185.0 | False | 2022 | 1 | 2022-01 | Saturday | 6 | Snowfall |
| 2022-01-30 | 224 | 45 | 0 | 0.0 | False | 0.0 | False | 2022 | 1 | 2022-01 | Sunday | 7 | Dry |
| 2022-01-31 | 312 | 71 | 0 | 0.0 | False | 0.0 | False | 2022 | 1 | 2022-01 | Monday | 1 | Dry |
| 2022-02-01 | 274 | 84 | 0 | 0.0 | False | 0.0 | False | 2022 | 2 | 2022-02 | Tuesday | 2 | Dry |
| 2022-02-02 | 268 | 96 | 0 | 0.0 | False | 0.0 | False | 2022 | 2 | 2022-02 | Wednesday | 3 | Dry |
| 2022-02-03 | 248 | 87 | 0 | 10.7 | False | 0.0 | False | 2022 | 2 | 2022-02 | Thursday | 4 | Precipitation ≥1 mm |
| 2022-02-04 | 288 | 110 | 0 | 18.3 | False | 0.0 | True | 2022 | 2 | 2022-02 | Friday | 5 | Snowfall |
| 2022-02-05 | 295 | 99 | 0 | 0.0 | False | 0.0 | False | 2022 | 2 | 2022-02 | Saturday | 6 | Dry |
| 2022-02-06 | 270 | 85 | 0 | 0.0 | False | 0.0 | False | 2022 | 2 | 2022-02 | Sunday | 7 | Dry |
| 2022-02-07 | 276 | 98 | 0 | 3.8 | False | 0.0 | True | 2022 | 2 | 2022-02 | Monday | 1 | Snowfall |
| 2022-02-08 | 279 | 110 | 0 | 1.8 | False | 0.0 | False | 2022 | 2 | 2022-02 | Tuesday | 2 | Precipitation ≥1 mm |
| 2022-02-09 | 272 | 97 | 0 | 0.0 | False | 0.0 | False | 2022 | 2 | 2022-02 | Wednesday | 3 | Dry |
| 2022-02-10 | 302 | 113 | 0 | 0.0 | False | 0.0 | False | 2022 | 2 | 2022-02 | Thursday | 4 | Dry |
| 2022-02-11 | 319 | 118 | 0 | 0.0 | False | 0.0 | False | 2022 | 2 | 2022-02 | Friday | 5 | Dry |
| 2022-02-12 | 237 | 87 | 0 | 0.0 | False | 0.0 | False | 2022 | 2 | 2022-02 | Saturday | 6 | Dry |
| 2022-02-13 | 229 | 73 | 0 | 5.8 | False | 41.0 | False | 2022 | 2 | 2022-02 | Sunday | 7 | Snowfall |
| 2022-02-14 | 305 | 87 | 0 | 0.0 | False | 0.0 | False | 2022 | 2 | 2022-02 | Monday | 1 | Dry |
| 2022-02-15 | 289 | 106 | 0 | 0.0 | False | 0.0 | False | 2022 | 2 | 2022-02 | Tuesday | 2 | Dry |
| 2022-02-16 | 278 | 90 | 0 | 0.0 | False | 0.0 | False | 2022 | 2 | 2022-02 | Wednesday | 3 | Dry |
| 2022-02-17 | 267 | 103 | 0 | 7.9 | False | 0.0 | False | 2022 | 2 | 2022-02 | Thursday | 4 | Precipitation ≥1 mm |
| 2022-02-18 | 279 | 104 | 0 | 8.4 | False | 0.0 | False | 2022 | 2 | 2022-02 | Friday | 5 | Precipitation ≥1 mm |
| 2022-02-19 | 237 | 78 | 0 | 0.0 | True | 0.0 | True | 2022 | 2 | 2022-02 | Saturday | 6 | Snowfall |
| 2022-02-20 | 245 | 89 | 0 | 0.0 | False | 0.0 | False | 2022 | 2 | 2022-02 | Sunday | 7 | Dry |
| 2022-02-21 | 194 | 64 | 0 | 0.0 | False | 0.0 | False | 2022 | 2 | 2022-02 | Monday | 1 | Dry |
| 2022-02-22 | 244 | 90 | 0 | 6.6 | False | 0.0 | False | 2022 | 2 | 2022-02 | Tuesday | 2 | Precipitation ≥1 mm |
| 2022-02-23 | 253 | 91 | 0 | 0.0 | False | 0.0 | False | 2022 | 2 | 2022-02 | Wednesday | 3 | Dry |
| 2022-02-24 | 223 | 62 | 0 | 0.0 | False | 0.0 | False | 2022 | 2 | 2022-02 | Thursday | 4 | Dry |
| 2022-02-25 | 251 | 74 | 0 | 18.8 | False | 10.0 | False | 2022 | 2 | 2022-02 | Friday | 5 | Snowfall |
| 2022-02-26 | 247 | 77 | 0 | 0.0 | False | 0.0 | False | 2022 | 2 | 2022-02 | Saturday | 6 | Dry |
| 2022-02-27 | 244 | 88 | 0 | 0.0 | False | 0.0 | False | 2022 | 2 | 2022-02 | Sunday | 7 | Dry |
| 2022-02-28 | 278 | 81 | 0 | 0.0 | False | 0.0 | False | 2022 | 2 | 2022-02 | Monday | 1 | Dry |
| 2022-03-01 | 248 | 84 | 0 | 0.0 | False | 0.0 | False | 2022 | 3 | 2022-03 | Tuesday | 2 | Dry |
| 2022-03-02 | 246 | 97 | 0 | 0.0 | False | 0.0 | False | 2022 | 3 | 2022-03 | Wednesday | 3 | Dry |
| 2022-03-03 | 318 | 109 | 0 | 0.8 | False | 0.0 | False | 2022 | 3 | 2022-03 | Thursday | 4 | Trace or under 1 mm |
| 2022-03-04 | 328 | 104 | 0 | 0.0 | False | 0.0 | False | 2022 | 3 | 2022-03 | Friday | 5 | Dry |
| 2022-03-05 | 259 | 81 | 0 | 0.0 | False | 0.0 | False | 2022 | 3 | 2022-03 | Saturday | 6 | Dry |
| 2022-03-06 | 237 | 89 | 0 | 1.5 | False | 0.0 | False | 2022 | 3 | 2022-03 | Sunday | 7 | Precipitation ≥1 mm |
| 2022-03-07 | 329 | 111 | 0 | 0.8 | False | 0.0 | False | 2022 | 3 | 2022-03 | Monday | 1 | Trace or under 1 mm |
| 2022-03-08 | 259 | 91 | 0 | 0.0 | False | 0.0 | False | 2022 | 3 | 2022-03 | Tuesday | 2 | Dry |
| 2022-03-09 | 286 | 104 | 0 | 14.2 | False | 10.0 | False | 2022 | 3 | 2022-03 | Wednesday | 3 | Snowfall |
| 2022-03-10 | 268 | 98 | 0 | 0.0 | False | 0.0 | False | 2022 | 3 | 2022-03 | Thursday | 4 | Dry |
| 2022-03-11 | 329 | 115 | 0 | 0.0 | False | 0.0 | False | 2022 | 3 | 2022-03 | Friday | 5 | Dry |
| 2022-03-12 | 253 | 80 | 0 | 12.7 | False | 0.0 | True | 2022 | 3 | 2022-03 | Saturday | 6 | Snowfall |
| 2022-03-13 | 274 | 85 | 0 | 0.0 | True | 0.0 | True | 2022 | 3 | 2022-03 | Sunday | 7 | Snowfall |
| 2022-03-14 | 311 | 118 | 0 | 0.0 | False | 0.0 | False | 2022 | 3 | 2022-03 | Monday | 1 | Dry |
| 2022-03-15 | 295 | 106 | 0 | 0.0 | True | 0.0 | False | 2022 | 3 | 2022-03 | Tuesday | 2 | Trace or under 1 mm |
| 2022-03-16 | 311 | 118 | 0 | 0.0 | False | 0.0 | False | 2022 | 3 | 2022-03 | Wednesday | 3 | Dry |
| 2022-03-17 | 279 | 105 | 0 | 2.0 | False | 0.0 | False | 2022 | 3 | 2022-03 | Thursday | 4 | Precipitation ≥1 mm |
| 2022-03-18 | 362 | 139 | 0 | 0.0 | False | 0.0 | False | 2022 | 3 | 2022-03 | Friday | 5 | Dry |
| 2022-03-19 | 287 | 101 | 0 | 1.3 | False | 0.0 | False | 2022 | 3 | 2022-03 | Saturday | 6 | Precipitation ≥1 mm |
| 2022-03-20 | 259 | 99 | 0 | 0.0 | False | 0.0 | False | 2022 | 3 | 2022-03 | Sunday | 7 | Dry |
| 2022-03-21 | 293 | 115 | 0 | 0.0 | False | 0.0 | False | 2022 | 3 | 2022-03 | Monday | 1 | Dry |
| 2022-03-22 | 290 | 97 | 0 | 0.0 | False | 0.0 | False | 2022 | 3 | 2022-03 | Tuesday | 2 | Dry |
| 2022-03-23 | 273 | 94 | 0 | 1.5 | False | 0.0 | False | 2022 | 3 | 2022-03 | Wednesday | 3 | Precipitation ≥1 mm |
| 2022-03-24 | 266 | 106 | 0 | 23.6 | False | 0.0 | False | 2022 | 3 | 2022-03 | Thursday | 4 | Precipitation ≥1 mm |
| 2022-03-25 | 307 | 95 | 0 | 0.5 | False | 0.0 | False | 2022 | 3 | 2022-03 | Friday | 5 | Trace or under 1 mm |
| 2022-03-26 | 288 | 98 | 0 | 0.0 | True | 0.0 | False | 2022 | 3 | 2022-03 | Saturday | 6 | Trace or under 1 mm |
| 2022-03-27 | 267 | 88 | 0 | 0.0 | True | 0.0 | True | 2022 | 3 | 2022-03 | Sunday | 7 | Snowfall |
| 2022-03-28 | 299 | 106 | 0 | 0.0 | False | 0.0 | False | 2022 | 3 | 2022-03 | Monday | 1 | Dry |
| 2022-03-29 | 272 | 102 | 0 | 0.0 | False | 0.0 | False | 2022 | 3 | 2022-03 | Tuesday | 2 | Dry |
| 2022-03-30 | 285 | 92 | 0 | 0.0 | False | 0.0 | False | 2022 | 3 | 2022-03 | Wednesday | 3 | Dry |
| 2022-03-31 | 282 | 107 | 0 | 1.8 | False | 0.0 | False | 2022 | 3 | 2022-03 | Thursday | 4 | Precipitation ≥1 mm |
| 2022-04-01 | 290 | 106 | 0 | 7.1 | False | 0.0 | False | 2022 | 4 | 2022-04 | Friday | 5 | Precipitation ≥1 mm |
| 2022-04-02 | 277 | 97 | 0 | 0.0 | False | 0.0 | False | 2022 | 4 | 2022-04 | Saturday | 6 | Dry |
| 2022-04-03 | 257 | 83 | 0 | 3.0 | False | 0.0 | False | 2022 | 4 | 2022-04 | Sunday | 7 | Precipitation ≥1 mm |
| 2022-04-04 | 289 | 97 | 0 | 0.0 | False | 0.0 | False | 2022 | 4 | 2022-04 | Monday | 1 | Dry |
| 2022-04-05 | 252 | 84 | 0 | 1.0 | False | 0.0 | False | 2022 | 4 | 2022-04 | Tuesday | 2 | Precipitation ≥1 mm |
| 2022-04-06 | 253 | 92 | 0 | 11.4 | False | 0.0 | False | 2022 | 4 | 2022-04 | Wednesday | 3 | Precipitation ≥1 mm |
| 2022-04-07 | 283 | 107 | 0 | 28.4 | False | 0.0 | False | 2022 | 4 | 2022-04 | Thursday | 4 | Precipitation ≥1 mm |
| 2022-04-08 | 343 | 137 | 0 | 0.8 | False | 0.0 | False | 2022 | 4 | 2022-04 | Friday | 5 | Trace or under 1 mm |
| 2022-04-09 | 293 | 106 | 0 | 1.3 | False | 0.0 | False | 2022 | 4 | 2022-04 | Saturday | 6 | Precipitation ≥1 mm |
| 2022-04-10 | 285 | 95 | 0 | 0.0 | True | 0.0 | False | 2022 | 4 | 2022-04 | Sunday | 7 | Trace or under 1 mm |
| 2022-04-11 | 283 | 102 | 0 | 0.0 | False | 0.0 | False | 2022 | 4 | 2022-04 | Monday | 1 | Dry |
| 2022-04-12 | 312 | 123 | 0 | 1.8 | False | 0.0 | False | 2022 | 4 | 2022-04 | Tuesday | 2 | Precipitation ≥1 mm |
| 2022-04-13 | 296 | 119 | 0 | 0.0 | False | 0.0 | False | 2022 | 4 | 2022-04 | Wednesday | 3 | Dry |
| 2022-04-14 | 331 | 129 | 0 | 1.5 | False | 0.0 | False | 2022 | 4 | 2022-04 | Thursday | 4 | Precipitation ≥1 mm |
| 2022-04-15 | 292 | 115 | 0 | 0.0 | False | 0.0 | False | 2022 | 4 | 2022-04 | Friday | 5 | Dry |
| 2022-04-16 | 282 | 103 | 0 | 5.1 | False | 0.0 | False | 2022 | 4 | 2022-04 | Saturday | 6 | Precipitation ≥1 mm |
| 2022-04-17 | 241 | 93 | 0 | 0.0 | False | 0.0 | False | 2022 | 4 | 2022-04 | Sunday | 7 | Dry |
| 2022-04-18 | 239 | 75 | 0 | 21.6 | False | 0.0 | False | 2022 | 4 | 2022-04 | Monday | 1 | Precipitation ≥1 mm |
| 2022-04-19 | 256 | 85 | 0 | 31.5 | False | 0.0 | False | 2022 | 4 | 2022-04 | Tuesday | 2 | Precipitation ≥1 mm |
| 2022-04-20 | 283 | 109 | 0 | 0.0 | False | 0.0 | False | 2022 | 4 | 2022-04 | Wednesday | 3 | Dry |
| 2022-04-21 | 237 | 83 | 0 | 0.0 | False | 0.0 | False | 2022 | 4 | 2022-04 | Thursday | 4 | Dry |
| 2022-04-22 | 276 | 104 | 0 | 0.0 | False | 0.0 | False | 2022 | 4 | 2022-04 | Friday | 5 | Dry |
| 2022-04-23 | 285 | 88 | 0 | 0.0 | False | 0.0 | False | 2022 | 4 | 2022-04 | Saturday | 6 | Dry |
| 2022-04-24 | 271 | 102 | 0 | 0.0 | False | 0.0 | False | 2022 | 4 | 2022-04 | Sunday | 7 | Dry |
| 2022-04-25 | 256 | 98 | 0 | 0.0 | False | 0.0 | False | 2022 | 4 | 2022-04 | Monday | 1 | Dry |
| 2022-04-26 | 244 | 87 | 0 | 0.5 | False | 0.0 | False | 2022 | 4 | 2022-04 | Tuesday | 2 | Trace or under 1 mm |
| 2022-04-27 | 314 | 107 | 0 | 0.0 | False | 0.0 | False | 2022 | 4 | 2022-04 | Wednesday | 3 | Dry |
| 2022-04-28 | 348 | 118 | 0 | 0.0 | False | 0.0 | False | 2022 | 4 | 2022-04 | Thursday | 4 | Dry |
| 2022-04-29 | 361 | 135 | 0 | 0.0 | False | 0.0 | False | 2022 | 4 | 2022-04 | Friday | 5 | Dry |
| 2022-04-30 | 321 | 121 | 0 | 0.0 | False | 0.0 | False | 2022 | 4 | 2022-04 | Saturday | 6 | Dry |
| 2022-05-01 | 278 | 99 | 0 | 0.0 | True | 0.0 | False | 2022 | 5 | 2022-05 | Sunday | 7 | Trace or under 1 mm |
| 2022-05-02 | 282 | 113 | 0 | 5.8 | False | 0.0 | False | 2022 | 5 | 2022-05 | Monday | 1 | Precipitation ≥1 mm |
| 2022-05-03 | 282 | 113 | 0 | 0.0 | False | 0.0 | False | 2022 | 5 | 2022-05 | Tuesday | 2 | Dry |
| 2022-05-04 | 251 | 79 | 0 | 2.0 | False | 0.0 | False | 2022 | 5 | 2022-05 | Wednesday | 3 | Precipitation ≥1 mm |
| 2022-05-05 | 352 | 123 | 0 | 0.0 | False | 0.0 | False | 2022 | 5 | 2022-05 | Thursday | 4 | Dry |
| 2022-05-06 | 365 | 149 | 0 | 17.5 | False | 0.0 | False | 2022 | 5 | 2022-05 | Friday | 5 | Precipitation ≥1 mm |
| 2022-05-07 | 293 | 88 | 0 | 23.4 | False | 0.0 | False | 2022 | 5 | 2022-05 | Saturday | 6 | Precipitation ≥1 mm |
| 2022-05-08 | 260 | 71 | 0 | 0.0 | True | 0.0 | False | 2022 | 5 | 2022-05 | Sunday | 7 | Trace or under 1 mm |
| 2022-05-09 | 295 | 114 | 0 | 0.0 | False | 0.0 | False | 2022 | 5 | 2022-05 | Monday | 1 | Dry |
| 2022-05-10 | 296 | 107 | 0 | 0.0 | False | 0.0 | False | 2022 | 5 | 2022-05 | Tuesday | 2 | Dry |
| 2022-05-11 | 300 | 110 | 0 | 0.0 | False | 0.0 | False | 2022 | 5 | 2022-05 | Wednesday | 3 | Dry |
| 2022-05-12 | 308 | 125 | 0 | 0.0 | False | 0.0 | False | 2022 | 5 | 2022-05 | Thursday | 4 | Dry |
| 2022-05-13 | 332 | 129 | 0 | 0.8 | False | 0.0 | False | 2022 | 5 | 2022-05 | Friday | 5 | Trace or under 1 mm |
| 2022-05-14 | 277 | 104 | 0 | 5.6 | False | 0.0 | False | 2022 | 5 | 2022-05 | Saturday | 6 | Precipitation ≥1 mm |
| 2022-05-15 | 306 | 126 | 0 | 2.5 | False | 0.0 | False | 2022 | 5 | 2022-05 | Sunday | 7 | Precipitation ≥1 mm |
| 2022-05-16 | 298 | 121 | 0 | 3.0 | False | 0.0 | False | 2022 | 5 | 2022-05 | Monday | 1 | Precipitation ≥1 mm |
| 2022-05-17 | 315 | 128 | 0 | 0.0 | False | 0.0 | False | 2022 | 5 | 2022-05 | Tuesday | 2 | Dry |
| 2022-05-18 | 336 | 134 | 0 | 0.3 | False | 0.0 | False | 2022 | 5 | 2022-05 | Wednesday | 3 | Trace or under 1 mm |
| 2022-05-19 | 321 | 123 | 0 | 18.5 | False | 0.0 | False | 2022 | 5 | 2022-05 | Thursday | 4 | Precipitation ≥1 mm |
| 2022-05-20 | 324 | 131 | 0 | 10.2 | False | 0.0 | False | 2022 | 5 | 2022-05 | Friday | 5 | Precipitation ≥1 mm |
| 2022-05-21 | 349 | 133 | 0 | 0.0 | False | 0.0 | False | 2022 | 5 | 2022-05 | Saturday | 6 | Dry |
| 2022-05-22 | 319 | 109 | 0 | 0.0 | False | 0.0 | False | 2022 | 5 | 2022-05 | Sunday | 7 | Dry |
| 2022-05-23 | 334 | 121 | 0 | 0.0 | False | 0.0 | False | 2022 | 5 | 2022-05 | Monday | 1 | Dry |
| 2022-05-24 | 278 | 113 | 0 | 0.0 | True | 0.0 | False | 2022 | 5 | 2022-05 | Tuesday | 2 | Trace or under 1 mm |
| 2022-05-25 | 304 | 128 | 0 | 0.0 | False | 0.0 | False | 2022 | 5 | 2022-05 | Wednesday | 3 | Dry |
| 2022-05-26 | 310 | 103 | 0 | 0.0 | False | 0.0 | False | 2022 | 5 | 2022-05 | Thursday | 4 | Dry |
| 2022-05-27 | 315 | 112 | 0 | 6.9 | False | 0.0 | False | 2022 | 5 | 2022-05 | Friday | 5 | Precipitation ≥1 mm |
| 2022-05-28 | 293 | 98 | 0 | 18.3 | False | 0.0 | False | 2022 | 5 | 2022-05 | Saturday | 6 | Precipitation ≥1 mm |
| 2022-05-29 | 282 | 117 | 0 | 0.0 | False | 0.0 | False | 2022 | 5 | 2022-05 | Sunday | 7 | Dry |
| 2022-05-30 | 255 | 115 | 0 | 0.0 | False | 0.0 | False | 2022 | 5 | 2022-05 | Monday | 1 | Dry |
| 2022-05-31 | 354 | 131 | 0 | 0.0 | False | 0.0 | False | 2022 | 5 | 2022-05 | Tuesday | 2 | Dry |
| 2022-06-01 | 312 | 122 | 0 | 18.0 | False | 0.0 | False | 2022 | 6 | 2022-06 | Wednesday | 3 | Precipitation ≥1 mm |
| 2022-06-02 | 317 | 112 | 0 | 11.4 | False | 0.0 | False | 2022 | 6 | 2022-06 | Thursday | 4 | Precipitation ≥1 mm |
| 2022-06-03 | 320 | 129 | 0 | 0.0 | True | 0.0 | False | 2022 | 6 | 2022-06 | Friday | 5 | Trace or under 1 mm |
| 2022-06-04 | 300 | 129 | 0 | 0.0 | False | 0.0 | False | 2022 | 6 | 2022-06 | Saturday | 6 | Dry |
| 2022-06-05 | 299 | 117 | 0 | 0.0 | False | 0.0 | False | 2022 | 6 | 2022-06 | Sunday | 7 | Dry |
| 2022-06-06 | 311 | 129 | 0 | 0.0 | False | 0.0 | False | 2022 | 6 | 2022-06 | Monday | 1 | Dry |
| 2022-06-07 | 307 | 119 | 0 | 2.0 | False | 0.0 | False | 2022 | 6 | 2022-06 | Tuesday | 2 | Precipitation ≥1 mm |
| 2022-06-08 | 311 | 123 | 0 | 0.8 | False | 0.0 | False | 2022 | 6 | 2022-06 | Wednesday | 3 | Trace or under 1 mm |
| 2022-06-09 | 317 | 120 | 0 | 21.1 | False | 0.0 | False | 2022 | 6 | 2022-06 | Thursday | 4 | Precipitation ≥1 mm |
| 2022-06-10 | 366 | 143 | 0 | 0.0 | False | 0.0 | False | 2022 | 6 | 2022-06 | Friday | 5 | Dry |
| 2022-06-11 | 308 | 135 | 0 | 0.0 | True | 0.0 | False | 2022 | 6 | 2022-06 | Saturday | 6 | Trace or under 1 mm |
| 2022-06-12 | 275 | 92 | 0 | 1.3 | False | 0.0 | False | 2022 | 6 | 2022-06 | Sunday | 7 | Precipitation ≥1 mm |
| 2022-06-13 | 319 | 120 | 0 | 0.0 | True | 0.0 | False | 2022 | 6 | 2022-06 | Monday | 1 | Trace or under 1 mm |
| 2022-06-14 | 315 | 115 | 0 | 0.0 | False | 0.0 | False | 2022 | 6 | 2022-06 | Tuesday | 2 | Dry |
| 2022-06-15 | 361 | 165 | 0 | 0.0 | False | 0.0 | False | 2022 | 6 | 2022-06 | Wednesday | 3 | Dry |
| 2022-06-16 | 302 | 106 | 0 | 8.1 | False | 0.0 | False | 2022 | 6 | 2022-06 | Thursday | 4 | Precipitation ≥1 mm |
| 2022-06-17 | 369 | 133 | 0 | 0.0 | False | 0.0 | False | 2022 | 6 | 2022-06 | Friday | 5 | Dry |
| 2022-06-18 | 317 | 137 | 0 | 0.0 | False | 0.0 | False | 2022 | 6 | 2022-06 | Saturday | 6 | Dry |
| 2022-06-19 | 305 | 131 | 0 | 0.0 | False | 0.0 | False | 2022 | 6 | 2022-06 | Sunday | 7 | Dry |
| 2022-06-20 | 281 | 110 | 0 | 0.0 | False | 0.0 | False | 2022 | 6 | 2022-06 | Monday | 1 | Dry |
| 2022-06-21 | 317 | 115 | 0 | 1.5 | False | 0.0 | False | 2022 | 6 | 2022-06 | Tuesday | 2 | Precipitation ≥1 mm |
| 2022-06-22 | 265 | 100 | 0 | 0.5 | False | 0.0 | False | 2022 | 6 | 2022-06 | Wednesday | 3 | Trace or under 1 mm |
| 2022-06-23 | 298 | 112 | 0 | 2.0 | False | 0.0 | False | 2022 | 6 | 2022-06 | Thursday | 4 | Precipitation ≥1 mm |
| 2022-06-24 | 355 | 127 | 0 | 0.0 | False | 0.0 | False | 2022 | 6 | 2022-06 | Friday | 5 | Dry |
| 2022-06-25 | 364 | 132 | 0 | 0.0 | False | 0.0 | False | 2022 | 6 | 2022-06 | Saturday | 6 | Dry |
| 2022-06-26 | 343 | 140 | 0 | 0.0 | False | 0.0 | False | 2022 | 6 | 2022-06 | Sunday | 7 | Dry |
| 2022-06-27 | 303 | 115 | 0 | 7.4 | False | 0.0 | False | 2022 | 6 | 2022-06 | Monday | 1 | Precipitation ≥1 mm |
| 2022-06-28 | 295 | 138 | 0 | 0.0 | False | 0.0 | False | 2022 | 6 | 2022-06 | Tuesday | 2 | Dry |
| 2022-06-29 | 304 | 133 | 0 | 0.0 | False | 0.0 | False | 2022 | 6 | 2022-06 | Wednesday | 3 | Dry |
| 2022-06-30 | 322 | 130 | 0 | 0.0 | False | 0.0 | False | 2022 | 6 | 2022-06 | Thursday | 4 | Dry |
| 2022-07-01 | 316 | 126 | 0 | 0.0 | False | 0.0 | False | 2022 | 7 | 2022-07 | Friday | 5 | Dry |
| 2022-07-02 | 276 | 106 | 0 | 0.0 | True | 0.0 | False | 2022 | 7 | 2022-07 | Saturday | 6 | Trace or under 1 mm |
| 2022-07-03 | 250 | 93 | 0 | 0.0 | False | 0.0 | False | 2022 | 7 | 2022-07 | Sunday | 7 | Dry |
| 2022-07-04 | 255 | 109 | 0 | 0.0 | False | 0.0 | False | 2022 | 7 | 2022-07 | Monday | 1 | Dry |
| 2022-07-05 | 283 | 115 | 0 | 2.3 | False | 0.0 | False | 2022 | 7 | 2022-07 | Tuesday | 2 | Precipitation ≥1 mm |
| 2022-07-06 | 290 | 123 | 0 | 0.0 | False | 0.0 | False | 2022 | 7 | 2022-07 | Wednesday | 3 | Dry |
| 2022-07-07 | 285 | 129 | 0 | 0.0 | False | 0.0 | False | 2022 | 7 | 2022-07 | Thursday | 4 | Dry |
| 2022-07-08 | 297 | 121 | 0 | 6.1 | False | 0.0 | False | 2022 | 7 | 2022-07 | Friday | 5 | Precipitation ≥1 mm |
| 2022-07-09 | 259 | 91 | 0 | 0.0 | False | 0.0 | False | 2022 | 7 | 2022-07 | Saturday | 6 | Dry |
| 2022-07-10 | 250 | 86 | 0 | 0.0 | False | 0.0 | False | 2022 | 7 | 2022-07 | Sunday | 7 | Dry |
| 2022-07-11 | 279 | 127 | 0 | 0.0 | False | 0.0 | False | 2022 | 7 | 2022-07 | Monday | 1 | Dry |
| 2022-07-12 | 267 | 108 | 0 | 0.0 | False | 0.0 | False | 2022 | 7 | 2022-07 | Tuesday | 2 | Dry |
| 2022-07-13 | 307 | 135 | 0 | 0.0 | False | 0.0 | False | 2022 | 7 | 2022-07 | Wednesday | 3 | Dry |
| 2022-07-14 | 271 | 109 | 0 | 0.0 | False | 0.0 | False | 2022 | 7 | 2022-07 | Thursday | 4 | Dry |
| 2022-07-15 | 312 | 134 | 0 | 0.0 | False | 0.0 | False | 2022 | 7 | 2022-07 | Friday | 5 | Dry |
| 2022-07-16 | 277 | 123 | 0 | 28.2 | False | 0.0 | False | 2022 | 7 | 2022-07 | Saturday | 6 | Precipitation ≥1 mm |
| 2022-07-17 | 281 | 122 | 0 | 0.0 | True | 0.0 | False | 2022 | 7 | 2022-07 | Sunday | 7 | Trace or under 1 mm |
| 2022-07-18 | 303 | 114 | 0 | 47.0 | False | 0.0 | False | 2022 | 7 | 2022-07 | Monday | 1 | Precipitation ≥1 mm |
| 2022-07-19 | 292 | 130 | 0 | 0.0 | False | 0.0 | False | 2022 | 7 | 2022-07 | Tuesday | 2 | Dry |
| 2022-07-20 | 290 | 127 | 0 | 0.0 | False | 0.0 | False | 2022 | 7 | 2022-07 | Wednesday | 3 | Dry |
| 2022-07-21 | 297 | 133 | 0 | 4.1 | False | 0.0 | False | 2022 | 7 | 2022-07 | Thursday | 4 | Precipitation ≥1 mm |
| 2022-07-22 | 334 | 129 | 0 | 0.0 | True | 0.0 | False | 2022 | 7 | 2022-07 | Friday | 5 | Trace or under 1 mm |
| 2022-07-23 | 305 | 111 | 0 | 0.0 | False | 0.0 | False | 2022 | 7 | 2022-07 | Saturday | 6 | Dry |
| 2022-07-24 | 265 | 100 | 0 | 0.0 | False | 0.0 | False | 2022 | 7 | 2022-07 | Sunday | 7 | Dry |
| 2022-07-25 | 279 | 106 | 0 | 24.9 | False | 0.0 | False | 2022 | 7 | 2022-07 | Monday | 1 | Precipitation ≥1 mm |
| 2022-07-26 | 276 | 105 | 0 | 0.0 | False | 0.0 | False | 2022 | 7 | 2022-07 | Tuesday | 2 | Dry |
| 2022-07-27 | 287 | 110 | 0 | 0.0 | False | 0.0 | False | 2022 | 7 | 2022-07 | Wednesday | 3 | Dry |
| 2022-07-28 | 298 | 121 | 0 | 0.5 | False | 0.0 | False | 2022 | 7 | 2022-07 | Thursday | 4 | Trace or under 1 mm |
| 2022-07-29 | 310 | 116 | 0 | 2.5 | False | 0.0 | False | 2022 | 7 | 2022-07 | Friday | 5 | Precipitation ≥1 mm |
| 2022-07-30 | 306 | 110 | 0 | 0.0 | True | 0.0 | False | 2022 | 7 | 2022-07 | Saturday | 6 | Trace or under 1 mm |
| 2022-07-31 | 288 | 116 | 0 | 0.0 | True | 0.0 | False | 2022 | 7 | 2022-07 | Sunday | 7 | Trace or under 1 mm |
| 2022-08-01 | 294 | 102 | 0 | 12.2 | False | 0.0 | False | 2022 | 8 | 2022-08 | Monday | 1 | Precipitation ≥1 mm |
| 2022-08-02 | 293 | 120 | 0 | 0.0 | True | 0.0 | False | 2022 | 8 | 2022-08 | Tuesday | 2 | Trace or under 1 mm |
| 2022-08-03 | 324 | 143 | 0 | 0.0 | False | 0.0 | False | 2022 | 8 | 2022-08 | Wednesday | 3 | Dry |
| 2022-08-04 | 299 | 123 | 0 | 0.0 | False | 0.0 | False | 2022 | 8 | 2022-08 | Thursday | 4 | Dry |
| 2022-08-05 | 323 | 138 | 0 | 0.0 | False | 0.0 | False | 2022 | 8 | 2022-08 | Friday | 5 | Dry |
| 2022-08-06 | 313 | 123 | 0 | 0.0 | False | 0.0 | False | 2022 | 8 | 2022-08 | Saturday | 6 | Dry |
| 2022-08-07 | 267 | 96 | 0 | 4.1 | False | 0.0 | False | 2022 | 8 | 2022-08 | Sunday | 7 | Precipitation ≥1 mm |
| 2022-08-08 | 318 | 138 | 0 | 0.0 | False | 0.0 | False | 2022 | 8 | 2022-08 | Monday | 1 | Dry |
| 2022-08-09 | 284 | 117 | 0 | 0.8 | False | 0.0 | False | 2022 | 8 | 2022-08 | Tuesday | 2 | Trace or under 1 mm |
| 2022-08-10 | 262 | 110 | 0 | 0.0 | False | 0.0 | False | 2022 | 8 | 2022-08 | Wednesday | 3 | Dry |
| 2022-08-11 | 287 | 115 | 0 | 2.8 | False | 0.0 | False | 2022 | 8 | 2022-08 | Thursday | 4 | Precipitation ≥1 mm |
| 2022-08-12 | 351 | 152 | 0 | 0.0 | False | 0.0 | False | 2022 | 8 | 2022-08 | Friday | 5 | Dry |
| 2022-08-13 | 307 | 116 | 0 | 0.0 | False | 0.0 | False | 2022 | 8 | 2022-08 | Saturday | 6 | Dry |
| 2022-08-14 | 305 | 114 | 0 | 0.0 | False | 0.0 | False | 2022 | 8 | 2022-08 | Sunday | 7 | Dry |
| 2022-08-15 | 241 | 102 | 0 | 0.0 | False | 0.0 | False | 2022 | 8 | 2022-08 | Monday | 1 | Dry |
| 2022-08-16 | 291 | 112 | 0 | 0.0 | False | 0.0 | False | 2022 | 8 | 2022-08 | Tuesday | 2 | Dry |
| 2022-08-17 | 261 | 120 | 0 | 8.6 | False | 0.0 | False | 2022 | 8 | 2022-08 | Wednesday | 3 | Precipitation ≥1 mm |
| 2022-08-18 | 283 | 129 | 0 | 0.0 | False | 0.0 | False | 2022 | 8 | 2022-08 | Thursday | 4 | Dry |
| 2022-08-19 | 286 | 126 | 0 | 0.0 | False | 0.0 | False | 2022 | 8 | 2022-08 | Friday | 5 | Dry |
| 2022-08-20 | 310 | 118 | 0 | 0.0 | False | 0.0 | False | 2022 | 8 | 2022-08 | Saturday | 6 | Dry |
| 2022-08-21 | 272 | 101 | 0 | 0.0 | False | 0.0 | False | 2022 | 8 | 2022-08 | Sunday | 7 | Dry |
| 2022-08-22 | 249 | 99 | 0 | 5.8 | False | 0.0 | False | 2022 | 8 | 2022-08 | Monday | 1 | Precipitation ≥1 mm |
| 2022-08-23 | 273 | 119 | 0 | 0.0 | True | 0.0 | False | 2022 | 8 | 2022-08 | Tuesday | 2 | Trace or under 1 mm |
| 2022-08-24 | 231 | 72 | 0 | 0.0 | False | 0.0 | False | 2022 | 8 | 2022-08 | Wednesday | 3 | Dry |
| 2022-08-25 | 277 | 109 | 0 | 0.0 | False | 0.0 | False | 2022 | 8 | 2022-08 | Thursday | 4 | Dry |
| 2022-08-26 | 297 | 115 | 0 | 6.1 | False | 0.0 | False | 2022 | 8 | 2022-08 | Friday | 5 | Precipitation ≥1 mm |
| 2022-08-27 | 306 | 113 | 0 | 0.0 | False | 0.0 | False | 2022 | 8 | 2022-08 | Saturday | 6 | Dry |
| 2022-08-28 | 284 | 114 | 0 | 0.0 | False | 0.0 | False | 2022 | 8 | 2022-08 | Sunday | 7 | Dry |
| 2022-08-29 | 259 | 108 | 0 | 0.0 | False | 0.0 | False | 2022 | 8 | 2022-08 | Monday | 1 | Dry |
| 2022-08-30 | 283 | 120 | 0 | 3.0 | False | 0.0 | False | 2022 | 8 | 2022-08 | Tuesday | 2 | Precipitation ≥1 mm |
| 2022-08-31 | 293 | 132 | 0 | 0.0 | True | 0.0 | False | 2022 | 8 | 2022-08 | Wednesday | 3 | Trace or under 1 mm |
| 2022-09-01 | 302 | 115 | 0 | 0.0 | False | 0.0 | False | 2022 | 9 | 2022-09 | Thursday | 4 | Dry |
| 2022-09-02 | 289 | 119 | 0 | 0.0 | False | 0.0 | False | 2022 | 9 | 2022-09 | Friday | 5 | Dry |
| 2022-09-03 | 299 | 135 | 0 | 0.0 | False | 0.0 | False | 2022 | 9 | 2022-09 | Saturday | 6 | Dry |
| 2022-09-04 | 251 | 93 | 0 | 0.0 | True | 0.0 | False | 2022 | 9 | 2022-09 | Sunday | 7 | Trace or under 1 mm |
| 2022-09-05 | 254 | 96 | 0 | 1.5 | False | 0.0 | False | 2022 | 9 | 2022-09 | Monday | 1 | Precipitation ≥1 mm |
| 2022-09-06 | 339 | 132 | 0 | 19.8 | False | 0.0 | False | 2022 | 9 | 2022-09 | Tuesday | 2 | Precipitation ≥1 mm |
| 2022-09-07 | 261 | 82 | 0 | 0.0 | False | 0.0 | False | 2022 | 9 | 2022-09 | Wednesday | 3 | Dry |
| 2022-09-08 | 301 | 122 | 0 | 0.0 | False | 0.0 | False | 2022 | 9 | 2022-09 | Thursday | 4 | Dry |
| 2022-09-09 | 364 | 136 | 0 | 0.0 | False | 0.0 | False | 2022 | 9 | 2022-09 | Friday | 5 | Dry |
| 2022-09-10 | 272 | 118 | 0 | 0.0 | False | 0.0 | False | 2022 | 9 | 2022-09 | Saturday | 6 | Dry |
| 2022-09-11 | 260 | 109 | 0 | 8.1 | False | 0.0 | False | 2022 | 9 | 2022-09 | Sunday | 7 | Precipitation ≥1 mm |
| 2022-09-12 | 314 | 117 | 0 | 20.6 | False | 0.0 | False | 2022 | 9 | 2022-09 | Monday | 1 | Precipitation ≥1 mm |
| 2022-09-13 | 326 | 114 | 0 | 10.4 | False | 0.0 | False | 2022 | 9 | 2022-09 | Tuesday | 2 | Precipitation ≥1 mm |
| 2022-09-14 | 308 | 136 | 0 | 0.0 | False | 0.0 | False | 2022 | 9 | 2022-09 | Wednesday | 3 | Dry |
| 2022-09-15 | 333 | 129 | 0 | 0.0 | False | 0.0 | False | 2022 | 9 | 2022-09 | Thursday | 4 | Dry |
| 2022-09-16 | 350 | 153 | 0 | 0.0 | False | 0.0 | False | 2022 | 9 | 2022-09 | Friday | 5 | Dry |
| 2022-09-17 | 262 | 109 | 0 | 0.0 | False | 0.0 | False | 2022 | 9 | 2022-09 | Saturday | 6 | Dry |
| 2022-09-18 | 295 | 122 | 0 | 0.0 | False | 0.0 | False | 2022 | 9 | 2022-09 | Sunday | 7 | Dry |
| 2022-09-19 | 294 | 111 | 0 | 3.6 | False | 0.0 | False | 2022 | 9 | 2022-09 | Monday | 1 | Precipitation ≥1 mm |
| 2022-09-20 | 288 | 115 | 0 | 0.0 | False | 0.0 | False | 2022 | 9 | 2022-09 | Tuesday | 2 | Dry |
| 2022-09-21 | 335 | 139 | 0 | 0.0 | False | 0.0 | False | 2022 | 9 | 2022-09 | Wednesday | 3 | Dry |
| 2022-09-22 | 279 | 104 | 0 | 11.9 | False | 0.0 | False | 2022 | 9 | 2022-09 | Thursday | 4 | Precipitation ≥1 mm |
| 2022-09-23 | 322 | 129 | 0 | 0.0 | False | 0.0 | False | 2022 | 9 | 2022-09 | Friday | 5 | Dry |
| 2022-09-24 | 287 | 97 | 0 | 0.0 | False | 0.0 | False | 2022 | 9 | 2022-09 | Saturday | 6 | Dry |
| 2022-09-25 | 284 | 113 | 0 | 28.2 | False | 0.0 | False | 2022 | 9 | 2022-09 | Sunday | 7 | Precipitation ≥1 mm |
| 2022-09-26 | 260 | 109 | 0 | 0.0 | False | 0.0 | False | 2022 | 9 | 2022-09 | Monday | 1 | Dry |
| 2022-09-27 | 228 | 93 | 0 | 0.0 | False | 0.0 | False | 2022 | 9 | 2022-09 | Tuesday | 2 | Dry |
| 2022-09-28 | 284 | 117 | 0 | 0.0 | False | 0.0 | False | 2022 | 9 | 2022-09 | Wednesday | 3 | Dry |
| 2022-09-29 | 315 | 121 | 0 | 0.0 | False | 0.0 | False | 2022 | 9 | 2022-09 | Thursday | 4 | Dry |
| 2022-09-30 | 328 | 129 | 0 | 0.0 | False | 0.0 | False | 2022 | 9 | 2022-09 | Friday | 5 | Dry |
| 2022-10-01 | 328 | 115 | 0 | 15.0 | False | 0.0 | False | 2022 | 10 | 2022-10 | Saturday | 6 | Precipitation ≥1 mm |
| 2022-10-02 | 246 | 84 | 0 | 0.0 | True | 0.0 | False | 2022 | 10 | 2022-10 | Sunday | 7 | Trace or under 1 mm |
| 2022-10-03 | 324 | 110 | 0 | 11.9 | False | 0.0 | False | 2022 | 10 | 2022-10 | Monday | 1 | Precipitation ≥1 mm |
| 2022-10-04 | 270 | 111 | 0 | 47.0 | False | 0.0 | False | 2022 | 10 | 2022-10 | Tuesday | 2 | Precipitation ≥1 mm |
| 2022-10-05 | 244 | 111 | 0 | 9.4 | False | 0.0 | False | 2022 | 10 | 2022-10 | Wednesday | 3 | Precipitation ≥1 mm |
| 2022-10-06 | 336 | 139 | 0 | 0.0 | False | 0.0 | False | 2022 | 10 | 2022-10 | Thursday | 4 | Dry |
| 2022-10-07 | 323 | 128 | 0 | 0.0 | True | 0.0 | False | 2022 | 10 | 2022-10 | Friday | 5 | Trace or under 1 mm |
| 2022-10-08 | 305 | 127 | 0 | 0.8 | False | 0.0 | False | 2022 | 10 | 2022-10 | Saturday | 6 | Trace or under 1 mm |
| 2022-10-09 | 243 | 77 | 0 | 0.0 | False | 0.0 | False | 2022 | 10 | 2022-10 | Sunday | 7 | Dry |
| 2022-10-10 | 216 | 75 | 0 | 0.0 | False | 0.0 | False | 2022 | 10 | 2022-10 | Monday | 1 | Dry |
| 2022-10-11 | 278 | 113 | 0 | 0.0 | False | 0.0 | False | 2022 | 10 | 2022-10 | Tuesday | 2 | Dry |
| 2022-10-12 | 315 | 129 | 0 | 0.0 | False | 0.0 | False | 2022 | 10 | 2022-10 | Wednesday | 3 | Dry |
| 2022-10-13 | 304 | 127 | 0 | 20.3 | False | 0.0 | False | 2022 | 10 | 2022-10 | Thursday | 4 | Precipitation ≥1 mm |
| 2022-10-14 | 347 | 154 | 0 | 4.8 | False | 0.0 | False | 2022 | 10 | 2022-10 | Friday | 5 | Precipitation ≥1 mm |
| 2022-10-15 | 275 | 99 | 0 | 0.0 | False | 0.0 | False | 2022 | 10 | 2022-10 | Saturday | 6 | Dry |
| 2022-10-16 | 248 | 92 | 0 | 0.0 | False | 0.0 | False | 2022 | 10 | 2022-10 | Sunday | 7 | Dry |
| 2022-10-17 | 263 | 104 | 0 | 3.6 | False | 0.0 | False | 2022 | 10 | 2022-10 | Monday | 1 | Precipitation ≥1 mm |
| 2022-10-18 | 250 | 105 | 0 | 0.0 | True | 0.0 | False | 2022 | 10 | 2022-10 | Tuesday | 2 | Trace or under 1 mm |
| 2022-10-19 | 286 | 110 | 0 | 0.0 | False | 0.0 | False | 2022 | 10 | 2022-10 | Wednesday | 3 | Dry |
| 2022-10-20 | 299 | 115 | 0 | 0.0 | False | 0.0 | False | 2022 | 10 | 2022-10 | Thursday | 4 | Dry |
| 2022-10-21 | 335 | 125 | 0 | 0.0 | False | 0.0 | False | 2022 | 10 | 2022-10 | Friday | 5 | Dry |
| 2022-10-22 | 326 | 114 | 0 | 0.0 | False | 0.0 | False | 2022 | 10 | 2022-10 | Saturday | 6 | Dry |
| 2022-10-23 | 241 | 75 | 0 | 0.5 | False | 0.0 | False | 2022 | 10 | 2022-10 | Sunday | 7 | Trace or under 1 mm |
| 2022-10-24 | 296 | 127 | 0 | 13.2 | False | 0.0 | False | 2022 | 10 | 2022-10 | Monday | 1 | Precipitation ≥1 mm |
| 2022-10-25 | 295 | 132 | 0 | 0.0 | True | 0.0 | False | 2022 | 10 | 2022-10 | Tuesday | 2 | Trace or under 1 mm |
| 2022-10-26 | 266 | 98 | 0 | 0.0 | False | 0.0 | False | 2022 | 10 | 2022-10 | Wednesday | 3 | Dry |
| 2022-10-27 | 315 | 124 | 0 | 0.0 | False | 0.0 | False | 2022 | 10 | 2022-10 | Thursday | 4 | Dry |
| 2022-10-28 | 302 | 123 | 0 | 0.0 | False | 0.0 | False | 2022 | 10 | 2022-10 | Friday | 5 | Dry |
| 2022-10-29 | 308 | 115 | 0 | 0.0 | False | 0.0 | False | 2022 | 10 | 2022-10 | Saturday | 6 | Dry |
| 2022-10-30 | 290 | 108 | 0 | 0.0 | False | 0.0 | False | 2022 | 10 | 2022-10 | Sunday | 7 | Dry |
| 2022-10-31 | 286 | 103 | 0 | 2.5 | False | 0.0 | False | 2022 | 10 | 2022-10 | Monday | 1 | Precipitation ≥1 mm |
| 2022-11-01 | 280 | 114 | 0 | 2.0 | False | 0.0 | False | 2022 | 11 | 2022-11 | Tuesday | 2 | Precipitation ≥1 mm |
| 2022-11-02 | 322 | 159 | 0 | 0.0 | False | 0.0 | False | 2022 | 11 | 2022-11 | Wednesday | 3 | Dry |
| 2022-11-03 | 318 | 143 | 0 | 0.0 | False | 0.0 | False | 2022 | 11 | 2022-11 | Thursday | 4 | Dry |
| 2022-11-04 | 287 | 126 | 0 | 0.0 | False | 0.0 | False | 2022 | 11 | 2022-11 | Friday | 5 | Dry |
| 2022-11-05 | 294 | 124 | 0 | 0.0 | False | 0.0 | False | 2022 | 11 | 2022-11 | Saturday | 6 | Dry |
| 2022-11-06 | 232 | 89 | 0 | 0.0 | True | 0.0 | False | 2022 | 11 | 2022-11 | Sunday | 7 | Trace or under 1 mm |
| 2022-11-07 | 280 | 134 | 0 | 0.0 | True | 0.0 | False | 2022 | 11 | 2022-11 | Monday | 1 | Trace or under 1 mm |
| 2022-11-08 | 231 | 93 | 0 | 0.0 | False | 0.0 | False | 2022 | 11 | 2022-11 | Tuesday | 2 | Dry |
| 2022-11-09 | 259 | 98 | 0 | 0.0 | False | 0.0 | False | 2022 | 11 | 2022-11 | Wednesday | 3 | Dry |
| 2022-11-10 | 266 | 113 | 0 | 0.0 | False | 0.0 | False | 2022 | 11 | 2022-11 | Thursday | 4 | Dry |
| 2022-11-11 | 310 | 124 | 0 | 22.6 | False | 0.0 | False | 2022 | 11 | 2022-11 | Friday | 5 | Precipitation ≥1 mm |
| 2022-11-12 | 270 | 106 | 0 | 2.0 | False | 0.0 | False | 2022 | 11 | 2022-11 | Saturday | 6 | Precipitation ≥1 mm |
| 2022-11-13 | 237 | 81 | 0 | 1.0 | False | 0.0 | False | 2022 | 11 | 2022-11 | Sunday | 7 | Precipitation ≥1 mm |
| 2022-11-14 | 264 | 94 | 0 | 0.0 | False | 0.0 | False | 2022 | 11 | 2022-11 | Monday | 1 | Dry |
| 2022-11-15 | 298 | 113 | 0 | 14.2 | False | 0.0 | False | 2022 | 11 | 2022-11 | Tuesday | 2 | Precipitation ≥1 mm |
| 2022-11-16 | 303 | 123 | 0 | 7.1 | False | 0.0 | False | 2022 | 11 | 2022-11 | Wednesday | 3 | Precipitation ≥1 mm |
| 2022-11-17 | 290 | 98 | 0 | 0.0 | False | 0.0 | False | 2022 | 11 | 2022-11 | Thursday | 4 | Dry |
| 2022-11-18 | 285 | 110 | 0 | 0.0 | False | 0.0 | False | 2022 | 11 | 2022-11 | Friday | 5 | Dry |
| 2022-11-19 | 319 | 121 | 0 | 0.0 | False | 0.0 | False | 2022 | 11 | 2022-11 | Saturday | 6 | Dry |
| 2022-11-20 | 249 | 75 | 0 | 0.0 | False | 0.0 | False | 2022 | 11 | 2022-11 | Sunday | 7 | Dry |
| 2022-11-21 | 306 | 108 | 0 | 0.0 | False | 0.0 | False | 2022 | 11 | 2022-11 | Monday | 1 | Dry |
| 2022-11-22 | 306 | 95 | 0 | 0.0 | False | 0.0 | False | 2022 | 11 | 2022-11 | Tuesday | 2 | Dry |
| 2022-11-23 | 297 | 122 | 0 | 0.0 | False | 0.0 | False | 2022 | 11 | 2022-11 | Wednesday | 3 | Dry |
| 2022-11-24 | 191 | 63 | 0 | 0.0 | False | 0.0 | False | 2022 | 11 | 2022-11 | Thursday | 4 | Dry |
| 2022-11-25 | 233 | 83 | 0 | 0.5 | False | 0.0 | False | 2022 | 11 | 2022-11 | Friday | 5 | Trace or under 1 mm |
| 2022-11-26 | 247 | 113 | 0 | 0.0 | False | 0.0 | False | 2022 | 11 | 2022-11 | Saturday | 6 | Dry |
| 2022-11-27 | 238 | 92 | 0 | 17.8 | False | 0.0 | False | 2022 | 11 | 2022-11 | Sunday | 7 | Precipitation ≥1 mm |
| 2022-11-28 | 254 | 105 | 0 | 0.0 | True | 0.0 | False | 2022 | 11 | 2022-11 | Monday | 1 | Trace or under 1 mm |
| 2022-11-29 | 240 | 87 | 0 | 0.0 | False | 0.0 | False | 2022 | 11 | 2022-11 | Tuesday | 2 | Dry |
| 2022-11-30 | 279 | 112 | 0 | 12.7 | False | 0.0 | False | 2022 | 11 | 2022-11 | Wednesday | 3 | Precipitation ≥1 mm |
| 2022-12-01 | 291 | 108 | 0 | 0.0 | False | 0.0 | False | 2022 | 12 | 2022-12 | Thursday | 4 | Dry |
| 2022-12-02 | 298 | 117 | 0 | 0.0 | False | 0.0 | False | 2022 | 12 | 2022-12 | Friday | 5 | Dry |
| 2022-12-03 | 280 | 96 | 0 | 12.4 | False | 0.0 | False | 2022 | 12 | 2022-12 | Saturday | 6 | Precipitation ≥1 mm |
| 2022-12-04 | 255 | 97 | 0 | 0.0 | False | 0.0 | False | 2022 | 12 | 2022-12 | Sunday | 7 | Dry |
| 2022-12-05 | 269 | 98 | 0 | 0.0 | False | 0.0 | False | 2022 | 12 | 2022-12 | Monday | 1 | Dry |
| 2022-12-06 | 318 | 139 | 0 | 26.7 | False | 0.0 | False | 2022 | 12 | 2022-12 | Tuesday | 2 | Precipitation ≥1 mm |
| 2022-12-07 | 298 | 136 | 0 | 6.6 | False | 0.0 | False | 2022 | 12 | 2022-12 | Wednesday | 3 | Precipitation ≥1 mm |
| 2022-12-08 | 286 | 101 | 0 | 0.0 | False | 0.0 | False | 2022 | 12 | 2022-12 | Thursday | 4 | Dry |
| 2022-12-09 | 305 | 115 | 0 | 0.0 | False | 0.0 | False | 2022 | 12 | 2022-12 | Friday | 5 | Dry |
| 2022-12-10 | 253 | 106 | 0 | 0.0 | True | 0.0 | False | 2022 | 12 | 2022-12 | Saturday | 6 | Trace or under 1 mm |
| 2022-12-11 | 234 | 90 | 0 | 8.1 | False | 0.0 | True | 2022 | 12 | 2022-12 | Sunday | 7 | Snowfall |
| 2022-12-12 | 282 | 104 | 0 | 0.3 | False | 0.0 | True | 2022 | 12 | 2022-12 | Monday | 1 | Snowfall |
| 2022-12-13 | 302 | 118 | 0 | 0.0 | False | 0.0 | False | 2022 | 12 | 2022-12 | Tuesday | 2 | Dry |
| 2022-12-14 | 261 | 97 | 0 | 0.0 | False | 0.0 | False | 2022 | 12 | 2022-12 | Wednesday | 3 | Dry |
| 2022-12-15 | 335 | 160 | 0 | 13.0 | False | 0.0 | False | 2022 | 12 | 2022-12 | Thursday | 4 | Precipitation ≥1 mm |
| 2022-12-16 | 373 | 162 | 0 | 21.6 | False | 0.0 | False | 2022 | 12 | 2022-12 | Friday | 5 | Precipitation ≥1 mm |
| 2022-12-17 | 278 | 87 | 0 | 0.0 | False | 0.0 | False | 2022 | 12 | 2022-12 | Saturday | 6 | Dry |
| 2022-12-18 | 241 | 83 | 0 | 0.0 | False | 0.0 | False | 2022 | 12 | 2022-12 | Sunday | 7 | Dry |
| 2022-12-19 | 277 | 115 | 0 | 0.0 | False | 0.0 | False | 2022 | 12 | 2022-12 | Monday | 1 | Dry |
| 2022-12-20 | 266 | 103 | 0 | 0.0 | False | 0.0 | False | 2022 | 12 | 2022-12 | Tuesday | 2 | Dry |
| 2022-12-21 | 268 | 109 | 0 | 0.0 | False | 0.0 | False | 2022 | 12 | 2022-12 | Wednesday | 3 | Dry |
| 2022-12-22 | 290 | 118 | 0 | 5.8 | False | 0.0 | False | 2022 | 12 | 2022-12 | Thursday | 4 | Precipitation ≥1 mm |
| 2022-12-23 | 311 | 131 | 0 | 46.5 | False | 0.0 | True | 2022 | 12 | 2022-12 | Friday | 5 | Snowfall |
| 2022-12-24 | 267 | 86 | 0 | 0.0 | False | 0.0 | False | 2022 | 12 | 2022-12 | Saturday | 6 | Dry |
| 2022-12-25 | 181 | 47 | 0 | 0.0 | False | 0.0 | False | 2022 | 12 | 2022-12 | Sunday | 7 | Dry |
| 2022-12-26 | 189 | 64 | 0 | 0.0 | False | 0.0 | False | 2022 | 12 | 2022-12 | Monday | 1 | Dry |
| 2022-12-27 | 213 | 73 | 0 | 0.0 | False | 0.0 | False | 2022 | 12 | 2022-12 | Tuesday | 2 | Dry |
| 2022-12-28 | 221 | 80 | 0 | 0.0 | False | 0.0 | False | 2022 | 12 | 2022-12 | Wednesday | 3 | Dry |
| 2022-12-29 | 203 | 89 | 0 | 0.0 | False | 0.0 | False | 2022 | 12 | 2022-12 | Thursday | 4 | Dry |
| 2022-12-30 | 299 | 105 | 0 | 0.0 | False | 0.0 | False | 2022 | 12 | 2022-12 | Friday | 5 | Dry |
| 2022-12-31 | 249 | 101 | 0 | 7.1 | False | 0.0 | False | 2022 | 12 | 2022-12 | Saturday | 6 | Precipitation ≥1 mm |
| 2023-01-01 | 275 | 93 | 0 | 0.0 | True | 0.0 | False | 2023 | 1 | 2023-01 | Sunday | 7 | Trace or under 1 mm |
| 2023-01-02 | 206 | 75 | 0 | 0.5 | False | 0.0 | False | 2023 | 1 | 2023-01 | Monday | 1 | Trace or under 1 mm |
| 2023-01-03 | 225 | 88 | 0 | 10.7 | False | 0.0 | False | 2023 | 1 | 2023-01 | Tuesday | 2 | Precipitation ≥1 mm |
| 2023-01-04 | 251 | 96 | 0 | 0.5 | False | 0.0 | False | 2023 | 1 | 2023-01 | Wednesday | 3 | Trace or under 1 mm |
| 2023-01-05 | 235 | 98 | 0 | 0.3 | False | 0.0 | False | 2023 | 1 | 2023-01 | Thursday | 4 | Trace or under 1 mm |
| 2023-01-06 | 234 | 102 | 0 | 6.9 | False | 0.0 | False | 2023 | 1 | 2023-01 | Friday | 5 | Precipitation ≥1 mm |
| 2023-01-07 | 181 | 65 | 0 | 0.0 | False | 0.0 | False | 2023 | 1 | 2023-01 | Saturday | 6 | Dry |
| 2023-01-08 | 188 | 72 | 0 | 0.0 | False | 0.0 | False | 2023 | 1 | 2023-01 | Sunday | 7 | Dry |
| 2023-01-09 | 242 | 87 | 0 | 0.3 | False | 0.0 | False | 2023 | 1 | 2023-01 | Monday | 1 | Trace or under 1 mm |
| 2023-01-10 | 252 | 99 | 0 | 0.0 | False | 0.0 | False | 2023 | 1 | 2023-01 | Tuesday | 2 | Dry |
| 2023-01-11 | 216 | 76 | 0 | 0.0 | False | 0.0 | False | 2023 | 1 | 2023-01 | Wednesday | 3 | Dry |
| 2023-01-12 | 280 | 115 | 0 | 7.6 | False | 0.0 | False | 2023 | 1 | 2023-01 | Thursday | 4 | Precipitation ≥1 mm |
| 2023-01-13 | 298 | 118 | 0 | 2.3 | False | 0.0 | False | 2023 | 1 | 2023-01 | Friday | 5 | Precipitation ≥1 mm |
| 2023-01-14 | 248 | 78 | 0 | 0.0 | True | 0.0 | True | 2023 | 1 | 2023-01 | Saturday | 6 | Snowfall |
| 2023-01-15 | 193 | 71 | 0 | 0.0 | False | 0.0 | False | 2023 | 1 | 2023-01 | Sunday | 7 | Dry |
| 2023-01-16 | 217 | 84 | 0 | 0.0 | False | 0.0 | False | 2023 | 1 | 2023-01 | Monday | 1 | Dry |
| 2023-01-17 | 256 | 89 | 0 | 0.0 | True | 0.0 | False | 2023 | 1 | 2023-01 | Tuesday | 2 | Trace or under 1 mm |
| 2023-01-18 | 258 | 116 | 0 | 1.3 | False | 0.0 | False | 2023 | 1 | 2023-01 | Wednesday | 3 | Precipitation ≥1 mm |
| 2023-01-19 | 298 | 126 | 0 | 22.1 | False | 0.0 | False | 2023 | 1 | 2023-01 | Thursday | 4 | Precipitation ≥1 mm |
| 2023-01-20 | 235 | 95 | 0 | 0.0 | True | 0.0 | False | 2023 | 1 | 2023-01 | Friday | 5 | Trace or under 1 mm |
| 2023-01-21 | 229 | 87 | 0 | 0.0 | True | 0.0 | False | 2023 | 1 | 2023-01 | Saturday | 6 | Trace or under 1 mm |
| 2023-01-22 | 243 | 95 | 0 | 13.0 | False | 0.0 | False | 2023 | 1 | 2023-01 | Sunday | 7 | Precipitation ≥1 mm |
| 2023-01-23 | 254 | 116 | 0 | 10.4 | False | 0.0 | False | 2023 | 1 | 2023-01 | Monday | 1 | Precipitation ≥1 mm |
| 2023-01-24 | 235 | 88 | 0 | 0.0 | False | 0.0 | False | 2023 | 1 | 2023-01 | Tuesday | 2 | Dry |
| 2023-01-25 | 256 | 111 | 0 | 22.9 | False | 0.0 | True | 2023 | 1 | 2023-01 | Wednesday | 3 | Snowfall |
| 2023-01-26 | 256 | 85 | 0 | 11.2 | False | 0.0 | False | 2023 | 1 | 2023-01 | Thursday | 4 | Precipitation ≥1 mm |
| 2023-01-27 | 235 | 82 | 0 | 0.0 | False | 0.0 | False | 2023 | 1 | 2023-01 | Friday | 5 | Dry |
| 2023-01-28 | 260 | 90 | 0 | 0.0 | False | 0.0 | False | 2023 | 1 | 2023-01 | Saturday | 6 | Dry |
| 2023-01-29 | 215 | 73 | 0 | 0.0 | False | 0.0 | False | 2023 | 1 | 2023-01 | Sunday | 7 | Dry |
| 2023-01-30 | 232 | 93 | 0 | 0.0 | False | 0.0 | False | 2023 | 1 | 2023-01 | Monday | 1 | Dry |
| 2023-01-31 | 261 | 100 | 0 | 1.5 | False | 0.0 | True | 2023 | 1 | 2023-01 | Tuesday | 2 | Snowfall |
| 2023-02-01 | 256 | 105 | 0 | 0.5 | False | 10.0 | False | 2023 | 2 | 2023-02 | Wednesday | 3 | Snowfall |
| 2023-02-02 | 263 | 112 | 0 | 0.0 | False | 0.0 | False | 2023 | 2 | 2023-02 | Thursday | 4 | Dry |
| 2023-02-03 | 307 | 108 | 0 | 0.0 | False | 0.0 | False | 2023 | 2 | 2023-02 | Friday | 5 | Dry |
| 2023-02-04 | 222 | 75 | 0 | 0.0 | False | 0.0 | False | 2023 | 2 | 2023-02 | Saturday | 6 | Dry |
| 2023-02-05 | 207 | 75 | 0 | 0.0 | False | 0.0 | False | 2023 | 2 | 2023-02 | Sunday | 7 | Dry |
| 2023-02-06 | 255 | 102 | 0 | 0.0 | False | 0.0 | False | 2023 | 2 | 2023-02 | Monday | 1 | Dry |
| 2023-02-07 | 258 | 96 | 0 | 0.5 | False | 0.0 | False | 2023 | 2 | 2023-02 | Tuesday | 2 | Trace or under 1 mm |
| 2023-02-08 | 237 | 116 | 0 | 0.0 | True | 0.0 | False | 2023 | 2 | 2023-02 | Wednesday | 3 | Trace or under 1 mm |
| 2023-02-09 | 238 | 87 | 0 | 0.0 | False | 0.0 | False | 2023 | 2 | 2023-02 | Thursday | 4 | Dry |
| 2023-02-10 | 297 | 129 | 0 | 0.0 | False | 0.0 | False | 2023 | 2 | 2023-02 | Friday | 5 | Dry |
| 2023-02-11 | 261 | 94 | 0 | 0.0 | False | 0.0 | False | 2023 | 2 | 2023-02 | Saturday | 6 | Dry |
| 2023-02-12 | 209 | 75 | 0 | 0.3 | False | 0.0 | False | 2023 | 2 | 2023-02 | Sunday | 7 | Trace or under 1 mm |
| 2023-02-13 | 264 | 120 | 0 | 0.0 | False | 0.0 | False | 2023 | 2 | 2023-02 | Monday | 1 | Dry |
| 2023-02-14 | 259 | 96 | 0 | 0.0 | False | 0.0 | False | 2023 | 2 | 2023-02 | Tuesday | 2 | Dry |
| 2023-02-15 | 264 | 106 | 0 | 0.0 | False | 0.0 | False | 2023 | 2 | 2023-02 | Wednesday | 3 | Dry |
| 2023-02-16 | 262 | 101 | 0 | 1.8 | False | 0.0 | False | 2023 | 2 | 2023-02 | Thursday | 4 | Precipitation ≥1 mm |
| 2023-02-17 | 276 | 111 | 0 | 4.6 | False | 0.0 | True | 2023 | 2 | 2023-02 | Friday | 5 | Snowfall |
| 2023-02-18 | 252 | 80 | 0 | 0.0 | False | 0.0 | False | 2023 | 2 | 2023-02 | Saturday | 6 | Dry |
| 2023-02-19 | 241 | 95 | 0 | 0.0 | False | 0.0 | False | 2023 | 2 | 2023-02 | Sunday | 7 | Dry |
| 2023-02-20 | 186 | 65 | 0 | 0.0 | False | 0.0 | False | 2023 | 2 | 2023-02 | Monday | 1 | Dry |
| 2023-02-21 | 226 | 100 | 0 | 6.9 | False | 0.0 | False | 2023 | 2 | 2023-02 | Tuesday | 2 | Precipitation ≥1 mm |
| 2023-02-22 | 214 | 71 | 0 | 3.6 | False | 0.0 | True | 2023 | 2 | 2023-02 | Wednesday | 3 | Snowfall |
| 2023-02-23 | 216 | 90 | 0 | 0.5 | False | 0.0 | False | 2023 | 2 | 2023-02 | Thursday | 4 | Trace or under 1 mm |
| 2023-02-24 | 269 | 98 | 0 | 0.0 | False | 0.0 | False | 2023 | 2 | 2023-02 | Friday | 5 | Dry |
| 2023-02-25 | 239 | 81 | 0 | 0.0 | True | 0.0 | True | 2023 | 2 | 2023-02 | Saturday | 6 | Snowfall |
| 2023-02-26 | 232 | 86 | 0 | 0.0 | False | 0.0 | False | 2023 | 2 | 2023-02 | Sunday | 7 | Dry |
| 2023-02-27 | 246 | 91 | 0 | 5.3 | False | 23.0 | False | 2023 | 2 | 2023-02 | Monday | 1 | Snowfall |
| 2023-02-28 | 228 | 77 | 0 | 8.6 | False | 23.0 | False | 2023 | 2 | 2023-02 | Tuesday | 2 | Snowfall |
| 2023-03-01 | 311 | 127 | 0 | 0.0 | False | 0.0 | False | 2023 | 3 | 2023-03 | Wednesday | 3 | Dry |
| 2023-03-02 | 247 | 91 | 0 | 0.0 | True | 0.0 | False | 2023 | 3 | 2023-03 | Thursday | 4 | Trace or under 1 mm |
| 2023-03-03 | 282 | 103 | 0 | 3.8 | False | 0.0 | False | 2023 | 3 | 2023-03 | Friday | 5 | Precipitation ≥1 mm |
| 2023-03-04 | 270 | 96 | 0 | 25.1 | False | 0.0 | False | 2023 | 3 | 2023-03 | Saturday | 6 | Precipitation ≥1 mm |
| 2023-03-05 | 264 | 90 | 0 | 0.0 | False | 0.0 | False | 2023 | 3 | 2023-03 | Sunday | 7 | Dry |
| 2023-03-06 | 257 | 107 | 0 | 0.0 | False | 0.0 | False | 2023 | 3 | 2023-03 | Monday | 1 | Dry |
| 2023-03-07 | 273 | 108 | 0 | 1.5 | False | 3.0 | False | 2023 | 3 | 2023-03 | Tuesday | 2 | Snowfall |
| 2023-03-08 | 236 | 95 | 0 | 0.0 | False | 0.0 | False | 2023 | 3 | 2023-03 | Wednesday | 3 | Dry |
| 2023-03-09 | 297 | 110 | 0 | 0.0 | False | 0.0 | False | 2023 | 3 | 2023-03 | Thursday | 4 | Dry |
| 2023-03-10 | 292 | 125 | 0 | 9.1 | False | 0.0 | False | 2023 | 3 | 2023-03 | Friday | 5 | Precipitation ≥1 mm |
| 2023-03-11 | 245 | 102 | 0 | 10.2 | False | 0.0 | True | 2023 | 3 | 2023-03 | Saturday | 6 | Snowfall |
| 2023-03-12 | 213 | 89 | 0 | 0.0 | False | 0.0 | False | 2023 | 3 | 2023-03 | Sunday | 7 | Dry |
| 2023-03-13 | 317 | 138 | 0 | 17.0 | False | 0.0 | False | 2023 | 3 | 2023-03 | Monday | 1 | Precipitation ≥1 mm |
| 2023-03-14 | 268 | 103 | 0 | 3.3 | False | 0.0 | True | 2023 | 3 | 2023-03 | Tuesday | 2 | Snowfall |
| 2023-03-15 | 284 | 134 | 0 | 0.0 | False | 0.0 | False | 2023 | 3 | 2023-03 | Wednesday | 3 | Dry |
| 2023-03-16 | 252 | 108 | 0 | 0.0 | False | 0.0 | False | 2023 | 3 | 2023-03 | Thursday | 4 | Dry |
| 2023-03-17 | 282 | 119 | 0 | 0.0 | True | 0.0 | False | 2023 | 3 | 2023-03 | Friday | 5 | Trace or under 1 mm |
| 2023-03-18 | 233 | 77 | 0 | 0.5 | False | 0.0 | False | 2023 | 3 | 2023-03 | Saturday | 6 | Trace or under 1 mm |
| 2023-03-19 | 248 | 84 | 0 | 0.0 | False | 0.0 | False | 2023 | 3 | 2023-03 | Sunday | 7 | Dry |
| 2023-03-20 | 287 | 114 | 0 | 0.0 | False | 0.0 | False | 2023 | 3 | 2023-03 | Monday | 1 | Dry |
| 2023-03-21 | 248 | 105 | 0 | 0.0 | False | 0.0 | False | 2023 | 3 | 2023-03 | Tuesday | 2 | Dry |
| 2023-03-22 | 221 | 85 | 0 | 0.0 | False | 0.0 | False | 2023 | 3 | 2023-03 | Wednesday | 3 | Dry |
| 2023-03-23 | 261 | 111 | 0 | 2.3 | False | 0.0 | False | 2023 | 3 | 2023-03 | Thursday | 4 | Precipitation ≥1 mm |
| 2023-03-24 | 247 | 106 | 0 | 0.0 | False | 0.0 | False | 2023 | 3 | 2023-03 | Friday | 5 | Dry |
| 2023-03-25 | 226 | 75 | 0 | 3.8 | False | 0.0 | False | 2023 | 3 | 2023-03 | Saturday | 6 | Precipitation ≥1 mm |
| 2023-03-26 | 284 | 105 | 0 | 0.0 | False | 0.0 | False | 2023 | 3 | 2023-03 | Sunday | 7 | Dry |
| 2023-03-27 | 265 | 105 | 0 | 7.4 | False | 0.0 | False | 2023 | 3 | 2023-03 | Monday | 1 | Precipitation ≥1 mm |
| 2023-03-28 | 246 | 98 | 0 | 0.0 | True | 0.0 | False | 2023 | 3 | 2023-03 | Tuesday | 2 | Trace or under 1 mm |
| 2023-03-29 | 275 | 100 | 0 | 0.0 | True | 0.0 | False | 2023 | 3 | 2023-03 | Wednesday | 3 | Trace or under 1 mm |
| 2023-03-30 | 293 | 103 | 0 | 0.3 | False | 0.0 | False | 2023 | 3 | 2023-03 | Thursday | 4 | Trace or under 1 mm |
| 2023-03-31 | 256 | 99 | 0 | 0.0 | False | 0.0 | False | 2023 | 3 | 2023-03 | Friday | 5 | Dry |
| 2023-04-01 | 278 | 119 | 0 | 9.7 | False | 0.0 | False | 2023 | 4 | 2023-04 | Saturday | 6 | Precipitation ≥1 mm |
| 2023-04-02 | 246 | 100 | 0 | 0.0 | False | 0.0 | False | 2023 | 4 | 2023-04 | Sunday | 7 | Dry |
| 2023-04-03 | 260 | 113 | 0 | 0.0 | False | 0.0 | False | 2023 | 4 | 2023-04 | Monday | 1 | Dry |
| 2023-04-04 | 305 | 139 | 0 | 0.0 | False | 0.0 | False | 2023 | 4 | 2023-04 | Tuesday | 2 | Dry |
| 2023-04-05 | 276 | 120 | 0 | 0.0 | False | 0.0 | False | 2023 | 4 | 2023-04 | Wednesday | 3 | Dry |
| 2023-04-06 | 226 | 91 | 0 | 0.0 | True | 0.0 | False | 2023 | 4 | 2023-04 | Thursday | 4 | Trace or under 1 mm |
| 2023-04-07 | 210 | 82 | 0 | 0.0 | False | 0.0 | False | 2023 | 4 | 2023-04 | Friday | 5 | Dry |
| 2023-04-08 | 224 | 89 | 0 | 0.0 | False | 0.0 | False | 2023 | 4 | 2023-04 | Saturday | 6 | Dry |
| 2023-04-09 | 210 | 77 | 0 | 0.0 | False | 0.0 | False | 2023 | 4 | 2023-04 | Sunday | 7 | Dry |
| 2023-04-10 | 218 | 81 | 0 | 0.0 | False | 0.0 | False | 2023 | 4 | 2023-04 | Monday | 1 | Dry |
| 2023-04-11 | 209 | 91 | 0 | 0.0 | False | 0.0 | False | 2023 | 4 | 2023-04 | Tuesday | 2 | Dry |
| 2023-04-12 | 234 | 103 | 0 | 0.0 | False | 0.0 | False | 2023 | 4 | 2023-04 | Wednesday | 3 | Dry |
| 2023-04-13 | 237 | 102 | 0 | 0.0 | False | 0.0 | False | 2023 | 4 | 2023-04 | Thursday | 4 | Dry |
| 2023-04-14 | 287 | 130 | 0 | 0.0 | False | 0.0 | False | 2023 | 4 | 2023-04 | Friday | 5 | Dry |
| 2023-04-15 | 242 | 93 | 0 | 0.5 | False | 0.0 | False | 2023 | 4 | 2023-04 | Saturday | 6 | Trace or under 1 mm |
| 2023-04-16 | 222 | 84 | 0 | 0.0 | False | 0.0 | False | 2023 | 4 | 2023-04 | Sunday | 7 | Dry |
| 2023-04-17 | 254 | 110 | 0 | 0.0 | True | 0.0 | False | 2023 | 4 | 2023-04 | Monday | 1 | Trace or under 1 mm |
| 2023-04-18 | 238 | 81 | 0 | 0.0 | False | 0.0 | False | 2023 | 4 | 2023-04 | Tuesday | 2 | Dry |
| 2023-04-19 | 273 | 104 | 0 | 0.0 | False | 0.0 | False | 2023 | 4 | 2023-04 | Wednesday | 3 | Dry |
| 2023-04-20 | 287 | 123 | 0 | 0.0 | True | 0.0 | False | 2023 | 4 | 2023-04 | Thursday | 4 | Trace or under 1 mm |
| 2023-04-21 | 312 | 130 | 0 | 0.0 | False | 0.0 | False | 2023 | 4 | 2023-04 | Friday | 5 | Dry |
| 2023-04-22 | 258 | 98 | 0 | 17.3 | False | 0.0 | False | 2023 | 4 | 2023-04 | Saturday | 6 | Precipitation ≥1 mm |
| 2023-04-23 | 269 | 92 | 0 | 38.4 | False | 0.0 | False | 2023 | 4 | 2023-04 | Sunday | 7 | Precipitation ≥1 mm |
| 2023-04-24 | 302 | 118 | 0 | 0.0 | False | 0.0 | False | 2023 | 4 | 2023-04 | Monday | 1 | Dry |
| 2023-04-25 | 257 | 95 | 0 | 0.0 | False | 0.0 | False | 2023 | 4 | 2023-04 | Tuesday | 2 | Dry |
| 2023-04-26 | 285 | 125 | 0 | 0.0 | False | 0.0 | False | 2023 | 4 | 2023-04 | Wednesday | 3 | Dry |
| 2023-04-27 | 237 | 101 | 0 | 0.0 | False | 0.0 | False | 2023 | 4 | 2023-04 | Thursday | 4 | Dry |
| 2023-04-28 | 305 | 131 | 0 | 8.4 | False | 0.0 | False | 2023 | 4 | 2023-04 | Friday | 5 | Precipitation ≥1 mm |
| 2023-04-29 | 327 | 128 | 0 | 62.5 | False | 0.0 | False | 2023 | 4 | 2023-04 | Saturday | 6 | Precipitation ≥1 mm |
| 2023-04-30 | 284 | 92 | 0 | 58.9 | False | 0.0 | False | 2023 | 4 | 2023-04 | Sunday | 7 | Precipitation ≥1 mm |
| 2023-05-01 | 261 | 105 | 0 | 2.3 | False | 0.0 | False | 2023 | 5 | 2023-05 | Monday | 1 | Precipitation ≥1 mm |
| 2023-05-02 | 244 | 106 | 0 | 6.4 | False | 0.0 | False | 2023 | 5 | 2023-05 | Tuesday | 2 | Precipitation ≥1 mm |
| 2023-05-03 | 262 | 105 | 0 | 0.0 | True | 0.0 | False | 2023 | 5 | 2023-05 | Wednesday | 3 | Trace or under 1 mm |
| 2023-05-04 | 287 | 107 | 0 | 1.3 | False | 0.0 | False | 2023 | 5 | 2023-05 | Thursday | 4 | Precipitation ≥1 mm |
| 2023-05-05 | 301 | 122 | 0 | 0.0 | False | 0.0 | False | 2023 | 5 | 2023-05 | Friday | 5 | Dry |
| 2023-05-06 | 346 | 135 | 0 | 0.0 | False | 0.0 | False | 2023 | 5 | 2023-05 | Saturday | 6 | Dry |
| 2023-05-07 | 292 | 119 | 0 | 0.5 | False | 0.0 | False | 2023 | 5 | 2023-05 | Sunday | 7 | Trace or under 1 mm |
| 2023-05-08 | 300 | 122 | 0 | 0.0 | True | 0.0 | False | 2023 | 5 | 2023-05 | Monday | 1 | Trace or under 1 mm |
| 2023-05-09 | 298 | 121 | 0 | 0.0 | False | 0.0 | False | 2023 | 5 | 2023-05 | Tuesday | 2 | Dry |
| 2023-05-10 | 267 | 115 | 0 | 0.0 | False | 0.0 | False | 2023 | 5 | 2023-05 | Wednesday | 3 | Dry |
| 2023-05-11 | 289 | 119 | 0 | 0.0 | False | 0.0 | False | 2023 | 5 | 2023-05 | Thursday | 4 | Dry |
| 2023-05-12 | 370 | 152 | 0 | 0.0 | False | 0.0 | False | 2023 | 5 | 2023-05 | Friday | 5 | Dry |
| 2023-05-13 | 299 | 122 | 0 | 0.0 | False | 0.0 | False | 2023 | 5 | 2023-05 | Saturday | 6 | Dry |
| 2023-05-14 | 290 | 113 | 0 | 0.0 | False | 0.0 | False | 2023 | 5 | 2023-05 | Sunday | 7 | Dry |
| 2023-05-15 | 265 | 119 | 0 | 0.0 | False | 0.0 | False | 2023 | 5 | 2023-05 | Monday | 1 | Dry |
| 2023-05-16 | 286 | 134 | 0 | 0.0 | False | 0.0 | False | 2023 | 5 | 2023-05 | Tuesday | 2 | Dry |
| 2023-05-17 | 330 | 146 | 0 | 0.0 | False | 0.0 | False | 2023 | 5 | 2023-05 | Wednesday | 3 | Dry |
| 2023-05-18 | 320 | 150 | 0 | 0.0 | False | 0.0 | False | 2023 | 5 | 2023-05 | Thursday | 4 | Dry |
| 2023-05-19 | 313 | 133 | 0 | 0.0 | False | 0.0 | False | 2023 | 5 | 2023-05 | Friday | 5 | Dry |
| 2023-05-20 | 300 | 114 | 0 | 19.6 | False | 0.0 | False | 2023 | 5 | 2023-05 | Saturday | 6 | Precipitation ≥1 mm |
| 2023-05-21 | 284 | 115 | 0 | 0.5 | False | 0.0 | False | 2023 | 5 | 2023-05 | Sunday | 7 | Trace or under 1 mm |
| 2023-05-22 | 286 | 105 | 0 | 0.0 | False | 0.0 | False | 2023 | 5 | 2023-05 | Monday | 1 | Dry |
| 2023-05-23 | 270 | 113 | 0 | 0.0 | False | 0.0 | False | 2023 | 5 | 2023-05 | Tuesday | 2 | Dry |
| 2023-05-24 | 274 | 133 | 0 | 2.0 | False | 0.0 | False | 2023 | 5 | 2023-05 | Wednesday | 3 | Precipitation ≥1 mm |
| 2023-05-25 | 296 | 115 | 0 | 0.0 | False | 0.0 | False | 2023 | 5 | 2023-05 | Thursday | 4 | Dry |
| 2023-05-26 | 296 | 116 | 0 | 0.0 | False | 0.0 | False | 2023 | 5 | 2023-05 | Friday | 5 | Dry |
| 2023-05-27 | 300 | 117 | 0 | 0.0 | False | 0.0 | False | 2023 | 5 | 2023-05 | Saturday | 6 | Dry |
| 2023-05-28 | 267 | 117 | 0 | 0.0 | False | 0.0 | False | 2023 | 5 | 2023-05 | Sunday | 7 | Dry |
| 2023-05-29 | 250 | 104 | 0 | 0.0 | False | 0.0 | False | 2023 | 5 | 2023-05 | Monday | 1 | Dry |
| 2023-05-30 | 286 | 110 | 0 | 0.0 | False | 0.0 | False | 2023 | 5 | 2023-05 | Tuesday | 2 | Dry |
| 2023-05-31 | 266 | 115 | 0 | 0.0 | False | 0.0 | False | 2023 | 5 | 2023-05 | Wednesday | 3 | Dry |
| 2023-06-01 | 335 | 151 | 0 | 0.0 | False | 0.0 | False | 2023 | 6 | 2023-06 | Thursday | 4 | Dry |
| 2023-06-02 | 312 | 129 | 0 | 6.1 | False | 0.0 | False | 2023 | 6 | 2023-06 | Friday | 5 | Precipitation ≥1 mm |
| 2023-06-03 | 216 | 81 | 0 | 0.0 | False | 0.0 | False | 2023 | 6 | 2023-06 | Saturday | 6 | Dry |
| 2023-06-04 | 256 | 101 | 0 | 0.0 | False | 0.0 | False | 2023 | 6 | 2023-06 | Sunday | 7 | Dry |
| 2023-06-05 | 253 | 95 | 0 | 0.0 | False | 0.0 | False | 2023 | 6 | 2023-06 | Monday | 1 | Dry |
| 2023-06-06 | 268 | 123 | 0 | 0.0 | True | 0.0 | False | 2023 | 6 | 2023-06 | Tuesday | 2 | Trace or under 1 mm |
| 2023-06-07 | 259 | 104 | 0 | 0.0 | False | 0.0 | False | 2023 | 6 | 2023-06 | Wednesday | 3 | Dry |
| 2023-06-08 | 233 | 98 | 0 | 0.0 | False | 0.0 | False | 2023 | 6 | 2023-06 | Thursday | 4 | Dry |
| 2023-06-09 | 287 | 117 | 0 | 0.0 | True | 0.0 | False | 2023 | 6 | 2023-06 | Friday | 5 | Trace or under 1 mm |
| 2023-06-10 | 291 | 118 | 0 | 0.0 | True | 0.0 | False | 2023 | 6 | 2023-06 | Saturday | 6 | Trace or under 1 mm |
| 2023-06-11 | 251 | 98 | 0 | 0.3 | False | 0.0 | False | 2023 | 6 | 2023-06 | Sunday | 7 | Trace or under 1 mm |
| 2023-06-12 | 289 | 114 | 0 | 7.6 | False | 0.0 | False | 2023 | 6 | 2023-06 | Monday | 1 | Precipitation ≥1 mm |
| 2023-06-13 | 274 | 118 | 0 | 0.0 | False | 0.0 | False | 2023 | 6 | 2023-06 | Tuesday | 2 | Dry |
| 2023-06-14 | 289 | 136 | 0 | 3.6 | False | 0.0 | False | 2023 | 6 | 2023-06 | Wednesday | 3 | Precipitation ≥1 mm |
| 2023-06-15 | 284 | 142 | 0 | 0.0 | False | 0.0 | False | 2023 | 6 | 2023-06 | Thursday | 4 | Dry |
| 2023-06-16 | 310 | 135 | 0 | 5.8 | False | 0.0 | False | 2023 | 6 | 2023-06 | Friday | 5 | Precipitation ≥1 mm |
| 2023-06-17 | 270 | 111 | 0 | 0.0 | True | 0.0 | False | 2023 | 6 | 2023-06 | Saturday | 6 | Trace or under 1 mm |
| 2023-06-18 | 315 | 120 | 0 | 0.0 | False | 0.0 | False | 2023 | 6 | 2023-06 | Sunday | 7 | Dry |
| 2023-06-19 | 261 | 106 | 0 | 0.0 | False | 0.0 | False | 2023 | 6 | 2023-06 | Monday | 1 | Dry |
| 2023-06-20 | 280 | 136 | 0 | 0.0 | False | 0.0 | False | 2023 | 6 | 2023-06 | Tuesday | 2 | Dry |
| 2023-06-21 | 268 | 108 | 0 | 0.0 | False | 0.0 | False | 2023 | 6 | 2023-06 | Wednesday | 3 | Dry |
| 2023-06-22 | 231 | 92 | 0 | 0.0 | True | 0.0 | False | 2023 | 6 | 2023-06 | Thursday | 4 | Trace or under 1 mm |
| 2023-06-23 | 255 | 91 | 0 | 1.0 | False | 0.0 | False | 2023 | 6 | 2023-06 | Friday | 5 | Precipitation ≥1 mm |
| 2023-06-24 | 285 | 121 | 0 | 1.8 | False | 0.0 | False | 2023 | 6 | 2023-06 | Saturday | 6 | Precipitation ≥1 mm |
| 2023-06-25 | 288 | 114 | 0 | 0.0 | True | 0.0 | False | 2023 | 6 | 2023-06 | Sunday | 7 | Trace or under 1 mm |
| 2023-06-26 | 289 | 102 | 0 | 13.0 | False | 0.0 | False | 2023 | 6 | 2023-06 | Monday | 1 | Precipitation ≥1 mm |
| 2023-06-27 | 272 | 110 | 0 | 2.0 | False | 0.0 | False | 2023 | 6 | 2023-06 | Tuesday | 2 | Precipitation ≥1 mm |
| 2023-06-28 | 241 | 111 | 0 | 0.0 | True | 0.0 | False | 2023 | 6 | 2023-06 | Wednesday | 3 | Trace or under 1 mm |
| 2023-06-29 | 263 | 107 | 0 | 0.0 | False | 0.0 | False | 2023 | 6 | 2023-06 | Thursday | 4 | Dry |
| 2023-06-30 | 266 | 114 | 0 | 0.0 | False | 0.0 | False | 2023 | 6 | 2023-06 | Friday | 5 | Dry |
| 2023-07-01 | 230 | 104 | 0 | 0.0 | False | 0.0 | False | 2023 | 7 | 2023-07 | Saturday | 6 | Dry |
| 2023-07-02 | 245 | 96 | 0 | 14.7 | False | 0.0 | False | 2023 | 7 | 2023-07 | Sunday | 7 | Precipitation ≥1 mm |
| 2023-07-03 | 274 | 122 | 0 | 11.4 | False | 0.0 | False | 2023 | 7 | 2023-07 | Monday | 1 | Precipitation ≥1 mm |
| 2023-07-04 | 229 | 98 | 0 | 16.0 | False | 0.0 | False | 2023 | 7 | 2023-07 | Tuesday | 2 | Precipitation ≥1 mm |
| 2023-07-05 | 278 | 135 | 0 | 0.0 | False | 0.0 | False | 2023 | 7 | 2023-07 | Wednesday | 3 | Dry |
| 2023-07-06 | 263 | 114 | 0 | 0.0 | False | 0.0 | False | 2023 | 7 | 2023-07 | Thursday | 4 | Dry |
| 2023-07-07 | 269 | 119 | 0 | 0.0 | False | 0.0 | False | 2023 | 7 | 2023-07 | Friday | 5 | Dry |
| 2023-07-08 | 245 | 108 | 0 | 0.0 | False | 0.0 | False | 2023 | 7 | 2023-07 | Saturday | 6 | Dry |
| 2023-07-09 | 242 | 108 | 0 | 24.9 | False | 0.0 | False | 2023 | 7 | 2023-07 | Sunday | 7 | Precipitation ≥1 mm |
| 2023-07-10 | 264 | 124 | 0 | 0.0 | True | 0.0 | False | 2023 | 7 | 2023-07 | Monday | 1 | Trace or under 1 mm |
| 2023-07-11 | 276 | 131 | 0 | 0.0 | False | 0.0 | False | 2023 | 7 | 2023-07 | Tuesday | 2 | Dry |
| 2023-07-12 | 281 | 118 | 0 | 0.0 | False | 0.0 | False | 2023 | 7 | 2023-07 | Wednesday | 3 | Dry |
| 2023-07-13 | 283 | 133 | 0 | 0.0 | False | 0.0 | False | 2023 | 7 | 2023-07 | Thursday | 4 | Dry |
| 2023-07-14 | 272 | 133 | 0 | 12.2 | False | 0.0 | False | 2023 | 7 | 2023-07 | Friday | 5 | Precipitation ≥1 mm |
| 2023-07-15 | 251 | 104 | 0 | 1.0 | False | 0.0 | False | 2023 | 7 | 2023-07 | Saturday | 6 | Precipitation ≥1 mm |
| 2023-07-16 | 284 | 111 | 0 | 33.5 | False | 0.0 | False | 2023 | 7 | 2023-07 | Sunday | 7 | Precipitation ≥1 mm |
| 2023-07-17 | 311 | 136 | 0 | 0.0 | False | 0.0 | False | 2023 | 7 | 2023-07 | Monday | 1 | Dry |
| 2023-07-18 | 246 | 107 | 0 | 5.6 | False | 0.0 | False | 2023 | 7 | 2023-07 | Tuesday | 2 | Precipitation ≥1 mm |
| 2023-07-19 | 228 | 112 | 0 | 0.0 | True | 0.0 | False | 2023 | 7 | 2023-07 | Wednesday | 3 | Trace or under 1 mm |
| 2023-07-20 | 283 | 120 | 0 | 0.0 | False | 0.0 | False | 2023 | 7 | 2023-07 | Thursday | 4 | Dry |
| 2023-07-21 | 323 | 160 | 0 | 3.8 | False | 0.0 | False | 2023 | 7 | 2023-07 | Friday | 5 | Precipitation ≥1 mm |
| 2023-07-22 | 282 | 123 | 0 | 0.0 | False | 0.0 | False | 2023 | 7 | 2023-07 | Saturday | 6 | Dry |
| 2023-07-23 | 249 | 105 | 0 | 0.0 | False | 0.0 | False | 2023 | 7 | 2023-07 | Sunday | 7 | Dry |
| 2023-07-24 | 249 | 124 | 0 | 0.0 | False | 0.0 | False | 2023 | 7 | 2023-07 | Monday | 1 | Dry |
| 2023-07-25 | 301 | 125 | 0 | 7.1 | False | 0.0 | False | 2023 | 7 | 2023-07 | Tuesday | 2 | Precipitation ≥1 mm |
| 2023-07-26 | 269 | 116 | 0 | 0.0 | False | 0.0 | False | 2023 | 7 | 2023-07 | Wednesday | 3 | Dry |
| 2023-07-27 | 242 | 105 | 0 | 3.8 | False | 0.0 | False | 2023 | 7 | 2023-07 | Thursday | 4 | Precipitation ≥1 mm |
| 2023-07-28 | 287 | 119 | 0 | 0.0 | True | 0.0 | False | 2023 | 7 | 2023-07 | Friday | 5 | Trace or under 1 mm |
| 2023-07-29 | 270 | 110 | 0 | 1.5 | False | 0.0 | False | 2023 | 7 | 2023-07 | Saturday | 6 | Precipitation ≥1 mm |
| 2023-07-30 | 256 | 117 | 0 | 0.0 | False | 0.0 | False | 2023 | 7 | 2023-07 | Sunday | 7 | Dry |
| 2023-07-31 | 261 | 116 | 0 | 0.0 | False | 0.0 | False | 2023 | 7 | 2023-07 | Monday | 1 | Dry |
| 2023-08-01 | 280 | 124 | 0 | 0.0 | True | 0.0 | False | 2023 | 8 | 2023-08 | Tuesday | 2 | Trace or under 1 mm |
| 2023-08-02 | 255 | 107 | 0 | 0.0 | False | 0.0 | False | 2023 | 8 | 2023-08 | Wednesday | 3 | Dry |
| 2023-08-03 | 261 | 110 | 0 | 0.0 | True | 0.0 | False | 2023 | 8 | 2023-08 | Thursday | 4 | Trace or under 1 mm |
| 2023-08-04 | 272 | 123 | 0 | 0.0 | True | 0.0 | False | 2023 | 8 | 2023-08 | Friday | 5 | Trace or under 1 mm |
| 2023-08-05 | 261 | 112 | 0 | 0.0 | False | 0.0 | False | 2023 | 8 | 2023-08 | Saturday | 6 | Dry |
| 2023-08-06 | 268 | 99 | 0 | 0.0 | False | 0.0 | False | 2023 | 8 | 2023-08 | Sunday | 7 | Dry |
| 2023-08-07 | 245 | 107 | 0 | 28.4 | False | 0.0 | False | 2023 | 8 | 2023-08 | Monday | 1 | Precipitation ≥1 mm |
| 2023-08-08 | 240 | 110 | 0 | 0.3 | False | 0.0 | False | 2023 | 8 | 2023-08 | Tuesday | 2 | Trace or under 1 mm |
| 2023-08-09 | 261 | 110 | 0 | 0.0 | False | 0.0 | False | 2023 | 8 | 2023-08 | Wednesday | 3 | Dry |
| 2023-08-10 | 291 | 135 | 0 | 12.2 | False | 0.0 | False | 2023 | 8 | 2023-08 | Thursday | 4 | Precipitation ≥1 mm |
| 2023-08-11 | 275 | 122 | 0 | 0.0 | False | 0.0 | False | 2023 | 8 | 2023-08 | Friday | 5 | Dry |
| 2023-08-12 | 301 | 129 | 0 | 0.0 | True | 0.0 | False | 2023 | 8 | 2023-08 | Saturday | 6 | Trace or under 1 mm |
| 2023-08-13 | 273 | 106 | 0 | 17.5 | False | 0.0 | False | 2023 | 8 | 2023-08 | Sunday | 7 | Precipitation ≥1 mm |
| 2023-08-14 | 270 | 126 | 0 | 0.5 | False | 0.0 | False | 2023 | 8 | 2023-08 | Monday | 1 | Trace or under 1 mm |
| 2023-08-15 | 254 | 120 | 0 | 19.6 | False | 0.0 | False | 2023 | 8 | 2023-08 | Tuesday | 2 | Precipitation ≥1 mm |
| 2023-08-16 | 261 | 103 | 0 | 33.8 | False | 0.0 | False | 2023 | 8 | 2023-08 | Wednesday | 3 | Precipitation ≥1 mm |
| 2023-08-17 | 202 | 98 | 0 | 0.0 | True | 0.0 | False | 2023 | 8 | 2023-08 | Thursday | 4 | Trace or under 1 mm |
| 2023-08-18 | 296 | 144 | 0 | 19.6 | False | 0.0 | False | 2023 | 8 | 2023-08 | Friday | 5 | Precipitation ≥1 mm |
| 2023-08-19 | 273 | 132 | 0 | 0.0 | False | 0.0 | False | 2023 | 8 | 2023-08 | Saturday | 6 | Dry |
| 2023-08-20 | 261 | 111 | 0 | 0.0 | False | 0.0 | False | 2023 | 8 | 2023-08 | Sunday | 7 | Dry |
| 2023-08-21 | 254 | 106 | 0 | 0.0 | False | 0.0 | False | 2023 | 8 | 2023-08 | Monday | 1 | Dry |
| 2023-08-22 | 231 | 103 | 0 | 0.0 | False | 0.0 | False | 2023 | 8 | 2023-08 | Tuesday | 2 | Dry |
| 2023-08-23 | 223 | 102 | 0 | 0.0 | False | 0.0 | False | 2023 | 8 | 2023-08 | Wednesday | 3 | Dry |
| 2023-08-24 | 236 | 98 | 0 | 3.6 | False | 0.0 | False | 2023 | 8 | 2023-08 | Thursday | 4 | Precipitation ≥1 mm |
| 2023-08-25 | 244 | 101 | 0 | 11.2 | False | 0.0 | False | 2023 | 8 | 2023-08 | Friday | 5 | Precipitation ≥1 mm |
| 2023-08-26 | 253 | 122 | 0 | 13.2 | False | 0.0 | False | 2023 | 8 | 2023-08 | Saturday | 6 | Precipitation ≥1 mm |
| 2023-08-27 | 249 | 102 | 0 | 0.0 | False | 0.0 | False | 2023 | 8 | 2023-08 | Sunday | 7 | Dry |
| 2023-08-28 | 233 | 102 | 0 | 0.0 | False | 0.0 | False | 2023 | 8 | 2023-08 | Monday | 1 | Dry |
| 2023-08-29 | 223 | 104 | 0 | 0.0 | True | 0.0 | False | 2023 | 8 | 2023-08 | Tuesday | 2 | Trace or under 1 mm |
| 2023-08-30 | 258 | 115 | 0 | 6.9 | False | 0.0 | False | 2023 | 8 | 2023-08 | Wednesday | 3 | Precipitation ≥1 mm |
| 2023-08-31 | 311 | 135 | 0 | 0.0 | False | 0.0 | False | 2023 | 8 | 2023-08 | Thursday | 4 | Dry |
| 2023-09-01 | 289 | 135 | 0 | 0.0 | False | 0.0 | False | 2023 | 9 | 2023-09 | Friday | 5 | Dry |
| 2023-09-02 | 283 | 133 | 0 | 0.0 | False | 0.0 | False | 2023 | 9 | 2023-09 | Saturday | 6 | Dry |
| 2023-09-03 | 259 | 113 | 0 | 0.0 | False | 0.0 | False | 2023 | 9 | 2023-09 | Sunday | 7 | Dry |
| 2023-09-04 | 265 | 115 | 0 | 0.0 | True | 0.0 | False | 2023 | 9 | 2023-09 | Monday | 1 | Trace or under 1 mm |
| 2023-09-05 | 285 | 126 | 0 | 0.0 | False | 0.0 | False | 2023 | 9 | 2023-09 | Tuesday | 2 | Dry |
| 2023-09-06 | 292 | 128 | 0 | 0.0 | False | 0.0 | False | 2023 | 9 | 2023-09 | Wednesday | 3 | Dry |
| 2023-09-07 | 306 | 137 | 0 | 0.0 | True | 0.0 | False | 2023 | 9 | 2023-09 | Thursday | 4 | Trace or under 1 mm |
| 2023-09-08 | 260 | 97 | 0 | 2.5 | False | 0.0 | False | 2023 | 9 | 2023-09 | Friday | 5 | Precipitation ≥1 mm |
| 2023-09-09 | 269 | 112 | 0 | 0.5 | False | 0.0 | False | 2023 | 9 | 2023-09 | Saturday | 6 | Trace or under 1 mm |
| 2023-09-10 | 242 | 101 | 0 | 45.7 | False | 0.0 | False | 2023 | 9 | 2023-09 | Sunday | 7 | Precipitation ≥1 mm |
| 2023-09-11 | 294 | 121 | 0 | 42.2 | False | 0.0 | False | 2023 | 9 | 2023-09 | Monday | 1 | Precipitation ≥1 mm |
| 2023-09-12 | 280 | 130 | 0 | 0.0 | False | 0.0 | False | 2023 | 9 | 2023-09 | Tuesday | 2 | Dry |
| 2023-09-13 | 260 | 113 | 0 | 5.6 | False | 0.0 | False | 2023 | 9 | 2023-09 | Wednesday | 3 | Precipitation ≥1 mm |
| 2023-09-14 | 305 | 123 | 0 | 0.0 | False | 0.0 | False | 2023 | 9 | 2023-09 | Thursday | 4 | Dry |
| 2023-09-15 | 273 | 125 | 0 | 0.0 | False | 0.0 | False | 2023 | 9 | 2023-09 | Friday | 5 | Dry |
| 2023-09-16 | 289 | 115 | 0 | 0.0 | False | 0.0 | False | 2023 | 9 | 2023-09 | Saturday | 6 | Dry |
| 2023-09-17 | 213 | 88 | 0 | 5.3 | False | 0.0 | False | 2023 | 9 | 2023-09 | Sunday | 7 | Precipitation ≥1 mm |
| 2023-09-18 | 280 | 110 | 0 | 34.0 | False | 0.0 | False | 2023 | 9 | 2023-09 | Monday | 1 | Precipitation ≥1 mm |
| 2023-09-19 | 285 | 136 | 0 | 0.0 | False | 0.0 | False | 2023 | 9 | 2023-09 | Tuesday | 2 | Dry |
| 2023-09-20 | 286 | 138 | 0 | 0.0 | False | 0.0 | False | 2023 | 9 | 2023-09 | Wednesday | 3 | Dry |
| 2023-09-21 | 284 | 120 | 0 | 0.0 | False | 0.0 | False | 2023 | 9 | 2023-09 | Thursday | 4 | Dry |
| 2023-09-22 | 284 | 133 | 0 | 0.0 | False | 0.0 | False | 2023 | 9 | 2023-09 | Friday | 5 | Dry |
| 2023-09-23 | 257 | 97 | 0 | 24.4 | False | 0.0 | False | 2023 | 9 | 2023-09 | Saturday | 6 | Precipitation ≥1 mm |
| 2023-09-24 | 279 | 128 | 0 | 31.8 | False | 0.0 | False | 2023 | 9 | 2023-09 | Sunday | 7 | Precipitation ≥1 mm |
| 2023-09-25 | 236 | 90 | 0 | 15.0 | False | 0.0 | False | 2023 | 9 | 2023-09 | Monday | 1 | Precipitation ≥1 mm |
| 2023-09-26 | 272 | 131 | 0 | 5.1 | False | 0.0 | False | 2023 | 9 | 2023-09 | Tuesday | 2 | Precipitation ≥1 mm |
| 2023-09-27 | 294 | 141 | 0 | 0.0 | False | 0.0 | False | 2023 | 9 | 2023-09 | Wednesday | 3 | Dry |
| 2023-09-28 | 306 | 141 | 0 | 9.7 | False | 0.0 | False | 2023 | 9 | 2023-09 | Thursday | 4 | Precipitation ≥1 mm |
| 2023-09-29 | 318 | 139 | 0 | 139.2 | False | 0.0 | False | 2023 | 9 | 2023-09 | Friday | 5 | Precipitation ≥1 mm |
| 2023-09-30 | 248 | 97 | 0 | 1.0 | False | 0.0 | False | 2023 | 9 | 2023-09 | Saturday | 6 | Precipitation ≥1 mm |
| 2023-10-01 | 245 | 108 | 0 | 0.0 | False | 0.0 | False | 2023 | 10 | 2023-10 | Sunday | 7 | Dry |
| 2023-10-02 | 276 | 117 | 0 | 0.0 | False | 0.0 | False | 2023 | 10 | 2023-10 | Monday | 1 | Dry |
| 2023-10-03 | 313 | 141 | 0 | 0.0 | False | 0.0 | False | 2023 | 10 | 2023-10 | Tuesday | 2 | Dry |
| 2023-10-04 | 284 | 146 | 0 | 0.0 | False | 0.0 | False | 2023 | 10 | 2023-10 | Wednesday | 3 | Dry |
| 2023-10-05 | 290 | 137 | 0 | 0.0 | False | 0.0 | False | 2023 | 10 | 2023-10 | Thursday | 4 | Dry |
| 2023-10-06 | 307 | 118 | 0 | 3.6 | False | 0.0 | False | 2023 | 10 | 2023-10 | Friday | 5 | Precipitation ≥1 mm |
| 2023-10-07 | 270 | 117 | 0 | 8.9 | False | 0.0 | False | 2023 | 10 | 2023-10 | Saturday | 6 | Precipitation ≥1 mm |
| 2023-10-08 | 225 | 88 | 0 | 0.0 | False | 0.0 | False | 2023 | 10 | 2023-10 | Sunday | 7 | Dry |
| 2023-10-09 | 195 | 87 | 0 | 0.0 | True | 0.0 | False | 2023 | 10 | 2023-10 | Monday | 1 | Trace or under 1 mm |
| 2023-10-10 | 282 | 123 | 0 | 0.5 | False | 0.0 | False | 2023 | 10 | 2023-10 | Tuesday | 2 | Trace or under 1 mm |
| 2023-10-11 | 281 | 131 | 0 | 0.0 | False | 0.0 | False | 2023 | 10 | 2023-10 | Wednesday | 3 | Dry |
| 2023-10-12 | 274 | 128 | 0 | 0.0 | False | 0.0 | False | 2023 | 10 | 2023-10 | Thursday | 4 | Dry |
| 2023-10-13 | 311 | 145 | 0 | 0.0 | False | 0.0 | False | 2023 | 10 | 2023-10 | Friday | 5 | Dry |
| 2023-10-14 | 282 | 119 | 0 | 20.6 | False | 0.0 | False | 2023 | 10 | 2023-10 | Saturday | 6 | Precipitation ≥1 mm |
| 2023-10-15 | 285 | 125 | 0 | 0.3 | False | 0.0 | False | 2023 | 10 | 2023-10 | Sunday | 7 | Trace or under 1 mm |
| 2023-10-16 | 292 | 112 | 0 | 0.0 | True | 0.0 | False | 2023 | 10 | 2023-10 | Monday | 1 | Trace or under 1 mm |
| 2023-10-17 | 273 | 131 | 0 | 0.0 | False | 0.0 | False | 2023 | 10 | 2023-10 | Tuesday | 2 | Dry |
| 2023-10-18 | 252 | 96 | 0 | 0.0 | False | 0.0 | False | 2023 | 10 | 2023-10 | Wednesday | 3 | Dry |
| 2023-10-19 | 315 | 128 | 0 | 0.0 | False | 0.0 | False | 2023 | 10 | 2023-10 | Thursday | 4 | Dry |
| 2023-10-20 | 340 | 158 | 0 | 21.3 | False | 0.0 | False | 2023 | 10 | 2023-10 | Friday | 5 | Precipitation ≥1 mm |
| 2023-10-21 | 285 | 119 | 0 | 17.0 | False | 0.0 | False | 2023 | 10 | 2023-10 | Saturday | 6 | Precipitation ≥1 mm |
| 2023-10-22 | 264 | 124 | 0 | 0.0 | False | 0.0 | False | 2023 | 10 | 2023-10 | Sunday | 7 | Dry |
| 2023-10-23 | 283 | 121 | 0 | 0.0 | False | 0.0 | False | 2023 | 10 | 2023-10 | Monday | 1 | Dry |
| 2023-10-24 | 262 | 106 | 0 | 0.0 | False | 0.0 | False | 2023 | 10 | 2023-10 | Tuesday | 2 | Dry |
| 2023-10-25 | 292 | 135 | 0 | 0.0 | False | 0.0 | False | 2023 | 10 | 2023-10 | Wednesday | 3 | Dry |
| 2023-10-26 | 299 | 125 | 0 | 0.0 | False | 0.0 | False | 2023 | 10 | 2023-10 | Thursday | 4 | Dry |
| 2023-10-27 | 280 | 126 | 0 | 0.0 | False | 0.0 | False | 2023 | 10 | 2023-10 | Friday | 5 | Dry |
| 2023-10-28 | 355 | 155 | 0 | 0.0 | False | 0.0 | False | 2023 | 10 | 2023-10 | Saturday | 6 | Dry |
| 2023-10-29 | 248 | 99 | 0 | 11.9 | False | 0.0 | False | 2023 | 10 | 2023-10 | Sunday | 7 | Precipitation ≥1 mm |
| 2023-10-30 | 283 | 122 | 0 | 15.0 | False | 0.0 | False | 2023 | 10 | 2023-10 | Monday | 1 | Precipitation ≥1 mm |
| 2023-10-31 | 274 | 121 | 0 | 0.0 | True | 0.0 | False | 2023 | 10 | 2023-10 | Tuesday | 2 | Trace or under 1 mm |
| 2023-11-01 | 257 | 119 | 0 | 0.3 | False | 0.0 | False | 2023 | 11 | 2023-11 | Wednesday | 3 | Trace or under 1 mm |
| 2023-11-02 | 232 | 101 | 0 | 0.0 | False | 0.0 | False | 2023 | 11 | 2023-11 | Thursday | 4 | Dry |
| 2023-11-03 | 296 | 129 | 0 | 0.0 | False | 0.0 | False | 2023 | 11 | 2023-11 | Friday | 5 | Dry |
| 2023-11-04 | 239 | 112 | 0 | 0.0 | False | 0.0 | False | 2023 | 11 | 2023-11 | Saturday | 6 | Dry |
| 2023-11-05 | 238 | 97 | 0 | 0.0 | True | 0.0 | False | 2023 | 11 | 2023-11 | Sunday | 7 | Trace or under 1 mm |
| 2023-11-06 | 278 | 131 | 0 | 0.0 | False | 0.0 | False | 2023 | 11 | 2023-11 | Monday | 1 | Dry |
| 2023-11-07 | 238 | 103 | 0 | 1.5 | False | 0.0 | False | 2023 | 11 | 2023-11 | Tuesday | 2 | Precipitation ≥1 mm |
| 2023-11-08 | 267 | 127 | 0 | 0.0 | False | 0.0 | False | 2023 | 11 | 2023-11 | Wednesday | 3 | Dry |
| 2023-11-09 | 242 | 111 | 0 | 0.0 | False | 0.0 | False | 2023 | 11 | 2023-11 | Thursday | 4 | Dry |
| 2023-11-10 | 217 | 80 | 0 | 0.0 | False | 0.0 | False | 2023 | 11 | 2023-11 | Friday | 5 | Dry |
| 2023-11-11 | 297 | 125 | 0 | 0.0 | False | 0.0 | False | 2023 | 11 | 2023-11 | Saturday | 6 | Dry |
| 2023-11-12 | 233 | 95 | 0 | 0.0 | False | 0.0 | False | 2023 | 11 | 2023-11 | Sunday | 7 | Dry |
| 2023-11-13 | 306 | 143 | 0 | 0.0 | True | 0.0 | False | 2023 | 11 | 2023-11 | Monday | 1 | Trace or under 1 mm |
| 2023-11-14 | 266 | 129 | 0 | 0.0 | False | 0.0 | False | 2023 | 11 | 2023-11 | Tuesday | 2 | Dry |
| 2023-11-15 | 273 | 123 | 0 | 0.0 | False | 0.0 | False | 2023 | 11 | 2023-11 | Wednesday | 3 | Dry |
| 2023-11-16 | 281 | 131 | 0 | 0.0 | False | 0.0 | False | 2023 | 11 | 2023-11 | Thursday | 4 | Dry |
| 2023-11-17 | 327 | 119 | 0 | 0.0 | False | 0.0 | False | 2023 | 11 | 2023-11 | Friday | 5 | Dry |
| 2023-11-18 | 282 | 114 | 0 | 0.0 | True | 0.0 | False | 2023 | 11 | 2023-11 | Saturday | 6 | Trace or under 1 mm |
| 2023-11-19 | 276 | 118 | 0 | 0.0 | False | 0.0 | False | 2023 | 11 | 2023-11 | Sunday | 7 | Dry |
| 2023-11-20 | 317 | 115 | 0 | 0.0 | False | 0.0 | False | 2023 | 11 | 2023-11 | Monday | 1 | Dry |
| 2023-11-21 | 360 | 180 | 0 | 15.0 | False | 0.0 | False | 2023 | 11 | 2023-11 | Tuesday | 2 | Precipitation ≥1 mm |
| 2023-11-22 | 295 | 129 | 0 | 49.0 | False | 0.0 | False | 2023 | 11 | 2023-11 | Wednesday | 3 | Precipitation ≥1 mm |
| 2023-11-23 | 197 | 76 | 0 | 0.0 | False | 0.0 | False | 2023 | 11 | 2023-11 | Thursday | 4 | Dry |
| 2023-11-24 | 222 | 87 | 0 | 0.0 | False | 0.0 | False | 2023 | 11 | 2023-11 | Friday | 5 | Dry |
| 2023-11-25 | 211 | 78 | 0 | 0.0 | False | 0.0 | False | 2023 | 11 | 2023-11 | Saturday | 6 | Dry |
| 2023-11-26 | 209 | 87 | 0 | 7.1 | False | 0.0 | False | 2023 | 11 | 2023-11 | Sunday | 7 | Precipitation ≥1 mm |
| 2023-11-27 | 265 | 106 | 0 | 2.0 | False | 0.0 | False | 2023 | 11 | 2023-11 | Monday | 1 | Precipitation ≥1 mm |
| 2023-11-28 | 229 | 87 | 0 | 0.0 | True | 0.0 | True | 2023 | 11 | 2023-11 | Tuesday | 2 | Snowfall |
| 2023-11-29 | 239 | 106 | 0 | 0.0 | False | 0.0 | False | 2023 | 11 | 2023-11 | Wednesday | 3 | Dry |
| 2023-11-30 | 271 | 113 | 0 | 0.0 | False | 0.0 | False | 2023 | 11 | 2023-11 | Thursday | 4 | Dry |
| 2023-12-01 | 330 | 142 | 0 | 10.4 | False | 0.0 | False | 2023 | 12 | 2023-12 | Friday | 5 | Precipitation ≥1 mm |
| 2023-12-02 | 261 | 100 | 0 | 0.0 | False | 0.0 | False | 2023 | 12 | 2023-12 | Saturday | 6 | Dry |
| 2023-12-03 | 260 | 116 | 0 | 14.0 | False | 0.0 | False | 2023 | 12 | 2023-12 | Sunday | 7 | Precipitation ≥1 mm |
| 2023-12-04 | 271 | 114 | 0 | 0.0 | False | 0.0 | False | 2023 | 12 | 2023-12 | Monday | 1 | Dry |
| 2023-12-05 | 260 | 106 | 0 | 0.0 | False | 0.0 | False | 2023 | 12 | 2023-12 | Tuesday | 2 | Dry |
| 2023-12-06 | 222 | 91 | 0 | 0.0 | False | 0.0 | False | 2023 | 12 | 2023-12 | Wednesday | 3 | Dry |
| 2023-12-07 | 269 | 106 | 0 | 0.0 | True | 0.0 | True | 2023 | 12 | 2023-12 | Thursday | 4 | Snowfall |
| 2023-12-08 | 276 | 117 | 0 | 0.0 | False | 0.0 | False | 2023 | 12 | 2023-12 | Friday | 5 | Dry |
| 2023-12-09 | 273 | 133 | 0 | 0.0 | True | 0.0 | False | 2023 | 12 | 2023-12 | Saturday | 6 | Trace or under 1 mm |
| 2023-12-10 | 216 | 100 | 0 | 28.4 | False | 0.0 | False | 2023 | 12 | 2023-12 | Sunday | 7 | Precipitation ≥1 mm |
| 2023-12-11 | 295 | 133 | 0 | 14.0 | False | 0.0 | False | 2023 | 12 | 2023-12 | Monday | 1 | Precipitation ≥1 mm |
| 2023-12-12 | 313 | 126 | 0 | 0.0 | False | 0.0 | False | 2023 | 12 | 2023-12 | Tuesday | 2 | Dry |
| 2023-12-13 | 264 | 111 | 0 | 0.0 | False | 0.0 | False | 2023 | 12 | 2023-12 | Wednesday | 3 | Dry |
| 2023-12-14 | 279 | 124 | 0 | 0.0 | False | 0.0 | False | 2023 | 12 | 2023-12 | Thursday | 4 | Dry |
| 2023-12-15 | 309 | 116 | 0 | 0.0 | False | 0.0 | False | 2023 | 12 | 2023-12 | Friday | 5 | Dry |
| 2023-12-16 | 239 | 105 | 0 | 0.0 | False | 0.0 | False | 2023 | 12 | 2023-12 | Saturday | 6 | Dry |
| 2023-12-17 | 239 | 91 | 0 | 6.6 | False | 0.0 | False | 2023 | 12 | 2023-12 | Sunday | 7 | Precipitation ≥1 mm |
| 2023-12-18 | 297 | 126 | 0 | 56.1 | False | 0.0 | False | 2023 | 12 | 2023-12 | Monday | 1 | Precipitation ≥1 mm |
| 2023-12-19 | 271 | 114 | 0 | 0.0 | False | 0.0 | False | 2023 | 12 | 2023-12 | Tuesday | 2 | Dry |
| 2023-12-20 | 283 | 119 | 0 | 0.0 | False | 0.0 | False | 2023 | 12 | 2023-12 | Wednesday | 3 | Dry |
| 2023-12-21 | 284 | 112 | 0 | 0.0 | False | 0.0 | False | 2023 | 12 | 2023-12 | Thursday | 4 | Dry |
| 2023-12-22 | 323 | 121 | 0 | 0.0 | False | 0.0 | False | 2023 | 12 | 2023-12 | Friday | 5 | Dry |
| 2023-12-23 | 218 | 85 | 0 | 0.0 | False | 0.0 | False | 2023 | 12 | 2023-12 | Saturday | 6 | Dry |
| 2023-12-24 | 216 | 83 | 0 | 0.5 | False | 0.0 | False | 2023 | 12 | 2023-12 | Sunday | 7 | Trace or under 1 mm |
| 2023-12-25 | 155 | 72 | 0 | 0.0 | False | 0.0 | False | 2023 | 12 | 2023-12 | Monday | 1 | Dry |
| 2023-12-26 | 188 | 77 | 0 | 0.0 | False | 0.0 | False | 2023 | 12 | 2023-12 | Tuesday | 2 | Dry |
| 2023-12-27 | 234 | 106 | 0 | 8.1 | False | 0.0 | False | 2023 | 12 | 2023-12 | Wednesday | 3 | Precipitation ≥1 mm |
| 2023-12-28 | 272 | 118 | 0 | 31.0 | False | 0.0 | False | 2023 | 12 | 2023-12 | Thursday | 4 | Precipitation ≥1 mm |
| 2023-12-29 | 263 | 116 | 0 | 1.3 | False | 0.0 | False | 2023 | 12 | 2023-12 | Friday | 5 | Precipitation ≥1 mm |
| 2023-12-30 | 228 | 75 | 0 | 0.0 | False | 0.0 | False | 2023 | 12 | 2023-12 | Saturday | 6 | Dry |
| 2023-12-31 | 186 | 66 | 0 | 0.0 | False | 0.0 | False | 2023 | 12 | 2023-12 | Sunday | 7 | Dry |
| 2024-01-01 | 247 | 92 | 0 | 0.8 | False | 0.0 | False | 2024 | 1 | 2024-01 | Monday | 1 | Trace or under 1 mm |
| 2024-01-02 | 257 | 98 | 0 | 0.0 | False | 0.0 | False | 2024 | 1 | 2024-01 | Tuesday | 2 | Dry |
| 2024-01-03 | 239 | 104 | 0 | 0.0 | False | 0.0 | False | 2024 | 1 | 2024-01 | Wednesday | 3 | Dry |
| 2024-01-04 | 220 | 93 | 0 | 0.0 | True | 0.0 | True | 2024 | 1 | 2024-01 | Thursday | 4 | Snowfall |
| 2024-01-05 | 252 | 81 | 0 | 0.0 | False | 0.0 | False | 2024 | 1 | 2024-01 | Friday | 5 | Dry |
| 2024-01-06 | 234 | 97 | 0 | 10.4 | False | 5.0 | False | 2024 | 1 | 2024-01 | Saturday | 6 | Snowfall |
| 2024-01-07 | 182 | 74 | 0 | 6.1 | False | 0.0 | True | 2024 | 1 | 2024-01 | Sunday | 7 | Snowfall |
| 2024-01-08 | 236 | 106 | 0 | 0.0 | False | 0.0 | False | 2024 | 1 | 2024-01 | Monday | 1 | Dry |
| 2024-01-09 | 279 | 135 | 0 | 43.9 | False | 0.0 | False | 2024 | 1 | 2024-01 | Tuesday | 2 | Precipitation ≥1 mm |
| 2024-01-10 | 231 | 94 | 0 | 5.6 | False | 0.0 | False | 2024 | 1 | 2024-01 | Wednesday | 3 | Precipitation ≥1 mm |
| 2024-01-11 | 291 | 124 | 0 | 0.0 | False | 0.0 | False | 2024 | 1 | 2024-01 | Thursday | 4 | Dry |
| 2024-01-12 | 299 | 129 | 0 | 2.0 | False | 0.0 | False | 2024 | 1 | 2024-01 | Friday | 5 | Precipitation ≥1 mm |
| 2024-01-13 | 257 | 102 | 0 | 20.6 | False | 0.0 | False | 2024 | 1 | 2024-01 | Saturday | 6 | Precipitation ≥1 mm |
| 2024-01-14 | 219 | 84 | 0 | 0.0 | True | 0.0 | True | 2024 | 1 | 2024-01 | Sunday | 7 | Snowfall |
| 2024-01-15 | 198 | 81 | 0 | 1.0 | False | 10.0 | False | 2024 | 1 | 2024-01 | Monday | 1 | Snowfall |
| 2024-01-16 | 276 | 87 | 0 | 7.1 | False | 33.0 | False | 2024 | 1 | 2024-01 | Tuesday | 2 | Snowfall |
| 2024-01-17 | 255 | 114 | 0 | 0.0 | False | 0.0 | False | 2024 | 1 | 2024-01 | Wednesday | 3 | Dry |
| 2024-01-18 | 226 | 88 | 0 | 0.0 | True | 0.0 | True | 2024 | 1 | 2024-01 | Thursday | 4 | Snowfall |
| 2024-01-19 | 252 | 111 | 0 | 1.0 | False | 10.0 | False | 2024 | 1 | 2024-01 | Friday | 5 | Snowfall |
| 2024-01-20 | 210 | 83 | 0 | 0.0 | False | 0.0 | False | 2024 | 1 | 2024-01 | Saturday | 6 | Dry |
| 2024-01-21 | 233 | 92 | 0 | 0.0 | False | 0.0 | False | 2024 | 1 | 2024-01 | Sunday | 7 | Dry |
| 2024-01-22 | 244 | 99 | 0 | 0.0 | False | 0.0 | False | 2024 | 1 | 2024-01 | Monday | 1 | Dry |
| 2024-01-23 | 225 | 79 | 0 | 1.3 | False | 0.0 | False | 2024 | 1 | 2024-01 | Tuesday | 2 | Precipitation ≥1 mm |
| 2024-01-24 | 260 | 111 | 0 | 1.3 | False | 0.0 | False | 2024 | 1 | 2024-01 | Wednesday | 3 | Precipitation ≥1 mm |
| 2024-01-25 | 252 | 110 | 0 | 6.1 | False | 0.0 | False | 2024 | 1 | 2024-01 | Thursday | 4 | Precipitation ≥1 mm |
| 2024-01-26 | 267 | 134 | 0 | 4.8 | False | 0.0 | False | 2024 | 1 | 2024-01 | Friday | 5 | Precipitation ≥1 mm |
| 2024-01-27 | 243 | 87 | 0 | 0.0 | False | 0.0 | False | 2024 | 1 | 2024-01 | Saturday | 6 | Dry |
| 2024-01-28 | 251 | 104 | 0 | 20.8 | False | 0.0 | False | 2024 | 1 | 2024-01 | Sunday | 7 | Precipitation ≥1 mm |
| 2024-01-29 | 257 | 92 | 0 | 1.3 | False | 0.0 | True | 2024 | 1 | 2024-01 | Monday | 1 | Snowfall |
| 2024-01-30 | 205 | 88 | 0 | 0.0 | True | 0.0 | True | 2024 | 1 | 2024-01 | Tuesday | 2 | Snowfall |
| 2024-01-31 | 245 | 97 | 0 | 0.0 | True | 0.0 | True | 2024 | 1 | 2024-01 | Wednesday | 3 | Snowfall |
| 2024-02-01 | 221 | 96 | 0 | 0.0 | False | 0.0 | False | 2024 | 2 | 2024-02 | Thursday | 4 | Dry |
| 2024-02-02 | 255 | 117 | 0 | 8.1 | False | 0.0 | False | 2024 | 2 | 2024-02 | Friday | 5 | Precipitation ≥1 mm |
| 2024-02-03 | 242 | 107 | 0 | 0.0 | False | 0.0 | False | 2024 | 2 | 2024-02 | Saturday | 6 | Dry |
| 2024-02-04 | 242 | 90 | 0 | 0.0 | False | 0.0 | False | 2024 | 2 | 2024-02 | Sunday | 7 | Dry |
| 2024-02-05 | 258 | 111 | 0 | 0.0 | False | 0.0 | False | 2024 | 2 | 2024-02 | Monday | 1 | Dry |
| 2024-02-06 | 253 | 120 | 0 | 0.0 | False | 0.0 | False | 2024 | 2 | 2024-02 | Tuesday | 2 | Dry |
| 2024-02-07 | 248 | 104 | 0 | 0.0 | False | 0.0 | False | 2024 | 2 | 2024-02 | Wednesday | 3 | Dry |
| 2024-02-08 | 245 | 97 | 0 | 0.0 | False | 0.0 | False | 2024 | 2 | 2024-02 | Thursday | 4 | Dry |
| 2024-02-09 | 290 | 125 | 0 | 0.0 | False | 0.0 | False | 2024 | 2 | 2024-02 | Friday | 5 | Dry |
| 2024-02-10 | 196 | 75 | 0 | 0.0 | False | 0.0 | False | 2024 | 2 | 2024-02 | Saturday | 6 | Dry |
| 2024-02-11 | 188 | 72 | 0 | 0.0 | False | 0.0 | False | 2024 | 2 | 2024-02 | Sunday | 7 | Dry |
| 2024-02-12 | 248 | 115 | 0 | 0.0 | True | 0.0 | False | 2024 | 2 | 2024-02 | Monday | 1 | Trace or under 1 mm |
| 2024-02-13 | 182 | 64 | 0 | 19.6 | False | 81.0 | False | 2024 | 2 | 2024-02 | Tuesday | 2 | Snowfall |
| 2024-02-14 | 291 | 144 | 0 | 0.0 | True | 0.0 | True | 2024 | 2 | 2024-02 | Wednesday | 3 | Snowfall |
| 2024-02-15 | 244 | 104 | 0 | 0.0 | False | 0.0 | False | 2024 | 2 | 2024-02 | Thursday | 4 | Dry |
| 2024-02-16 | 282 | 119 | 0 | 0.0 | False | 0.0 | False | 2024 | 2 | 2024-02 | Friday | 5 | Dry |
| 2024-02-17 | 252 | 98 | 0 | 4.6 | False | 51.0 | False | 2024 | 2 | 2024-02 | Saturday | 6 | Snowfall |
| 2024-02-18 | 213 | 87 | 0 | 0.0 | False | 0.0 | False | 2024 | 2 | 2024-02 | Sunday | 7 | Dry |
| 2024-02-19 | 174 | 68 | 0 | 0.0 | False | 0.0 | False | 2024 | 2 | 2024-02 | Monday | 1 | Dry |
| 2024-02-20 | 231 | 110 | 0 | 0.0 | False | 0.0 | False | 2024 | 2 | 2024-02 | Tuesday | 2 | Dry |
| 2024-02-21 | 213 | 88 | 0 | 0.0 | False | 0.0 | False | 2024 | 2 | 2024-02 | Wednesday | 3 | Dry |
| 2024-02-22 | 236 | 94 | 0 | 1.0 | False | 0.0 | False | 2024 | 2 | 2024-02 | Thursday | 4 | Precipitation ≥1 mm |
| 2024-02-23 | 219 | 82 | 0 | 1.0 | False | 0.0 | False | 2024 | 2 | 2024-02 | Friday | 5 | Precipitation ≥1 mm |
| 2024-02-24 | 212 | 78 | 0 | 0.0 | False | 0.0 | False | 2024 | 2 | 2024-02 | Saturday | 6 | Dry |
| 2024-02-25 | 237 | 103 | 0 | 0.0 | False | 0.0 | False | 2024 | 2 | 2024-02 | Sunday | 7 | Dry |
| 2024-02-26 | 238 | 99 | 0 | 0.3 | False | 0.0 | False | 2024 | 2 | 2024-02 | Monday | 1 | Trace or under 1 mm |
| 2024-02-27 | 274 | 129 | 0 | 13.2 | False | 0.0 | False | 2024 | 2 | 2024-02 | Tuesday | 2 | Precipitation ≥1 mm |
| 2024-02-28 | 204 | 90 | 0 | 4.3 | False | 0.0 | False | 2024 | 2 | 2024-02 | Wednesday | 3 | Precipitation ≥1 mm |
| 2024-02-29 | 253 | 98 | 0 | 0.0 | False | 0.0 | False | 2024 | 2 | 2024-02 | Thursday | 4 | Dry |
| 2024-03-01 | 309 | 129 | 0 | 0.0 | False | 0.0 | False | 2024 | 3 | 2024-03 | Friday | 5 | Dry |
| 2024-03-02 | 235 | 95 | 0 | 32.3 | False | 0.0 | False | 2024 | 3 | 2024-03 | Saturday | 6 | Precipitation ≥1 mm |
| 2024-03-03 | 228 | 96 | 0 | 0.0 | False | 0.0 | False | 2024 | 3 | 2024-03 | Sunday | 7 | Dry |
| 2024-03-04 | 252 | 100 | 0 | 0.0 | False | 0.0 | False | 2024 | 3 | 2024-03 | Monday | 1 | Dry |
| 2024-03-05 | 260 | 115 | 0 | 10.9 | False | 0.0 | False | 2024 | 3 | 2024-03 | Tuesday | 2 | Precipitation ≥1 mm |
| 2024-03-06 | 282 | 124 | 0 | 30.5 | False | 0.0 | False | 2024 | 3 | 2024-03 | Wednesday | 3 | Precipitation ≥1 mm |
| 2024-03-07 | 224 | 96 | 0 | 2.8 | False | 0.0 | False | 2024 | 3 | 2024-03 | Thursday | 4 | Precipitation ≥1 mm |
| 2024-03-08 | 312 | 138 | 0 | 0.0 | False | 0.0 | False | 2024 | 3 | 2024-03 | Friday | 5 | Dry |
| 2024-03-09 | 271 | 117 | 0 | 38.9 | False | 0.0 | False | 2024 | 3 | 2024-03 | Saturday | 6 | Precipitation ≥1 mm |
| 2024-03-10 | 228 | 77 | 0 | 0.8 | False | 0.0 | False | 2024 | 3 | 2024-03 | Sunday | 7 | Trace or under 1 mm |
| 2024-03-11 | 261 | 95 | 0 | 0.0 | True | 0.0 | True | 2024 | 3 | 2024-03 | Monday | 1 | Snowfall |
| 2024-03-12 | 268 | 107 | 0 | 0.0 | False | 0.0 | False | 2024 | 3 | 2024-03 | Tuesday | 2 | Dry |
| 2024-03-13 | 248 | 97 | 0 | 0.0 | False | 0.0 | False | 2024 | 3 | 2024-03 | Wednesday | 3 | Dry |
| 2024-03-14 | 277 | 113 | 0 | 0.0 | False | 0.0 | False | 2024 | 3 | 2024-03 | Thursday | 4 | Dry |
| 2024-03-15 | 276 | 120 | 0 | 0.0 | True | 0.0 | False | 2024 | 3 | 2024-03 | Friday | 5 | Trace or under 1 mm |
| 2024-03-16 | 261 | 104 | 0 | 0.0 | False | 0.0 | False | 2024 | 3 | 2024-03 | Saturday | 6 | Dry |
| 2024-03-17 | 250 | 108 | 0 | 0.0 | True | 0.0 | False | 2024 | 3 | 2024-03 | Sunday | 7 | Trace or under 1 mm |
| 2024-03-18 | 258 | 105 | 0 | 0.0 | False | 0.0 | False | 2024 | 3 | 2024-03 | Monday | 1 | Dry |
| 2024-03-19 | 201 | 95 | 0 | 0.0 | True | 0.0 | False | 2024 | 3 | 2024-03 | Tuesday | 2 | Trace or under 1 mm |
| 2024-03-20 | 246 | 93 | 0 | 0.3 | False | 0.0 | False | 2024 | 3 | 2024-03 | Wednesday | 3 | Trace or under 1 mm |
| 2024-03-21 | 248 | 105 | 0 | 0.0 | False | 0.0 | False | 2024 | 3 | 2024-03 | Thursday | 4 | Dry |
| 2024-03-22 | 242 | 111 | 0 | 0.0 | False | 0.0 | False | 2024 | 3 | 2024-03 | Friday | 5 | Dry |
| 2024-03-23 | 230 | 92 | 0 | 93.0 | False | 0.0 | False | 2024 | 3 | 2024-03 | Saturday | 6 | Precipitation ≥1 mm |
| 2024-03-24 | 279 | 110 | 0 | 0.0 | False | 0.0 | False | 2024 | 3 | 2024-03 | Sunday | 7 | Dry |
| 2024-03-25 | 287 | 126 | 0 | 0.0 | False | 0.0 | False | 2024 | 3 | 2024-03 | Monday | 1 | Dry |
| 2024-03-26 | 241 | 98 | 0 | 0.0 | False | 0.0 | False | 2024 | 3 | 2024-03 | Tuesday | 2 | Dry |
| 2024-03-27 | 200 | 87 | 0 | 1.5 | False | 0.0 | False | 2024 | 3 | 2024-03 | Wednesday | 3 | Precipitation ≥1 mm |
| 2024-03-28 | 269 | 136 | 0 | 17.8 | False | 0.0 | False | 2024 | 3 | 2024-03 | Thursday | 4 | Precipitation ≥1 mm |
| 2024-03-29 | 230 | 101 | 0 | 0.0 | False | 0.0 | False | 2024 | 3 | 2024-03 | Friday | 5 | Dry |
| 2024-03-30 | 252 | 91 | 0 | 1.0 | False | 0.0 | False | 2024 | 3 | 2024-03 | Saturday | 6 | Precipitation ≥1 mm |
| 2024-03-31 | 236 | 101 | 0 | 0.5 | False | 0.0 | False | 2024 | 3 | 2024-03 | Sunday | 7 | Trace or under 1 mm |
| 2024-04-01 | 222 | 99 | 0 | 0.3 | False | 0.0 | False | 2024 | 4 | 2024-04 | Monday | 1 | Trace or under 1 mm |
| 2024-04-02 | 264 | 123 | 0 | 22.1 | False | 0.0 | False | 2024 | 4 | 2024-04 | Tuesday | 2 | Precipitation ≥1 mm |
| 2024-04-03 | 252 | 108 | 0 | 39.4 | False | 0.0 | False | 2024 | 4 | 2024-04 | Wednesday | 3 | Precipitation ≥1 mm |
| 2024-04-04 | 254 | 97 | 0 | 5.3 | False | 0.0 | False | 2024 | 4 | 2024-04 | Thursday | 4 | Precipitation ≥1 mm |
| 2024-04-05 | 232 | 82 | 0 | 0.0 | True | 0.0 | False | 2024 | 4 | 2024-04 | Friday | 5 | Trace or under 1 mm |
| 2024-04-06 | 224 | 93 | 0 | 0.0 | False | 0.0 | False | 2024 | 4 | 2024-04 | Saturday | 6 | Dry |
| 2024-04-07 | 244 | 105 | 0 | 0.0 | False | 0.0 | False | 2024 | 4 | 2024-04 | Sunday | 7 | Dry |
| 2024-04-08 | 241 | 108 | 0 | 0.0 | True | 0.0 | False | 2024 | 4 | 2024-04 | Monday | 1 | Trace or under 1 mm |
| 2024-04-09 | 289 | 122 | 0 | 0.0 | False | 0.0 | False | 2024 | 4 | 2024-04 | Tuesday | 2 | Dry |
| 2024-04-10 | 230 | 94 | 0 | 0.0 | False | 0.0 | False | 2024 | 4 | 2024-04 | Wednesday | 3 | Dry |
| 2024-04-11 | 230 | 94 | 0 | 6.1 | False | 0.0 | False | 2024 | 4 | 2024-04 | Thursday | 4 | Precipitation ≥1 mm |
| 2024-04-12 | 293 | 102 | 0 | 8.6 | False | 0.0 | False | 2024 | 4 | 2024-04 | Friday | 5 | Precipitation ≥1 mm |
| 2024-04-13 | 226 | 88 | 0 | 0.3 | False | 0.0 | False | 2024 | 4 | 2024-04 | Saturday | 6 | Trace or under 1 mm |
| 2024-04-14 | 237 | 86 | 0 | 2.5 | False | 0.0 | False | 2024 | 4 | 2024-04 | Sunday | 7 | Precipitation ≥1 mm |
| 2024-04-15 | 279 | 107 | 0 | 0.0 | True | 0.0 | False | 2024 | 4 | 2024-04 | Monday | 1 | Trace or under 1 mm |
| 2024-04-16 | 257 | 127 | 0 | 0.0 | False | 0.0 | False | 2024 | 4 | 2024-04 | Tuesday | 2 | Dry |
| 2024-04-17 | 245 | 106 | 0 | 0.5 | False | 0.0 | False | 2024 | 4 | 2024-04 | Wednesday | 3 | Trace or under 1 mm |
| 2024-04-18 | 232 | 99 | 0 | 0.3 | False | 0.0 | False | 2024 | 4 | 2024-04 | Thursday | 4 | Trace or under 1 mm |
| 2024-04-19 | 267 | 110 | 0 | 0.0 | False | 0.0 | False | 2024 | 4 | 2024-04 | Friday | 5 | Dry |
| 2024-04-20 | 263 | 108 | 0 | 1.3 | False | 0.0 | False | 2024 | 4 | 2024-04 | Saturday | 6 | Precipitation ≥1 mm |
| 2024-04-21 | 227 | 87 | 0 | 0.0 | False | 0.0 | False | 2024 | 4 | 2024-04 | Sunday | 7 | Dry |
| 2024-04-22 | 206 | 91 | 0 | 0.0 | False | 0.0 | False | 2024 | 4 | 2024-04 | Monday | 1 | Dry |
| 2024-04-23 | 171 | 73 | 0 | 0.0 | False | 0.0 | False | 2024 | 4 | 2024-04 | Tuesday | 2 | Dry |
| 2024-04-24 | 225 | 107 | 0 | 0.0 | True | 0.0 | False | 2024 | 4 | 2024-04 | Wednesday | 3 | Trace or under 1 mm |
| 2024-04-25 | 251 | 107 | 0 | 0.0 | False | 0.0 | False | 2024 | 4 | 2024-04 | Thursday | 4 | Dry |
| 2024-04-26 | 249 | 120 | 0 | 0.0 | False | 0.0 | False | 2024 | 4 | 2024-04 | Friday | 5 | Dry |
| 2024-04-27 | 197 | 71 | 0 | 0.0 | True | 0.0 | False | 2024 | 4 | 2024-04 | Saturday | 6 | Trace or under 1 mm |
| 2024-04-28 | 211 | 90 | 0 | 0.3 | False | 0.0 | False | 2024 | 4 | 2024-04 | Sunday | 7 | Trace or under 1 mm |
| 2024-04-29 | 247 | 112 | 0 | 0.5 | False | 0.0 | False | 2024 | 4 | 2024-04 | Monday | 1 | Trace or under 1 mm |
| 2024-04-30 | 196 | 83 | 0 | 0.8 | False | 0.0 | False | 2024 | 4 | 2024-04 | Tuesday | 2 | Trace or under 1 mm |
| 2024-05-01 | 258 | 138 | 0 | 0.5 | False | 0.0 | False | 2024 | 5 | 2024-05 | Wednesday | 3 | Trace or under 1 mm |
| 2024-05-02 | 252 | 109 | 0 | 0.0 | False | 0.0 | False | 2024 | 5 | 2024-05 | Thursday | 4 | Dry |
| 2024-05-03 | 265 | 117 | 0 | 0.0 | False | 0.0 | False | 2024 | 5 | 2024-05 | Friday | 5 | Dry |
| 2024-05-04 | 235 | 103 | 0 | 0.0 | True | 0.0 | False | 2024 | 5 | 2024-05 | Saturday | 6 | Trace or under 1 mm |
| 2024-05-05 | 250 | 112 | 0 | 7.9 | False | 0.0 | False | 2024 | 5 | 2024-05 | Sunday | 7 | Precipitation ≥1 mm |
| 2024-05-06 | 269 | 110 | 0 | 0.0 | True | 0.0 | False | 2024 | 5 | 2024-05 | Monday | 1 | Trace or under 1 mm |
| 2024-05-07 | 282 | 132 | 0 | 0.0 | False | 0.0 | False | 2024 | 5 | 2024-05 | Tuesday | 2 | Dry |
| 2024-05-08 | 258 | 115 | 0 | 5.3 | False | 0.0 | False | 2024 | 5 | 2024-05 | Wednesday | 3 | Precipitation ≥1 mm |
| 2024-05-09 | 255 | 96 | 0 | 0.0 | False | 0.0 | False | 2024 | 5 | 2024-05 | Thursday | 4 | Dry |
| 2024-05-10 | 283 | 122 | 0 | 5.8 | False | 0.0 | False | 2024 | 5 | 2024-05 | Friday | 5 | Precipitation ≥1 mm |
| 2024-05-11 | 251 | 97 | 0 | 0.0 | False | 0.0 | False | 2024 | 5 | 2024-05 | Saturday | 6 | Dry |
| 2024-05-12 | 275 | 113 | 0 | 3.8 | False | 0.0 | False | 2024 | 5 | 2024-05 | Sunday | 7 | Precipitation ≥1 mm |
| 2024-05-13 | 267 | 117 | 0 | 0.0 | False | 0.0 | False | 2024 | 5 | 2024-05 | Monday | 1 | Dry |
| 2024-05-14 | 268 | 112 | 0 | 0.8 | False | 0.0 | False | 2024 | 5 | 2024-05 | Tuesday | 2 | Trace or under 1 mm |
| 2024-05-15 | 277 | 122 | 0 | 7.1 | False | 0.0 | False | 2024 | 5 | 2024-05 | Wednesday | 3 | Precipitation ≥1 mm |
| 2024-05-16 | 260 | 107 | 0 | 6.9 | False | 0.0 | False | 2024 | 5 | 2024-05 | Thursday | 4 | Precipitation ≥1 mm |
| 2024-05-17 | 253 | 111 | 0 | 0.0 | True | 0.0 | False | 2024 | 5 | 2024-05 | Friday | 5 | Trace or under 1 mm |
| 2024-05-18 | 266 | 116 | 0 | 1.0 | False | 0.0 | False | 2024 | 5 | 2024-05 | Saturday | 6 | Precipitation ≥1 mm |
| 2024-05-19 | 248 | 101 | 0 | 0.0 | False | 0.0 | False | 2024 | 5 | 2024-05 | Sunday | 7 | Dry |
| 2024-05-20 | 265 | 111 | 0 | 0.0 | False | 0.0 | False | 2024 | 5 | 2024-05 | Monday | 1 | Dry |
| 2024-05-21 | 291 | 139 | 0 | 0.0 | False | 0.0 | False | 2024 | 5 | 2024-05 | Tuesday | 2 | Dry |
| 2024-05-22 | 283 | 136 | 0 | 0.0 | False | 0.0 | False | 2024 | 5 | 2024-05 | Wednesday | 3 | Dry |
| 2024-05-23 | 262 | 120 | 0 | 19.8 | False | 0.0 | False | 2024 | 5 | 2024-05 | Thursday | 4 | Precipitation ≥1 mm |
| 2024-05-24 | 336 | 161 | 0 | 0.0 | False | 0.0 | False | 2024 | 5 | 2024-05 | Friday | 5 | Dry |
| 2024-05-25 | 242 | 94 | 0 | 0.0 | False | 0.0 | False | 2024 | 5 | 2024-05 | Saturday | 6 | Dry |
| 2024-05-26 | 240 | 119 | 0 | 0.0 | True | 0.0 | False | 2024 | 5 | 2024-05 | Sunday | 7 | Trace or under 1 mm |
| 2024-05-27 | 193 | 83 | 0 | 24.4 | False | 0.0 | False | 2024 | 5 | 2024-05 | Monday | 1 | Precipitation ≥1 mm |
| 2024-05-28 | 266 | 125 | 0 | 0.0 | False | 0.0 | False | 2024 | 5 | 2024-05 | Tuesday | 2 | Dry |
| 2024-05-29 | 291 | 137 | 0 | 16.5 | False | 0.0 | False | 2024 | 5 | 2024-05 | Wednesday | 3 | Precipitation ≥1 mm |
| 2024-05-30 | 266 | 117 | 0 | 4.6 | False | 0.0 | False | 2024 | 5 | 2024-05 | Thursday | 4 | Precipitation ≥1 mm |
| 2024-05-31 | 289 | 131 | 0 | 0.0 | False | 0.0 | False | 2024 | 5 | 2024-05 | Friday | 5 | Dry |
| 2024-06-01 | 262 | 119 | 0 | 0.0 | False | 0.0 | False | 2024 | 6 | 2024-06 | Saturday | 6 | Dry |
| 2024-06-02 | 234 | 93 | 0 | 0.0 | False | 0.0 | False | 2024 | 6 | 2024-06 | Sunday | 7 | Dry |
| 2024-06-03 | 256 | 123 | 0 | 0.0 | True | 0.0 | False | 2024 | 6 | 2024-06 | Monday | 1 | Trace or under 1 mm |
| 2024-06-04 | 298 | 127 | 0 | 0.0 | False | 0.0 | False | 2024 | 6 | 2024-06 | Tuesday | 2 | Dry |
| 2024-06-05 | 259 | 113 | 0 | 0.0 | True | 0.0 | False | 2024 | 6 | 2024-06 | Wednesday | 3 | Trace or under 1 mm |
| 2024-06-06 | 279 | 119 | 0 | 19.6 | False | 0.0 | False | 2024 | 6 | 2024-06 | Thursday | 4 | Precipitation ≥1 mm |
| 2024-06-07 | 285 | 121 | 0 | 0.0 | False | 0.0 | False | 2024 | 6 | 2024-06 | Friday | 5 | Dry |
| 2024-06-08 | 282 | 135 | 0 | 0.0 | False | 0.0 | False | 2024 | 6 | 2024-06 | Saturday | 6 | Dry |
| 2024-06-09 | 256 | 108 | 0 | 0.0 | True | 0.0 | False | 2024 | 6 | 2024-06 | Sunday | 7 | Trace or under 1 mm |
| 2024-06-10 | 251 | 116 | 0 | 0.0 | False | 0.0 | False | 2024 | 6 | 2024-06 | Monday | 1 | Dry |
| 2024-06-11 | 257 | 124 | 0 | 0.0 | True | 0.0 | False | 2024 | 6 | 2024-06 | Tuesday | 2 | Trace or under 1 mm |
| 2024-06-12 | 249 | 110 | 0 | 0.0 | False | 0.0 | False | 2024 | 6 | 2024-06 | Wednesday | 3 | Dry |
| 2024-06-13 | 245 | 116 | 0 | 0.0 | False | 0.0 | False | 2024 | 6 | 2024-06 | Thursday | 4 | Dry |
| 2024-06-14 | 293 | 134 | 0 | 7.1 | False | 0.0 | False | 2024 | 6 | 2024-06 | Friday | 5 | Precipitation ≥1 mm |
| 2024-06-15 | 288 | 112 | 0 | 0.0 | False | 0.0 | False | 2024 | 6 | 2024-06 | Saturday | 6 | Dry |
| 2024-06-16 | 252 | 119 | 0 | 0.0 | False | 0.0 | False | 2024 | 6 | 2024-06 | Sunday | 7 | Dry |
| 2024-06-17 | 239 | 124 | 0 | 0.0 | False | 0.0 | False | 2024 | 6 | 2024-06 | Monday | 1 | Dry |
| 2024-06-18 | 265 | 128 | 0 | 0.0 | False | 0.0 | False | 2024 | 6 | 2024-06 | Tuesday | 2 | Dry |
| 2024-06-19 | 220 | 99 | 0 | 0.0 | False | 0.0 | False | 2024 | 6 | 2024-06 | Wednesday | 3 | Dry |
| 2024-06-20 | 312 | 130 | 0 | 0.0 | False | 0.0 | False | 2024 | 6 | 2024-06 | Thursday | 4 | Dry |
| 2024-06-21 | 303 | 122 | 0 | 0.0 | False | 0.0 | False | 2024 | 6 | 2024-06 | Friday | 5 | Dry |
| 2024-06-22 | 261 | 106 | 0 | 2.8 | False | 0.0 | False | 2024 | 6 | 2024-06 | Saturday | 6 | Precipitation ≥1 mm |
| 2024-06-23 | 252 | 108 | 0 | 0.0 | False | 0.0 | False | 2024 | 6 | 2024-06 | Sunday | 7 | Dry |
| 2024-06-24 | 281 | 125 | 0 | 0.0 | True | 0.0 | False | 2024 | 6 | 2024-06 | Monday | 1 | Trace or under 1 mm |
| 2024-06-25 | 249 | 103 | 0 | 0.0 | False | 0.0 | False | 2024 | 6 | 2024-06 | Tuesday | 2 | Dry |
| 2024-06-26 | 289 | 124 | 0 | 2.0 | False | 0.0 | False | 2024 | 6 | 2024-06 | Wednesday | 3 | Precipitation ≥1 mm |
| 2024-06-27 | 280 | 126 | 0 | 5.8 | False | 0.0 | False | 2024 | 6 | 2024-06 | Thursday | 4 | Precipitation ≥1 mm |
| 2024-06-28 | 309 | 141 | 0 | 0.0 | False | 0.0 | False | 2024 | 6 | 2024-06 | Friday | 5 | Dry |
| 2024-06-29 | 212 | 88 | 0 | 1.5 | False | 0.0 | False | 2024 | 6 | 2024-06 | Saturday | 6 | Precipitation ≥1 mm |
| 2024-06-30 | 249 | 113 | 0 | 4.6 | False | 0.0 | False | 2024 | 6 | 2024-06 | Sunday | 7 | Precipitation ≥1 mm |
| 2024-07-01 | 247 | 100 | 0 | 0.0 | False | 0.0 | False | 2024 | 7 | 2024-07 | Monday | 1 | Dry |
| 2024-07-02 | 252 | 128 | 0 | 0.0 | False | 0.0 | False | 2024 | 7 | 2024-07 | Tuesday | 2 | Dry |
| 2024-07-03 | 259 | 124 | 0 | 0.0 | False | 0.0 | False | 2024 | 7 | 2024-07 | Wednesday | 3 | Dry |
| 2024-07-04 | 203 | 93 | 0 | 1.0 | False | 0.0 | False | 2024 | 7 | 2024-07 | Thursday | 4 | Precipitation ≥1 mm |
| 2024-07-05 | 254 | 106 | 0 | 2.5 | False | 0.0 | False | 2024 | 7 | 2024-07 | Friday | 5 | Precipitation ≥1 mm |
| 2024-07-06 | 212 | 88 | 0 | 1.3 | False | 0.0 | False | 2024 | 7 | 2024-07 | Saturday | 6 | Precipitation ≥1 mm |
| 2024-07-07 | 201 | 84 | 0 | 0.0 | True | 0.0 | False | 2024 | 7 | 2024-07 | Sunday | 7 | Trace or under 1 mm |
| 2024-07-08 | 238 | 100 | 0 | 0.0 | False | 0.0 | False | 2024 | 7 | 2024-07 | Monday | 1 | Dry |
| 2024-07-09 | 259 | 122 | 0 | 0.0 | True | 0.0 | False | 2024 | 7 | 2024-07 | Tuesday | 2 | Trace or under 1 mm |
| 2024-07-10 | 241 | 121 | 0 | 0.0 | False | 0.0 | False | 2024 | 7 | 2024-07 | Wednesday | 3 | Dry |
| 2024-07-11 | 267 | 124 | 0 | 2.8 | False | 0.0 | False | 2024 | 7 | 2024-07 | Thursday | 4 | Precipitation ≥1 mm |
| 2024-07-12 | 247 | 103 | 0 | 1.5 | False | 0.0 | False | 2024 | 7 | 2024-07 | Friday | 5 | Precipitation ≥1 mm |
| 2024-07-13 | 255 | 115 | 0 | 52.3 | False | 0.0 | False | 2024 | 7 | 2024-07 | Saturday | 6 | Precipitation ≥1 mm |
| 2024-07-14 | 230 | 108 | 0 | 0.0 | False | 0.0 | False | 2024 | 7 | 2024-07 | Sunday | 7 | Dry |
| 2024-07-15 | 268 | 113 | 0 | 3.0 | False | 0.0 | False | 2024 | 7 | 2024-07 | Monday | 1 | Precipitation ≥1 mm |
| 2024-07-16 | 266 | 110 | 0 | 0.0 | True | 0.0 | False | 2024 | 7 | 2024-07 | Tuesday | 2 | Trace or under 1 mm |
| 2024-07-17 | 261 | 131 | 0 | 37.1 | False | 0.0 | False | 2024 | 7 | 2024-07 | Wednesday | 3 | Precipitation ≥1 mm |
| 2024-07-18 | 241 | 106 | 0 | 0.0 | True | 0.0 | False | 2024 | 7 | 2024-07 | Thursday | 4 | Trace or under 1 mm |
| 2024-07-19 | 240 | 110 | 0 | 0.0 | False | 0.0 | False | 2024 | 7 | 2024-07 | Friday | 5 | Dry |
| 2024-07-20 | 238 | 107 | 0 | 0.0 | False | 0.0 | False | 2024 | 7 | 2024-07 | Saturday | 6 | Dry |
| 2024-07-21 | 231 | 89 | 0 | 0.0 | True | 0.0 | False | 2024 | 7 | 2024-07 | Sunday | 7 | Trace or under 1 mm |
| 2024-07-22 | 222 | 100 | 0 | 0.3 | False | 0.0 | False | 2024 | 7 | 2024-07 | Monday | 1 | Trace or under 1 mm |
| 2024-07-23 | 226 | 109 | 0 | 2.8 | False | 0.0 | False | 2024 | 7 | 2024-07 | Tuesday | 2 | Precipitation ≥1 mm |
| 2024-07-24 | 194 | 96 | 0 | 0.0 | True | 0.0 | False | 2024 | 7 | 2024-07 | Wednesday | 3 | Trace or under 1 mm |
| 2024-07-25 | 253 | 116 | 0 | 0.0 | False | 0.0 | False | 2024 | 7 | 2024-07 | Thursday | 4 | Dry |
| 2024-07-26 | 274 | 129 | 0 | 0.0 | False | 0.0 | False | 2024 | 7 | 2024-07 | Friday | 5 | Dry |
| 2024-07-27 | 238 | 96 | 0 | 0.0 | False | 0.0 | False | 2024 | 7 | 2024-07 | Saturday | 6 | Dry |
| 2024-07-28 | 245 | 103 | 0 | 0.0 | False | 0.0 | False | 2024 | 7 | 2024-07 | Sunday | 7 | Dry |
| 2024-07-29 | 234 | 109 | 0 | 1.3 | False | 0.0 | False | 2024 | 7 | 2024-07 | Monday | 1 | Precipitation ≥1 mm |
| 2024-07-30 | 256 | 117 | 0 | 0.0 | False | 0.0 | False | 2024 | 7 | 2024-07 | Tuesday | 2 | Dry |
| 2024-07-31 | 244 | 109 | 0 | 0.8 | False | 0.0 | False | 2024 | 7 | 2024-07 | Wednesday | 3 | Trace or under 1 mm |
| 2024-08-01 | 249 | 114 | 0 | 0.0 | False | 0.0 | False | 2024 | 8 | 2024-08 | Thursday | 4 | Dry |
| 2024-08-02 | 264 | 115 | 0 | 13.2 | False | 0.0 | False | 2024 | 8 | 2024-08 | Friday | 5 | Precipitation ≥1 mm |
| 2024-08-03 | 276 | 118 | 0 | 18.5 | False | 0.0 | False | 2024 | 8 | 2024-08 | Saturday | 6 | Precipitation ≥1 mm |
| 2024-08-04 | 231 | 95 | 0 | 4.3 | False | 0.0 | False | 2024 | 8 | 2024-08 | Sunday | 7 | Precipitation ≥1 mm |
| 2024-08-05 | 220 | 101 | 0 | 0.0 | False | 0.0 | False | 2024 | 8 | 2024-08 | Monday | 1 | Dry |
| 2024-08-06 | 268 | 125 | 0 | 52.8 | False | 0.0 | False | 2024 | 8 | 2024-08 | Tuesday | 2 | Precipitation ≥1 mm |
| 2024-08-07 | 224 | 100 | 0 | 3.3 | False | 0.0 | False | 2024 | 8 | 2024-08 | Wednesday | 3 | Precipitation ≥1 mm |
| 2024-08-08 | 235 | 117 | 0 | 9.1 | False | 0.0 | False | 2024 | 8 | 2024-08 | Thursday | 4 | Precipitation ≥1 mm |
| 2024-08-09 | 251 | 110 | 0 | 2.8 | False | 0.0 | False | 2024 | 8 | 2024-08 | Friday | 5 | Precipitation ≥1 mm |
| 2024-08-10 | 290 | 125 | 0 | 0.0 | False | 0.0 | False | 2024 | 8 | 2024-08 | Saturday | 6 | Dry |
| 2024-08-11 | 247 | 101 | 0 | 0.0 | False | 0.0 | False | 2024 | 8 | 2024-08 | Sunday | 7 | Dry |
| 2024-08-12 | 242 | 110 | 0 | 0.0 | True | 0.0 | False | 2024 | 8 | 2024-08 | Monday | 1 | Trace or under 1 mm |
| 2024-08-13 | 241 | 112 | 0 | 0.0 | False | 0.0 | False | 2024 | 8 | 2024-08 | Tuesday | 2 | Dry |
| 2024-08-14 | 247 | 115 | 0 | 0.0 | False | 0.0 | False | 2024 | 8 | 2024-08 | Wednesday | 3 | Dry |
| 2024-08-15 | 236 | 110 | 0 | 0.0 | False | 0.0 | False | 2024 | 8 | 2024-08 | Thursday | 4 | Dry |
| 2024-08-16 | 285 | 131 | 0 | 0.0 | False | 0.0 | False | 2024 | 8 | 2024-08 | Friday | 5 | Dry |
| 2024-08-17 | 232 | 108 | 0 | 1.0 | False | 0.0 | False | 2024 | 8 | 2024-08 | Saturday | 6 | Precipitation ≥1 mm |
| 2024-08-18 | 274 | 121 | 0 | 58.2 | False | 0.0 | False | 2024 | 8 | 2024-08 | Sunday | 7 | Precipitation ≥1 mm |
| 2024-08-19 | 233 | 105 | 0 | 6.4 | False | 0.0 | False | 2024 | 8 | 2024-08 | Monday | 1 | Precipitation ≥1 mm |
| 2024-08-20 | 247 | 106 | 0 | 0.0 | False | 0.0 | False | 2024 | 8 | 2024-08 | Tuesday | 2 | Dry |
| 2024-08-21 | 235 | 106 | 0 | 0.0 | True | 0.0 | False | 2024 | 8 | 2024-08 | Wednesday | 3 | Trace or under 1 mm |
| 2024-08-22 | 223 | 107 | 0 | 0.0 | False | 0.0 | False | 2024 | 8 | 2024-08 | Thursday | 4 | Dry |
| 2024-08-23 | 246 | 126 | 0 | 0.0 | False | 0.0 | False | 2024 | 8 | 2024-08 | Friday | 5 | Dry |
| 2024-08-24 | 237 | 115 | 0 | 0.0 | False | 0.0 | False | 2024 | 8 | 2024-08 | Saturday | 6 | Dry |
| 2024-08-25 | 235 | 93 | 0 | 0.0 | False | 0.0 | False | 2024 | 8 | 2024-08 | Sunday | 7 | Dry |
| 2024-08-26 | 235 | 107 | 0 | 1.0 | False | 0.0 | False | 2024 | 8 | 2024-08 | Monday | 1 | Precipitation ≥1 mm |
| 2024-08-27 | 229 | 104 | 0 | 0.0 | False | 0.0 | False | 2024 | 8 | 2024-08 | Tuesday | 2 | Dry |
| 2024-08-28 | 259 | 120 | 0 | 0.0 | True | 0.0 | False | 2024 | 8 | 2024-08 | Wednesday | 3 | Trace or under 1 mm |
| 2024-08-29 | 225 | 119 | 0 | 0.0 | True | 0.0 | False | 2024 | 8 | 2024-08 | Thursday | 4 | Trace or under 1 mm |
| 2024-08-30 | 285 | 125 | 0 | 7.6 | False | 0.0 | False | 2024 | 8 | 2024-08 | Friday | 5 | Precipitation ≥1 mm |
| 2024-08-31 | 239 | 98 | 0 | 0.0 | False | 0.0 | False | 2024 | 8 | 2024-08 | Saturday | 6 | Dry |
| 2024-09-01 | 239 | 94 | 0 | 0.0 | True | 0.0 | False | 2024 | 9 | 2024-09 | Sunday | 7 | Trace or under 1 mm |
| 2024-09-02 | 237 | 91 | 0 | 0.0 | False | 0.0 | False | 2024 | 9 | 2024-09 | Monday | 1 | Dry |
| 2024-09-03 | 233 | 108 | 0 | 0.0 | False | 0.0 | False | 2024 | 9 | 2024-09 | Tuesday | 2 | Dry |
| 2024-09-04 | 270 | 123 | 0 | 0.0 | False | 0.0 | False | 2024 | 9 | 2024-09 | Wednesday | 3 | Dry |
| 2024-09-05 | 282 | 127 | 0 | 0.0 | False | 0.0 | False | 2024 | 9 | 2024-09 | Thursday | 4 | Dry |
| 2024-09-06 | 260 | 113 | 0 | 0.0 | False | 0.0 | False | 2024 | 9 | 2024-09 | Friday | 5 | Dry |
| 2024-09-07 | 235 | 91 | 0 | 6.1 | False | 0.0 | False | 2024 | 9 | 2024-09 | Saturday | 6 | Precipitation ≥1 mm |
| 2024-09-08 | 217 | 100 | 0 | 0.0 | False | 0.0 | False | 2024 | 9 | 2024-09 | Sunday | 7 | Dry |
| 2024-09-09 | 291 | 137 | 0 | 0.0 | False | 0.0 | False | 2024 | 9 | 2024-09 | Monday | 1 | Dry |
| 2024-09-10 | 299 | 128 | 0 | 0.0 | False | 0.0 | False | 2024 | 9 | 2024-09 | Tuesday | 2 | Dry |
| 2024-09-11 | 292 | 141 | 0 | 0.0 | False | 0.0 | False | 2024 | 9 | 2024-09 | Wednesday | 3 | Dry |
| 2024-09-12 | 257 | 126 | 0 | 0.0 | False | 0.0 | False | 2024 | 9 | 2024-09 | Thursday | 4 | Dry |
| 2024-09-13 | 347 | 156 | 0 | 0.0 | False | 0.0 | False | 2024 | 9 | 2024-09 | Friday | 5 | Dry |
| 2024-09-14 | 285 | 151 | 0 | 0.0 | False | 0.0 | False | 2024 | 9 | 2024-09 | Saturday | 6 | Dry |
| 2024-09-15 | 264 | 106 | 0 | 0.0 | False | 0.0 | False | 2024 | 9 | 2024-09 | Sunday | 7 | Dry |
| 2024-09-16 | 304 | 138 | 0 | 0.0 | False | 0.0 | False | 2024 | 9 | 2024-09 | Monday | 1 | Dry |
| 2024-09-17 | 245 | 105 | 0 | 0.0 | False | 0.0 | False | 2024 | 9 | 2024-09 | Tuesday | 2 | Dry |
| 2024-09-18 | 241 | 119 | 0 | 0.0 | False | 0.0 | False | 2024 | 9 | 2024-09 | Wednesday | 3 | Dry |
| 2024-09-19 | 282 | 123 | 0 | 0.0 | False | 0.0 | False | 2024 | 9 | 2024-09 | Thursday | 4 | Dry |
| 2024-09-20 | 265 | 134 | 0 | 0.0 | False | 0.0 | False | 2024 | 9 | 2024-09 | Friday | 5 | Dry |
| 2024-09-21 | 251 | 123 | 0 | 0.0 | False | 0.0 | False | 2024 | 9 | 2024-09 | Saturday | 6 | Dry |
| 2024-09-22 | 237 | 99 | 0 | 0.0 | False | 0.0 | False | 2024 | 9 | 2024-09 | Sunday | 7 | Dry |
| 2024-09-23 | 259 | 109 | 0 | 1.0 | False | 0.0 | False | 2024 | 9 | 2024-09 | Monday | 1 | Precipitation ≥1 mm |
| 2024-09-24 | 249 | 109 | 0 | 0.0 | True | 0.0 | False | 2024 | 9 | 2024-09 | Tuesday | 2 | Trace or under 1 mm |
| 2024-09-25 | 210 | 100 | 0 | 0.0 | False | 0.0 | False | 2024 | 9 | 2024-09 | Wednesday | 3 | Dry |
| 2024-09-26 | 255 | 115 | 0 | 2.0 | False | 0.0 | False | 2024 | 9 | 2024-09 | Thursday | 4 | Precipitation ≥1 mm |
| 2024-09-27 | 262 | 108 | 0 | 4.6 | False | 0.0 | False | 2024 | 9 | 2024-09 | Friday | 5 | Precipitation ≥1 mm |
| 2024-09-28 | 258 | 109 | 0 | 6.6 | False | 0.0 | False | 2024 | 9 | 2024-09 | Saturday | 6 | Precipitation ≥1 mm |
| 2024-09-29 | 268 | 129 | 0 | 19.8 | False | 0.0 | False | 2024 | 9 | 2024-09 | Sunday | 7 | Precipitation ≥1 mm |
| 2024-09-30 | 248 | 117 | 0 | 0.0 | False | 0.0 | False | 2024 | 9 | 2024-09 | Monday | 1 | Dry |
| 2024-10-01 | 230 | 96 | 0 | 0.0 | False | 0.0 | False | 2024 | 10 | 2024-10 | Tuesday | 2 | Dry |
| 2024-10-02 | 182 | 86 | 0 | 0.0 | False | 0.0 | False | 2024 | 10 | 2024-10 | Wednesday | 3 | Dry |
| 2024-10-03 | 213 | 97 | 0 | 0.0 | False | 0.0 | False | 2024 | 10 | 2024-10 | Thursday | 4 | Dry |
| 2024-10-04 | 244 | 129 | 0 | 0.0 | False | 0.0 | False | 2024 | 10 | 2024-10 | Friday | 5 | Dry |
| 2024-10-05 | 289 | 137 | 0 | 0.0 | False | 0.0 | False | 2024 | 10 | 2024-10 | Saturday | 6 | Dry |
| 2024-10-06 | 243 | 112 | 0 | 0.0 | False | 0.0 | False | 2024 | 10 | 2024-10 | Sunday | 7 | Dry |
| 2024-10-07 | 234 | 104 | 0 | 0.0 | False | 0.0 | False | 2024 | 10 | 2024-10 | Monday | 1 | Dry |
| 2024-10-08 | 252 | 133 | 0 | 0.0 | False | 0.0 | False | 2024 | 10 | 2024-10 | Tuesday | 2 | Dry |
| 2024-10-09 | 273 | 133 | 0 | 0.0 | True | 0.0 | False | 2024 | 10 | 2024-10 | Wednesday | 3 | Trace or under 1 mm |
| 2024-10-10 | 308 | 154 | 0 | 0.0 | False | 0.0 | False | 2024 | 10 | 2024-10 | Thursday | 4 | Dry |
| 2024-10-11 | 296 | 155 | 0 | 0.0 | False | 0.0 | False | 2024 | 10 | 2024-10 | Friday | 5 | Dry |
| 2024-10-12 | 237 | 107 | 0 | 0.0 | False | 0.0 | False | 2024 | 10 | 2024-10 | Saturday | 6 | Dry |
| 2024-10-13 | 215 | 87 | 0 | 0.0 | False | 0.0 | False | 2024 | 10 | 2024-10 | Sunday | 7 | Dry |
| 2024-10-14 | 202 | 95 | 0 | 0.0 | False | 0.0 | False | 2024 | 10 | 2024-10 | Monday | 1 | Dry |
| 2024-10-15 | 287 | 126 | 0 | 0.0 | False | 0.0 | False | 2024 | 10 | 2024-10 | Tuesday | 2 | Dry |
| 2024-10-16 | 298 | 134 | 0 | 0.0 | False | 0.0 | False | 2024 | 10 | 2024-10 | Wednesday | 3 | Dry |
| 2024-10-17 | 259 | 116 | 0 | 0.0 | False | 0.0 | False | 2024 | 10 | 2024-10 | Thursday | 4 | Dry |
| 2024-10-18 | 237 | 100 | 0 | 0.0 | False | 0.0 | False | 2024 | 10 | 2024-10 | Friday | 5 | Dry |
| 2024-10-19 | 242 | 113 | 0 | 0.0 | False | 0.0 | False | 2024 | 10 | 2024-10 | Saturday | 6 | Dry |
| 2024-10-20 | 239 | 86 | 0 | 0.0 | False | 0.0 | False | 2024 | 10 | 2024-10 | Sunday | 7 | Dry |
| 2024-10-21 | 256 | 119 | 0 | 0.0 | False | 0.0 | False | 2024 | 10 | 2024-10 | Monday | 1 | Dry |
| 2024-10-22 | 252 | 134 | 0 | 0.0 | False | 0.0 | False | 2024 | 10 | 2024-10 | Tuesday | 2 | Dry |
| 2024-10-23 | 262 | 131 | 0 | 0.0 | False | 0.0 | False | 2024 | 10 | 2024-10 | Wednesday | 3 | Dry |
| 2024-10-24 | 241 | 111 | 0 | 0.0 | True | 0.0 | False | 2024 | 10 | 2024-10 | Thursday | 4 | Trace or under 1 mm |
| 2024-10-25 | 278 | 138 | 0 | 0.0 | False | 0.0 | False | 2024 | 10 | 2024-10 | Friday | 5 | Dry |
| 2024-10-26 | 247 | 115 | 0 | 0.0 | False | 0.0 | False | 2024 | 10 | 2024-10 | Saturday | 6 | Dry |
| 2024-10-27 | 246 | 105 | 0 | 0.0 | False | 0.0 | False | 2024 | 10 | 2024-10 | Sunday | 7 | Dry |
| 2024-10-28 | 293 | 136 | 0 | 0.0 | False | 0.0 | False | 2024 | 10 | 2024-10 | Monday | 1 | Dry |
| 2024-10-29 | 243 | 108 | 0 | 0.3 | False | 0.0 | False | 2024 | 10 | 2024-10 | Tuesday | 2 | Trace or under 1 mm |
| 2024-10-30 | 210 | 92 | 0 | 0.0 | False | 0.0 | False | 2024 | 10 | 2024-10 | Wednesday | 3 | Dry |
| 2024-10-31 | 288 | 130 | 0 | 0.0 | False | 0.0 | False | 2024 | 10 | 2024-10 | Thursday | 4 | Dry |
| 2024-11-01 | 277 | 128 | 0 | 0.0 | True | 0.0 | False | 2024 | 11 | 2024-11 | Friday | 5 | Trace or under 1 mm |
| 2024-11-02 | 225 | 100 | 0 | 0.0 | False | 0.0 | False | 2024 | 11 | 2024-11 | Saturday | 6 | Dry |
| 2024-11-03 | 241 | 110 | 0 | 0.0 | False | 0.0 | False | 2024 | 11 | 2024-11 | Sunday | 7 | Dry |
| 2024-11-04 | 232 | 91 | 0 | 0.0 | False | 0.0 | False | 2024 | 11 | 2024-11 | Monday | 1 | Dry |
| 2024-11-05 | 218 | 110 | 0 | 0.0 | False | 0.0 | False | 2024 | 11 | 2024-11 | Tuesday | 2 | Dry |
| 2024-11-06 | 287 | 158 | 0 | 0.0 | False | 0.0 | False | 2024 | 11 | 2024-11 | Wednesday | 3 | Dry |
| 2024-11-07 | 230 | 109 | 0 | 0.0 | False | 0.0 | False | 2024 | 11 | 2024-11 | Thursday | 4 | Dry |
| 2024-11-08 | 283 | 127 | 0 | 0.0 | False | 0.0 | False | 2024 | 11 | 2024-11 | Friday | 5 | Dry |
| 2024-11-09 | 250 | 109 | 0 | 0.0 | False | 0.0 | False | 2024 | 11 | 2024-11 | Saturday | 6 | Dry |
| 2024-11-10 | 235 | 101 | 0 | 2.0 | False | 0.0 | False | 2024 | 11 | 2024-11 | Sunday | 7 | Precipitation ≥1 mm |
| 2024-11-11 | 200 | 82 | 0 | 2.5 | False | 0.0 | False | 2024 | 11 | 2024-11 | Monday | 1 | Precipitation ≥1 mm |
| 2024-11-12 | 263 | 119 | 0 | 0.0 | False | 0.0 | False | 2024 | 11 | 2024-11 | Tuesday | 2 | Dry |
| 2024-11-13 | 230 | 110 | 0 | 0.0 | False | 0.0 | False | 2024 | 11 | 2024-11 | Wednesday | 3 | Dry |
| 2024-11-14 | 235 | 95 | 0 | 0.0 | False | 0.0 | False | 2024 | 11 | 2024-11 | Thursday | 4 | Dry |
| 2024-11-15 | 259 | 115 | 0 | 0.0 | False | 0.0 | False | 2024 | 11 | 2024-11 | Friday | 5 | Dry |
| 2024-11-16 | 237 | 107 | 0 | 0.0 | False | 0.0 | False | 2024 | 11 | 2024-11 | Saturday | 6 | Dry |
| 2024-11-17 | 213 | 85 | 0 | 0.0 | False | 0.0 | False | 2024 | 11 | 2024-11 | Sunday | 7 | Dry |
| 2024-11-18 | 291 | 115 | 0 | 0.0 | False | 0.0 | False | 2024 | 11 | 2024-11 | Monday | 1 | Dry |
| 2024-11-19 | 255 | 132 | 0 | 0.0 | True | 0.0 | False | 2024 | 11 | 2024-11 | Tuesday | 2 | Trace or under 1 mm |
| 2024-11-20 | 251 | 123 | 0 | 0.0 | False | 0.0 | False | 2024 | 11 | 2024-11 | Wednesday | 3 | Dry |
| 2024-11-21 | 335 | 170 | 0 | 39.9 | False | 0.0 | False | 2024 | 11 | 2024-11 | Thursday | 4 | Precipitation ≥1 mm |
| 2024-11-22 | 327 | 167 | 0 | 13.5 | False | 0.0 | False | 2024 | 11 | 2024-11 | Friday | 5 | Precipitation ≥1 mm |
| 2024-11-23 | 225 | 79 | 0 | 0.5 | False | 0.0 | False | 2024 | 11 | 2024-11 | Saturday | 6 | Trace or under 1 mm |
| 2024-11-24 | 217 | 93 | 0 | 0.0 | True | 0.0 | False | 2024 | 11 | 2024-11 | Sunday | 7 | Trace or under 1 mm |
| 2024-11-25 | 232 | 96 | 0 | 0.0 | False | 0.0 | False | 2024 | 11 | 2024-11 | Monday | 1 | Dry |
| 2024-11-26 | 257 | 109 | 0 | 4.8 | False | 0.0 | False | 2024 | 11 | 2024-11 | Tuesday | 2 | Precipitation ≥1 mm |
| 2024-11-27 | 269 | 134 | 0 | 0.0 | False | 0.0 | False | 2024 | 11 | 2024-11 | Wednesday | 3 | Dry |
| 2024-11-28 | 206 | 86 | 0 | 21.8 | False | 0.0 | False | 2024 | 11 | 2024-11 | Thursday | 4 | Precipitation ≥1 mm |
| 2024-11-29 | 192 | 83 | 0 | 0.0 | True | 0.0 | False | 2024 | 11 | 2024-11 | Friday | 5 | Trace or under 1 mm |
| 2024-11-30 | 193 | 81 | 0 | 0.0 | False | 0.0 | False | 2024 | 11 | 2024-11 | Saturday | 6 | Dry |
| 2024-12-01 | 181 | 84 | 0 | 0.0 | False | 0.0 | False | 2024 | 12 | 2024-12 | Sunday | 7 | Dry |
| 2024-12-02 | 266 | 122 | 0 | 0.0 | False | 0.0 | False | 2024 | 12 | 2024-12 | Monday | 1 | Dry |
| 2024-12-03 | 258 | 119 | 0 | 0.0 | True | 0.0 | True | 2024 | 12 | 2024-12 | Tuesday | 2 | Snowfall |
| 2024-12-04 | 273 | 112 | 0 | 0.3 | False | 0.0 | True | 2024 | 12 | 2024-12 | Wednesday | 3 | Snowfall |
| 2024-12-05 | 263 | 114 | 0 | 2.3 | False | 0.0 | True | 2024 | 12 | 2024-12 | Thursday | 4 | Snowfall |
| 2024-12-06 | 264 | 120 | 0 | 0.0 | False | 0.0 | False | 2024 | 12 | 2024-12 | Friday | 5 | Dry |
| 2024-12-07 | 211 | 81 | 0 | 0.0 | False | 0.0 | False | 2024 | 12 | 2024-12 | Saturday | 6 | Dry |
| 2024-12-08 | 219 | 108 | 0 | 0.0 | False | 0.0 | False | 2024 | 12 | 2024-12 | Sunday | 7 | Dry |
| 2024-12-09 | 283 | 141 | 0 | 4.6 | False | 0.0 | False | 2024 | 12 | 2024-12 | Monday | 1 | Precipitation ≥1 mm |
| 2024-12-10 | 251 | 108 | 0 | 6.6 | False | 0.0 | False | 2024 | 12 | 2024-12 | Tuesday | 2 | Precipitation ≥1 mm |
| 2024-12-11 | 282 | 140 | 0 | 21.6 | False | 0.0 | False | 2024 | 12 | 2024-12 | Wednesday | 3 | Precipitation ≥1 mm |
| 2024-12-12 | 279 | 118 | 0 | 0.0 | False | 0.0 | False | 2024 | 12 | 2024-12 | Thursday | 4 | Dry |
| 2024-12-13 | 310 | 129 | 0 | 0.0 | False | 0.0 | False | 2024 | 12 | 2024-12 | Friday | 5 | Dry |
| 2024-12-14 | 234 | 92 | 0 | 0.0 | False | 0.0 | False | 2024 | 12 | 2024-12 | Saturday | 6 | Dry |
| 2024-12-15 | 212 | 74 | 0 | 1.5 | False | 0.0 | False | 2024 | 12 | 2024-12 | Sunday | 7 | Precipitation ≥1 mm |
| 2024-12-16 | 329 | 154 | 0 | 23.1 | False | 0.0 | False | 2024 | 12 | 2024-12 | Monday | 1 | Precipitation ≥1 mm |
| 2024-12-17 | 280 | 131 | 0 | 0.5 | False | 0.0 | False | 2024 | 12 | 2024-12 | Tuesday | 2 | Trace or under 1 mm |
| 2024-12-18 | 284 | 142 | 0 | 8.1 | False | 0.0 | False | 2024 | 12 | 2024-12 | Wednesday | 3 | Precipitation ≥1 mm |
| 2024-12-19 | 269 | 125 | 0 | 1.3 | False | 0.0 | False | 2024 | 12 | 2024-12 | Thursday | 4 | Precipitation ≥1 mm |
| 2024-12-20 | 265 | 128 | 0 | 1.0 | False | 0.0 | True | 2024 | 12 | 2024-12 | Friday | 5 | Snowfall |
| 2024-12-21 | 286 | 102 | 0 | 3.8 | False | 46.0 | False | 2024 | 12 | 2024-12 | Saturday | 6 | Snowfall |
| 2024-12-22 | 186 | 78 | 0 | 0.0 | False | 0.0 | False | 2024 | 12 | 2024-12 | Sunday | 7 | Dry |
| 2024-12-23 | 216 | 92 | 0 | 0.0 | False | 0.0 | False | 2024 | 12 | 2024-12 | Monday | 1 | Dry |
| 2024-12-24 | 217 | 84 | 0 | 2.5 | False | 25.0 | False | 2024 | 12 | 2024-12 | Tuesday | 2 | Snowfall |
| 2024-12-25 | 149 | 59 | 0 | 0.0 | False | 0.0 | False | 2024 | 12 | 2024-12 | Wednesday | 3 | Dry |
| 2024-12-26 | 217 | 111 | 0 | 0.0 | False | 0.0 | False | 2024 | 12 | 2024-12 | Thursday | 4 | Dry |
| 2024-12-27 | 210 | 81 | 0 | 0.0 | False | 0.0 | False | 2024 | 12 | 2024-12 | Friday | 5 | Dry |
| 2024-12-28 | 239 | 100 | 0 | 14.2 | False | 0.0 | False | 2024 | 12 | 2024-12 | Saturday | 6 | Precipitation ≥1 mm |
| 2024-12-29 | 211 | 84 | 0 | 4.1 | False | 0.0 | False | 2024 | 12 | 2024-12 | Sunday | 7 | Precipitation ≥1 mm |
| 2024-12-30 | 234 | 113 | 0 | 9.4 | False | 0.0 | False | 2024 | 12 | 2024-12 | Monday | 1 | Precipitation ≥1 mm |
| 2024-12-31 | 232 | 113 | 0 | 10.2 | False | 0.0 | False | 2024 | 12 | 2024-12 | Tuesday | 2 | Precipitation ≥1 mm |
