"""Check a CSV for blank required columns and duplicate rows.

Example:
    python validator.py customers.csv --required name,email
"""

import argparse
import csv
import sys
from pathlib import Path
from rules import DuplicateRowsRule, RequiredColumnsRule


def parse_args():
    """Read the file path and the list of required columns from the command line."""
    parser = argparse.ArgumentParser(
        description="Check a CSV for blank required values and duplicate rows."
    )
    # Positional: the caller must supply it, and it has no --flag.
    parser.add_argument("path", help="Path to the CSV file")
    # Required option: uses a --flag, and the caller must supply it.
    parser.add_argument(
        "--required",
        required=True,
        help="Comma-separated column names that must be non-blank",
    )
    return parser.parse_args()


def required_columns(raw):
    """Turn 'name, email' into ['name', 'email']."""
    return [name.strip() for name in raw.split(",") if name.strip()]


def main():
    args = parse_args()
    path = Path(args.path)
    columns = required_columns(args.required)

    if not path.is_file():
        print(f"error: file not found: {path}", file=sys.stderr)
        sys.exit(2)

    # utf-8-sig ignores a Windows byte-order mark at the start of the file.
    # newline="" lets the csv module handle Windows and Unix line endings.
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        header = reader.fieldnames or []

        missing = [name for name in columns if name not in header]
        if missing:
            for name in missing:
                print(f"error: missing required column: {name}", file=sys.stderr)
            sys.exit(2)
        rows = list(reader)

    rules = [
        RequiredColumnsRule(columns),
        DuplicateRowsRule(),
    ]
    problems = []
    for rule in rules:
        problems.extend(rule.check(rows, header))

    if problems:
        for problem in problems:
            print(problem)
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()