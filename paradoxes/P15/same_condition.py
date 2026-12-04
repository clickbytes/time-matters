"""Addendum of 2026-12-04: is the step to rest phase 0 the same boundary condition as the unit absorber of D1-105?

Not a decision of protocol.md. ``uv run python -m paradoxes.P15.same_condition`` writes results/same_condition.csv.
Claim tested: both impose zero lower component on the wave of the theta_0 region at site -1, so their reflection
amplitudes (not only the fluxes) are equal; the step to -theta_0 does not (its lower component is not zero).
"""

from paradoxes.P15 import model, run

THETA0 = (0.2, 0.4, 0.7, 1.1)
FRACTIONS = (0.1, 0.3, 0.45, 0.7, 0.9)


def main(out=run.RESULTS):
    rows = []
    for t0 in THETA0:
        for f in FRACTIONS:
            w = model.band_omega(t0, f)
            r_abs = model.absorber_amplitude(w, t0)
            r_zero, d_zero = model.interface_amplitude(w, t0, 0.0)
            r_flip, d_flip = model.interface_amplitude(w, t0, -t0)
            rows.append(dict(theta0=t0, f=f, omega=w, abs_r=abs(r_abs), dev_amplitude_zero=abs(r_zero - r_abs),
                             d_site_minus1_zero=abs(d_zero), dev_amplitude_flip=abs(r_flip - r_abs),
                             d_site_minus1_flip=abs(d_flip)))
    run.write("same_condition.csv", rows, out)
    print(max(r["dev_amplitude_zero"] for r in rows), min(r["dev_amplitude_flip"] for r in rows),
          max(r["d_site_minus1_zero"] for r in rows), min(r["d_site_minus1_flip"] for r in rows))


if __name__ == "__main__":
    main()
