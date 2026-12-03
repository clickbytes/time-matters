# P02 - Time of arrival on the coined lattice: literature note

Literature pass of 2026-12-03. Citations are keys in `references.bib` (prefix `P02:` omitted here, so `[kijowski1974]` means `P02:kijowski1974`). Bibliographic data (authors, title, journal, volume, pages, year, DOI) were checked against Crossref and/or the arXiv API. Where a formula comes from a text I could read in full, the source is named. Where I derived or stated a formula myself it is marked **(derived here)** and carries no citation weight. Items not verified are collected at the end.

Conventions: hbar is kept explicit in continuum formulas. D is the detector site, tau the sampling period, n the tick count.

---

## 1. The arrival-time problem in the continuum

### 1.1 Why there is no time operator, and the main candidates

- **Pauli's objection.** Energy generates time translations, so a self-adjoint time operator conjugate to H would need a continuous, unbounded energy spectrum. For a Hamiltonian bounded below this fails. Stated in this form in [roncallo2023] (Introduction). The original is Pauli's Handbuch article (see Unverified).
- **Allcock 1969.** Three papers [allcock1969a, allcock1969b, allcock1969c]. Allcock proposed two detector models: a pulsed, periodic removal of the wave function at x>0 every tau, and a continuous complex potential -i V0 on x>0. He discarded the short-tau / large-V0 limit because the wave is reflected. This is the first discussion of what is now the Zeno effect, eight years before Misra and Sudarshan [misra1977]. Summary of Allcock's content as given in [echanobe2008]. Allcock's own estimate of the equivalence between the two models: time resolution of order tau in the chopping model and hbar/(2 V0) in the complex-potential model [echanobe2008].
- **Aharonov-Bohm 1961** [aharonovbohm1961]: quantisation of the classical time of arrival with a symmetric ordering. Its result agrees with Kijowski's distribution for states of one momentum sign [roncallo2023].
- **Kijowski 1974** [kijowski1974], axiomatic construction. Comment and clarification in [kijowski1999].
- **Reviews and collections.** Muga and Leavens, Phys. Rep. 338, 353 (2000) [mugaleavens2000]. Lecture Notes in Physics volume "Time in Quantum Mechanics" (2002) [timeqm2002]; a 2008 record with the same title exists [timeqm2008] (see Unverified for the edition question). Grot, Rovelli and Tate, Phys. Rev. A 54, 4676 (1996) [grot1996]. Delgado and Muga, Phys. Rev. A 56, 3425 (1997) [delgado1997], who construct a self-adjoint operator conjugate to H times sign(p) and show the flux is positive only for states of definite momentum sign (as summarised in [roncallo2023]).
- **Box limit.** Galapon et al. [galapon2005] show that the Kijowski distribution on the whole line is the limit of the confined-particle arrival-time distribution as the box length goes to infinity.

### 1.2 The distributions, exactly

Free particle of mass m, detector at x=0, wave function psi(x,t), momentum amplitude psi~(p) with the integral of |psi~|^2 dp equal to 1.

**Quantum flux** (from the Schroedinger current operator) [roncallo2023, eq. 7-9; naidon2026prl]:

    J(x,t) = (hbar/m) Im[ psi*(x,t) d_x psi(x,t) ],     Pi_F(t) = J(0,t) / N_F,   N_F = integral of J(0,t) dt.

The flux is not positive definite. Kijowski noted that it cannot in general be read as a probability density; Delgado and Muga showed positivity for definite momentum sign [roncallo2023]. Negative flux for purely positive momentum is quantum backflow, introduced by Bracken and Melloy [bracken1994] [roncallo2023]. The bound on the backflowing probability is quoted as about 0.04 [ashfaque2019] (secondary source).

**Kijowski distribution.** For a state with momentum support only on p>0 (the p<0 part is treated the same way with |p|; for general states the two contributions are added and renormalised, see [roncallo2023, eq. 5-6]):

    Pi_K(t) = 1/(2 pi m hbar) * | integral_0^inf dp sqrt(p) psi~(p) exp(-i p^2 t / (2 m hbar)) |^2.

Check made here **(derived here)**: integrating over t gives a delta function in p^2 - p'^2 and returns the norm of psi~, so Pi_K is normalised to 1 by construction. The prefactor is not legible in the text extraction of [roncallo2023, eq. 1]; the form above is fixed by that normalisation. Naidon et al. give the same object in a k-space form for a planar surface, with |k_x|^(1/2) and a Heaviside step in k_x [naidon2026prl]. Leavens gave an equivalent position-space form with a kernel built from the combination psi(x,t) - psi(0,t) and a weight |x|^(-3/2) [leavens1998, as cited in roncallo2023, eq. 3-4]; I did not read the exact coefficients and do not reproduce them.

Properties: positive, normalised, and Kijowski's axioms single it out as the best approximation to any other candidate in the sense of equal mean arrival time and a lower bound on the second moment [roncallo2023]. Leavens points to paradoxical behaviour: for a particle approaching an infinite barrier it gives non-zero probability in forbidden regions [leavens1998, as cited in roncallo2023].

**Echanobe normalised Zeno distribution** (see 2.4): Pi_Zeno(t) = (hbar/(m k0)) <psi(t)| k delta(x) k |psi(t)>, which is proportional to |d_x psi(0,t)|^2, a local kinetic energy density, with k0 the mean initial wave number [echanobe2008, eq. 9]. The extraction of eq. 9 lost Greek letters; the form in words (local kinetic energy density, derivative of the wave function at the detector) is stated in the paper's text and I read it that way.

**Semiclassical distribution** [roncallo2023, eq. 10]: the momentum distribution mapped to time through t = m L / p, where L is the source-detector distance.

**Quantum clock** [maccone2020, roncallo2023]: Pi_C(t) = |psi(0,t)|^2 / N_C(T), with N_C(T) the integral of |psi(0,t)|^2 over [-T/2, T/2] and T a regularisation parameter. N_C grows with T for a packet that spreads while crossing the detector, so Pi_C is not normalisable in the limit [roncallo2023].

**Gaussian packets.** I found no closed analytic formula for Pi_K or Pi_F of a Gaussian in the sources read. The literature compares them numerically. For experimentally feasible Gaussians, Kijowski, flux and semiclassical distributions are nearly indistinguishable, while the quantum clock differs visibly [cavendish2024]. Echanobe et al. show for a two-Gaussian state that the Zeno distribution differs from both J and Pi_K, and for a single Gaussian that the three are similar [echanobe2008, figs. 2-3].

### 1.3 Relativistic and Dirac versions

- Leon, J. Phys. A 30, 4791 (1997) [leon1997]: time-of-arrival formalism for the relativistic particle. I read the bibliographic record only, not the content.
- **Dirac in 1+1 dimensions.** Alonso, Sala Mayato and Leavens, Phys. Rev. A 66, 042108 (2002) [alonso2002]: Feynman checkerboard paths gave Wigner's arrival-time distribution including all arrivals. The authors attempt a first-arrival distribution with the same paths. Result: **a distribution of intrinsic first-arrival times for a Dirac electron cannot in general be consistently defined using checkerboard paths, not even approximately in the non-relativistic regime** [alonso2002]. This is directly relevant to P02, because the coined walk is the discrete analogue of the checkerboard. See also [leavens2000wigner].
- **Dirac backflow.** Melloy and Bracken [melloy1998]. Per a later paper, the maximum backflow depends only on a dimensionless constant built from mass, the backflow period, c and hbar, and goes to the non-relativistic value as c goes to infinity [ashfaque2019] (secondary source; I could not retrieve the original abstract).
- **Dirac detection by absorbing boundary condition** (Tumulka's ABCD): [tahvildar2021] prove well-posedness in 1D and give explicit first-arrival distributions at the interval ends. This is a detection-time prediction for Dirac particles in one space dimension and is the closest continuum analogue to a "partial absorption at D" model.
- I found no paper that writes down a Kijowski-type distribution for the 1+1 Dirac equation. This is a negative result of my searches, not a proof of absence.

### 1.4 Bohmian arrival times and the spin dispute

- Bohmian arrival time is the first time the trajectory hits the detector. For the Schroedinger case the flux is related to the Bohmian distribution when trajectories cross once [roncallo2023]; [leavens1998].
- **Das and Duerr 2019** [das2019] (also [dasnothdurr2019]): for spin-1/2 particles governed by the Pauli equation, Bohmian arrival-time statistics differ markedly from the flux and semiclassical ones, and the authors propose a test.
- **Dispute.** Goldstein, Tumulka and Zanghi [goldstein2024a]: the Das-Duerr distributions, due to their spin dependence, do not arise from a POVM, so no experiment measures them; arrival time as such is "nonmeasurable". Follow-up on arrival versus detection times in [goldstein2024b]. Jozani and Tumulka [jozani2026] compute detection-time distributions from absorbing boundary conditions and imaginary potentials for spin 0 and 1/2, find partial reflection, and compare with Das and Duerr.
- **Maccone and Sacha** [maccone2020]: conditioning on a Page-Wootters-type clock gives a Hermitian time-of-arrival observable obeying the Born rule. Not normalised over the whole time axis, which the authors treat as a feature [maccone2020]. Cavendish et al. [cavendish2024] (preprint) argue its predictions are paradoxical as an arrival-time solution.
- Beau et al. [beau2024]: relation between a time distribution and a state distribution, with application to backflow (abstract read only).
- Discrete systems: Martellini [martellini2026] compares a quantum-flow density, a quantum-clock density and a stroboscopic "quantum waiting time" for a spin-1/2 and an XX chain, concluding they answer different questions (abstract-level reading). Closest published treatment of three definitions side by side on a discrete system, but not a coined walk and not Dirac.

---

## 2. First detection under repeated measurement (lattice)

### 2.1 Set-up and the renewal equation

Stroboscopic protocol: unitary one-step map U, projector P_D onto the detector, measurement after every step, run stops at the first click. The first-detection amplitude and the generating function follow from a renewal argument.

For a one-component detector state |D>, with phi_n the first-detection amplitude at step n and U^k(D,D) = <D|U^k|D> the return amplitude of the free evolution, **(derived here, and equal in structure to the quantum renewal equation of [friedman2016, friedman2017])**:

    phi_n = <D|U^n|psi0> - sum_{m=1}^{n-1} U^{n-m}(D,D) phi_m,        F(n) = |phi_n|^2.

For a coined walk the detector site carries a 2-dimensional coin space, so the detection projector has rank 2 and the amplitudes and return amplitudes are 2-vector and 2x2-matrix valued. That generalisation is what operator-valued Schur functions handle [bourgain2014] **(my reading of the abstract)**.

### 2.2 Known results

- **Grunbaum, Velazquez, Werner, Werner** [grunbaum2013]: after each unitary step a projective measurement checks for return to the initial state. The system is recurrent iff the spectral measure of U with respect to the initial vector has no absolutely continuous part. In the recurrent case the expected first return time is an integer or infinite (abstract). Extension to absorbing subspaces of any finite dimension via operator-valued Schur functions [bourgain2014].
- **Pólya number of quantum walks** [stefanak2008] and coined-walk recurrence [kiss2009]: recurrence probability of coined walks under monitoring of the origin. The result that for quantum walks the recurrence probability can differ from the classical dimension-only answer is in [stefanak2008] (abstract read: a sufficient condition for recurrence is derived).
- **Friedman, Kessler, Barkai** [friedman2016, friedman2017]: tight-binding (continuous-time Hamiltonian) walk with stroboscopic detection at sampling time tau. Infinite line: the first-detection probability decays like n^(-3) with superimposed oscillations (classical Brownian: t^(-3/2)); special behaviour when tau times the tunnelling rate is a multiple of pi/2; **the amplitude of the power law is suppressed as tau goes to 0 because of the Zeno effect** [friedman2017].
- **Thiel, Barkai, Kessler** [thiel2018]: infinite line with nearest-neighbour hops. Universal features, small-tau limit, power-law decay with attempt number plus quantum oscillations. When the sampling time equals the inverse of the energy band width, non-analytic behaviour and a transition in the statistics occur; the total detection probability is maximal near it; for a far-away start the total detection probability saturates at a distance-independent value (abstract).
- **Dhar, Dasgupta, Dhar (and Sen)** [dhar2015a, dhar2015b]: lattice particle in a 1D box, repeated projective measurements at one site, first-detection time as the TOA; power-law tails in the TOA distribution and in the survival probability; a perturbative scheme agrees well with exact numerics.
- **Lahiri and Dhar** [lahiri2019]: return-to-origin problem on a 1D lattice with quasi-Zeno dynamics (abstract-level).
- **Coined walks, first detection.** Shukla, Chatterjee and Chandrashekar [shukla2025] study first detection in monitored discrete-time quantum walks, with restarts. A search found no paper that compares the first-detection distribution of a coined walk with the Kijowski distribution or the flux in the continuum limit. Treat that as the result of a limited search.

### 2.3 Light cone

For a walk with one site per tick, F(n) = 0 for n < distance to D (strict causality). Kijowski and flux distributions for the Schroedinger equation have no such support limit; Leavens-type paradoxes concern the same kind of non-causal tails [leavens1998, as cited in roncallo2023]. A lattice walk with a light cone therefore differs structurally from every Schroedinger-based distribution, and in the continuum limit one must compare with the Dirac versions of Section 1.3, not with the Schroedinger Pi_K.

### 2.4 Zeno limit and normalised absorption (key result)

**Echanobe, del Campo, Muga** [echanobe2008] (Phys. Rev. A 77, 032112), result stated exactly:

- Setting: the particle is projected onto x<0 every tau (Allcock's chopping model) and the removed norm N(t) at x>0 is recorded.
- In the limit tau to 0 the wave function is reflected (Zeno effect); the total detected norm goes to zero.
- Normalising "the small bits of arriving (removed) norm", Pi_Zeno(t) = lim_{tau to 0} ( -dN/dt ) / ( 1 - N(infinity) ) (their eq. 3), an ideal time distribution emerges. It equals the distribution obtained from a complex potential -i V0 theta(x) in the limit V0 to infinity [echanobe2008, citing the earlier derivation as ref. 34 in their paper], namely eq. 9 above.
- That distribution is "fundamentally different from the current density or from Kijowski's TOA distribution" and "corresponds to a classical time-distribution of local kinetic energy density rather than a classical TOA distribution" [echanobe2008, Discussion].
- Relation between pulsed and continuous detection at finite parameters: the average detection time is delayed relative to the ideal limit by tau/2 for pulses and by hbar/(2 V0) for the complex potential, so the two agree when tau is about hbar/V0 [echanobe2008, eq. 12]. Compatibility conditions: V0 tau of order hbar and V0 much greater than <H0> [echanobe2008, eqs. 5, 11].
- Numerical check: for Gaussian packets of Na and Cs atoms the normalised chopping distribution at small tau becomes indistinguishable from the Zeno distribution, and differs from J and Pi_K [echanobe2008, figs. 2-3].
- The same group gives a generalised pulsed/continuous relation [muga2008pulsed] (abstract-level only).

Consequence for the question "Zeno limit versus flux": the stroboscopic Zeno limit, properly normalised, does not give the flux and does not give Kijowski for the Schroedinger equation. A statement that the Zeno limit reproduces the flux is not supported by this paper. (Absorption by a complex potential in the opposite, weak-coupling regime relates to the flux; Allcock's deconvolution gives J(t) = (hbar/2m) <psi| k delta(x) + delta(x) k |psi>, eq. 1 in [echanobe2008]; see also [muga1999], abstract-level reading of the title only.)

### 2.5 Stroboscopic detection versus complex potentials

- Echanobe et al. show agreement between pulsed and complex-potential models when tau and hbar/V0 are linked by a constant [echanobe2008].
- Dubey, Bernardin and Dhar [dubey2021]: for a particular choice of system-detector coupling the Zeno effect is avoided and the repeated-measurement dynamics is described by a non-Hermitian effective Hamiltonian; on a 1D lattice they give closed-form survival probability and first-arrival distribution, and the continuum limit is the free Schroedinger equation with complex Robin boundary conditions at the detector (abstract).
- Kiukas, Ruschhaupt, Schmidt and Werner [kiukas2012]: exact energy-time uncertainty relation for arrival by absorption with an absorbing term in H (abstract-level).
- Tumulka, absorbing boundary conditions as the limit of imaginary potentials, Commun. Theor. Phys. 75, 015103 (2022): found in Crossref only; not included in the bib.

---

## 3. Experiments and proposals

- **Fluorescence time of flight.** Muga et al. [muga2000fluor] simulate first-photon detection times for ultracold Cs atoms and report excellent agreement with the ideal Kijowski distribution (arXiv listing, abstract level). Theory only, no data.
- **Cold atoms falling under gravity.** Ali, Home, Majumdar, Pan [ali2007]: the quantum probability-current time-of-flight distribution differs from the classical one and the difference could be tested; the distributions agree for large mass and high temperature.
- **Spin-dependent Bohmian arrival times** [das2019]: proposed experiment, said to be feasible with present technology. Doubts about measurability [goldstein2024a].
- **Interference regimes.** Roncallo, Sacha and Maccone [roncallo2023]: for superpositions of two Gaussian packets (same side, overtaking, counter-propagating), the Kijowski, flux, semiclassical and clock proposals give inequivalent and experimentally discriminable predictions. Proposed realisation with Bragg diffraction of a BEC in an accelerator ring. In their analysis the flux can go negative (backflow) while Kijowski and the clock stay positive [roncallo2023].
- **Stochastic versus Bohmian** [naidon2024]: distributions generally differ; proposed as distinguishing trajectory interpretations in time-of-flight experiments.
- **BEC proposal 2026** [naidon2026prl] (arXiv 2606.20278; PRA companion [naidon2026pra], not read). Measures arrival flux versus detector position, not versus time. Four predictions compared: quantum clock (density-like), probability flux, stochastic backward flux, Kijowski. Numbers given: detector height 2 cm, 45 cm below the source, about 25 percent efficiency; about 10^4 atoms per shot; noise below 1 count/cm^2/s. Density-like flux decreases monotonically while the others peak, so that case is easy to exclude. **Kijowski oscillations are not resolved with 10^4 atoms per shot; averaging a few hundred repetitions per position reveals them.** The probability and backward fluxes may not be distinguishable with this set-up.
- **Measured data.** I found no published measurement of an arrival-time distribution that separates Kijowski from the flux. No experimental first-detection data for a coined quantum walk were located either (not searched exhaustively for photonic or trapped-ion platforms).
- **Resolution needed.** No source states a single time-resolution figure. The discriminating features are interference oscillations in the two-packet regimes [roncallo2023] and the packet-width to detector-distance ratio; for single Gaussians Kijowski, flux and semiclassical are nearly identical [cavendish2024].

---

## 4. What this means for the P02 calculation

### 4.1 What is already known

1. Stroboscopic first detection is a solved formal object for general unitary U: renewal equation and recurrence classification [friedman2017, grunbaum2013, bourgain2014]. Whatever F(n) we compute for the coined walk must satisfy these identities, which gives a free correctness test (for example the known theory of when detection is certain versus when dark states leave a surviving fraction).
2. For the tight-binding Hamiltonian walk the large-n tail is n^(-3) with oscillations, the amplitude falls as tau goes to 0, and tau times the bandwidth near the critical value matters [friedman2017, thiel2018]. A coined-walk analogue of these tail laws is not published as far as found. It is a checkable statement for our walk (the coin angle theta plays the role of the band width control).
3. The Zeno limit of a stroboscopic detector is not the flux and not Kijowski for the Schroedinger equation; after normalisation it is a local kinetic-energy density at the detector [echanobe2008]. On the lattice the sampling period cannot be smaller than one tick. In the continuum limit of the walk (lattice spacing and tick going to zero together) the every-tick measurement does become a tau to 0 limit in physical units. So the continuum limit of case (i) lands in the Zeno regime and its normalised distribution should be compared with a Dirac analogue of Echanobe's Pi_Zeno, not with J or Pi_K.
4. Partial absorption of strength gamma per tick corresponds to a complex-potential detector; the case gamma to 1 is the Zeno limit [echanobe2008, dubey2021]. Dubey et al. show that a coupling scaled suitably with the sampling avoids the Zeno suppression and gives a non-Hermitian effective Hamiltonian with Robin boundary conditions in the continuum limit [dubey2021]. For us this suggests scaling gamma with the tick in the continuum limit.
5. For the 1+1 Dirac equation: checkerboard first-arrival distributions are not consistently defined [alonso2002]; Dirac backflow exists [melloy1998, ashfaque2019]; a Dirac absorbing boundary condition has explicit first-arrival formulas [tahvildar2021]. No Kijowski-type Dirac distribution was found.

### 4.2 Exact objects to test the continuum limit against

- Flux: J(0,t) from psi(x,t) of the free Schroedinger or Dirac equation. For the Dirac case the conserved current is j = psi^dagger alpha psi (textbook, **derived here**); in the continuum limit of the walk its lattice version is the probability transfer across the link, which is exactly computable.
- Kijowski: the momentum-space integral of Section 1.2, for the non-relativistic limit of our wave packet.
- Echanobe Pi_Zeno: proportional to |d_x psi(0,t)|^2 [echanobe2008].
- Quantum clock: |psi(0,t)|^2 with regularisation [maccone2020]; useful as a fourth comparison but unnormalised.
- Tail laws and critical sampling: n^(-3) type decays from the renewal equation [friedman2017, thiel2018].
- Exactness test inside the walk itself: since U is unitary, the first-detection probabilities plus the survival probability sum to 1 at every n, and the sum of F(n) is 1 exactly when the walk is recurrent in the sense of [grunbaum2013].

### 4.3 Which quantity discriminates the three detector definitions

- **Support and early-time behaviour.** F(n) = 0 before the light-cone arrival; the Schroedinger distributions are not zero there [leavens1998 as cited]. In the non-relativistic regime (small theta, slow packet) the difference is invisible, so this is a test only for fast packets.
- **Total detection probability versus sampling.** Under stroboscopic detection the total probability that a click ever occurs is below one in general and depends on tau and the coin angle [thiel2018, friedman2017]; the flux distribution is normalised by hand (Pi_F divides by N_F). Comparing the total click probability of the lattice with the normalisation N_F is a clean discriminator.
- **Shape after normalisation.** Compare the normalised F(n) as gamma goes to 1 with Pi_Zeno, with J and with Pi_K; the Echanobe work predicts it follows the local-energy-density form, which differs from J and Pi_K when the state has structure (two packets) [echanobe2008, fig. 3]. For a single Gaussian all candidates are similar [cavendish2024], so the test must use a two-component or sharply structured initial state, as in [roncallo2023] regimes.
- **Backflow.** A state with backflow makes J negative. A first-detection probability can never be negative, so the lattice F(n) must differ from J exactly where J<0. This is a sharp, binary check, available for the Dirac case only if the lattice backflow state is constructed [melloy1998].

### 4.4 What would count as new, and honest limits

Likely not new:
- The renewal equation, recurrence theory, Zeno suppression and n^(-3) tails for tight-binding walks [friedman2017, thiel2018, grunbaum2013].
- That Zeno-limit detection differs from the flux and Kijowski [echanobe2008].
- That Dirac first-arrival cannot be consistently defined by checkerboard paths [alonso2002]; our lattice walk, being the same checkerboard structure, can at best confirm a variant of that statement.

Possibly new (not found in this search, to be stated as "not found", not as "does not exist"):
- First-detection distribution of the coined walk with a coin-space detector compared quantitatively with the flux, Kijowski and Echanobe distributions in the continuum limit.
- A Dirac analogue of the Echanobe normalised Zeno distribution obtained as the continuum limit of the stroboscopic coined walk.
- Behaviour of F(n) for gamma scaled with the tick (the Dubey-type scaling) towards the Dirac equation with complex boundary conditions.
- The fact that the walk has a strict light cone, which no Schroedinger-based distribution has.

A verdict "the lattice reproduces Kijowski" would need a Dirac Kijowski distribution that I did not find. The comparison can only be made against the Schroedinger Kijowski in the non-relativistic limit.

---

## Unverified (not in the bibliography as verified items)

- **Pauli**, W., "Die allgemeinen Prinzipien der Wellenmechanik", Handbuch der Physik 24/1 (1933) p. 83, and the 1958 reprint (Handbuch der Physik 5/1, footnote on p. 60). Citation details from memory; the objection itself is described in [roncallo2023].
- **Wigner's directed arrival-time distribution** for Dirac electrons: original source not located; only [leavens2000wigner] and [alonso2002] found.
- **Tumulka**, Commun. Theor. Phys. 75, 015103 (2022), absorbing boundary condition as limiting case of imaginary potentials: Crossref hit only, content not read.
- **Time in Quantum Mechanics, Volume 2** (Muga, Ruschhaupt, del Campo eds, Lecture Notes in Physics): from memory only; not located in Crossref. The 2008 record [timeqm2008] is probably the second edition of volume 1, not volume 2.
- **Leavens position-space form of the Kijowski distribution**: exact coefficients not read.
- **Content of [leon1997], [muga1999], [kiukas2012], [lahiri2019], [muga2008pulsed], [beau2024], [naidon2026pra], [shukla2025], [kiss2009]**: only titles/abstracts or Crossref records read.
- A claim that the Polya number of Hadamard-type coined walks is independent of coin and initial state was surfaced by a search summary; the source was not confirmed and is not used.
- Gaussian closed forms for Pi_K and J: not found in the sources read.

## Addendum 2026-12-03 (referee report)

Absorbing-walk precedents for the plane-wave result 2v/(1+v) (an elementary formula, likely implicit there, not a new finding): Bach, Coppersmith, Goldschen, Joynt, Watrous, J. Comput. Syst. Sci. 69, 562 (2004), doi 10.1016/j.jcss.2004.03.005; Konno, Namiki, Soshi, Sudbury, J. Phys. A 36, 241 (2003), doi 10.1088/0305-4470/36/1/316; Kuklinski and Kon, arXiv:1905.04239 ("Absorption probabilities of quantum walks"; the reviewer called it Ambainis et al., but Ambainis et al. 2001 is the work it extends); Muga, Palao, Navarro, Egusquiza, Phys. Rep. 395, 357 (2004), doi 10.1016/j.physrep.2004.03.002; Riberi, arXiv:2605.08056 (2026), a continuous-time walk with Zeno-like reflection; Dhar et al. (dhar2015a, dhar2015b). DOIs checked against Crossref; arXiv ids checked against the arXiv listing.
