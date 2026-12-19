# MG-REL-02 seed-30 calibration transfer audit

**REPRODUCED / CONDITIONAL.** D1-031, source revision 8042e316fd88268da5f8646624f7337155e86ede, archived calculation commit 4c6e1ff.

The native calibration-transfer test fails at seed 30 with Python 3.13.5, NumPy 2.2.4 and SciPy 1.15.3 (70 candidates, archived 68). Original and current implementations give the same 70 in this environment. Independent direct evaluation verifies all 775 membership decisions. In an isolated package directory with the repository's locked NumPy 2.5.5 and SciPy 1.18.1, the native test passes and all 100 archived records reproduce within the unchanged tolerance.

The thresholds er=.018413751026131835 and es=.003207747419374416 agree. Generated rest frequencies differ at 277/327 settings, and all six radial tails differ. The exact changed candidates are (-.04, ±.15) admitted only in the locked environment, and (.06, ±.35), (.12, ±.35) admitted only in the system environment. Both environments return 100 eligible, 67 wins, zero ties. These are model-specific results. The archived results remain valid in their locked environment.

Reproduction from this repository:

~~~bash
python -m pip install --target /tmp/mg2-locked-numerics --no-deps numpy==2.5.5 scipy==1.18.1
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=/tmp/mg2-locked-numerics:src python -m pytest -q tests/test_calibration_transfer.py
~~~

The source campaign records the seed inputs and hashes, 775 candidate margins in both environments, unchanged thresholds, old implementation check and exact test output in `SPECIAL-THEORY-OF-OBJECTIVITY/docs/material-time/mg-next/MG2-08/`. Identical shared probability arrays and identical first 20 raw generator outputs nevertheless produce different binomial and multinomial counts under the two NumPy versions. The shared-probability binomial outputs exactly reproduce the respective seed-30 frequencies. The numerical source is isolated to the version-dependent distribution sampler or its implementation arithmetic.

The separate physical time/length calibration gate remains OPEN. Two independent processes on a common trajectory require separately calibrated rest rates, measured path and velocity, readout phase or survival and independently measured loss/detection efficiency. The source study supplies an acquisition design only. A shared unknown clock gain and scale remain degenerate. No physical time claim is advanced by the numerical reproduction.

The full native repository suite has not been completed in this iteration.

## Complete MG-REL-02 source checkpoint

Source revision `2cbeb2ccd2e48b80dd60ed3a2625638687d2baf3` pins all packet reports and independent checks. [Session manifest](mg-rel-02-session-01-manifest.json) identifies the evidence. The fixed harmonic branch retains frequency ratio 2; numerical large-graph dynamics are gated. No clock or proper duration follows from graph update, diffusion, or Hamiltonian parameter. The independent stored-trace review confirms 277/327 differing binomial counts, all seven multinomial bins and identical first 20 raw generator outputs. Both archived and current aggregate 67/100 wins remain. Physical calibration remains open.

### Publication-stage regression verification

The full native pytest suite subsequently completed with exit code 0 under the locked NumPy 2.5.5/SciPy 1.18.1 environment, with 813 tests collected and optional tests skipped. `python build.py --check` also passed. The system interpreter's older numerical packages remain a distinct environment and the previous seed-30 mismatch is preserved.

The installed `uv` executable was inaccessible to the current account. The same locked numerical libraries were supplied in an isolated package directory, keeping the repository and dependency lock unchanged.

~~~bash
python -m pip install --target /tmp/mg2-locked-numerics --no-deps numpy==2.5.5 scipy==1.18.1
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=/tmp/mg2-locked-numerics:src python -m pytest -q
PYTHONPATH=/tmp/mg2-locked-numerics:src python build.py --check
~~~

This establishes successful execution of the complete repository suite in that numerical environment. It does not resolve the independent acquisition and calibration questions.
