# P01 literature note: tunnelling times, Larmor clocks and a "carried time" in a quantum walk

Scope: the lattice model is the one-dimensional discrete-time quantum walk `U = S C(theta_x)`, `C(theta) = exp(-i theta X)`, read as a Dirac particle whose rest phase per tick is `theta`. This note collects what the literature says about the clocks we want to compare with the "carried time" `d arg t / d theta_inside`.

Status labels used below:

- `[key]` = the statement is taken from that source and the source was opened (arXiv PDF, Winful review PDF) or its bibliographic data were checked in Crossref.
- **[derived here]** = my own derivation or numerical check; not in any cited source; the registry should treat it as an assumption until a test covers it.
- Formulas are in the conventions stated, with hbar = 1 unless noted. Where a sign or normalisation could not be confirmed from the primary paper (Buettiker 1983 itself was not readable), it is flagged.

Verification procedure: bibliographic data (authors, journal, volume, pages, year, DOI) were checked against Crossref. For arXiv items the PDF was downloaded and title/authors read. Publisher pages for Nature were behind a login redirect and could not be read; for those, the abstract-level statements come from the arXiv version or from other papers that cite them.

---

## 1. Definitions and formulas

### 1.1 Setting (Schroedinger barrier of length L, energy E, wave number k)

Incident `e^{ikx}`, transmitted amplitude `t = |t| e^{i phi_t}` (so `psi = t e^{ikx}` right of the barrier), reflected amplitude `r`. Transmission/reflection probabilities `T = |t|^2`, `R = |r|^2`. Following Winful, define the "extrapolated" transmission phase `phi_0 = phi_t + kL` (the phase of the transmitted wave relative to free propagation across the length L) [P01:winful2006].

### 1.2 Wigner / phase time / group delay

- MacColl (1932) showed by stationary phase that the transmitted packet peak is delayed by the energy derivative of the transmitted phase [P01:maccoll1932]; Wigner (1955) gave the general scattering version and a lower bound for the energy derivative of the phase shift [P01:wigner1955]; Hartman (1962) applied it to a barrier [P01:hartman1962].
- Formula (Winful's Eq. 8, 9 form, [P01:winful2006]):

  `tau_g^T = hbar d(phi_t + kL)/dE`,  `tau_g^R = hbar d phi_r/dE`.

  These are asymptotic, extrapolated delays of the packet peaks, not a time spent inside. Winful stresses that the group delay does not claim to be a traversal time: the incident and transmitted packets are not the same object [P01:winful2006].
- Bidirectional (probability-weighted) group delay `tau_g~ = |t|^2 tau_g^T + |r|^2 tau_g^R` (Winful Eq. 10 [P01:winful2006]). For a symmetric barrier `tau_g^T = tau_g^R` [P01:winful2006, citing P01:falck1988].
- Derivative of: **arg t with respect to energy** (global, all space shifts together).

### 1.3 Dwell time

- Smith (1960) defined a lifetime/sojourn quantity: excess particle number in the scattering region divided by the incident flux [P01:smith1960] (as summarised in [P01:winful2006]). Buettiker (1983) wrote it for a barrier [P01:buttiker1983] (as summarised in [P01:winful2006], Eq. 11):

  `tau_D = (1/j_in) integral_0^L |psi(x)|^2 dx`,  `j_in` = incident flux (`= hbar k/m` for a unit plane wave).

- It does not distinguish transmitted from reflected particles; it is an average over all incoming particles [P01:winful2006]. Leavens and Aers showed it equals the time integral of the packet probability in the region for a normalised packet [P01:leavens1989] (as summarised in [P01:winful2006], Eq. 12).
- Derivative of: nothing; it is an integral of the density (the stationary density `|psi|^2`).

### 1.4 Buettiker-Landauer traversal time

- Barrier modulated at frequency `Omega`; the particle can no longer follow adiabatically above a critical frequency `Omega_c`; `tau_BL = 1/Omega_c`-type time [P01:buttiker1982] (PRL 49, 1739), longer treatment [P01:buttiker1985]. For thick barriers it approaches the semiclassical time `tau_S = m L / (hbar kappa)` = L divided by the imaginary velocity, with `kappa = sqrt(2m(V0-E))/hbar` [P01:winful2006; P01:ramos2020 (arXiv version)]. Unlike the group delay it grows linearly with L [P01:ramos2020].
- Derivative of: not a derivative of arg t; it comes from the response to an oscillating barrier height. (Landauer and Martin review: [P01:landauer1994].)

### 1.5 Larmor clock: Baz', Rybachenko, Buettiker

- Baz' (1967) proposed timing a collision by Larmor precession of a spin; Rybachenko (1967) applied it to a barrier. Both are Russian-language journal articles (Sov. J. Nucl. Phys. 4, 182 and 5, 635), known to me only via the reference list of [P01:winful2006]; they are **not** independently verified (see Unverified).
- Setup [P01:ramos2020 (arXiv version), P01:privitera2004]: spin-1/2 particles polarised along x, a weak field B along z confined to the barrier region, Larmor frequency `omega_L`. After transmission the spin has precessed in the x-y plane by `theta_y` and tilted toward z by `theta_z`. Times: `tau_y = theta_y/omega_L`, `tau_z = theta_z/omega_L`, and the "Buettiker time" `tau_x = sqrt(tau_y^2 + tau_z^2)`. Buettiker [P01:buttiker1983] noted that even for weak fields the back-action (preferential transmission of spins aligned with the field) cannot be neglected, which is why there are two angles [P01:ramos2020].
- Equivalent derivative form (this is the form that matters for us). For a spin-dependent potential shift `V -> V -+ hbar omega_L/2` inside the barrier, `omega_L -> 0`:

  `tau_y^T = - hbar d phi_t / dV`,  `tau_z^T = - hbar d ln|t| / dV`  (sign convention for tau_z to be checked in Buettiker 1983),

  where `V` is a uniform shift of the potential **inside the barrier region only**, at fixed energy. In the complex form (Sokolovski-Baskin; Hauge-Stovneng; reviewed in [P01:privitera2004], Eq. 7.3-7.5):

  `tau^T = i hbar d ln t / dV = i hbar integral dx  delta ln t / delta V(x)`,  `Re tau^T = tau_y^T`,  `Im tau^T = tau_z^T` (up to the sign convention just mentioned),  `|tau^T| = tau_x^T`.

  I could read these relations only in the review [P01:privitera2004] (garbled sign glyphs in the PDF text), not in Buettiker's paper; treat signs as to be confirmed.
- Statement of the relation to the dwell time. Buettiker's requirement, quoted by Winful as "often stated without proof": `tau_D = |t|^2 tau_y^T + |r|^2 tau_y^R` (Winful Eq. 16a) [P01:winful2006]. For a rectangular barrier Falck and Hauge showed `tau_y^T = tau_y^R = tau_D` (square barrier, the case for which the equality tau_y = tau_D holds exactly for both channels, as summarised in [P01:privitera2004]; the original is [P01:falck1988]). In general `tau_y^T` and `tau_y^R` differ, only the probability-weighted sum equals `tau_D`.
- Winful's reading of the same fact. With the self-interference delay `tau_si` defined below, `tau_y^{T,R} = tau_g^{T,R} - tau_si` and for a symmetric barrier these equal `tau_D`; Winful says (Eqs. 16b, 17) that the Larmor times "happen to coincide" with the group delays minus self-interference delays [P01:winful2006]. Reason (my reading): the Larmor field is local to the barrier, so `d/dV_local` misses the part of the energy derivative that comes from the region in front of the barrier.
- Derivative of: **arg t and ln|t| with respect to a local potential (inside the barrier region)**. This is the closest existing object to our carried time, with "local potential" replaced by "local rest phase / mass".

### 1.6 Phase time = dwell time + self-interference (Winful)

For a lossless barrier, from Schroedinger stationary states [P01:winful2003prl, P01:winful2006]:

`|t|^2 tau_g^T + |r|^2 tau_g^R = tau_D + tau_si`   (Winful Eq. 13-15),

`tau_si = -2 Im(r) (d ln k / dE) = -Im(r) / (k v)`  (Winful Eq. 14; hbar absorbed in the energy derivative),

where `v` is the group velocity of the incident wave. The self-interference delay is the dwell time in front of the barrier from the overlap of incident and reflected waves; it vanishes at transmission resonances (r = 0) and when the dispersion in front is absent (photonic band-gap case) [P01:winful2006]. The same relation holds for Dirac particles (exact relation with dwell time and self-interference term) [P01:winful2004; also stated in [P01:winful2006] and in the abstract of [P01:lantigua2023]]. The Dirac proof is for an electrostatic (vector) barrier, as far as I could tell from the abstracts of the papers that cite it; I did not read it [P01:winful2004].

### 1.7 Complex times (Sokolovski-Baskin, Pollak-Miller) and weak-value times (Steinberg)

- Sokolovski and Baskin (1987) define a traversal time as a matrix element of the classical time-in-region functional over Feynman paths; it is generically complex, and earlier definitions are its real part, imaginary part or modulus [P01:sokolovski1987]. Sokolovski and Connor (1993) argue the tunnelling-time problem resembles two-slit interference and that a real non-negative time comes only from a measurement that strongly perturbs the tunnelling [P01:sokolovski1993]. (Statements as given in the paper summaries I could access; full text not read.)
- Pollak-Miller (PRL 53, 115 (1984), complex time): cited in [P01:winful2006] only; **not verified**.
- Steinberg (1995): the time in the barrier is the weak value of the projector onto the barrier region; `<A>_w = <f|A|i>/<f|i>`, complex in general; the real part is a mean pointer shift, the imaginary part a momentum back-action. He relates the real and imaginary parts to `tau_y` and `tau_z` [P01:steinberg1995 (arXiv preprint text read)]. Ramos et al. restate: `tau_y` and `tau_z` are the real and imaginary parts of the weak value of a dwell-time operator [P01:ramos2020].
- Derivative of: complex times in this family are, by the relations in 1.5, `i d ln t / d V_local`, i.e. derivatives of ln t with respect to a local potential. They are not derivatives with respect to energy.

### 1.8 Summary table: which clock is a derivative of what

| Clock | Object | Derivative of |
|---|---|---|
| phase / Wigner / group delay | arg t | energy E (global) |
| dwell time | `integral |psi|^2` | none; equals total (not partial) density integral |
| Buettiker `tau_y` | arg t | local potential V(x) in the barrier |
| Buettiker `tau_z` | ln abs t | local potential V(x) in the barrier |
| complex (Sokolovski, Steinberg weak value) | ln t | local potential V(x), as `i d ln t / dV` |
| Buettiker-Landauer | none | oscillating barrier height (frequency scan) |

### 1.9 Derivatives with respect to a local mass term

What I found: **no paper that defines a Larmor-type or complex time as a derivative of the transmission amplitude with respect to a local mass (Lorentz-scalar) term of a Dirac equation, nor a Dirac mass-barrier tunnelling time.** Evidence (negative, not a proof):

- Dirac-equation tunnelling-time papers I could open all use an electrostatic (vector) potential barrier: [P01:deleo2007], [P01:deleo2011], [P01:deleo2013], [P01:bernardini2008] (stated in their abstracts/introductions); the Winful-Ngom-Litchinitser Dirac relation is also for this case as far as I can tell [P01:winful2004, P01:lantigua2023].
- Mass-barrier Dirac papers exist but are about stationary transmission and wave-packet shapes, not tunnelling times: [P01:vianagomes2008] (2D graphene, a gapped region; abstract: transmission at normal incidence is below 1, unlike the Klein-tunnelling potential barrier), [P01:matulis2012] (1D mass barrier; wave packet compression, precursors, retardation, zitterbewegung; no time definition).
- A relativistic Larmor paper exists (the ResearchGate title "Larmor precession and barrier tunneling time of a neutral spinning particle", Dirac-Pauli description, dwell time equals Larmor time in that setting); I only saw a search-result description and could not open the paper or confirm its authors, journal or year, so I do not cite it (see Unverified).
- Lantigua and Maziero (arXiv 2303.01873 v2; Dirac representation after Ajaib) consider spin effects on the phase-time/dwell-time relation; their abstract says the Larmor/Buettiker approach (they cite [P01:buttiker1983], [P01:ramos2020]) cannot be applied to arbitrary systems. I read the first page only; no mass-derivative clock is defined there. It is listed under Unverified because I did not confirm its publication status.

---

## 2. The Hartman effect and its interpretations

- Hartman (1962) found that for an opaque rectangular barrier the phase-time delay saturates with the barrier length, implying an apparent velocity growing without bound, possibly superluminal [P01:hartman1962]; the underlying phase-time idea is MacColl's [P01:maccoll1932].
- Winful's interpretation (2003 PRL, 2003 Nature note, 2006 review): the saturation of the group delay comes from the saturation of the stored probability (energy) in the barrier. In the opaque limit `|psi|^2 ~ exp(-2 kappa x)`, and the integral over the barrier, the reflection coefficient, the dwell time and the self-interference delay all saturate with L. For the rectangular barrier he gives, as `L -> infinity`, `tau_g = tau_D + tau_si -> 2/(v kappa)` with `tau_D -> (2/(v kappa)) (E/V0)` and `tau_si -> (2/(v kappa)) ((V0-E)/V0)` [P01:winful2006]. The PDF text of the review is garbled at these symbols: the structure `tau_g = tau_D + tau_si = 2/(v kappa)` is certain, the split into `E/V0` and `(V0-E)/V0` is my reading and was not checked symbolically. The delay is the time to empty a saturated store, not a transit time; the transmitted packet peak is not the incident peak, so no velocity can be assigned [P01:winful2003prl, P01:winful2003nature, P01:winful2006].
- No superluminal signalling. The peak delay concerns a (distorted, reshaped) packet in which the early front is not affected; Dumont and Rivlin show that sending a bit with many tunnelling particles takes longer than with free photons, and that the MacColl-Hartman advantage fades when the early-time tail is modelled accurately [P01:dumont2023] (arXiv preprint). Other treatments of the interpretation: [P01:hauge1989], [P01:landauer1994].
- Dirac: whether the saturation survives is disputed in the numerical wave-packet papers. De Leo and Rotelli: superluminal transit times akin to the Hartman effect in the Dirac tunnelling zone `V0 < E < V0 + m` [P01:deleo2007]. De Leo and Leonardi: closed formula for the phase time in the opaque limit; independent of width in some momentum windows but **proportional to the width** when the upper limit of the incoming energy distribution coincides with the upper limit of the tunnelling zone [P01:deleo2011]. De Leo 2013: transit velocity in the opaque limit tends to a constant larger than c; numerical superluminal transmission also for thin barriers [P01:deleo2013]. Bernardini: accelerated tunnelling and Hartman-like saturation in an electrostatic Dirac/Klein-Gordon barrier [P01:bernardini2008]. Winful et al. give the phase-time/dwell-time relation for Dirac particles and state that the saturation extends to the relativistic regime [P01:winful2004, as summarised in P01:lantigua2023].
- **[derived here]** For a Dirac **mass** barrier at fixed energy (see section 6) I checked numerically that the transmission phase (relative to free flight) has an energy derivative that saturates with L (values 3.161, 3.459, 3.474, 3.474 for L = 2, 4, 6, 8 at E = 0.5, mass 0.3 outside, 0.9 inside, units hbar = v = 1). So a Hartman-type saturation is present for this case at a single energy.

---

## 3. Experiments

- Ramos, Spierings, Racicot, Steinberg, Nature 583, 529 (2020) [P01:ramos2020]: Larmor clock with Bose-condensed 87Rb tunnelling through a 1.3 micrometre optical barrier; spin-1/2 encoded in the hyperfine states |2,0> and |1,0>; the pseudo-magnetic field is realised by a two-photon Raman coupling driven by the barrier beam, localised in the barrier. Measured barrier height about 135 nK. They report a traversal time of `0.62(7) ms` in the arXiv preprint (the Nature abstract was not readable; a search summary gave `0.61(7) ms`, so the published figure is **unconfirmed**) and its dependence on incident energy [P01:ramos2020]. The experiment measures `tau_y` and `tau_z` separately by spin tomography. The paper also describes the attoclock claim "tunnelling takes no time at all" [P01:ramos2020].
- Spierings and Steinberg, PRL 127, 133001 (2021) [P01:spierings2021]: more precise Larmor times; atoms spend less time tunnelling through higher barriers and the time decreases for lower incident energy; for the lowest energy, at least 90 percent of transmitted atoms tunnelled, spending on average 0.59(2) ms inside (arXiv abstract), 0.11(3) ms faster than atoms at an energy near the barrier top. They say this confirms longstanding predictions. Critique: Rivlin, Pollak, Dumont argue that, because of the finite energy width of the incident atoms, these experiments do not reveal the (monochromatic) Larmor time [P01:rivlin2021] (statement from the abstract/summary I saw).
- Attoclock: Eckle et al. [P01:eckle2008natphys] (angular streaking) and Eckle et al. [P01:eckle2008science] (helium; claimed a tunnelling delay time; Science 322, 1525); Sainadh et al. [P01:sainadh2019] (atomic hydrogen; the claim, as paraphrased in [P01:ramos2020], is that tunnelling is essentially instantaneous); disagreements and theory: Torlina et al. [P01:torlina2015], Camus et al. [P01:camus2017] ("Experimental evidence for quantum tunneling time"), Zimmermann et al. [P01:zimmermann2016] (weak measurement), review [P01:landsman2015]. Ramos et al. note that in the attoclock the electron escapes from a bound state, so a starting time is not well defined, and atomic-physics effects add delays unrelated to tunnelling; "multiple theoretical approaches and no small amount of controversy" [P01:ramos2020]. I have not extracted the numerical outcomes of the individual attoclock papers.
- None of these experiments uses a mass (scalar) barrier; they are non-relativistic.

---

## 4. Relativistic tunnelling

- Klein paradox in space and time resolution (Krekora, Su, Grobe): [P01:krekora2004]; relativistic wave-packet-on-barrier analysis: [P01:petrillo2003]. These I verified only by bibliographic data (titles), not by content.
- Phase times, dwell times, Hartman-like saturation, superluminality for an electrostatic Dirac barrier in the energy zone `V0 < E < V0 + m` (evanescent, "Dirac tunnelling zone", distinct from the Klein zone `E < V0 - m` that has oscillating antiparticle solutions): [P01:deleo2007], [P01:deleo2011], [P01:deleo2013], [P01:bernardini2008]. The outcomes are mixed (see section 2).
- Dirac relation phase time = dwell + self-interference: [P01:winful2004].
- Mass barriers (graphene gap, `sigma_z` term in the Dirac-Weyl Hamiltonian): stationary transmission in 2D [P01:vianagomes2008]; 1D wave-packet dynamics on a mass step/barrier, including precursors and retardation of the penetrating and reflected packets [P01:matulis2012]. Matulis et al. write the Hamiltonian as `i d_t psi = -i sigma_x d_x psi + mu(x) sigma_z psi` in units of the barrier height, which is the same structure as our continuum limit.
- Light-cone: the Dirac equation has a strict light cone for the full evolution (front velocity = c); the phase-time "superluminal" statements concern the peak of a packet that is much narrower in energy than the front, and should not violate the cone; for a signalling-time view see [P01:dumont2023]. I did not find a paper that takes a Dirac mass barrier and checks the transmitted packet peak against the light cone in a systematic way; [P01:matulis2012] studies packet fronts but not the peak delay.

---

## 5. Quantum walks: dispersion, scattering, tunnelling

- The walk as a Dirac discretisation: Bialynicki-Birula (lattice Weyl/Dirac as unitary cellular automata) [P01:bialynicki1994]; Strauch, relativistic quantum walks [P01:strauch2006]; Kurzynski compares the 1D free Dirac equation with the DTQW; eigenvalue form `mu(k) = cos(theta) cos k + n_z sin(theta) sin k` with `e^{-+ i omega} = mu +- i sqrt(1-mu^2)` for his coin `exp(i theta n.sigma ...)` (angle convention differs from ours by a factor that I could not read cleanly; with `n_z = 0` the form matches `cos omega = cos k cos theta`); shows Klein's paradox and zitterbewegung occur in the DTQW, where a potential is introduced as a phase `e^{i phi}` (shifts the quasi-energy) [P01:kurzynski2008]. Di Molfetta, Brachet, Debbasch: walks as massless Dirac fermions in curved space-time [P01:dimolfetta2013] (bibliographic check only).
- Scattering theory of walks on graphs with semi-infinite tails: transmission amplitudes, probability of arriving after n steps expressed through transmission amplitude [P01:feldman2004]; construction of walks on directed Eulerian graphs with tails for scattering analysis [P01:feldman2007].
- Defects and tunnelling in walks: position-defect reflection/trapping/transmission/resonance [P01:li2013]; resonant tunnelling in a DTQW on Z through a double-well with transmission probability 1 under a mild condition [P01:matsue2018].
- Klein tunnelling for a quantum walk through a potential barrier: in 1D the walk is fully transmitting for any potential profile (the transmitted wave only acquires the phase `exp(-i integral V)`); the 2D Ho-Chalker walk breaks this [P01:beenakker2026] (arXiv preprint). This is for a **potential** (phase) barrier, not a coin/mass barrier.
- Time delays: I found **no paper** that defines Wigner delay, dwell time, Larmor or complex tunnelling time for a discrete-time quantum walk or cellular automaton. A general time-delay definition for continuous scattering (no walk) is in [P01:sassoli2011]. The 2014 scattering-matrix paper for periodically driven walks (arXiv 1401.2673) that a search result described as listing transport-time distributions as an open direction was **not opened** and is not cited.
- "Time spent with a given coin" or the coin angle as a clock: not found in the literature I searched. The nearest uses of the coin parameter are as Dirac mass (Bialynicki-Birula, Strauch) and as a defect (Li et al.).

---

## 6. What this means for the P01 calculation

### 6.1 Which known clock does the carried time coincide with?

Setup. One tick of the walk is `U_x = S C(theta_x)`. Because `C(theta + delta) = C(theta) exp(-i delta X)`, a local change of the coin angle by `delta_x` at sites inside the barrier is, to first order, the insertion of `-i delta_x X` at those sites: a local term proportional to `X` in the one-step generator **[derived here]**. In the chiral basis (S diagonal, `S ~ exp(-i sigma_z p)` in the continuum limit) `X` couples the two chiralities, so it is the mass term `sigma_x`, i.e. `theta` plays the role of the mass in `H = sigma_z p + theta sigma_x` **[derived here; consistent with the Dirac-limit statements in [P01:bialynicki1994, P01:strauch2006, P01:kurzynski2008]]**.

Büttiker's clock: a spin-dependent shift `+- hbar omega_L/2` of the potential `V` inside the barrier. In the walk a potential is a phase `e^{-iV}` multiplying the walk step (Kurzynski [P01:kurzynski2008], Beenakker et al. [P01:beenakker2026]), which couples to the density `psi^dagger psi`. The carried time couples to `psi^dagger X psi`. In the Dirac continuum limit this is the **scalar density** `psibar psi`, not the density.

Consequences **[derived here, not checked in the literature]**:

1. Mathematically `carried time = d arg t / d theta_inside` is the exact analogue of `tau_y = -d phi_t / dV_inside`, with the potential replaced by the mass (scalar) coupling. By the same Sokolovski-Steinberg argument its real and imaginary parts, `d arg t / d theta` and `d ln|t| / d theta`, are the two components of one complex quantity `i d ln t / d theta_inside` (a weak value of the operator `integral X` over the barrier), so there is a `tau_y`-like and a `tau_z`-like carried time. The carried time as defined in the plan (the phase part) is the `tau_y` analogue. The most likely identification therefore is: **the carried time is Buettiker's `tau_y` with the clock coupling changed from density to scalar density.**
2. In the non-relativistic limit (`k << 1`, `theta` small, E near `theta` in the walk) `psibar psi -> psi^dagger psi` and the carried time should reduce to Buettiker's `tau_y`, hence (probability-weighted) to the dwell time, and to the phase time minus the self-interference delay [P01:buttiker1983, P01:falck1988, P01:winful2006]. Outside this limit the weights differ: for a free Dirac wave `psibar psi / psi^dagger psi = m/E = 1/gamma` (so the carried time is the *proper-time* dwell, the coordinate dwell divided by gamma), and for a purely evanescent wave in the barrier I derive `psibar psi / psi^dagger psi = E/mu_b` (mass `mu_b` inside the barrier, energy E, valid for the decaying exponential alone). This is the natural statement for "rest phase per tick", but I found **no source** that says it. Needs a test.
3. A global (everywhere) energy derivative `d arg t / d omega` differs from a local derivative by the self-interference piece [P01:winful2006]; since mass is not an energy shift, even a uniform-in-space change of `theta` is not equivalent to an energy shift, so the identity `tau_g = tau_D + tau_si` of Winful has no automatic mass-analogue **[derived here]**.

### 6.2 Continuum formula to test the theta -> 0 limit

The Dirac mass barrier. **[derived here, checked numerically to about 1e-14 against direct solution of the matching problem by a matrix exponential, for three parameter sets including one with real q]**; not copied from a paper (the 2D analogue is in [P01:vianagomes2008], which I did not read to the end, and [P01:matulis2012] treats the 1D wave packets).

Hamiltonian (units hbar = c = 1): `H = -i sigma_x d_x + mu(x) sigma_z`, `mu = mu_0` outside, `mu = mu_b` for `0 < x < L`. Energy `E`, `k^2 = E^2 - mu_0^2`, `q^2 = E^2 - mu_b^2`. Spinor with momentum `p` at mass `mu`: `(1, xi)` with `xi = p/(E + mu)`. Then

`t = exp(-i k L) / [ cos(qL) - (i/2) ( xi_out/xi_in + xi_in/xi_out ) sin(qL) ]`,  `xi_out = k/(E + mu_0)`, `xi_in = q/(E + mu_b)`.

Evanescent regime `mu_0 < E < mu_b`, `q = i kappa`, `kappa = sqrt(mu_b^2 - E^2)`, `A = k (E + mu_b) / (kappa (E + mu_0))`:

`t = exp(-i k L) / [ cosh(kappa L) + (i/2)(1/A - A) sinh(kappa L) ]`.

(Check: for `A -> k/kappa` it has the same form as the non-relativistic rectangular-barrier amplitude.) The transmission phase relative to free flight is `phi_0 = arg( t e^{+ikL} )`; phase time `tau_g = d phi_0 / dE`; mass response `d phi_0 / d mu_b`. At `E = 0.5, mu_0 = 0.3, mu_b = 0.9` I found `d phi_0/dE` = 3.161, 3.459, 3.474, 3.474 and `d phi_0 / d mu_b` = -0.836, -0.890, -0.891, -0.891 for L = 2, 4, 6, 8: both saturate (Hartman-like) **[derived here, single parameter set]**. For the walk, mapping `mu -> theta`, `E -> omega`, `k -> k`, with the lattice dispersion `cos omega = cos k cos theta`; the formula holds in the continuum limit `theta, k, omega small`.

This provides a test: (i) walk transmission at small `theta` against this `t`, (ii) its `E`- and `mu_b`-derivatives against the walk's `d arg t/d omega` and `d arg t / d theta_inside` (in lattice units, one tick = one unit of time and one site = one unit of length, so `c = 1`).

### 6.3 What the literature would call genuinely new

Judging from the searches above (absence of evidence only):

- Not new: Larmor and complex times as derivatives of the transmission amplitude with respect to a local perturbation (Buettiker 1983, Falck-Hauge 1988, Sokolovski-Baskin 1987, Steinberg 1995); the relation `tau_g = tau_D + tau_si` including Dirac particles (Winful 2003-2006, Winful-Ngom-Litchinitser 2004); the Hartman effect for Dirac electrostatic barriers (De Leo et al., Bernardini); mass-barrier transmission for Dirac particles (Viana Gomes-Peres, Matulis et al.); transfer-matrix and scattering treatment of coin/phase defects in walks (Feldman-Hillery, Li et al., Matsue et al.). Also not new: that on the walk a potential barrier is perfectly transmitting in 1D [P01:beenakker2026].
- Plausibly new (I found no source): (a) a Larmor/weak-value time for the **mass (scalar) coupling** rather than the potential, i.e. a proper-time dwell with weight `psibar psi`; (b) the coin angle of a quantum walk used as a clock, or any Wigner/dwell/Larmor time defined for a discrete-time walk; (c) a tunnelling-time statement that is tested *exactly* against a strict lattice light cone (walk group velocity <= 1) so that Hartman saturation of arg t can be compared with front arrival on the lattice; (d) the finding, if it holds, that the carried time differs from the dwell time by the factor `E/mu_b`-type weights outside the non-relativistic limit.
- A careful reviewer should expect the weaker statement "the carried time is the scalar-coupling Larmor time" to be called a variant of Büttiker's clock. A claim of novelty should rest on the mass coupling, the proper-time reading and the lattice/light-cone test, not on the existence of a time response itself.

---

## Unverified

| Item | What is missing |
|---|---|
| Baz', Sov. J. Nucl. Phys. 4, 182 (1967), "Lifetime of intermediate states" | Only seen in the reference list of [P01:winful2006]; no DOI/page checked |
| Rybachenko, Sov. J. Nucl. Phys. 5, 635 (1967), "Time of penetration of a particle through a potential barrier" | same |
| Pollak, Miller, PRL 53, 115 (1984), "New physical interpretation for time in scattering theory" | only in Winful's reference list |
| Steinberg, Kwiat, Chiao, PRL 71, 708 (1993) (single-photon tunnelling time) | Crossref check hit a rate limit; not verified |
| Chandrashekar, Banerjee, Srikanth, PRA 81, 062340 (2010) (quantum walks and relativistic QM) | Crossref check hit a rate limit; not verified |
| Lantigua and Maziero, arXiv 2303.01873 (Dirac, spin and tunnelling times) | read the first pages of the arXiv text; published status not checked; the sentence on Winful 2004 is quoted through it |
| "Larmor precession and barrier tunneling time of a neutral spinning particle" (ResearchGate) | authors, journal, year not confirmed |
| "Scattering theory of topological phases in discrete-time quantum walks", arXiv 1401.2673 | only a search-result description; not opened |
| Ramos et al. published traversal time (0.61 vs 0.62 ms) | Nature page needs login; arXiv value is 0.62(7) ms |
| Individual numerical results of the attoclock papers | not extracted |
| Büttiker 1983 original formulas for tau_y, tau_z (signs) | paper not readable; signs taken from the review [P01:privitera2004] (garbled glyphs) |
| Ajaib 2015 / 2016 and Found. Phys. 45, 1586 (2015) mentioned by Lantigua-Maziero | not checked |

## Added after the wave-6 review

- Chiao and Steinberg, Progress in Optics 37, 345-405 (1997), doi 10.1016/S0079-6638(08)70341-X [P01:chiao1997]: reshaping (front filtering) view; title and pages checked in Crossref. Reshaping is attributed to Landauer and Martin [P01:landauer1994] and Chiao and Steinberg; Winful's resolution is the separate stored-energy lifetime [P01:winful2006].
- Ni and Zheng, Entropy 25, 1231 (2023), doi 10.3390/e25081231 [P01:ni2023]: first detection and tunnelling time of a continuous-time quantum walk; DOI checked on the publisher's page. Nearest prior work; no discrete-time Wigner or Larmor study found.
- Leavens and Aers [P01:leavens1989] and Sokolovski and Baskin [P01:sokolovski1987]: Larmor-type clock for an arbitrary perturbation; the carried time is a special case. Novelty of the lattice form tan(omega)/tan(theta_b) stays unknown.
- Not checked: whether Viana Gomes and Peres or Matulis et al. state the E/m weight of the Dirac mass barrier.

## Added on 2026-12-03 (work package WP6 of issue #24, issue #11): do the Dirac mass-barrier papers state the weight E/m?

Question: do Viana Gomes and Peres (2008) or Matulis, Ramezani Masir and Peeters (2012) define a time on a Dirac mass barrier, or state that the evanescent clock of D1-104 carries the weight `E/m` above the Larmor rate in the Dirac limit?

Reading. Both papers were fetched as the arXiv HTML text (0805.2062 and 1208.1407; about 39 000 and 41 000 characters; formulas are not in the text that was searched). Every sentence that mentions a dwell time, a Larmor time, a clock, a phase time, a group delay, a tunnelling or traversal time, a time delay, `E/m`, a time spent, retardation, the Hartman effect or a proper time was read.

- **Viana Gomes and Peres (2008), arXiv 0805.2062:** no such sentence. The paper is about stationary transmission through a gapped region and gives no time.
- **Matulis et al. (2012), arXiv 1208.1407:** seven sentences, all about the retardation of a transmitted or reflected packet against free motion. One says that the retardation "apparently illustrates the problem of the time interval that the wave packet spends in the barrier that was intensively discussed 15-20 years ago", and another that the front moves with the group velocity, which is the reason for the retardation. It gives no definition of a time and no weight.

Phrase searches of the abstract field in INSPIRE (2026-12-03): Dirac, mass barrier and time, no hit; Larmor, Dirac equation and tunnel, no hit; tunnelling time, Dirac and gap, two hits that are not about a clock on a mass barrier (a graphene magnetic barrier, arXiv 2103.16600, and pair production in an oscillating field, arXiv 2305.06100; titles read); traversal time, graphene and gap, no hit.

Result. Neither paper defines a time or states the weight. The rule fixed in issue #24 covers three outcomes (stated with a definition of a time, `known`; derivable but not stated, `reformulation`; texts not readable in full, `unknown`) and not this one, in which both papers were read and say nothing about a time. A statement that the evanescent solution is derivable from what the papers give is true of any Dirac scattering problem and is not evidence of a precedent. The novelty of D1-104 therefore stays `unknown`, and a small model does not move it (rule 5 of #24). Limits: two papers and four phrase searches; the formulas of the papers were not searched; papers that treat the Dirac equation with a time on a gapped barrier under other words may exist.
