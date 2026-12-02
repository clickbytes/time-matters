# A third activity challenges the two-bank clock

**D3-012 · 0.10.43.** For 32 units at activity 1.5 the blinded two-bank reader returned a mean of **36.045**. The precommitted interval [35.300, 36.790] contains the predicted population reading of 36 and excludes the external duration of 32. Both calibrated controls passed. These are simulated records from prescribed marker laws.

| Activity | Population reading | Mean of 4,096 histories | Design-based interval for the population reading |
|---:|---:|---:|---|
| 1 | 32 | 32.039 | [31.293, 32.784] |
| 1.5 | 36 | 36.045 | [35.300, 36.790] |
| 2 | 32 | 31.839 | [31.094, 32.584] |

The two marker hazards accumulate at rates a/64 and a²/64. Their old calibration computes 32(3H₁−H₂), which gives 36 at the intermediate activity. The exact binomial design set 256 markers of each kind per history and 4,096 histories per arm before sampling. The reader received two shuffled snapshots and the bank size. Every history retained at least one blank marker of each kind. The common interval radius accounts for finite-bank bias and variance under the three specified laws. Its coverage guarantee applies to each arm's mean-based estimate conditional on all histories being finite. A single history can produce a much noisier reading.

Independent enumeration of the joint count distribution and direct recomputation from the saved frequencies reproduced every mean and interval endpoint within 2e-14. The protocol is fixed in commit `3ec02f7`. [Protocol](protocol.md) · [Exact design](design.py) · [Arm results](results.csv) · [Survivor frequencies](counts.csv) · [Verification](verify.py)

## How to challenge the interpretation

A 32-unit constant exposure at 1.5 has integrated activities 48 and 72 for the first two powers. A 36-unit history with 24 units at activity 1 and 12 at activity 2 has those same integrals. Split the mixture evenly across its two halves and it matches the constant exposure at both snapshot epochs. With independent irreversible markers the two recorded banks have identical observation laws at those epochs.

A cubic-response marker would see integrated cubes of 108 and 120 respectively. Freeze its response independently, then test whether the third population separates these histories and improves the duration estimate when arbitrary switching among three levels is allowed. The distinction between the calibrated histories supplies a positive control for that experiment.

~~~sh
uv run --locked context D3-012
uv run --locked check D3-012
uv run --locked check D3-012 --release
~~~

## Co to dla nas znaczy

Zegar skalibrowany przy aktywnościach 1 i 2 pokazał średnio 36,045 po 32 jednostkach przy aktywności 1,5. Błąd utrzymał się po uśrednieniu ponad czterech tysięcy historii. Dwie różne historie mogą mieć dokładnie takie same rozkłady obu zapisów. Następna próba wykorzysta trzeci rodzaj znacznika, dla którego te historie dają różne przewidywania.
