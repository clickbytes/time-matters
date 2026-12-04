"""Reproduce the primary #8 calibration, records and conditional channels."""

import argparse
import csv
from pathlib import Path

from hrcm.record_persistence import run_study

KEYS = {
    "calibration": ("aux", "reading", "family", "register"),
    "records": ("source", "aux", "copy", "mode", "g", "t", "reading", "family"),
    "channels": ("aux", "copy", "mode", "g", "t", "reading", "family", "register"),
}


def write_rows(destination, name, rows):
    keys = KEYS[name]
    fields = (*keys, *sorted({key for row in rows for key in row} - set(keys)))
    with (destination / f"{name}.csv").open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    for name, rows in zip(("calibration", "records", "channels"), run_study(), strict=True):
        write_rows(args.out, name, rows)
        print(f"{name}.csv: {len(rows)} rows", flush=True)


if __name__ == "__main__":
    main()
