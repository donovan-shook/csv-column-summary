"""Count filled and blank cells in each column of a CSV."""

import argparse
import csv
import json
from pathlib import Path


def summarize(source):
    reader = csv.reader(source, strict=True)
    header = next(reader, [])
    if not header or any(not name.strip() for name in header):
        raise ValueError("the first row must have a name for each column")

    row_count = 0
    blank_counts = [0] * len(header)
    for row in reader:
        if not row:
            continue
        if len(row) != len(header):
            raise ValueError(
                f"expected {len(header)} fields in the record ending on "
                f"line {reader.line_num}, found {len(row)}"
            )
        row_count += 1
        for index, value in enumerate(row):
            if not value.strip():
                blank_counts[index] += 1

    return {
        "rows": row_count,
        "columns": [
            {"name": name, "filled": row_count - blanks, "blank": blanks}
            for name, blanks in zip(header, blank_counts)
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="UTF-8 CSV with a header row")
    args = parser.parse_args()
    try:
        with args.file.open(encoding="utf-8-sig", newline="") as source:
            summary = summarize(source)
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(1, f"Could not read CSV: {error}\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
