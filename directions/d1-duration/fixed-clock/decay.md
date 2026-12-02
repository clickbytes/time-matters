# One fixed ladder for a resting survival curve

**D1-087, a benchmark answer to D1-057.** D1-056 supplies the spectrum
and [D1-086](README.md) supplies the matched/detuned two-oscillation
control. The same pointer convention and simple nearest-level encoding
are used on four candidate ladders through step 192.
[Proof and bounds](../../../proofs/D1-087.md).

| Levels | Maximum tick error at preparation | Continuous survival bound | Tick state-distance bound |
|---:|---:|---:|---:|
| 256 | 0.369243 | 0.369343 | 0.89599 |
| 1,024 | 0.019597 | 0.019696 | 0.32529 |
| 4,096 | 0.001156 | 0.001255 | 0.08498 |
| 65,536 | 0.0000167 | 0.000115 | 0.00536 |

The smallest tested ladder that meets the survival tolerance $0.01$ is
4,096. The two coarser ladders actually exceed it at ticks, so the result
does not merely reflect the choice of upper bound. The first ideal tick
at or below half is 139. The continuous reference first passage lies in
$[138.1667,138.2032]$ and the 4,096-level clock's first passage in
$[137.8075,137.8438]$. The stronger observable-independent error
certificate first succeeds at 65,536, with continuous bound 0.00546.
Those are different specifications.

Interrogate at external epochs $s=0,48,96,192,384$ without redesigning the
clock. At $N=65{,}536$ the state-distance tick maxima are respectively
0.00536, 0.00402, 0.00268, 0.00536 and 0.01072. The last bound is no
longer enough for the stronger specification. The full sweep reports
the survival-specific bounds too. Exact joint energy dephasing leaves
0.0144300 at **every** tick and removes the crossing as an event.

~~~sh
uv run --locked python -m hrcm.decay_clock
uv run --locked pytest tests/test_decay_clock.py tests/test_clock_transfer.py
~~~

[Saved sweep](../../../output/decay-clock.json).
The result uses standard conditional quantum probabilities and a chosen
coherent history. The correlations reproduce the benchmark curve, but
the pointer, energy matching and preparation epoch have been supplied.
The next foundational test is whether a specified interaction can
support comparable coherence in an exact stationary state without
prescribing the history. No implication for Born probabilities or
single outcomes follows. For this series the next calculation uses the
independently calibrated moving counts of D1-039 to test coupling
identifiability.
