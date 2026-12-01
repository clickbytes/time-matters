# Selecting the coupling before measuring survival

**Research iteration 0.10.2 · D1-013 to D1-017 · 1 December 2026**

## Question and decision

The [phase and survival study](../phase-survival/README.md) found two unitary
ways to extend the same stable walk by product states. They share the whole
parent survival curve at rest. D1-013 asks whether independent data could
select the coupling before measuring survival in motion.

Two resolved internal modes suffice within the stated pair of models. Track
their relative phase per step first at rest and then at one nonzero momentum.
Gap coupling contracts the spacing. Independent evolution preserves it.
Predicting the magnitude of the parent survival requires its overlap with
the modes as well. Two proofs give the decision and its limits.

## Preparation, entities and readouts

| Entity or operation | Specification |
|---|---|
| Internal mode | An eigenspace of the joint parent/product generator $G$ at shift $x_i$, with calibrated rest angle $u_i=\theta+x_i$. |
| Resolved beat | Prepare a coherent superposition of two addressed modes on the same direction branch. A joint readout that recombines them gives their eigenphase difference per step. This requires access to the dressed modes. |
| Momentum | The same quasi-momentum $k$ for both modes, with $0<\lvert k\rvert<\pi/2$. Relative phases are tracked in one convention. |
| Parent overlap | $p_i$ is the probability of the internal mode in the parent state. The list of frequency positions and the list of overlaps are independent inputs. |
| Validation | Reserve the probabilities for a parent prepared at nonzero momentum for the final comparison. Use the original detector summed over both directions. |

## Results

- **D1-014.** For two rest angles in $(0,\pi/2)$ and rest spacing $\delta_0$, the gap-coupled spacing satisfies $0<\delta_A(k)<\cos(k)\delta_0$. The independent spacing is exactly $\delta_0$. A momentum-dependent common phase cancels. The proof gives decision intervals for bounded errors and conditions for rejecting either candidate. [Proof](../../../proofs/D1-014.md)
- **D1-015.** For a known finite support with distinct pair-difference cosines and positive weights, finitely many exact rest samples determine every overlap. A repeated gap can leave an ambiguity: the two explicit parents in the proof have identical full rest curves and shift positions, but moving probabilities 0.726175 and 0.670620 after three steps. [Proof](../../../proofs/D1-015.md)

## Synthetic experiment (D1-016)

Use $\theta=0.6$, four rest angles $(0.20,0.43,0.75,1.16)$ and parent weights
$(0.13,0.29,0.21,0.37)$. The generator uses these weights to produce the
synthetic observations. The inverse calculation receives the shifts and
rest probabilities at steps 0–63. It infers the weights, tracks the two
middle lines, and compares their measured contraction with both predictions.
The numerical phase tolerance is $10^{-12}$ radians per step. An ambiguous
or empty candidate set fails this synthetic selection protocol.

Only after this decision does the program compare predicted probabilities
with direct matrix propagation at steps 1–48 for each moving momentum.
The prediction uses the recovered weights. The generator propagates the
initial direction spinor $(1,2i)/\sqrt5$ with the original weights.

| $k$ | Rest spacing | Moving spacing A | Moving spacing B | Largest probability error using the other coupling |
|---:|---:|---:|---:|---:|
| 0.08 | 0.320000 | 0.316505 | 0.320000 | 0.083896 |
| 0.28 | 0.320000 | 0.282603 | 0.320000 | 0.521162 |
| 0.45 | 0.320000 | 0.239467 | 0.320000 | 0.532221 |
| 0.75 | 0.320000 | 0.162657 | 0.320000 | 0.544743 |

All eight ideal synthetic cases selected their generating coupling. Their
largest held-out probability errors are below the $10^{-12}$ reporting
floor. At $k=0.28$ the contraction is 0.0373966 radians per step. With
independently calibrated angles, equal worst-case errors below 0.0046745
radians on each of four phase readings guarantee disjoint prediction
intervals here. This tolerance follows from the model and error convention.
It is not a measured capability of an instrument. [Results](results.csv)

## Reproduction

~~~sh
uv sync --locked
uv run python directions/d1-duration/mode-spectroscopy/reproduce.py
uv run pytest tests/test_spectroscopy.py
uv run python -m hrcm.registry --check
~~~

The script accepts an alternative output path via its output option. The tests
compare frequencies with direct eigenvalue ratios, including a common phase
shift, and check cases where both or neither model fits. They also check
the three-mode counterexample and regenerate every stored observation.

## Scope and next question

The result selects between A and B conditional on access to resolved,
coherent modes. A third coupling could have different eigenvectors with the
same eigenphases. The positive weight inversion is an exact-data result.
Closely spaced frequencies can make the linear system ill-conditioned.
**D1-017** asks what can be inferred about moving survival from finite
resolution and a finite rest observation window when the product spectrum
becomes dense, as required by the lifetime limit in D1-011. The criterion
is whether the largest discrepancy between predictions consistent with the
calibration data is small through the first half-survival time.

Frequency-difference ambiguities have precedents in sparse phase retrieval.
The application here is a model-specific inference about a parent-sector
observable. This experiment supplies no evidence about which coupling is
realised in nature. [Ranieri et al.](https://arxiv.org/abs/1308.3058)

## Iteration summary and research directions

D1-014 answers the coupling question for two resolved lines. D1-015 shows
why selecting a coupling can still leave the survival probability uncertain.
The lifetime theorem D1-011 requires a dense spectrum, where resolving the
individual lines used in this iteration becomes difficult. This leaves three
questions with different tests.

| Follow-up question | First test | Deciding outcome |
|---|---|---|
| How tightly do unresolved data constrain survival (D1-017)? | Fix coupling A, a momentum, a spectral bin width, a rest observation window and error bars. Minimise and maximise the moving survival probability over all parent spectra allowed by that calibration. Start with the D1-015 ambiguity as a control, then refine the product-level grid in the D1-011 regime. | A certified narrow interval through the first half-survival time makes a quantitative prediction possible. Two admissible spectra with separated curves give a lower bound on the ambiguity. |
| Which extra measurement would resolve an ambiguous preparation? | For the reflected parents in D1-015, measure the total parent weight in one outer frequency bin. Add its uncertainty to the same calibration and recompute the survival interval. | Disjoint predicted bin readings distinguish those two parents. The reduction of the worst-case survival interval measures how much the extra readout buys in a dense spectrum. |
| Could a third coupling pass the same frequency test? | Look for a translation-invariant, one-step-range walk that changes the direction eigenvectors while preserving the measured eigenphases, the uncoupled walk and the rest calibration. Keep the parent preparation and detector fixed. | A different moving survival curve would demonstrate ambiguity beyond the A/B pair. A uniqueness result would have to state the class of walks on which it holds. |

**D1-017 has priority for the next iteration.** It tests the resolution assumption at
the point where the lifetime theorem needs it most and uses two controls
already in the repository. Fix the acceptable probability error before
examining moving data. If the certified interval exceeds that target and
two admissible spectra demonstrate the discrepancy, try the additional bin
measurement. If the interval stays within the target, challenge the assumed
class of couplings with the third walk. These are proposed tests.
