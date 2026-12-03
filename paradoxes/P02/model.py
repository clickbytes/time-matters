"""P02: first detection of a carrier on the walk (protocol.md, frozen).

Walk U = S C(theta) on a ring (coin first, then the shift: u moves right, d
moves left). Plane waves exp(i(k x - omega n)) with cos(omega) = cos(k) cos(theta).
The detector is partial absorption of strength gamma on the two amplitudes of
site D after every tick.
"""

from dataclasses import dataclass

import numpy as np

from hrcm.dispersion import split_momentum_at_speed

N_RING = 16384          # sites x = -N/2 ... N/2 - 1; nothing wraps in 6000 ticks
SITE_D = 0              # detector site
X0 = -300               # packet centre
CAP = 6000              # tick cap of the protocol
PASSED = 0.999          # stop when detected + passed reaches this
OCC_FLOOR = 1e-20       # sites with smaller initial probability count as empty
GAMMAS = (0.01, 0.03, 0.1, 0.3, 1.0)
THETAS = (0.1, 0.3)
SPEEDS = (0.3, 0.6)
SIGMAS = (10, 30)
TV_DEPENDENCE = 0.05    # D1 threshold
FOLLOW_MAX = 0.05       # D2, D3: distance of the followed candidate
FOLLOW_RATIO = 0.5      # D2, D3: and less than this fraction of the next one
LIGHT_FLOOR = 1e-12     # D4: earliest tick with F above this


def tag(x):
    """0.03 -> '0p03' (names without a dot)."""
    return f"{x:g}".replace(".", "p")


@dataclass(frozen=True)
class State:
    theta: float
    sigma_x: float
    speeds: tuple

    @property
    def kind(self):
        return "single" if len(self.speeds) == 1 else "pair"

    @property
    def name(self):
        v = "_".join(tag(s) for s in self.speeds)
        return f"{self.kind}_t{tag(self.theta)}_v{v}_s{tag(self.sigma_x)}"

    @property
    def momenta(self):
        return tuple(split_momentum_at_speed(v, self.theta, 0.0) for v in self.speeds)


def grid_states():
    """The 8 single packets and the 4 two-packet states of the protocol."""
    states = [State(t, s, (v,)) for t in THETAS for v in SPEEDS for s in SIGMAS]
    states += [State(t, s, SPEEDS) for t in THETAS for s in SIGMAS]
    return states


# ----------------------------------------------------------------- dispersion

def omega(k, theta):
    return np.arccos(np.cos(k) * np.cos(theta))


def velocity(k, theta):
    return np.sin(k) * np.cos(theta) / np.sin(omega(k, theta))


def band_vector(k, theta):
    """Positive-band eigenvector chi_+(k) of U(k) = diag(e^-ik, e^ik) C(theta), eigenvalue e^-i omega.

    Gauge: real, positive upper component (never zero for theta != 0).
    """
    w = omega(k, theta)
    lower = 1j * (np.exp(1j * (k - w)) - np.cos(theta)) / np.sin(theta)
    norm = np.sqrt(1 + np.abs(lower) ** 2)
    return 1 / norm, lower / norm


def amplitude(k, state):
    """a(k): sum of the Gaussians exp(-(k-k0)^2 sigma^2) of the speeds, centred at X0."""
    total = sum(np.exp(-((k - k0) ** 2) * state.sigma_x**2) for k0 in state.momenta)
    return total * np.exp(-1j * k * X0)


def initial_state(state, n_ring=N_RING):
    """Amplitudes (u, d) on the ring: sum_k a(k) chi_+(k) e^{ikx}; empty sites (< OCC_FLOOR) are zeroed."""
    k = 2 * np.pi * np.fft.fftfreq(n_ring)
    a = amplitude(k, state) * np.exp(-1j * k * (n_ring // 2))
    cu, cd = band_vector(k, state.theta)
    u = n_ring * np.fft.ifft(a * cu)
    d = n_ring * np.fft.ifft(a * cd)
    for _ in range(2):
        p = np.abs(u) ** 2 + np.abs(d) ** 2
        keep = p / p.sum() >= OCC_FLOOR
        u, d = np.where(keep, u, 0), np.where(keep, d, 0)
    norm = np.sqrt((np.abs(u) ** 2 + np.abs(d) ** 2).sum())
    return u / norm, d / norm


def rightmost_site(u, d, n_ring=N_RING):
    """Rightmost initially occupied site, as an x coordinate."""
    occupied = np.nonzero(np.abs(u) ** 2 + np.abs(d) ** 2)[0]
    return int(occupied.max()) - n_ring // 2


# ----------------------------------------------------------------------- walk

def run_walk(u, d, theta, gamma, cap, n_ring=N_RING, record=False, stop=True):
    """Evolve with an absorber of strength gamma at SITE_D.

    Returns a dict: F (removed probability per tick, ticks 1..n), detected,
    remaining, the largest |detected + remaining - 1| over the ticks, the number
    of ticks run and, with record, J, rho and kin of the undetected evolution
    (meant for gamma = 0).
    """
    u, d = u.copy(), d.copy()
    c, s = np.cos(theta), np.sin(theta)
    jd = n_ring // 2 + SITE_D
    keep = np.sqrt(1 - gamma)
    flux = np.zeros(cap)
    rho = np.zeros(cap)
    kin = np.zeros(cap)
    removed = np.zeros(cap)
    detected = 0.0
    error = 0.0
    total = 1.0
    ran = 0
    for n in range(1, cap + 1):
        a = c * u - 1j * s * d
        b = c * d - 1j * s * u
        if record:
            flux[n - 1] = abs(a[jd - 1]) ** 2 - abs(b[jd]) ** 2
        u, d = np.roll(a, 1), np.roll(b, -1)
        at_d = abs(u[jd]) ** 2 + abs(d[jd]) ** 2
        if record:
            rho[n - 1] = at_d
            kin[n - 1] = abs(u[jd] - u[jd - 1]) ** 2 + abs(d[jd] - d[jd - 1]) ** 2
        if gamma > 0:
            removed[n - 1] = gamma * at_d
            detected += gamma * at_d
            u[jd] *= keep
            d[jd] *= keep
        p = u.real**2 + u.imag**2 + d.real**2 + d.imag**2
        total = p.sum()
        error = max(error, abs(detected + total - 1))
        ran = n
        if stop and detected + p[jd + 1:].sum() >= PASSED:
            break
    result = {"F": removed[:ran], "detected": detected, "remaining": total, "error": error, "ticks": ran,
              "transmitted": float(p[jd:].sum())}
    if record:
        result.update(J=flux[:ran], rho=rho[:ran], kin=kin[:ran])
    return result


def kijowski(state, ticks, dk=1e-4, chunk=250):
    """Pi_K(n), n = 1..ticks, unnormalised: |int_{v>0} sqrt(v) a(k) e^{i(kD - omega n)} dk|^2 / (2 pi)."""
    k_hi = min(np.pi, max(state.momenta) + 6 / state.sigma_x)
    k = (np.arange(int(np.ceil(k_hi / dk))) + 0.5) * dk
    weight = np.sqrt(velocity(k, state.theta)) * amplitude(k, state) * np.exp(1j * k * SITE_D) * dk
    w = omega(k, state.theta)
    out = np.empty(ticks)
    for start in range(0, ticks, chunk):
        n = np.arange(start + 1, min(start + chunk, ticks) + 1)
        out[start:start + len(n)] = np.abs(np.exp(-1j * np.outer(n, w)) @ weight) ** 2 / (2 * np.pi)
    return out


# ------------------------------------------------------------------ distances

def normalised(x):
    return x / x.sum()


def tv(p, q):
    return 0.5 * float(np.abs(p - q).sum())


def mean_tick(p):
    """Mean of a normalised distribution over ticks 1..len."""
    return float((np.arange(1, len(p) + 1) * p).sum())


def pad(x, length):
    out = np.zeros(length)
    out[:len(x)] = x
    return out


def follows(distances):
    """D2/D3 rule on a dict name -> distance: the name of the closest candidate if it is
    below FOLLOW_MAX and below FOLLOW_RATIO of the next one, else None."""
    order = sorted(distances, key=distances.get)
    best, second = distances[order[0]], distances[order[1]]
    if best < FOLLOW_MAX and best < FOLLOW_RATIO * second:
        return order[0]
    return None


def analyse(state, n_ring=N_RING, cap=CAP, gammas=GAMMAS):
    """Everything the protocol asks for one state: raw series and the scalar results."""
    u0, d0 = initial_state(state, n_ring)
    x_right = rightmost_site(u0, d0, n_ring)
    light_tick = SITE_D - x_right          # first tick at which D can hold amplitude
    runs = {g: run_walk(u0, d0, state.theta, g, cap, n_ring) for g in gammas}
    length = max(r["ticks"] for r in runs.values())
    ref = run_walk(u0, d0, state.theta, 0.0, length, n_ring, record=True, stop=False)
    series = {f"F_g{tag(g)}": pad(runs[g]["F"], length) for g in gammas}
    series["J"] = ref["J"]
    rho = normalised(ref["rho"])
    kin = normalised(ref["kin"])
    pik = normalised(kijowski(state, length))
    series.update(rho=rho, PiK=pik, kin=kin)
    jpos = np.maximum(ref["J"], 0)
    cand = {"rho": rho, "J": normalised(jpos), "PiK": pik, "kin": kin}
    hat = {g: normalised(series[f"F_g{tag(g)}"]) for g in gammas if series[f"F_g{tag(g)}"].sum() > 0}
    out = {"state": state, "ticks": length, "x_right": x_right, "light_tick": light_tick, "series": series,
           "runs": runs, "ref": ref, "cand": cand, "hat": hat,
           "jpos": float(jpos.sum()), "jneg": float(np.maximum(-ref["J"], 0).sum()),
           "start_right": float((np.abs(u0) ** 2 + np.abs(d0) ** 2)[n_ring // 2 + SITE_D:].sum())}
    return out


def expected_arrival(state):
    """(D - x0) / v0 for a single packet."""
    return (SITE_D - X0) / state.speeds[0]
