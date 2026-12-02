# Can one calibrated finite clock serve two resting processes?

**Follow-up D1-087.** The finite Fourier clock reproduces the benchmark
rest decay, but D1-057 remains open for an unprescribed, exactly
stationary preparation. [Study and reproduction](decay.md).

**D1-086, a partial answer to D1-057.** The same clock can reproduce two
different resting oscillations exactly in a stationary joint state for
matched gaps and a suitable coherent preparation. A probe gap absent from
the clock's energy differences excludes that probe's conditional phase
in every stationary state of this additive model. This gives a check on
which part of a relational account of time was supplied by the preparation.
[Proof and assumptions](../../../proofs/D1-086.md).

## Preparation and readout

Use one 32-level phase clock with energy spacing one and two resting
two-level probes. The first gap is one and defines the phase origin and
reading scale. The second nominal gap is three. Prepare the joint state
at those nominal values once. Change only the physical gap of the second
probe to $3+\delta$ in the comparison. The clock levels, readout basis,
joint amplitudes and the assignment $t_k=2\pi k/32$ stay fixed.
Repeated trials conditioned on the same tick permit measurement of the
two probe phase quadratures. The trace distance bounds the error of any
binary probability inferred from that tick. The register contains one
cycle. The model assumes access to the prepared state and both quadratures.

## Fixed-clock benchmark

The table gives direct state-vector and reduced-density-matrix calculations
at the preparation epoch. The reporting tolerance of 0.1 in trace distance
was chosen for this illustration.

| Second gap | Total energy spread | First tick above tolerance for probe B |
|---:|---:|---|
| 3.00 | 0 | None in the 32 readings |
| 3.10 | 0.05 | 11 |
| 2.90 | 0.05 | 11 |
| 3.01 | 0.005 | None in this cycle |

For gap 3.10 the continuous tolerance boundary is 2.00335 clock time
units. At tick 10 the distance is 0.09802 and at tick 11 it is 0.10778.
Probe A has zero error throughout. The detuned state has a spread in
total energy. Changing the external time of interrogation by $s$ changes
the phase discrepancy to $\delta(t_k-s)$. Consequently the tick-11 result
is conditional on the preparation epoch. It gives no epoch-independent
lifetime for a clock in a stationary universe.

Reproduce the table and the exact, detuned and energy-block controls:

~~~sh
uv run --locked python -m hrcm.clock_transfer
uv run --locked pytest tests/test_clock_transfer.py
~~~

## Literature and decision

Page and Wootters describe evolution through correlations with an internal
clock in a stationary state. Favalli and Smerzi study finite clock spectra,
including unequal spacings with rational energy ratios. ARC-016 in this
project encodes the probe energies on a matched reference ladder. D1-086
uses the same construction to quantify what transfers after calibration.
The calculation is an application of ordinary quantum mechanics. The
literature check covered the two abstracts and the project's existing
implementation. [Page and Wootters](https://doi.org/10.1103/PhysRevD.27.2885)
and [Favalli and Smerzi](https://arxiv.org/abs/2003.09042).

**Original decision at 0.10.32.** Keep D1-057 open. Two coherent oscillations establish the spectral test
and its limitation. The resting survival curve involves many frequencies,
and selecting a physical pointer without prescribing its readout remains
open. Next, take the published rest spectral weights of a D1 decay source,
fix the clock bandwidth and spacing before the comparison, and bound the
absolute error in survival probability through its first half-crossing.
Compare that bound with a finer clock using the same preparation rule.
An error certificate across the observation window would decide what
resolution that source needs. A separate extension would introduce a
specified clock–probe interaction and test the stationary conditional
coherence directly in its energy eigenstates.
