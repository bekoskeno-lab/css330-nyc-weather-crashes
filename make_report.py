import json
from pathlib import Path

import pandas as pd
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph


ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "results"
OUTPUT = ROOT / "NYC Wet Days and Road Crashes - Final Report.pdf"
INK = colors.HexColor("#142740")
MUTED = colors.HexColor("#425675")
TEAL = colors.HexColor("#006B68")
GRAY = colors.HexColor("#889AAF")
LINE = colors.HexColor("#D6E0EA")
TINT = colors.HexColor("#EFF5F8")
WIDTH = 504
LEFT = 54
PLOT_LEFT = 137
PLOT_WIDTH = 420
WET = "Precipitation ≥1 mm"


def text(canvas, value, y, size=11, color=INK, bold=False, x=LEFT):
    canvas.setFillColor(color)
    canvas.setFont("Helvetica-Bold" if bold else "Helvetica", size)
    canvas.drawString(x, y, value)


def paragraph(canvas, value, y, size=11):
    style = ParagraphStyle("body", fontName="Helvetica", fontSize=size, leading=size * 1.44, textColor=INK)
    block = Paragraph(value, style)
    _, height = block.wrap(WIDTH, y)
    block.drawOn(canvas, LEFT, y - height)
    return y - height


def page(canvas, number, label, title):
    text(canvas, "CSS 330  /  FINAL PROJECT", 745, 10, TEAL, True)
    text(canvas, label, 711, 12, MUTED, True)
    text(canvas, title, 674, 28, INK, True)
    canvas.setStrokeColor(LINE)
    canvas.line(LEFT, 48, LEFT + WIDTH, 48)
    text(canvas, "NEW YORK CITY  /  2022–2024", 32, 9, MUTED)
    text(canvas, str(number), 32, 9, MUTED, x=LEFT + WIDTH - 7)


def bar_chart(canvas, pivot, y):
    text(canvas, "Mean daily crashes by weekday", y, 15, INK, True)
    text(canvas, "Police-reported crashes per day, 2022–2024", y - 21, 10, MUTED)
    for x, color, label in ((LEFT, GRAY, "Dry"), (LEFT + 81, TEAL, "Precipitation ≥1 mm")):
        canvas.setFillColor(color)
        canvas.rect(x, y - 47, 11, 9, fill=1, stroke=0)
        text(canvas, label, y - 47, 10, MUTED, x=x + 17)
    top, bottom = y - 65, y - 323
    limit = int(pivot[["Dry", WET]].max().max() // 100 + 1) * 100
    for tick in range(0, limit + 1, 100):
        x = PLOT_LEFT + PLOT_WIDTH * tick / limit
        canvas.setStrokeColor(LINE)
        canvas.line(x, top, x, bottom)
        text(canvas, str(tick), bottom - 14, 9, MUTED, x=x - 7)
    for index, row in enumerate(pivot.itertuples(index=False, name=None)):
        _, weekday, dry_average, wet_average = row
        baseline = top - 19 - index * 36
        text(canvas, weekday, baseline - 3, 10, MUTED)
        for dy, color, mean in ((2, GRAY, dry_average), (-10, TEAL, wet_average)):
            canvas.setFillColor(color)
            canvas.rect(PLOT_LEFT, baseline + dy, PLOT_WIDTH * mean / limit, 9, fill=1, stroke=0)


def effect_table(canvas, effects, y):
    headers = ("Scenario", "All crashes / day", "Injury crashes / day")
    columns = (LEFT + 9, LEFT + 209, LEFT + 359)
    canvas.setFillColor(TINT)
    canvas.rect(LEFT, y - 25, WIDTH, 25, fill=1, stroke=0)
    for x, label in zip(columns, headers):
        text(canvas, label, y - 16, 10, INK, True, x)
    rows = [(1.0, "Primary", "Primary (≥1 mm)"),
            (0.1, "Threshold sensitivity", "Lower threshold (≥0.1 mm)"),
            (5.0, "Threshold sensitivity", "Higher threshold (≥5 mm)")]
    rows += [(1.0, f"Exclude {year}", f"Exclude {year}") for year in (2022, 2023, 2024)]
    for index, (threshold, scenario, label) in enumerate(rows, start=1):
        row_y = y - index * 25
        sample = effects[(effects["threshold_mm"].eq(threshold)) & effects["scenario"].eq(scenario)].set_index("outcome")
        values = [label]
        for outcome in ("crashes", "injury_crashes"):
            row = sample.loc[outcome]
            values.append(f"{row.difference_per_day:+.1f} [{row.ci95_low:+.1f}, {row.ci95_high:+.1f}]")
        for x, value in zip(columns, values):
            text(canvas, value, row_y - 16, 10, INK, index == 1, x)
        canvas.setStrokeColor(LINE)
        canvas.line(LEFT, row_y - 25, LEFT + WIDTH, row_y - 25)


def main():
    daily = pd.read_csv(DATA / "daily_citywide.csv")
    audit = json.loads((DATA / "quality_audit.json").read_text())
    pivot = pd.read_csv(DATA / "weekday_pivot.csv")[["weekday_order", "weekday", "Dry", WET]]
    effects = pd.read_csv(DATA / "adjusted_effects.csv")
    correlation = pd.read_csv(DATA / "pearson_correlation.csv", index_col=0).loc["precipitation_mm", "crashes"]
    means = daily.groupby("weather_group")["crashes"].mean()
    primary = effects[effects["scenario"].eq("Primary")].set_index("outcome")
    all_crashes, injury = primary.loc["crashes"], primary.loc["injury_crashes"]
    canvas = Canvas(str(OUTPUT), pagesize=letter)
    canvas.setTitle("Wet days and road crashes in New York City")
    canvas.setSubject("CSS 330 final project")

    page(canvas, 1, "Research question", "Wet days and road crashes")
    paragraph(canvas, "<b>For NYC Department of Transportation road-safety planning staff.</b> "
              "During 2022–2024, did New York City record a different number of crashes on wet, "
              "non-snow days than on comparable dry days? The analysis also examines whether "
              "the pattern holds for collisions with a recorded injury.", 641)
    paragraph(canvas, f"Across all qualifying days, the city recorded <b>{means[WET]:.1f} crashes per wet day</b> "
              f"and <b>{means['Dry']:.1f} per dry day</b>. These averages pool across different weekdays and seasons.", 559)
    bar_chart(canvas, pivot, 493)
    paragraph(canvas, f"Among non-snow days with valid weather, the unadjusted Pearson correlation between "
              f"precipitation amount and crash counts was <b>r = {correlation:+.3f}</b>. The weekday chart "
              "compares group averages. The correlation uses precipitation as a continuous measurement.", 119, 10)
    canvas.showPage()

    page(canvas, 2, "Data and methods", "From source records to days")
    groups = audit["days_by_weather"]
    sections = [
        ("Sources and scope",
         f"The NYPD collision extract contains {audit['raw_collision_rows']:,} source rows. NOAA supplied "
         f"{audit['raw_weather_rows']:,} daily Central Park weather observations in millimeters. Both were "
         "retrieved on 28 November 2026. The analysis uses all three complete calendar years."),
        ("Cleaning and joining",
         f"The audit found {audit['exact_duplicates_removed']:,} exact duplicate collision rows and "
         f"{audit['unknown_injury_records']:,} records with unknown injury status. The code checks event IDs "
         "and dates, converts injury counts, aggregates collision records by day, and validates a one-to-one "
         f"weather join. There were {audit['missing_weather_dates']:,} dates absent from the weather extract."),
        ("Weather groups",
         f"The calendar has {groups.get('Dry', 0)} dry days and {groups.get(WET, 0)} days with precipitation "
         f"of at least 1 mm and no recorded snowfall or trace snowfall. The primary comparison excludes "
         f"{groups.get('Snowfall', 0)} snow or trace-snow days, {groups.get('Trace or under 1 mm', 0)} "
         f"trace or low-precipitation days, and {groups.get('Missing weather', 0)} days with invalid or "
         "missing weather measurements. Dry days have zero precipitation with no trace flag."),
        ("Adjusted comparison",
         "The model compares observations within the same year-month and weekday, such as Mondays in "
         "April 2023. Only groups with both wet and dry days identify the difference. We use a linear "
         "model with one intercept per calendar group and compute approximate 95% intervals from standard "
         "errors clustered by year-month. Injury estimates use only dates with complete injury reporting."),
    ]
    y = 627
    for heading, explanation in sections:
        text(canvas, heading, y, 14, INK, True)
        y = paragraph(canvas, explanation, y - 12) - 29
    text(canvas, "Why compare dates within a calendar group?", y, 14, INK, True)
    annual = daily[daily["weather_group"].eq("Dry")].groupby("year")["crashes"].mean()
    paragraph(canvas, f"The dry-day average fell from {annual.loc[2022]:.1f} crashes in 2022 to "
              f"{annual.loc[2024]:.1f} in 2024. Crash counts also varied by weekday. Comparing the same "
              "weekday within a single month and year accounts for these calendar differences.", y - 12)
    canvas.showPage()

    page(canvas, 3, "Results and interpretation", "The adjusted comparison")
    paragraph(canvas, f"The main estimate was <b>{all_crashes.difference_per_day:+.1f} reported crashes per day</b> "
              f"across {int(all_crashes.matched_days)} comparable dates. The estimated difference in crashes "
              f"with a recorded injury was <b>{injury.difference_per_day:+.1f} per day</b> across "
              f"{int(injury.matched_days)} comparable dates.", 639)
    effect_table(canvas, effects, 566)
    text(canvas, "Each cell shows the adjusted wet-minus-dry difference and its approximate 95% interval.", 371, 9, MUTED)
    y = paragraph(canvas, "The estimates stayed positive when each year was omitted in turn. They were larger "
                  "at the 5 mm threshold, where fewer days qualified. Every interval includes zero, so the "
                  "data leave the size and direction of the association uncertain.", 353)
    text(canvas, "What the city can take from this", y - 24, 14, INK, True)
    y = paragraph(canvas, "Use the historical pattern to frame a follow-up workload analysis by time of day. "
                  "Add traffic volumes and more weather stations before using the results to assess risk "
                  "per trip or to change staffing. Weather at Central Park can differ from conditions elsewhere, "
              "and daily totals can include both precipitation and crashes that occurred at different times. "
              "The Tableau workbook supports descriptive exploration by year, weekday and weather group.", y - 38)
    text(canvas, "Sources", y - 28, 14, INK, True)
    paragraph(canvas, '<link href="https://data.cityofnewyork.us/Public-Safety/Motor-Vehicle-Collisions-Crashes/h9gi-nx95/data_preview" color="#006B68">NYC Open Data / NYPD, Motor Vehicle Collisions - Crashes</link><br/>'
              '<link href="https://www.nyc.gov/opendata/get-started/FAQs" color="#006B68">NYC Open Data reuse FAQ</link><br/>'
              '<link href="https://doi.org/10.7289/V5D21VHZ" color="#006B68">NOAA NCEI, Global Historical Climatology Network Daily, station USW00094728</link><br/>'
              '<link href="https://www.noaa.gov/office-education/outreach-communication/faq" color="#006B68">NOAA data reuse information</link>', y - 42, 10)
    canvas.showPage()
    canvas.save()


if __name__ == "__main__":
    main()
