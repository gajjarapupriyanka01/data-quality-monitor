"""Creates made-up daily revenue files with some deliberate errors."""
import csv, random
from datetime import date, timedelta

random.seed(7)
for i in range(14):
    day = date(2026, 12, 1) + timedelta(i)
    rows = [[day, s, round(random.uniform(50, 500), 2)] for s in ("app", "web", "newsletter")]
    if i == 4:
        rows[0][2] = -20          # negative revenue
    if i == 8:
        rows[1][2] = ""           # missing value
    if i == 11:
        rows.append(rows[2])      # duplicate row
    with open(f"data/revenue_{day}.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["activity_date", "source", "revenue_usd"])
        w.writerows(rows)
