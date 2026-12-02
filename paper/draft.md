# Time, matter and the choice of description

**Superseded by [paper.md](paper.md) from 0.10.52.** **First draft, HRCM 0.9.7.** Statements only, with the idea of each proof; the
full proofs are in [`proofs/`](../proofs/README.md), one file per claim, and
every statement is checked by the tests named there. Claim ids in brackets
refer to the registry.

## Abstract

We examine the idea that time is a property of matter rather than of spacetime
by asking, for two kinds of change of description, what the change leaves
unchanged. A change of units leaves every count of clock cycles and every light
cone unchanged. In a static gravitational field it can therefore assign the
whole redshift, and the fall of a body at rest, to a position-dependent scale
of matter; it cannot touch the bending of light or any curvature of empty
space. For a homogeneous universe it can replace the expansion by a growth of
the scale of matter. The assignment is a convention unless different kinds of
matter have different scales. A change of reference clock in a network of
two-level clocks with pairwise couplings leaves the energy levels unchanged but
not the division into clocks: such a network has exactly n + 1 equivalent
descriptions as n pairwise-coupled clocks, which disagree on whether the clocks
interact and on whether they are entangled. A term that lets each clock change
its own level removes the ambiguity. Almost all of these statements are known
or follow from known results; the contribution is their arrangement into a
precise answer to the founding question and a description of what a clock
network does and does not determine. Nothing here predicts an effect that
standard physics does not.

## 1. Introduction

A clock is a physical process, and a duration is a comparison of processes.
From this it is tempting to conclude that time belongs to matter and that the
geometry of spacetime is a summary of relations between material clocks. The
conclusion is hard to assess because it is not clear what would count for or
against it.

We use one rule to make it assessable. *A quantity that changes under an
admissible change of description is not a property of the world.* The rule is
empty until the admissible changes are named. We study two:

- a **change of units**, in which lengths, times and masses are rescaled by a
  factor that may depend on position (Section 2);
- a **change of reference clock**, in which the clocks of a network are
  described relative to one of them (Section 3).

For each we determine what stays the same. Section 4 records, more briefly,
what makes a subsystem a good clock. Section 5 says what is known, what was not
found in the literature, and what the results do not do.

## 2. A change of units

### 2.1 Setting

Let $g$ be a Lorentzian metric and $\Omega > 0$ a function on spacetime. The
rescaled description has the metric $\tilde g = \Omega^2 g$, and every rest mass
and every proper frequency of a clock divided by $\Omega$. This is Dicke's
transformation of units. It presupposes that all matter is rescaled by the same
factor.

### 2.2 What stays the same

**Theorem 1** [D3-001]. The rescaled description has the same number of clock
cycles along every worldline, the same light cones and null geodesics, and the
same worldlines of free fall.

*Idea.* $d\tilde\tau = \Omega\, d\tau$ and $\tilde\nu = \nu / \Omega$; null
vectors are null for both metrics; $\tilde m\, d\tilde\tau = m\, d\tau$.

### 2.3 The weak form of the founding idea

**Theorem 2** [D3-002]. Let $g = -N^2 c^2 dt^2 + h_{ab}\, dx^a dx^b$ be static.
With $\Omega = 1/N$:

1. every clock at rest has $d\tilde\tau = dt$;
2. masses and frequencies are multiplied by $N$, and this is the whole
   gravitational redshift;
3. a body released from rest accelerates as
   $a^a = -c^2 N^2 h^{ab}\, \partial_b \ln N$, the gradient of its mass, which
   is the geodesic acceleration of $g$;
4. light rays are the geodesics of the optical metric $h / N^2$, which is the
   only geometry left.

So the rate of clocks and the weight of bodies at rest can be carried entirely
by matter. For slow bodies in weak fields item 3 is $\vec a = -c^2 \nabla \ln N$:
a body falls towards the place where its mass is smaller.

### 2.4 The strong form fails for a mass

**Theorem 3** [D3-003, D3-004]. No change of units makes the exterior field of
a mass flat.

1. The Weyl tensor $C^a{}_{bcd}$ is the same for $g$ and $\Omega^2 g$. It
   vanishes for flat spacetime and not for the Schwarzschild exterior.
2. In a static weak field with $N^2 = 1 - 2U$ and $h = (1 + 2\gamma U)\delta$,
   light is deflected by $(1 + \gamma)\, 2GM / (c^2 b)$. A variable rate of
   clocks on flat space has $\gamma = 0$ and half the deflection of general
   relativity. A flat geometry with a scale of matter has $\gamma = -1$ and
   none. The measured value is $\gamma = 1$ to a few parts in $10^5$.

**Proposition 4** [D3-005]. In a stationary metric the Sagnac delay is
$2\,|\oint (g_{0i}/g_{00})\, dx^i|$, and the one-form $g_{0i}/g_{00}$ is
unchanged by every rescaling.

What cannot be assigned to matter is therefore the shape of the light cones,
and with it the bending of light, the Sagnac effect, gravitational waves and
all curvature of empty space.

### 2.5 The strong form holds for a homogeneous universe

**Theorem 5** [D3-006]. The metric of a homogeneous and isotropic universe has
vanishing Weyl tensor for every scale factor $a$ and every spatial curvature.
For zero spatial curvature the change of units with $\Omega = 1/a$ gives
Minkowski space with every mass and frequency multiplied by $a$, and the
redshift $1 + z = a_{\text{observed}} / a_{\text{emitted}}$ is produced entirely
by the growth of the scale of matter.

"The universe expands" and "matter grows heavier in a universe that does not
expand" are the same observations in different units. The equivalence ends at
inhomogeneities, which have a Weyl tensor.

### 2.6 When the assignment is more than a convention

**Theorem 6** [D3-008]. Suppose clocks of a kind of matter $A$ tick
$\nu_A N^{1+\beta_A}$ cycles per unit of coordinate time. Two kinds compared at
one place differ by the factor $N^{\beta_A - \beta_B}$, which no change of
units alters. An exponent common to all matter is undetectable at one place and
acts between two places as the lapse $N^{1+\beta}$.

The assignment of time dilation to matter has observable content only through
a *difference* between kinds of matter. Comparisons of hydrogen and caesium
clocks bound such a difference by about $3 \cdot 10^{-7}$ [D3-009]. Nothing in
the programme distinguishes kinds of matter, so it predicts none.

**Summary of Section 2.** The rate of clocks can be assigned to matter. The
causal structure cannot. Which of the two carries the rate is a convention.

## 3. A change of reference clock

### 3.1 Setting

Consider $n$ two-level clocks with configurations $z \in \{0,1\}^n$ and a
Hamiltonian that is diagonal in them, with energy

$$E(z) = c + \sum_i a_i z_i - \sum_{i<j} J_{ij}\, z_i z_j .$$

We call such an energy *pairwise*. This is the network of interacting clocks of
Castro-Ruiz, Giacomini and Brukner in the simplest form. A *labelling* is a
bijection of the configurations; two labellings give the same *reading* if they
differ by renaming clocks or swapping the two levels of a clock.

### 3.2 Relative readings

**Theorem 7** [D5-001]. For a clock $k$, relabel by $z_i \to z_i \oplus z_k$
for $i \ne k$: every clock is described as agreeing or disagreeing with clock
$k$. A pairwise energy is mapped to a pairwise energy, with
$J'_{ik} = 2 a_i - \sum_{j \ne i} J_{ij}$ and
$a'_k = \sum_i a_i - \sum_{i<j} J_{ij}$, the other parameters unchanged. With the
renamings and level swaps these maps generate a group of order $2^n (n+1)!$.

*Idea.* In the variables $s_i = (-1)^{z_i}$ with an extra $s_0 = 1$, pairwise
energies are the quadratic forms in $(s_0, \dots, s_n)$, and the group is that
of signed permutations of the $n + 1$ variables modulo a global sign.

In particular, clocks that do not interact are described, relative to one of
them, as clocks all coupled to it, with $J'_{ik} = 2 a_i$.

**Theorem 8** [D5-004]. For $n \ge 4$ these are all the labellings that map
every pairwise energy to a pairwise energy. A generic network of $n$ clocks
therefore has exactly $n + 1$ readings. For $n = 3$ there are 24.

*Idea.* A labelling that preserves the pairwise energies commutes with the
orthogonal projector onto them, whose entry for two configurations differing in
$d$ clocks depends only on $d\,(n + 1 - d)$. It is therefore an automorphism of
the *folded cube*, the graph joining configurations that differ in one clock or
in all. That graph has $2^n (n+1)!$ automorphisms for $n \ge 4$ (Mirafzal), and
is the complete bipartite graph $K_{4,4}$ for $n = 3$.

### 3.3 What the readings agree on

**Theorem 9** [D5-007, D5-008]. A network has $n + 1$ *elementary flips*: the
flip of each clock and the flip of all clocks at once. A reading uses $n$ of
them as its clocks and is determined by the one it leaves out. All readings
agree on:

- the energy levels and, for any state, their probabilities;
- the amplitude of return to the initial state;
- the transition frequencies of each elementary flip.

They do not agree on the contrast of a clock or on the entanglement between
clocks. Starting from every clock in an equal superposition, the contrast of
clock $i$ in the reading relative to $k$ is $\prod_{j \ne i} |\cos(J'_{ij} t / 2)|$.
Free clocks, which never become entangled in the original reading, are
periodically maximally entangled in a relative one.

For the three-clock example of the programme's archive, one clock has contrast
0.995 in the original reading and 0.07 relative to another clock at the same
moment. That entanglement depends on the reference frame is known for quantum
reference frames; on basis states a relative reading is the change of frame for
the group $\mathbb{Z}_2$.

**Proposition 10** [D5-012]. Co-located clocks of different gaps are shifted by
the same fraction for every state of the sources if and only if
$J_{ij} = \kappa_{ij}\, a_i a_j$: a coupling between the energies of the clocks.
This form is not preserved by relative readings.

### 3.4 What selects a reading

**Theorem 11** [D5-009]. Let $n \ge 3$ and add to the network the terms
$g_a F_a$ over the $n + 1$ elementary flips $F_a$. The reading that leaves out
$F_b$ has a Hamiltonian with only single-clock and pairwise terms if and only
if $g_b = 0$. If every clock of one reading can change its own level, that
reading is the only one.

*Idea.* In the reading that leaves out $F_b$, the other flips are single-clock
terms and $F_b$ is their product, a term acting on all $n$ clocks.

**Proposition 12** [D5-010]. The reading that leaves out $F_b$ describes the
network by a Hamiltonian with single-clock and pairwise terms up to an error
of at most $|g_b|\, t$ in every amplitude.

So the freedom of Section 3.2 belongs to diagonal dynamics. With tunnelling the
dynamics fixes which degrees of freedom are the clocks, and a reading relative
to clock $k$ remains usable for as long as clock $k$ keeps its level. The
statement compares the $n + 1$ readings only: other local descriptions can
exist, such as the Kramers–Wannier dual of a chain in a transverse field, and
whether a Hamiltonian fixes the division into subsystems in general is disputed
(Cotler, Penington and Ranard; Stoica; Soulas, Franzmann and Di Biagio).

## 4. Clocks made of subsystems

Jacobi's principle assigns a duration to the path of a whole system without
using a time variable. A subsystem can read a duration from its own path in the
same way, with a nominal energy $E_0$. Its reading runs at the rate
$(1 + (E_0 - E)/T)^{-1/2}$ relative to the whole, $T$ and $E$ being its kinetic
and total energy [D1-001]. It is a good clock when its kinetic energy stays
away from zero: the error is then at most about $\Delta E / (2 T_{\min})$ of the
elapsed time [D1-004]. An oscillator, whose kinetic energy vanishes at its
turning points, loses a fraction $(2/\pi) \arctan\sqrt{\varepsilon}$ for an
energy mismatch $\varepsilon$ [D1-002]. A clock that instead counts its periods
runs at the rate $P(E_0)/P(E)$ and is good when its period does not depend on
its energy [D1-005]. What makes a good clock depends on how the clock is read.

## 5. Discussion

### 5.1 What is known and what is not

Section 2 is known physics throughout: Dicke's transformation of units, the
conformal invariance of the Weyl tensor and of null geodesics, the optical
metric, Nordström's scalar gravity and Einstein's 1911 value, the description
of cosmic expansion by growing masses. Its use here is to turn a vague idea
into three statements with definite truth values.

In Section 3, the relative reading is the transformation of the Ising model
that trades a field for a coupling to an extra spin, and the group of
Theorem 8 is that of the folded cube. Reading them as an ambiguity of the
division of a network into clocks is a reformulation. Theorem 11 was not found
in a literature search; it is elementary and may be folklore.

In Section 4 the rate formula is an identity, the oscillator law and the bound
were not found in a search of the literature on relational mechanics, and the
criterion for counting clocks is classical horology.

### 5.2 What the results do not do

They do not derive time, space or matter from a more fundamental structure.
They do not explain why dilation is universal, only state the condition under
which it is. They predict no effect that general relativity and quantum
mechanics do not. The founding idea, made precise, turns out to be a choice of
units.

### 5.3 What remains open

The questions that would give the programme content of its own are untouched:
the full dynamics of general relativity, the equivalence principle, the quantum
rules, the arrow of time, the dimension of space, a common limiting speed, and
a prediction that is not put in by hand.

## Addendum to the clock discussion (HRCM 0.10.32)

A reference can distinguish phases only when its physical spectrum permits
the corresponding correlations. For a clock and two resting probes with
additive Hamiltonians, stationarity requires every matrix element between
unequal total energies to vanish. Tracing out the first probe leaves a
conditional coherence on the second only if the clock contains its energy
difference. A matched phase clock and a coherent preparation realise this
condition for two different oscillations.

The distinction between exact stationarity and approximate readings matters
when the second gap changes. For the fixed preparation of D1-086, detuning
the gap by $\delta$ gives an energy spread $|\delta|/2$ and a trace distance
$|\sin(\delta t_k/2)|$ at tick $t_k$ at the preparation epoch. Later
interrogation adds an epoch-dependent phase. These results quantify how
a specified reading transfers between probes. Deriving a physical pointer remains open. The benchmark for
many-frequency decay is updated below. [Proof](../proofs/D1-086.md) and
[conditional-state calculation](../directions/d1-duration/fixed-clock/README.md).

### Research update D1-087

D1-057 remains open for an unprescribed, exactly stationary preparation. D1-087 answers only the finite additive ladder benchmark. [Study and reproduction](../directions/d1-duration/fixed-clock/decay.md).

### Research update D1-088

D1-088 answers the synthetic D1-063 design for this conservative continuous-share certificate, not the optimal attainable limit. [Study and reproduction](../directions/d1-duration/weighted-trigger/share.md).

### Research update D1-089

D1-089 excludes specified local families. The general existence question D1-077 remains open. [Study and reproduction](../proofs/D1-089.md).

### Research update D1-090

D1-090 answers the tested D1-073 composite models, not general composition. Ion extrapolation needs a calibrated effective carrier. [Study and reproduction](../directions/d1-duration/common-time/contact-pair.md).

### Research update D1-091

D1-091 answers D1-067 for the stated scalar profile: the acceleration to logarithmic clock-gradient ratio has the finite-gap factor theta cot(theta). It does not derive gravity or light bending. [Study and reproduction](../directions/d1-duration/rate-and-inertia/field.md).

### Research update D1-092

This follows D1-085 and assumes the D1-080 mapping for each separate bound. A composite pion or ion needs independent effective-carrier evidence. [Study and reproduction](../directions/d1-duration/stored-ion-rates/pion-muon.md).

### Research update ARC-105

ARC-105 answers ARC-059 within the two-parameter passive model and explicit composition envelope. Complete sample assays were not available. [Study and reproduction](../directions/d3-time-and-matter/fall-composition.md).

## References

- J. Barbour, B. Bertotti, *Mach's principle and the structure of dynamical theories*, Proc. R. Soc. A 382, 295 (1982).
- B. Bertotti, L. Iess, P. Tortora, *A test of general relativity using radio links with the Cassini spacecraft*, Nature 425, 374 (2003).
- N. Ashby, T. E. Parker, B. R. Patla, *A null test of general relativity based on a long-term comparison of atomic transition frequencies*, Nature Physics 14, 822 (2018).
- E. Castro-Ruiz, F. Giacomini, Č. Brukner, *Entanglement of quantum clocks through gravity*, PNAS 114, E2303 (2017).
- J. Cotler, G. Penington, D. Ranard, *Locality from the spectrum*, Commun. Math. Phys. 368, 1267 (2019).
- F. M. Cucchietti, J. P. Paz, W. H. Zurek, *Decoherence from spin environments*, Phys. Rev. A 72, 052113 (2005).
- R. H. Dicke, *Mach's principle and invariance under transformation of units*, Phys. Rev. 125, 2163 (1962).
- F. Giacomini, E. Castro-Ruiz, Č. Brukner, *Quantum mechanics and the covariance of physical laws in quantum reference frames*, Nat. Commun. 10, 494 (2019).
- A.-C. de la Hamette, T. D. Galley, *Quantum reference frames for general symmetry groups*, Quantum 4, 367 (2020).
- S. M. Mirafzal, *Some other algebraic properties of folded hypercubes*, Ars Combinatoria 124 (2016).
- A. Soulas, G. Franzmann, A. Di Biagio, *On the emergence of preferred structures*, arXiv:2512.07468 (2025).
- O. C. Stoica, *3D-space and the preferred basis cannot uniquely emerge from the quantum structure*, arXiv:2102.08620 (2021).
- R. M. Wald, *General Relativity*, University of Chicago Press (1984).
- C. Wetterich, *A Universe without expansion*, arXiv:1303.6878 (2013).
- M. Zych, Č. Brukner, *Quantum formulation of the Einstein equivalence principle*, Nature Physics 14, 1027 (2018).

Bibliographic details (volumes, pages) were written from memory and from
abstracts; they are to be checked against the publications before the draft is
circulated.
