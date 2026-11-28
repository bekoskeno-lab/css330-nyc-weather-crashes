import json
from pathlib import Path

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parent
RAW = ROOT / "data" / "raw"
RESULTS = ROOT / "data" / "results"
YEARS = (2022, 2023, 2024)
OUTCOMES = ("crashes", "injury_crashes")
DATES = pd.date_range("2022-01-01", "2024-12-31", name="date")


def clean_collisions(audit):
    raw = pd.concat([
        pd.read_csv(RAW / f"collisions_{year}.csv", dtype="string", keep_default_na=False)
        for year in YEARS
    ], ignore_index=True)
    audit["raw_collision_rows"] = len(raw)
    collisions = raw.drop_duplicates().copy()
    audit["exact_duplicates_removed"] = len(raw) - len(collisions)
    collisions["collision_id"] = collisions["collision_id"].str.strip()
    if collisions["collision_id"].eq("").any() or collisions["collision_id"].duplicated().any():
        raise ValueError("Missing or conflicting collision IDs")

    collisions["date"] = pd.to_datetime(
        collisions["crash_date"], format="ISO8601", errors="coerce"
    ).dt.normalize()
    if not collisions["date"].isin(DATES).all():
        raise ValueError("Invalid or out-of-period collision date")
    injured = pd.to_numeric(collisions["number_of_persons_injured"], errors="coerce")
    injured = injured.where(injured.ge(0) & injured.mod(1).eq(0))
    collisions["injury_status_missing"] = injured.isna().astype(int)
    collisions["injury_reported"] = injured.gt(0).fillna(False).astype(int)
    audit["unknown_injury_records"] = int(collisions["injury_status_missing"].sum())
    daily = collisions.groupby("date").agg(
        crashes=("collision_id", "size"),
        injury_crashes=("injury_reported", "sum"),
        injury_status_missing=("injury_status_missing", "sum"),
    )
    if not daily.index.equals(DATES):
        raise ValueError("A calendar date has no collision rows. Verify source coverage before filling.")
    return daily


def clean_weather(audit):
    raw = pd.read_csv(RAW / "central_park.csv", dtype="string", keep_default_na=False)
    audit["raw_weather_rows"] = len(raw)
    if not raw["STATION"].eq("USW00094728").all():
        raise ValueError("Unexpected weather station")
    raw["date"] = pd.to_datetime(raw["DATE"], format="%Y-%m-%d", errors="raise")
    if raw["date"].duplicated().any() or not raw["date"].isin(DATES).all():
        raise ValueError("Duplicate or out-of-period weather date")
    weather = raw.set_index("date")
    cleaned = pd.DataFrame(index=weather.index)
    for field, output in (("PRCP", "precipitation_mm"), ("SNOW", "snowfall_mm")):
        amounts = pd.to_numeric(weather[field], errors="coerce")
        flags = weather[f"{field}_ATTRIBUTES"].str.split(",")
        measurement_flag = flags.str[0].fillna("")
        quality_flag = flags.str[1].fillna("")
        cleaned[output] = amounts.where(quality_flag.eq("") & amounts.ge(0)).astype(float)
        audit[f"{field.lower()}_quality_flagged_rows"] = int(quality_flag.ne("").sum())
        if field == "PRCP":
            cleaned["trace_precipitation"] = measurement_flag.eq("T")
        else:
            cleaned["trace_snowfall"] = measurement_flag.eq("T")
    return cleaned


def make_daily(audit):
    collisions = clean_collisions(audit)
    weather = clean_weather(audit)
    daily = collisions.join(weather, how="left", validate="one_to_one").reset_index()
    daily["year"] = daily["date"].dt.year
    daily["month"] = daily["date"].dt.month
    daily["year_month"] = daily["date"].dt.strftime("%Y-%m")
    daily["weekday"] = daily["date"].dt.day_name()
    daily["weekday_order"] = daily["date"].dt.dayofweek + 1
    snow = daily["snowfall_mm"].gt(0) | daily["trace_snowfall"].eq(True)
    missing = daily[["precipitation_mm", "snowfall_mm"]].isna().any(axis=1)
    dry = daily["precipitation_mm"].eq(0) & ~daily["trace_precipitation"].eq(True)
    wet = daily["precipitation_mm"].ge(1)
    daily["weather_group"] = np.select(
        [missing, snow, dry, wet],
        ["Missing weather", "Snowfall", "Dry", "Precipitation ≥1 mm"],
        default="Trace or under 1 mm",
    )
    audit["days_by_weather"] = daily["weather_group"].value_counts().to_dict()
    audit["missing_weather_dates"] = int((~daily["date"].isin(weather.index)).sum())
    return daily


def estimate_effect(data, outcome, threshold):
    sample = data.loc[
        data["weather_group"].isin(["Dry", "Trace or under 1 mm", "Precipitation ≥1 mm"])
        & (data["weather_group"].eq("Dry") | data["precipitation_mm"].ge(threshold))
    ].copy()
    if outcome == "injury_crashes":
        sample = sample[sample["injury_status_missing"].eq(0)].copy()
    sample["wet"] = sample["precipitation_mm"].ge(threshold).astype(int)
    groups = ["year_month", "weekday_order"]
    exposure_counts = sample.groupby(groups)["wet"].transform("nunique")
    sample = sample.loc[exposure_counts.eq(2)].copy()
    means = sample.groupby(groups)[["wet", outcome]].transform("mean")
    x = sample["wet"] - means["wet"]
    y = sample[outcome] - means[outcome]
    sum_x2 = float(x @ x)
    if not sum_x2:
        raise ValueError("No calendar strata contain both dry and wet days")
    effect = float(x @ y / sum_x2)
    residuals = y - effect * x
    scores = (x * residuals).groupby(sample["year_month"]).sum()
    n_clusters, n_days = len(scores), len(sample)
    n_parameters = sample[groups].drop_duplicates().shape[0] + 1
    if n_clusters < 2 or n_days <= n_parameters:
        raise ValueError("Insufficient residual degrees of freedom for clustered inference")
    correction = (n_clusters / (n_clusters - 1)) * ((n_days - 1) / (n_days - n_parameters))
    standard_error = np.sqrt(correction * float(scores @ scores)) / sum_x2
    return {
        "outcome": outcome,
        "threshold_mm": threshold,
        "difference_per_day": effect,
        "ci95_low": effect - 1.96 * standard_error,
        "ci95_high": effect + 1.96 * standard_error,
        "matched_days": n_days,
        "wet_days": int(sample["wet"].sum()),
        "dry_days": int(sample["wet"].eq(0).sum()),
        "matched_strata": n_parameters - 1,
        "month_clusters": n_clusters,
    }


def write_results(daily, audit):
    RESULTS.mkdir(parents=True, exist_ok=True)
    daily.to_csv(RESULTS / "daily_citywide.csv", index=False, encoding="utf-8-sig")
    comparable = daily[daily["weather_group"].isin(["Dry", "Precipitation ≥1 mm"])].copy()
    comparable["complete_injury_crashes"] = comparable["injury_crashes"].where(
        comparable["injury_status_missing"].eq(0)
    )
    summary = comparable.groupby(["year", "weather_group"]).agg(
        days=("date", "size"),
        crashes=("crashes", "sum"),
        mean_crashes=("crashes", "mean"),
        median_crashes=("crashes", "median"),
        sd_crashes=("crashes", "std"),
        mean_injury_crashes_on_complete_days=("complete_injury_crashes", "mean"),
    )
    summary.to_csv(RESULTS / "summary_by_year_and_weather.csv", encoding="utf-8-sig")
    comparable.pivot_table(
        index=["weekday_order", "weekday"], columns="weather_group", values="crashes",
        aggfunc="mean",
    ).to_csv(RESULTS / "weekday_pivot.csv", encoding="utf-8-sig")
    daily.loc[daily["weather_group"].isin(["Dry", "Precipitation ≥1 mm", "Trace or under 1 mm"]),
              ["precipitation_mm", "crashes"]].corr().to_csv(RESULTS / "pearson_correlation.csv")

    effects = []
    for outcome in OUTCOMES:
        for threshold in (0.1, 1.0, 5.0):
            effects.append({"scenario": "Primary" if threshold == 1 else "Threshold sensitivity",
                            **estimate_effect(daily, outcome, threshold)})
        for year in YEARS:
            effects.append({"scenario": f"Exclude {year}",
                            **estimate_effect(daily[daily["year"].ne(year)], outcome, 1.0)})
    pd.DataFrame(effects).to_csv(RESULTS / "adjusted_effects.csv", index=False)
    (RESULTS / "quality_audit.json").write_text(json.dumps(audit, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    audit = {}
    daily = make_daily(audit)
    write_results(daily, audit)
    print(json.dumps(audit, indent=2))
