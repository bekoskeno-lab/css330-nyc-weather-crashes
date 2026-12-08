import csv
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "data" / "results"
OUTPUT = ROOT / "Results Tables.md"
TABLES = (
    ("Adjusted model estimates", "adjusted_effects.csv"),
    ("Yearly weather summary", "summary_by_year_and_weather.csv"),
    ("Weekday comparison", "weekday_pivot.csv"),
    ("Pearson correlation", "pearson_correlation.csv"),
    ("Data quality audit", "quality_audit.json"),
    ("Daily citywide data", "daily_citywide.csv"),
)


def load_table(name):
    path = RESULTS / name
    if path.suffix == ".json":
        audit = json.loads(path.read_text(encoding="utf-8"))
        rows = []
        for metric, value in audit.items():
            if isinstance(value, dict):
                rows.extend((f"{metric} / {key}", amount) for key, amount in value.items())
            else:
                rows.append((metric, value))
        return ["Metric", "Value"], rows
    with path.open(encoding="utf-8-sig", newline="") as source:
        headings, *rows = csv.reader(source)
    headings = [heading.replace("_", " ") if heading else "Variable" for heading in headings]
    return headings, rows


def display(value):
    value = str(value)
    whole, separator, fraction = value.partition(".")
    if separator and whole.lstrip("-").isdigit() and fraction.isdigit() and len(fraction) > 4:
        value = f"{float(value):.4f}".rstrip("0").rstrip(".")
    return value.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("|", "\\|") or "—"


def markdown_row(values):
    return "| " + " | ".join(display(value) for value in values) + " |"


def main():
    lines = [
        "# CSS 330 results",
        "",
        "New York City, 2022–2024. All source rows and columns are included. Values with more than four decimal places are rounded for display. An em dash marks a blank source cell.",
        "",
    ]
    lines.extend(f"- [{title}](#{title.lower().replace(' ', '-')})" for title, _ in TABLES)
    for title, filename in TABLES:
        headings, rows = load_table(filename)
        if any(len(row) != len(headings) for row in rows):
            raise ValueError(f"Unexpected row width in {filename}")
        lines.extend(["", f"## {title}", "", f"Source: `{filename}`. {len(rows):,} rows.", "",
                      markdown_row(headings), markdown_row(["---"] * len(headings))])
        lines.extend(markdown_row(row) for row in rows)
    OUTPUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Created {OUTPUT.name} with {len(TABLES)} tables.")


if __name__ == "__main__":
    main()
