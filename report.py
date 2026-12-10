import csv
import json

from parsers import parse_log, parse_billing


def count_levels(entries):
    """Count ERROR and WARNING entries for each service."""
    counts = {}
    for entry in entries:
        if entry["level"] in ("ERROR", "WARNING"):
            service = counts.setdefault(
                entry["service"], {"ERROR": 0, "WARNING": 0}
            )
            service[entry["level"]] += 1
    return counts


def summarize_billing(rows):
    """Total cost and budget for each team, and flag over-budget teams."""
    teams = {}
    for row in rows:
        team = teams.setdefault(row["team"], {"cost": 0.0, "budget": 0.0})
        team["cost"] += row["cost"]
        team["budget"] += row["budget"]

    summary = []
    for name, totals in teams.items():
        cost = round(totals["cost"], 2)
        budget = round(totals["budget"], 2)
        summary.append({
            "team": name,
            "total_cost": cost,
            "total_budget": budget,
            "over_budget": "Yes" if cost > budget else "No",
        })
    return summary


def write_json(path, level_counts, billing_summary, skipped):
    """Write the full report to a JSON file."""
    report = {
        "log_counts": level_counts,
        "billing": billing_summary,
        "malformed_lines_skipped": skipped,
    }
    with open(path, "w") as f:
        json.dump(report, f, indent=2)


def write_csv(path, billing_summary):
    """Write the billing summary to a CSV file."""
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["team", "total_cost", "total_budget", "over_budget"],
        )
        writer.writeheader()
        writer.writerows(billing_summary)