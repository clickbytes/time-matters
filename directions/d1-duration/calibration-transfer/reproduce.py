"""Reproduce the pre-specified paired transfer comparison for D1-031."""

import argparse
import json
import runpy
from pathlib import Path

import numpy as np
from scipy.stats import binomtest

readout = runpy.run_path(str(Path(__file__).resolve().parents[1] / "moving-readout/reproduce.py"))
prior = readout["prior"]


class InferenceGrid:
    def __init__(self, spectrum):
        self.spectrum = spectrum
        grid = list(prior["calibration_grid"](spectrum))
        self.params = [(w, t) for w, tilts, _, _ in grid for t in tilts]
        self.rest = np.concatenate([r for _, _, r, _ in grid], axis=1)
        self.radial = np.concatenate([b for _, _, _, b in grid], axis=1)
        self.predictions = {}

    def calibrate(self, source, seed):
        return self.calibrate_counts(prior["observations"](source, seed), seed)

    def calibrate_counts(self, observations, seed):
        _, _, frequencies, tails, er, es = observations
        mask = (np.max(abs(self.rest-frequencies[:, None]), axis=0) <= er)
        mask &= np.max(abs(self.radial-tails[:, None]), axis=0) <= es
        family = np.flatnonzero(mask)
        record = dict(seed=seed, size=len(family), eligible=False)
        if not len(family):
            return record, None
        for i in family:
            if i not in self.predictions:
                curve = prior["direct_curve"](prior["deform"](self.spectrum, *self.params[i]))
                hits = np.flatnonzero(curve <= .5)
                if not hits.size:
                    raise ValueError(f"No crossing in horizon for candidate {self.params[i]}")
                self.predictions[i] = int(hits[0]), curve[265], curve[538]
        crossing, p265, p538 = np.array([self.predictions[i] for i in family]).T
        crossing = crossing.astype(int)
        record.update(first=int(min(crossing)), last=int(max(crossing)))
        record["eligible"] = record["last"]-record["first"] > 6
        return record, (crossing, p265, p538)


def calibrated_families(seeds):
    spectrum = prior["star_spectrum"](1024, .12, .014)
    grid = InferenceGrid(spectrum)
    for seed in seeds:
        yield grid.calibrate(spectrum, seed)


def experiment(seeds=range(1, 101)):
    records = []
    for record, family in calibrated_families(seeds):
        records.append(record)
        if not record["eligible"]:
            continue
        crossing, p265, p538 = family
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
