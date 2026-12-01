"""Reproduce the pre-specified paired transfer comparison for D1-031."""

import argparse
import json
import runpy
from pathlib import Path

import numpy as np
from scipy.stats import binomtest

readout = runpy.run_path(str(Path(__file__).resolve().parents[1] / "moving-readout/reproduce.py"))
prior = readout["prior"]


def experiment(seeds=range(1, 101)):
    spectrum = prior["star_spectrum"](1024, .12, .014)
    grid = list(prior["calibration_grid"](spectrum))
    params = [(w, t) for w, tilts, _, _ in grid for t in tilts]
    rest = np.concatenate([r for _, _, r, _ in grid], axis=1)
    radial = np.concatenate([b for _, _, _, b in grid], axis=1)
    predictions = {}
    records = []
    for seed in seeds:
        _, _, frequencies, tails, er, es = prior["observations"](spectrum, seed)
        mask = (np.max(abs(rest-frequencies[:, None]), axis=0) <= er)
        mask &= np.max(abs(radial-tails[:, None]), axis=0) <= es
        family = np.flatnonzero(mask)
        record = dict(seed=seed, size=len(family), eligible=False)
        records.append(record)
        if not len(family):
            continue
        for i in family:
            if i not in predictions:
                curve = prior["direct_curve"](prior["deform"](spectrum, *params[i]))
                hits = np.flatnonzero(curve <= .5)
                if not hits.size:
                    raise ValueError(f"No crossing in horizon for candidate {params[i]}")
                predictions[i] = int(hits[0]), curve[265], curve[538]
        crossing, p265, p538 = np.array([predictions[i] for i in family]).T
        crossing = crossing.astype(int)
        record.update(first=int(min(crossing)), last=int(max(crossing)))
        if record["last"]-record["first"] <= 6:
            continue
        record["eligible"] = True
        for step, p in ((265, p265), (538, p538)):
            scores = readout["evaluate"](p, crossing)[0]
            record[f"min{step}"] = float(min(scores))
        record["gain"] = record["min538"]-record["min265"]
    return records


def summary(records):
    gains = np.array([r["gain"] for r in records if r["eligible"]])
    if not len(gains):
        return dict(eligible=0)
    wins = int(sum(gains > 1e-12))
    ci = binomtest(wins, len(gains)).proportion_ci(method="exact")
    return dict(eligible=len(gains), wins=wins, ties=int(sum(abs(gains) <= 1e-12)),
                win_interval=[ci.low, ci.high], median_gain=float(np.median(gains)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    records = experiment()
    print(summary(records))
    if args.output:
        args.output.write_text(json.dumps(records, indent=2)+"\n", encoding="utf-8", newline="\n")
