import runpy
from pathlib import Path

import numpy as np

study = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                           "directions/d1-duration/continuous-cells/reproduce.py"))
prior = study["prior"]


def test_continuous_cells_enclose_interiors():
    base = prior["star_spectrum"](1024, .12, .014)
    model = study["CellModel"](base)
    for cell in ((-.3, -.28, .55, .6), (0., .02, -.1, -.05)):
        a,b,c,d = cell
        s = prior["deform"](base, a+.37*(b-a), c+.68*(d-c))
        tails = np.array([model.mix(model.tail_columns, t) for t in (c,d)])
        actual = prior["prior"]["tails"](s)
        assert np.all(tails.min(axis=0)-1e-13 <= actual)
        assert np.all(tails.max(axis=0)+1e-13 >= actual)
        for moving, curve in ((False,s.rest(prior["times"])), (True,prior["direct_curve"](s))):
            low,high,_ = model.bounds(cell, moving)
            assert np.all(low <= curve) and np.all(curve <= high)


def test_continuous_extrema_and_moving_readout():
    rows, witnesses, counts = study["experiment"]()
    assert rows[-1][2:] == (316,328,316,328)
    base = prior["star_spectrum"](1024, .12, .014)
    source = prior["deform"](base, -.29, .575)
    _,_,freq,tails,er,es = prior["observations"](source, 11026)
    for crossing, params in witnesses.items():
        s = prior["deform"](base, *params)
        assert max(abs(s.rest(prior["times"])-freq)) < er
        assert max(abs(prior["prior"]["tails"](s)-tails)) < es
        curve = prior["direct_curve"](s)
        assert min(curve[:crossing]) > .5+1e-10 and curve[crossing] < .5-1e-10
    np.testing.assert_allclose([counts["coverage"], counts["narrow_covered"]],
                               [.98929003,.53470341], atol=1e-7)
