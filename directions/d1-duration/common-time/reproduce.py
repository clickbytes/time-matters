"""D1-070 and D1-072. Matrices of rates of the walk, their rank, and two measurements read through one step."""

import argparse
import csv
import json
from pathlib import Path

import numpy as np
from scipy import constants

from hrcm import common_time as ct
from hrcm import dilation

ROOT = Path(__file__).parent
THETA = 0.3
MOMENTA = (0.12, 0.28, 0.45, 0.80, 1.20)
SHARES = (0.0, 0.0, 0.1, 0.3, 1.0)
GAPS = (0.1, 0.3, 0.6, 0.9)
SPEEDS = (0.1, 0.2, 0.4, 0.6)
# Returns of a two-level process: energy difference and number of steps.
BEAT = dict(energy=0.01, steps=1200)
# Quoted from the abstracts and not recomputed, as in D1-046 and D1-062. Botermann et al., Phys. Rev.
# Lett. 113, 120405 (2014): lithium ions at speed 0.338, clock rate within 2.3e-9. Bailey et al.,
# Nature 268, 301 (1977): muons at Lorentz factor 29.33, lifetime within 2e-3.
ION = dict(speed=0.338, tolerance=2.3e-9)
MUON = dict(lorentz_factor=29.33, tolerance=2e-3)
MEV = constants.mega * constants.electron_volt
MUON_ENERGY = 105.6583755 * MEV
ION_ENERGY = (7.0160034 * constants.atomic_mass - constants.electron_mass) * constants.c**2

HEADER = ("gap", "limiting_speed", *(f"rate_at_{v}" for v in SPEEDS), *(f"returns_at_{v}" for v in (SPEEDS[1], SPEEDS[3])))


def experiment():
    shared = ct.shared_carrier_rates(SHARES, MOMENTA, THETA)
    carriers = ct.carrier_rates(GAPS, SPEEDS)
    ratios = ct.cross_ratios(carriers)
    table = []
    for i, gap in enumerate(GAPS):
        beats = [ct.beat_rate(float(ct.momentum_at_speed(v, gap)), gap, **BEAT) for v in (SPEEDS[1], SPEEDS[3])]
        table.append((gap, np.cos(gap), *carriers[i], *beats))
    step = ct.common_step(ION["speed"], ION["tolerance"], ION_ENERGY)
    muon_speed = np.sqrt(1 - 1 / MUON["lorentz_factor"] ** 2)
    muon_gap = ct.gap_for_step(step, MUON_ENERGY)
    alone = ct.common_step(muon_speed, MUON["tolerance"], MUON_ENERGY)
    result = {
        "theta": THETA,
        "momenta": list(MOMENTA),
        "shares": list(SHARES),
        "shared_rates": shared.tolist(),
        "shared_singular_values": ct.singular_values(shared).tolist(),
        "largest_shared_minor": float(np.abs(ct.minors(shared)).max()),
        "gaps": list(GAPS),
        "speeds": list(SPEEDS),
        "carrier_rates": carriers.tolist(),
        "carrier_singular_values": ct.singular_values(carriers).tolist(),
        "squared_singular_values": ct.singular_values(carriers**2).tolist(),
        "dirac_singular_values": ct.singular_values(ct.carrier_rates(GAPS, SPEEDS, dispersion="dirac")).tolist(),
        "cross_ratio_nearest": float(ratios[0, 1, 0, 1]),
        "cross_ratio_farthest": float(ratios[0, 3, 0, 3]),
        "cross_ratio_gaps_0.3_0.6_speeds_0.2_0.6": float(ratios[1, 2, 1, 3]),
        "ion_tangent_squared": float(ct.tangent_bound(ION["speed"], ION["tolerance"])),
        "ion_gap": float(np.arctan(np.sqrt(ct.tangent_bound(ION["speed"], ION["tolerance"])))),
        "step_seconds": float(step),
        "spacing_metres": float(step * constants.c),
        "muon_gap": float(muon_gap),
        "muon_deficit_allowed_by_ions": float(ct.rate_deficit(muon_speed, np.tan(muon_gap) ** 2)),
        "step_from_muons_alone_seconds": float(alone),
        "muon_step_over_ion_step": float(alone / step),
        "largest_rest_energy_gev": float(np.pi / 2 * constants.hbar / step / (constants.giga * constants.electron_volt)),
    }
    assert np.isclose(alone, dilation.step_duration(dilation.gap_bound(MUON["lorentz_factor"], MUON["tolerance"]), MUON_ENERGY), rtol=2e-3)
    return table, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT, help="directory for rates.csv and results.json")
    args = parser.parse_args()
    table, result = experiment()
    with (args.output / "rates.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(HEADER)
        writer.writerows([f"{value:.9g}" for value in row] for row in table)
    (args.output / "results.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(result, indent=2))
    for row in table:
        print(" ".join(f"{value:.6g}" for value in row))
