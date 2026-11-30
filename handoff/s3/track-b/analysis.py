# Lake survey 2025: mean water temperature per site (Table 2 of the report).
# Run: python3 analysis.py

import csv

DATA = "/Users/jvisser/Documents/lake-survey/final_v3/data.csv"

rows = []
with open(DATA) as f:
    for r in csv.DictReader(f):
        rows.append(r)

temps = {}
for r in rows:
    t = float(r["temperature"])
    temps.setdefault(r["site"], []).append(t)

print("Table 2. Mean water temperature per site (deg C)")
print(f"{'site':<10}{'n':>4}{'mean':>8}")
alltemps = []
for site in sorted(temps):
    vals = temps[site]
    print(f"{site:<10}{len(vals):>4}{sum(vals) / len(vals):>8.2f}")
    alltemps += vals
print(f"{'all':<10}{len(alltemps):>4}{sum(alltemps) / len(alltemps):>8.2f}")
