import csv


def parse_log(path):
    """Read app.log. Return (entries, skipped)."""
    entries = []
    skipped = 0

    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                date, time, level, service, message = line.split(" ", 4)
            except ValueError:
                skipped += 1
                continue
            entries.append({
                "date": date,
                "time": time,
                "level": level,
                "service": service,
                "message": message,
            })

    return entries, skipped


def parse_billing(path):
    """Read billing.csv. Return a list of dictionaries."""
    rows = []
    with open(path) as f:
        for row in csv.DictReader(f):
            row["cost"] = float(row["cost"])
            row["budget"] = float(row["budget"])
            rows.append(row)
    return rows


if __name__ == "__main__":
    entries, skipped = parse_log("app.log")
    print(len(entries), skipped)