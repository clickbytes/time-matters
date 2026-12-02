"""Primary pion and muon flight/rest sensitivity, conditional on D1-080."""

import json

import numpy as np
from scipy.constants import c, e, hbar

from .dispersion import spacing_bound


LI_MASS = 6533.83  # lithium-7 ion reference, MeV/c^2 (scale for D1-080).
LI_SPEED = .338
LI_TOLERANCE = 2.3e-9


def study():
    # Ayres et al., UCRL-19277. Published uncertainty already includes TOF.
    # Independent stopped pi+ from Nordberg et al. (1967), quoted in Table IV.
    p, pe, mpi = 311.89, .32, 139.57039
    gamma_p = np.hypot(1, p/mpi)
    gamma_pe = p*pe/(gamma_p*mpi**2)
    tau_p, tau_pe, rest_p, rest_pe = 26.02, .04, 26.04, .05
    length = c*1e-9*(p/mpi)*tau_p
    # Reconstruction of uncertainty of the attenuation scale without the
    # published velocity systematic; not a new fit to the original counts.
    length_error = c*1e-9*(p/mpi)*np.hypot(.031, .015)
    # Bailey et al., CERN preprint. Independent stopped mu+ from Balandin et al.
    gamma_m, gamma_me, mmu = 29.327, .004, 105.65838
    tau_m, tau_me, rest_m, rest_me = 64.419, .058, 2.19711, .00008
    rows = []
    for species, mass, gam, game, moving, movinge, rest, reste in (
        ("charged pion", mpi, gamma_p, gamma_pe, tau_p, tau_pe, rest_p, rest_pe),
        ("positive muon", mmu, gamma_m, gamma_me, tau_m/gamma_m,
         np.hypot(tau_me/gamma_m, tau_m*gamma_me/gamma_m**2), rest_m, rest_me),
    ):
        ratio = moving/rest
        err = ratio*np.hypot(movinge/moving, reste/rest)
        speed = float(np.sqrt(1-1/gam**2))
        g = gam**2-1
        momentum = mass*np.sqrt(g)
        tolerance = abs(ratio-1)+1.96*err
        powers = [(mass/LI_MASS)**n*g/(LI_SPEED**2/(1-LI_SPEED**2)) for n in (2,1)]
        rows.append(dict(species=species, beta=speed, gamma=float(gam), gamma_error=float(game),
                         momentum_MeV_c=float(momentum), normalized_lifetime_ratio=float(ratio),
                         error_one_sigma=float(err), conservative_95_amplitude=float(tolerance),
                         spacing_m=float(spacing_bound(momentum*1e6*e/c, tolerance)),
                         step_times_tan_phi_s=float(tolerance*hbar/(mass*1e6*e*g)),
                         lithium_allowed_rate_magnitude=[LI_TOLERANCE*x for x in powers]))
    def matched_shift(gamma):
        scale = LI_TOLERANCE*(gamma**2-1)/(LI_SPEED**2/(1-LI_SPEED**2))
        return [scale*((mpi/LI_MASS)**n-(mmu/LI_MASS)**n) for n in (2,1)]

    return dict(pion_attenuation_length_m=[float(length), float(length_error)],
                matched_speed_precision_targets={"at_pion_speed":matched_shift(gamma_p),
                                                 "at_muon_speed":matched_shift(gamma_m)},
                rows=rows, joint_precision_screen=float(np.hypot(*(r["error_one_sigma"] for r in rows))))


if __name__ == "__main__":
    print(json.dumps(study(), indent=2))
