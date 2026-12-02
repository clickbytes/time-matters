import numpy as np

from hrcm.fall_composition import joint_statistic, study


def test_free_fall_rank_and_robust_joint_region():
    got = study()
    assert got["rank"] == 2
    np.testing.assert_allclose(np.array(got["matrix"])@got["center"], got["observation"], rtol=1e-12)
    assert 1600 < got["whitened_condition"] < 1800
    assert got["uncertainty_spectral_radius"] < .2
    np.testing.assert_allclose(np.array(got["union_projection_bound"])[:, 1], [3.633e-12, 2.430e-10],
                               rtol=.001)
    assert (np.array(study(2)["union_projection_bound"])[:, 1]
            > np.array(got["union_projection_bound"])[:, 1]).all()
    data = [np.array(got[k]) for k in ("matrix", "matrix_uncertainty_radius",
                                      "observation", "gaussian_sigmas")]
    assert joint_statistic(got["center"], *data) == 0.
    assert joint_statistic([6e-12, 3e-10], *data) > got["ellipse_threshold"]
