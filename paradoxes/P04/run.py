"""Full run of P04: ``uv run python -m paradoxes.P04.run`` writes paradoxes/P04/results/*.csv."""

import csv
import math
from pathlib import Path

import numpy as np

from paradoxes.P04 import model

RESULTS = Path(__file__).resolve().parent / "results"
THETAS = (0.1, 0.5)
UNIFORM_DELTAS = (1e-4, 1e-3, 1e-2)
DISORDER_DELTAS = (1e-3, 1e-2, 1e-1)
N_MAX = 1000
CHECKPOINTS = (100, 200, 300, 400, 500, 600, 700, 800, 900, 1000)
MAX_ROWS = 400
E1_LIMIT = 1e-12
SLOPE_TARGET, SLOPE_TOL = 1.0, 0.1
P_LO, P_HI = 1.8, 2.2


def downsample(length):
    """Deterministic indices: every step-th tick, step = ceil(length / 400), and always the last."""
    step = math.ceil(length / MAX_ROWS)
    idx = list(range(0, length, step))
    if idx[-1] != length - 1:
        idx.append(length - 1)
    return idx


def main(out=RESULTS):
    entropy_rows, echo_rows, fit_rows, dec = [], [], [], []

    for theta in THETAS:
        series = model.entropy_series(theta, N_MAX)
        entropy_rows += [dict(theta=theta, n=i, S=series[i]) for i in downsample(len(series))]
        slope = model.slope_against_log_n(series)
        dec.append(dict(decision=f"E2_slope_theta{theta}", value=slope, limit=SLOPE_TOL,
                        passed=int(abs(slope - SLOPE_TARGET) <= SLOPE_TOL)))
        dec.append(dict(decision=f"E2_Smax_theta{theta}", value=series.max(), limit=math.log(model.N // model.BIN),
                        passed=1))
        errs = model.reversal_errors(theta, CHECKPOINTS)
        e1 = max(e[1] for e in errs)
        e2 = max(e[2] for e in errs)
        dec.append(dict(decision=f"E1_theta{theta}", value=e1, limit=E1_LIMIT, passed=int(e1 <= E1_LIMIT)))
        dec.append(dict(decision=f"E2_return_theta{theta}", value=e2, limit=E1_LIMIT, passed=int(e2 <= E1_LIMIT)))

    rates = {}
    for kind, deltas in (("uniform", UNIFORM_DELTAS), ("disorder", DISORDER_DELTAS)):
        for theta in THETAS:
            for delta in deltas:
                m = model.echo_series(theta, delta, kind, N_MAX)
                echo_rows += [dict(kind=kind, theta=theta, delta=delta, n=i, M=m[i]) for i in downsample(len(m))]
                f = model.fit_regimes(m)
                regime = "gaussian" if f["resid_gauss"] < f["resid_exp"] else "exponential"
                if f["n_fit"] < 3:
                    regime = "undetermined"
                rel = (f["rate_exp"] / delta**2) if f["rate_exp"] == f["rate_exp"] else float("nan")
                fit_rows.append(dict(kind=kind, theta=theta, delta=delta, M_final=m[N_MAX], **f, regime=regime,
                                     rate_over_delta2=rel))
                rates[(kind, theta, delta)] = f["rate_exp"]

    for theta in THETAS:
        for kind, deltas in (("uniform", UNIFORM_DELTAS), ("disorder", DISORDER_DELTAS)):
            r = [rates[(kind, theta, d)] for d in deltas]
            p = model.exponent(deltas, r) if all(x == x and x > 0 for x in r) else float("nan")
            dec.append(dict(decision=f"E4_p_{kind}_theta{theta}", value=p, limit=P_LO,
                            passed=int(P_LO <= p <= P_HI) if p == p else 0))
    for theta in THETAS:
        for kind in ("uniform", "disorder"):
            dec.append(dict(decision=f"E5_{kind}_theta{theta}", value=model.delta_half(theta, kind), limit=1e-3,
                            passed=1))

    write(out / "entropy.csv", entropy_rows)
    write(out / "echo.csv", echo_rows)
    write(out / "fits.csv", fit_rows)
    write(out / "decisions.csv", dec)


def write(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(rows[0].keys())
        for row in rows:
            writer.writerow([format(v, ".12g") if isinstance(v, (float, np.floating)) else v for v in row.values()])


if __name__ == "__main__":
    main()
