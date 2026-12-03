# An uneven tick field, seen by matter that flies through it

**D1-113 to D1-117, issue [#4](https://github.com/clickbytes/time-matters/issues/4).** Suppose the field that sets the rate of matter (D1-096) has a small random part, frozen in the rest frame of the lattice, and suppose that frame is the rest frame of the cosmic background, through which the laboratory moves at 369.82 km/s. Then a heavy object held on two paths loses its interference at a rate proportional to the square of its mass, light is not touched at all, and only the part of the path separation that lies across our direction of flight counts. Free matter is heated, again only across that direction. Measurements on free particles allow a random part of at most 1.7e-22 of the rate at a grain size of 100 nm; at that largest allowed value an object of about 5,000 atomic mass units would lose its interference in one second. This is noise of the kind that collapse models use, and it removes interference without choosing an outcome. The dependence on direction is stated in words in the literature and was not found calculated there. On the walk, 32 of 36 eligible test cases passed the frozen requirements and four failed; the failures are reported below as they are.

**Core question named before the study:** ARC-042 (single outcomes), ARC-043 (the arrow of time), ARC-044 (a prediction not put in by hand) and the author's question D1-064. Outcome that would change HYPOTHESIS.md: a loss of interference whose dependence on the direction of our motion is not in the literature and can be measured.

**The author's question (D1-111, 2026-12-03):** space-time may be uneven at small scales along the path we fly, and there may be outside parameters that nobody has taken into account.

Frozen protocol, committed before any number: [protocol.md](protocol.md), with addendum 1 (inputs of Part B, before any bound) and addendum 2 (after the lattice run). Literature: [literature.md](literature.md). Proof: [proofs/D1-115.md](../../../proofs/D1-115.md). Code: `src/hrcm/uneven_field.py`, runs `run.py`, tests `tests/test_uneven_field.py` (formulas and small rings), `tests/test_uneven_field_outcome.py` (the stored outcome), `tests/test_uneven_field_finite_time.py` (second order at finite time), `tests/test_uneven_field_bounds.py` and `tests/test_uneven_field_replication.py`. Data: [lattice.csv](lattice.csv), [visibility.csv](visibility.csv), [bounds.csv](bounds.csv), [replication.csv](replication.csv); inputs [experiments.toml](experiments.toml).

## The two assumptions

Neither is a statement of the hypothesis. They are inputs to be bounded.

- **D1-113.** The field is b(x) = 1 + ε(x), with ε a Gaussian random pattern of zero mean, variance σ² and one correlation length ℓ, static in the rest frame of the lattice. It scales the gap and nothing else, as in D1-096.
- **D1-114.** The rest frame of the lattice is the frame in which the dipole of the cosmic microwave background vanishes. The laboratory moves through the pattern at w = 369.82 km/s (Planck 2018).

σ and ℓ are not fitted to anything. In the continuum the model is a static random Newtonian potential c²ε(r), swept through the laboratory at w and coupled to mass.

## What is proved (D1-115)

For the walk U = S C(θ_x) with θ_x = θ₀(1 + ε_x), to second order in σ:

1. The pattern scatters a carrier forward at the rate Γ_f = θ₀²σ²D² Ĉ(0)/|v| per tick and backward at Γ_b = θ₀²σ² Ĉ(2k)/|v|. D = tan θ₀ / tan ω is the rate of the carried clock, v the group velocity and Ĉ the structure factor of the pattern. The backward matrix element is exactly one; it follows from the unit vector of D1-060. These are long-time rates: they hold after a number of ticks large against 2π divided by the distance of the eigenphase from its band edge.
2. **Side by side.** A carrier on two tracks whose patterns have the correlation ρ keeps the mean overlap exp(−(1 − ρ)(Γ_f + Γ_b) n).
3. **In line.** Two packets on one track, one a distance d behind the other, see the same grains one after the other. Their mean overlap does not decay with time; it stays at exp(−Γ_f d / v). This step is derived in the ray limit.
4. **Control.** If the rest phase is instead uniform in space and redrawn at every tick, the mean overlap is exp(−(1 − ρ) θ₀²σ² n) exactly, for any state.
5. **No gap, no effect.** For θ₀ = 0 the step does not contain the field.
6. **Continuum.** For a point mass m at rest in a laboratory that moves at w through a pattern with correlation σ² exp(−r²/2ℓ²), and for times long against ℓ/w:
   - two paths a vector d apart acquire a phase difference of variance 2 (mc²/ħ)² σ² √(2π) (ℓ T / w) (1 − exp(−d⊥²/2ℓ²)), where d⊥ is the part of d transverse to w;
   - the momentum diffuses only transverse to w, and the heating per unit mass is h = c⁴σ²√(2π)/(ℓw).

**Why only across the motion.** In the frame of the pattern the potential is static, so the energy of the object is conserved there. The object has the large momentum m w. A static potential can turn that momentum and cannot change its size, so each kick is perpendicular to w up to a term of second order, q²/(2mw). The same bookkeeping says where the heat comes from: from the motion through the pattern, which slows by h/w, at most 4e-14 m/s² at the bounds below. This last number is arithmetic from part 6 and is not tested.

**Relation to collapse models.** With the collapse rate per nucleon λ = (m₀c²/ħ)² σ² √(2π) ℓ / w and the length r_C = ℓ/√2, the loss of interference of a point particle is the formula of the CSL model, λ[1 − exp(−x²/4r_C²)] times the square of the nucleon number, with one change: the separation x is replaced by its part transverse to w. The heating is 2/3 of the isotropic CSL heating at the same parameters. The noise is not white: a point of the laboratory sees a correlation time ℓ/w, a cut-off of 3.7e12 per second at ℓ = 100 nm.

## What the walk shows (D1-116)

A ring of 4096 sites, a packet 64 sites wide, 400 realisations of the pattern per case, up to 2000 ticks, two kinds of pattern (white, and smooth with a correlation length of 8 sites). The run took 1234 s on one thread. Of 43 cases 36 were eligible under the frozen rules; 32 passed and 4 failed.

| Set | What it tests | Eligible | Passed | Result |
|:--|:--|---:|---:|:--|
| L1 | side by side: the rate (1 − ρ)(Γ_f + Γ_b) | 18 | 17 | fitted over predicted between 0.83 and 1.18; for the white pattern within 3 percent in six of seven cases and 8 percent low in the seventh |
| L2 | reflection: R(n) = Γ_b n | 7 | 5 | 0.91 to 0.96 where it passed; 0.59 and 0.80 where it failed |
| L3 | in line: a plateau at exp(−Γ_f d / v) | 2 | 1 | visibility 0.63 and 0.49 at tick 2000, where side by side leaves 0.038 and 0.027 |
| L4 | control: unevenness in time | 8 | 8 | fitted over predicted between 0.92 and 1.07, all within three standard errors |
| L5 | no gap | 1 | 1 | overlap equal to one to 2.2e-16 at every tick |

**The four failures, as they are.**

- *L1, smooth pattern, (θ₀, k₀) = (0.1, 0.05), σ = 0.1, ρ = 0.* Fitted rate 0.005695 against 0.006860, 17 percent low, with a standard error of 0.000207.
- *L2, (0.1, 0.05), σ = 0.2* and *L2, (0.2, 0.1), σ = 0.1.* The reflected weight grows at 0.593 and 0.798 of the predicted rate.
- *L3, (0.1, 0.2), σ = 0.2.* The visibility is not flat: 0.57 at tick 500, 0.49 at tick 2000, against a plateau of 0.605.

Three of the four have the slowest carriers of the grid, (0.1, 0.05) and (0.2, 0.1), whose eigenphase lies within 0.024 of the bottom of the band. Three of the four have the strongest pattern of their set.

**What was looked at after the result** (addendum 2 of the protocol; none of it is a requirement):

- The predictions of Part L are long-time rates. The requirement L2 applied them in a window that ends at tick 110, and the limit needs a number of ticks large against 2π over the distance to the band edge: 534 ticks and 270 ticks in the two failed cases. The same second-order theory evaluated at the finite number of ticks (`second_order`) gives 0.62 and 0.86 of the long-time rate there, and 0.98 to 1.00 in the five cases that passed. The lattice is 4 to 8 percent below it in all seven. The fault is in the protocol, which stated the law without its condition; part 1 of D1-115 now carries the condition.
- In the failed L1 case the lattice follows second order at finite time up to an exponent of one half, as in the other three cases examined, and falls 19 percent below it at an exponent of 2.5. The cause is not established; the case with the same pattern and ρ = 0.5 passes at 1.002.
- In the failed L3 case the smooth pattern still reflects: Γ_b n reaches 0.11 by tick 2000, against 2e-8 in the case that passed. The protocol had called a structure factor below one hundredth negligible. Whether that accounts for the whole decline was not tested.

**Replication.** An independent code (the shift done in momentum space, the pattern built from its structure factor, its own seeds, 200 realisations) ran seven cases in 1650 s. Six passed. The reflection case (0.1, 0.05), σ = 0.2 failed there too, at 0.587 against 0.593 in the main run. The in-line case without reflection gave 0.599 ± 0.023 against a plateau of 0.624. In every case compared the two codes agree within three combined standard errors. The matrix elements D² and 1 of part 1 agree to twelve digits in both codes.

**What this supports and what it does not.** The exact statements hold exactly: the control in time and the carrier without a gap. The contrast between paths side by side and paths in line is a factor of 17 to 18 in visibility at tick 2000 in both cases. The rate formulas hold within 10 percent or three standard errors where the carrier is not close to the bottom of its band, and for weak patterns. The exponential form at large exponents and the flat plateau are not confirmed in general. The lattice runs use patterns of 5 to 25 percent so that something happens in 2000 ticks; the continuum formulas of part 6 belong to the opposite regime, a pattern of 1e-22 and an object whose kinetic frequency against the cosmic frame, about 1e20 per second for an atom, exceeds every rate of this study by twenty orders. That regime rests on the proof and on the quadrature checks, not on these runs.

## What measurements allow (D1-117)

Inputs, each from a source read in full ([literature.md](literature.md), sections D1, D3, D4) and entered in [experiments.toml](experiments.toml) before any bound was computed:

- the molecule interferometer of Fein et al. 2019: 26,777 atomic mass units, 7.5 ms, grating period 266 nm, observed over expected visibility 0.93 ± 0.06, taken as at least 0.81;
- the free cloud of rubidium atoms of Kovachy et al. 2015 (Phys. Rev. Lett. 114, 143004): heating of 20 ± 30 pK/s, taken as at most 80 pK/s, which is 1.53e-8 W/kg for a direction that turns against w during the day.

| ℓ (m) | σ_max | set by | one-second mass (u) | λ equivalent (1/s) | counts |
|---:|---:|:--|---:|---:|:--|
| 1e-9 | 1.7e-23 | heating | 5.1e5 | 3.8e-12 | no: the object would be larger than ℓ |
| 3.2e-9 | 3.0e-23 | heating | 1.6e5 | 3.8e-11 | no: the object would be larger than ℓ |
| 1e-8 | 5.3e-23 | heating | 5.1e4 | 3.8e-10 | yes |
| 3.2e-8 | 9.4e-23 | heating | 1.6e4 | 3.8e-9 | yes |
| 1e-7 | 1.7e-22 | heating | 5.1e3 | 3.8e-8 | yes |
| 3.2e-7 | 2.4e-22 | interferometer | 2.0e3 | 2.4e-7 | yes |
| 1e-6 | 4.1e-22 | interferometer | 6.7e2 | 2.2e-6 | yes |
| 1e-5 | 1.3e-21 | interferometer | 67 | 2.2e-4 | yes |
| 1e-4 | 4.0e-21 | interferometer | 6.7 | 2.2e-2 | yes |
| 1e-3 | 1.3e-20 | interferometer | 0.67 | 2.2 | yes |

The full table of 13 lengths is [bounds.csv](bounds.csv). The one-second mass M_1s is the mass of a point object that, at σ_max, loses its interference in one second when held on two paths more than ℓ apart across w. Where heating sets the bound it is ħ/(ℓ√h_max).

Reading the table:

- **How small.** At a grain size of 100 nm the random part of the rate is at most 1.7e-22. For scale: the Earth's gravity changes the rate by 1.1e-23 between two points 100 nm apart in height, so the allowed random part is about fifteen times that tilt.
- **Consistency.** The heating row at 100 nm is λ/r_C² = 7.6e6 per m² s. Bilardello et al. 2016 obtain 5e6 from the same cloud for the CSL model; the two agree within a factor of two, as they should, because the model is that noise with one direction removed.
- **Above 266 nm the table is weak.** Those rows are set by one interferometer whose paths are 266 nm apart. An atom interferometer with a separation of centimetres would tighten them by orders of magnitude: the last row allows a hydrogen atom to lose its interference in a second over a millimetre, which large atom interferometers contradict. The half-metre interferometer of Kovachy et al. (Nature 528, 530) was left out because only its abstract could be read ([#21](https://github.com/clickbytes/time-matters/issues/21)).
- **B1 is an estimate of the order of magnitude.** A grating interferometer does not hold two paths at a fixed separation, the molecule is not a point, and the separation and the size used are conventions of addendum 1.

## Decisions

By the rules of the frozen protocol and its addendum 1:

1. **The laws of the walk.** The rule asks that every eligible case pass. Four of 36 did not, so the laws as frozen are not confirmed in full. The exact ones (L4, L5) hold. The rate laws L1 and L2 hold in 22 of 25 cases, and the two L2 failures are the protocol's own, a long-time law used at short times. The plateau of L3 holds in the case without reflection and in its replication, and fails in the other.
2. **Novelty of the direction dependence.** Not `new`. It is stated in words in the literature (Adler 2018) and no calculation of it was found; D1-115 is recorded as `reformulation`.
3. **The idea as a rule for events: open and within reach.** For correlation lengths of 10 nm to 100 nm, the lengths at most the 266 nm already reached with molecules, the one-second mass is 5e3 to 5e4 atomic mass units, far below the 1e9 of the rule. The verdict says only that free-particle measurements do not exclude a pattern strong enough to matter for objects that interferometers are approaching. It is the window in which collapse models are tested, seen from this model, and the tighter bounds from bulk matter are not yet applied to it.
4. **Nothing changes in HYPOTHESIS.md.** D1-113 and D1-114 stay assumptions of this study. Adopting either would be a change of formulation and the author's decision.

**What it means for the hypothesis.** The author's intuition has a definite form in the model, and that form is testable: an uneven field would be seen first as a loss of interference of heavy objects that depends on the hour of the sidereal day, and as heating across our direction of flight. The model adds two things to what is known. The noise acts on the rest phase, so light is exempt by construction and mass enters squared without a further assumption. And the cosmic frame gives the noise a direction, which collapse models at rest in the laboratory do not have. It does not give single outcomes.

**Follow-up questions, with the first step of each.**

- Do the bounds from bulk bodies close the window? First step: the force spectrum on an extended body in the swept pattern ([#19](https://github.com/clickbytes/time-matters/issues/19)). Outcome that decides: M_1s above 1e9 atomic mass units at every length up to 266 nm.
- How large is the daily signal in a named experiment? First step: the angle between an apparatus and our velocity over a sidereal day ([#20](https://github.com/clickbytes/time-matters/issues/20)). Outcome: a modulation depth that existing data could show or exclude.
- What do large atom interferometers add? First step: the full text of the half-metre experiment ([#21](https://github.com/clickbytes/time-matters/issues/21)).
- Does the idea survive if the field acts on light too? First step: the travel-time noise of a gapless carrier in the field of D1-102 ([#22](https://github.com/clickbytes/time-matters/issues/22)).

**Recommended next:** #19. It is the one step that can close the idea, it reuses the derivation of part 6, and #20 needs its answer to know which experiments are worth a daily analysis.

## What the study does not show

- **No single outcome.** Each realisation of the pattern is an ordinary potential and the evolution stays unitary. Interference is lost in the mean over patterns, as with any random potential (Bassi et al. 2013, footnote 5). ARC-042 stays where it was. What the idea would give, if the field were uneven, is a physical place where records of heavy objects become stable in practice, with a threshold in mass set by two numbers.
- **Bulk matter.** The published bounds on collapse models from cantilevers, LISA Pathfinder and the heating of cold crystals are 10 to 1,000 times tighter in λ at r_C = 1e-7 m than the free-particle bound used here. They were left out because the response of an extended or bound body to a swept pattern is not derived. If they carried over unchanged, M_1s at 100 nm would rise to between 1.6e4 and 1.7e5 atomic mass units, still below the 1e9 of the decision rule. That is an estimate, not a result ([#19](https://github.com/clickbytes/time-matters/issues/19)).
- **The daily signal in numbers.** Only the dependence on d⊥ is derived. The angle between a given apparatus and w over a sidereal day is not computed ([#20](https://github.com/clickbytes/time-matters/issues/20)).
- **Where the unevenness would come from.** D1-113 is an input ([#9](https://github.com/clickbytes/time-matters/issues/9)).
- **Light.** A field that scales the whole step (D1-102) would act on light too and would meet the bounds from distant sources ([#22](https://github.com/clickbytes/time-matters/issues/22)).
- Unevenness that changes in time by itself, bodies larger than ℓ and bound matter.

## Novelty

- Noise coupled to mass, whose averaged effect is the master equation of collapse models: known (Bassi et al. 2013; Bassi, Grossardt and Ulbricht 2017; Carlesso, Ferialdi and Bassi 2018; Karolyhazy 1966).
- The cosmic background frame as the rest frame of such noise: known (Adler 2018; Bassi et al. 2013; Bilardello et al. 2016; Pearle 1999).
- The dependence on direction: stated in words by Adler, Found. Phys. 48, 1557 (2018): "a direction dependence of the spatial and temporal correlations that has not been systematically incorporated into phenomenological studies". The quotation was checked against the arXiv text. He gives the boosted correlator and no rate. The dissipative variant has a boost parameter (Bilardello et al. 2016; Toroš et al. 2017, 2018), which acts as a drift and not on the direction of a separation. A daily modulation of decoherence is proposed for a wind of dark matter (Riedel and Yavin 2017).
- Not found: that only the transverse part of a separation loses interference, that the momentum diffuses only transversely, the 1/w law, a sidereal signal for collapse or gravitational noise. The search read titles and abstracts and part of it may have been throttled, so D1-115 is recorded as `reformulation`: a known kind of noise with its direction dependence worked out. A second search was made on 2026-12-03 (citations of Adler 2018, of Riedel and Yavin 2017 and of Bilardello et al. 2016, phrase searches, and the full text of three papers; [literature note, Section G](literature.md)): it found no calculation either, so the label stays. Two searches that found none are not a proof that none exists: most papers were read as title or abstract only, and whether D1-115 may be called `new` is the author's decision ([#21](https://github.com/clickbytes/time-matters/issues/21), [#18](https://github.com/clickbytes/time-matters/issues/18)).
- Random coin angles on a walk: localisation and diffusion are known (Joye and Merkli 2010; Ahlbrecht et al. 2011; Obuse and Kawakami 2011). No weak-disorder rate in the form of part 1 was found in the parts read.

## Reproduction

~~~sh
OPENBLAS_NUM_THREADS=1 uv run python directions/d1-duration/uneven-field/run.py lattice
OPENBLAS_NUM_THREADS=1 uv run python directions/d1-duration/uneven-field/run.py bounds
OPENBLAS_NUM_THREADS=1 uv run python directions/d1-duration/uneven-field/replication.py
OPENBLAS_NUM_THREADS=1 uv run pytest tests/ -k uneven_field
~~~
