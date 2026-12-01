# Does phase predict the survival of a moving excitation?

**Research iteration 0.10.1 · D1-007 to D1-013 · 1 December 2026**

## Question and decision

The Polish HRCM work archive, iterations 0.30–0.35, introduced a one-dimensional walk whose free phase has a relativistic limit. Its separate loss channel assigned a fixed probability of loss per step. The archive proposed a closed internal channel as task 0.38. Here both the parent and its products remain in one unitary evolution.

We ask whether the complete rest survival curve and the free propagation law determine moving survival. Two unitary extensions agree on both inputs and separate after two steps. In one extension the free phase does predict moving survival with a calculable error. For a flat product band the prediction covers the first half-survival time in a specified limit. These statements concern a single final parent measurement in a model with a prescribed lattice and quantum rules.

## Physical entities and observables

| Entity | Definition in this experiment |
|---|---|
| Direction | A two-component spinor $\chi$ with Pauli operators $X,Z$. |
| Parent and products | A prepared unit vector $s$ and its orthogonal complement in the internal Hilbert space. $G$ is its self-adjoint internal generator. |
| Spectrum at rest | $\mu$ is the spectral probability measure of $G$ in $s$. Its characteristic function gives $P_0(t)=\lvert\int e^{-itx}d\mu(x)\rvert^2$ for real $t$. |
| Step, momentum and gap | $n$ counts steps. $k$ is fixed quasi-momentum in lattice units. The free gap angle is $0<\theta<\pi/2$. |
| Detector | Prepare $\chi\otimes s$, evolve without intermediate interrogation, project onto $I\otimes \lvert s\rangle\langle s\rvert$, and sum over final positions for a packet. Return from a product state is allowed. |
| Phase rate | $D(k)=\partial_\theta\omega$, where $\cos\omega=\cos k\cos\theta$. It is fixed from the stable walk before comparing survival. |

Let $S(k)=e^{-ikZ}$. The two candidate steps are

$$U_A=(S\otimes I)e^{-i X\otimes(\theta I+G)},\qquad
U_B=(Se^{-i\theta X})\otimes e^{-iG}.$$

The output is the parent probability $P(n,k)$. We compare $P_A(n,k)$ to $P_0(nD(k))$ throughout the observation window. For a momentum packet we average the predictions at its individual momenta. The position-inclusive detector makes this average exact for the fixed-momentum probabilities. A second comparator evolves the same input with $H_{\rm Dirac}=kZ\otimes I+X\otimes(\theta I+G)$, using both branches and the same detector.

## Analytical results

| Claim | Result | Domain |
|---|---|---|
| [D1-009](../../../proofs/D1-009.md) | $P_A(2,k)-P_B(2,k)=(1-P_0(2))\sin^2 k$. | Every parent spectral measure and initial direction spinor. |
| [D1-010](../../../proofs/D1-010.md) | A bound on the absolute error of the entire phase-predicted curve from the parent spectrum. | At fixed nonzero momentum, support of half-width $h$ gives uniform $O(h)$ error through $C/h$ steps. |
| [D1-011](../../../proofs/D1-011.md) | $T_{1/2}(k)/T_{1/2}(0)\to1/D(k)$ in A. In B this ratio equals one. | Weak coupling to a symmetric flat product band with many levels per resonance width. |

In the flat-band star the parent has bare energy zero. Bath energies are the midpoints of $N$ equal cells in $[-W,W]$, with coupling $g/\sqrt N$ to each. The amplitude width is $a=\pi g^2/(2W)$. The theorem takes $g\to0$, $\Delta/a\to0$ for level spacing $\Delta=2W/N$, on times $an=O(1)$. Holding an even $N$ fixed and reducing $g$ can instead keep the survival above one half forever. Narrowing a line and refining a bath are physically different operations.

## Computational evidence (D1-012)

The deterministic protocol uses $\theta=0.3$, $W=0.12$, $g\in\{0.022,0.014\}$ and $N\in\{160,320\}$. No moving-survival measurement determines a model parameter. The three sharp momenta are 0.12, 0.28 and 0.45. A packet with weights $(1/4,1/2,1/4)$ at $(0.24,0.28,0.32)$ tests the momentum average. All star runs use integer steps through $\lceil1.6/a\rceil$. Uniform and triangular parent spectra on 201 midpoint nodes test a change of line shape at $k=0.28$, with three widths $h$ and window $\lceil4/h\rceil$. All 22 runs and their maximum absolute probability discrepancies are in [results.csv](results.csv).

| Preparation | Computed half-time ratio A | Phase prediction | Dirac control | B |
|---|---:|---:|---:|---:|
| Star, 320 levels, $g=0.014$, $k=0.12$ | 1.08085 | 1.08004 | 1.07783 | 1 |
| Same star, $k=0.28$ | 1.39973 | 1.39528 | 1.37211 | 1 |
| Same star, $k=0.45$ | 1.92490 | 1.91621 | 1.81088 | 1 |
| Same star, three-momentum packet | 1.39937 | 1.39664 | 1.37148 | 1 |

Here “half-time” uses linear interpolation between the observations bracketing the first half-crossing. The theorem uses the first integer crossing. They have the same scaled limit. The largest absolute curve discrepancy across these protocols is approximately 0.00433335. The D1-010 bound is conservative. For example, at $k=0.28$, $g=0.014$, $N=320$ it reaches 0.277 against an observed maximum of 0.001411.

As a separate check on the lifetime limit, take $g_j=0.036/\sqrt{2^j}$ and $N_j=16\cdot4^j$ for $j=0,1,2,3$. At $k=0.28$ the largest discrepancies from $e^{-2Dan}$ at steps nearest $an=0.15,0.35,0.50,0.75,1$ are 0.1570, 0.0993, 0.0411 and 0.0145. The proof establishes the limiting law. The four sizes illustrate convergence and do not determine its rate.

## Reproduction and rejection criteria

Run these commands from the repository root with the locked environment.

~~~sh
uv sync --locked
uv run python directions/d1-duration/phase-survival/reproduce.py
uv run pytest tests/test_survival.py
uv run python -m hrcm.registry --check
~~~

The script writes the CSV and accepts an alternative path via its output option. The tests compare the spectral method with direct matrix exponentiation for complex preparations, check the exact two-step identity, regenerate every CSV row, and exercise both orders of limits. A finite-time error exceeding D1-010 after numerical convergence would contradict the bound. A persistent discrepancy at fixed scaled time along the **joint** limit would contradict D1-011. A recurrence far beyond the stated time window tests a different claim.

## Interpretation and next question

**Subsequent result, 0.10.2.** D1-013 was answered for resolved modes in the
[spectroscopy study](../mode-spectroscopy/README.md). The paragraph below
records the question as posed in 0.10.1.

The limiting ratio depends on the way $G$ enters the step. The two candidate couplings make different predictions even after all rest calibration is shared. Selecting A because it gives the desired moving lifetime would be circular. Open question **D1-013** asks whether the dispersion of independently resolved internal modes selects a coupling *before* measuring moving-parent survival. The same gap convention and detector must be used for both candidates. The present results provide model tests and no experimental evidence for a new law of matter.

The continuum weak-coupling mechanism has a substantial history. Dirac walks and survival at fixed momentum also have established precedents. Scientific priority for the walk-specific formulas has not been established. [Dereziński and De Roeck, Friedrichs weak-coupling limit](https://arxiv.org/abs/math-ph/0604058) · [Bisio, D’Ariano and Tosini, Dirac automaton](https://arxiv.org/abs/1212.2839) · [Giacosa, preparation and decay in motion](https://arxiv.org/abs/1512.00232) · [Giraldi, time regimes of the survival curve](https://arxiv.org/abs/1803.07709).
