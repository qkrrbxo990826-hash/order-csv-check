"""Validate normalized order exports locally; report record numbers, not values.

Usage: python3 check_orders.py orders.csv
Input: UTF-8 CSV with order_id,line_id,currency,amount headers.
Exit codes: 0 clean; 1 row errors; 2 invalid header or unreadable input.
"""
import argparse
import csv
from decimal import Decimal, InvalidOperation
import json
from pathlib import Path
import re
import sys

REQUIRED = {"order_id", "line_id", "currency", "amount"}


def check(source):
    reader = csv.DictReader(source, strict=True)
    fields = reader.fieldnames or []
    if len(fields) != len(set(fields)) or not REQUIRED.issubset(fields):
        raise ValueError("Expected unique headers including: " + ", ".join(sorted(REQUIRED)))
    seen, errors = set(), []
    for record, row in enumerate(reader, 1):
        if None in row or any(value is None for value in row.values()):
            errors.append({"record": record, "error": "inconsistent_column_count"})
            continue
        key = row["order_id"].strip(), row["line_id"].strip()
        if not all(key):
            errors.append({"record": record, "error": "missing_id"})
        elif key in seen:
            errors.append({"record": record, "error": "duplicate_order_line"})
        else:
            seen.add(key)
        if not re.fullmatch(r"[A-Z]{3}", row["currency"].strip()):
            errors.append({"record": record, "error": "invalid_currency_format"})
        raw = row["amount"].strip()
        try:
            valid = bool(re.fullmatch(r"-?[0-9]+(?:\.[0-9]+)?", raw)) and Decimal(raw).is_finite()
        except InvalidOperation:
            valid = False
        if not valid:
            errors.append({"record": record, "error": "invalid_amount"})
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path)
    args = parser.parse_args()
    try:
        with args.csv_file.open(encoding="utf-8-sig", newline="") as source:
            errors = check(source)
    except (OSError, UnicodeError, csv.Error):
        print("Could not read the file as UTF-8 CSV.", file=sys.stderr)
        return 2
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    print(json.dumps({"errors": errors}, indent=2))
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
