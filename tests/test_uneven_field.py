"""The uneven field: the walk with a random rest phase, its continuum limit and the bounds (issue #4).

Small rings and few realisations; the full tables are in directions/d1-duration/uneven-field/lattice.csv.
Numbers in the Part B tests are synthetic inputs of the formulas, not experimental data.
"""

import csv
import math
from pathlib import Path

import numpy as np
import pytest

from hrcm import uneven_field as uf
from hrcm.constants import C, HBAR

STUDY = Path(__file__).resolve().parents[1] / "directions" / "d1-duration" / "uneven-field"
SMALL = uf.Geometry(n=512, s=16.0, x0=100, lc=4.0)


# ---------------------------------------------------------------- the uniform walk


@pytest.mark.parametrize("k,theta0", [(0.05, 0.1), (0.4, 0.2), (-0.7, 0.3), (1.9, 0.15)])
def test_dispersion_and_eigenvector(k, theta0):
    w = uf.omega(k, theta0)
    assert math.cos(w) == pytest.approx(math.cos(k) * math.cos(theta0), abs=1e-14)
    chi = uf.eigenvector(k, theta0)
    assert np.linalg.norm(chi) == pytest.approx(1.0, abs=1e-14)
    assert np.allclose(uf.step_matrix(k, theta0) @ chi, np.exp(-1j * w) * chi, atol=1e-13)
    h = 1e-6
    assert uf.velocity(k, theta0) == pytest.approx((uf.omega(k + h, theta0) - uf.omega(k - h, theta0)) / (2 * h), rel=1e-7)
    assert uf.rate_d(k, theta0) == pytest.approx((uf.omega(k, theta0 + h) - uf.omega(k, theta0 - h)) / (2 * h), rel=1e-7)


@pytest.mark.parametrize("k,theta0", [(0.05, 0.1), (0.2, 0.1), (0.1, 0.2), (0.4, 0.2)])
def test_unit_vector_and_matrix_elements(k, theta0):
    chi = uf.eigenvector(k, theta0)
    pauli = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]])]
    bloch = np.array([(chi.conj() @ p @ chi).real for p in pauli])
    assert np.linalg.norm(bloch) == pytest.approx(1.0, abs=1e-13)      # the unit vector of D1-060
    forward, backward = uf.matrix_elements(k, theta0)
    assert forward == pytest.approx(float(uf.rate_d(k, theta0)), rel=1e-12)    # D, so its square is D^2
    assert forward**2 == pytest.approx(float(uf.rate_d(k, theta0)) ** 2, rel=1e-12)
    assert backward == pytest.approx(1.0, abs=1e-12)


def test_fast_step_equals_the_reference_step():
    rng = np.random.default_rng(1)
    n = 64
    u, d = rng.standard_normal((2, 2, 3, n)) + 1j * rng.standard_normal((2, 2, 3, n))
    theta = 0.3 * (1 + 0.5 * rng.standard_normal((2, 3, n)))
    walker = uf.Walker(u, d)
    c, s = uf.Walker.coefficients(theta)
    for _ in range(5):
        walker.step(c, s)
        u, d = uf.reference_step(u, d, theta)
    assert np.allclose(walker.u, u, atol=1e-13)
    assert np.allclose(walker.d(), d, atol=1e-13)


def test_the_packet_is_on_the_positive_branch_and_moves_at_the_group_velocity():
    theta0, k0 = 0.2, 0.4
    u, d = uf.packet(k0, theta0, SMALL)
    assert (abs(u) ** 2 + abs(d) ** 2).sum() == pytest.approx(1.0, abs=1e-13)
    assert uf.positive_branch_weight(u, d, theta0, SMALL, negative=True) < 1e-12
    x = np.arange(SMALL.n)

    def centre(a, b):
        return float(((abs(a) ** 2 + abs(b) ** 2) * x).sum())

    walker = uf.Walker(u[None, None], d[None, None])
    c, s = uf.Walker.coefficients(np.full((1, 1, SMALL.n), theta0))
    start = centre(u, d)
    for _ in range(100):
        walker.step(c, s)
    moved = centre(walker.u[0, 0], walker.d()[0, 0]) - start
    assert moved / 100 == pytest.approx(float(uf.velocity(k0, theta0)), abs=0.01)


# ---------------------------------------------------------------- patterns


def test_the_structure_factor_of_the_kernel_actually_used():
    geom = uf.GEOMETRY
    corr = uf.correlation("smooth", geom)
    x = np.arange(0, 40)
    assert corr[0] == pytest.approx(1.0, abs=1e-13)
    assert np.allclose(corr[x], np.exp(-(x**2) / (2 * geom.lc**2)), atol=1e-9)
    assert uf.structure_factor("smooth", 0.0, geom) == pytest.approx(math.sqrt(2 * math.pi) * geom.lc, rel=1e-8)
    assert uf.structure_factor("smooth", 0.4, geom) == pytest.approx(
        math.sqrt(2 * math.pi) * geom.lc * math.exp(-0.5 * (0.4 * geom.lc) ** 2), rel=1e-6)
    assert uf.structure_factor("white", 0.7) == 1.0
    # on the grid of the ring: Chat(q) = |ghat(q)|^2 / sum g^2
    g = uf.kernel(geom)
    ghat = np.abs(np.fft.rfft(g)) ** 2 / (g @ g)
    assert uf.structure_factor("smooth", 2 * np.pi * 5 / geom.n, geom) == pytest.approx(ghat[5], rel=1e-9)


def test_the_variance_of_both_patterns_and_the_stream_does_not_depend_on_the_batch():
    sigma = 0.3
    for kind in ("white", "smooth"):
        eps = uf.draw_pattern(kind, sigma, uf.rng_for(7, 0), 400, SMALL)
        assert eps.var() == pytest.approx(sigma**2, rel=0.03)
        assert abs(eps.mean()) < 0.01
        whole = uf.draw_pattern(kind, sigma, uf.rng_for(7, 0), 10, SMALL)
        rng = uf.rng_for(7, 0)
        parts = np.concatenate([uf.draw_pattern(kind, sigma, rng, 3, SMALL), uf.draw_pattern(kind, sigma, rng, 7, SMALL)])
        assert np.array_equal(whole, parts)
    eps = uf.draw_pattern("smooth", 1.0, uf.rng_for(7, 0), 2000, SMALL)
    assert (eps[:, 0] * eps[:, 4]).mean() == pytest.approx(math.exp(-16 / (2 * 16)), abs=0.06)   # C(4) = exp(-x^2 / 2 lc^2)


def test_correlated_tracks():
    a, b = uf.draw_tracks("white", 0.2, 0.5, uf.rng_for(3, 0), uf.rng_for(3, 1), 300, SMALL)
    assert np.corrcoef(a.ravel(), b.ravel())[0, 1] == pytest.approx(0.5, abs=0.02)
    assert b.var() == pytest.approx(0.04, rel=0.05)


def test_the_grid_and_the_choice_of_the_smooth_cases_of_l3():
    cases = uf.grid()
    assert [c.case for c in cases] == list(range(43))
    assert [sum(c.group == g for c in cases) for g in ("L1 smooth", "L1 white", "L2", "L3", "L4", "L5")] == [16, 8, 8, 2, 8, 1]
    for c in cases:
        if c.group == "L3":
            p = uf.predictions(c.theta0, c.k0, "smooth", c.sigma)
            assert p["chat2k"] < 0.01 * p["chat0"]


# ---------------------------------------------------------------- the laws of the walk on small rings


def test_l5_no_gap_gives_unit_overlap_at_every_tick():
    ticks = np.arange(10, 101, 10)
    c, worst = uf.pair_overlaps(0.0, 0.2, "white", 0.2, 0.0, uf.rng_for(1, 0), uf.rng_for(1, 1), ticks,
                                n_real=6, batch=3, geom=SMALL, check_every_tick=True)
    assert worst < 1e-12
    assert np.abs(c - 1).max() < 1e-12


def test_identical_fields_give_unit_overlap():
    c = uf.time_overlaps(0.2, 0.1, 0.5, 1.0, uf.rng_for(1, 0), uf.rng_for(1, 1), [20, 40], n_real=4, batch=2, geom=SMALL)
    assert np.abs(c - 1).max() < 1e-12


@pytest.mark.parametrize("theta0,k0,sigma,rho", [(0.1, 0.0, 0.5, 0.0), (0.1, 0.2, 0.5, 0.5)])
def test_l4_control_in_time_matches_its_exact_formula(theta0, k0, sigma, rho):
    ticks = np.arange(20, 201, 20)
    c = uf.time_overlaps(theta0, k0, sigma, rho, uf.rng_for(4, 0), uf.rng_for(4, 1), ticks, n_real=400, batch=40, geom=SMALL)
    fit = uf.bootstrap(c, ticks, uf.rng_for(4, 2), uf.fit_mask(ticks, 1e-9))
    exact = np.exp(-uf.l4_rate(theta0, sigma, rho) * ticks)
    assert np.all(np.abs(fit["value"] - exact) < np.maximum(4 * fit["se"], 1e-3))
    assert fit["gamma"] == pytest.approx(uf.l4_rate(theta0, sigma, rho), abs=4 * fit["gamma_se"])


def _side_by_side(sigma, seed):
    theta0, k0 = 0.2, 0.1
    ticks = np.arange(20, 201, 20)
    pred = uf.predictions(theta0, k0, "white", sigma, SMALL)
    c, _ = uf.pair_overlaps(theta0, k0, "white", sigma, 0.0, uf.rng_for(seed, 0), uf.rng_for(seed, 1), ticks,
                            n_real=300, batch=30, geom=SMALL)
    fit = uf.bootstrap(c, ticks, uf.rng_for(seed, 2), uf.fit_mask(ticks, 1e-9))
    return fit["gamma"], pred["gamma_f"] + pred["gamma_b"]


def test_side_by_side_rate_has_the_predicted_order_and_scales_with_sigma_squared():
    low, pred_low = _side_by_side(0.1, 11)
    high, pred_high = _side_by_side(0.2, 12)
    assert 0.75 < low / pred_low < 1.35
    assert 0.75 < high / pred_high < 1.35
    assert 3.0 < high / low < 5.2
    assert pred_high / pred_low == pytest.approx(4.0, rel=1e-12)


def test_the_rate_follows_the_theta0_dependence_of_the_prediction():
    ticks = np.arange(20, 201, 20)
    fits, preds = [], []
    for theta0 in (0.1, 0.2):
        pred = uf.predictions(theta0, 0.3, "white", 0.2, SMALL)
        c, _ = uf.pair_overlaps(theta0, 0.3, "white", 0.2, 0.0, uf.rng_for(13, 0), uf.rng_for(13, 1), ticks,
                                n_real=300, batch=30, geom=SMALL)
        fits.append(uf.bootstrap(c, ticks, uf.rng_for(13, 2), uf.fit_mask(ticks, 1e-9))["gamma"])
        preds.append(pred["gamma_f"] + pred["gamma_b"])
    assert 0.75 < (fits[1] / fits[0]) / (preds[1] / preds[0]) < 1.33
    assert 2.5 < preds[1] / preds[0] < 6        # of order theta0^2 (D and v change with theta0 as well)


def test_reflected_weight_grows_as_gamma_b_n():
    theta0, k0, sigma = 0.2, 0.4, 0.2
    ticks = np.arange(10, 51, 10)
    weights = uf.reflected_weights(theta0, k0, "white", sigma, uf.rng_for(5, 0), ticks, n_real=120, batch=20, geom=SMALL)
    pred = uf.predictions(theta0, k0, "white", sigma, SMALL)
    fit = uf.bootstrap(weights, ticks, uf.rng_for(5, 2), np.ones(len(ticks), bool), mode="weight")
    assert 0.7 < fit["gamma"] / pred["gamma_b"] < 1.2


# ---------------------------------------------------------------- Part C


M, SIG, L, W = 1e-26, 3e-13, 2e-6, 3.7e5


@pytest.mark.parametrize("d_par,d_perp", [(0.0, 0.5 * L), (0.0, 3 * L), (7 * L, 3 * L), (7 * L, 0.0), (0.0, 0.0)])
def test_c1_formula_against_quadrature(d_par, d_perp):
    T = 30000 * L / W
    exact = uf.phase_variance_quadrature(M, SIG, L, T, W, d_par, d_perp)
    formula = uf.phase_variance(M, SIG, L, T, W, d_perp)    # the part of d along w does not enter
    assert exact == pytest.approx(formula, rel=2e-3, abs=1e-3 * uf.phase_variance(M, SIG, L, T, W, 10 * L))   # end effects of a delay d_par / w


def test_c1_visibility_and_c3_limit():
    T = 5e-3
    var = uf.phase_variance(M, SIG, L, T, W, 50 * L)
    assert uf.visibility_ratio(var) == pytest.approx(math.exp(-var / 2))
    # C3: for d_perp >> l the exponent is the lattice rate Gamma_f n with D = 1, rho = 0, after the change of units
    a, dt = 1e-9, 1e-12
    theta0, v, chat0, n = M * C**2 / HBAR * dt, W * dt / a, math.sqrt(2 * math.pi) * L / a, T / dt
    assert uf.lattice_exponent(theta0, SIG, chat0, v, n) == pytest.approx(var / 2, rel=1e-12)
    assert uf.continuum_exponent(M, SIG, L, T, W) == pytest.approx(var / 2, rel=1e-12)


def test_c2_tensor_against_quadrature_and_the_heating():
    wvec = np.array([1.0, 2.0, 2.0]) * 1.2e5
    formula = uf.momentum_diffusion(M, SIG, L, wvec)
    quad = uf.momentum_diffusion_quadrature(M, SIG, L, wvec)
    assert np.allclose(quad, formula, rtol=1e-4, atol=1e-6 * formula.max())
    w_hat = wvec / np.linalg.norm(wvec)
    assert np.linalg.norm(formula @ w_hat) < 1e-12 * formula.max()       # nothing along w
    assert np.trace(formula) == pytest.approx(2 * (M * C**2) ** 2 * SIG**2 * math.sqrt(2 * math.pi) / (L * np.linalg.norm(wvec)), rel=1e-12)
    h = uf.heating_per_mass(SIG, L, np.linalg.norm(wvec))
    assert uf.heating_from_tensor(formula, M) == pytest.approx(h, rel=1e-12)
    assert uf.heating_from_tensor(quad, M) == pytest.approx(h, rel=1e-4)


@pytest.mark.parametrize("l,w,sigma", [(1e-6, 3.7e5, 1e-12), (2.5e-4, 1.0e5, 3e-14)])
def test_heating_equals_lambda_eq_hbar_squared_over_m0_squared_l_squared(l, w, sigma):
    h = uf.heating_per_mass(sigma, l, w)
    lam = uf.collapse_rate_equivalent(l, sigma, w)
    assert h == pytest.approx(lam * HBAR**2 / (uf.M_U**2 * l**2), rel=1e-12)


# ---------------------------------------------------------------- Part B


DATA = dict(frame=dict(w_m_per_s=3.7e5),
            interferometer=[dict(name="synthetic big", mass_kg=1e-24, time_s=1e-2, separation_m=1e-6, size_m=1e-9,
                                 visibility_ratio=0.5, source="test"),
                            dict(name="synthetic small", mass_kg=1e-26, time_s=1e-3, separation_m=1e-7, size_m=1e-10,
                                 visibility_ratio=0.9, source="test")],
            heating=[dict(name="synthetic gas", h_max_w_per_kg=1e-9, size_m=1e-10, source="test")])


def test_b1_bound_makes_the_variance_equal_to_two_ln_one_over_f():
    w = 3.7e5
    for l in (1e-8, 1e-6, 1e-4):
        e = DATA["interferometer"][0]
        s = uf.interferometer_bound(l, e["mass_kg"], e["time_s"], e["separation_m"], e["visibility_ratio"], w)
        var = uf.phase_variance(e["mass_kg"], s, l, e["time_s"], w, e["separation_m"] / math.sqrt(2))
        assert var == pytest.approx(2 * math.log(1 / e["visibility_ratio"]), rel=1e-12)
    with pytest.raises(ValueError):
        uf.interferometer_bound(1e-6, 1e-24, 1e-2, 1e-6, 1.0, w)


def test_b2_bound_and_m_1s():
    w, l = 3.7e5, 1e-5
    s = uf.heating_bound(l, 1e-9, w)
    assert uf.heating_per_mass(s, l, w) == pytest.approx(1e-9, rel=1e-12)
    m = uf.mass_one_second(l, s, w)
    # at M_1s, two paths well beyond l apart lose e^-1 of the visibility in one second
    assert uf.phase_variance(m, s, l, 1.0, w, 100 * l) / 2 == pytest.approx(1.0, rel=1e-12)
    assert m == pytest.approx(HBAR / C**2 * math.sqrt(w / (math.sqrt(2 * math.pi) * l * s**2)), rel=1e-12)


def test_flags_and_the_row_of_the_smallest_bound():
    r = uf.sphere_radius(1e-15)
    assert uf.point_like(1e-15, 2.0001 * r) and not uf.point_like(1e-15, 1.9999 * r)
    rows = {l: uf.bounds_row(l, DATA) for l in (1e-8, 1e-6, 1e-4)}
    for l, row in rows.items():
        cands = uf.candidate_bounds(l, DATA)
        assert row["sigma_max"] == min(c[0] for c in cands)
        assert row["point_ok"] == (row["size_m"] < l)
        assert row["counts"] == (row["point_ok"] and row["point_like"])
        assert row["m_1s_u"] == pytest.approx(row["m_1s_kg"] / uf.M_U)
        assert row["lambda_eq"] == pytest.approx(uf.collapse_rate_equivalent(l, row["sigma_max"], 3.7e5))
    assert len(uf.bounds_table(DATA)) == 13
    assert uf.L_GRID[0] == pytest.approx(1e-9) and uf.L_GRID[-1] == pytest.approx(1e-3)


def test_event_rule_and_experiments_file(tmp_path):
    mk = lambda kg, l=1e-7, counts=True: dict(m_1s_kg=kg, l_m=l, counts=counts)  # noqa: E731
    assert uf.event_rule([mk(1e5 * uf.M_U), mk(1.0)]) == "open and within reach"
    assert uf.event_rule([mk(1e-12), mk(1.0)]) == "open, out of reach"
    assert uf.event_rule([mk(1e-6), mk(1.0)]) == "closed"
    assert uf.event_rule([mk(1e-30, counts=False)]) == "no row with both flags"
    # addendum 1: a light M_1s counts only at a correlation length of at most 266 nm
    assert uf.event_rule([mk(1e5 * uf.M_U, l=1e-3), mk(1.0)]) == "not decided by the rule"
    assert uf.event_rule([mk(1e5 * uf.M_U, l=1e-3), mk(1e-12)]) == "open, out of reach"
    assert uf.event_rule([mk(1e5 * uf.M_U, l=2.66e-7)]) == "open and within reach"
    path = tmp_path / "experiments.toml"
    path.write_text('[frame]\nw_m_per_s = 3.7e5\nsource = "x"\n[[heating]]\nname = "a"\nh_max_w_per_kg = 1e-9\n'
                    'size_m = 1e-10\nsource = "x"\n')
    assert uf.load_experiments(path)["heating"][0]["name"] == "a"
    path.write_text('[frame]\nw_m_per_s = 3.7e5\n[[heating]]\nname = "a"\n')
    with pytest.raises(ValueError):
        uf.load_experiments(path)


# ---------------------------------------------------------------- the stored table


def test_a_cheap_case_of_the_stored_table_is_reproduced_from_its_seed():
    case = next(c for c in uf.grid() if c.group == "L2" and c.theta0 == 0.2 and c.k0 == 0.4 and c.sigma == 0.2)
    with open(STUDY / "lattice.csv", newline="") as handle:
        stored = next(r for r in csv.DictReader(handle) if int(r["case"]) == case.case)
    row, vis = uf.run_case(case)
    for key in ("theta0", "k0", "sigma", "v", "D", "gamma_f", "gamma_b", "gamma_pred", "gamma_fit", "gamma_se"):
        assert float(stored[key]) == pytest.approx(row[key], rel=1e-7), key
    assert int(stored["n_fit"]) == row["n_fit"]
    assert stored["eligible"] == str(row["eligible"]) and stored["passed"] == str(row["passed"])
    with open(STUDY / "visibility.csv", newline="") as handle:
        rows = [r for r in csv.DictReader(handle) if int(r["case"]) == case.case]
    assert [int(r["tick"]) for r in rows] == [v["tick"] for v in vis]
    assert [float(r["R"]) for r in rows] == pytest.approx([v["R"] for v in vis], rel=1e-7)
