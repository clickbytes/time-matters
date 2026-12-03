"""Independent replication of P01 (tunnelling time on the walk).

Method: finite open system.  The walk is put on the segment of sites
xL = -2 ... xR = L + 1 (barrier on 0 ... L-1).  The stationary equation
(U - e^{-i omega}) psi = 0 is written site by site,

    e^{-i omega} u_x = u'_{x-1},   e^{-i omega} d_x = d'_{x+1},   psi' = C(theta_x) P_x psi,

for the equations whose neighbours lie inside the segment (u at x > xL, d at x < xR).
Two radiation conditions close the system exactly (the outside is a uniform walk):

    left  end: the right-moving part of psi_{xL} equals the incident wave e^{i k xL} chi_R,
    right end: psi_{xR} is a pure right-mover, d = (chi_d / chi_u) u.

The sparse linear system is solved by banded Gaussian elimination with partial pivoting in
mpmath (40 digits), so that even T ~ 1e-30 keeps its relative accuracy.  No transfer
matrix and no plane-wave ansatz inside the barrier is used.  Reflection r and
transmission t are the coefficients of the extrapolated outside waves
(psi_x = e^{ikx} chi_R + r e^{-ikx} chi_L at the left, psi_x = t e^{ik(x-L)} chi_R at the right),
with chi flux normalised and gauged by a real non-negative upper component.

All derivatives are central differences, h = 1e-6 (repeated at 2e-6).
"""

import mpmath as mp

mp.mp.dps = 40

I = mp.mpc(0, 1)


# ---------------------------------------------------------------- outside waves
def _eigvec(k, omega, theta0):
    """Null vector of D(k) C(theta0) - e^{-i omega}, real non-negative upper part, unit |flux|."""
    c, s = mp.cos(theta0), mp.sin(theta0)
    u = I * mp.e ** (-I * k) * s
    d = mp.e ** (-I * k) * c - mp.e ** (-I * omega)
    phase = mp.conj(u) / abs(u)
    u, d = u * phase, d * phase
    cu, cd = c * u - I * s * d, -I * s * u + c * d  # C chi
    flux = abs(cu) ** 2 - abs(cd) ** 2
    norm = mp.sqrt(abs(flux))
    return u / norm, d / norm, flux


def outside(omega, theta0):
    k = mp.acos(mp.cos(omega) / mp.cos(theta0))  # in (0, pi): right-mover has v > 0
    right = _eigvec(k, omega, theta0)
    left = _eigvec(-k, omega, theta0)
    assert right[2] > 0 > left[2]
    return k, right[:2], left[:2]


# ---------------------------------------------------------------- linear solver
def _solve(rows, rhs):
    """Sparse Gaussian elimination, rows = list of dict col -> value, partial pivoting in a window."""
    n = len(rows)
    rows = [dict(r) for r in rows]
    rhs = list(rhs)
    for j in range(n):
        cand = [i for i in range(j, min(n, j + 8)) if j in rows[i]]
        p = max(cand, key=lambda i: abs(rows[i][j]))
        rows[j], rows[p] = rows[p], rows[j]
        rhs[j], rhs[p] = rhs[p], rhs[j]
        pr = rows[j]
        piv = pr[j]
        for i in cand:
            if i == p and p != j:
                pass
        for i in range(j + 1, min(n, j + 8)):
            if j in rows[i]:
                f = rows[i][j] / piv
                for col, val in pr.items():
                    rows[i][col] = rows[i].get(col, 0) - f * val
                rows[i].pop(j)
                rhs[i] -= f * rhs[j]
    x = [mp.mpc(0)] * n
    for j in range(n - 1, -1, -1):
        acc = rhs[j]
        for col, val in rows[j].items():
            if col != j:
                acc -= val * x[col]
        x[j] = acc / rows[j][j]
    return x


# ---------------------------------------------------------------- scattering
def scatter(omega, theta0, thetab, L, V=0):
    """Return t, r and the site spinors psi_0 ... psi_{L-1} of the scattering state."""
    omega, theta0, thetab, V = (mp.mpf(a) for a in (omega, theta0, thetab, V))
    k, (ru, rd), (lu, ld) = outside(omega, theta0)
    xL, xR = -2, L + 1
    nsite = xR - xL + 1
    ew = mp.e ** (-I * omega)

    def col(x, comp):
        return 2 * (x - xL) + comp

    def local(x):
        if 0 <= x < L:
            th, ph = thetab, mp.e ** (-I * V)
        else:
            th, ph = theta0, mp.mpf(1)
        return mp.cos(th), mp.sin(th), ph

    # left condition: row 0 of inv([chi_R chi_L]) acting on psi_{xL}
    det = ru * ld - rd * lu
    inv0 = (ld / det, -lu / det)
    rows, rhs = [], []
    rows.append({col(xL, 0): inv0[0], col(xL, 1): inv0[1]})
    rhs.append(mp.e ** (I * k * xL))
    for x in range(xL, xR):
        # d_x equation
        c, s, ph = local(x + 1)
        rows.append(
            {
                col(x, 1): ew,
                col(x + 1, 0): I * ph * s,
                col(x + 1, 1): -ph * c,
            }
        )
        rhs.append(mp.mpf(0))
        # u_{x+1} equation
        c, s, ph = local(x)
        rows.append(
            {
                col(x + 1, 0): ew,
                col(x, 0): -ph * c,
                col(x, 1): I * ph * s,
            }
        )
        rhs.append(mp.mpf(0))
    rows.append({col(xR, 1): mp.mpf(1), col(xR, 0): -rd / ru})
    rhs.append(mp.mpf(0))
    sol = _solve(rows, rhs)
    psi = {x: (sol[col(x, 0)], sol[col(x, 1)]) for x in range(xL, xR + 1)}
    t = psi[xR][0] * mp.e ** (-I * k * (xR - L)) / ru
    inv1 = (-rd / det, ru / det)
    b = inv1[0] * psi[xL][0] + inv1[1] * psi[xL][1]
    r = b * mp.e ** (I * k * xL)
    return t, r, [psi[x] for x in range(0, L)]


# ---------------------------------------------------------------- clocks
def _darg(a, b, h):
    return mp.arg(a / b) / (2 * h)


def _dlog(a, b, h):
    return mp.log(abs(a) / abs(b)) / (2 * h)


def clocks(theta0, thetab, L, f, h=mp.mpf("1e-6")):
    h = mp.mpf(h)
    omega = mp.mpf(theta0) + mp.mpf(f) * (mp.mpf(thetab) - mp.mpf(theta0))
    t0, r0, psi = scatter(omega, theta0, thetab, L)
    T, R = abs(t0) ** 2, abs(r0) ** 2
    dwell = sum(abs(u) ** 2 + abs(d) ** 2 for u, d in psi)
    scal = sum(2 * mp.re(mp.conj(u) * d) for u, d in psi)
    tp, rp, _ = scatter(omega + h, theta0, thetab, L)
    tm, rm, _ = scatter(omega - h, theta0, thetab, L)
    out = {"T": T, "R": R, "tau_D": dwell, "tau_S": scal}
    out["tau_phi"] = _darg(tp, tm, h)
    out["tau_phiR"] = _darg(rp, rm, h)
    tp, rp, _ = scatter(omega, theta0, thetab, L, V=h)
    tm, rm, _ = scatter(omega, theta0, thetab, L, V=-h)
    out["tau_y"], out["tau_yR"] = -_darg(tp, tm, h), -_darg(rp, rm, h)
    out["tau_z"], out["tau_zR"] = -_dlog(tp, tm, h), -_dlog(rp, rm, h)
    tp, rp, _ = scatter(omega, theta0, mp.mpf(thetab) + h, L)
    tm, rm, _ = scatter(omega, theta0, mp.mpf(thetab) - h, L)
    out["tau_th"], out["tau_thR"] = -_darg(tp, tm, h), -_darg(rp, rm, h)
    out["tau_thz"], out["tau_thzR"] = -_dlog(tp, tm, h), -_dlog(rp, rm, h)
    out["omega"] = omega
    return out


def sum_rules(c):
    """Relative residuals of T tau_y^T + R tau_y^R = tau_D and T tau_th^T + R tau_th^R = tau_S."""
    a = c["T"] * c["tau_y"] + c["R"] * c["tau_yR"]
    b = c["T"] * c["tau_th"] + c["R"] * c["tau_thR"]
    return abs(a - c["tau_D"]) / abs(c["tau_D"]), abs(b - c["tau_S"]) / abs(c["tau_S"])


# ---------------------------------------------------------------- evanescent weight
def evanescent_weight(omega, thetab):
    """<chi|X|chi>/<chi|chi> of the decaying eigenvector of the uniform walk with theta = thetab, omega < thetab."""
    omega, thetab = mp.mpf(omega), mp.mpf(thetab)
    kappa = mp.acosh(mp.cos(omega) / mp.cos(thetab))
    k = I * kappa  # psi ~ e^{ikx} = e^{-kappa x}
    c, s = mp.cos(thetab), mp.sin(thetab)
    u = I * mp.e ** (-I * k) * s
    d = mp.e ** (-I * k) * c - mp.e ** (-I * omega)
    # null-vector check of D(k) C chi = e^{-i omega} chi
    res_u = mp.e ** (-I * k) * (c * u - I * s * d) - mp.e ** (-I * omega) * u
    res_d = mp.e ** (I * k) * (-I * s * u + c * d) - mp.e ** (-I * omega) * d
    ratio = 2 * mp.re(mp.conj(u) * d) / (abs(u) ** 2 + abs(d) ** 2)
    return ratio, max(abs(res_u), abs(res_d)), mp.tan(omega) / mp.tan(thetab)
