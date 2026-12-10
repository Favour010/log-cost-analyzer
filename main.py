import os
import sys

from tabulate import tabulate

from parsers import parse_log, parse_billing
from report import count_levels, summarize_billing, write_json, write_csv


def main():
    if len(sys.argv) != 3:
        print("Usage: python main.py app.log billing.csv")
        sys.exit(1)

    log_path = sys.argv[1]
    billing_path = sys.argv[2]

    for path in (log_path, billing_path):
        if not os.path.exists(path):
            print(f"Error: file not found: {path}")
            sys.exit(1)

    entries, skipped = parse_log(log_path)
    level_counts = count_levels(entries)
    billing_summary = summarize_billing(parse_billing(billing_path))

    log_table = [
        [service, counts["ERROR"], counts["WARNING"]]
        for service, counts in level_counts.items()
    ]
    print(tabulate(log_table, headers=["Service", "ERROR", "WARNING"]))
    print()

    billing_table = [
        [b["team"], f"{b['total_cost']:.2f}", f"{b['total_budget']:.2f}", b["over_budget"]]
        for b in billing_summary
    ]
    print(tabulate(
        billing_table,
        headers=["Team", "Total cost", "Total budget", "Over budget?"],
        disable_numparse=True,
    ))
    print()
    print(f"Malformed log lines skipped: {skipped}")

    write_json("report.json", level_counts, billing_summary, skipped)
    write_csv("report.csv", billing_summary)
    print("Reports saved to report.json and report.csv")


if __name__ == "__main__":
    main()