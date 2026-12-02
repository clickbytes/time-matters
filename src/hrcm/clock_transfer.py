"""D1-086: repeat one phase-clock calibration on two resting two-level probes."""

import numpy as np

from hrcm import clocks


def transfer_readings(detuning, epoch=0.0):
    """Direct state calculation, with fixed preparation, 32 ticks and hbar = omega = 1.

    The external epoch tests the stationarity of the preparation. Output columns
    are time assigned by the reference and trace distances for probes A and B.
    """
    size = 32
    nominal = clocks.network_energies([1.0, 3.0], {})
    actual = clocks.network_energies([1.0, 3.0 + detuning], {})
    preparation, energy = clocks.history_state(nominal, clocks.plus_state(2), 1.0, d=size)
    total = np.arange(size)[:, None] + actual[None, :]
    state = preparation * np.exp(-1j * total * epoch)
    spread = clocks.constraint_residual(state, actual, 1.0, energy + detuning / 2)

    rows = []
    for k in range(size):
        time = clocks.reading_time(k, size, 1.0)
        measured = clocks.conditional_state(state, k)
        ideal = clocks.evolve(actual, clocks.plus_state(2), time)
        distances = []
        for probe in (0, 1):
            difference = clocks.reduced_clock(measured, probe) - clocks.reduced_clock(ideal, probe)
            distances.append(np.abs(np.linalg.eigvalsh(difference)).sum() / 2)
        rows.append((time, *distances))
    return spread, np.array(rows)


if __name__ == "__main__":
    for delta in (0.0, 0.1, -0.1, 0.01):
        spread, rows = transfer_readings(delta)
        failures = np.flatnonzero(rows[:, 2] > 0.1)
        first = str(failures[0]) if failures.size else "none in one cycle"
        print(f"detuning {delta:+.2f}, energy spread {spread:.4f}, "
              f"max A error {rows[:, 1].max():.2g}, first B error above 0.1: {first}")
