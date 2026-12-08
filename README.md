# Wet Days and Road Crashes in New York City

CSS 330 · From Raw Data to Data Story

**Audience:** NYC Department of Transportation road-safety planning staff.

**Question:** During 2022–2024, did New York City record a different daily number of police-reported crashes on wet, non-snow days than on comparable dry days? Do injury-involved crashes show the same pattern?

We chose this question because crash and weather records can be joined by date, and the two outcomes distinguish reporting workload from the number of incidents involving injury. Using three complete calendar years gives repeat observations across seasons and weekdays.

## Reproduce the analysis

Use Python 3.11 or later. Run these commands from this directory.

```text
python -m pip install -r requirements.txt
python analyze.py
python make_report.py
python show_results.py
```

The archive includes the raw API extracts used in the report. To fetch a fresh snapshot, run `python fetch_data.py` before the analysis. The collision source can revise historical records. Use the included snapshot to reproduce the report numbers.

## Sources and reuse

| Source | Extract | Access and citation |
| --- | --- | --- |
| NYC Open Data / New York City Police Department | Police-reported crash records, 2022–2024. The extract requests the collision ID, date and number of people injured. | [Dataset](https://data.cityofnewyork.us/Public-Safety/Motor-Vehicle-Collisions-Crashes/h9gi-nx95/data_preview) · [NYC Open Data reuse FAQ](https://www.nyc.gov/opendata/get-started/FAQs) |
| NOAA National Centers for Environmental Information | GHCN-Daily station USW00094728, NY City Central Park. Daily precipitation and snowfall in mm, with measurement and quality attributes. | [Station](https://www.ncei.noaa.gov/cdo-web/datasets/GHCND/stations/GHCND:USW00094728/detail) · [GHCN-Daily and citation guidance](https://www.ncei.noaa.gov/products/land-based-station/global-historical-climatology-network-daily) · [NOAA public-domain information](https://www.noaa.gov/office-education/outreach-communication/faq) |

Both extracts were retrieved on 28 November 2026. No addresses or person-level records were requested.

The NOAA extract is a subset of Menne et al. (2012), *Global Historical Climatology Network - Daily*, station USW00094728, 2022–2024, accessed 28 November 2026. [Dataset DOI](https://doi.org/10.7289/V5D21VHZ).

## Wrangling and analysis

1. Preserve the API fields in `data/raw/`. Check each collision extract against the API's year-level row count. Remove exact duplicates and reject missing or conflicting event IDs. Check dates and convert injury counts to numeric values.
2. Aggregate collisions to one row per date. Count injury-involved collisions as crashes with at least one recorded person injured. Count records with unknown injury status separately. The injury model uses only dates with complete injury reporting.
3. Parse NOAA weather attributes and exclude flagged measurements from the comparisons. Use all calendar dates for coverage checks, and join the two sources by date with a one-to-one check.
4. Define a dry day as 0 mm precipitation with no trace. The primary wet group starts at 1 mm. Omit snow and trace-snow days, days with missing weather, and days between the dry and wet definitions from the primary comparison.
5. Produce yearly weather summaries, a weekday pivot, and a descriptive Pearson correlation. For the adjusted analysis, compare dry and wet days within the same year-month and weekday. Fit a linear model with a fixed effect for each such calendar group and estimate approximate 95% intervals with standard errors clustered by year-month.
6. Refit at 0.1 and 5 mm and after excluding each year in turn. Use the sensitivity runs to test how much the result depends on the analysis choices.

The outcome is reported crashes per day. Traffic volume, distance driven, other weather, and holiday effects are unmeasured. A single weather station represents the city, and daily weather totals cannot establish conditions at the time and place of a crash. The model estimates an association within comparable calendar groups.

## Findings from this snapshot

The join covers 1,096 dates and 291,813 collision records. Daily means were 270.6 on wet days and 267.3 on dry days. On the 627 comparable dates used by the primary model, the adjusted estimate was +4.2 crashes per day (approximate 95% interval −2.8 to +11.1) and +2.5 injury-involved crashes per day (−2.2 to +7.3). Every sensitivity interval included zero. For the DOT audience, the pattern supports investigating traffic volume and time of day before making staffing decisions.

## Output files

| File in `data/results/` | Use |
| --- | --- |
| `daily_citywide.csv` | One row per date for Tableau or Power BI. Set `date` to Date and retain `weekday_order` for sorting. |
| `summary_by_year_and_weather.csv` | Number of days, crash counts, and mean, median and standard deviation. |
| `weekday_pivot.csv` | Average daily crashes by weekday and weather group. |
| `pearson_correlation.csv` | Unadjusted linear correlation between precipitation amount and crashes on non-snow days with valid weather. |
| `adjusted_effects.csv` | Model differences, intervals, number of days, and sensitivity runs. |
| `quality_audit.json` | Observed row counts, duplicates, unknown injury status, weather flags and weather group counts. |

## Presentation and Tableau dashboard

- [Presentation slides (PDF)](CSS330%20NYC%20Weather%20and%20Crashes%20-%20Presentation.pdf)
- [Final Tableau workbook](CSS330%20NYC%20Road%20Crashes%20-%20Final%20Overview.twbx)
- [Final report (PDF)](NYC%20Wet%20Days%20and%20Road%20Crashes%20-%20Final%20Report.pdf)
- [Results tables](Results%20Tables.md)

Open the Final Overview workbook in Tableau. The first dashboard compares daily crash distributions with a box plot and shows monthly trends and weekday averages. Its initial selection contains 608 dry and 278 wet days. Filter by year, weekday or weather group. The second dashboard shows precomputed adjusted estimates with 95% intervals for the primary comparison and five sensitivity checks.

On Windows, open this repository folder in VS Code, run `py -m venv .venv` and `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` once, then press **Ctrl+Shift+B** to rebuild the analysis, report and six tables.
