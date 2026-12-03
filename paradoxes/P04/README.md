# P04: the arrow of time on the walk (Loschmidt echo)

Computation of the frozen protocol (`protocol.md`). Run: `uv run python -m paradoxes.P04.run` (about 15 s,
one process, OPENBLAS_NUM_THREADS=1). Tests: `uv run pytest paradoxes/P04 -q`.

## Question

The step of the walk is unitary, so the model inherits Loschmidt's objection and no calculation can
change that. The question tied to the programme is: how precisely must the clock of matter (the rest
phase theta) be reversed for the past to return? The answer is the decay of the Loschmidt echo with the
error delta-theta.

## Method

Ring of N = 2048 sites, initial state one site (1024), upper component. One tick is U = S C(theta_x)
(coin first, then the shift), as in P01. The exact inverse is "unshift, then the coin with -theta".
Echo: M(n) = |<psi|U'^-n U^n|psi>|^2 is computed as |<U'^n psi|U^n psi>|^2, an identity for unitary U'
that gives all n in one pass; a test checks it against the literal U'^-n U^n psi. Entropy: Shannon
entropy of the position distribution in 128 bins of 16 sites. Slope: least squares of S against ln n
over every integer n in [50, 1000]. Both theta in {0.1, 0.5} are used in every part (the protocol names
them for E2 only; the same pair is used for E1 and E3-E5). Disorder: delta_x = delta * U[-1, 1] from
`default_rng(0)`, the same draw scaled for every delta; the unperturbed walk U has uniform theta.
Fits of ln M: through the origin (M(0) = 1), over n = 1 ... the last n before M first reaches 0.05.
The residual is the RMS of ln M minus the fit; the relative residual divides it by the RMS of ln M.
The regime reported is the one with the smaller (absolute) residual. Results are in `results/*.csv`
(entropy and echo are downsampled to every third tick plus n = 1000).

## Results

**E1 (exact reversal).** Largest |U^-n U^n psi - psi| over n = 100, 200, ..., 1000: 1.1e-13 (theta = 0.1)
and 8.0e-14 (theta = 0.5). Threshold 1e-12: pass. The error is rounding, it grows with n.

**E2 (coarse-grained entropy).** S grows from 0 and reaches 2.14 (theta = 0.1) and 3.79 (theta = 0.5)
at its largest, against the ceiling ln 128 = 4.85. Slope against ln n over [50, 1000]: 0.489 for theta =
0.1 and 0.836 for theta = 0.5. Requirement |slope - 1| <= 0.1: **fails for both** (0.511 and 0.164
away). Under exact reversal S returns to S(0) = 0 within 2.2e-13 and 1.6e-13 (pass).

**E3 (uniform error).**

| theta | delta | M(1000) | resid Gauss | resid exp | regime |
|---|---|---|---|---|---|
| 0.1 | 1e-4 | 0.999 | 3.3e-8 | 1.0e-4 | Gaussian |
| 0.1 | 1e-3 | 0.915 | 2.0e-4 | 9.9e-3 | Gaussian |
| 0.1 | 1e-2 | 0.105 | 0.31 | 0.088 | exponential |
| 0.5 | 1e-4 | 0.997 | 7.8e-8 | 3.6e-4 | Gaussian |
| 0.5 | 1e-3 | 0.717 | 8.5e-4 | 3.8e-2 | Gaussian |
| 0.5 | 1e-2 | 0.012 | 0.074 | 0.37 | Gaussian (265 points) |

The small errors are Gaussian with ln M = -a n^2, a = 0.091 delta^2 (theta 0.1) and 0.32 delta^2
(theta 0.5). At delta = 1e-2 and theta = 0.1 the decay is slower than Gaussian
at long times and the exponential fit wins, although neither fit is good (relative residual 7 %). No
threshold applies.

**E4 (disordered error).** The exponential regime wins in all six cases (relative residual 2 to 8 %,
Gaussian 18 to 31 %). Rates Gamma = -d ln M / dn, and Gamma / delta^2:

| theta | delta | Gamma | Gamma / delta^2 |
|---|---|---|---|
| 0.1 | 1e-3 | 4.27e-7 | 0.427 |
| 0.1 | 1e-2 | 4.39e-5 | 0.439 |
| 0.1 | 1e-1 | 3.78e-3 | 0.378 |
| 0.5 | 1e-3 | 1.05e-6 | 1.048 |
| 0.5 | 1e-2 | 1.05e-4 | 1.047 |
| 0.5 | 1e-1 | 5.50e-3 | 0.550 |

Fitted exponent of Gamma ~ delta^p: p = 1.97 (theta = 0.1) and p = 1.86 (theta = 0.5). Requirement
p in [1.8, 2.2]: **pass for both**. The ratio Gamma / delta^2 is constant for delta <= 1e-2 and falls
at delta = 0.1, so the exponent is below 2 only because of the largest delta. For the uniform error
(not required by the protocol) the same fit gives p = 1.74 and 1.75, but there the rates are not
rates of an exponential regime (Gaussian wins), so that number is not a golden-rule exponent.

**E5 (delta-theta_half, M(1000) = 1/2, bisection to 1e-3 relative).**

| theta | uniform | disordered |
|---|---|---|
| 0.1 | 3.13e-3 | 3.90e-2 |
| 0.5 | 1.42e-3 | 3.31e-2 |

A clock error of about 1e-3 to 3e-3 rad per tick, applied everywhere, destroys the return after 1000
ticks. Independent errors per site need about ten times more.

## Requirements against the frozen thresholds

| Requirement | Threshold | Result | Verdict |
|---|---|---|---|
| E1 reversal | 1e-12 | 1.1e-13, 8.0e-14 | pass |
| E2 S returns | (no number; "returns") | 2.2e-13, 1.6e-13 (judged with the 1e-12 of E1) | pass |
| E2 slope | within 0.1 of 1 | 0.489, 0.836 | fail |
| E3 regime | none | Gaussian for small errors | reported |
| E4 exponent | p in [1.8, 2.2] | 1.97, 1.86 | pass |
| E5 delta_half | none, 1e-3 relative | table above | reported |

## Implied verdict

The protocol's rule gives **out-of-reach**: the walk is exactly reversible (E1), so it has no arrow; E2
to E5 are the lattice instance of known echo physics (Peres, Jalabert-Pastawski, Gorin et al.), one
claim with novelty *known*. The failed slope requirement does not change that. It says that the
16-site coarse-grained entropy of this walk is not ln n over [50, 1000]; the entropy ceiling is not
reached, and for small theta most of the probability sits near the fronts (inference, not tested), so
S saturates well below ln 128. The Gaussian regime of E3 and the golden-rule scaling of E4 match
literature.md section "What this means for P04"; no Lyapunov regime was looked for or found.

## Protocol issues

- E2 "S returns to its initial value" has no tolerance; 1e-12 (the E1 value) was used.
- Which theta E1, E3, E4, E5 use is not stated; both values of E2 were used.
- "Fit over the range where M > 0.05" was read as n = 1 up to the first n with M <= 0.05, and the
  fits pass through the origin (M(0) = 1, no free intercept). When M never falls below 0.05
  (delta <= 1e-3), the range is all n up to 1000. "Residual" was read as the absolute RMS in ln M; the
  relative residual is also reported. For a decay this small both fits are tiny in absolute terms.
- The E4 rate for p is the exponential-fit rate in every case, also if the exponential regime did not
  win; for the disordered case it always won.
- M(n) is not monotone in general, and M(1000) as a function of delta may cross 1/2 more than once. E5
  takes the smallest crossing found on a log grid of 121 points in [1e-5, 1] and bisects there.
- The echo in E3 and E4 uses one disorder realisation (seed 0), so the rates carry sample noise that
  the protocol does not quantify.
- The ring of 2048 sites wraps at n ~ 1024 / v; for n <= 1000 and speed < 1 nothing wraps.
