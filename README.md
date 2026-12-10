# Log & Cost Analyzer

A Python command-line tool that analyzes an application log and a cloud billing export. It counts ERROR and WARNING entries per service and totals cost against budget for each team, flagging teams that are over budget.

## Features

- Parses `app.log` into dictionaries and skips malformed lines (and reports how many)
- Counts ERROR and WARNING entries per service
- Totals cost and budget per team and flags over-budget teams
- Prints results as tables with `tabulate`
- Writes `report.json` and `report.csv`
- Exits with status 1 and a clear message if an input file is missing

## Project structure

```
log-cost-analyzer/
├── parsers.py        # reads the log and CSV files
├── report.py         # counts, totals and writes reports
├── main.py           # command-line entry point
├── app.log           # sample log
├── billing.csv       # sample billing data
└── requirements.txt  # tabulate
```

## How to run

1. Make sure Python 3.10 or newer is installed.
2. Create and activate a virtual environment:
   ```
   python3 -m venv .venv
   source .venv/bin/activate
   ```
3. Install the dependency:
   ```
   pip install -r requirements.txt
   ```
4. Run the analyzer:
   ```
   python main.py app.log billing.csv
   ```

## Output

- Tables printed in the terminal
- `report.json` with log counts, billing summary and skipped-line count
- `report.csv` with the billing summary per team