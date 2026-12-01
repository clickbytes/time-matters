import json
import runpy
from pathlib import Path

import numpy as np

folder = Path(__file__).resolve().parents[1] / "directions/d1-duration/calibration-transfer"
study = runpy.run_path(str(folder / "reproduce.py"))


def test_transfer_and_discovery_control():
    rows = study["experiment"]([20261201, *range(1, 101)])
    control, held_out = rows[0], rows[1:]
    assert (control["size"], control["first"], control["last"]) == (63, 259, 271)
    np.testing.assert_allclose([control["min265"], control["min538"]],
                               [.09560438462, .28782303951], atol=1e-8)
    saved = json.loads((folder / "results.json").read_text(encoding="utf-8"))
    assert len(held_out) == len(saved) == 100
    for seed, (row, record) in enumerate(zip(held_out, saved), start=1):
        assert row["seed"] == seed
        assert row.keys() == record.keys()
        for field in row:
            np.testing.assert_allclose(row[field], record[field], atol=1e-8, rtol=0)
    result = study["summary"](held_out)
    assert (result["eligible"], result["wins"], result["ties"]) == (100, 67, 0)
    assert result["win_interval"][0] > .5
