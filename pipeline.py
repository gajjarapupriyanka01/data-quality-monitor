"""Loads daily CSV files into SQLite, rejects bad rows and checks freshness."""
import sqlite3
import sys
from datetime import date
from pathlib import Path

import pandas as pd

KEY = ["activity_date", "source"]


def validate(df):
    """Split rows into (good, bad); bad rows carry a reason."""
    df = df.copy()
    df["revenue_usd"] = pd.to_numeric(df["revenue_usd"], errors="coerce")
    df["reason"] = None
    df.loc[df.duplicated(KEY), "reason"] = "duplicate"
    df.loc[df["revenue_usd"] < 0, "reason"] = "negative_revenue"
    df.loc[df["revenue_usd"].isna(), "reason"] = "missing_revenue"
    good = df[df["reason"].isna()].drop(columns="reason")
    return good, df[df["reason"].notna()]


def is_stale(latest, today, max_days=1):
    return (today - latest).days > max_days


def run(folder="data", db="revenue.db", today=None):
    files = sorted(Path(folder).glob("*.csv"))
    if not files:
        sys.exit("No input files. Run generate_data.py first.")
    raw = pd.concat([pd.read_csv(f) for f in files], ignore_index=True)
    good, bad = validate(raw)
    with sqlite3.connect(db) as con:
        # Full reload, so running twice never duplicates rows.
        good.to_sql("revenue", con, if_exists="replace", index=False)
        bad.to_sql("rejected_rows", con, if_exists="replace", index=False)
    latest = date.fromisoformat(good["activity_date"].max())
    print(f"Loaded {len(good)} rows, rejected {len(bad)}")
    if len(bad):
        print(bad[KEY + ["reason"]].to_string(index=False))
    if is_stale(latest, today or date.today()):
        print(f"ALERT: data is stale. Latest date is {latest}")


if __name__ == "__main__":
    run()
