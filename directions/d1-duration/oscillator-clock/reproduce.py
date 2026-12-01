"""D1-038. Calibrate an oscillator trigger and propagate its errors to both readouts."""

import argparse
import json
import runpy
from pathlib import Path

import numpy as np
from scipy.stats import beta, vonmises

from hrcm.survival_bands import count_radii
from hrcm.survival_kernel import PairCertificate

window = runpy.run_path(str(Path(__file__).resolve().parents[1] / "clock-window/reproduce.py"))
prior = window["prior"]
PERIOD, KAPPA, SLIP = 32, 20.0, 0.01
LABEL = 265
REST_SHOTS, SPECTRAL_SHOTS = 15_000, 300_000


def triggers(seed, size):
    rng = np.random.default_rng(seed)
    phase = rng.vonmises(0, KAPPA, size)
    cycle = rng.choice([-1, 0, 1], size, p=[SLIP / 2, 1 - SLIP, SLIP / 2])
    return np.rint(phase * PERIOD / (2 * np.pi)).astype(int) + PERIOD * cycle, cycle


def clock_calibration():
    train, _ = triggers(41000, 8000)
    h = int(np.quantile(abs(train), .98, method="higher"))
    delays, cycles = triggers(41001, 20000)
    size = len(delays)
    outside = abs(delays) > h
    missed = int(np.count_nonzero(outside))
    tail = 1.0 if missed == size else float(beta.ppf(.995, missed + 1, size - missed))
    mean = np.where(outside, 0, abs(delays)).mean() + h * np.sqrt(np.log(200) / (2 * size))
    return dict(h=h, size=size, outside=missed, slips=int(np.count_nonzero(cycles)),
                tail_upper=tail, mean_core_upper=float(mean))


def response():
    """Exact trigger distribution used only to generate and score the simulated data."""
    half = PERIOD // 2
    phase_edges = (np.arange(-half, half + 2) - .5) * 2 * np.pi / PERIOD
    pmf = np.diff(vonmises.cdf(phase_edges.clip(-np.pi, np.pi), KAPPA)).clip(min=0)
    mixture = np.zeros(3 * PERIOD + 1)
    for i, weight in enumerate((SLIP / 2, 1 - SLIP, SLIP / 2)):
        start = i * PERIOD
        mixture[start:start + len(pmf)] += weight * pmf
    return np.arange(-3 * half, 3 * half + 1), mixture / mixture.sum()


def observed(curve, labels, offsets, pmf):
    return curve[np.maximum(0, labels[:, None] + offsets)] @ pmf


def prediction_intervals(freq, histogram, timing):
    edges = prior["edges"]
    er, es = count_radii(len(freq), len(edges) - 1, REST_SHOTS, SPECTRAL_SHOTS, alpha=.015)
    caps = np.minimum(1, 1 - np.cumsum(histogram)[:-1] / SPECTRAL_SHOTS + es + .002)
    tail = timing["tail_upper"]
    mean_shift = edges[0] + np.diff(edges) @ caps
    timing_error = 2 * mean_shift * timing["mean_core_upper"] + tail

    cert = PairCertificate(edges, caps, .45, .3)
    h = timing["h"]
    steps = range(LABEL - h, LABEL + h + 1)
    bounds = np.array([cert.interval(freq, er + .005 + timing_error, n) for n in steps])
    # Outside the validated core A may have any return probability in [0, 1].
    a = [(1 - tail) * min(bounds[:, 0]), (1 - tail) * max(bounds[:, 1]) + tail]
    # B has exactly the same trigger-averaged probability as the timed rest reading.
    b = [freq[LABEL] - er - .005, freq[LABEL] + er + .005]
    return np.clip(np.array([a, b]) + [-.01, .01], 0, 1), float(timing_error)


def source_observables(source, offsets, pmf):
    """Stationary-clock population probabilities used to generate and score counts."""
    times = prior["times"]
    rest = source.rest(np.arange(max(times) + max(offsets) + 1))
    timed_rest = observed(rest, times, offsets, pmf)
    walk = prior["direct_curve"](source)
    truth = np.array([observed(walk, np.array([LABEL]), offsets, pmf)[0], timed_rest[LABEL]])
    return timed_rest, prior["prior"]["tails"](source), truth


def sample_counts(seed, timed_rest, tails):
    rng = np.random.default_rng(seed)
    freq = rng.binomial(REST_SHOTS, timed_rest.clip(0, 1)) / REST_SHOTS
    histogram = rng.multinomial(SPECTRAL_SHOTS, -np.diff(np.r_[1., tails, 0.]))
    return freq, histogram


def experiment(replicates=8, sources=None):
    timing = clock_calibration()
    offsets, pmf = response()
    base = prior["star_spectrum"](1024, .12, .014)
    if sources is None:
        sources = window["off_grid"]["CENTRES"] + [(0., 0.)]

    records = []
    for j, (warp, tilt) in enumerate(sources):
        source = prior["deform"](base, warp, tilt)
        timed_rest, tails, truth = source_observables(source, offsets, pmf)
        for rep in range(replicates):
            seed = 40000 + 100 * j + rep
            freq, histogram = sample_counts(seed, timed_rest, tails)
            intervals, timing_error = prediction_intervals(freq, histogram, timing)
            row = dict(seed=seed, warp=warp, tilt=tilt, timing_error=timing_error,
                       gap=float(intervals[0, 0] - intervals[1, 1]), intervals=intervals.tolist(),
                       truth=truth.tolist())
            for shots in (1000, 26249):
                row[str(shots)] = window["decisions"](intervals, truth, shots)
            records.append(row)
    return dict(clock=timing, records=records)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = experiment()
    rows = result["records"]
    print(result["clock"], "min gap", min(r["gap"] for r in rows),
          "separated at 1000 / 26249", *(sum(r[s]["separated"] for r in rows) for s in ("1000", "26249")))
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n")
