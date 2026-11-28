import csv
import io
import os
from pathlib import Path
import time
from urllib.error import URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


RAW = Path(__file__).resolve().parent / "data" / "raw"
NYC = "https://data.cityofnewyork.us/resource/h9gi-nx95.csv"
NOAA = "https://www.ncei.noaa.gov/access/services/data/v1"
YEARS = (2022, 2023, 2024)


def fetch(base, params):
    request = Request(f"{base}?{urlencode(params)}", headers={"User-Agent": "CSS330-course-project/1.0"})
    for attempt in range(3):
        try:
            with urlopen(request, timeout=90) as response:
                return response.read()
        except (URLError, TimeoutError):
            if attempt == 2:
                raise
            time.sleep(2 ** attempt)


def rows(payload):
    return csv.DictReader(io.StringIO(payload.decode("utf-8-sig"), newline=""))


def save(name, payload):
    destination = RAW / name
    temporary = destination.with_suffix(".tmp")
    temporary.write_bytes(payload)
    os.replace(temporary, destination)


def main():
    RAW.mkdir(parents=True, exist_ok=True)
    weather = fetch(NOAA, {
        "dataset": "daily-summaries", "stations": "USW00094728",
        "startDate": "2022-01-01", "endDate": "2024-12-31",
        "dataTypes": "PRCP,SNOW", "format": "csv", "units": "metric",
        "includeAttributes": "true",
    })
    if not {"STATION", "DATE", "PRCP", "SNOW", "PRCP_ATTRIBUTES", "SNOW_ATTRIBUTES"}.issubset(rows(weather).fieldnames or []):
        raise ValueError("Unexpected NOAA columns")
    save("central_park.csv", weather)
    print(f"NOAA: {sum(1 for _ in rows(weather)):,} daily records", flush=True)

    for year in YEARS:
        where = f"crash_date >= '{year}-01-01T00:00:00' AND crash_date < '{year + 1}-01-01T00:00:00'"
        expected = int(next(rows(fetch(NYC, {"$select": "count(*) AS row_count", "$where": where})))["row_count"])
        pages = []
        received = 0
        while received < expected:
            payload = fetch(NYC, {
                "$select": "collision_id,crash_date,number_of_persons_injured",
                "$where": where, "$order": "collision_id", "$limit": 50000, "$offset": received,
            })
            page_count = sum(1 for _ in rows(payload))
            if page_count == 0:
                raise ValueError(f"{year}: collision pagination ended at row {received:,}")
            pages.append(payload if not pages else payload.split(b"\n", 1)[1])
            received += page_count
        if received != expected:
            raise ValueError(f"{year}: NYC returned {received:,} rows, expected {expected:,}")
        save(f"collisions_{year}.csv", b"\n".join(page.rstrip(b"\r\n") for page in pages) + b"\n")
        print(f"NYC {year}: {received:,} collision records", flush=True)


if __name__ == "__main__":
    main()
