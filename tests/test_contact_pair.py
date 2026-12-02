import json
from pathlib import Path

import numpy as np

from hrcm.contact_pair import connected_radius, continuum, operator, trace_band


def test_contact_walk_free_spectrum_and_bound_response():
    size, k, gaps = 16, .2, (.2, .4)
    u = operator(size, k, gaps, 0)
    np.testing.assert_allclose(u @ u.conj().T, np.eye(len(u)), atol=1e-13)
    dist = abs(np.linalg.eigvals(u)[:, None]-continuum(k, gaps, size)).min(axis=1)
    assert dist.max() < 1e-12
    assert trace_band(size, gaps, 0, (0.,)) == []
    row = trace_band(size, gaps, np.pi/2, (0., .2))
    assert row[0]["contact"] > .1
    assert abs(row[1]["rate"]-row[1]["bound_prediction"]) > .1
    h = 2e-6
    x, y = (trace_band(size, gaps, np.pi/2, (0., .2+s*h))[1]["phase"] for s in (-1, 1))
    np.testing.assert_allclose((y-x)/(2*h), row[1]["velocity"], atol=1e-8)
    x, y = (abs(trace_band(size, tuple(g+s*h/2 for g in gaps), np.pi/2, (0., .2))[1]["phase"])
            for s in (-1, 1))
    np.testing.assert_allclose((y-x)/(2*h), row[1]["rate"], atol=1e-8)


def test_saved_isolation_scan_and_cut_enclosures():
    rows = json.loads((Path(__file__).parents[1] / "output/contact-pair.json").read_text())
    assert len(rows) == 10
    for row in rows:
        if row["contact"] > 0:
            assert connected_radius(row["refined_isolation"]) == row["connected_isolation_radius"]
            r32, r64 = row["rings"]["32"], row["rings"]["64"]
            assert max(abs(a["phase"]-b["phase"]) for a,b in zip(r32[:7], r64[:7])) < 2e-3
            assert .4 <= row["connected_isolation_radius"] <= .6
