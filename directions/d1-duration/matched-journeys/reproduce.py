"""Match journeys on the clock alone, then open the parent-survival channel."""
import argparse
import csv
from itertools import combinations
from pathlib import Path

import numpy as np

from hrcm.journey_clock import clock_candidates, journey_survival
from hrcm.survival import ParentSpectrum, star_spectrum, survival

ROOT = Path(__file__).parent
ROUTES = {"single": (.28,), "forward": (.12, .45), "reverse": (.45, .12)}
RAMPS = (1, 8, 32)
TARGETS = (64, 128, 256, 704)


def select():
    matches = []
    for name, route in ROUTES.items():
        for ramp in RAMPS:
            grid = clock_candidates(route, ramp)
            for target in TARGETS:
                good = np.flatnonzero(grid["min_contrast"] >= .8)
                pool = good if good.size else np.arange(len(grid["age"]))
                distance = abs(grid["age"][pool] - target)
                # Equal within floating arithmetic at the integer-time boundary.
                ties = pool[distance <= distance.min() + 1e-10]
                i = ties[np.argmin(grid["steps"][ties])]
                row = {key: grid[key][i].item() for key in
                       ("dwell", "steps", "age", "contrast", "min_contrast")}
                status = "matched" if abs(row["age"] - target) <= .5 else "age_miss"
                if not good.size:
                    status = "low_contrast"
                matches.append(dict(route=name, ramp=ramp, target=target, **row, status=status))
    return matches


def comparisons(matches):
    rows = []
    pairs = []
    controls = []
    for g in (.014, .022):
        indexed = {}
        for levels in (160, 320):
            spec = star_spectrum(levels, .12, g)
            for match in matches:
                age = match["age"]
                p = journey_survival(ROUTES[match["route"]], match["ramp"], match["dwell"], spec)
                row = dict(g=g, levels=levels, **match, survival=p,
                           rest_at_age=float(spec.rest(age)),
                           rest_at_target=float(spec.rest(match["target"])),
                           lattice_survival=float(spec.rest(match["steps"])))
                rows.append(row)
                indexed[levels, match["route"], match["ramp"], match["target"]] = row
            for k in (0., .28):
                # An instantaneous ramp reaches k in one step and the final rest
                # step acts on the common direction plus the internal generator.
                # Test a truly constant history via the model's rest endpoints.
                p = journey_survival((k,), 1, 0, spec)
                expected = float(spec.rest(2)) if k == 0 else None
                if k:
                    # At t=2 with k_1=k and k_2=0, removal of the final shift
                    # preserves the direction-inclusive probability. Hence the
                    # answer equals two steps with both momenta fixed at k.
                    expected = float(survival(spec, k, .3, np.array(2)))
                controls.append(dict(g=g, levels=levels, control="rest" if k == 0 else "constant_momentum",
                                     observed=p, expected=expected, error=abs(p-expected)))
        for ramp in RAMPS:
            for target in TARGETS:
                for a,b in combinations(ROUTES, 2):
                    hi = [indexed[320, name, ramp, target] for name in (a,b)]
                    lo = [indexed[160, name, ramp, target] for name in (a,b)]
                    raw = hi[0]["survival"] - hi[1]["survival"]
                    mismatch = abs(hi[0]["rest_at_age"] - hi[1]["rest_at_age"])
                    refine = abs(raw - (lo[0]["survival"] - lo[1]["survival"]))
                    lower = abs(raw) - mismatch - refine
                    upper = abs(raw) + mismatch + refine
                    status = "above_threshold" if lower > .01 else (
                        "below_threshold" if upper <= .01 else "threshold_unresolved")
                    if any(row["status"] != "matched" for row in hi):
                        status = "unmatched"
                    pairs.append(dict(g=g, ramp=ramp, target=target, route_a=a, route_b=b,
                                      raw_difference=raw, rest_mismatch=mismatch,
                                      refinement_change=refine, lower_difference=lower,
                                      upper_difference=upper, status=status,
                                      lattice_difference=hi[0]["lattice_survival"]-hi[1]["lattice_survival"]))
    p = journey_survival(ROUTES["forward"], 8, 50, ParentSpectrum([0.], [1.]))
    controls.append(dict(g=0., levels=0, control="no_decay", observed=p, expected=1., error=abs(1-p)))
    return rows, pairs, controls


def write_csv(path, rows):
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k:f"{v:.12g}" if isinstance(v, float) else v for k,v in row.items()})


def plot(path, rows):
    import matplotlib.pyplot as plt
    fig, axes = plt.subplots(2, 3, figsize=(10, 5.5), sharex=True, sharey=True)
    for (g, ramp), ax in zip(((g, r) for g in (.014,.022) for r in RAMPS), axes.flat):
        for name, marker in zip(ROUTES, ("o", "+", "x")):
            data = [r for r in rows if r["levels"] == 320 and (r["g"],r["ramp"],r["route"]) ==
                    (g,ramp,name) and r["status"] == "matched"]
            ax.plot([r["age"] for r in data], [100*(r["survival"]-r["rest_at_age"]) for r in data],
                    marker=marker, ls="none", label=name)
        ax.axhspan(-1,1,color="0.9", zorder=-1)
        ax.axhline(0,color="0.4",lw=.7)
        ax.set_title(f"g = {g}, ramp = {ramp}")
    axes[0,0].legend(fontsize=8)
    fig.supxlabel("Clock age (rest steps)")
    fig.supylabel("Survival minus rest prediction (percentage points)")
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def main(out):
    out.mkdir(parents=True, exist_ok=True)
    matches = select()
    write_csv(out / "clock-matches.csv", matches)
    rows, pairs, controls = comparisons(matches)
    for name, data in (("results", rows), ("pairs", pairs), ("controls", controls)):
        write_csv(out / (name + ".csv"), data)
    if max(c["error"] for c in controls) > 1e-9:
        raise ArithmeticError("Journey control failed")
    plot(out / "journey-residuals.png", rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT)
    main(parser.parse_args().out)
