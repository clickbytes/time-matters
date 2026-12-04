# Time, matter and the choice of description
**Version:** 0.10.66 · Paper of the HRCM research programme. Every statement carries the id of its claim in the [registry](../claims/README.md); proofs are in [`proofs/`](../proofs/README.md) and every claim names the tests that check it.

## Abstract

We ask whether time can be a property of matter instead of spacetime. In general relativity the answer is precise. A change of units, in which the metric is multiplied by $\Omega^2$ and every mass and clock frequency by $1/\Omega$, changes no count of clock cycles, so the rate of clocks, and with it the whole gravitational red shift, can be assigned to matter. The light cones cannot: light bending, the Sagnac effect and the curvature of empty space are the same in every such description. The assignment is a convention unless different kinds of matter scale differently, and clock comparisons bound such a difference at about $3\cdot10^{-7}$. The convention stays exact for one quantum particle; for quantum fields it is open.

To see whether a model of matter gives kinds of matter different scales, we use a one-dimensional quantum walk as a test bed. A field that scales the gap of every carrier gives a universal red shift and a free fall that depends on the carrier by $\theta^2/3$ ($\theta$ the rest phase). If each atom falls as one carrier, free-fall data bound the step far below the bounds from clock comparisons. For bound pairs the first-order deviation of the fall, and a non-universal red shift, appear. A field that scales the whole step restores the red shift and leaves a smaller first-order deviation in the inertia of the binding. Bound matter thus forces a field that acts on motion, the geometric reading. This is the known lesson of Schiff, Nordtvedt and Haugan, shown in a lattice instance.

Nothing here predicts an effect beyond standard physics at present precision. What the paper offers is an arrangement of known results and lattice computations in one model, with their limits stated.

## 1. Introduction

### 1.1 The question

A clock is a physical process, and a duration is a comparison of processes. It is tempting to conclude that time belongs to matter and that the geometry of spacetime summarises relations between material clocks. The programme began with this idea. It is hard to assess because it is not clear what would count for or against it.

We use one rule. A quantity that changes under an admissible change of description is not a property of the world; claims about the world are to be stated through what stays the same. The rule is empty until admissible changes are named. The programme studies several: a change of units (D3), a change of reference clock in a network (D5) and a relabelling of time along a history (D1). This paper uses the first as its main tool and the lattice model of D1 as its test bed. The statement and central question of the programme are in HYPOTHESIS.md; they are about whether time, space and matter can be recovered from rules of admissible processes, and they are not tested here. What is tested is the narrower founding idea, that the rate of time belongs to matter.

### 1.2 Method

Every result is a claim in the registry (`registry/*.toml`) with a status, a novelty entry and the tests that check it. Assumed and derived claims are kept apart. A claim is `derived` only when a written proof exists in `proofs/`. Negative results are kept; a refuted claim is never deleted or renumbered. Studies of the later iterations (0.10.45 onwards) name their core question before they start, and numerical studies commit a frozen protocol before any number is computed. Where a result missed a threshold of its frozen protocol, this paper says so.

At 0.10.51 the registry holds 224 claims (D1: 102, ARC: 95, D3: 15, D5: 12). By status there are 69 derived, 45 computed, 43 open, 24 reproduced, 18 answered, 11 assumed, 10 reported, 2 checked, one withdrawn (ARC-014) and one refuted (D3-003). By novelty, 68 are known, 44 reformulations, 11 new and 101 unknown. `unknown` includes the open questions and means only that a screen did not find the statement as posed; it is not a claim of novelty.

### 1.3 Results used in this paper

| Claim | Content | Status | Novelty |
|---|---|---|---|
| D3-001 | change of units preserves cycle counts, light cones, free fall | derived | known |
| D3-002 | in a static field the whole red shift and the fall at rest can be carried by matter | derived | known |
| D3-003 | all of gravity of an isolated mass as a scale of matter | refuted | known |
| D3-004, D3-005 | light bending and Sagnac effect stay in the geometry | derived | known |
| D3-006 | homogeneous, isotropic, spatially flat FLRW universe: expansion as growth of matter scales | derived | known |
| D3-008 | observable content only through a difference of exponents between kinds of matter | derived | known |
| D3-009 | clock comparisons bound that difference (about $3\cdot10^{-7}$) | reported | known |
| D3-015 | the convention is exact for one quantum particle | derived | known |
| D1-099 | carried time as a fifth coordinate adds no observable | derived | reformulation |
| D1-065 | rate of a carried process and inertia of the carrier: one identity | derived | reformulation |
| D1-068, D1-069 | common time of processes of one carrier; its failure between carriers | derived | reformulation |
| D1-071 | one lattice step for all matter | assumed | known |
| D1-074 to D1-076, D1-079 | common limiting speed is not a common time | derived, checked | reformulation, unknown |
| D1-080 | clock bounds on the step for two walks | computed | reformulation |
| D1-096 | the field scales the gap of every carrier | assumed | known |
| D1-097, D1-098 | universal red shift, carrier-dependent fall, bounds on the step | derived, computed | reformulation |
| D1-100 to D1-102 | bound pairs: first-order deviation; field on the whole step | computed | reformulation |
| D1-127 | exact exclusion of the frozen mass-linear two-step family | derived, reformulation |
| D5-014 | readable basis records, leakage bounds and coherence controls | computed, reformulation |
| D5-013 | bounded clock agreement, rate rank and physical transport | computed, reformulation |
| D1-126 | finite-range pair: frozen acceptance remains unresolved | computed | reformulation |
| D3-013 | identifiability of a duration from records | derived | reformulation |
| D5-004, D5-009 | readings of a clock network; the dynamics selects one | derived | reformulation, new |

## 2. Change of units

### 2.1 What a change of units preserves

Let $g$ be a Lorentzian metric and $\Omega>0$ a function on spacetime. The rescaled description has the metric $\Omega^2 g$ and every rest mass and every proper frequency of a clock divided by $\Omega$. This is Dicke's change of units [1]. It presupposes that all matter is rescaled by the same factor.

**Result 1** [D3-001, derived, known]. The rescaled description has the same number of clock cycles along every worldline, the same light cones and null geodesics, and the same worldlines of free fall; every observable built from coincidences and cycle counts has the same value in both descriptions. The reason is $d\tilde\tau=\Omega\,d\tau$, $\tilde\nu=\nu/\Omega$, and $\tilde m\,d\tilde\tau=m\,d\tau$.

**Result 2** [D3-002, derived, known]. In a static field with lapse $N$, take $\Omega=1/N$. Then coordinate time runs uniformly for every clock at rest, the whole gravitational red shift is carried by the scale of matter (masses and frequencies multiplied by $N$), and a body released from rest accelerates along the gradient of its mass, $a^a=-c^2N^2h^{ab}\partial_b\ln N$, which is the geodesic acceleration of the original metric. The only geometry left is the spatial optical metric $h/N^2$, whose geodesics are the light rays. This is the weak form of the founding idea: the rate of clocks, and the weight of bodies at rest, can be carried by matter. It is an equivalence of descriptions and predicts nothing new [D3-002].

**Result 3** [D3-006, derived, known]. The metric of a homogeneous and isotropic universe has vanishing Weyl tensor for every scale factor and every spatial curvature. For zero curvature, $\Omega=1/a$ gives Minkowski space with every mass and frequency multiplied by $a$, and the cosmological red shift is produced entirely by the growth of the scale of matter. The registry records this as a known reinterpretation (Wetterich [2]); it stops at inhomogeneities, which have a Weyl tensor.

### 2.2 What it cannot remove

**Result 4** [D3-003, refuted; D3-004, D3-005, derived, known]. The statement that the gravitational field of an isolated mass has a description with flat geometry, all effects being carried by a scale of matter, is refuted twice. The Weyl tensor is unchanged by any rescaling and does not vanish for the Schwarzschild exterior [D3-003]. In a static weak field with $N^2=1-2U$ and spatial metric $(1+2\gamma U)\delta$, light is deflected by $(1+\gamma)\,2GM/(c^2b)$; a variable lapse on flat space has $\gamma=0$ (half the deflection, 0.876 instead of 1.751 arcsec at the solar limb [ARC-011]), a flat geometry with a scale of matter has $\gamma=-1$ (no deflection), general relativity has $\gamma=1$ [D3-004]. The Cassini bound on $\gamma-1$ (quoted, not recomputed) excludes both single-scalar descriptions [D3-004, ARC-011]. A variable lapse on flat space is also not a vacuum solution [ARC-012]. The Sagnac delay depends on the one-form $g_{0i}/g_{00}$, which no rescaling changes [D3-005].

So what cannot be assigned to matter is the shape of the light cones: light bending, the Sagnac effect, gravitational waves and curvature of empty space. The programme's founding idea is therefore replaced by the narrower statement: the rate of clocks can be assigned to matter, the causal structure cannot (HYPOTHESIS.md).

### 2.3 A convention, unless matter has more than one scale

**Result 5** [D3-008, derived, known]. Suppose clocks of kind $A$ tick $\nu_A N^{1+\beta_A}$ cycles per unit of coordinate time. Two kinds compared at one place differ by $N^{\beta_A-\beta_B}$, which no change of units alters. A common exponent is undetectable on the spot and acts between two places as the lapse $N^{1+\beta}$. The exponents are the standard parametrisation of violations of local position invariance, and the programme predicts all differences to vanish.

Clock comparisons find no difference: for hydrogen masers against caesium fountains, $(2.2\pm2.5\text{ to }2.8)\cdot10^{-7}$ depending on the analysis; for the coupling of the fine-structure constant to the potential, $(14\pm11)\cdot10^{-9}$ from ytterbium-ion clocks [D3-009]. These values were quoted from abstracts and summaries and not recomputed [D3-009]. In its present form the founding idea has no observable content of its own. It acquires some only if a model gives different kinds of matter different scales; Section 6 is a search for such a model.

## 3. The quantum level

### 3.1 One particle

**Result 6** [D3-015, derived, known]. Under the change of units with $\Omega=1/N$, the Hamiltonian $N\sqrt{M^2c^4+c^2h^{ij}p_ip_j}$ of a particle whose mass $M$ contains its internal energy is the same function of position, momentum and internal energy in both descriptions. The scalar operator $K=\Box+m^2+\xi R$ in $n$ dimensions is covariant exactly at $\xi_c=(n-2)/(4(n-1))$ ($0$ in two dimensions, $1/6$ in four), and the massive Dirac equation in two dimensions transforms into itself. A two-level clock held on two paths has the same visibility, $|\cos(\Delta E\,(N_1-N_2)\,T/2\hbar)|$, in both descriptions; for strontium and a height difference of one metre it first vanishes at 10.68 s. For minimal coupling in four dimensions the residual is $(|\nabla N|^2-N\nabla^2N)\tilde\phi$, about $3\cdot10^{-76}$ J for a caesium atom at the Earth's surface, $1.4\cdot10^{-52}$ of its red-shift energy over one metre (an order-of-magnitude estimate).

The registry marks this known. Conformal covariance is textbook (Birrell and Davies [3], cited and not checked) and the clock on two paths is the effect of Zych, Costa, Pikovski and Brukner [4]. What is added is the check that the description with uniform time and position-dependent energies gives the same visibility [D3-015]. The residual at minimal coupling compares two models of the particle, one with $\xi=0$ in each description, and not two descriptions of one model [D3-015]. Ordering rules fixed separately in each description are outside the claim.

### 3.2 Quantum fields

For fields the question stays open (D3-014 part b, status open). A reading of six papers (by an assistant reader, from the arXiv texts, not checked by computation here) gives the following. For a quantum scalar on a classical background the partition functions of the two frames agree once the Jacobian of the measure and a boundary term are included (Calmet and Yang [5]). With a dynamical metric the one-loop effective actions differ off shell and agree on shell (Kamenshchik and Steinwachs [6]); the measure transforms non-trivially and equality of the S-matrix needs an extra finite term (Falls and Herrero-Valea [7]); an exact symmetry in one frame can be anomalous in the other when each frame is regularised separately (Herrero-Valea [8]); in minisuperspace the frames are equivalent with a consistent ordering (Pandey and Banerjee [9, 10]). No paper treats exactly our case, a prescribed change of units on a fixed background with masses rescaled as $m\to m/\Omega$. So the convention survives for fields if the regulator and the measure are transformed too; this has not been shown for our case, and the papers with a dynamical metric disagree [D3-014, D3-015 note].

### 3.3 A second time

The author asked whether a second time conjugate to mass, and a five-dimensional description, predicts anything beyond four dimensions [D1-095, open]. The precedents are Greenberger [11], Wesson [12] and Bars [13], all read as abstracts.

**Result 7** [D1-099, derived, reformulation]. Let $\omega(k,m)$ be the eigenphase of a carrier with momentum $k$ and rest phase $m$, and $s$ the coordinate conjugate to $m$. A Gaussian packet has its centre at $(x,s)=t\langle\nabla\omega\rangle$, so $s/t$ is the rate of a carried process [D1-065]. Its covariance is $\tfrac14\Sigma^{-1}+t^2\,\mathrm{Cov}(\nabla\omega)$, and the growth lies in one direction of the $(x,s)$ plane exactly when $\det H=0$, $H$ the Hessian of $\omega$, which is the local criterion for a common time [D1-074]. Two rest phases $\Delta$ apart resolve carried times $\pi/\Delta$ apart. Every quantity is a function of $\omega(k,m)$, so the fifth coordinate gives no observable that the four-dimensional description lacks. The result is for one scalar band; the two-component structure of the walk is ignored and the numerical cases use uncorrelated widths [D1-099]. D1-095 itself stays marked open in the registry although D1-099 answers it for one band.

## 4. Clocks and records

This section is brief; it records results that bear on what a clock is, not on the founding idea.

**Network of clocks.** For $n\ge4$ pairwise-coupled two-level clocks there are exactly $n+1$ equivalent readings as a network of $n$ clocks, the automorphisms of the folded cube [D5-004, derived, reformulation]. They agree on energy levels, return amplitudes and the frequencies of each elementary flip, and disagree on whether clocks interact or are entangled [D5-007, D5-008]. If every clock can change its own level, one reading is selected by the Hamiltonian being a sum of single-clock and pairwise terms [D5-009, derived, new]. The registry records that D5-009 was not found in a literature search, that it is elementary, and that it may be folklore; it compares only the $n+1$ readings, and other local descriptions exist (for example the Kramers-Wannier dual of a chain) [D5-009]. It bears on principle 4 of the programme, that where the dynamics fixes a division into subsystems that division is a fact about the world.

**Time without labels.** The set of states of a history, without labels, fixes the order up to reversal and the ratios of durations unless the history repeats exactly [D1-049, derived, reformulation]. The succession of states is still an input; the claim does not derive it [D1-049].

**Duration from records.** Irreversible records order two snapshots of one history. A duration is a function of the records exactly when some combination of the marker responses equals one on the admissible activities [D3-013, derived, reformulation]. For power-law responses $a^j/64$ and $K$ distinct positive levels the duration is identifiable exactly when the number of banks is at least $K$; on an interval $[1,2]$ it is identifiable for no finite number, and the smallest worst-case relative error of any reading is $1/T_J(\kappa)$, equal to $1/3$, $1/17$, $1/99$, $1/577$ for one to four banks [D3-013]. A silent interval leaves no record if every response vanishes at zero activity [D3-013]. In the simulation of D3-012, 32 elapsed units at activity 1.5 read as 36.045 with a design interval [35.2998, 36.7900] with two banks, the extremal pair for $J=2$ [D3-012, D3-013]. The mathematics is Chebyshev's extremal polynomial and the moment problem, and several records with different responses are established practice in time-temperature integrators and two-nuclide burial dating [D3-011, D3-013]. The responses are prescribed. Within this model records made by change measure change, and the time of an interval in which nothing changes is not in them; the claim does not answer the questions ARC-061 and ARC-064 (HYPOTHESIS.md). The marker series is closed.

**Good clocks.** Read from the length of its path, a subsystem is a good clock when its kinetic energy stays away from zero [D1-004]; read by counting periods, when its period is insensitive to its energy [D1-005] (HYPOTHESIS.md).

**Bounded agreement versus a common factor.** In the frozen three-rotor test, all 192 individual and pairwise bounds pass, but the differential-energy rate matrix is incompatible with rank one. In the four-qubit network, physical predictions agree across the five chosen descriptions when preparation, Hamiltonian and observable are transported together. The standard, ground-source and uniformly scaled physical rates are rank-one compatible; doubling one probe coupling breaks that compatibility. A reference-coordinate flip can instead measure a collective transition. The two independent implementations agree across all 180 quantum cases and 42 rank matrices [D5-013, computed, reformulation]. This is a finite test of prior conditions, not a derivation of universal time or source dynamics.

**When a record retains information.** The four-qubit study copies orthogonal symbols into two blank registers, with the storage Hamiltonian switched off during the pulse. Fixed physical decoders remain correct under diagonal storage. In the perturbed finite grid all eligible projectors obey the bound `min(1,t²(sum|g|)²)` under exact initial support. Physical probabilities agree across the five descriptions, but agreeing coordinate bits relative to the source can have zero information about the original symbol. A full controlled echo retains the distinction between a coherent source and its mixture; undoing the copy alone can leave storage phase. Independent implementations verify 60 calibrations, 2880 channels and 5760 record descriptions [D5-014, computed, reformulation]. This is a result about prepared basis records, not arbitrary-state cloning or unique outcomes.

## 5. A lattice test bed

### 5.1 The walk

The model is the one-dimensional walk of D1-007: a conditional shift of a two-component state with a coin. The free single-step walk has the dispersion $\cos\omega=\cos k\cos\theta$ [D1-007, D1-043], where $\theta$ is the gap and, at $k=0$, the rest phase. Lengths are in sites and times in steps; a gapless excitation moves one site per step. The group velocity is $v=\sin k\cos\theta/\sin\omega$ with supremum $\cos\theta$, so the limiting speed depends on the gap [D1-043, derived, reformulation]. In the variables $E=\sin\omega/\cos k$, $P=\tan k$, $m=\sin\theta$ the dispersion is $E^2-P^2=m^2$ [D1-043]; the same vector is used by Apadula, Bisio, D'Ariano and Perinotti [14], who treat the gap as a variable conjugate to proper time [D1-081]. Their 3/5 read in HTML did not contain the factor $\cos k$ used here [D1-081].

The walk serves for one reason. A walk gives matter a dispersion, so different kinds of matter (different gaps) can be slowed differently by motion. It is the one place where the founding idea can acquire an observable in a model (review of 0.10.45). It is a toy in one dimension and not a model of a muon, an ion or a nucleus [D1-071, D1-066].

### 5.2 Gap coupling and the rate of a carried process

A process carried by an excitation, such as an internal two-level system, shifts the gap. If its generator enters the step as a real multiple of the generator of the coin (the operator exchanging the two directions of motion), no part of it acts on the step alone. This is the assumption D1-059 (assumed, known); the relativity requirement D1-042 (assumed, known), that descriptions with different velocities are related by boosts with one constant, selects the same coupling [D1-044, D1-061]. Neither follows from the principles of the programme. Under gap coupling the rate of a moving clock is $R=\sqrt{1-v^2}\cos k$ [D1-043, D1-081]: Lorentz's formula with the limiting speed $\cos\theta$, times $\cos k$. The deviation depends on the momentum of the carrier alone and is of second order in the lattice spacing [D1-081].

**Rate and inertia** [D1-065, derived, reformulation]. The rate of a carried process $\partial_x\epsilon$ and the group velocity $\partial_k\epsilon$ are the two first derivatives of one eigenphase $\epsilon(k,x)$, so $\partial R/\partial k=\partial v/\partial x$: a process is slowed by motion exactly as much as its energy changes the motion of the carrier. Internal energy without inertia runs on absolute time. This ties the rate of time to matter as an identity, but it does not say that all internal energy has inertia; that is assumed [D1-059, D1-042]. The known content is that internal energy contributes to mass, which is local Lorentz invariance in the quantum formulation of the equivalence principle (Zych and Brukner [15]) [D1-065]. A direct comparison of mass differences with released energy gives $1-\Delta m\,c^2/E=(-1.4\pm4.4)\cdot10^{-7}$ (quoted from an abstract) [D1-066].

### 5.3 The common time

The test of a common time is that the rates of several processes under several conditions factorise (the null test of metrology: the ratio of two different clocks does not depend on conditions [D1-068]). For processes carried by one excitation the matrix of rates $R_{ij}=b_i+a_iD_j$ has rank at most two, and a common time exists exactly when all processes have the same share of internal energy without inertia [D1-068, derived, reformulation]. For carriers of different gaps, squared rates at equal speed are $1-v_j^2\sec^2\theta_i$, a matrix of rank two, and the carrier with the larger gap is slowed more [D1-069, derived, reformulation]. The Dirac control has rank one [D1-069]. That a limiting speed depending on mass is a standard form of Lorentz violation is noted in the registry (Coleman and Glashow) [D1-069].

**One lattice step for all matter** [D1-071, assumed, known]. A carrier is one excitation whose gap is its total rest energy times the step over $\hbar$. This is what makes the walk say anything about two kinds of matter. Under it the deviation grows with the square of the mass [D1-072, computed, reformulation]: agreement of a clock on lithium-7 ions at speed 0.338 within $2.3\cdot10^{-9}$ requires a step below $1.90\cdot10^{-29}$ s (spacing below $5.70\cdot10^{-21}$ m), 706 times shorter than the muon lifetime allows by itself [D1-072]. A threat to the assumption: Wolf et al. [16] (abstract) argue that a difference of Compton phases between paths vanishes in general relativity and in most other frameworks, and a framework where it does not violates Schiff's conjecture and energy conservation; the rest phase as an observable clock on its own is therefore constrained [D1-071].

**A common limiting speed is not a common time.** For a family of dispersions $\omega(k,m)$ with rate $R=\partial_m\omega$ a function of the group velocity alone, $\det H=\omega_{kk}\omega_{mm}-\omega_{km}^2$ must vanish: the homogeneous Monge-Ampère equation, whose solutions are developable surfaces. Then the limiting speed is common and the inertial mass is affine in the rest phase with slope $-F''(0)$, which is $1/c^2$ for the Lorentz law [D1-074, derived, reformulation]. The single-step walk does not satisfy it, with $\det H=-0.2444$ at $k=0.45$, $m=0.3$ [D1-074]. A split-step walk with one coin fixed has a common limiting speed $\cos\phi$ for all rest phases between $0$ and $2\phi$ and still no common time [D1-075, derived, reformulation]. For $\cos\omega=A(m)\cos k-B(m)$ with twice differentiable $A$ and $B$, a common time on an open set requires constant $A$ and $B$ [D1-076, checked, unknown, by symbolic computation and without a written proof]. Every two-band step of degree one allows only a common time that is absolute, which motion does not change [D1-079, derived, unknown]. A step that hops to every distance, $P(k)=ck$, has Lorentz's law for every rest phase, with hopping amplitude $c/n$ [D1-084, derived, known]; this is the lattice-fermion device of Drell, Weinstein and Yankielowicz (recalled, not checked). A necessary condition for two bands of any range is that the branch points of the dispersion move on straight lines [D1-082, derived, unknown]. Tested split-step products and one four-component family fail [D1-089, derived, unknown]. Whether any strictly local step of finite range and finite register has a common time is open [D1-077].

**The complete frozen two-step family.** D1-127 extends the earlier discrete examples to every nonnegative tuple of four mass-linear coin coefficients summing to one, including the simplex boundary. If the necessary Hessian identity held on any regular open patch, a locally simple complex branch point would follow k=i*m/2. The resulting entire half-trace identity is inconsistent with momentum periodicity and rest normalization. Independently sealed exponential-independence and harmonic-growth proofs agree, with independent exact symbolic checks of the operator and expansion [D1-127, derived, reformulation]. This excludes that family, not all finite-range walks or approximate common rates.

### 5.4 Two readings of "common time"

The author asked whether a common time is exact or only as exact as it has been measured [D1-078, open]. Both readings are kept. If exact, two-band walks of degree one give only an absolute time [D1-079], and exactness requires unlimited range [D1-084] or an unsettled finite-range example [D1-077]. If only as measured, the walks are not refuted but bounded: the single-step walk runs slow against special relativity by $\theta^2g/2$ and the split-step walk with fixed coin runs fast by $m\tan\phi\,g$, $g=\beta^2/(1-\beta^2)$. The lithium clock bounds the step at $1.90\cdot10^{-29}$ s for the first and the product of the step and $\tan\phi$ at $1.80\cdot10^{-33}$ s for the second [D1-080, computed, reformulation]; three published tests give bounds on the spacing of $5.70\cdot10^{-21}$, $1.23\cdot10^{-20}$ and $4.03\cdot10^{-18}$ m for the first walk [D1-083]. A muon lifetime may then deviate by at most $4.0\cdot10^{-9}$ and $2.5\cdot10^{-7}$ [D1-080]. The two walks differ in sign and in the power of the rest energy (second against first), and neither deviation has been seen [D1-080]. The measured values were quoted from abstracts and not recomputed [D1-072, D1-083]. All of this is conditional on the walks, on gap coupling and on D1-071, and is not a prediction of the hypothesis [D1-080]. A moving-ratio comparison of two ions at one nominal speed has 3.4 percent uncertainty and falls short by factors of $1.6\cdot10^{5}$ or $6.3\cdot10^{6}$ in moving precision [D1-085], and separate pion and muon bounds lie at different speeds [D1-092].

## 6. Free fall

### 6.1 Single carriers

Take a static field that multiplies the gap of every carrier by one positive function: $\theta(x)=q\,b(x)$, $q$ the label of the carrier [D1-096, assumed, known]. This is the scale of matter of D3-002 placed on the lattice. It does not deflect a gapless excitation, so by D3-004 it is not a model of all of gravity; the field is an input, and nothing here says how a mass produces $b(x)$ [D1-096, D1-097].

**Result 8** [D1-097, derived, reformulation]. In the ray limit of the walk (assumed; packets of the full walk approach it as the field slows [D1-091]) the rate of a resting clock is proportional to $b(x)$ for every carrier, so the red shift is exactly universal. A carrier at rest has the weight $\theta(\ln b)'$ and the inertia $\tan\theta$, and accelerates by $-(\ln b)'\theta\cot\theta$, the general-relativistic acceleration for that clock gradient times $\theta\cot\theta=1-\theta^2/3-\dots$. Two carriers differ in acceleration by $(\theta_B^2-\theta_A^2)/3$ to leading order; the heavier falls more slowly. For rest phases 0.2 and 0.4 the contrast is 0.04195, and packets of the full walk give 0.002, 0.034 and 0.038 at field scales 128, 256 and 512 [D1-097]. With the measured fall of 9.80665 m/s$^2$, two resting clocks one millimetre apart differ in rate by $1.091\cdot10^{-19}$, the general-relativistic value; it comes from the measured fall and not from the mass of the Earth [D1-098, free-fall study note].

This is a difference between kinds of matter of the sort that D3-008 requires, obtained in a model and not put in by hand. In the notation of D3-008 every resting clock has the same exponent, so comparisons of resting clocks (D3-009) do not test it, while free fall does [free-fall study note]. That a modified dispersion makes free fall depend on mass and is bounded by MICROSCOPE is known (abstracts of [17, 18]); the registry records the result as a reformulation for the dispersion of the walk [D1-097].

### 6.2 What the measurements allow

Under D1-071 the rest phase of a carrier of mass $m$ is $\theta=mc^2\tau/\hbar$, $\tau$ the step. The bound depends on what counts as one carrier (D1-073, open).

| Reading of "one carrier" | Data | Largest step |
|---|---|---:|
| each atom | MICROSCOPE, titanium alloy against platinum alloy, contrast within $6.88\cdot10^{-15}$ | $5.58\cdot10^{-34}$ s ($1.67\cdot10^{-25}$ m) |
| each atom | Eöt-Wash, beryllium against titanium, within $3.83\cdot10^{-13}$ | $1.61\cdot10^{-32}$ s |
| protons, electrons, neutrons separately, any coupling of the binding energy | bound on $x$ of ARC-105 | $4.03\cdot10^{-29}$ s |
| hydrogen atoms and neutrons separately | same | $5.67\cdot10^{-29}$ s |
| for comparison: lithium ion as one carrier, clock | D1-080 | $1.90\cdot10^{-29}$ s |

These are claim D1-098 (computed, reformulation). In the reading in which the clock bound was obtained, free fall is stronger by a factor of 34,000, and at the free-fall bound the lithium clock may deviate by at most $2.0\cdot10^{-18}$ and the muon lifetime by $3.4\cdot10^{-18}$. In the reading with separate constituents free fall is weaker than that clock bound, but the clock bound was not computed for that reading [D1-098]. A one-kilogram body taken as one carrier needs a step below $1.84\cdot10^{-51}$ s to keep a rest phase below $\pi/2$ [D1-098]. The bounds use the leading term $\theta^2/3$, a two-sided 95 percent Gaussian limit, nominal alloy recipes, and for constituents the addition of weights and inertias (an assumption about composition); quarks and gluons are not considered and the split-step walk is not treated [D1-098, free-fall study note]. The bound moves by five orders of magnitude with the answer to D1-073 [D1-098]. The claim is thus: under D1-096 and D1-071, the single-step walk is tested by free fall and not by clock comparisons.

### 6.3 Bound matter, field on the gap

A composite is where the answer to D1-073 matters. The model is the bound pair of D1-090: two distinguishable walkers with gaps $(\theta_1,\theta_2)$ and a contact phase $\varphi$ at zero separation, total momentum $K$ [D1-090, computed, unknown]; bound pairs of walkers with a contact interaction are known (Ahlbrecht et al. [19], abstract). The fall factor is $F=WJ$, weight times inverse inertia, which is $\theta\cot\theta$ for one carrier. Variant A leaves the contact phase unscaled by the field; variant B scales it with the gaps; nothing in D1-096 fixes which [D1-100].

**Result 9** [D1-100, computed, reformulation]. For gaps $(0.2,0.2)$ and $(0.2,0.4)$ and contact phases of size $\pi/3$ and $\pi/2$, the fall factor of the contact-bound pair is 0.58 to 0.77 (variant A), where one carrier with the measured rest phase, one with the summed phase, and separate constituents give 0.88 to 0.99 and general relativity gives 1. The red-shift exponent is 0.08 to 0.89, not 1. When the gaps are multiplied by $\lambda$ at fixed contact phase, the deviation of $F$ from 1 is 0.23 to 0.42, 0.13 to 0.20, 0.067 to 0.101 and 0.034 to 0.050 for $\lambda=1,1/2,1/4,1/8$: it halves with $\lambda$ (order 0.96 to 1.01 between the last two) and is 0.8 to 1.75 times the rest phase of the pair, where every reading gives 0.002 or less. Scaling the contact phase with the gaps (variant B) gives $F$ from 0.18 to 1.85 at $\lambda=1/8$ and does not restore free fall. Neither step bound of D1-098 is selected.

The frozen protocol caveats of D1-100 are part of the result. The small-step addendum was written after the first result and committed before its numbers. Its step-1 threshold, a deviation below 0.02 at $\lambda=1/8$, was set expecting second order and is not met; the two rings differ by up to 0.0031 where 0.001 was required; one red-shift deviation is not monotonic. By the letter of the rule the limit $F\to1$ is not established. It is an extrapolation of a first-order trend [D1-100]. The state is deeply bound: half or more of its rest phase is binding, where in an atom it is $10^{-8}$ to $10^{-3}$, and the contact has the range of one site, which may be the origin of the first-order term (a conjecture). The ray limit for the centre is assumed and not verified by a two-particle simulation in a gradient [D1-100]. As an illustration and not a bound: if atoms fell with a deviation of one rest phase, MICROSCOPE would put the step below $3.5\cdot10^{-41}$ s [D1-100].

**Result 10** [D1-101, computed, reformulation]. For the weakly bound state, with binding 0.2 to 13 percent of the summed gap, gaps $\lambda(0.2,0.4)$ and attractive contact phase of size 0.1 to 0.8 (variant A), $1-F_A$ is again first order in $\lambda$ (order 1.00 to 1.10 between $\lambda=1/4$ and $1/8$). Its excess over the second-order value of separate constituents is $0.26|\varphi|\lambda$ to within 5 percent, so separate constituents are not the weak-binding limit at any phase computed. The coefficient vanishes with the binding, but like $|\varphi|$ (log-log slope 1.03) and not like the binding fraction (slope 0.62), because the binding fraction grows as $|\varphi|^{1.7}$. The red-shift deviation does not shrink with $\lambda$ (order unresolved) and is 0.3 to 0.6 of the binding fraction [D1-101]. Limits: one dimension, a contact of range one site, binding fractions far above those of atoms (the smallest computed, 0.0023, against $10^{-8}$ to $10^{-3}$), variant A only, gaps in ratio 1:2 only, equal gaps not run; the positive sign of $\varphi$ also binds with anomalous numbers that are not interpreted; the ray limit is assumed [D1-101]. For atoms neither bound of D1-098 is confirmed or excluded [D1-101].

The nonzero red-shift deviation is what variant A puts in: the field scales the gaps and leaves the contact phase alone, so the part of the rest phase that is binding is not slowed by the field, the lattice form of a binding energy that does not gravitate [D1-101 note]. Illustratively, if the clock exponent of real matter differed from 1 by half of a nuclear binding fraction ($10^{-3}$ to $10^{-2}$), clocks of different elements would disagree by that much, against the bound of about $3\cdot10^{-7}$ [D1-101 note, D3-009].

### 6.4 A field that acts on the whole step

**Result 11** [D1-102, computed, reformulation]. Let a static field multiply every phase of the step by $b(x)$, so that in the ray limit a state with eigenphase $w(K)$ has the Hamiltonian $b(x)w(K)$. The rate of every carried process is then $b$ times its rate without the field, for any bound state: the red shift is universal. A gapless excitation moves at speed $b$, the coordinate speed of light of the metric $b^2dt^2-dx^2$. A state at rest accelerates by $-bb'w_0J$, the general-relativistic acceleration of that metric times $w_0J$, the rest phase times the inverse inertia. For the weakly bound pair of D1-101 at $\lambda=1/8$, $1-w_0J$ exceeds the one-carrier value $1-w_0\cot w_0$ by 0.0012, 0.0032, 0.0066 and 0.0129 for $|\varphi|=0.1,0.2,0.4,0.8$; for $|\varphi|=0.4$ and $0.8$ this excess halves with $\lambda$ (orders 0.93 and 0.99), while for the two weaker phases it is not yet in its asymptotic regime [D1-102].

So a field that scales the whole step removes the red-shift problem and leaves a smaller first-order deviation of the fall, in the inertia of the binding [D1-102]. Such a field acts on motion, as a lapse does, and is no longer a field acting on matter alone [D1-102]. The result is read from the saved table of D1-101 without a new simulation. The step $U^b(x)$ is not constructed as a walk, and the ray limit is assumed [D1-102]. A field acting on the rest phase alone does not treat bound matter as the equivalence principle requires; free fall of bound matter thus favours a field acting on motion, the geometric reading (HYPOTHESIS.md). That a lattice has different rest and kinetic masses is known [20], recalled and not checked [D1-102].

### 6.5 Finite-range continuation

The smooth finite-range continuation of D1-102 compares a sparse walk, an
independent transfer recurrence and the continuum limit of the same scalar
interaction [D1-126]. Continuous does not mean relativistic: the separate
comparisons are `1-Q_lambda`, `Q_cont-Q_lambda` and `1-Q_cont`. Both tested
ranges remain unresolved under the frozen rules. Eight discrete comparisons
agree numerically, but finite-ring tails and missing numerical spectral/error
enclosures prevent acceptance, and the continuum uncertainty targets fail.
The exploratory values therefore establish neither an order nor a nonunit
continuum factor. No atom bound is restored and no packet-fall or local-field
construction is supplied. The detailed protocol, three sealed reports and
fresh-table verifier are in `directions/d1-duration/ranged-pair/`.

## 7. Relation to the literature

**What is known.** The registry marks the following as known or as reformulations, and this paper repeats the marking.

- The change of units is Dicke's [1]; the conformal invariance of the Weyl tensor and of null geodesics, the optical metric, Nordström's scalar gravity and Einstein's 1911 value, and the description of expansion by growing masses [2] are known (draft 0.9.7, D3-004, D3-006). That the red shift is a different rate of clocks at different heights and not a loss of energy by the photon is argued by Okun, Selivanov and Telegdi [21]; it does not decide between matter and geometry (screen of 0.10.51).
- The exponents of D3-008 are the standard parametrisation of violations of local position invariance (Will [22]).
- The lesson of D1-100 to D1-102 is known in general. A form of energy that contributes to passive and inertial mass differently violates the weak equivalence principle for composite bodies, and by energy conservation makes the red shift depend on the clock: Schiff's conjecture, Nordtvedt, Haugan 1979, as reviewed by Will [22] (screen of 0.10.51; the registry changed D1-100 and D1-101 from `unknown` to `reformulation` on this ground). The computations for the walk are ours; the lattice instance of the lesson is what is added. The lesson that rest and kinetic masses of a bound state differ on a lattice is known from lattice QCD (El-Khadra, Kronfeld and Mackenzie [20], abstract only).
- Walks whose continuum limit is the Dirac equation in curved space exist (Arrighi, Facchini and Forets [23]; Di Molfetta, Brachet and Debbasch [24]), so a walk can carry a metric. The reader of the screen found no treatment of red shift, mass-dependent fall or bound pairs there; the coins in [24] give a massless fermion in the continuous limit, where D1-091 measures a finite-gap correction on the lattice. D1-091 stays marked `unknown` [D1-091].
- Proper time as an extra degree of freedom conjugate to mass is Greenberger's [11] (through secondary sources in the screen), and a fifth coordinate related to rest mass is Wesson's [12]; D1-099 is marked a reformulation.
- The period-counting criterion for good clocks is classical horology; the rate-and-inertia identity D1-065 is the equality of two mixed derivatives, with its known physical content in [15] [D1-065].
- For moving decay, spectral survival and its non-exponential limits are known (Giacosa [25], abstract and partial text) and an accelerated decaying system departs from the ideal-clock formula by the Unruh effect (Lorek, Louko and Dragan [26], abstract) [screen, D1-093]; the bound bands of $n$ quanta on a lattice are known (Scott, Eilbeck and Gilhøj [27]) [D1-094].
- The change of units for quantum fields is discussed in [5–10] and stays open (Section 3.2).
- The time-labelling result D1-049 is Anandan and Aharonov's length statement plus an elementary ordering argument [D1-049]. The marker results are known mathematics [D3-013].

The registry marks 40 results `unknown`: ARC-098 and 39 results of D1 between D1-009 and D1-094. Each has a recorded screen that found related work and not the statement as posed. Most are numbers or bounds specific to the models of this repository (HYPOTHESIS.md). Three elementary results were not found in a literature search: D5-009, D1-002 and D1-004 (HYPOTHESIS.md). The screen is a scoped screen, not proof of absence; sources were abstracts and index records (screen, 0.10.45). The 0.10.51 screen was made by a delegated reader instructed to be adversarial, from abstracts and partial texts; nothing was checked by a computation except that the gapless excitation of the walk has the exact dispersion $\omega=|k|$ (screen, 0.10.51).

**Threats.** The programme read as a fundamental lattice faces two threats, neither computed here [D1-098, D1-102, screen 0.10.51].

1. Radiative Lorentz violation. Collins, Perez, Sudarsky, Urrutia and Vucetich [28] (abstract) find that known particle interactions with a Planck-scale preferred frame give Lorentz violation at the percent level unless bare parameters are fine-tuned. Loop corrections in an interacting version of the walk would not keep its deviations at second order in the step. This does not touch the computations of the free and contact-coupled walk in one dimension [screen, D1-098].
2. Anisotropy in three dimensions. Mlodinow and Brun [29] report that a three-dimensional cellular automaton for QED has a massless dispersion with a direction-dependent correction of first order in the lattice spacing, bounded by gamma-ray-burst timing and resonator anisotropy. The numerical values of their bounds in the screen come from a reader's summary of the unread half of the paper and are not checked, so they are not repeated here. Their gamma-ray bound does not apply to the walk of this programme, because its gapless excitation in one dimension has $\omega=|k|$ exactly, with no dispersion [screen, D1-098, D1-072, D1-083]. A three-dimensional extension would have anisotropy; if it is of first order, it bounds the step far below MICROSCOPE. This is the most serious threat to a three-dimensional extension and it is not computed (screen 0.10.51).

A third constraint is Wolf et al. [16], discussed in Section 5.3: a theory in which the rest-phase clock is observable on its own is constrained; atom interferometers do not test that clock; the dispute with Müller, Peters and Chu is not settled here [D1-071, screen 0.10.51].

**Outcome of the screen.** No work found negates the programme as a whole. The founding result is Dicke's change of units and is safe; that the convention survives for one quantum particle is consistent with the literature [D3-015, screen 0.10.51].

## 8. What is refuted, what is open, and where the programme stops

### 8.1 Refuted and withdrawn

The registry has exactly one claim with status `refuted` out of 224: the conjecture that the field of an isolated mass has a description with flat geometry in which every gravitational effect is carried by a scale of matter [D3-003]. It is refuted twice, by the absence of light bending and by the non-vanishing Weyl tensor of the Schwarzschild exterior. One claim is `withdrawn`: the cubic correction to Schwarzschild, ARC-014, which does not follow from any postulate and is kept only as a regression check. Related negative results with status `derived`: a variable lapse on flat space has $\gamma=0$ and half the deflection [ARC-011, D3-004] and is not a vacuum solution [ARC-012]. The statement that time does not exist was set aside by the author at 0.10.22, and the walk does not refute it (HYPOTHESIS.md, D1-048 closed). The strong form of the founding idea holds for a homogeneous universe [D3-006] and fails for a mass [D3-003].

Negative results in the model, none of them refutations of the programme: the single-step walk has no common time with other gaps [D1-069]; no two-band family of the tested form has one [D1-076]; two-band degree-one steps allow only an absolute one [D1-079]; the tested split-step products and a four-component family fail [D1-089]; the contact-bound pair follows no reading of D1-073 [D1-100]; and a field on the gap alone does not treat bound matter as the equivalence principle requires [D1-100, D1-101].

### 8.2 What is a convention

The assignment of the rate of clocks to matter or to geometry is a convention while every kind of matter shares one scale [D3-001, D3-002, D3-008]. It stays so for one quantum particle [D3-015]. A second time conjugate to mass adds a description and no observable for one band [D1-099]. That the order of sites replaces the order of steps for a moving excitation, in one dimension, leaves the predictions unchanged [D1-054, D1-055].

### 8.3 Assumed, not derived

D1-059 and D1-042 (gap coupling and the relativity requirement), D1-071 (one step for all matter), D1-096 (a field that scales the gap), and, in D1-097 to D1-102, the ray limit. The field is an input and its source is not derived. Nothing in the programme derives the light cones. The succession of steps is not produced [D1-049, D1-061]. No model of the programme explains a common time: it is assumed inside a carrier and built into the Dirac control (HYPOTHESIS.md).

### 8.4 Open questions, in the order of the research queue (TODO.md)

1. **Composite inertia** (ARC-041, ARC-044). D1-126 records the finite-range study's execution limit. Any continuation needs a new protocol for exterior tails and phase/root errors; neither a convergence order nor a continuum offset is established. Second order alone would not restore atom bounds. Full pair motion in a gradient remains untested.
2. **When good clocks agree** (ARC-047, ARC-065, principle 4), #17: D5-013 completes the frozen finite study. Bounded agreement and a common factor differ; physical transport passes, while a probe-coupling defect breaks the common factor. Universality beyond these conditions remains open.
3. **Records**, #8: D5-014 completes the frozen basis-symbol study with independent verification. Readability requires informative conditional distributions and fixed decoders; agreement alone is insufficient. Outcome selection remains open.
4. **Restricted local walks**, #16: D1-127 excludes the complete frozen two-step family on regular open patches. General D1-077 and locality of spatially varying U^b remain open.
5. **Source proposal**, #9: the independently reviewed [decision brief](../reviews/quantum-time/source-proposal.md) compares classical-density/expectation and operator-energy models and specifies a bounded next benchmark. It preserves source superposition and reciprocal response in joint dynamics but supplies no gravitational field equation or unique outcome. The author decides any new postulate. An outside reader of this paper (#15) remains an independent author task.

Parked: the shape of the ramp [D1-093], larger rings [D1-094], an interacting stationary clock and probe [D1-057], and the moving-readout design [D1-017]. The quantum-field case of the change of units [D3-014 part b] is open and was to be settled by reading and not by a calculation of ours (TODO.md). Of the questions inherited from the archive, ARC-040 (the full dynamics of general relativity), ARC-041 (the equivalence principle), ARC-042 (quantum rules), ARC-043 (the arrow of time), ARC-044 (a prediction not put in by hand), ARC-045 (three dimensions) and ARC-046 (a universal limiting speed) remain open, and nineteen questions of the author's later matrix (ARC-061 to ARC-080) are open apart from the founding idea (HYPOTHESIS.md).

### 8.5 Stop condition

The sources set no numerical stop condition. HYPOTHESIS.md requires every concrete realisation to have explicit assumptions, consequences and conditions for rejection, and the target of the method is a dimensionless, representation-independent prediction that could refute a concrete realisation. The following is the author's reading of the state at 0.10.51 against that requirement, not a registered result. The founding idea has no observable content of its own; in the walk it acquires some, as a free-fall difference between kinds of matter, only under assumptions (D1-071, D1-096, the ray limit) and with a field of unknown source. The most precise data (MICROSCOPE) then bound the step far below any other test [D1-098], and for bound matter the bound is not established in either direction [D1-100, D1-101]. If the inertia of a bound pair of large size is of first order, the step must be bounded through bound matter and by orders of magnitude more than for a single carrier [D1-102, TODO.md]. If a three-dimensional extension has first-order anisotropy, or interactions bring radiative Lorentz violation, the walk cannot be read as a fundamental lattice [screen 0.10.51]. No result predicts anything that standard physics does not (HYPOTHESIS.md, State of evidence). What the programme has produced is an exact answer to the founding question in general relativity, an arrangement of known mechanisms in one lattice model, and a record of what its assumptions allow.

## References

Works read only as abstracts (or index records or partial texts) are marked "(abstract)"; for the six field-theory papers of Section 3.2 the registry records that an assistant reader used the arXiv texts, not checked by computation here.

1. R. H. Dicke, *Mach's principle and invariance under transformation of units*, Phys. Rev. 125, 2163 (1962).
2. C. Wetterich, *A Universe without expansion*, arXiv:1303.6878 (2013).
3. N. D. Birrell, P. C. W. Davies, *Quantum Fields in Curved Space* (1982), sections 3.1 and 3.8 (cited, not checked).
4. M. Zych, F. Costa, I. Pikovski, Č. Brukner, Nat. Commun. 2, 505 (2011), arXiv:1105.4531.
5. X. Calmet, T.-C. Yang, arXiv:1211.4217.
6. A. Yu. Kamenshchik, C. F. Steinwachs, arXiv:1408.5769.
7. K. Falls, M. Herrero-Valea, arXiv:1812.08187.
8. M. Herrero-Valea, arXiv:1602.06962.
9. A. Pandey, N. Banerjee, arXiv:1610.00584.
10. A. Pandey, N. Banerjee, arXiv:1611.07043.
11. D. M. Greenberger, J. Math. Phys. 11, 2329 (1970) (abstract; also through secondary sources arXiv:1710.06504, quant-ph/9901031).
12. P. S. Wesson, space-time-matter theory, arXiv:gr-qc/0302092 (abstract).
13. I. Bars, two-time physics, arXiv:hep-th/0606045 (abstract).
14. M. Apadula, A. Bisio, G. M. D'Ariano, P. Perinotti, J. Math. Phys. 61, 082202 (2020), arXiv:1806.03940 (about three fifths read).
15. M. Zych, Č. Brukner, arXiv:1502.00971; Nature Physics 14, 1027 (2018).
16. P. Wolf, L. Blanchet, C. J. Bordé, S. Reynaud, C. Salomon, C. Cohen-Tannoudji, Class. Quantum Grav. 28, 145017 (2011), arXiv:1012.1194 (abstract).
17. arXiv:2404.18811 (abstract; modified dispersion and MICROSCOPE).
18. arXiv:1303.1256 (abstract).
19. A. Ahlbrecht, A. Alberti, D. Meschede, V. B. Scholz, A. H. Werner, R. F. Werner, *Molecular binding in interacting quantum walks*, New J. Phys. 14, 073050 (2012), arXiv:1105.1051 (abstract).
20. A. X. El-Khadra, A. S. Kronfeld, P. B. Mackenzie, Phys. Rev. D 55, 3933 (1997), hep-lat/9604004 (abstract).
21. L. B. Okun, K. G. Selivanov, V. L. Telegdi, Am. J. Phys. 68, 115 (2000), physics/9907017 (abstract).
22. C. M. Will, Living Rev. Relativ. 17, 4 (2014), arXiv:1403.7377 (abstract); Schiff's conjecture; Nordtvedt; M. P. Haugan, Ann. Phys. 118, 156 (1979), as summarised in the screen.
23. P. Arrighi, S. Facchini, M. Forets, arXiv:1505.07023 (abstract).
24. G. Di Molfetta, M. Brachet, F. Debbasch, Phys. Rev. A 88, 042301 (2013), arXiv:1212.5821 (abstract).
25. G. Giacosa, decay at nonzero momentum, arXiv:1804.02728.
26. K. Lorek, J. Louko, A. Dragan, *Ideal clocks, a convenient fiction*, Class. Quantum Grav. 32, 175003 (2015), arXiv:1503.01025 (abstract).
27. A. C. Scott, J. C. Eilbeck, H. Gilhøj, *Quantum lattice solitons*, Physica D (1994), arXiv:hep-th/9406147 (abstract).
28. J. Collins, A. Perez, D. Sudarsky, L. Urrutia, H. Vucetich, Phys. Rev. Lett. 93, 191301 (2004), gr-qc/0403053 (abstract).
29. L. Mlodinow, T. A. Brun, Phys. Rev. D 112, 074513 (2025), arXiv:2506.20136 (abstract and partial text).

Further works named in the registry notes and not discussed above: S. M. Mirafzal, arXiv:1103.4351 (automorphisms of folded hypercubes, used in D5-004); J. Cotler, G. Penington, D. Ranard, Commun. Math. Phys. 368, 1267 (2019); O. C. Stoica, arXiv:2102.08620; A. Soulas, G. Franzmann, A. Di Biagio, arXiv:2512.07468 (all in D5-009 and the draft 0.9.7); J. Anandan, Y. Aharonov, Phys. Rev. Lett. 65, 1697 (1990) (D1-049); E. Fairlie, A. Leznov, hep-th/9403134 (D1-074, D1-082, abstract); S. Drell, M. Weinstein, S. Yankielowicz, Phys. Rev. D 14, 1627 (1976) (D1-084, recalled, not checked); M. Mallick, C. M. Chandrashekar, arXiv:1509.08851 (D1-075, located by search, not read); S. Coleman, S. Glashow, hep-ph/9812418 (D1-069).
