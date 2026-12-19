"""Clean an event signup CSV and produce two Excel-friendly reports."""
import csv
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def normalize(record):
    return {
        "name": " ".join((record["name"] or "").split()),
        "email": (record["email"] or "").strip().lower(),
        "event": " ".join((record["event"] or "").split()).title(),
    }


def check(record, seen):
    missing = [key for key, value in record.items() if not value]
    if missing:
        return "Missing " + ", ".join(missing)
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", record["email"]):
        return "Invalid email format"
    key = (record["email"], record["event"])
    if key in seen:
        return "Repeat registration"
    seen.add(key)
    return ""


def write_csv(filename, columns, records):
    with (ROOT / filename).open("w", newline="", encoding="utf-8-sig") as output:
        writer = csv.DictWriter(output, fieldnames=columns)
        writer.writeheader()
        writer.writerows(records)


def main(source):
    seen = set()
    records = []
    totals = Counter()
    with source.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not {"name", "email", "event"}.issubset(reader.fieldnames or []):
            raise ValueError("The CSV needs name, email and event columns.")
        for row_number, row in enumerate(reader, start=2):
            record = normalize(row)
            reason = check(record, seen)
            status = "Review" if reason else "Ready"
            totals[record["event"] or "Unspecified", status] += 1
            records.append(dict(row=row_number, **record, status=status, reason=reason))

    summary = []
    for event in sorted({event for event, status in totals}):
        ready = totals[event, "Ready"]
        review = totals[event, "Review"]
        summary.append(dict(event=event, ready=ready, review=review, total=ready + review))
    write_csv("registrations.csv", ["row", "name", "email", "event", "status", "reason"], records)
    write_csv("event_totals.csv", ["event", "ready", "review", "total"], summary)


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "signups.csv")
