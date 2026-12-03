import csv

import numpy as np

from paradoxes.P03 import model, run


def table(path):
    with open(path, encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def test_unitary_ring_step_has_the_walk_dispersion():
    step = model.ring_step(16, 0.4)
    assert np.abs(step @ step.conj().T - np.eye(32)).max() < 1e-14
    k = 2 * np.pi * 3 / 16
    vec = np.kron(np.exp(1j * k * np.arange(16)), model.positive_spinor(k, 0.4))
    omega = np.arccos(np.cos(k) * np.cos(0.4))
    assert np.abs(step @ vec - np.exp(-1j * omega) * vec).max() < 1e-13


def test_defect_of_an_eigenstate_is_two_sine_over_root_nt():
    # psi an eigenvector with exp(-i omega): ||U^N psi - psi|| = 2 |sin(N omega / 2)|, defect = that / sqrt(N)
    ns, theta, nt = 16, 0.4, 13
    k = 2 * np.pi * 3 / ns
    psi = np.kron(np.exp(1j * k * np.arange(ns)), model.positive_spinor(k, theta)) / np.sqrt(ns)
    measured, closed = model.constraint_defect(model.ring_step(ns, theta), psi, nt)
    omega = np.arccos(np.cos(k) * np.cos(theta))
    expected = 2 * abs(np.sin(nt * omega / 2)) / np.sqrt(nt)
    assert abs(measured - expected) < 1e-12 and abs(closed - expected) < 1e-12


def test_defect_equals_closed_form_and_conditional_states_equal_powers():
    for ns, nt, theta in [(8, 8, 0.3), (16, 32, 0.7), (32, 64, 0.3)]:
        step = model.ring_step(ns, theta)
        psi = model.gaussian_packet(ns, theta, 0.7, ns / 2, ns / 8)
        measured, closed = model.constraint_defect(step, psi, nt)
        assert abs(measured - closed) < 1e-12
        assert model.conditional_state_error(step, psi, nt) < 1e-12


def test_commensurate_ring_closes_exactly():
    for ns, nt, theta in [(4, 8, np.pi / 4), (8, 24, np.pi / 4), (4, 12, np.pi / 3)]:
        step = model.ring_step(ns, theta)
        assert model.minimal_period(step) == nt
        psi = model.gaussian_packet(ns, theta, 0.7, ns / 2, ns / 8)
        assert model.constraint_defect(step, psi, nt)[0] < 1e-12
    assert model.minimal_period(model.ring_step(16, 0.3)) == 0


def test_two_time_probabilities_naive_zero_memory_equals_sequential():
    ns, nt, theta = 12, 16, 0.4
    step = model.ring_step(ns, theta)
    psi = model.gaussian_packet(ns, theta, 0.6, ns / 2, 2.0)
    hist = model.history_state(step, psi, nt)
    x1, n1, n2 = 5, 3, 8
    hist_m = model.memory_history(step, psi, ns, nt, x1, n1)
    total = 0.0
    for x2 in range(ns):
        b, _ = model.p_sequential(step, psi, ns, x1, n1, x2, n2)
        c = model.p_memory(hist_m, ns, x2, n2)
        assert abs(b - c) < 1e-12
        assert model.p_naive(hist, ns, x1, n1, x2, n2) == 0.0
        total += c
    assert abs(total - 1) < 1e-12  # propagator is normalised


def test_carried_time_conditional_equals_clock_conditional_at_rest_only():
    th, w = (0.3, 0.5), np.ones(2) / np.sqrt(2)
    for j, should_match in [(0, True), (2, False)]:
        k = 2 * np.pi * j / 16
        r = model.rate(k, 0.4)
        worst = 0.0
        for n in range(0, 12):
            pw = model.pw_conditional(16, th, w, j, n) @ model.s_bra(th, 0.0)
            fifth = model.fifth_conditional(16, th, w, j, -n * r, 0.0)
            worst = max(worst, np.linalg.norm(fifth - pw))
        assert (worst < 1e-10) == should_match
    assert abs(model.rate(0.0, 0.4) - 1) < 1e-14


def test_rate_matches_difference_quotient_and_two_level_overlap_matches_d1_099():
    from hrcm import quantum_units as qu

    k, th, h = 0.8, 0.4, 1e-6
    fd = (np.arccos(np.cos(k) * np.cos(th + h)) - np.arccos(np.cos(k) * np.cos(th - h))) / (2 * h)
    assert abs(fd - model.rate(k, th)) < 1e-8
    thetas = (0.3, 0.5)
    for ds in (0.0, 1.0, 7.0):
        a, b = model.s_bra(thetas, 0.0), model.s_bra(thetas, ds)
        assert abs(abs(np.vdot(a, b)) / 2 - qu.two_level_overlap(0.2, ds)) < 1e-12


def test_reproducibility_of_cells_of_the_csv_files(tmp_path):
    run.main(tmp_path)
    for name, keys in [("h1.csv", ("defect", "closed_form", "min_period")), ("h2.csv", ("p_sequential", "p_memory")),
                       ("h3.csv", ("max_dist", "max_dist_phasefree")), ("decisions.csv", ("value",))]:
        fresh, stored = table(tmp_path / name), table(run.RESULTS / name)
        assert len(fresh) == len(stored)
        for a, b in zip(fresh, stored):
            for key in keys:
                assert abs(float(a[key]) - float(b[key])) < 1e-9
