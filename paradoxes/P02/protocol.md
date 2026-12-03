# P02 protocol: time of arrival on the walk

Frozen before any number of this study is computed. Later changes are dated
addenda.

## Question of the hypothesis

D1-064 and principle 2 (no distinguished measurement). If time is a count of the
ticks of matter, one might hope that the instant a carrier reaches a detector
follows from the walk alone, with the detector as one more physical interaction
and no added rule. The study asks:

1. **Q1.** Does the first-detection distribution depend on how strongly the
   detector couples? If it does, an added rule (the detector model) is needed,
   as in ordinary quantum mechanics.
2. **Q2.** Which of the known candidate distributions does the walk follow in
   the weak- and strong-coupling limits?
3. **Q3.** Is any detection earlier than the light cone allows?

An outcome that changes the hypothesis text is Q1 = "no dependence" (to the
threshold below). The arrival time would then be fixed by the carried time
alone, a statement the programme does not make now. The expected outcome is
dependence: known physics, recorded honestly.

## Model

- **Walk and plane waves.** The walk, coin and conventions are those of
  P01/protocol.md: U = S·C(θ), uniform θ, plane waves e^{i(kx − ωn)} with
  cos ω = cos k cos θ.
- **Ring.** The ring is large enough that nothing wraps during the run.
- **Initial state.** A Gaussian packet on the positive band:
  - amplitude a(k) ∝ exp(−(k − k0)²σ_x²) on the positive-band eigenvector χ_+(k),
    where k0 gives group velocity v0;
  - centre x0 = −300, so the detector at site D = 0 lies ahead of it.
- **Detector.** Partial absorption of strength γ at site D. After every tick the
  two amplitudes on site D are multiplied by √(1 − γ). The removed probability is
  the detection probability of that tick. This is the exact statistics of a
  unitary coupling of site D to a fresh detector mode at every tick (a
  Stinespring dilation), so the detector is a physical interaction.
  - **γ = 1** is projective stroboscopic first detection.
  - The γ grid is {0.01, 0.03, 0.1, 0.3, 1}.
  - F_γ(n) is the detection probability at tick n. P_det = Σ_n F_γ(n).
  - F̂_γ = F_γ / P_det is the normalised distribution.
- **References**, computed on the same lattice without a detector:
  - J(n): the probability that crosses from sites < D to sites ≥ D at tick n,
    which is the exact lattice flux.
  - ρ_D(n) = ‖ψ_D(n)‖², normalised over n: the "quantum clock" distribution of
    Maccone–Sacha.
  - Π_K(n): the Kijowski form with the walk dispersion,
    Π_K(n) = (1/2π) |∫_{v(k)>0} √v(k) a(k) e^{i(kD − ω(k) n)} dk|²,
    normalised over n.

## Grid

- **States.**
  - **Single packet:** θ ∈ {0.1, 0.3}, v0 ∈ {0.3, 0.6}, σ_x ∈ {10, 30}.
  - **Two-packet superposition:** equal weights, both centred at x0, with
    velocities 0.3 and 0.6, the same σ_x and the same θ. It is the state where
    the candidate distributions separate most and the flux can go negative.
- **Run length.** Until 99.9 % of the probability has either been detected or
  passed the detector, or 6000 ticks, whichever comes first. A run stopped by the
  cap reports the undetected remainder.

## Controls

- **C1.** With γ = 0, Σ_n J(n) equals the probability transmitted past D to 1e−10.
- **C2.** Norm conservation: detected + remaining = 1 to 1e−12 at every tick.
- **C3.** Light cone: F_γ(n) = 0 exactly (≤ 1e−15) for every n < D − (rightmost
  initially occupied site).
- **C4.** In the limit of a narrow momentum distribution (σ_x = 30, single
  packet), J, Π_K and the free-flight arrival n ≈ (D − x0)/v0 agree. The means of
  J and Π_K lie within 2 % of (D − x0)/v0.

## Decisions

- **D1 (Q1).** For every state, the total-variation distance TV(F̂_0.03, F̂_1).
  Q1 is "dependence" if TV > 0.05 for at least one state. Also report P_det(γ)
  and the Zeno suppression P_det(1)/P_det(0.1).
- **D2 (Q2, weak coupling).** For γ = 0.01, report TV(F̂_γ, ρ̂_D), TV(F̂_γ, Ĵ)
  and TV(F̂_γ, Π̂_K). Here Ĵ is the positive part of J, normalised, and the
  negative mass of J is reported separately.
  - The weak-coupling distribution is said to follow the candidate with the
    smallest distance, provided that distance is below 0.05 and less than half of
    the next one.
  - Otherwise it follows none.
- **D3 (Q2, strong coupling).** The same distances for γ = 1, plus the distance
  to the normalised local kinetic-density form at D. That form is ‖ψ_D − ψ_{D−1}‖²
  of the undetected evolution, the lattice analogue of Echanobe–del Campo–Muga.
  The same rule applies.
- **D4 (Q3).** C3. Also report the earliest tick with F > 1e−12 against the light
  cone.

## Verdict rules

- **known.** D1 finds dependence. The walk then needs a detector model like
  ordinary quantum mechanics. D2, D3 and D4 are reported as the lattice instance
  of the first-detection literature (Grünbaum et al., Friedman–Kessler–Barkai,
  Thiel et al.).
- **new.** D1 finds no dependence beyond 0.05 in every state. That would be
  proposed for 0.11, as above.

## Limits

One process with OPENBLAS_NUM_THREADS=1, full run within 20 minutes. Tests run
within 60 s on a reduced grid. The full run is `uv run python -m paradoxes.P02.run`.
