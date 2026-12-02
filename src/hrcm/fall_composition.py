"""ARC-059: Earth-source free-fall contrasts in the ARC-104 passive model."""

import json

import numpy as np
from scipy.stats import chi2

MH, MN = 1.00782503223, 1.00866491595  # atomic mass units
ELEMENTS = {
    # Z, mass-number mean, atomic-mass mean in u, tolerance in A and M.
    "Be": (4, 9., 9.0121831, 0., 0.0000005),
    "Ti": (22, np.dot([46, 47, 48, 49, 50], [.0825, .0744, .7372, .0541, .0518]),
           47.867, .0011, .001),
    "Al": (13, 27., 26.98153853, 0., .0000001),
    "V": (23, 50.9975, 50.9415, .0005, .0001),
    "Rh": (45, 103., 102.9054980, 0., .0000001),
    "Au": (79, 197., 196.96656879, 0., .0000001),
}
PT_ISOTOPES = (190, 192, 194, 195, 196, 198)
PT_NUMBER = np.array([.000117, .00782, .32863, .33776, .25210, .07357])
PT_NUMBER /= PT_NUMBER.sum()
PT_MASSES = [189.9599297, 191.9610387, 193.9626809, 194.9647917, 195.96495209, 197.9678949]
ELEMENTS["Pt"] = (78, PT_NUMBER @ PT_ISOTOPES, PT_NUMBER @ PT_MASSES, .0005, .0005)


def shares(z, average_a, average_mass):
    return np.array([z*MH, average_mass-z*MH-(average_a-z)*MN]) / average_mass


def element(symbol):
    z, a, m, da, dm = ELEMENTS[symbol]
    return shares(z, a, m), np.array([shares(z, a+s*da, m+t*dm) for s in (-1, 1) for t in (-1, 1)])


def mixture(nominal, named_vertices, coating, impurity):
    central = sum(w*element(e)[0] for e,w in nominal.items())
    bounds = []
    coat = element("Au")[1]
    impurities = [[x,y] for x in (0., 1.01) for y in (-.02, .02)]
    for recipe in named_vertices:
        lo = sum(w*element(e)[1].min(axis=0) for e,w in recipe.items())
        hi = sum(w*element(e)[1].max(axis=0) for e,w in recipe.items())
        for f in (0., coating):
            for h in (0., impurity):
                bounds.extend(((1-f-h)*lo+f*coat.min(axis=0)+h*np.min(impurities, axis=0),
                               (1-f-h)*hi+f*coat.max(axis=0)+h*np.max(impurities, axis=0)))
    bounds = np.array(bounds)
    return central, bounds.min(axis=0), bounds.max(axis=0)


def compositions(stress=1.):
    # Declared deterministic nuisance model, not metrological uncertainties.
    d = .005*stress
    ti = {"Ti":.90, "Al":.06, "V":.04}
    pt = {"Pt":.90, "Rh":.10}
    tiv = [{"Ti":1-a-v, "Al":a, "V":v} for a in (.06-d, .06+d) for v in (.04-d, .04+d)]
    ptv = [{"Pt":1-r, "Rh":r} for r in (.10-d,.10+d)]
    return [
        mixture(ti, tiv, 0., .001*stress),
        mixture(pt, ptv, 0., .001*stress),
        mixture({"Be":1.}, [{"Be":1.}], .002*stress, .001*stress),
        mixture({"Ti":1.}, [{"Ti":1.}], .002*stress, .005*stress),
    ]


def joint_statistic(parameters, matrix, radius, observation, sigma):
    """Profiled Gaussian statistic over the enclosing composition box."""
    theta = np.asarray(parameters, dtype=float)
    residual = abs(matrix@theta-observation)
    excess = np.maximum(0, residual-radius@abs(theta))
    return float((excess/sigma) @ (excess/sigma))


def study(stress=1.):
    materials = compositions(stress)
    matrix, radius = [], []
    for i, j in ((0,1),(2,3)):
        a, al, ah = materials[i]
        b, bl, bh = materials[j]
        contrast = a-b
        matrix.append(contrast)
        radius.append(np.maximum(contrast-(al-bh), (ah-bl)-contrast))
    matrix, radius = np.array(matrix), np.array(radius)
    eta = np.array([-1.5e-15, .3e-13])
    sigma = np.array([np.hypot(2.3,1.5)*1e-15, 1.8e-13])
    inv = np.linalg.inv(matrix)
    covariance = (inv*sigma) @ (inv*sigma).T
    center = inv@eta
    critical = chi2.ppf(.95, 2)
    ellipse_radii = np.sqrt(critical*covariance.diagonal())
    # Uniform projection bound for the union of ellipses across composition
    # uncertainty. Control the componentwise fixed-point inequality using a
    # convergent nonnegative Neumann series.
    propagation = abs(inv) @ radius
    rho = max(abs(np.linalg.eigvals(propagation)))
    box = np.linalg.solve(np.eye(2)-propagation, abs(center)+ellipse_radii) if rho < 1 else None
    return dict(matrix=matrix.tolist(), matrix_uncertainty_radius=radius.tolist(), rank=int(np.linalg.matrix_rank(matrix)),
                condition=float(np.linalg.cond(matrix)), whitened_condition=float(np.linalg.cond(matrix/sigma[:, None])),
                observation=eta.tolist(), gaussian_sigmas=sigma.tolist(), center=center.tolist(),
                ellipse_covariance=covariance.tolist(), ellipse_threshold=float(critical),
                nominal_projections=np.column_stack((center-ellipse_radii, center+ellipse_radii)).tolist(),
                uncertainty_spectral_radius=float(rho),
                union_projection_bound=None if box is None else np.column_stack((-box,box)).tolist())


if __name__ == "__main__":
    print(json.dumps(dict(baseline=study(), doubled_composition_allowance=study(2)), indent=2))
