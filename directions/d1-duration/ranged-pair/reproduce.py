"""Generate the primary sparse-ring table for the frozen #14 protocol."""

import argparse
import csv
from pathlib import Path
import runpy

from hrcm.ranged_pair import FRACTIONS, MOMENTA, compare_rings, solve_ring
from hrcm.ranged_pair_transfer import INV_LAMBDAS, RANGES, replication_row
from hrcm.ranged_pair_decision import decision_rows


def flatten_diagnostics(row):
    """Keep solver floats numeric so the standard replay tolerance applies."""
    for key, value in row.items():
        if key == "candidate_phases":
            # At most four Ritz phases at each of the frozen rest shifts.
            for i in range(4 * len(FRACTIONS)):
                yield f"candidate_phase_{i + 1:02d}", value[i] if i < len(value) else None
        elif key.endswith("_free_arcs"):
            for label, (lo, hi) in zip(("pp", "pm", "mp", "mm"), value, strict=True):
                yield f"{key}_{label}_lo", lo
                yield f"{key}_{label}_hi", hi
        else:
            yield key, value


def output_row(row):
    output = {"lambda" if key == "lambda_" else key: val for key, val in row.items()
              if key not in {"points", "vectors", "failures"}}
    for p in MOMENTA:
        for field, value in row["points"].get(p, {}).items():
            output[f"P{p:+g}_{field}"] = value
    return dict(flatten_diagnostics(output))


def fieldnames(rows):
    first = ("lambda", "R", "N", "status", "decision_reason")
    return [*first, *sorted({key for row in rows for key in row} - set(first))]


def primary(out):
    out.mkdir(parents=True, exist_ok=True)
    rows = []
    for inv in (1, 2, 4, 8, 16, 32):
        for radius in (8, 16):
            rings = []
            for n in (256 * inv, 512 * inv):
                print(f"A: lambda=1/{inv} R={radius} N={n} started", flush=True)
                ring = solve_ring(1 / inv, radius, n)
                rings.append(ring)
                print(f"A: lambda=1/{inv} R={radius} N={n} "
                      f"Q_exploratory={ring.get('Q_exploratory')} "
                      f"status={ring['status']}", flush=True)
            compare_rings(*rings)
            rows.extend(map(output_row, rings))
            with (out / "results.csv").open("w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=fieldnames(rows), lineterminator="\n")
                writer.writeheader()
                writer.writerows(rows)


def write_rows(path, rows):
    rows = list(rows)
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(dict.fromkeys(k for row in rows for k in row)),
                                lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    primary(args.out)
    # These methods were developed and sealed independently. This is only
    # the existing per-study replay entry point, after comparison was opened.
    print("B: independent transfer replication", flush=True)
    write_rows(args.out / "replication.csv", [replication_row(inv, radius)
               for radius in RANGES for inv in INV_LAMBDAS])
    print("C: independent continuum matching", flush=True)
    runpy.run_path(str(Path(__file__).with_name("continuum-reproduce.py")))["run"](args.out)
    write_rows(args.out / "decisions.csv", decision_rows(args.out))


if __name__ == "__main__":
    main()
