"""Build the weekly share of US land area in drought since 2000 from the US Drought Monitor statistics service:
https://usdmdataservices.unl.edu/api/USStatistics/GetDroughtSeverityStatisticsByAreaPercent
(cumulative categories, statisticsType=1). Contiguous US and all of the US.
Writes data/drought.csv. Standard library only. Run: python3 scripts/build.py
"""
import csv
import io
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = ("https://usdmdataservices.unl.edu/api/USStatistics/GetDroughtSeverityStatisticsByAreaPercent"
       "?aoi=us&startdate=1/1/2000&enddate=12/31/{}&statisticsType=1")
AREAS = {"CONUS": "contiguous_us", "Total": "all_us"}
COLS = [("None", "no_drought_pct"), ("D0", "abnormally_dry_or_worse_pct"), ("D1", "moderate_drought_or_worse_pct"),
        ("D2", "severe_drought_or_worse_pct"), ("D3", "extreme_drought_or_worse_pct"), ("D4", "exceptional_drought_pct")]


def main():
    url = URL.format(date.today().year + 1)
    text = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=120).read().decode("utf-8-sig")
    rows = []
    for r in csv.DictReader(io.StringIO(text)):
        assert r["StatisticFormatID"] == "1" and r["AreaOfInterest"] in AREAS, r
        vals = [float(r[k]) for k, _ in COLS]
        assert all(vals[i] >= vals[i + 1] for i in range(1, 5)), r  # cumulative categories
        rows.append([r["ValidStart"], r["ValidEnd"], AREAS[r["AreaOfInterest"]]] + [f"{v:.2f}" for v in vals])
    rows.sort(key=lambda r: (r[0], r[2] != "contiguous_us"))
    assert rows[0][0].startswith("2000-01") and len(rows) > 2700, (rows[0], len(rows))
    with open(ROOT / "data" / "drought.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["week_start", "week_end", "area"] + [c for _, c in COLS])
        w.writerows(rows)
    print(f"{len(rows)} rows, {rows[0][0]} to {rows[-1][0]}")


if __name__ == "__main__":
    main()
