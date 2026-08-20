#!/usr/bin/env python3
"""Computer lab tracker for ICT teachers and lab assistants.

Keep a simple CSV inventory of workstations and their status.
Designed for school labs that already live in spreadsheets.

Examples:
    python lab_tracker.py list --file data/sample_inventory.csv
    python lab_tracker.py add PC-13 --location "Lab A" --status working
    python lab_tracker.py update PC-04 --status faulty --note "No display"
    python lab_tracker.py report --file data/sample_inventory.csv
"""

from __future__ import annotations

import argparse
import csv
import sys
from datetime import date
from pathlib import Path

STATUSES = ("working", "faulty", "maintenance")
FIELDS = ("id", "location", "status", "note", "updated")
DEFAULT_FILE = Path("lab_inventory.csv")


def load_rows(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def save_rows(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def find_machine(rows: list[dict[str, str]], machine_id: str) -> dict[str, str] | None:
    needle = machine_id.strip().upper()
    for row in rows:
        if row["id"].strip().upper() == needle:
            return row
    return None


def print_table(rows: list[dict[str, str]]) -> None:
    if not rows:
        print("No machines recorded yet.")
        return
    widths = {field: len(field) for field in FIELDS}
    for row in rows:
        for field in FIELDS:
            widths[field] = max(widths[field], len(row.get(field, "")))
    header = "  ".join(field.upper().ljust(widths[field]) for field in FIELDS)
    print(header)
    print("-" * len(header))
    for row in rows:
        print("  ".join(row.get(field, "").ljust(widths[field]) for field in FIELDS))


def cmd_list(path: Path) -> int:
    print_table(load_rows(path))
    return 0


def cmd_add(path: Path, machine_id: str, location: str, status: str, note: str) -> int:
    status = status.lower()
    if status not in STATUSES:
        print(f"Status must be one of: {', '.join(STATUSES)}", file=sys.stderr)
        return 1
    rows = load_rows(path)
    if find_machine(rows, machine_id):
        print(f"{machine_id} already exists. Use update instead.", file=sys.stderr)
        return 1
    rows.append(
        {
            "id": machine_id.strip().upper(),
            "location": location.strip(),
            "status": status,
            "note": note.strip(),
            "updated": date.today().isoformat(),
        }
    )
    save_rows(path, rows)
    print(f"Added {machine_id.strip().upper()} ({status}).")
    return 0


def cmd_update(path: Path, machine_id: str, status: str | None, note: str | None) -> int:
    rows = load_rows(path)
    row = find_machine(rows, machine_id)
    if row is None:
        print(f"{machine_id} was not found.", file=sys.stderr)
        return 1
    if status:
        status = status.lower()
        if status not in STATUSES:
            print(f"Status must be one of: {', '.join(STATUSES)}", file=sys.stderr)
            return 1
        row["status"] = status
    if note is not None:
        row["note"] = note.strip()
    row["updated"] = date.today().isoformat()
    save_rows(path, rows)
    print(f"Updated {row['id']} → {row['status']}.")
    return 0


def cmd_report(path: Path) -> int:
    rows = load_rows(path)
    if not rows:
        print("No machines recorded yet.")
        return 0
    counts = {status: 0 for status in STATUSES}
    for row in rows:
        counts[row["status"]] = counts.get(row["status"], 0) + 1
    total = len(rows)
    working = counts["working"]
    print(f"Lab report  ·  {path}")
    print(f"Date        ·  {date.today().isoformat()}")
    print()
    print(f"Total machines : {total}")
    print(f"Working        : {working}")
    print(f"Faulty         : {counts['faulty']}")
    print(f"Maintenance    : {counts['maintenance']}")
    if total:
        pct = 100 * working / total
        print(f"Availability   : {pct:.0f}%")
    faulty = [row for row in rows if row["status"] != "working"]
    if faulty:
        print()
        print("Needs attention")
        print_table(faulty)
    return 0


def file_parent() -> argparse.ArgumentParser:
    parent = argparse.ArgumentParser(add_help=False)
    parent.add_argument(
        "--file",
        type=Path,
        default=DEFAULT_FILE,
        help="CSV inventory file (default: lab_inventory.csv)",
    )
    return parent


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Track computer-lab workstations for an ICT classroom."
    )
    shared = file_parent()
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("list", parents=[shared], help="Show all machines")
    sub.add_parser("report", parents=[shared], help="Print a status summary")

    add = sub.add_parser("add", parents=[shared], help="Register a machine")
    add.add_argument("id", help="Asset tag, e.g. PC-01")
    add.add_argument("--location", default="Lab", help="Room or lab name")
    add.add_argument("--status", default="working", help="working | faulty | maintenance")
    add.add_argument("--note", default="", help="Optional remark")

    update = sub.add_parser("update", parents=[shared], help="Change status or note")
    update.add_argument("id", help="Asset tag, e.g. PC-01")
    update.add_argument("--status", help="working | faulty | maintenance")
    update.add_argument("--note", help="Replacement note")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    path: Path = args.file

    if args.command == "list":
        return cmd_list(path)
    if args.command == "report":
        return cmd_report(path)
    if args.command == "add":
        return cmd_add(path, args.id, args.location, args.status, args.note)
    if args.command == "update":
        return cmd_update(path, args.id, args.status, args.note)
    parser.error("Unknown command")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
