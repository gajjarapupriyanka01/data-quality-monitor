# Data Quality and Freshness Monitor (Python + SQLite)

A personal practice project built with **made-up data**. It contains no company code or data. Built with AI assistance.

## What it does
Loads daily revenue files into SQLite, moves duplicate, negative and missing values to a `rejected_rows` table with a reason, and prints an alert when the latest data is more than one day old.

## Flow
```mermaid
flowchart LR
  A[Daily CSV files] --> B[Validate] --> C[(revenue)]
  B --> D[(rejected_rows)]
  C --> E[Freshness check]
```

## Run it
```bash
pip install -r requirements.txt
python generate_data.py
python pipeline.py
```
The sample data ends on 2026-12-14, so the stale-data alert is expected.

## Limitations
It reloads everything on each run, alerts only print to the screen, and there is no scheduler. A source missing for one day is not detected.
