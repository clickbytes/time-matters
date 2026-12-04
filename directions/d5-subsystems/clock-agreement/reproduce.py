"""Reproduce the primary #17 path, phase and rank diagnostics."""

import argparse
import csv
from pathlib import Path

from hrcm.clock_agreement import quantum_rows, rank_rows, rotor_rows

KEYS = {
    "rotor": ("kind", "pattern", "epsilon", "t", "clock_i", "clock_j"),
    "quantum": ("variant", "lambda", "reading", "probe"),
    "ranks": ("family", "variant", "reading", "mode"),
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
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    rotor, quantum = rotor_rows(), quantum_rows()
    for name, rows in (("rotor", rotor), ("quantum", quantum),
                       ("ranks", rank_rows(rotor, quantum))):
        write_rows(args.out, name, rows)
        print(f"{name}.csv: {len(rows)} rows", flush=True)


if __name__ == "__main__":
    main()
