#!/usr/bin/env python3
"""Refresh live-chart data files from FRED. Run from the repo root."""
import csv, io, json, urllib.request, datetime

def fetch(series):
    url = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={series}"
    raw = urllib.request.urlopen(url, timeout=60).read().decode()
    return [[d, float(v)] for d, v in list(csv.reader(io.StringIO(raw)))[1:] if v not in ("", ".")]

def save(path, series, source, rows):
    json.dump({"series": series, "source": source, "data": rows}, open(path, "w"), separators=(",", ":"))
    print(path, len(rows), rows[-1])

# 10-year Treasury yield, daily (keep ~5.5 years)
cut = (datetime.date.today() - datetime.timedelta(days=int(365 * 5.5))).isoformat()
save("data/dgs10.json", "DGS10", "Federal Reserve via FRED", [r for r in fetch("DGS10") if r[0] >= cut])
# 30-year fixed mortgage rate, weekly, Freddie Mac PMMS (full history since 1971)
save("data/mortgage30.json", "MORTGAGE30US", "Freddie Mac PMMS via FRED", fetch("MORTGAGE30US"))
