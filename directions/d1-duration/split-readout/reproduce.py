"""D1-032. Exact joint count inversion with a fixed two-step allocation."""

import argparse
import json
import runpy
from pathlib import Path

import numpy as np

transfer = runpy.run_path(str(Path(__file__).resolve().parents[1] / "calibration-transfer/reproduce.py"))
readout = transfer["readout"]


def split_scores(crossing, p265, p538, shots=(13124, 13125)):
    axes = []
    coverage = np.ones(len(crossing))
    for p, n in zip((p265, p538), shots):
        start, stop, valid, *_ = readout["partition"](p, crossing, n, tail=(1-np.sqrt(.95))/2)
        mass = readout["binomial_mass"](start, stop, n, p)
        np.testing.assert_allclose(mass.sum(axis=0), 1., atol=2e-12, rtol=0)
        axes.append((valid, mass))
        coverage *= (valid*mass).sum(axis=0)

    (valid_a, mass_a), (valid_b, mass_b) = axes
    success = np.zeros(len(crossing))
    for accepted, prob in zip(valid_a, mass_a):
        both = valid_b & accepted
        first = np.min(np.where(both, crossing, max(crossing)+1), axis=1)
        last = np.max(np.where(both, crossing, -1), axis=1)
        useful = both.any(axis=1) & (last-first <= 6)
        success += prob*mass_b[useful].sum(axis=0)
    return success, coverage


def experiment(seeds=range(101, 201)):
    records = []
    for record, family in transfer["calibrated_families"](seeds):
        records.append(record)
        if not record["eligible"]:
            continue
        crossing, p265, p538 = family
        a = float(min(readout["evaluate"](p265, crossing)[0]))
        b = float(min(readout["evaluate"](p538, crossing)[0]))
        success, coverage = split_scores(crossing, p265, p538)
        split = float(min(success))
        record.update(min265=a, min538=b, selected=265 if a >= b else 538,
                      split=split, coverage_min=float(min(coverage)), gain=split-max(a,b))
    return records


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    records = experiment()
    print(transfer["summary"](records))
    if args.output:
        args.output.write_text(json.dumps(records, indent=2)+"\n", encoding="utf-8", newline="\n")
