import csv

import numpy as np
import pytest

from paradoxes.P14 import model, run

RESULTS = run.RESULTS


def cell(name, case, column):
    with open(RESULTS / name, encoding="utf-8", newline="") as handle:
        rows = [r for r in csv.DictReader(handle) if r["case"] == case]
    return float(rows[0][column])


def test_c1_no_internal_splitting_gives_unit_visibility():
    ns = np.arange(0, 301)
    for case in (model.Case("S", 0.0, 1e-2), model.Case("V", 0.0, 0.3)):
        assert np.abs(model.Levels(case).visibility(ns) - 1).max() <= 1e-12


def test_c2_no_path_difference_gives_unit_visibility():
    ns = np.arange(0, 301)
    for case in (model.Case("S", 1e-2, 0.0), model.Case("V", 1e-2, 0.0)):
        assert np.abs(model.Levels(case).visibility(ns) - 1).max() <= 1e-10


def test_cos_law_in_case_s_on_a_short_run():
    case = model.Case("S", 1e-2, 1e-2)
    lev = model.Levels(case)
    ns = np.arange(0, 4001, 100)
    pred = lev.prediction(ns)
    assert np.allclose(pred, np.abs(np.cos(ns * 1e-2 * 1e-2 * model.THETA / 2)), atol=1e-12)
    assert np.abs(lev.visibility(ns) - pred).max() <= 1e-5
    assert (1 - pred).max() > 1e-3  # the run is sensitive to the effect


def test_first_zero_of_case_s_matches_the_prediction():
    n_walk, _, n_pred, _, _ = model.first_zeros(model.Case("S", 1e-2, 1e-2))
    assert abs(n_walk - n_pred) / n_pred < 1e-2
    assert n_pred == pytest.approx(np.pi / (1e-4 * model.THETA), rel=1e-6)


def test_momentum_space_evolution_equals_real_space_walk_steps():
    n_sites, ticks = 1024, 100
    dk = 2 * np.pi / n_sites
    k0 = dk * round(0.4 / dk)
    case = model.Case("V", 1e-2, 0.3, k0_fixed=k0)
    lev = model.Levels(case, dk)
    ks = dk * np.arange(-n_sites // 2, n_sites // 2)
    x = np.arange(n_sites)
    plane = np.exp(1j * np.outer(x, ks))
    theta = case.thetas()

    def evolve(th, kc):
        u, d = model.spinor(ks, th)
        amp = np.exp(-model.SIGMA_X**2 * (ks - kc) ** 2)
        up, dn = plane @ (amp * u), plane @ (amp * d)
        norm = np.sqrt(np.sum(abs(up) ** 2 + abs(dn) ** 2))
        up, dn = up / norm, dn / norm
        c, s = np.cos(th), np.sin(th)
        for _ in range(ticks):
            up, dn = c * up - 1j * s * dn, -1j * s * up + c * dn
            up, dn = np.roll(up, 1), np.roll(dn, -1)
        return up, dn

    for j in (0, 1):
        ua, da = evolve(theta["A"][j], 0.0)
        ub, db = evolve(theta["B"][j], k0)
        boost = np.exp(-1j * k0 * x)
        shift = np.exp(1j * np.fft.fftfreq(n_sites, 1 / (2 * np.pi)) * lev.dv[j] * ticks)
        ub, db = np.fft.ifft(np.fft.fft(ub * boost) * shift), np.fft.ifft(np.fft.fft(db * boost) * shift)
        direct = np.sum(np.conj(ua) * ub + np.conj(da) * db)
        assert direct == pytest.approx(lev.overlap(j, [ticks], "per_level")[0], abs=1e-9)


def test_grid_spacing_is_converged_at_the_last_tick_of_case_v():
    case = model.Case("V", 1e-2, 0.3)
    v1 = model.Levels(case, 1e-4).visibility([4000])
    v2 = model.Levels(case, 5e-5).visibility([4000])
    assert abs(v1[0] - v2[0]) < 1e-9


def test_strontium_first_zero_is_10_676_seconds():
    assert round(run.strontium_first_zero(), 3) == 10.676


def test_downsample_gives_at_most_400_rows_and_keeps_the_ends():
    rows = run.downsample(np.arange(4001))
    assert len(rows) <= 400 and rows[0] == 0


def test_reproducibility_of_cells_of_cases_csv():
    if not (RESULTS / "cases.csv").exists():
        pytest.skip("run the study first")
    row, _ = run.evaluate(model.Case("S", 1e-2, 1e-2))
    for key in ("max_dev", "n0_walk", "n0_pred", "max_one_minus_vz"):
        assert row[key] == pytest.approx(cell("cases.csv", "S_eta0.01_beta0.01", key), rel=1e-9, abs=1e-12)
    row, _ = run.evaluate(model.Case("V", 1e-3, 0.1), extended=False)
    assert row["max_dev"] == pytest.approx(cell("cases.csv", "V_eta0.001_v0.1", "max_dev"), rel=1e-9)
