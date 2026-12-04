"""Reproduce the independent continuum matching table for frozen study #14."""

import argparse
import csv
from math import ceil, floor, pi, ulp
from pathlib import Path

from hrcm.ranged_pair_continuum import (
    BoundState,
    bracket_level,
    curvature,
    curvature_uncertainty,
    shoot,
    thresholds,
)

H = (0.005, 0.0025, 0.00125)
P_GRID = sorted({0., *(s*j*h for h in H for j in (1, 2) for s in (-1, 1))})
TOLERANCES = ((1e-10, 1e-12), (1e-12, 1e-14))


def shoot_grid(radius, integration_tol, root_tol):
    rows = []
    states = []
    for p in P_GRID:
        lower, upper = thresholds(p)
        signs = [shoot(edge, p, radius, integration_tol) for edge in (lower, upper)]
        levels = range(floor(signs[0]/pi)+1, ceil(signs[1]/pi))
        brackets = [bracket_level(p, radius, integration_tol, root_tol, n, (lower, upper))
                    for n in levels]
        lo, hi, left, right = brackets[-1]
        energy = (lo + hi) / 2
        state = BoundState(energy, p, radius, integration_tol)
        states.append(state)
        gap_diagnostic = min(lo - (brackets[-2][1] if len(brackets) > 1 else lower),
                             upper - hi)
        rows.append(dict(
            radius=radius, integration_tol=integration_tol, root_tol=root_tol, momentum=p,
            lower_edge=lower, upper_edge=upper, phase_lower=signs[0], phase_upper=signs[1],
            level_count=len(levels), selected_level=levels[-1], energy=energy,
            root_low=lo, root_high=hi, root_phase_low=left, root_phase_high=right,
            lower_level_upper=brackets[-2][1] if len(brackets) > 1 else "",
            gap_diagnostic=gap_diagnostic, binding=upper-energy,
            binding_fraction=(upper-energy)/upper, rms=state.rms(),
            phase_residual=shoot(energy, p, radius, integration_tol)-levels[-1]*pi,
            overlap_previous=state.overlap(states[-2]) if len(states) > 1 else "",
        ))
    return rows


def _richardson(a, b):
    return (16*b-a)/15


def summarize(coarse, fine):
    e_coarse = {r["momentum"]: r["energy"] for r in coarse}
    e_fine = {r["momentum"]: r["energy"] for r in fine}
    errors = {r["momentum"]: (r["root_high"]-r["root_low"])/2
              + ulp(r["energy"]) + abs(r["energy"]-e_coarse[r["momentum"]])
              for r in fine}
    c0, c1, c2 = (curvature(e_fine, h) for h in H)
    d0, d1, d2 = (curvature(e_coarse, h) for h in H)
    j = _richardson(c1, c2)
    q = e_fine[0.] * j
    j_coarse = _richardson(d1, d2)
    delta_h = abs(q-e_fine[0.]*_richardson(c0, c1))
    delta_tol = abs(q-e_coarse[0.]*j_coarse)
    u_j = (16*curvature_uncertainty(errors, H[2])
           + curvature_uncertainty(errors, H[1]))/15
    u_q = abs(e_fine[0.])*u_j + (abs(j)+u_j)*errors[0.]
    for row in coarse + fine:
        row.update(energy_error_empirical="", j_raw_h0="", j_raw_h1="", j_raw_h2="",
                   j_richardson="", q="", q_delta_step="", q_delta_tolerance="",
                   q_propagated_empirical="", q_total_empirical="", one_minus_q="",
                   status="unresolved",
                   decision_reason="no validated enclosure of integrated phases")
    for row in fine:
        row["energy_error_empirical"] = errors[row["momentum"]]
    coarse[P_GRID.index(0.)].update(j_raw_h0=d0, j_raw_h1=d1, j_raw_h2=d2,
                                   j_richardson=j_coarse, q=e_coarse[0.]*j_coarse)
    fine[P_GRID.index(0.)].update(
        j_raw_h0=c0, j_raw_h1=c1, j_raw_h2=c2, j_richardson=j, q=q, q_delta_step=delta_h,
        q_delta_tolerance=delta_tol, q_propagated_empirical=u_q,
        q_total_empirical=u_q+delta_h+delta_tol, one_minus_q=1-q,
    )
    return coarse + fine


def run(out):
    rows = []
    for radius in (8, 16):
        batches = [shoot_grid(radius, *t) for t in TOLERANCES]
        rows += summarize(*batches)
    out.mkdir(parents=True, exist_ok=True)
    with (out / "continuum.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True, type=Path)
    run(parser.parse_args().out)


if __name__ == "__main__":
    main()
