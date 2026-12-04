"""Addendum of 2026-12-04 to protocol.md (after the main run): does the echo depend on the ring size?

Not a decision of the protocol. ``uv run python -m paradoxes.P15.grid_check`` writes results/grid_check.csv.
"""

import csv

from paradoxes.P15 import model, run

RINGS = (261, 600, 1200)  # 261 = 2 * 120 + 21: the smallest ring on which the walker cannot wrap in 120 ticks
THETAS = (0.1, 0.3, 0.5, 0.9)
KS = (4, 16)
N = 120


def main(out=run.RESULTS):
    rows = [dict(ring=r, theta=t, k=k, M=model.echo_tape(k, t, (N,), n_sites=r)[N]["M"])
            for r in RINGS for t in THETAS for k in KS]
    run.write("grid_check.csv", rows, out)
    for t in THETAS:
        for k in KS:
            ms = [r["M"] for r in rows if r["theta"] == t and r["k"] == k]
            print(t, k, max(ms) - min(ms))


if __name__ == "__main__":
    main()
