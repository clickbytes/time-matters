"""D1-033. End-to-end crossing coverage for cell centres and matched controls."""

import argparse
import json
import runpy
from pathlib import Path

import numpy as np

transfer = runpy.run_path(str(Path(__file__).resolve().parents[1] / "calibration-transfer/reproduce.py"))
prior, readout = transfer["prior"], transfer["readout"]
CENTRES = [(-.29,-.575), (-.29,.575), (-.01,-.025), (.01,.025), (.29,-.575), (.29,.575)]


def moving_outcomes(ranges, true_crossing, p, shots):
    starts = np.array([row[0] for row in ranges])
    stops = np.array([row[1] for row in ranges])
    mass = readout["binomial_mass"](starts, stops, shots, np.array([p]))[:, 0]
    np.testing.assert_allclose(sum(mass), 1., atol=2e-12, rtol=0)
    covered = narrow = empty = 0.
    for (_, _, low, high), prob in zip(ranges, mass):
        if low is None:
            empty += prob
        elif low <= true_crossing <= high:
            covered += prob
            if high-low <= 6:
                narrow += prob
    return dict(coverage=float(covered), narrow_covered=float(narrow), moving_empty=float(empty))


def experiment(replicates=30):
    base = prior["star_spectrum"](1024, .12, .014)
    grid = transfer["InferenceGrid"](base)
    results = []
    for cell, (w, t) in enumerate(CENTRES):
        for position, offset in enumerate((0, -1, 1)):
            warp, tilt = round(w+.01*offset, 3), round(t+.025*offset, 3)
            source = prior["deform"](base, warp, tilt)
            curve = prior["direct_curve"](source)
            crossing = int(np.flatnonzero(curve <= .5)[0])
            true_rest = source.rest(prior["times"])
            true_tail = prior["prior"]["tails"](source)
            records = []
            for rep in range(replicates):
                seed = 10000+1000*cell+100*position+rep
                observations = prior["observations"](source, seed)
                _, _, frequencies, tails, er, es = observations
                record, family = grid.calibrate_counts(observations, seed)
                record["source_passes"] = bool(max(abs(true_rest-frequencies)) <= er
                                               and max(abs(true_tail-tails)) <= es)
                record.pop("eligible")  # All widths enter this coverage experiment.
                records.append(record)
                if family is None:
                    record.update(hull=False, step=None, coverage=0., narrow_covered=0., moving_empty=None)
                    continue
                times, p265, p538 = family
                record["hull"] = record["first"] <= crossing <= record["last"]
                designs = []
                for step, p in ((265,p265), (538,p538)):
                    scores, _, _, ranges = readout["evaluate"](p, times)
                    designs.append((min(scores), step, ranges))
                _, step, ranges = max(designs, key=lambda item: item[0])
                record["step"] = step
                record.update(moving_outcomes(ranges, crossing, curve[step], readout["SHOTS"]))
            results.append(dict(cell=cell, position=("centre","lower","upper")[position],
                                warp=warp, tilt=tilt, crossing=crossing, records=records))
    return results


def summary(results):
    contrast = variance = 0.
    groups = {"centre": [], "controls": []}
    for group in results:
        rows = group["records"]
        centre = group["position"] == "centre"
        groups["centre" if centre else "controls"].extend(rows)
        weight = (1. if centre else -.5)/len(CENTRES)
        coverage = [r["coverage"] for r in rows]
        contrast += weight*np.mean(coverage)
        variance += weight**2*np.var(coverage, ddof=1)/len(rows)
        print(group["cell"], group["position"], group["crossing"],
              sum(r["hull"] for r in rows), len(rows),
              *(f"{np.mean([r[key] for r in rows]):.6f}" for key in ("coverage","narrow_covered")))
    for label, rows in groups.items():
        print(label, "coverage / narrow and covered / calibration misses",
              np.mean([r["coverage"] for r in rows]), np.mean([r["narrow_covered"] for r in rows]),
              sum(not r["hull"] for r in rows))
    print("centre minus controls / calibration standard error", contrast, np.sqrt(variance))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = experiment()
    summary(result)
    if args.output:
        args.output.write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8", newline="\n")
