# P04 protocol: the arrow of time on the walk (Loschmidt echo)

Frozen before any number of this study is computed. Later changes are dated
addenda.

## Question of the hypothesis

None that a calculation could change. The step of the walk is unitary, so the
model inherits Loschmidt's objection. The study documents this with numbers and
asks one question tied to the programme.

**Q.** How precisely must the clock of matter (the rest phase θ) be reversed for
the past to return? The answer is given as the decay of the Loschmidt echo with
the error δθ.

## Calculations

The walk and conventions are those of P01/protocol.md. The ring has N = 2048
sites. The initial state is localised: one site, upper component.

- **E1 (exact reversal).** Check that U^{−n} U^n ψ = ψ to 1e−12 for n up to 1000.
- **E2 (coarse-grained entropy).**
  - S(n) is the Shannon entropy of the position distribution in bins of 16 sites.
  - Report S(n) for n ≤ 1000 and θ ∈ {0.1, 0.5}, and the fitted slope of S
    against ln n over n ∈ [50, 1000].
  - Ballistic spreading predicts a slope of 1. Requirement: the slope lies within
    0.1 of 1.
  - Show that S returns to its initial value under exact reversal.
- **E3 (echo, uniform error).**
  - M(n) = |⟨ψ| U'^{−n} U^n |ψ⟩|², where U' uses θ + δθ everywhere,
    δθ ∈ {1e−4, 1e−3, 1e−2}.
  - Fit ln M against n² (Gaussian regime) and against n (exponential regime) over
    the range where M > 0.05. Report both residuals.
  - The regime with the smaller residual is reported. No threshold.
- **E4 (echo, disordered error).**
  - The same, with δθ_x drawn independently and uniformly from [−δ, δ], seed 0,
    δ ∈ {1e−3, 1e−2, 1e−1}.
  - Report the regime and, for the exponential regime, the rate against δ²
    (Fermi-golden-rule scaling, literature.md).
  - Report the fitted exponent of rate ∝ δ^p. Requirement for calling it Fermi
    golden rule: p ∈ [1.8, 2.2].
- **E5 (the programme's number).** δθ_half is the error at which M(1000) = 1/2,
  for uniform and for disordered error, by bisection to 1e−3 relative.

## Verdict rule

**out-of-reach.** The model is reversible and gives no arrow. E2 to E5 are
reported as the lattice instance of known echo physics: Peres, Jalabert–Pastawski,
and Gorin et al. for the regimes. They enter the registry as one claim with
novelty *known*.

## Limits

One process with OPENBLAS_NUM_THREADS=1, full run within 10 minutes, tests within
60 s. The full run is `uv run python -m paradoxes.P04.run`.

## Addendum 2026-12-03 (after the referee report, wave 6)

Frozen text above is unchanged.

- E5 procedure as run: a scan of the error on a logarithmic grid (121 points from
  1e−5 to 1) for the first crossing of M(1000) = 1/2, then bisection inside that
  interval to 1e−3 relative. The echo is not monotone in the error, so the crossing
  is the first one found by the scan.
- Reading of E3 and E4: the uniform error is dephasing of the walk's plane waves in a
  translation-invariant (integrable) system, M(n) = |Σ_k |a(k)|² exp(−i n δθ ∂ω/∂θ)|²,
  so the golden-rule exponent test applies to the disordered error only. References for
  the regular case: Peres 1984; Prosen and Žnidarič, J. Phys. A 35, 1455 (2002). The
  golden rule for the disordered case: Jacquod, Silvestrov and Beenakker, PRE 64,
  055203(R) (2001). Jalabert and Pastawski concern classically chaotic systems.
- The verdict out-of-reach refers to the arrow of time. The reversal and the echo
  computation are within reach and are recorded as known (D1-107).
