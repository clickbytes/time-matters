"""P01 tunnelling time on the walk: scattering, clocks, Dirac reference and packets.

One tick is U = S C(theta_x) P_x with C(theta) = exp(-i theta X). A stationary
state psi_x e^{-i omega n} obeys, with M_x = e^{-iV_x} C(theta_x),

    e^{-i omega} u_{x+1} = (M_x psi_x)_u,    e^{-i omega} d_{x-1} = (M_x psi_x)_d.

Given psi_{x+1}, the pair psi_x follows (d_x from the second equation at site
x+1, then u_x from the first at site x), so the state is propagated from the
transmitted side to the incident side. That direction follows the growing
solution inside an opaque barrier and has no cancellation: t = 1/alpha is
computed to full relative accuracy even when T is 1e-30.

Conventions of protocol.md: the barrier occupies sites 0 .. L-1, the outside
solution is free for x <= -1 and for x >= L, the incident wave is chi_k e^{ikx}
extended to site 0, r is the coefficient of chi_{-k} at site 0 and t the
coefficient of chi_k at site L. Eigenvectors are flux normalised with a real,
non-negative upper component.
"""

import numpy as np

from hrcm.dispersion import X, coin

H_STEP = 1e-6
_I2 = np.eye(2)


# ---------------------------------------------------------------- free walk

def outside_k(omega, theta0):
    """Wave number in (0, pi) of the right-moving wave: cos omega = cos k cos theta."""
    return float(np.arccos(np.cos(omega) / np.cos(theta0)))


def group_velocity(omega, theta):
    """v = d omega / d k = sin k cos theta / sin omega at fixed omega."""
    k = outside_k(omega, theta)
    return float(np.sin(k) * np.cos(theta) / np.sin(omega))


def rest_rate(omega, theta):
    """d omega / d theta at fixed k: cos k sin theta / sin omega."""
    k = outside_k(omega, theta)
    return float(np.cos(k) * np.sin(theta) / np.sin(omega))


def free_carried_time(length, omega, theta):
    """L (d omega / d theta) / v: the proper time of a free stretch (protocol C2)."""
    return length * rest_rate(omega, theta) / group_velocity(omega, theta)


def eigenvector(omega, theta, direction=1):
    """Flux-normalised eigenvector of the step at frequency omega; direction +1 is chi_k, -1 is chi_{-k}.

    The upper component is real and non-negative, the probability flux
    |u|^2 - |d|^2 is +1 (right mover) or -1 (left mover).
    """
    k = direction * outside_k(omega, theta)
    step = np.diag([np.exp(-1j * k), np.exp(1j * k)]) @ coin(theta)
    ratio = -(step[0, 0] - np.exp(-1j * omega)) / step[0, 1]
    upper = 1.0 / np.sqrt(abs(1.0 - abs(ratio) ** 2))
    vector = np.array([upper, upper * ratio])
    flux = abs(vector[0]) ** 2 - abs(vector[1]) ** 2
    if np.sign(flux) != direction:
        raise ValueError("eigenvector of the wrong direction")
    return vector


# ------------------------------------------------------------ scattering

def scatter(omega, theta0, thetab, length, potential=0.0, profile=False):
    """Scattering of a unit-flux wave from the left on a barrier of `length` sites.

    potential V is the phase e^{-iV} of P_x on the barrier sites. Returns a dict with
    t, r and, if profile is true, dwell = sum ||psi_x||^2 and scalar = sum <psi_x|X|psi_x>
    over the barrier sites for the unit-flux solution (psi_x before the coin).
    """
    k = outside_k(omega, theta0)
    chi_r, chi_l = eigenvector(omega, theta0, 1), eigenvector(omega, theta0, -1)
    m_out = coin(theta0)
    m_bar = np.exp(-1j * potential) * coin(thetab)
    phase = np.exp(1j * omega)

    def back(psi_next, m_here, m_next):
        d = phase * (m_next[1, 0] * psi_next[0] + m_next[1, 1] * psi_next[1])
        u = (psi_next[0] / phase - m_here[0, 1] * d) / m_here[0, 0]
        return np.array([u, d])

    psi = chi_r.astype(complex)
    dwell = scalar = 0.0
    m_next = m_out  # site L is outside
    for _ in range(length):  # sites L-1 down to 0
        psi = back(psi, m_bar, m_next)
        m_next = m_bar
        if profile:
            dwell += float(np.vdot(psi, psi).real)
            scalar += float(np.vdot(psi, X @ psi).real)
    psi = back(psi, m_out, m_bar)  # site -1
    basis = np.column_stack([np.exp(-1j * k) * chi_r, np.exp(1j * k) * chi_l])
    alpha, beta = np.linalg.solve(basis, psi)
    result = {"t": 1.0 / alpha, "r": beta / alpha}
    if profile:
        result["dwell"] = dwell / abs(alpha) ** 2
        result["scalar"] = scalar / abs(alpha) ** 2
    return result


def _dphase(plus, minus, h):
    return float(np.angle(plus * np.conj(minus)) / (2 * h))


def _dlog(plus, minus, h):
    return float((np.log(abs(plus)) - np.log(abs(minus))) / (2 * h))


def derivatives(omega, theta0, thetab, length, h):
    """Central differences (d arg t, d ln|t|, d arg r, d ln|r|) for omega, V and theta_b."""
    runs = {
        "omega": lambda s: scatter(omega + s * h, theta0, thetab, length),
        "V": lambda s: scatter(omega, theta0, thetab, length, potential=s * h),
        "theta": lambda s: scatter(omega, theta0, thetab + s * h, length),
    }
    out = {}
    for name, run in runs.items():
        p, m = run(+1), run(-1)
        out[name] = (_dphase(p["t"], m["t"], h), _dlog(p["t"], m["t"], h),
                     _dphase(p["r"], m["r"], h), _dlog(p["r"], m["r"], h))
    return out


def _agree(a, b):
    return abs(a - b) <= max(1e-6 * max(abs(a), abs(b)), 1e-9)


CLOCK_KEYS = ("tau_phi", "tau_phiR", "tau_y", "tau_z", "tau_yR", "tau_zR",
              "tau_theta", "tau_thetaz", "tau_thetaR", "tau_thetazR")


def clocks(omega, theta0, thetab, length, h=H_STEP):
    """All clocks of one case at step h, and a flag that is true if h and 2h agree."""
    base = scatter(omega, theta0, thetab, length, profile=True)
    d1 = derivatives(omega, theta0, thetab, length, h)
    d2 = derivatives(omega, theta0, thetab, length, 2 * h)
    flat = lambda d: (d["omega"][0], d["omega"][2], *(-x for x in d["V"]), *(-x for x in d["theta"]))
    # order: dargt/dw, dargr/dw, then -d{arg t, ln t, arg r, ln r}/dV, same for theta
    a, b = flat(d1), flat(d2)
    values = {
        "tau_phi": a[0], "tau_phiR": a[1],
        "tau_y": a[2], "tau_z": a[3], "tau_yR": a[4], "tau_zR": a[5],
        "tau_theta": a[6], "tau_thetaz": a[7], "tau_thetaR": a[8], "tau_thetazR": a[9],
    }
    ok = all(_agree(x, y) for x, y in zip(a, b))
    t, r = base["t"], base["r"]
    return {"t": t, "r": r, "T": abs(t) ** 2, "R": abs(r) ** 2, "tau_D": base["dwell"],
            "tau_S": base["scalar"], **values, "derivative_ok": ok}


def sum_rules(c):
    """Relative failure of T tau_y^T + R tau_y^R = tau_D and T tau_theta^T + R tau_theta^R = tau_S."""
    y = c["T"] * c["tau_y"] + c["R"] * c["tau_yR"]
    s = c["T"] * c["tau_theta"] + c["R"] * c["tau_thetaR"]
    return abs(y - c["tau_D"]) / abs(c["tau_D"]), abs(s - c["tau_S"]) / abs(c["tau_S"])


def case_omega(theta0, thetab, f):
    return theta0 + f * (thetab - theta0)


# ------------------------------------------------- Dirac mass barrier (6.2)

def dirac_t(energy, mu0, mub, length):
    """Transmission amplitude of the Dirac mass barrier in the convention of the walk (t = e^{ikL} for mub = mu0).

    t = 1 / D with D = cos(qL) - (i/2)(xi_out/xi_in + xi_in/xi_out) sin(qL),
    xi = p/(E + mu), k^2 = E^2 - mu0^2, q^2 = E^2 - mub^2. This is t e^{ikL} of
    literature.md 6.2, whose phi_0 = arg(t e^{ikL}) = -arg D is the full phase.
    """
    k = np.sqrt(complex(energy**2 - mu0**2))
    q = np.sqrt(complex(energy**2 - mub**2))
    if abs(q) < 1e-14:
        q = 1e-14
    xi_out, xi_in = k / (energy + mu0), q / (energy + mub)
    denominator = np.cos(q * length) - 0.5j * (xi_out / xi_in + xi_in / xi_out) * np.sin(q * length)
    return 1.0 / denominator


def dirac_derivatives(energy, mu0, mub, length, h):
    """(d arg t / dE, d arg t / d mu_b) of the Dirac reference by central differences; the first includes free flight."""
    de = _dphase(dirac_t(energy + h, mu0, mub, length), dirac_t(energy - h, mu0, mub, length), h)
    dm = _dphase(dirac_t(energy, mu0, mub + h, length), dirac_t(energy, mu0, mub - h, length), h)
    return de, dm


def continuum_case(eps, h=None):
    """C4 for one epsilon: (theta0, thetab, omega) = eps (1, 3, 2), L = 2/eps.

    Returns relative errors of |t|, of the delay after removing free flight on each side
    (tau_phi - L/v_walk against d arg t_D / dE - L E/k_D) and of the mass response
    -tau_theta against d arg t_D / d mu_b (no free flight depends on theta_b).
    """
    h = h or H_STEP
    theta0, thetab, omega, length = eps, 3 * eps, 2 * eps, int(round(2 / eps))
    c = clocks(omega, theta0, thetab, length, h)
    de, dm = dirac_derivatives(omega, theta0, thetab, length, h)
    t_dirac = dirac_t(omega, theta0, thetab, length)
    delay = c["tau_phi"] - length / group_velocity(omega, theta0)
    de -= length * omega / np.sqrt(omega**2 - theta0**2)
    return {
        "eps": eps, "L": length, "abs_t_walk": abs(c["t"]), "abs_t_dirac": abs(t_dirac),
        "err_abs_t": abs(abs(c["t"]) - abs(t_dirac)) / abs(t_dirac),
        "delay_walk": delay, "delay_dirac": de, "err_delay": abs(delay - de) / abs(de),
        "mass_walk": -c["tau_theta"], "mass_dirac": dm, "err_mass": abs(-c["tau_theta"] - dm) / abs(dm),
        "derivative_ok": c["derivative_ok"],
    }


# ---------------------------------------------------------------- packets

def _walk_step(psi, cos_t, sin_t):
    """One tick on a ring: coin per site, then u to the right and d to the left."""
    u, d = psi
    phi_u = cos_t * u - 1j * sin_t * d
    phi_d = -1j * sin_t * u + cos_t * d
    return np.array([np.roll(phi_u, 1), np.roll(phi_d, -1)])


def light_cone_leak(theta0, thetab, length, ticks=80, ring=512, seed=1):
    """C5: largest probability on sites > n after n ticks, for a random start on sites -40 .. 0."""
    rng = np.random.default_rng(seed)
    offset = ring // 2
    theta = np.full(ring, theta0)
    theta[offset: offset + length] = thetab
    cos_t, sin_t = np.cos(theta), np.sin(theta)
    psi = np.zeros((2, ring), complex)
    psi[:, offset - 40: offset + 1] = rng.normal(size=(2, 41)) + 1j * rng.normal(size=(2, 41))
    psi /= np.sqrt((abs(psi) ** 2).sum())
    worst = 0.0
    for n in range(1, ticks + 1):
        psi = _walk_step(psi, cos_t, sin_t)
        beyond = (abs(psi[:, offset + n + 1:]) ** 2).sum()
        worst = max(worst, float(beyond))
    return worst


def _positive_band_vectors(ks, theta):
    """Unit-norm positive-band eigenvectors of the step at wave numbers ks, upper component real >= 0."""
    c, s = np.cos(theta), np.sin(theta)
    omega = np.arccos(np.cos(ks) * c)
    w11, w12 = np.exp(-1j * ks) * c, np.exp(-1j * ks) * (-1j * s)
    ratio = -(w11 - np.exp(-1j * omega)) / w12
    upper = 1 / np.sqrt(1 + abs(ratio) ** 2)
    return np.array([upper, upper * ratio])


def packet_centroid(theta0, thetab, length, omega, sigma_k=0.02, detector=200, ticks=None):
    """Time centroid of the density at site L + detector for a Gaussian packet started at `start`.

    The packet has positive-band spinors, Gaussian |psi(k)|^2 of width sigma_k around the k of
    omega. It starts six position widths left of the barrier on a ring of 4096 * 0.02 / sigma_k
    sites, large enough that nothing wraps.
    thetab == theta0 gives the free propagation. Returns (centroid, transmitted probability).
    """
    k0 = outside_k(omega, theta0)
    v = group_velocity(omega, theta0)
    ring = int(round(4096 * 0.02 / sigma_k))
    offset = int(0.37 * ring)
    start = -int(6 / (2 * sigma_k))
    site = length + detector
    if ticks is None:
        ticks = int(np.ceil((site - start + 8.0 / (2 * sigma_k)) / v)) + 20
    dk = 2 * np.pi / ring
    ks = k0 + dk * np.arange(-int(8 * sigma_k / dk), int(8 * sigma_k / dk) + 1)
    amp = np.exp(-((ks - k0) ** 2) / (4 * sigma_k**2))
    chi = _positive_band_vectors(ks, theta0)
    x = np.arange(ring) - offset
    phases = np.exp(1j * np.outer(ks, x - start))  # (nk, ring)
    psi = np.array([(amp * chi[0]) @ phases, (amp * chi[1]) @ phases])
    psi /= np.sqrt((abs(psi) ** 2).sum())
    theta = np.full(ring, theta0)
    theta[offset: offset + length] = thetab
    cos_t, sin_t = np.cos(theta), np.sin(theta)
    index = offset + site
    series = np.empty(ticks + 1)
    for n in range(ticks + 1):
        series[n] = (abs(psi[:, index]) ** 2).sum()
        psi = _walk_step(psi, cos_t, sin_t)
    total = series.sum()
    return float((np.arange(ticks + 1) * series).sum() / total), float(total)
