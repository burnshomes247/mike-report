#!/usr/bin/env python3
"""Refresh draft/data/dgs10.json from FRED (10-year Treasury yield, daily). Keeps ~5.5 years."""
import csv, io, json, urllib.request, datetime
url = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=DGS10"
raw = urllib.request.urlopen(url, timeout=60).read().decode()
cut = (datetime.date.today() - datetime.timedelta(days=int(365*5.5))).isoformat()
rows = [[d, float(v)] for d, v in list(csv.reader(io.StringIO(raw)))[1:] if v not in ("", ".") and d >= cut]
json.dump({"series": "DGS10", "source": "Federal Reserve via FRED", "data": rows}, open("draft/data/dgs10.json", "w"), separators=(",", ":"))
print(len(rows), rows[-1])
