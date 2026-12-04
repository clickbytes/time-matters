# Claims and evidence

Generated from the [claim registry](../registry). Use the permanent ID to link to a record.

| direction | assumed | derived | checked | reproduced | computed | reported | open | answered | refuted | withdrawn | total |
|---|---|---|---|---|---|---|---|---|---|---|---|
| core |  | 1 |  | 13 |  | 3 | 33 | 2 |  |  | 52 |
| d1 | 8 | 44 | 2 | 2 | 49 | 2 | 12 | 12 |  |  | 131 |
| d3 | 1 | 12 | 1 | 2 | 3 | 2 | 1 | 1 | 1 | 1 | 25 |
| d4 | 2 | 5 |  | 5 |  | 3 | 1 |  |  |  | 16 |
| d5 | 2 | 12 |  | 2 | 4 |  | 1 | 3 |  |  | 24 |
| all | 13 | 74 | 3 | 24 | 56 | 10 | 48 | 18 | 1 | 1 | 248 |

## CORE

### ARC-026

**One-parameter family of boosts** · theorem · derived · novelty known · since 0.5

The transformations x' = g (x - v t), t' = g (t - K v x) with g = (1 - K v^2)^(-1/2) reduce to Galilei for K = 0, preserve x^2 - t^2/K for K > 0, and compose velocities as (u + v)/(1 + K u v).

Exact symbolic check. That these are the only linear transformations compatible with homogeneity, isotropy and the relativity principle is Ignatowski's theorem; it is cited, not re-derived here.

Source · 0.5 section 4, Model C

[Record](../registry/archive.toml) · [Proof](../proofs/ARC-026.md) · [test_ignatowski_family](../tests/test_symbolic.py)

### ARC-034

**Weak-field clock relations** · computation · reproduced · novelty known · since 0.2

Compton frequencies (electron 1.24e20 Hz, proton and neutron 2.27e23 Hz), fractional shifts g dh / c^2 (1.09e-19 per mm, 1.09e-13 per km) and the clock profile exponent (v/c)^2 = 5.38e-7 for a flat rotation curve at 220 km/s.

Source · 0.1-0.2 Iterations 1 and 2; Can flat galactic rotation curves be described?

[Record](../registry/archive.toml) · [test_compton_frequency](../tests/test_reference.py) · [test_height_shift](../tests/test_reference.py) · [test_flat_rotation_exponent](../tests/test_reference.py)

### ARC-040

**Full geometry and dynamics of general relativity** · question · open · novelty unknown · since 0.3

Recover lapse, shift, spatial metric, the constraint algebra and propagating vacuum degrees of freedom from relations, with the full light deflection.

Question 17 of the matrix (ARC-077) puts this as a reversal. ARC-091 recovers the linear kinetic term of a tensor field from an assumed gauge symmetry, and ARC-088 the count of its two components; neither derives the geometry.

Source · 0.3 sections 7-9; Synthesis, open direction 11

[Record](../registry/archive.toml)

### ARC-041

**Equivalence principle, mass, charge and spin** · question · open · novelty unknown · since 0.5

Explain why inertial and gravitational mass coincide and where mass, charge and spin of persistent excitations come from.

In the D1-007 walk the mass of an excitation is the strength of the coin that binds its two directions of motion, and the rate of the processes it carries is the expectation of that coin's generator (D1-060). The strength is an input there: the question where it comes from stays open. Questions 6, 7 and 16 of the matrix (ARC-066, ARC-067, ARC-076) put it as reversals, and H6 (ARC-056) is the hypothesis of a common microscopic origin. Counting atoms or nucleons fails (ARC-103); the known conditional answer for a massless spin-2 field is ARC-085.

Source · 0.5 sections 2 and 8; 0.7 Iteration 7

[Record](../registry/archive.toml)

### ARC-042

**Quantum rules, the CHSH bound and single outcomes** · question · open · novelty unknown · since 0.5

Derive interference, the probability rule, composition of subsystems and the bound 2 sqrt 2 from independently justified rules, or state quantumness as an assumption of the branch.

Question 19 of the matrix (ARC-079) asks whether constraints on composition are the fundamental facts. Recomputed conditions of that kind: no third-order interference (ARC-089), positivity that survives composition (ARC-092), complete positivity (ARC-093), consistency of processes and of their copies (ARC-086, ARC-087). None of them derives the probability rule or single outcomes.

Source · 0.5 section 6; 0.7 Quantum mechanics: two competing branches

[Record](../registry/archive.toml)

### ARC-043

**Thermodynamic arrow of time** · question · open · novelty unknown · since 0.3

Find the mechanism of the asymmetry of records; reversible entanglement and revivals of coherence do not supply it.

Still open. D1-049 adds one negative fact: the set of states of a unitary history is the same for the history and for its reverse, so the direction of time is not a function of that set. ARC-097 adds another: records of the past do not keep the entropy of a system from falling. Question 18 of the matrix (ARC-078) puts the problem as a reversal.

Source · 0.3 section 3; 0.5 section 7

[Record](../registry/archive.toml)

### ARC-044

**A prediction not put in by hand** · question · open · novelty unknown · since 0.2

Derive a dimensionless, representation-independent prediction that distinguishes a concrete HRCM realisation from GR and quantum mechanics and could refute it.

The hand-over document of 2026-12-01 calls a formulation with such a prediction HRCM-M and states that it has not been formulated (ARC-055). None of the results of archive 0.36-0.67 is such a prediction; the source says so of each.

Source · 0.2 postulate 10; Synthesis, open direction 12

[Record](../registry/archive.toml)

### ARC-046

**A universal limiting speed** · question · open · novelty unknown · since 0.5

Explain why different kinds of excitation share the same limiting speed and full Lorentz symmetry.

Still open. ARC-030 shows that two wave sectors on one lattice have different speeds. D1-043 gives the walk form: the limiting speed of an excitation of the D1-007 walk is the cosine of its gap, so different gaps have different limiting speeds. D1-075 gives a walk that avoids this, with one limiting speed for all rest phases, and shows that the rate of a carried process still depends on the rest phase; D1-074 states what a walk would need. D1-044 uses a relativity requirement for one excitation as an assumption (D1-042) and does not explain it. Question 14 of the matrix (ARC-074) puts the problem as a reversal, and ARC-058 states it as a test: the matrix of rates of several processes under several conditions has rank one.

Source · 0.5 section 4; 0.7 Iteration 6

[Record](../registry/archive.toml)

### ARC-050

**What makes change, persistence and interaction possible, and why do processes agree?** · question · open · novelty unknown · since 0.10.24

What makes it possible for reality to contain existence, change, persistence and mutual interaction at all, and why do very different physical processes show concordant properties that can be represented by one geometry and one time?

The author's newest central question, called the transfer of possibility. It is the fourth of four levels: the original intuition that time is a property of matter, the transfer of responsibility, the common origin, the transfer of possibility. The source keeps the first three and keeps fundamental time as a control. The central question of HYPOTHESIS.md is a different sentence; replacing it changes the formulation and needs the author's approval. The second half of the question is studied model by model in ARC-058, ARC-046 and D1-047.

Source · Hand-over, sections I.8 and I.11

[Record](../registry/archive.toml)

### ARC-051

**H1: matter as a persistent configuration** · conjecture · open · novelty unknown · since 0.10.24

Objects may be autonomous, relatively persistent configurations of a deeper structure.

One of six working hypotheses, H1 to H6; the source states that they are not axioms and that the failure of one does not refute the others. Illustrated in assumed field models: the kink of archive 0.14, the self-bound configurations of ARC-081 and the stable states of ARC-095. In each of them the field, the lattice or the potential is an input. Question 9 (ARC-069) asks the same from the side of identity. Precedents are named in the source; no search is recorded.

Source · Hand-over, section I.2

[Record](../registry/archive.toml)

### ARC-052

**H2: the time of matter** · conjecture · open · novelty unknown · since 0.10.24

Temporal properties may result from the organisation of matter and of its transformations.

The founding idea. Within general relativity it has an answer: the rate of clocks can be assigned to matter (D3-002), the causal structure cannot (D3-003), and the assignment is a convention unless kinds of matter differ in scale (D3-008). In the D1-007 walk the rate of a carried process is tied to the inertia of its internal energy by an identity (D1-065). Open is a mechanism that gives every process the same rate (ARC-058, ARC-041). The author keeps H2 and H3 as equal and parallel hypotheses.

Source · Hand-over, section I.2

[Record](../registry/archive.toml)

### ARC-053

**H3: the history of matter** · conjecture · open · novelty unknown · since 0.10.24

The full nature of a process may include the structure of its history; proper time may be only one of the measures of that history.

The source keeps three variants apart: the full present state suffices; an effective memory sits in degrees of freedom that are not observed; history is an independent part of the fundamental law. The hidden-state model of archive 0.26 is Markov once the hidden variables are included, so it shows the second variant only. In the walk an unlabelled history fixes its order up to reversal and its ratios of durations (D1-049). No effect is known here that separates a fundamental history from the full state with its environment (question 10, ARC-070).

Source · Hand-over, sections I.2 and II.3 (archive 0.26-0.29)

[Record](../registry/archive.toml)

### ARC-054

**H4: geometry from relations, propagation and motion** · conjecture · open · novelty unknown · since 0.10.24

Space and spacetime may result from the organisation of relations, propagation and motion.

The results so far are negative: degree, shortest paths, the pair statistic of an order, random regular graphs and the weight of fluctuating fields do not select a geometry (ARC-027, ARC-029, ARC-090, ARC-094, ARC-098). Direction D4 is parked on the question when different probes agree on one geometry.

Source · Hand-over, section I.2

[Record](../registry/archive.toml)

### ARC-055

**H5: a common origin of matter, history, time and geometry** · conjecture · open · novelty unknown · since 0.10.24

Matter, its history, its temporal properties and the geometry of interactions may have a common origin in the rules by which physical structures exist, transform and compose.

The sentence that the author accepted as the direction of development after archive 0.60. It does not say that matter, history, time and space are one thing; they may be different effects of one organisation, as pressure and temperature are. It is not the Statement of HYPOTHESIS.md: adopting it there changes the formulation and needs the author's approval. The source separates three kinds of success: HRCM-W, a reconstruction with the predictions of standard physics; HRCM-S, one mechanism from which several laws follow; HRCM-M, predictions that differ. HRCM-M has not been formulated (ARC-044). Question 20 (ARC-080) is this hypothesis as a question, and ARC-057 a proposed setting for it.

Source · Hand-over, sections I.2 and II.1

[Record](../registry/archive.toml)

### ARC-056

**H6: gravity from the organisation of matter and fields** · conjecture · open · novelty unknown · since 0.10.24

Inertia, the active and the passive gravitational response and the temporal properties of matter may result from one common organisation of matter and fields.

Opened by the author's suggestion that gravity may be a property of matter that comes straight from atoms. Variants in the source: G1, a source in the elementary constituents; G2, in binding energy and organisation; G3, in the internal dynamics of matter and fields; G4, one mechanism for inertia, gravity and temporal properties; G5, a collective effect. The simplest forms of G1, a charge per atom or per nucleon, fail (ARC-103). G2 to G5 are open. A mechanism has to cover radiation, matter without neutral atoms, neutron stars, the exterior of black holes and waves in vacuum; D3-003 shows that the shape of the light cones cannot be assigned to matter by a change of units. The step at which the work stopped is ARC-059.

Source · Hand-over, sections I.2 and II.6 (branch HRCM-G, archive 0.66-0.67)

[Record](../registry/archive.toml)

### ARC-057

**A structure of admissible transformations behind matter, history, time, space and gravity** · question · open · novelty unknown · since 0.10.24

Is there a structure P of admissible transformations, given without a spacetime, particles or clocks, with explicit maps that recover matter, history, time, space and gravity from it?

An open branch proposed after the matrix of twenty questions. The five maps are named and not constructed. An earlier proposal split the structure into admissible configurations, processes, rules of dependence and composition, and weights or amplitudes. Binding is not defined as P; it stays an open name. The source gives the first check: whether the disappearance of an external parameter is more than a reparametrisation. For one model the repository has that check: dropping the labels of a history of the walk leaves its order up to reversal and its ratios of durations (D1-049), and replacing the succession of states by one stationary state changes no prediction (D1-054).

Source · Hand-over, sections I.9 and IV.3 (branch HRCM-P)

[Record](../registry/archive.toml)

### ARC-059

**Which couplings of the parts of an atom do free-fall tests bound?** · question · answered · novelty unknown · since 0.10.24

With the masses and compositions of the materials actually compared in free-fall experiments, and their uncertainties, which combinations of the couplings x and y of ARC-104 are bounded, how tightly, and which stay undetermined?

ARC-105 answers ARC-059 within the two-parameter passive model and explicit composition envelope. Complete sample assays were not available. The step at which the archive stopped; its steps 0.68 to 0.70 were planned and not carried out. First calculation: the matrix of the differences of f_H and f_B for the pairs of materials of published tests, its rank and its null directions. The rules of the source apply: the estimate for pure isotopes (ARC-103) is not a bound for alloys, no bound is reported without the data, and nothing about the active mass follows from the passive one. Analyses of this kind exist for dilaton couplings (Damour and Donoghue, named by the source); the search belongs to this step.

Source · Hand-over, sections II.9 and IV.3 (archive step 0.67)

[Record](../registry/archive.toml)

### ARC-061

**Does time enable change, or does change enable time?** · question · open · novelty unknown · since 0.10.24

Question 1 of the matrix. Does time make change possible, or does change make time possible? Alternative hypothesis: the possibility of transformation is fundamental and time is its measure.

Source: Jacobi's reconstruction of duration is possible and does not prove that there is no fundamental time; the rules of transformation would have to be derived without putting time in first. Repository: duration is recovered from a path (ARC-023); the labels of a history can be dropped (D1-049) and the succession of states replaced by one stationary state with the same predictions (D1-054, D1-055), so no observable of the walk decides which comes first. The succession of steps and the rule of the walk remain inputs. The question is weaker than the position that time does not exist, which the author set aside in 0.10.22 (D1-064): it asks which of the two is prior and keeps fundamental time as a control.

Source · Hand-over, section I.4, question 1

[Record](../registry/archive.toml)

### ARC-062

**Does matter exist in time, or does it have temporal properties of its own?** · question · open · novelty unknown · since 0.10.24

Question 2 of the matrix. Does matter exist in time, or does it possess its own temporal properties? Alternative hypothesis: temporal properties result from the organisation of matter.

Source: mass, phase, decay and motion are linked, but through the dynamics that the models assume; a mechanism of universality is needed. Repository: the same finding in sharper form. Within general relativity the rate of clocks can be assigned to matter and the causal structure cannot (D3-002, D3-003). In the walk the rate of a carried process equals the response of the carrier's motion to its internal energy, for any dispersion (D1-065). That every internal energy has inertia is assumed (D1-042, D1-059). The mechanism of universality is ARC-058, ARC-041 and D1-047.

Source · Hand-over, section I.4, question 2

[Record](../registry/archive.toml)

### ARC-063

**Does gravity change time, or the conditions under which matter transforms?** · question · answered · novelty unknown · since 0.10.24

Question 3 of the matrix. Does gravity change time, or the physical conditions of the transformations of matter? Alternative hypothesis: dilation is the common response of processes to their surroundings.

Answered within general relativity by D3-001, D3-002, D3-003 and D3-008. A change of units moves the whole gravitational redshift and the fall of a body at rest from the metric into a position-dependent scale of matter and changes no count of clock cycles: the two readings are one theory, as the source also concludes. The bending of light, the Sagnac effect and the curvature of empty space cannot be moved. The readings differ in observations only if kinds of matter differ in scale, and clock comparisons bound such a difference at about 3e-7 (D3-009). Why all kinds of matter share one scale is not answered: that is ARC-041 and question 16 (ARC-076).

Source · Hand-over, section I.4, question 3

[Record](../registry/archive.toml)

### ARC-064

**Is time necessary for a history to exist?** · question · open · novelty unknown · since 0.10.24

Question 4 of the matrix. Is time necessary for the existence of a history? Alternative hypothesis: the history may be fundamental and duration secondary.

Source: partial orders and formalisms of histories avoid a single global parameter; order, causality and the interval still need an explanation of their own. Repository: an unlabelled history of the walk keeps its order up to reversal and its ratios of durations unless it repeats exactly (D1-049), and one stationary state holds the decay of a moving excitation without a succession (D1-054). Recomputed from the archive: operations related only by a partial order give one operator in every allowed order (ARC-082), and consistent processes exist without a fixed order of the parties (ARC-086). None of these produces the order or the interval from something else.

Source · Hand-over, section I.4, question 4

[Record](../registry/archive.toml)

### ARC-065

**Do all processes need one time?** · question · open · novelty unknown · since 0.10.24

Question 5 of the matrix. Do all processes need one time? Alternative hypothesis: a common time results from the agreement of different processes.

Source: that the rates factorise is a criterion of agreement and not its origin, and in models with several sectors the agreement can fail. Repository: for clocks coupled through gravity, dilation is the same for all kinds of clocks exactly when the coupling is between their energies (D5-012, which answered ARC-048). For processes carried by one excitation of the walk the rate is common exactly when every internal energy enters through the gap (D1-044, D1-061, D1-065), and that is assumed. Excitations of different gaps have different limiting speeds (D1-043, D1-047), and two wave sectors on one lattice have different speeds (ARC-030). The test of the matrix of rates is ARC-058, carried out for the walk in D1-068 and D1-069: a common time holds inside one carrier under that assumption and fails between carriers of different gaps, by one term that grows with the square of the gap.

Source · Hand-over, section I.4, question 5

[Record](../registry/archive.toml)

### ARC-066

**Does matter have mass, or does its organisation generate mass?** · question · open · novelty unknown · since 0.10.24

Question 6 of the matrix. Does matter possess mass, or does its organisation generate mass? Alternative hypothesis: mass results from the energetic structure and the interactions.

Source: strong precedents exist, namely binding energy, the mass of the proton from the dynamics of quarks and gluons, and the mass of bound systems; the masses of the elementary particles are not explained. Repository: in the walk the mass of an excitation is the strength of the coin that binds its two directions of motion, and that strength is an input (D1-060, ARC-041). Archive models in which mass follows from an assumed field theory: the kink of 0.14, the self-bound configurations of ARC-081 and the field energy of ARC-101.

Source · Hand-over, section I.4, question 6

[Record](../registry/archive.toml)

### ARC-067

**Does mass cause inertia, or do both come from one structure?** · question · open · novelty unknown · since 0.10.24

Question 7 of the matrix. Does mass cause inertia, or do both result from a common structure? Alternative hypothesis: inertia is the response of a persistent configuration to a change of its motion.

Source: soliton models reproduce the relations conditionally; the symmetry and the relation between energy and momentum still have to be derived. Repository: for a process carried by an excitation, its rate and the inertia of its internal energy are two derivatives of one eigenphase, whatever the dispersion (D1-065), and internal energy without inertia would run on absolute time. The inertia of the carrier itself is not proportional to its rest phase in the walk, and the dispersion is assumed. The source gives a counterexample that belongs here: a dispersion that is homogeneous of degree one in momentum and mass keeps the link between the action and the mass response and is not Lorentz invariant (Hand-over, section III.13; reported, not recomputed).

Source · Hand-over, section I.4, question 7

[Record](../registry/archive.toml)

### ARC-068

**Does matter have a lifetime, or do the available transformations fix how long it lasts?** · question · open · novelty unknown · since 0.10.24

Question 8 of the matrix. Does matter possess a lifetime, or do the available transformations determine its persistence? Alternative hypothesis: stability and decay follow from the structure of the possible final states.

Source: spectral models show such a mechanism and agree with known physics; it is not derived from binding. Repository: in the walk the survival of an excitation at rest is fixed by the weights and positions of its spectral lines, and its survival in motion by those and by the coupling (D1-009, D1-015, D1-044). Recomputed from the archive: a level coupled to a band of masses decays for weak coupling and keeps stable states above the thresholds g^2 = 1.5 and 2.5 (ARC-095). Reported: survival from a spectrum of masses at fixed momentum, and stability that depends on the total momentum in a lattice (ARC-083). The bibliography of those archive reports is where the literature search owed for D1-008 to D1-040 should start.

Source · Hand-over, section I.4, question 8

[Record](../registry/archive.toml)

### ARC-069

**Is matter made of elements, or is it a persistent way of organising them?** · question · open · novelty unknown · since 0.10.24

Question 9 of the matrix. Does matter consist of elements, or is it a persistent way of organising them? Alternative hypothesis: the identity of an object results from the invariants of its transformations.

Source: Q-balls, solitons and defects illustrate the possibility and still assume particular fields, lattices or potentials. Repository: which degrees of freedom count as the parts is fixed by the dynamics in some cases and not in others (D5-004, D5-009; ARC-047 in general). The metastable groups of archive 0.25 show an object that is a set of microstates and not one of them (reported).

Source · Hand-over, section I.4, question 9

[Record](../registry/archive.toml)

### ARC-070

**Does the present state define matter completely?** · question · open · novelty unknown · since 0.10.24

Question 10 of the matrix. Does the present state define matter completely? Alternative hypothesis: the history may hold further physically relevant properties.

Source: effective memory exists; a fundamental memory beyond the full state with its environment has not been shown. Recomputed from the archive: the number of excitations after a change of scale depends on how the scale changed between the same two end values, while the full state stays pure and standard (ARC-100). Reported: a phase picked up around a loop is a fact about the path that no local state holds (ARC-101). Both are properties of the full state. The source proposes the test: different preparations that give the same local state, with the memory of the environment controlled. No such difference is predicted here.

Source · Hand-over, section I.4, question 10

[Record](../registry/archive.toml)

### ARC-071

**Does space enable interactions, or do interactions define space?** · question · open · novelty unknown · since 0.10.24

Question 11 of the matrix. Does space make interactions possible, or do interactions define space? Alternative hypothesis: geometry results from the organisation of physical dependences.

Source: a partial reconstruction is possible; the adjacency matrix alone fixes neither the spectrum of propagating modes, nor the topology, nor the dynamics. Repository: the same shortest path allows different responses (ARC-029), and eliminating a field gives an interaction set by the resistance distance (ARC-031). Reported: on one cube graph the choice of elementary loops changes the propagating modes and leaves the static response alone (ARC-101). Direction D4 is parked on the question when different probes agree on one geometry.

Source · Hand-over, section I.4, question 11

[Record](../registry/archive.toml)

### ARC-072

**Does distance limit interaction, or does limited interaction create distance?** · question · open · novelty unknown · since 0.10.24

Question 12 of the matrix. Does distance limit interaction, or does the limitation of interaction create distance? Alternative hypothesis: distance is an effective measure of how available an influence is.

Source: the strength of an interaction and entanglement are not by themselves measures of distance; independent probes and limits on signalling are needed. Repository: a static response of long range follows from local couplings (ARC-031; archive 0.56, reported in ARC-094), and it says nothing about how fast a change travels. Recomputed from the archive: maps that are equally admissible differ completely in what they let one party signal to another (ARC-093).

Source · Hand-over, section I.4, question 12

[Record](../registry/archive.toml)

### ARC-073

**Does space have three dimensions, or do matter and relations select them?** · question · open · novelty unknown · since 0.10.24

Question 13 of the matrix. Does space possess three dimensions, or do matter and relations select such an organisation? Alternative hypothesis: the dimension results from a mechanism that selects structures.

The reversal form of ARC-045. Source: random graphs, a preference for short cycles and Gaussian fluctuations do not select three dimensions. Repository: degree does not fix dimension (ARC-027), and rewarding short loops favours small clusters (ARC-028). Recomputed from the archive: among the 19,320 connected graphs of degree three on eight labelled vertices the weight of fluctuating fields lowers the share of the cube (ARC-098), and an order with two levels matches the pair statistic of four dimensions without containing a chain of three events (ARC-090). Reported: random graphs of degree six (ARC-094). No rule that selects three dimensions is known here.

Source · Hand-over, section I.4, question 13

[Record](../registry/archive.toml)

### ARC-074

**Does space limit the speed of propagation, or do the rules of propagation define geometry?** · question · open · novelty unknown · since 0.10.24

Question 14 of the matrix. Does space limit the speed of propagation, or do the rules of propagation define geometry? Alternative hypothesis: causal cones emerge from the dynamics of the sectors.

The reversal form of ARC-046. Source: possible in wave models; a common cone guarantees neither a common metric for matter nor universal free fall. Repository: sectors on one lattice have different speeds (ARC-030); the limiting speed of an excitation of the walk is the cosine of its gap (D1-043, D1-047); the cones are the part of gravity that cannot be assigned to matter (D3-003). Reported: a probe coupled to the current of a self-bound configuration sees a cone of its own, and sectors with one cone and different mass responses fall differently (ARC-084), which is the observable difference of D3-008.

Source · Hand-over, section I.4, question 14

[Record](../registry/archive.toml)

### ARC-075

**Is the vacuum empty space, or a separate state of a deeper structure?** · question · open · novelty unknown · since 0.10.24

Question 15 of the matrix. Is the vacuum empty space, or a separate state of a deeper structure? Alternative hypothesis: matter and vacuum are different realisations of one foundation.

Source: an open direction; waves, fields, causality and gravity would have to be recovered without ordinary atoms. Repository: nothing models a vacuum. One constraint is on record: gravitational waves and the curvature of empty space are the same in every description that moves time dilation into matter (D3-003, D3-005), so they are not properties of the matter present. Any account of gravity as a property of matter (ARC-056) has to pass this.

Source · Hand-over, section I.4, question 15

[Record](../registry/archive.toml)

### ARC-076

**Does mass cause gravity, or do both have one microscopic origin?** · question · open · novelty unknown · since 0.10.24

Question 16 of the matrix. Does mass cause gravity, or do both have a common microscopic origin? Alternative hypothesis: mass and the gravitational property result from the organisation of matter and fields.

The reversal form of ARC-041. Source: counting atoms or nucleons is not enough; the MICROSCOPE experiment requires the response to be universal to about 1e-15; the active source has to be studied separately from the passive response. Recomputed from the archive: a gravitational charge per nucleon gives a difference of 9.05e-4 between the free fall of titanium-48 and of platinum-195 (ARC-103), and a comparison of free fall bounds one combination of the couplings of the parts of an atom (ARC-104). Repository: dilation is universal exactly when the coupling is to energy (D5-012), and a difference of scale between kinds of matter is the only observable form of the founding idea (D3-008). The unfinished analysis is ARC-059.

Source · Hand-over, section I.4, question 16

[Record](../registry/archive.toml)

### ARC-077

**Does curvature cause the motion of matter, or do common rules of motion define curvature?** · question · open · novelty unknown · since 0.10.24

Question 17 of the matrix. Does curvature cause the motion of matter, or do common rules of motion define curvature? Alternative hypothesis: geometry is an effective representation of the organisation of physical histories.

The reversal form of ARC-040. Source: a conditional reconstruction is possible; the full dynamics of Einstein's equations, with lensing and waves in vacuum, is not derived. The source adds that in general relativity matter and geometry act on each other, so neither is simply the cause. Repository: a description by a single scalar is classified by the light deflection it gives (D3-004), and a variable lapse on flat space gives half of it (ARC-011). Recomputed from the archive: gauge invariance fixes the kinetic term of a symmetric tensor field and leaves two modes on the light cone (ARC-091), with the spacetime, Lorentz invariance and the gauge symmetry assumed.

Source · Hand-over, section I.4, question 17

[Record](../registry/archive.toml)

### ARC-078

**Does time set the direction of change, or does the asymmetry of change set the direction of time?** · question · open · novelty unknown · since 0.10.24

Question 18 of the matrix. Does time fix the direction of change, or does the asymmetry of change fix the direction of time? Alternative hypothesis: the arrow of time results from the organisation of the available histories.

The reversal form of ARC-043. Source: records are not enough for the local entropy to grow monotonically; boundary conditions or a justified asymmetry of the dynamics are needed. Repository: the set of states of a unitary history is the same for the history and for its reverse, so the direction is not a function of that set (D1-049). Recomputed from the archive: reversible operations lower the entropy of a system while the records of its earlier state are kept (ARC-097). Reported: a direction written into the rules of a stationary process (archive 0.24), and two opposite arrows from a condition of low entropy in the middle of a history (archive 0.28 to 0.29).

Source · Hand-over, section I.4, question 18

[Record](../registry/archive.toml)

### ARC-079

**Do the laws of physics say what must happen, or what may exist?** · question · open · novelty unknown · since 0.10.24

Question 19 of the matrix. Do the laws of physics determine what must happen, or what may exist? Alternative hypothesis: the fundamental facts are constraints on what is admissible and on how processes compose.

Related to ARC-042. Source: the consistency of one model does not guarantee the consistency of a composition, and consistency alone does not select locality or physics. Recomputed from the archive: twelve of the 256 two-party processes are consistent and each of them has an order, while a three-party process is consistent without one (ARC-086); two copies of it are inconsistent for 5,334 of 13,824 joint operations (ARC-087); a measure that is positive on every set of histories turns negative for a composed system (ARC-092); complete positivity does not fix what a map signals (ARC-093). Composition is a real constraint. No single axiom is known here that yields these conditions together with locality.

Source · Hand-over, section I.4, question 19

[Record](../registry/archive.toml)

### ARC-080

**Are matter, space and time independent foundations?** · question · open · novelty unknown · since 0.10.24

Question 20 of the matrix. Are matter, space and time independent foundations? Alternative hypothesis: all three may result from one structure of the possibilities of physical transformation.

The main integrating hypothesis of the source, undecided there and here: several independent laws would have to be recovered from one mechanism. It is H5 (ARC-055) as a question, with ARC-057 as a proposed setting. The repository has no result that derives two of the three from a common structure. Its results so far separate what can be moved between them by a change of description from what cannot, which is the organising principle of HYPOTHESIS.md.

Source · Hand-over, section I.4, question 20

[Record](../registry/archive.toml)

### ARC-081

**Self-bound configurations of a complex field** · computation · reported · novelty known · since 0.10.24

For the complex field with potential U(f) = m^2 f^2 / 2 - lambda f^4 / 4 + g f^6 / 6, m = 1, lambda = 2, g = 1.5, in one space dimension, the archive reports localised solutions f(x) exp(-i omega t) with energy below m Q for nine frequencies (E / Q from 0.853 at omega = 0.72 to 0.993 at omega = 0.98), dE/dQ = omega to 1.2e-8, a solution moving at speed 0.6 whose phase advances at 0.640037 per unit time against the expected 0.64, growth of a perturbed uniform condensate at 0.240430 against the predicted 0.240429 with seven clumps formed, and emission into a second field at the predicted power once twice the frequency exceeds the mass of that field.

Known physics: Q-balls (Coleman 1985) and the fragmentation of a condensate (Kasuya and Kawasaki 2000), both cited by the archive. Not recomputed: the numbers come from field simulations whose scripts are in the archive. The slowing of the phase of the moving solution follows from the Lorentz symmetry of the assumed field equation. A stable profile does not show that such objects form by themselves, and an energy threshold does not show that they decay at once.

Source · Archive 0.36, 0.41 and 0.46 (report 0.36-0.40 section 2, report 0.41-0.45 section 2, report 0.46-0.50)

[Record](../registry/archive.toml)

### ARC-082

**Orders allowed by a partial order of operations give one operator** · computation · reproduced · novelty known · since 0.10.24

Five operations with the relations A before C, B before D, C before D and C before E can be carried out in 7 of the 120 orders, and in 10 when the relation between C and D is dropped. If operations that the relations leave unordered act on different factors, all 7 orders give the same operator and the 3 further orders do not.

Elementary: operations on different factors commute. The counts are recomputed, and the statement about the operators is checked with gates chosen here. The archive's figures for its own gates, an operator distance of 1.47838 and a minimum fidelity of 0.94972 after the relation is dropped, are not recomputed. Commutation makes the result independent of the order chosen; it does not produce the partial order.

Source · Archive 0.37 (report 0.36-0.40 section 3)

[Record](../registry/archive.toml) · [test_orders_allowed_by_a_partial_order_give_one_operator](../tests/test_archive_checks.py)

### ARC-085

**A soft spin-2 field couples to all matter with one strength** · theorem · reported · novelty known · since 0.10.24

If a massless spin-2 field couples to two species with strengths kappa_A and kappa_B, the consistency of the amplitude for emitting a soft quantum in a scattering that exchanges momentum requires (kappa_A - kappa_B) Delta p_A = 0, so the strengths are equal.

Weinberg (1964), cited by the archive, which checks the identity numerically for one scattering. It assumes Lorentz invariance and a massless spin-2 field and derives neither. It is the known conditional answer to why gravity couples to everything alike (ARC-041).

Source · Archive 0.40 (report 0.36-0.40 section 6)

[Record](../registry/archive.toml)

### ARC-086

**Consistent classical processes with and without an order** · computation · reproduced · novelty known · since 0.10.24

A deterministic process returns to each party an input computed from the outputs of the parties, and it is consistent when this loop has exactly one solution for every choice of local operations. Of the 256 processes of two parties with one bit each, 12 are consistent: four without influence and four with influence in each direction, none with influence both ways. For three parties the process i_A = (1 - o_B) o_C, i_B = (1 - o_C) o_A, i_C = (1 - o_A) o_B is consistent for all 64 choices of local operations, although every input depends on the outputs of both other parties.

Known: Baumeler and Wolf (2016), cited by the archive. Consistency does not imply a global order of the parties once there are three of them.

Source · Archive 0.42 (report 0.41-0.45 section 3)

[Record](../registry/archive.toml) · [test_twelve_of_256_two_party_processes_are_consistent](../tests/test_archive_checks.py) · [test_three_parties_without_an_order_have_one_solution_for_every_operation](../tests/test_archive_checks.py)

### ARC-087

**Two copies of a consistent process need not be consistent** · computation · reproduced · novelty known · since 0.10.24

Take two copies of the three-party process of ARC-086 and let each party apply one of the 24 reversible maps to its pair of bits. Of the 13,824 choices, 8,490 leave exactly one solution, 2,784 none, 2,370 two, 126 three and 54 four, so 5,334 are inconsistent. All 4,096 choices that act on each copy by itself are consistent, and so are all 13,824 choices for two copies of a process with a fixed order.

That valid processes need not compose is known for quantum process matrices (Jia and Sakharwade, Phys. Rev. A 97, 032110, 2018; Guérin, Krumm, Budroni and Brukner, New J. Phys. 21, 012001, 2019). The counts for this classical process are values computed for it. Consistency of the parts is weaker than consistency of the whole, which the matrix records under question 19 (ARC-079).

Assumes [ARC-086](#arc-086)

Source · Archive 0.47 (report 0.46-0.50, section 0.47)

[Record](../registry/archive.toml) · [test_two_copies_of_a_consistent_process_need_not_be_consistent](../tests/test_archive_checks.py)

### ARC-088

**Transversality and a vanishing trace leave two tensor components** · computation · reproduced · novelty known · since 0.10.24

A symmetric tensor in three dimensions has six components. The condition k_i E_ij = 0 leaves three, and a vanishing trace as well leaves two. The transverse traceless projection P T P - P tr(P T) / 2, with P the projector across the direction of propagation, has rank two.

Textbook counting, checked numerically for random directions. Not recomputed: the archive's statement that the composite tensor of two free scalar fields has a two-particle continuum, G(t) = 1 / (80 pi^2 t^5), and no isolated massless state. A tensor structure alone gives no graviton, and the theorem of Weinberg and Witten limits composite ones under its own assumptions.

Source · Archive 0.44 and 0.59 (report 0.41-0.45 section 5, report 0.56-0.60 section 0.59)

[Record](../registry/archive.toml) · [test_transversality_leaves_three_components_and_a_vanishing_trace_two](../tests/test_archive_checks.py)

### ARC-089

**No third-order interference for a quadratic measure** · theorem · reproduced · novelty known · since 0.10.24

If the measure of a set of alternatives is the sum of a decoherence functional over the set, then mu(ABC) - mu(AB) - mu(AC) - mu(BC) + mu(A) + mu(B) + mu(C) = 0 for any three alternatives. For three paths with phases 0, 2 pi / 3 and 4 pi / 3 whose records overlap by r, the measure of the three together is (1 - r) / 3 and the records have the spectrum (1 + 2 r) / 3, (1 - r) / 3, (1 - r) / 3.

Known: Sorkin (1994), cited by the archive. The identity follows from the measure being quadratic in amplitudes, which is assumed; the probability rule is not derived (ARC-042).

Source · Archive 0.45 (report 0.41-0.45 section 6)

[Record](../registry/archive.toml) · [test_third_order_interference_vanishes_for_a_quadratic_measure](../tests/test_archive_checks.py)

### ARC-091

**Gauge invariance fixes the kinetic term of a symmetric tensor field** · theorem · reproduced · novelty known · since 0.10.24

For a symmetric tensor field h in four dimensions, the general Lorentz-invariant action that is quadratic in h and of second order in the momentum p has the four terms p^2 h_mn h^mn, (p h)_n (p h)^n, p^m p^n h_mn h and p^2 h^2, h being the trace. It is invariant under h_mn -> h_mn + p_m xi_n + p_n xi_m exactly for coefficients in the ratio 1 : -2 : 2 : -1. With these, the solutions that are not gauge directions number zero for momenta off the light cone and two on it.

Known: the massless theory of Fierz and Pauli. Exact symbolic computation. The spacetime, its dimension, Lorentz invariance, the field and the gauge symmetry are assumed, so this recovers the linear kinetic term of general relativity and not gravity (ARC-040).

Source · Archive 0.49 (report 0.46-0.50, section 0.49)

[Record](../registry/archive.toml) · [test_gauge_invariance_fixes_the_kinetic_term_of_a_tensor_field](../tests/test_archive_checks.py)

### ARC-092

**A positive measure of histories can turn negative when systems are composed** · computation · reproduced · novelty known · since 0.10.24

The functional with rows (2/25, 8/25, 0), (8/25, 2/25, 0), (0, 0, 1/5) on three histories gives a non-negative measure to each of the eight sets of histories, measure one to all three together and no third-order interference, and it is not positive semidefinite. Composed with the positive definite functional with rows (7/10, -1/5), (-1/5, 7/10) of a second system, it gives the measure -2/125 to two of the 64 sets: the first history with one alternative of the second system together with the second history with the other alternative. The product of the second functional with itself gives no negative measure.

Known: weak positivity is not preserved under composition and strong positivity is (Boës and Navascués 2017; Dowker and Wilkes 2022, cited by the archive). Exact rational arithmetic. A product of positive semidefinite functionals is positive semidefinite, so strong positivity is the condition that survives composition; it is not a reconstruction of quantum theory.

Source · Archive 0.50 (report 0.46-0.50, section 0.50)

[Record](../registry/archive.toml) · [test_a_positive_measure_can_turn_negative_when_systems_are_composed](../tests/test_archive_checks.py)

### ARC-093

**Complete positivity does not fix what a map signals** · computation · reproduced · novelty known · since 0.10.24

The map rho -> (1 - p) rho^T + p tr(rho) 1/2 on one qubit is positive for every p between 0 and 1, and its normalised Choi matrix has the eigenvalue (3 p - 2) / 4 once and (2 - p) / 4 three times, so the map is completely positive exactly for p >= 2/3. Three completely positive maps of two qubits, the identity, the swap and the preparation of a fixed Bell state, let a choice at the first qubit change the state of the second by the trace distance 0, 1 and 0.

Textbook facts (Choi 1975, cited by the archive). Whether a map stays admissible beside a bystander is a different property from locality and from the absence of signalling.

Source · Archive 0.51 (report 0.51-0.55, section 0.51)

[Record](../registry/archive.toml) · [test_transposition_with_noise_is_completely_positive_from_two_thirds](../tests/test_archive_checks.py) · [test_valid_channels_differ_in_what_they_signal](../tests/test_archive_checks.py)

### ARC-096

**An energy cost protects an imposed constraint, quadratically** · computation · reproduced · novelty known · since 0.10.24

In the toric code on a periodic 2 x 2 lattice with eight qubits, H = -U sum A_v - sum B_f - h sum Z_e, the field h does not commute with the constraints A_v = 1. In the ground state at h = 0.1 the share of violated constraints is 2.3298 %, 0.5221 %, 0.1264 %, 0.03134 % and 0.007818 % for U = 0.5, 1, 2, 4 and 8, falling as (h / U)^2 for large U.

Known: Kitaev (2003); Halimeh and Hauke (2020), cited by the archive. The form of the constraint and the lattice are put in. The energy cost protects them and does not derive them.

Source · Archive 0.54 (report 0.51-0.55, section 0.54)

[Record](../registry/archive.toml) · [test_an_energy_cost_suppresses_violations_of_a_constraint_quadratically](../tests/test_archive_checks.py)

### ARC-097

**Records do not keep local entropy from falling** · computation · reproduced · novelty known · since 0.10.24

A random bit S is copied reversibly into four record bits and then reset from one of them: the entropy of S goes 1, 1, 0 bit, that of the records 0, 1, 1, and the total stays 1. If a recorded random bit decides whether the reset happens, the entropy of S falls from 1 to 0.811278 bit while the total stays 2 and the records still fix the earlier value of S. Two record states that overlap by r in each of k fragments are told apart with the optimal probability (1 + sqrt(1 - r^(2k))) / 2: 80 % for one fragment and 99.29 % for eight at r = 0.8.

Known: the proposal of Maccone (2009) and the comment of Jennings and Rudolph, and the redundancy of records in quantum Darwinism (Zurek 2009), all cited by the archive. The clean record bits at the start are a resource of low entropy. Records make histories distinguishable and do not by themselves give an arrow of time (ARC-043).

Source · Archive 0.55 (report 0.51-0.55, section 0.55)

[Record](../registry/archive.toml) · [test_records_do_not_keep_local_entropy_from_falling](../tests/test_archive_checks.py) · [test_more_records_make_two_histories_easier_to_tell_apart](../tests/test_archive_checks.py)

### ARC-099

**Ground states of square ice** · computation · reproduced · novelty known · since 0.10.24

Arrows on the bonds of a periodic L x L square lattice with the energy J sum Q_v^2 / 2, Q_v being the number of arrows that leave a vertex minus the number that enter it, have 18, 148, 2,970, 143,224 and 16,448,400 ground states with Q_v = 0 everywhere for L = 2 to 6.

A known model (square ice; the archive cites Henley 2010). Recomputed with a transfer matrix. The constraint Q_v = 0 has the form of Gauss's law and is imposed through the energy, as in ARC-096. Not recomputed: the thermal shares of the constrained sector, and the cost 4 J of a pair of defects at separations up to eleven.

Source · Archive 0.59 (report 0.56-0.60, section 0.59)

[Record](../registry/archive.toml) · [test_ground_states_of_square_ice](../tests/test_archive_checks.py)

### ARC-100

**Excitations created by a changing scale depend on its history** · computation · reproduced · novelty known · since 0.10.24

For a mode with k = m = 1 of a conformally coupled field whose squared scale factor rises from 1 to 4 as 5/2 + (3/2) tanh(eta / T), the number of created excitations is sinh^2(pi T (w_out - w_in) / 2) / (sinh(pi T w_in) sinh(pi T w_out)) with w_in = sqrt 2 and w_out = sqrt 5: 0.04792882, 0.02836042, 0.00626146, 0.00011823 and 1.892e-8 for T = 0.1, 0.25, 0.5, 1 and 2. A massless mode creates none. Two sudden changes of the scale factor, from 1 to 2 and back, separated by a time W leave 4 n (n + 1) sin^2(w_out W) excitations with n = (w_out - w_in)^2 / (4 w_in w_out), at most 9/40.

Known: the solvable expansion that the archive calls the classical example of Birrell and Davies. The closed form is checked against a numerical integration of the mode equation. The scale factor is prescribed, so there is no back-reaction. The same end values of the scale with different histories give different numbers while the state of the field stays pure: a dependence on history that the full state accounts for (question 10, ARC-070).

Source · Archive 0.60 (report 0.56-0.60, section 0.60)

[Record](../registry/archive.toml) · [test_created_excitations_depend_on_how_the_scale_changed](../tests/test_archive_checks.py) · [test_two_sudden_changes_leave_a_number_set_by_the_waiting_phase](../tests/test_archive_checks.py)

### ARC-101

**Matter coupled to its own gauge field** · computation · reported · novelty known · since 0.10.24

For the complex field of ARC-081 in three dimensions coupled to a U(1) gauge field with charge e, the archive reports spherical solutions of charge Q = 125 whose energy per charge rises from 0.953249 at e = 0 to 1.009995 at e = 0.20 and crosses 1 at e = 0.180753, with dE/dQ = omega to 3e-9 and dE/d(e^2) at fixed Q equal to the field energy over e^2. On a lattice of 24^3 sites two configurations of opposite charge exchange energy with the field at a relative energy error below 4.58e-6, with Gauss's law kept to rounding. On the cube graph the number of propagating modes is 0, 4, 5 and 5 when 0, 4, 5 and 6 faces count as elementary loops, with the static response unchanged. The phase exp(i e times the integral of A around a loop) is unchanged by 100 random gauge transformations to 7.2e-16.

Known: gauged Q-balls (Lee and others 1989; Gulamov, Nugaev and Smolyakov 2014), lattice gauge theory and the phase of Aharonov and Bohm, cited by the archive. Not recomputed: these are boundary-value problems and lattice dynamics, and the archive notes that convergence in space was not checked. With growing charge the local phase frequency falls and the global one rises, in flat spacetime: a change of the rate of a process that is not time dilation. The gauge field has spin one and is not gravity; neutral configurations have no electric monopole and still gravitate.

Assumes [ARC-081](#arc-081)

Source · Archive 0.61-0.64 (report 0.61-0.65); Hand-over, section III.11

[Record](../registry/archive.toml)

## D1

### ARC-003

**Configuration space with metric, potential and energy** · assumption · assumed · novelty known · since 0.5

Timeless mechanics starts from a configuration space with a positive kinetic metric, a potential V and a fixed total energy E; only the order of configurations along a path is given.

Source · 0.5 section 2, Model A; 0.7 Iteration 2

[Record](../registry/archive.toml)

### ARC-023

**Duration reconstructed from a path** · theorem · derived · novelty known · since 0.5

Jacobi's principle contains no time variable, yet dt = dl / sqrt(2(E - V)) recovers the oscillator period 2 pi sqrt(m/k), and the result does not depend on how the path is labelled.

The oscillator period is an exact symbolic check; independence of the labelling is checked numerically.

Assumes [ARC-003](#arc-003)

Source · 0.5 section 2, Model A

[Record](../registry/archive.toml) · [Proof](../proofs/ARC-023.md) · [test_oscillator_period_without_a_time_variable](../tests/test_jacobi.py) · [test_jacobi_time_ignores_how_the_path_is_labelled](../tests/test_jacobi.py) · [test_jacobi_quarter_period_of_oscillator](../tests/test_symbolic.py)

### ARC-024

**Coupled state and binding share one dynamics** · computation · reproduced · novelty reformulation · since 0.7

In the pair x, b with V = K/2 (b - b0)^2 + 2 kappa b x^2 + mu omega0^2 x^2, the state changes the binding and the binding changes the frequency of the state; the reported run (E = 0.1345, b in 0.77012-0.81708, max deviation 0.08223) is reproduced and Jacobi time is recovered from the path to about 2e-11.

Recovered initial data: x = 0.3, x' = 0.2, b = b0, b' = 0, horizon T = 40.

Assumes [ARC-003](#arc-003)

Source · 0.7 Iteration 3

[Record](../registry/archive.toml) · [test_reported_run](../tests/test_jacobi.py) · [test_time_is_recovered_from_the_path_alone](../tests/test_jacobi.py) · [test_binding_pair_equations_of_motion](../tests/test_symbolic.py)

### ARC-058

**Common time as rank one of the matrix of rates** · question · answered · novelty unknown · since 0.10.24

Let R_ij be the rate of process i under condition j. The processes share a common time exactly when R_ij = a_i b_j, that is when the matrix has rank one and every cross ratio R_ij R_kl / (R_il R_kj) equals one. In which models of the programme does this hold, and what breaks it?

Answered for the D1-007 walk and its Dirac control by D1-068 and D1-069, and for clocks coupled through gravity by D5-012. Processes carried by one excitation share a common time exactly when they have the same share of internal energy without inertia: the minors of the matrix of rates are (b_i - b_k)(D_l - D_j), as the first calculation suggested. Carriers of different gaps do not share one: their squared rates are (1 - v_j^2) - v_j^2 tan(theta_i)^2, a matrix of rank two. The Dirac control has rank one in both cases, because Lorentz invariance is built into it. In clock networks dilation is universal exactly for a coupling between energies (D5-012). The source states the limits of the test: rank one does not say whether the common factor is geometric, material or relational; a higher rank does not by itself violate relativity; one process alone always passes. As a criterion it is the null test of metrology. No model of the programme explains a common time: it is assumed (D1-059) or built in. A second coin gives all rest phases one limiting speed and still no common time (D1-075); a common time for all rest phases is a developable dispersion (D1-074). Open: a strictly local walk with such a dispersion (D1-077), the gap of a composite (D1-073), and what finite counts establish (D1-063).

Source · Hand-over, section I.7

[Record](../registry/archive.toml)

### ARC-083

**Decay and persistence from one spectrum** · computation · reported · novelty known · since 0.10.24

The survival amplitude of an unstable state at fixed momentum p is the transform of its distribution of masses, A_p(t) = integral of d(m) exp(-i t sqrt(m^2 + p^2)) dm. For a distribution with rest survival 1 / (1 + (s tau)^2)^2 and p = 0.75 the archive reports deviations from the rest curve stretched by the nominal Lorentz factor between 0.36 % and 44 %, growing with the width s. For a level coupled to a chain it reports decay rates 0.019456, 0.078946 and 0.336393 against the golden-rule values 0.019365, 0.077460 and 0.309839 at couplings 0.1, 0.2 and 0.4, and two bound states with a late mean survival of 6.42 % at coupling 1.6. In a two-channel lattice model the share of bound states rises from 0.42 % to 94.2 % as the total quasi-momentum goes from 0 to 0.9 pi.

Known: Giacosa (2018), Longhi (2006), Nygaard, Piil and Mølmer (2008), cited by the archive. Not recomputed. The deviations are not a violation of special relativity: components of different mass have different velocities at one momentum. This is the subject that D1-008 to D1-040 study in a walk, and those claims have no recorded literature search; the bibliography of these reports is where that search should start. ARC-095 recomputes the related thresholds of archive 0.53.

Source · Archive 0.38 and 0.58 (report 0.36-0.40 section 4, report 0.56-0.60 section 0.58)

[Record](../registry/archive.toml)

### ARC-095

**A level coupled to a band of masses: decay, then stable states** · computation · reproduced · novelty known · since 0.10.24

A level of mass 3.5 coupled with strength g to the end of a chain whose masses fill the band from 2 to 6 has no eigenstate outside the band for g^2 < 1.5, one below it for 1.5 < g^2 < 2.5 and a second above it for g^2 > 2.5. For g = 0.2, 0.5, 1.4 and 1.8 the number of such states is 0, 0, 1 and 2, and they carry 0, 0, 23.16 % and 55.36 % of the level.

Known: the models of Friedrichs and Lee and of Fano and Anderson. The thresholds follow from the Green function at the end of the chain, which is -1 at the lower edge of the band and 1 at the upper one: a state splits off below when 2 - 3.5 + g^2 > 0 and above when 6 - 3.5 - g^2 < 0. Stronger coupling therefore makes part of the state permanent and does not only speed the decay. Not recomputed: the archive's ratios 0.800012 and 0.800602 of the width at momentum 0.75 times the mass to the width at rest, against 0.8 for a narrow line. The energy sqrt(M^2 + p^2) is assumed there.

Source · Archive 0.53 (report 0.51-0.55, section 0.53)

[Record](../registry/archive.toml) · [test_coupling_to_a_band_of_masses_creates_stable_states](../tests/test_archive_checks.py) · [test_thresholds_of_the_stable_states](../tests/test_archive_checks.py)

### ARC-102

**Duration from the path of matter and field, with gauge directions removed** · computation · reported · novelty reformulation · since 0.10.24

For the lattice model of ARC-101, Jacobi's duration dt = |P dY| / sqrt(2 (E_0 - V(Y))), with Y the configuration of matter and field and P the projection that removes changes along gauge orbits, recovers a run of duration 12 as 11.999665913, 11.999915510 and 11.999978817 for the steps 0.08, 0.04 and 0.02.

Not recomputed. The construction of ARC-023 and ARC-024 extended to a gauge theory. The history was generated by ordinary dynamics with a time variable, and the metric on configurations and the energy are assumed, so a global parameter is recovered and not a local proper time. The error falls by about four when the step is halved.

Assumes [ARC-101](#arc-101)

Source · Archive 0.65 (report 0.61-0.65)

[Record](../registry/archive.toml)

### D1-001

**Rate of a subsystem clock** · theorem · derived · novelty reformulation · since 0.8.3

A subsystem that reads a duration from its own path by Jacobi's formula, with its own potential and a fixed nominal energy E0, runs at the rate (1 + (E0 - E)/T)^(-1/2) relative to the Jacobi time of the whole, where T is its kinetic energy and E its true energy. The rate is 1 + (E - E0)/(2T) up to less than 0.66 ((E - E0)/T)^2 when |E - E0| <= T/2. The reading does not exist where the subsystem's potential reaches E0.

An identity that follows directly from the definitions. It replaces the original conjecture of D1, which was its first-order form.

Assumes [ARC-003](#arc-003)

Source · Review session of 2026-12-01

[Record](../registry/d1.toml) · [Proof](../proofs/D1-001.md) · [test_rate_identity_on_the_coupled_pair](../tests/test_subclocks.py) · [test_subsystem_reading_fails_near_turning_points_of_the_pair](../tests/test_subclocks.py)

### D1-002

**An oscillator is a square-root clock** · theorem · derived · novelty new · since 0.8.3

A harmonic oscillator that reads its own Jacobi time with a nominal energy (1 + eps) times its true energy, eps >= 0, undercounts each period by the fraction (2/pi) arctan(sqrt(eps)), which is (2/pi) sqrt(eps) to leading order. A body in free motion undercounts by 1 - (1 + eps)^(-1/2), which is eps/2 to leading order. For eps < 0 the oscillator's reading does not exist near its turning points.

Concerns the reading of duration from the length of the path, not the counting of periods; the period of a harmonic oscillator does not depend on its energy. Literature search of 2026-12-01 (relational mechanics and ephemeris time: Barbour; Anderson, arXiv:1209.1266 and gr-qc/0511068): the question of which clocks are good is discussed there in words, and this formula was not found. It is an elementary integral and may exist elsewhere.

Assumes [ARC-003](#arc-003), [D1-001](#d1-001)

Source · Review session of 2026-12-01

[Record](../registry/d1.toml) · [Proof](../proofs/D1-002.md) · [test_oscillator_clock_loses_the_square_root_of_the_mismatch](../tests/test_subclocks.py) · [test_clock_in_free_motion_loses_half_the_mismatch](../tests/test_subclocks.py) · [test_square_root_clock_is_far_worse_for_small_mismatch](../tests/test_subclocks.py) · [test_reading_is_undefined_when_the_energy_is_underestimated](../tests/test_subclocks.py)

### D1-003

**Which subsystems are good clocks** · question · answered · novelty unknown · since 0.8.3

Find a condition on a subsystem and on its way of reading time (length of its path, or count of its periods) under which its duration agrees with the Jacobi time of the whole to first order in the energy it exchanges with the rest, with an explicit bound.

Answered in 0.9.4 by D1-004 and D1-005, with D1-006 as an example. Read from the length of its path, a subsystem is a good clock when its kinetic energy stays away from zero and its energy exchange is small compared with it. Read by counting periods, it is a good clock when its period is insensitive to its energy. The two readings rank clocks differently.

Assumes [D1-001](#d1-001)

Source · Review session of 2026-12-01

[Record](../registry/d1.toml)

### D1-004

**A clock read from the length of its path: when it is good** · theorem · derived · novelty new · since 0.9.4

If the kinetic energy of a subsystem stays above T_min and its energy stays within dE <= T_min / 2 of the nominal value, the duration it reads from the length of its path differs from the true one by at most [dE / (2 T_min) + 0.66 (dE / T_min)^2] t. The first term is attained by free motion and cannot be improved.

A direct corollary of D1-001. Not found in the literature search recorded at D1-002; elementary.

Assumes [D1-001](#d1-001), [D1-002](#d1-002)

Source · D1 task 2

[Record](../registry/d1.toml) · [Proof](../proofs/D1-004.md) · [test_path_length_bound_holds_for_free_motion](../tests/test_good_clocks.py) · [test_path_length_bound_is_sharp_to_first_order](../tests/test_good_clocks.py) · [test_path_length_bound_needs_kinetic_energy_away_from_zero](../tests/test_good_clocks.py) · [test_path_length_bound_on_the_coupled_pair](../tests/test_good_clocks.py)

### D1-005

**A clock that counts its periods: when it is good** · theorem · derived · novelty known · since 0.9.4

A periodic subsystem that counts its periods and credits each with the nominal period runs at the rate P(E0) / P(E), which is 1 - (d ln P / dE)(E - E0) to first order. A harmonic oscillator is exact at every energy; a body moving freely round a ring reads the same as from the length of its path; a pendulum has d ln P / dE = 1 / (8 omega0^2) at small energy.

Isochronism as the criterion for a good pendulum clock is classical horology. Recorded because it completes the answer to D1-003.

Assumes [ARC-003](#arc-003)

Source · D1 task 2

[Record](../registry/d1.toml) · [Proof](../proofs/D1-005.md) · [test_harmonic_oscillator_counts_periods_correctly_at_any_energy](../tests/test_good_clocks.py) · [test_rotor_reads_the_same_either_way](../tests/test_good_clocks.py) · [test_pendulum_is_not_isochronous](../tests/test_good_clocks.py)

### D1-006

**The coupled pair as a clock, read both ways** · computation · computed · novelty new · since 0.9.4

In the coupled pair of ARC-024 over a duration of 400, the state subsystem counting its periods and crediting each with the period at the nominal binding runs slow by 0.57 %. Read from the length of its path with its initial energy, it has no reading on about 1.3 % of the trajectory. The counting clock is slow although the oscillator is harmonic, because the binding weakens when the oscillator is far out and so lengthens the period; the mean binding alone accounts for about half of the effect.

A property of this model, of no interest outside it: it shows that isochronism protects a counting clock against changes of its energy, but not against changes of its potential caused by the rest.

Assumes [ARC-024](#arc-024), [D1-005](#d1-005)

Source · D1 task 3

[Record](../registry/d1.toml) · [test_coupled_pair_counted_periods_run_slow](../tests/test_good_clocks.py) · [test_subsystem_reading_fails_near_turning_points_of_the_pair](../tests/test_subclocks.py)

### D1-007

**Phase and survival experiment** · assumption · assumed · novelty reformulation · since 0.10.1

Prepare a direction spinor and one parent state s. Apply a translation-invariant unitary walk with internal generator G, either inside the gap rotation (A) or as a separate unitary per step (B). Project onto the parent once at readout and sum over direction. The star instance has one zero-energy parent coupled equally to product levels in a symmetric flat band.

[Record](../registry/d1.toml) · [Study](../directions/d1-duration/phase-survival/README.md)

### D1-008

**When does the phase rate predict survival in motion?** · question · answered · novelty unknown · since 0.10.1

Do rest survival and stable propagation fix moving survival? Under which coupling and spectral conditions does the phase prediction extend through the first half-survival time?

D1-009 supplies a counterexample to identifiability. D1-010 bounds the full curve in A. D1-011 establishes the lifetime limit for a flat star bath and exhibits a failure when the bath is held fixed.

Assumes [D1-007](#d1-007)

[Record](../registry/d1.toml)

### D1-009

**Two unitary extensions agree at rest and separate after two steps** · theorem · derived · novelty unknown · since 0.10.1

Both models have identical uncoupled propagation and rest survival at every step. At step two A gives cos(k)^2 P0(2) + sin(k)^2, whereas B gives P0(2).

Assumes [D1-007](#d1-007)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-009.md) · [test_parent_detector_against_full_unitaries](../tests/test_survival.py)

### D1-010

**Finite-time bound for survival inferred from phase** · theorem · derived · novelty unknown · since 0.10.1

For the gap-coupled walk, the probability error of P0(nD) is bounded by the spectral average in the proof. At fixed nonzero momentum and spectral support within h of the central gap, it is O(h) uniformly on n <= C/h. The result extends by averaging to the stated position-inclusive packet detector.

Assumes [D1-007](#d1-007), [D1-009](#d1-009)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-010.md) · [test_finite_time_certificate_and_narrow_band](../tests/test_survival.py)

### D1-011

**Weak-coupling limit through the first half-survival time** · theorem · derived · novelty unknown · since 0.10.1

For the gap-coupled flat star, the moving-to-rest half-survival ratio tends to the reciprocal free-phase derivative at fixed momentum when level spacing divided by the resonance scale vanishes. The independent channel has ratio one. At fixed even level count sufficiently weak coupling precludes a rest half-crossing.

Assumes [D1-007](#d1-007), [D1-009](#d1-009), [D1-010](#d1-010)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-011.md) · [test_weak_coupling_on_lifetime_scale_and_fixed_bath_obstruction](../tests/test_survival.py)

### D1-012

**Finite-width phase and survival comparisons** · computation · computed · novelty unknown · since 0.10.1

For the 22 specified finite runs the maximum absolute walk-to-phase curve discrepancy stays below 0.00434. At k=0.28, 320 products and g=0.014 the walk, phase prediction and matched Dirac control give half-survival ratios of 1.39973, 1.39528 and 1.37211.

Assumes [D1-007](#d1-007), [D1-010](#d1-010)

[Record](../registry/d1.toml) · [test_reproduce_all_saved_rows](../tests/test_survival.py) · [Study](../directions/d1-duration/phase-survival/results.csv)

### D1-013

**An independent criterion for coupling the product channel to motion** · question · answered · novelty unknown · since 0.10.1

Can an independently measurable property of the product sector distinguish gap coupling from step-independent internal evolution before observing moving-parent survival?

D1-014 distinguishes the two D1-007 couplings by a resolved beat. D1-015 identifies sufficient rest data for parent prediction and an exact ambiguity when mode differences coincide. Dense spectra at finite resolution remain open in D1-017.

Assumes [D1-007](#d1-007), [D1-009](#d1-009)

[Record](../registry/d1.toml)

### D1-014

**Contraction of a resolved spectral spacing selects the coupling** · theorem · derived · novelty unknown · since 0.10.2

For two labelled internal modes with rest angles in (0,pi/2) on the same branch at 0<abs(k)<pi/2, the positive gap-coupled spacing is smaller than cos(k) times the rest spacing. Independent coupling preserves the rest spacing. Common phase offsets cancel.

Assumes [D1-007](#d1-007)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-014.md) · [test_beat_from_eigenvalue_ratios_with_common_phase](../tests/test_spectroscopy.py) · [test_finite_resolution_accepts_both_or_neither_when_appropriate](../tests/test_spectroscopy.py)

### D1-015

**Parent weights from rest survival and their ambiguity at repeated gaps** · theorem · derived · novelty unknown · since 0.10.2

For m>=3 known modes with positive weights and distinct pair-difference cosines different from one, 1+m(m-1)/2 exact consecutive rest samples starting at zero fix all parent weights. At three equally spaced shifts two parents can have the same lines and full rest curve, with gap-coupled moving survival differing by 1/18 at step three.

Assumes [D1-007](#d1-007)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-015.md) · [test_known_support_recovers_parent_then_predicts_unseen_steps](../tests/test_spectroscopy.py) · [test_reflected_parent_exact_counterexample](../tests/test_spectroscopy.py)

### D1-016

**Synthetic selection and held-out moving survival** · computation · computed · novelty unknown · since 0.10.2

Eight ideal four-mode runs select the generating coupling using resolved spacings. Rest-inferred weights predict 48 held-out steps per run to absolute probability error below 1e-12. Using the alternative coupling gives a maximum error above 0.08 in every run.

Assumes [D1-007](#d1-007), [D1-014](#d1-014), [D1-015](#d1-015)

[Record](../registry/d1.toml) · [test_reproduce_mode_selection_and_held_out_probabilities](../tests/test_spectroscopy.py) · [Study](../directions/d1-duration/mode-spectroscopy/results.csv)

### D1-017

**Survival inference with unresolved modes** · question · open · novelty unknown · since 0.10.2

For finite spectral resolution and a finite rest observation window, how large is the range of moving survival curves consistent with calibration in a dense product spectrum, through the first half-survival time?

D1-018 and D1-020 treat narrow support and tails. D1-022 to D1-024 bound benchmark ambiguity, certify an upper crossing and cost a finite-count calibration. D1-025 to D1-027 constrain the same seven-band diameter to 1 through 127 steps. D1-028 explains alternating saturation. D1-029 exhibits a 12-step separation for the distinct finite-count record. D1-030 evaluates one moving readout across all 63 count-compatible candidates. D1-031 compares the two fixed designs on independent calibration records. D1-032 tests joint counts at fixed cost. D1-033 finds a calibration that excludes the true off-grid crossing. D1-034 and D1-035 enclose the continuous deformation family for seed 11026. Transfer of the enclosure and readout systematics remain open.

Assumes [D1-010](#d1-010), [D1-011](#d1-011), [D1-014](#d1-014), [D1-015](#d1-015)

[Record](../registry/d1.toml)

### D1-018

**Moving survival envelope from unresolved rest samples** · theorem · derived · novelty unknown · since 0.10.3

For gap coupling and support within h of the central angle, consecutive rest readings with error epsilon yield a pointwise probability interval of radius epsilon + h^2 r(1-r) + 2h/abs(sin k) + n h^2/abs(tan k), within the calibrated window. Its crossings enclose the first half-survival time when both exist.

Assumes [D1-007](#d1-007), [D1-010](#d1-010)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-018.md) · [test_unresolved_spectra_and_bounded_readout_errors](../tests/test_survival_interval.py) · [test_rest_and_window_boundary](../tests/test_survival_interval.py)

### D1-019

**Half-survival interval in a single unresolved bin** · computation · computed · novelty unknown · since 0.10.3

For the specified 301-level uniform spectrum, alternating rest errors and momentum 0.45, the certified first crossing interval is 496 to 572 steps, and the directly computed crossing is 532.

Assumes [D1-018](#d1-018)

[Record](../registry/d1.toml) · [test_unresolved_spectra_and_bounded_readout_errors](../tests/test_survival_interval.py) · [Study](../directions/d1-duration/unresolved-survival.md)

### D1-020

**Survival certificates with bounded tail weight** · theorem · derived · novelty unknown · since 0.10.4

For gap coupling the unresolved finite-data survival interval extends to spectra with at most eta weight outside the calibrated bin. Tail propagation adds at most 4 eta and interpolation adds at most 2 eta (2-eta). For a dense weak flat star, h=a^beta with 1/2<beta<1 permits vanishing structural error through times O(1/a) with vanishing tail caps.

Assumes [D1-010](#d1-010), [D1-011](#d1-011), [D1-018](#d1-018)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-020.md) · [test_far_tail_and_real_rest_samples](../tests/test_survival_tail.py)

### D1-021

**Tail-calibrated flat-star crossing experiment** · computation · computed · novelty unknown · since 0.10.4

In the specified 1024-level star at g=0.003, tail cap 0.027 gives crossing bounds 3416 and 10476 around direct step 5644. At g=0.014 the upper envelope does not cross by step 623 although the direct curve crosses at 266.

Assumes [D1-020](#d1-020)

[Record](../registry/d1.toml) · [test_star_crossing_certificates](../tests/test_survival_tail.py) · [Study](../directions/d1-duration/spectral-tails.md)

### D1-022

**Translated preparations with the same rest calibration** · computation · computed · novelty unknown · since 0.10.5

Translations of the 1024-level moderate-coupling benchmark by +/-0.002 preserve all rest probabilities and obey the same 0.068 tail cap, with first crossings at 265 and 268. For a separate two-line pair one crosses at 521 and the other stays above half through 623.

Assumes [D1-007](#d1-007), [D1-021](#d1-021)

[Record](../registry/d1.toml) · [test_ambiguity_multiband_and_finite_counts](../tests/test_survival_bands.py) · [Study](../directions/d1-duration/finite-counts/README.md)

### D1-023

**Multiband enclosure with an optional centred phase remainder** · theorem · derived · novelty unknown · since 0.10.5

Cumulative tail caps bound the average fibre error by summation of its radial increments. Centring the convex phase remainder changes neither the reference return norm nor the required data. Squaring amplitude intervals gives simultaneous moving survival bounds when the calibration bounds hold simultaneously.

Assumes [D1-010](#d1-010), [D1-018](#d1-018), [D1-020](#d1-020)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-023.md) · [test_band_enclosures_hold_for_asymmetric_spectra](../tests/test_survival_bands.py)

### D1-024

**Finite-count design for the 266-step crossing** · computation · computed · novelty unknown · since 0.10.5

The original calibration yields crossing bounds 101 to 592. Seven radial bands at the same per-reading precision yield 194 to 381. A benchmark design with 10,810,000 independent preparations suffices for width at most 250 steps at 95 percent simultaneous confidence under the stated assumptions.

Assumes [D1-021](#d1-021), [D1-023](#d1-023)

[Record](../registry/d1.toml) · [test_ambiguity_multiband_and_finite_counts](../tests/test_survival_bands.py) · [Study](../directions/d1-duration/finite-counts/README.md)

### D1-025

**One-step ambiguity under the full seven-band observation** · computation · computed · novelty unknown · since 0.10.6

Opposite translations of 0.00005 preserve every rest probability and all six rounded tail observations of the benchmark. Their moving crossings are 267 and 266.

Assumes [D1-022](#d1-022), [D1-024](#d1-024)

[Record](../registry/d1.toml) · [test_pair_benchmark](../tests/test_survival_kernel.py) · [Study](../directions/d1-duration/pair-certificate/README.md)

### D1-026

**Continuous pair-kernel enclosure from rest and radial observations** · theorem · derived · novelty unknown · since 0.10.6

Signed moving survival is bounded by the expectation of a rest-cosine and tail majorant plus a shell-weighted continuous interpolation correction.

Assumes [D1-007](#d1-007), [D1-023](#d1-023)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-026.md) · [test_pair_bounds_at_edges_and_between_nodes](../tests/test_survival_kernel.py)

### D1-027

**Tighter bounds and count design under the seven-band calibration** · computation · computed · novelty unknown · since 0.10.6

The fixed-data interval is 220 to 347. At 5205000 independent preparations the benchmark design gives width at most 240 with probability at least 0.95.

Assumes [D1-024](#d1-024), [D1-026](#d1-026)

[Record](../registry/d1.toml) · [test_pair_benchmark](../tests/test_survival_kernel.py) · [Study](../directions/d1-duration/pair-certificate/README.md)

### D1-028

**Rest probabilities under alternating saturated errors** · theorem · derived · novelty unknown · since 0.10.7

For shifts in [-H,H] with H at most pi/2, an alternating saturated rest record bounds each compatible rest displacement at position j in a block of L+1 by 2(2 sin H)^L divided by binomial(L,j).

Assumes [D1-007](#d1-007)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-028.md) · [test_difference_multiplier](../tests/test_spectral_witnesses.py)

### D1-029

**Two count-compatible spectra separated by twelve moving steps** · computation · computed · novelty unknown · since 0.10.7

In the seeded D1-027 count record two positive spectra pass all rest and tail intervals with first crossings at 259 and 271. A step-265 readout with 26249 independent preparations suffices to discriminate these two simple hypotheses at error at most 5 percent each.

Assumes [D1-007](#d1-007), [D1-024](#d1-024), [D1-027](#d1-027)

[Record](../registry/d1.toml) · [test_spectral_witness_search](../tests/test_spectral_witnesses.py) · [Study](../directions/d1-duration/spectral-witnesses/README.md)

### D1-030

**Moving-readout resolution across the finite candidate family** · computation · computed · novelty unknown · since 0.10.9

For all 63 D1-029 candidates and 26249 independent moving trials, an equal-tail 95 percent acceptance rule yields a nonempty crossing interval of width at most six at step 265 with worst-case probability 0.0956 and median 0.3433. Among steps 0 through 623, step 538 maximises the worst case at 0.2878.

Assumes [D1-007](#d1-007), [D1-027](#d1-027), [D1-029](#d1-029)

[Record](../registry/d1.toml) · [test_count_partition_against_individual_outcomes](../tests/test_moving_readout.py) · [test_full_family_and_saved_results](../tests/test_moving_readout.py) · [Study](../directions/d1-duration/moving-readout/README.md)

### D1-031

**Transfer of the moving readout across calibration records** · computation · computed · novelty unknown · since 0.10.10

At fixed budget and nominal generator, step 538 improves worst-case six-step resolution over step 265 on 67 of 100 independent calibration seeds, with zero ties and median paired gain 2.56 percentage points.

Assumes [D1-027](#d1-027), [D1-029](#d1-029), [D1-030](#d1-030)

[Record](../registry/d1.toml) · [test_transfer_and_discovery_control](../tests/test_calibration_transfer.py) · [Study](../directions/d1-duration/calibration-transfer/README.md)

### D1-032

**Joint moving counts at two steps versus a calibration-selected single step** · computation · computed · novelty unknown · since 0.10.11

Splitting 26249 independent trials between steps 265 and 538 with a rectangular joint acceptance rule improves worst-case width-six success on 53 of 100 fresh calibration records, with no ties. The exact 95 percent interval on win frequency includes one half.

Assumes [D1-029](#d1-029), [D1-030](#d1-030), [D1-031](#d1-031)

[Record](../registry/d1.toml) · [test_joint_inversion_against_individual_counts](../tests/test_split_readout.py) · [test_split_against_calibration_selected_step](../tests/test_split_readout.py) · [Study](../directions/d1-duration/split-readout/README.md)

### D1-033

**End-to-end crossing coverage between inference grid points** · computation · computed · novelty unknown · since 0.10.12

At six specified off-grid sources with 30 calibrations each, mean crossing coverage is 90.50 percent versus 96.33 percent at matched grid controls. For seed 11026 the true spectrum passes calibration and crosses at 318, while all six accepted grid candidates cross between 320 and 328.

Assumes [D1-029](#d1-029), [D1-030](#d1-030), [D1-032](#d1-032)

[Record](../registry/d1.toml) · [test_calibration_excludes_crossing_despite_compatible_source](../tests/test_off_grid.py) · [test_saved_controlled_comparison](../tests/test_off_grid.py) · [Study](../directions/d1-duration/off-grid/README.md)

### D1-034

**Survival bounds throughout a continuous spectral deformation cell** · theorem · derived · novelty unknown · since 0.10.13

For shell-preserving warp affine within a cell and normalised affine tilt weights, rest and gap-walk survival are enclosed by corner extrema with a second-order warp interpolation error and a one-sided tilt mixing correction. Tail extrema occur at tilt endpoints.

Assumes [D1-007](#d1-007), [D1-029](#d1-029)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-034.md) · [test_continuous_cells_enclose_interiors](../tests/test_continuous_cells.py)

### D1-035

**Attained continuous-family crossing bounds for calibration 11026** · computation · computed · novelty unknown · since 0.10.13

Continuous cell enclosure yields crossings bounded by 316 and 328 with both endpoints witnessed. The true crossing 318 is covered with probability 98.93 percent after independent moving counts for this fixed record and source.

Assumes [D1-033](#d1-033), [D1-034](#d1-034)

[Record](../registry/d1.toml) · [test_continuous_extrema_and_moving_readout](../tests/test_continuous_cells.py) · [Study](../directions/d1-duration/continuous-cells/README.md)

### D1-036

**Two coupling predictions on the same unresolved calibration** · computation · computed · novelty unknown · since 0.10.14

For simulated calibration 11026, model A at step 265 gives probability within 0.472 to 0.675 using D1-026 over compatible spectral measures, while model B gives 0.335 to 0.374 from the rest reading. The seed source crosses at 318 in model A and 165 in B.

Assumes [D1-007](#d1-007), [D1-009](#d1-009), [D1-026](#d1-026), [D1-035](#d1-035)

[Record](../registry/d1.toml) · [test_independent_reconstruction_and_model_separation](../tests/test_coupling_review.py) · [Study](../directions/d1-duration/coupling-review/README.md)

### D1-037

**Moving coupling discrimination with finite clock resolution** · computation · computed · novelty unknown · since 0.10.15

For seven benchmark sources and eight fresh calibrations each, the two bias-expanded count prediction bands at 26249 moving trials are disjoint on all 56 records for a clock window of 265 plus or minus 12. They overlap on all 56 for a window of plus or minus 24.

Assumes [D1-009](#d1-009), [D1-024](#d1-024), [D1-026](#d1-026), [D1-036](#d1-036)

[Record](../registry/d1.toml) · [test_decision_with_overlap_and_inconclusive_counts](../tests/test_clock_window.py) · [test_saved_window_design](../tests/test_clock_window.py) · [Study](../directions/d1-duration/clock-window/README.md)

### D1-038

**Moving coupling discrimination with an independently calibrated trigger** · computation · computed · novelty unknown · since 0.10.16

For a simulated stationary oscillator trigger shared by rest and motion, the bias-expanded count bands at label 265 separate on 39 of 56 fresh calibrations at 26249 moving trials and on none at 1000. Both negative-warp benchmark sources at warp -0.29 have overlapping count bands on all eight calibrations each.

Assumes [D1-009](#d1-009), [D1-024](#d1-024), [D1-026](#d1-026), [D1-037](#d1-037)

[Record](../registry/d1.toml) · [test_trigger_validation_and_clamped_readout](../tests/test_oscillator_clock.py) · [test_saved_oscillator_comparison](../tests/test_oscillator_clock.py) · [Study](../directions/d1-duration/oscillator-clock/README.md)

### D1-039

**Moving model discrimination using the measured trigger distribution** · computation · computed · novelty unknown · since 0.10.17

At label 265 the delay-weighted count bands at 26249 moving trials are disjoint on all 56 D1-038 records, resolving the 17 previous overlaps, and on all 56 fresh calibrations with independent clock logs. At 1000 trials every pair overlaps in both cohorts.

Assumes [D1-038](#d1-038), [D1-040](#d1-040)

[Record](../registry/d1.toml) · [test_paired_and_heldout_weighted_predictions](../tests/test_weighted_trigger.py) · [Study](../directions/d1-duration/weighted-trigger/README.md)

### D1-040

**A return bound for uncertain trigger weights** · theorem · derived · novelty unknown · since 0.10.17

In the D1-007 walks a one-step change in the return probability is bounded by twice the parent mean absolute spectral shift. Simultaneous bounds on finite delay bins and overflow therefore control the difference between true and reference clock averages, and give a delay-weighted pair-kernel enclosure.

Assumes [D1-007](#d1-007), [D1-023](#d1-023), [D1-026](#d1-026)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-040.md) · [test_timing_allowance_for_asymmetric_delays_and_unbounded_overflow](../tests/test_weighted_trigger.py) · [test_common_trigger_convolves_both_kernels_and_clamps_at_preparation](../tests/test_survival_kernel.py) · [Study](../directions/d1-duration/weighted-trigger/README.md)

### D1-041

**Does a requirement fix how the internal generator enters the step?** · question · answered · novelty unknown · since 0.10.18

D1-007 assumes two couplings of the internal generator to motion, and D1-009 shows that rest data cannot tell them apart. Is there a requirement, stated before any moving measurement, that fixes the coupling?

Answered in 0.10.18 within the two-parameter family spanned by the two couplings. D1-044 shows that the relativity requirement D1-042 holds only for gap coupling, and that the independent coupling gives the carried process absolute time while its carrier has a finite limiting speed. D1-042 is an assumption: no principle of HYPOTHESIS.md implies it (ARC-046, ARC-041). Couplings outside the family are not covered.

Assumes [D1-007](#d1-007), [D1-009](#d1-009)

[Record](../registry/d1.toml) · [Study](../directions/d1-duration/coupling-selection/README.md)

### D1-042

**Relativity of one excitation and the processes it carries** · assumption · assumed · novelty known · since 0.10.18

The descriptions in which an excitation of the D1-007 walk has different velocities are related by the boosts of ARC-026 with a single constant K. The limiting speed of the excitation is the same in each of them. An internal process of the excitation is a clock at rest in the description that moves with its group velocity.

The relativity principle in Ignatowski's form, applied to one kind of excitation. The first two sentences make K the inverse square of the limiting speed, and by ARC-026 a clock moving at speed v then runs at sqrt(1 - K v^2). The principles of HYPOTHESIS.md do not imply this assumption. It is stated for one gap: by D1-043 different gaps have different limiting speeds, so it cannot hold for two of them with one constant (D1-047). D1-059 is a second assumption that selects the same coupling (D1-061).

Assumes [ARC-026](#arc-026), [D1-007](#d1-007)

[Record](../registry/d1.toml) · [Study](../directions/d1-duration/coupling-selection/README.md)

### D1-043

**The gap-coupled rate is the Lorentz rate of the excitation's own limiting speed** · theorem · derived · novelty reformulation · since 0.10.18

For a gap theta in (0, pi/2) and abs(k) < pi/2 the free D1-007 step has the group velocity v = sin(k) cos(theta) / sin(omega), with supremum cos(theta), and its phase rate D = d omega / d theta of D1-010 equals sqrt(1 - v^2 / cos(theta)^2) = cos(k) sqrt(1 - v^2). In the variables E = sin(omega) / cos(k), P = tan(k), m = sin(theta) the dispersion relation is E^2 - P^2 = m^2, with D = m / E and v / cos(theta) = P / E. The same holds for every step made of one conditional shift and one special unitary coin C, with cos(theta) = abs(C11). By D1-011 the limiting moving-to-rest half-survival ratio of the gap-coupled star is the Lorentz factor for the limiting speed cos(theta), which exceeds the Lorentz factor for one site per step by 1 / cos(k).

The variables E and P, and the boosts that are linear in them, are those of Bibeau-Delisle, Bisio, D'Ariano, Perinotti and Tosini (arXiv:1310.6760), who set internal degrees of freedom aside. A maximal speed that depends on the mass is known for Dirac automata (D'Ariano, arXiv:1012.0756, arXiv:1211.2479). In the continuum the rate of proper time is the derivative of the energy with respect to the mass. Literature search of 2026-12-01: the reading of d omega / d theta as the rate of a carried process and its closed form in the group velocity were not found for a walk. Both follow from the published dispersion relation in two lines.

Assumes [D1-007](#d1-007), [D1-010](#d1-010), [D1-011](#d1-011)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-043.md) · [test_phase_rate_is_the_relativity_rate_for_the_limiting_speed](../tests/test_dilation.py) · [test_every_gap_lies_on_a_mass_shell_that_deformed_boosts_preserve](../tests/test_dilation.py) · [test_any_special_unitary_coin_has_the_same_dispersion](../tests/test_dilation.py) · [Study](../directions/d1-duration/coupling-selection/README.md)

### D1-044

**In the family spanned by the two couplings, relativity selects gap coupling** · theorem · derived · novelty reformulation · since 0.10.18

Let an internal eigenvalue x enter the step as exp(-i b x) W(k, theta + a x) with real a and b; (a, b) = (1, 0) is gap coupling and (0, 1) the independent coupling. The rest return equals P0(n) for every parent, direction spinor and step exactly for (a, b) in {(1, 0), (-1, 0), (0, 1), (0, -1)}. The first-order phase rates of the two branches are b + a D and b - a D. Their moduli equal sqrt(1 - K v^2) for all k and one constant K >= 0 exactly in two cases: b = 0, abs(a) = 1 with K = 1 / cos(theta)^2, and a = 0, abs(b) = 1 with K = 0. Under D1-042 only the first remains. The quasi-energies of an eigenvalue x lie on a hyperbola E^2 - P^2 = const exactly when sin(b x) = 0.

Known content stated for a walk: dilation is universal when internal energy enters the mass (Zych and Brukner, arXiv:1502.00971; D5-012), and a covariant interaction enters the mass operator (Bakamjian and Thomas, Phys. Rev. 92, 1300, 1953). The statement concerns this family only. Couplings through the momentum origin or the coin axis, couplings that do not commute with G, and nonlinear dependence on G are not covered. The rates are first-order; D1-010 and D1-011 turn the gap-coupled rate into statements about survival. The parameters a and b label the family and are fixed by the requirement, not fitted. D1-061 extends the rest statement to couplings through any operator on the direction register placed after the coin, and D1-060 reads the rates as expectations of the coupling operator.

Assumes [ARC-026](#arc-026), [D1-007](#d1-007), [D1-009](#d1-009), [D1-042](#d1-042), [D1-043](#d1-043)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-044.md) · [test_family_step_against_full_matrices](../tests/test_dilation.py) · [test_rest_return_fixes_the_two_couplings_and_their_mirrors](../tests/test_dilation.py) · [test_only_gap_coupling_gives_the_carried_clock_the_relativity_rate](../tests/test_dilation.py) · [test_only_a_vanishing_step_phase_keeps_the_mass_shell](../tests/test_dilation.py) · [test_worldline_rate_does_not_depend_on_the_momentum_assignment](../tests/test_dilation.py) · [Study](../directions/d1-duration/coupling-selection/README.md)

### D1-045

**Finite-star half-survival times follow the excitation's own Lorentz factor** · computation · computed · novelty new · since 0.10.18

For the 1024-level star with coupling 0.014, gap 0.3 and momenta 0.12, 0.28, 0.45, 0.80 and 1.20 the interpolated moving-to-rest half-survival ratio of gap coupling exceeds (1 - v^2 / cos(theta)^2)^(-1/2) by 0.08 to 0.51 percent, and exceeds (1 - v^2)^(-1/2) by 0.8, 4.4, 11.6, 44.3 and 177.4 percent. The independent coupling has ratio one. For eight members of the family at momentum 0.45 the ratios of both branches agree with the inverse moduli of the rates of D1-044 within 0.46 percent.

Numbers for one synthetic source of this repository, of no interest outside it. They illustrate D1-043 and D1-044 at finite coupling and do not test them beyond that source. The excess over the own factor belongs to the preparation at one momentum: at one quasi-energy it is 0.02 percent at momentum 0.45 (D1-056).

Assumes [D1-011](#d1-011), [D1-043](#d1-043), [D1-044](#d1-044)

[Record](../registry/d1.toml) · [test_saved_tables_and_headline_numbers](../tests/test_dilation.py) · [Study](../directions/d1-duration/coupling-selection/README.md)

### D1-046

**What storage-ring muon lifetimes would allow for the gap of such a walk** · computation · computed · novelty reformulation · since 0.10.18

If the rest energy of a muon set the gap of a gap-coupled D1-007 walk, and its speed were measured against the one-site-per-step speed of gapless excitations, agreement of its lifetime with the Lorentz factor 29.33 to 2e-3 would require a gap below 2.154e-3, that is a step below 1.34e-26 s and a spacing below 4.0e-18 m. The independent coupling predicts no lengthening and misses the same measurement by a factor of 29.

A conditional illustration. A walk on a line is not a model of a muon, and the Lorentz factor is taken from the group velocity; taking it from the momentum changes the bound by a factor of order one. The measured values are quoted from the abstract of Bailey et al., Nature 268, 301 (1977), and not recomputed. The published bounds on the spacing of quantum cellular automata (Mlodinow and Brun, arXiv:2506.20136) are for massless particles in three dimensions and do not apply to this walk (D1-083); the framework of Coleman and Glashow for limiting speeds that depend on the species (arXiv:hep-ph/9812418) was not applied.

Assumes [D1-043](#d1-043), [D1-044](#d1-044)

[Record](../registry/d1.toml) · [test_storage_ring_bound](../tests/test_dilation.py) · [Study](../directions/d1-duration/coupling-selection/README.md)

### D1-047

**A limiting speed that does not depend on the gap** · question · answered · novelty unknown · since 0.10.18

In the D1-007 walk, and in every walk made of one conditional shift and one special unitary coin, the limiting speed of an excitation is the cosine of its rest phase (D1-043). Is there a unitary walk with a finite direction register in which excitations of different rest phases share one limiting speed, so that D1-042 can hold for all of them with one constant?

Answered by D1-075, D1-074 and D1-076. Yes for the limiting speed: in the split-step walk with one coin fixed at phi, every rest phase between 0 and 2 phi has the limiting speed cos(phi). No for what the question was after: D1-042 still cannot hold for all of them with one constant, because the rate of a carried process follows the coin that carries the energy, R^2 = 1 - v^2 / cos(m - phi)^2. A common time for all rest phases is the condition that the dispersion is developable (D1-074), and no family cos(omega) = A(m) cos(k) - B(m) meets it (D1-076). Whether a strictly local walk with a larger register can is D1-077. The walk form of ARC-046; ARC-030 is the corresponding statement for lattice waves. In the D1-007 walk the rates coincide for all gaps as functions of beta = v / cos(theta), but carriers of different gaps with equal beta do not move together. The uniqueness results for Dirac automata (Bisio, D'Ariano and Tosini, arXiv:1212.2839) and the walk of Apadula and others with the mass as a degree of freedom have not been read.

Assumes [D1-042](#d1-042), [D1-043](#d1-043)

[Record](../registry/d1.toml) · [Study](../directions/d1-duration/coupling-selection/README.md)

### D1-048

**Is time only a convention?** · question · answered · novelty unknown · since 0.10.19

Time may not exist as something of its own, and may be only a convention of description with no clock at its root. Which statements about time are fixed by a convention, and which are facts about the relations between processes?

Closed in 0.10.22. On 2026-12-01 the author set aside the position that time does not exist (D1-064). The walk does not refute that position: the description without succession has the same predictions. The question which statements are conventions is answered for one history of a closed quantum system by D1-049, D1-050, D1-054 and D1-055, as follows. D1-049: the labels, the origin, the unit and the direction of time are not functions of the unlabelled history, while the order up to reversal and the ratios of durations are, unless the history closes on itself. D1-050: dilation remains as a relation between two processes. D3-008 is the corresponding statement for gravity: which of matter and geometry carries the rate of clocks is a convention. D1-054 and D1-055 (0.10.20): for a moving excitation the succession of states can be left out altogether, with the order of sites in its place. It is not derived, and the two descriptions have the same predictions. Left as separate questions: the pairing of separated processes (D1-052), the direction (ARC-043), and what a resting excitation is compared with (D1-057). The position has precedents in Mach, Poincare, Barbour (arXiv:0903.3489) and Rovelli (arXiv:0903.3832).

Source · The author, session of 2026-12-01

[Record](../registry/d1.toml)

### D1-049

**What an unlabelled history fixes** · theorem · derived · novelty reformulation · since 0.10.19

Let psi_n = U^n psi_0 for n = 0..N and R(d) = abs(<psi_0|U^d psi_0>)^2. The transition probability between two states of the history is R of their separation. If the N + 1 rays are distinct and R(1), ..., R(N) are pairwise distinct, the only orderings of the set of states in which all consecutive pairs have one transition probability are the history order and its reverse; the set therefore fixes the order up to reversal and the number of steps between any two states. It does not fix the direction: the same set is the history of the inverse step from psi_N. If the rays close after T steps, the set has T elements whatever N is, and stepping by any j coprime to T lists it as a history of U^j. For psi(t) = exp(-i H t) psi_0 the Fubini-Study length of the path between two times is the energy spread times the elapsed time; rescaling H and the times inversely gives the same path, so ratios of durations are fixed and the unit is not.

The length statement is the result of Anandan and Aharonov (Phys. Rev. Lett. 65, 1697, 1990) and the quantum counterpart of ARC-023. A history regarded as a set of states without time is Barbour's position, and mechanics as relations between variables is Rovelli's. The ordering statement is elementary. The search of 2026-12-01 was limited to these sources. The step and the state space are inputs: the statement does not derive succession, and transition probabilities between states of one history are properties of the description, not measurements made inside it.

Assumes [ARC-001](#arc-001)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-049.md) · [test_transition_probabilities_depend_on_the_separation_alone](../tests/test_histories.py) · [test_a_shuffled_history_is_reordered_up_to_reversal](../tests/test_histories.py) · [test_the_next_state_need_not_be_the_nearest_one](../tests/test_histories.py) · [test_a_closed_history_has_no_single_order](../tests/test_histories.py) · [test_length_of_a_continuous_history_is_spread_times_duration](../tests/test_histories.py) · [Study](../directions/d1-duration/unlabelled-history/README.md)

### D1-050

**Dilation as a relation between two carried processes** · theorem · derived · novelty reformulation · since 0.10.19

Take one history of two non-interacting D1-007 excitations with the same parent measure, the first at rest and the second with quasi-momentum k, and let p_1 and p_2 be their parent return probabilities. The set of pairs (p_1, p_2) is a function of the unlabelled history. For the independent coupling p_2 = p_1. For gap coupling p_1 = P0(n) and abs(p_2 - P0(D n)) obeys the bound of D1-010, and in the limit of D1-011 p_2 = p_1^D uniformly on the scaled window, with D = sqrt(1 - v^2 / cos(theta)^2). For preparations on the positive branch the Fubini-Study step angles of the moving and the resting process have the ratio abs(b + a D) / abs(b + a) in the limit of a narrow spectrum.

Eliminating the time between two decay laws is elementary, and relations between quantum clocks in relative motion have been formulated without an external time (Page and Wootters, Phys. Rev. D 27, 2885, 1983; Smith and Ahmadi, arXiv:1904.12390). The statement for the walk follows from D1-010, D1-011 and D1-043. The two excitations are paired at equal step of the lattice description; that pairing is part of the joint history and is not derived (D1-052).

Assumes [D1-009](#d1-009), [D1-010](#d1-010), [D1-011](#d1-011), [D1-043](#d1-043), [D1-044](#d1-044), [D1-049](#d1-049)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-050.md) · [test_carried_history_reproduces_the_return_of_the_family](../tests/test_histories.py) · [test_relation_between_two_carried_processes_needs_no_labels](../tests/test_histories.py) · [test_step_angles_of_carried_processes_have_the_ratio_of_their_rates](../tests/test_histories.py) · [Study](../directions/d1-duration/unlabelled-history/README.md)

### D1-051

**A shuffled history of the benchmark, reordered without labels** · computation · computed · novelty new · since 0.10.19

For the joint history of a resting and a moving excitation of the 1024-level star over 401 states, with the labels hidden by a seeded permutation, the rule of D1-049 returns exactly one ordering, the hidden one up to reversal, both for a preparation on one branch and for a generic direction spinor. In the generic case the one-step transition probability 0.675 is below the value 0.806 at separation 11. At the state where the resting return is one half the moving return is 0.7075, against 0.6965 from the power law of D1-050 and 0.5 for the independent coupling. The largest distance from the power law is 0.0237 and falls to 0.020 along the weak-coupling sequence. The ratio of step angles is 0.5207, 0.5218, 0.5218 and 0.5219 for the spectrum scaled by 1, 0.3, 0.1 and 0.03, against D = 0.5219. A closed history of period 12 has two cyclic orderings, of steps one and five.

Numbers for one synthetic source of this repository, of no interest outside it. They illustrate D1-049 and D1-050 and do not test them beyond that source.

Assumes [D1-049](#d1-049), [D1-050](#d1-050)

[Record](../registry/d1.toml) · [test_saved_study_and_headline_numbers](../tests/test_histories.py) · [Study](../directions/d1-duration/unlabelled-history/README.md)

### D1-052

**Which comparisons between separated processes survive a change of description?** · question · open · novelty unknown · since 0.10.19

The relation of D1-050 pairs two separated excitations at equal step of the lattice description. Under the boosts admitted by D1-042, which pairings, and which relations between the returns of two carried processes, are the same in every description? In particular, is the comparison of two excitations that part and meet again a function of the unlabelled history alone?

In special relativity the simultaneity of separated events is the standard example of a convention, while comparisons at a meeting are not (Reichenbach; Stanford Encyclopedia of Philosophy, Conventionality of Simultaneity). For Dirac automata even the coincidence of events is reported to depend on the observer (Bibeau-Delisle et al., arXiv:1310.6760). First test: two excitations on a ring that part and meet again.

Assumes [D1-042](#d1-042), [D1-050](#d1-050)

[Record](../registry/d1.toml) · [Study](../directions/d1-duration/unlabelled-history/README.md)

### D1-053

**What if time does not exist?** · question · answered · novelty unknown · since 0.10.20

Suppose there is no succession of states at all, only one state. Can the decay of a D1-007 excitation and its lengthening in motion still be stated, and what is lost?

Answered in 0.10.20 for the walk. D1-054: one stationary state contains the decay of a moving excitation as a relation between its internal state and its site, with a decay length that for gap coupling is proportional to the momentum, while an excitation at rest shows no decay in any stationary state. D1-055: the order of the sites takes the place of the order of the steps, and in the rule the two differ only through the gap. The stationary state and the history are two descriptions with the same predictions, so the answer does not decide whether time exists. That question was D1-048; the author set the position aside in 0.10.22 (D1-064). What a resting excitation can be compared with is D1-057.

Assumes [D1-007](#d1-007), [D1-049](#d1-049)

Source · The author, session of 2026-12-01

[Record](../registry/d1.toml)

### D1-054

**Decay along a stationary state** · theorem · derived · novelty reformulation · since 0.10.20

On a line of sites, let the fibre of each internal eigenvalue x of the family of D1-044 carry the wave exp(i k(x) r) chi(x) with cos k(x) cos(theta + a x) = cos(Omega - b x), 0 < k(x) < pi, where chi(x) is the eigenvector of W(k(x), theta + a x) for exp(-i (Omega - b x)). For any amplitudes c(x) the sum over the fibres is a bounded solution of U Psi = exp(-i Omega) Psi: one state, defined without a succession of states. Given the site r, the detector of D1-007 finds the parent with probability Q(r) = norm(sum sqrt(w) c exp(i k(x) r) chi(x))^2 / sum abs(c)^2. At x = 0, dk/dx = -(b + a D) / v. For c = sqrt(w) and spinors of positive overlap with the central one, abs(Q(r) - P0(r / L)) <= min(1, 2 sum w min(2, abs(r) rho + sigma)) with L = v / (b + a D), where rho = abs(k(x) - k(0) + x / L) is of second order and sigma = norm(chi(x) - chi(0)) of first order in x. For gap coupling L = tan(k) / tan(theta) = cos(theta) P / m in the variables of D1-043, unbounded in k; for the independent coupling L = v < cos(theta); their ratio is (1 - v^2 / cos(theta)^2)^(-1/2). A stationary state that is uniform along the line holds at most one fibre on each branch and has a constant parent weight, and L tends to zero with k. For a pulse psi_0 = g(r) eta times the parent, the sum over n of exp(i Omega n) U^n psi_0 is such a state, with c(x) = sqrt(w) f(k(x)) <chi(x)|eta> / v(x) when the transform f of g is negligible at -k(x).

Known content stated for the D1-007 family. Stationary scattering states and transfer matrices of quantum walks are standard (Tarasinski, Asboth and Dahlhaus, arXiv:1401.2673), and the passage from a pulse to a stationary state is textbook scattering theory. A decay length proportional to momentum is the form in which the lengthening was observed for cosmic-ray muons (Rossi and Hall, Phys. Rev. 59, 223, 1941; Frisch and Smith, Am. J. Phys. 31, 342, 1963). A quantum state conditioned on position, with time as the measured quantity, is formulated by Dias and Parisio (arXiv:1605.03121). The site stands where the reference clock stands in ARC-016. Literature search of 2026-12-01, limited to these topics. The line of sites, its neighbour relation and the amplitudes of the fibres are inputs. The stationary state and the history have the same predictions. The stretched rest curve is a first-order statement: one momentum and one quasi-energy are different preparations and differ beyond it (D1-056).

Assumes [D1-007](#d1-007), [D1-009](#d1-009), [D1-043](#d1-043), [D1-044](#d1-044)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-054.md) · [test_position_step_is_the_walk_of_the_fibres](../tests/test_stationary.py) · [test_a_beam_is_stationary_under_the_local_rule](../tests/test_stationary.py) · [test_parent_weight_along_a_beam_is_the_rest_curve_stretched_by_the_decay_length](../tests/test_stationary.py) · [test_decay_length_is_proportional_to_momentum_for_gap_coupling_alone](../tests/test_stationary.py) · [test_the_sum_over_a_history_of_a_pulse_is_the_stationary_beam](../tests/test_stationary.py) · [test_a_stationary_state_at_rest_holds_one_internal_eigenstate](../tests/test_stationary.py) · [Study](../directions/d1-duration/stationary-state/README.md)

### D1-055

**The rule read along sites, and what tells steps from sites** · theorem · derived · novelty reformulation · since 0.10.20

Every history psi(n, r) of a fibre of the D1-007 walk with gap u, abs(u) < pi/2, satisfies psi(n+1, r) + psi(n-1, r) = cos(u) [psi(n, r+1) + psi(n, r-1)]. A pattern with U psi = exp(-i Omega) psi continues along sites by psi(r+1) = M psi(r), where M has determinant one and trace 2 cos(Omega) / cos(u). If abs(cos Omega) < cos(u) every such pattern is bounded. If abs(cos Omega) > cos(u) every nonzero one grows as exp(kappa abs(r)) in one direction, with cosh(kappa) = abs(cos Omega) / cos(u), while along steps the norm of every row is conserved. For u = 0, M(Omega, 0) = W(-Omega, 0) and exchanging steps and sites maps histories to histories; for 0 < abs(u) < pi/2 the exchanged plane wave of a history is a history only at k = pi/2 and k = -pi/2. In a beam of quasi-energy Omega (D1-054) the fibre x propagates exactly when abs(cos(Omega - b x)) <= cos(theta + a x).

In this walk on a line the gap is the only thing in the rule that tells the direction of succession from the direction of position. That is special to one space dimension: for the wave equation in more dimensions the motion across the chosen direction acts as a gap. The continuum form is known: exchanging t and x in the Dirac equation in one space dimension leaves the massless equation unchanged and turns a mass into an imaginary one. Circuits that are unitary along both lattice directions are a studied class (Bertini, Kos and Prosen, arXiv:1904.02140), and scattering states of walks are standard (Tarasinski, Asboth and Dahlhaus, arXiv:1401.2673). Literature search of 2026-12-01, limited to these topics. The threshold of a beam is conservation of the quasi-energy.

Assumes [D1-007](#d1-007), [D1-054](#d1-054)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-055.md) · [test_histories_obey_a_relation_that_the_gap_alone_makes_asymmetric](../tests/test_stationary.py) · [test_transfer_matrix_continues_patterns_and_grows_inside_the_gap](../tests/test_stationary.py) · [Study](../directions/d1-duration/stationary-state/README.md)

### D1-056

**Half-distances of stationary beams of the benchmark** · computation · computed · novelty new · since 0.10.20

For the 1024-level star with coupling 0.014 and gap 0.3, beams at the quasi-energies of the momenta 0.28, 0.45, 0.80 and 1.20 have gap-coupled half-distances of 128.47, 215.83, 461.60 and 1153.90 sites, within 0.43 percent of 446.7 tan(k), and their parent weight stays within 0.008 of the stretched rest curve up to 1.6 half-distances. The independent coupling gives 92.55, 112.71, 126.89 and 131.15 sites, all below 138.18 cos(theta) = 132.0. The ratio of the two half-distances is within 0.52 percent of (1 - v^2 / cos(theta)^2)^(-1/2). At the quasi-energy of momentum 0.45 the gap-coupled half-distance exceeds its first-order value by 0.02 percent, against 0.45 percent for the half-survival step at that momentum. At the momenta 0.12, 0.06 and 0.03 the parent weight outside its band is 0.030, 0.132 and 0.333, and the half-distance is 1.05, 1.20 and 1.77 times the first-order value. A pulse of a five-level parent, advanced for 1300 steps by the local rule and summed with the phases exp(i Omega n), agrees with the beam of D1-054 to better than 1e-9 in amplitude for both couplings.

Numbers for one synthetic source of this repository, of no interest outside it. They illustrate D1-054 and D1-055 and do not test them beyond that source.

Assumes [D1-045](#d1-045), [D1-054](#d1-054), [D1-055](#d1-055)

[Record](../registry/d1.toml) · [test_saved_study_and_headline_numbers](../tests/test_stationary.py) · [Study](../directions/d1-duration/stationary-state/README.md)

### D1-057

**What can a resting excitation be compared with, without succession?** · question · open · novelty unknown · since 0.10.20

In a stationary state the decay of a moving excitation is a relation between its internal state and its site, and a stationary state of an excitation at rest contains no decay (D1-054). Which second system, in one stationary state together with a resting excitation, makes the rest curve P0 appear as a relation between the two, and must it resolve durations much shorter than the lifetime, as a clock does?

D1-057 remains open for an unprescribed, exactly stationary preparation. D1-087 answers only the finite additive ladder benchmark. ARC-016 constructs an internal reference and D1-050 compares processes within a history. D1-086 treats two resting oscillations with the same finite phase pointer. Stationary coherence needs a matching clock energy difference. For resting decay it remains to bound the error in the whole survival curve with a fixed clock, including through its first half-crossing.

Assumes [D1-050](#d1-050), [D1-054](#d1-054)

[Record](../registry/d1.toml) · [Study](../directions/d1-duration/stationary-state/README.md)

### D1-058

**Does time result from the binding with space?** · question · answered · novelty unknown · since 0.10.21

Time may result from the binding with space. In the D1-007 walk, is the rate at which a carried process advances fixed by the binding of the two directions in which the excitation can move, and does that reading select the coupling of the internal generator?

Answered in 0.10.21 for the walk, in the reading recorded as D1-059. D1-060: the rate of a gap-coupled process is the expectation of the generator of the coin, which exchanges the two directions of motion, and Lorentz's factor is the unit length of the direction vector. D1-061: with the rest data this reading selects gap coupling, as the relativity requirement D1-042 does. Not answered: the binding gives the rate of carried processes and not the succession of steps; the coin and its strength are inputs (ARC-041); and whether the coin is the binding of the hypothesis is a reading, since binding has no fixed mathematical form (ARC-005). The author noted that the hypothesis does not make sense at first sight. D1-064 continues it as the aim to prove that time is strictly tied to matter.

Assumes [D1-007](#d1-007), [D1-041](#d1-041)

Source · The author, session of 2026-12-01

[Record](../registry/d1.toml)

### D1-059

**A carried process advances only through the binding of the two directions** · assumption · assumed · novelty known · since 0.10.21

The generator of a process carried by an excitation of the D1-007 walk enters the step as a real multiple of the generator X of the coin, the operator that exchanges the two directions of motion along the line. No part of it acts on the step alone.

The walk form of the author's hypothesis that time results from the binding with space (D1-058). In the family of D1-044 it is b = 0. In the continuum the corresponding statements are that internal energy enters the mass (Zych and Brukner, arXiv:1502.00971; D5-012) and that the mass term couples the two chiral components of a particle (Penrose's zig-zag picture; Colin and Wiseman, arXiv:1107.4909). The principles of HYPOTHESIS.md do not imply this assumption, and making it one of them would change the formulation. By D1-061 it selects the same coupling as D1-042.

Assumes [D1-007](#d1-007)

[Record](../registry/d1.toml) · [Study](../directions/d1-duration/binding-rate/README.md)

### D1-060

**The rate of a carried process is the binding of the two directions** · theorem · derived · novelty reformulation · since 0.10.21

Let chi be the unit eigenvector of W(k, theta) = exp(-i k Z) exp(-i theta X) for exp(-i omega), with 0 < theta < pi/2 and abs(k) < pi/2. Then <chi|Z|chi> = v, <chi|X|chi> = D and <chi|Y|chi> = v tan(theta), with v and D of D1-043; on the other branch all three change sign. They form a unit vector, so D^2 + v^2 / cos(theta)^2 = 1; for the step with half of the coin on either side of the shift the vector is (D, 0, v / cos(theta)). If an internal eigenvalue x enters through exp(-i x (b + a . sigma)) after the coin, the eigenphase of its fibre has the derivative <chi|b + a . sigma|chi> = b + a_x D + a_y v tan(theta) + a_z v at x = 0, and for a = (a, 0, 0) the derivative is b + a <X> in the eigenvector of the fibre at every x. A path with R turns of direction receives from the gap the factor cos(theta)^(n - R) (-i sin(theta))^R and nothing else, and in chi the amplitude-weighted mean of R over n steps is exactly n (sin(theta)^2 - i D sin(theta) cos(theta)). At rest the vector is (1, 0, 0), and for theta tending to zero at fixed nonzero k the rate D tends to zero.

Known content stated for the D1-007 walk. The mechanism is the Hellmann-Feynman theorem. In the continuum the mass term of the Dirac equation couples the two chiral components and its expectation in a plane wave is the inverse Lorentz factor; an electron as two massless parts that turn into each other with the mass as the coupling is Penrose's zig-zag picture (Colin and Wiseman, arXiv:1107.4909); a propagator summed over paths whose reversals bring factors of the mass is Feynman's checkerboard (Jacobson and Schulman, J. Phys. A 17, 375, 1984); the Dirac automaton is the local coupling of two Weyl automata (D'Ariano and Perinotti, arXiv:1306.1934); the rest phase of a particle has been used as a clock (Lan et al., Science 339, 554, 2013). Literature search of 2026-12-01, limited to these topics: the statements with the limiting speed cos(theta) and the count of turns were not found for a walk. Calling the coin the binding is a reading (D1-059). The mean number of turns is a mean over amplitudes, complex, and not a probability.

Assumes [D1-007](#d1-007), [D1-043](#d1-043), [D1-044](#d1-044)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-060.md) · [test_velocity_and_rate_are_expectations_of_direction_and_binding](../tests/test_binding.py) · [test_rate_of_a_coupled_process_is_the_expectation_of_its_coupling_operator](../tests/test_binding.py) · [test_the_gap_enters_a_path_through_its_turns](../tests/test_binding.py) · [Study](../directions/d1-duration/binding-rate/README.md)

### D1-061

**Rest data, the binding assumption and relativity leave the same coupling** · theorem · derived · novelty reformulation · since 0.10.21

Let an internal eigenvalue x enter the D1-007 step through exp(-i x (b + a . sigma)) after the coin, with real b and a real vector a, and 0 < theta < pi/2. The rest return equals P0(n) for every parent, direction spinor and step exactly for (a, b) in {((1, 0, 0), 0), ((-1, 0, 0), 0), ((0, 0, 0), 1), ((0, 0, 0), -1)}; parents with two levels and the steps one and two exclude every other member. Of these four, D1-059 leaves b = 0, gap coupling and its mirror image with the rate sqrt(1 - v^2 / cos(theta)^2) up to sign, and D1-042 leaves the same two. For a preparation on the positive branch at rest the rest return is P0(n) for every parent exactly when abs(a + b) = 1 in the family of D1-044; on the line a + b = 1 the first-order rate is b + (1 - b) D, which tends to b at the limiting speed, and a lengthening measured as (1 +- tau) / D confines b to the interval from -tau / ((1 + tau)(1 / D - 1)) to tau / ((1 - tau)(1 / D - 1)).

Extends D1-044 from two parameters to four: a coupling through the direction of motion or the second axis of the direction register is excluded by rest data alone. D1-042 and D1-059 are both assumptions, and the statement compares what they select. Universality of dilation when internal energy enters the mass is known (Zych and Brukner, arXiv:1502.00971; D5-012), and deviations of the rate of moving clocks from the Lorentz factor are bounded within test theories of special relativity (Botermann et al., arXiv:1409.7951). The share b is one such deviation, written for this walk. Not covered: couplings placed before the shift, couplings that do not commute with the internal generator, and nonlinear dependence on it.

Assumes [D1-007](#d1-007), [D1-009](#d1-009), [D1-042](#d1-042), [D1-044](#d1-044), [D1-059](#d1-059), [D1-060](#d1-060)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-061.md) · [test_coupled_return_agrees_with_the_family_of_two_couplings](../tests/test_binding.py) · [test_rest_data_leave_the_binding_operator_and_the_identity](../tests/test_binding.py) · [test_on_the_positive_branch_rest_data_leave_a_line_of_couplings](../tests/test_binding.py) · [test_share_interval_from_a_measured_lengthening](../tests/test_binding.py) · [Study](../directions/d1-duration/binding-rate/README.md)

### D1-062

**The direction vector, the count of turns and the share on the step for the benchmark** · computation · computed · novelty new · since 0.10.21

At gap 0.3 and the momenta 0.12, 0.28, 0.45, 0.80 and 1.20 the expectations of X in the positive-branch eigenvector are 0.9259, 0.7167, 0.5219, 0.2759 and 0.1141, and the amplitude of 40 steps split by the number of turns gives the mean sin(theta)^2 - i D sin(theta) cos(theta) per step within 1e-11. For the 1024-level star the rest return over 300 steps stays within 1e-12 of P0 for the coupling operators X, -X and the identity, and departs from it by 0.723 for Y and for Z, by 0.032 for an axis tilted by 0.4 from X, and on the negative branch by 0.785 and 0.085 for 0.5 X + 0.5 and 0.9 X + 0.1, which agree with P0 on the positive branch. On the line a + b = 1 at momentum 0.45 the moving return at step 265 is 0.5013 at b = 0 with slope -0.322 in b, so an ideal count of 26,249 trials resolves b to 0.0096 and one of 1,000 trials to 0.049 at one standard deviation; at step 538 the figures are 0.0080 and 0.041. A lengthening equal to the Lorentz factor 29.33 within 2e-3 gives -7.05e-5 <= b <= 7.07e-5, and agreement of a clock rate with the Lorentz factor of speed 0.338 within 2.3e-9 gives abs(b) <= 3.7e-8.

Numbers for one synthetic source of this repository, of no interest outside it, and two conditional illustrations. The measured values are quoted from the abstracts of Bailey et al., Nature 268, 301 (1977), and Botermann et al., Phys. Rev. Lett. 113, 120405 (2014), and not recomputed; the agreement of the second is taken as the relative agreement of the clock rate. A walk on a line is not a model of a muon or of an ion, and the Lorentz factor is taken as the excitation's own factor of D1-043. The ideal counts take the spectrum and the step as known and ignore the calibration and clock errors of D1-037 to D1-040 (D1-063).

Assumes [D1-046](#d1-046), [D1-060](#d1-060), [D1-061](#d1-061)

[Record](../registry/d1.toml) · [test_saved_study_and_headline_numbers](../tests/test_binding.py) · [Study](../directions/d1-duration/binding-rate/README.md)

### D1-063

**How tightly do calibrated count records bound the share on the step?** · question · answered · novelty unknown · since 0.10.21

On the line a + b = 1 of D1-061 the share b of a carried process that advances with the steps is one number, and D1-059 says it is zero. With the calibration, the finite counts and the clock errors of D1-039, how tightly do the 56 held-out records bound b at 26,249 and at 1,000 moving trials?

D1-088 answers the synthetic D1-063 design for this conservative continuous-share certificate, not the optimal attainable limit. D1-062 gives the ideal figure 0.0096 at 26,249 trials, with the spectrum and the step known. First calculation: carry members of the line through the delay-weighted rule of D1-039 and find the interval of b whose count bands contain the observed moving count. If every record bounds abs(b) below 0.05 at the larger budget, the comparison of two couplings becomes an estimate of one number; if not, the separation of D1-039 is specific to the two end points. ARC-058 asks for the same number as a test of a common time: on the line the minors of the matrix of rates are proportional to differences of the share.

Assumes [D1-039](#d1-039), [D1-061](#d1-061)

[Record](../registry/d1.toml) · [Study](../directions/d1-duration/binding-rate/README.md)

### D1-064

**Is time strictly tied to matter?** · question · answered · novelty unknown · since 0.10.22

The position that time does not exist is set aside. Time is strictly tied to matter. In which precise form can that be proved, and in which forms is it false?

Answered in 0.10.22 by separating four senses. Rate: the rate of a carried process is tied to the inertia of its internal energy by an identity (D1-065), and in a gravitational field the corresponding tie is D3-002. Existence: a moving carrier without a gap carries no process, to first order (D1-060). Strictness: that no part of a process runs without inertia is the assumption D1-059 or D1-042, in agreement with three kinds of measurement (D1-066) and not derived from the principles of HYPOTHESIS.md. Order: the causal order of events is not carried by matter (D3-003, D3-005). The position that time does not exist is set aside by the author's decision; the walk does not refute it (D1-054). What a model can prove is the first two; the third is decided by measurement.

Assumes [D1-048](#d1-048), [D1-058](#d1-058)

Source · The author, session of 2026-12-01

[Record](../registry/d1.toml)

### D1-065

**The rate of a carried process and the inertia of its internal energy** · theorem · derived · novelty reformulation · since 0.10.22

Let a step commute with translations and with an internal generator, and let eps(k, x) be the eigenphase of one branch for quasi-momentum k and internal eigenvalue x, twice continuously differentiable on a rectangle that contains k = 0. With the group velocity v = d eps / d k, the rate R = d eps / d x and the kinetic part T = eps(k, x) - eps(0, x): dR/dk = dv/dx; R(k, x) = R(0, x) + dT/dx; and R does not depend on k on the rectangle exactly when v does not depend on x there. On the line a + b = 1 of D1-061 the walk has eps = b x + omega(k, theta + (1 - b) x): the rest energy is theta + x for every b, eps - b x is the eigenphase of a free carrier with the gap theta + (1 - b) x, R = b + (1 - b) D, and dv/dx = -(1 - b) sin(k) sin(theta) / sin(omega)^3 at x = 0. For the Dirac control eps = b x + sqrt(k^2 + m^2) with m = theta + (1 - b) x: the rest energy exceeds the mass by b x, and v^2 + (m / sqrt(k^2 + m^2))^2 = 1 for every gap. For a preparation on the positive branch, abs(P(n, k) - P0(n R)) obeys the bound of D1-010 with (1 - b) x in place of x. In the walk, for a coupling through b + a . sigma, the identity reads d<b + a . sigma>/dk = d<Z>/dx in the eigenvector of the fibre.

The identity is the equality of two mixed derivatives and needs neither D1-042 nor D1-059. It ties the rate to the inertia; it does not say that all internal energy has inertia. Known content: the time dilation of internal dynamics follows from the contribution of internal energy to the mass, and the equality of the rest and the inertial internal energy is local Lorentz invariance in the quantum formulation of the equivalence principle (Zych and Brukner, arXiv:1502.00971). Galilean mechanics is the case b = 1. With a position in place of k the same identity ties the change of the rate with position to the weight of the internal energy, which in general relativity is D3-002. On the walk the inertia tan(u) of a carrier with gap u is not proportional to its rest phase, so the walk agrees with the proportionality of mass and rest energy to second order in the gap only (D1-047). Literature search of 2026-12-01, limited to these topics.

Assumes [D1-007](#d1-007), [D1-009](#d1-009), [D1-010](#d1-010), [D1-044](#d1-044), [D1-060](#d1-060), [D1-061](#d1-061)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-065.md) · [test_rate_changes_with_momentum_as_velocity_changes_with_internal_energy](../tests/test_inertia.py) · [test_reciprocity_holds_for_every_coupling_operator](../tests/test_inertia.py) · [test_no_dilation_without_inertia_and_the_share_without_inertia](../tests/test_inertia.py) · [test_a_branch_packet_moves_at_its_group_velocity](../tests/test_inertia.py) · [test_return_on_the_line_follows_the_rest_curve_at_its_rate](../tests/test_inertia.py) · [Study](../directions/d1-duration/rate-and-inertia/README.md)

### D1-066

**Weighing and timing on the walk, and three measurements of the share without inertia** · computation · computed · novelty new · since 0.10.22

At gap 0.3 and the momenta 0.12, 0.28, 0.45, 0.80 and 1.20 the common value of dR/dk and dv/dx for gap coupling is -1.1119, -1.3124, -0.9696, -0.5100 and -0.3336 on the walk and -1.0672, -1.2155, -0.8534, -0.3848 and -0.1902 for the Dirac control. At momentum 0.45, two packets on one branch whose internal energies differ by 0.04, advanced for 800 steps by the local rule, move at 0.8329 and 0.7941 sites per step for b = 0 and give dv/dx = -0.9703; a narrow three-level parent timed by its half-return step at the momenta 0.40, 0.45 and 0.50 gives R = 0.5216 and the slope -0.9709. For b = 0.3 the two figures are -0.6796 and -0.6797 with R = 0.6652, and for b = 1 both vanish with R = 1. A direct comparison of mass differences with the energy released gives 1 - (mass difference) c^2 / energy = (-1.4 +- 4.4)e-7, which in the Dirac control is the share b; the two bounds of D1-062 from timing are 3.7e-8 and 7.1e-5.

Numbers for this repository, of no interest outside it, and conditional comparisons. The weighing figure is quoted from the abstract of Rainville et al., Nature 438, 1096 (2005), for isotopes of silicon and sulphur, and not recomputed. A walk on a line is not a model of a nucleus, an ion or a muon. The finite differences in the internal energy and in the momentum limit the agreement of weighing and timing to about one part in a thousand.

Assumes [D1-062](#d1-062), [D1-065](#d1-065)

[Record](../registry/d1.toml) · [test_weighing_and_timing_give_the_same_number](../tests/test_inertia.py) · [test_saved_study_and_headline_numbers](../tests/test_inertia.py) · [Study](../directions/d1-duration/rate-and-inertia/README.md)

### D1-067

**Does the tie between rate and matter hold in a field, and does it stop at the light cones?** · question · answered · novelty unknown · since 0.10.22

In a D1-007 walk whose gap rises slowly along the line, is the change of the rate of a carried process with position equal to the weight of its internal energy per unit of rest energy, do carriers of different internal energy fall alike, and is an excitation without a gap unaffected?

D1-091 answers D1-067 for the stated scalar profile: the acceleration to logarithmic clock-gradient ratio has the finite-gap factor theta cot(theta). It does not derive gravity or light bending. D1-065 holds for any parameter in place of the momentum, and D3-002 states the tie in general relativity: the redshift and the free fall are carried by one scale of matter, while the light cones are not (D3-003). First calculation: packets of two internal energies released from rest in a gap that rises linearly, a carried process timed at two places, and a packet without a gap. If the three answers are yes, the walk reproduces for one excitation that matter carries the rate of time and not the causal structure. If carriers of different internal energy fall differently, the walk form of the equivalence principle fails and ARC-041 gains a counterexample inside the model. Archive 0.35 reports a first version, not recomputed here and the first thing to reproduce: with the gap q_i b(x) the semiclassical acceleration is -b'/b up to a relative correction of about -theta^2/3, and the deviations of acceleration and of phase are in the ratio v^2 / (2 (1 - v^2)), 0.28125 at v = 0.6.

Assumes [D1-065](#d1-065), [D3-002](#d3-002), [D3-003](#d3-003)

[Record](../registry/d1.toml) · [Study](../directions/d1-duration/rate-and-inertia/README.md)

### D1-068

**Processes of one carrier share a common time exactly when their shares are equal** · theorem · derived · novelty reformulation · since 0.10.25

Let one excitation of the D1-007 walk carry several processes, process i entering the step as exp(-i b_i x) W(k, theta + a_i x), and compare them at momenta k_j with gap-coupled rates D_j. To first order the matrix of rates is R_ij = b_i + a_i D_j. Its minors are R_ij R_kl - R_il R_kj = (b_i a_k - a_i b_k)(D_l - D_j) and its rank is at most two. If two conditions have different D, the processes share a common time, R_ij = alpha_i gamma_j, exactly when b_i a_k = a_i b_k for all pairs. On the line a + b = 1 of D1-061 the minors are (b_i - b_k)(D_l - D_j), and a common time exists exactly when all shares are equal. The same holds for the Dirac control.

The first calculation named in ARC-058. For gap coupling of every process the common factor is the rate of a moving clock, so a common time for the processes of one carrier and the absence of internal energy without inertia (D1-059, D1-065) are one statement. The criterion itself is the null test of metrology, that the ratio of the rates of two different clocks does not depend on the conditions (Will, Living Reviews in Relativity; clock comparisons of Ashby and others, 2007 and 2018). The statement is of first order: at fixed momentum, levels of unequal internal energy break rank one in proportion to the energies, in the Dirac control as well.

Assumes [D1-007](#d1-007), [D1-044](#d1-044), [D1-061](#d1-061)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-068.md) · [test_minors_on_one_carrier_are_share_difference_times_rate_difference](../tests/test_common_time.py) · [test_one_carrier_has_a_common_time_exactly_for_equal_shares](../tests/test_common_time.py) · [test_the_rate_from_eigenphases_tends_to_the_first_order_matrix](../tests/test_common_time.py) · [test_unequal_internal_energies_break_rank_one_at_second_order](../tests/test_common_time.py) · [Study](../directions/d1-duration/common-time/README.md)

### D1-069

**Carriers of different gaps have no common time, and the failure has rank one** · theorem · derived · novelty reformulation · since 0.10.25

Let carriers of the D1-007 walk with gaps theta_i carry gap-coupled processes and be compared at common group velocities v_j below every limiting speed. Then R_ij^2 = 1 - v_j^2 / cos(theta_i)^2 = (1 - v_j^2)(1 - g_j t_i) with t_i = tan(theta_i)^2 and g_j = v_j^2 / (1 - v_j^2). The matrix of squared rates has the minors (sec(theta_i)^2 - sec(theta_k)^2)(v_l^2 - v_j^2) and rank exactly two when two gaps differ and two speeds differ. The cross ratio of the rates is one exactly when the two gaps or the two squared speeds are equal; otherwise the carrier with the larger gap is slowed more at the larger speed. For small gaps ln K = -(t_i - t_k)(g_j - g_l) / 2, with t close to the squared rest phase. In the Dirac control R_ij = sqrt(1 - v_j^2) for every gap and the rank is one.

D1-047 seen through the test of ARC-058. The walk departs from a common time by one term, the product of a factor of the carrier and a factor of the condition, so three carriers deviate in the ratio of differences of tan(theta)^2. That the limiting speed of such a walk depends on the mass is known (D1-043 and its references), and species-dependent limiting speeds are a standard form of Lorentz violation (Coleman and Glashow, arXiv:hep-ph/9812418). A walk with the mass as a further degree of freedom is studied by Apadula, Bisio, D'Ariano and Perinotti (J. Math. Phys. 61, 082202, 2020; known from its abstract, not examined). The comparison is at equal speed; at equal momentum the rates differ already in special relativity.

Assumes [D1-007](#d1-007), [D1-043](#d1-043), [D1-059](#d1-059)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-069.md) · [test_momentum_at_speed_inverts_the_group_velocity](../tests/test_common_time.py) · [test_squared_rates_of_different_carriers_have_rank_two](../tests/test_common_time.py) · [test_different_gaps_have_no_common_time_and_equal_gaps_have_one](../tests/test_common_time.py) · [test_small_gaps_break_the_common_time_by_the_square_of_the_rest_phase](../tests/test_common_time.py) · [test_returns_of_a_two_level_process_give_the_same_rates](../tests/test_common_time.py) · [Study](../directions/d1-duration/common-time/README.md)

### D1-070

**Matrices of rates of the benchmark walk and their rank** · computation · computed · novelty new · since 0.10.25

At gap 0.3 and the momenta 0.12, 0.28, 0.45, 0.80 and 1.20, processes with the shares 0, 0, 0.1, 0.3 and 1 give a matrix of rates with relative singular values 1, 0.2268 and less than 1e-15, and a largest minor of 0.8118. Carriers with the gaps 0.1, 0.3, 0.6 and 0.9 at the speeds 0.1, 0.2, 0.4 and 0.6 give rates from 0.9949 to 0.2614, relative singular values 1, 0.1099, 1.74e-3 and 1.8e-6 for the rates and 1, 0.1314 and less than 1e-15 for their squares, and a second singular value of zero for the Dirac control. The cross ratio is 0.99865 for the gaps 0.1 and 0.3 at the speeds 0.1 and 0.2, 0.8894 for the gaps 0.3 and 0.6 at the speeds 0.2 and 0.6, and 0.3303 for the gaps 0.1 and 0.9 at the speeds 0.1 and 0.6. Read from the returns of a two-level process over 1,200 steps, the rates at the speeds 0.2 and 0.6 are 0.9782 and 0.7792 at gap 0.3 and 0.9691 and 0.6856 at gap 0.6, against 0.9778, 0.7782, 0.9702 and 0.6867.

Numbers for the benchmark of this repository, of no interest outside it. The returns are read at whole steps, which limits them to about half a percent.

Assumes [D1-068](#d1-068), [D1-069](#d1-069)

[Record](../registry/d1.toml) · [test_saved_tables_are_reproduced](../tests/test_common_time.py) · [test_returns_of_a_two_level_process_give_the_same_rates](../tests/test_common_time.py) · [Study](../directions/d1-duration/common-time/README.md)

### D1-071

**One step for all carriers, and a gap equal to the rest energy times the step** · assumption · assumed · novelty known · since 0.10.25

One lattice with one step serves every carrier. Speeds are measured against the speed of gapless excitations, one site per step. A carrier, elementary or composite, is one excitation whose gap is its total rest energy times the step divided by the reduced Planck constant.

The reading under which the walk says anything about two different kinds of matter. The last clause is what gap coupling of every internal energy (D1-059) implies for one excitation. Whether a composite body is one excitation is D1-073. A walk on a line is not a model of a muon or of an ion. 0.10.51: Wolf et al. (CQG 28, 145017, 2011, arXiv:1012.1194, abstract) argue that a difference of Compton phases between paths vanishes in general relativity and in most other frameworks, and that a framework where it does not violates Schiff's conjecture and energy conservation. The rest phase as an observable clock on its own is therefore constrained; see the screen of 0.10.51.

[Record](../registry/d1.toml) · [Study](../directions/d1-duration/common-time/README.md)

### D1-072

**Ion clocks and muon lifetimes read through one step** · computation · computed · novelty reformulation · since 0.10.25

Under D1-071 and gap coupling, agreement of a clock on lithium-7 ions at speed 0.338 with special relativity within 2.3e-9 requires tan(theta)^2 below 3.566e-8 for the ion, a gap below 1.889e-4, a step below 1.90e-29 s and a spacing below 5.70e-21 m. The step is 706 times shorter than the one that the muon lifetime at Lorentz factor 29.33, known within 2e-3, allows by itself (D1-046). On a lattice with that step the gap of a muon is below 3.05e-6, and its lifetime at Lorentz factor 29.33 can differ from the special-relativistic value by at most 4.0e-9. No single excitation of such a lattice has a rest energy above 5.4e4 GeV, where the gap reaches pi/2.

A conditional illustration of the square law of D1-069: the deviation of a carrier grows with the square of its rest energy, so the heavier clock bounds the lighter one. The measured values are quoted from the abstracts of Botermann et al., Phys. Rev. Lett. 113, 120405 (2014), and Bailey et al., Nature 268, 301 (1977), as in D1-046 and D1-062, and not recomputed; the agreement of the first is taken as the relative agreement of the clock rate. It is not a prediction of the hypothesis: the walk, the coupling and D1-071 are assumed. The bounds on the spacing of quantum cellular automata of Mlodinow and Brun (Phys. Rev. D 112, 074513, 2025) are for massless particles in three dimensions and do not apply to this law (D1-083).

Assumes [D1-069](#d1-069), [D1-071](#d1-071), [D1-046](#d1-046)

[Record](../registry/d1.toml) · [test_ion_clocks_bound_the_step_and_fix_what_muons_may_show](../tests/test_common_time.py) · [Study](../directions/d1-duration/common-time/README.md)

### D1-073

**What is the gap of a composite carrier?** · question · open · novelty unknown · since 0.10.25

Gap coupling adds every internal energy to the gap, so the limiting speed cos(theta) of a carrier falls as its rest energy grows, and no excitation has a rest phase above pi/2 per step. Is a composite body one excitation with the gap of its total rest energy, as D1-071 takes it, or do its constituents keep gaps of their own, and which of the two do the deviations of D1-069 follow?

D1-090 answers the tested D1-073 composite models, not general composition. Ion extrapolation needs a calibrated effective carrier. The square law of D1-069 makes the answer observable in principle: with the total rest energy an ion deviates thousands of times more than an electron or a muon at the same speed, with the gaps of constituents it does not. First calculation: two excitations of the walk bound by an interaction, the dispersion of their centre of mass, and its limiting speed against the cosine of the summed gaps. If the bound pair follows the summed gap, D1-071 stands and bodies beyond pi/2 are outside the model; if it follows the constituents, D1-072 has to be redone with the masses of constituents. 0.10.48: D1-100 computes the fall of the contact-bound state of D1-090 in the field of D1-096. It follows neither reading, and its deviation from the general-relativistic fall is of first order in the step. Open: a weakly bound pair and an interaction with a range of its own. 0.10.49: D1-101 extends D1-100 to weak binding, with the same first-order deviation.

Assumes [D1-069](#d1-069), [D1-071](#d1-071)

[Record](../registry/d1.toml) · [Study](../directions/d1-duration/common-time/README.md)

### D1-074

**A common time for all gaps is a developable dispersion** · theorem · derived · novelty reformulation · since 0.10.26

Let omega(k, m) be the eigenphase of a family of steps with rest phase m, v = d omega / d k the group velocity and R = d omega / d m the rate of a process whose energy shifts the rest phase. If R = F(v) with one function F for every rest phase, then H = omega_kk omega_mm - omega_km^2 vanishes; where H = 0 and omega_kk is not zero, R is locally a function of v alone. Under R = F(v): v and R are constant along the straight lines dk/dm = -F'(v); the extremal speed in k does not depend on m; the inertial mass 1 / omega_kk at rest is an affine function of the rest phase with slope -F''(0), which is 1 / c^2 for the Lorentz law; and a band with zero speed at k = 0 and k = pi can keep the law only on a window of rest phases of width at most pi / abs(F'(w)) for every attained speed w.

The condition is the homogeneous Monge-Ampere equation, and the facts used about it are classical: its solutions are developable surfaces ruled by straight lines of constant gradient. The Dirac cone satisfies it. The D1-007 walk does not: H = -0.2444 at k = 0.45 and m = 0.3, its limiting speed is cos(m) and its inertial mass at rest is tan(m). The window is a trade-off and not an impossibility. Steps that are not strictly local can satisfy the condition on a lattice for rest phases near a given one, by the theorem of Cauchy and Kovalevskaya; strictly local steps are D1-077. No search was made for this statement in the literature on quantum walks.

Assumes [D1-059](#d1-059)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-074.md) · [test_the_dirac_cone_is_developable_and_the_walk_is_not](../tests/test_dispersion.py) · [test_a_rate_that_depends_on_speed_alone_makes_the_determinant_vanish](../tests/test_dispersion.py) · [test_the_walk_misses_the_consequences_of_a_common_time](../tests/test_dispersion.py) · [Study](../directions/d1-duration/all-gaps/README.md)

### D1-075

**The split-step walk: one limiting speed for all rest phases, and no common time** · theorem · derived · novelty reformulation · since 0.10.26

The split-step walk W = T_down C(theta_2) T_up C(theta_1) has cos(omega) = cos(k) cos(theta_1) cos(theta_2) - sin(theta_1) sin(theta_2), the rest phase theta_1 + theta_2 and the largest group velocity min(abs(cos(theta_1)), abs(cos(theta_2))). With one coin fixed at phi and the rest phase m = theta_1 + phi, every rest phase between 0 and 2 phi has the limiting speed cos(phi). For a process whose energy enters the first coin, R^2 + v^2 / cos(theta_1)^2 = 1 for all momenta, so the squared rates of carriers at common speeds are 1 - v_j^2 sec(m_i - phi)^2, a matrix of rank two. At m = phi the rate is sqrt(1 - v^2) although no speed exceeds cos(phi). As m tends to 0 the rate tends to Lorentz's with the speed cos(phi), and for small m it exceeds it by the factor 1 + m tan(phi) beta^2 / (1 - beta^2), beta = v / cos(phi).

Answers the literal form of D1-047: excitations of different rest phases can share one limiting speed. A common limiting speed is not a common time, because the rate law follows the coin that carries the energy. A carrier at its limiting speed still ages, except in the gapless limit. The deviation from Lorentz's law is of first order in the rest phase here and of second order in the single-step walk (D1-069), so the square law of D1-072 is a property of that walk and not of the class. The split-step walk and its Dirac limit with a tunable speed are known (Kitagawa and others, Phys. Rev. A 82, 033429, 2010; Mallick and Chandrashekar, Sci. Rep. 6, 25779, 2016, arXiv:1509.08851, located by search and not read); the statements here are elementary consequences of its dispersion.

Assumes [D1-007](#d1-007), [D1-059](#d1-059)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-075.md) · [test_split_step_dispersion_and_its_reduction_to_the_walk](../tests/test_dispersion.py) · [test_split_step_derivatives_are_those_of_the_eigenphase](../tests/test_dispersion.py) · [test_one_fixed_coin_gives_every_rest_phase_the_same_limiting_speed](../tests/test_dispersion.py) · [test_the_split_step_rate_follows_the_coin_that_carries_the_energy](../tests/test_dispersion.py) · [test_a_common_limiting_speed_is_not_a_common_time](../tests/test_dispersion.py) · [test_saved_tables_are_reproduced](../tests/test_dispersion.py) · [Study](../directions/d1-duration/all-gaps/README.md)

### D1-076

**No family cos(omega) = A(m) cos(k) - B(m) has a common time** · theorem · checked · novelty unknown · since 0.10.26

For a family of dispersions cos(omega) = A(m) cos(k) - B(m) with twice differentiable A and B, the rate R = d omega / d m is a function of the group velocity alone on an open set of (k, m) only if A and B are constant there. The class contains the D1-007 walk and the split-step walk with any dependence of its two coins on m.

Exact symbolic computation, with the case analysis in the study note; there is no separate written proof. The Jacobian of (v^2, R^2) in (cos k, m) has the numerator 4 A (A' c - B')(1 - (A c - B)^2) P(c) with a cubic P in c = cos(k). Its four coefficients must vanish. The leading one, A B (A A'' - A'^2), gives B = 0 or A an exponential. For B = 0 the constant coefficient is A'^2. For A an exponential the quadratic coefficient makes B an exponential as well, and the constant and linear coefficients then leave only constant A and B. D1-079 extends the statement to a momentum of rest that moves with m and to an added phase, and gives a written proof.

Assumes [D1-074](#d1-074)

[Record](../registry/d1.toml) · [test_the_two_band_condition_factorises_as_stated](../tests/test_dispersion.py) · [test_the_two_band_condition_has_only_trivial_solutions](../tests/test_dispersion.py) · [Study](../directions/d1-duration/all-gaps/README.md)

### D1-077

**Can a strictly local walk have a developable dispersion?** · question · open · novelty unknown · since 0.10.26

Is there a family of steps of finite range with a finite register, of more than two components or of range beyond one site, whose eigenphase omega(k, m) satisfies omega_kk omega_mm = omega_km^2 on an interval of rest phases, so that carriers of all those rest phases are slowed alike at equal speed?

D1-089 excludes specified local families. D1-127 extends its three two-split-step examples to all nonnegative mass-linear coefficients summing to one, including simplex boundaries. The general existence question D1-077 remains open; any next family must change a premise of that entire-trace obstruction. What is left of D1-047 after D1-074 to D1-076. Steps with exponentially decaying hopping can do it for rest phases near a given one; two-band walks of the form of D1-076 cannot. For a strictly local step exp(-i omega) is a root of a polynomial whose coefficients are Laurent polynomials in exp(i k), which is the constraint to use. D1-079 closes the two-band case of degree one, including a momentum of rest that moves with m. First calculations now: two bands with higher powers of exp(i k), as in a product of several steps; then a four-component register, for which the determinant condition can be tested on the characteristic polynomial without solving for omega. The walk of Apadula, Bisio, D'Ariano and Perinotti with the mass as a degree of freedom (J. Math. Phys. 61, 082202, 2020) has been read in part: it is the D1-007 walk itself, with the gap made a variable conjugate to proper time, and its symmetry transformations change the gap. It gives no walk with a developable dispersion and does not answer this question (D1-081). D1-082 adds a necessary condition for two bands of any range: the branch points of the dispersion must move in straight lines. A proof that no strictly local family exists would make a deviation from a common time a property of every such model; an example would be the model to move to.

Assumes [D1-074](#d1-074), [D1-076](#d1-076)

[Record](../registry/d1.toml) · [Study](../directions/d1-duration/all-gaps/README.md)

### D1-078

**Is a common time exact, or only as exact as it has been measured?** · question · open · novelty unknown · since 0.10.28

The author's position of 2026-12-02: relativity assumes a spacetime and speaks through observers, every confirmation of it rests on measurements of finite precision, and observers do not occur naturally in the universe. Read for the test of ARC-058: is the common time of different kinds of matter an exact fact, which a model has to reproduce exactly (D1-074), or an agreement of the processes of matter that is known only as far as it has been measured, so that a model with a small deviation is admissible?

Principles 1 and 2 of the hypothesis already exclude a privileged observer and a distinguished measurement, and the test of ARC-058 compares processes with processes and needs no observer (D1-050). What the statement adds is the second reading. Under it the walks of D1-069 and D1-075 are not refuted by the measured agreement of clocks; they are bounded, the single-step walk to a step below 5.7e-21 m under D1-071 (D1-072). Under the first reading the open question is D1-077. The readings differ in what counts as success: an exact developable dispersion, or a law of deviation with a scale that measurements bound and could one day find. Only in the second does a model of matter say something that could turn out false. The statement does not show that relativity needs human observers: its content can be put as relations between physical processes, and the precision of a measurement limits what is known, not what happens. Both readings are pursued. For the first, D1-079 shows that two-band walks of degree one allow no common time except an absolute one. For the second, D1-080 puts the laws of deviation of the two walks side by side and reads the same measurements through both. On 2026-12-02 the author added that what can be observed is limited by light and by perception. The cross ratio of ARC-058 does not depend on either: it is built from comparisons of two clocks at one place, made under two conditions, and needs no signal and no observer at a distance. Light enters only when the conditions are given a number, a speed (D1-071).

Assumes [D1-069](#d1-069), [D1-074](#d1-074), [D1-075](#d1-075)

Source · Session of 2026-12-02

[Record](../registry/d1.toml)

### D1-079

**In two-band walks of degree one the only common time is an absolute one** · theorem · derived · novelty unknown · since 0.10.29

Every step whose matrix is 2 x 2 unitary with only the powers exp(-i k), 1 and exp(i k) has the dispersion omega = alpha(m) + n k / 2 + Omega(k - q(m), m) with cos(Omega) = A(m) cos(kappa) - B(m). In such a family the rate R = d omega / d m is a function of the group velocity alone only if A and B are constant and alpha and q are affine in m. Then R = alpha' - q' (v - n / 2): the rate is affine in the speed, and for q' = 0 it does not depend on the motion. No family of the class slows carriers of all rest phases alike by a law that is even in the speed.

The first reading of D1-078, a common time that is exact, decided for two bands of degree one: the single-step walk with any coin, the split-step walk, and every way in which an internal energy can enter their parameters. What survives is the independent coupling of D1-044, energy without inertia, whose time motion does not change (D1-065): in this class a time shared by all kinds of matter can only be a Newtonian one. The proof uses the parity of the dispersion, the irrationality of sin(Omega)^3 in cos(kappa), and a polynomial expansion verified by exact symbolic computation. Steps with higher powers of exp(i k) and registers of more than two components are not covered (D1-077). No literature search was made.

Assumes [D1-074](#d1-074), [D1-076](#d1-076)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-079.md) · [test_the_two_band_condition_factorises_as_stated](../tests/test_dispersion.py) · [test_the_two_band_condition_has_only_trivial_solutions](../tests/test_dispersion.py) · [test_the_two_band_determinant_is_the_cubic](../tests/test_dispersion.py) · [test_absolute_time_is_the_only_common_time_of_two_bands](../tests/test_dispersion.py) · [Study](../directions/d1-duration/two-readings/README.md)

### D1-080

**Two walks, two laws of deviation, read through the same measurements** · computation · computed · novelty reformulation · since 0.10.29

Under D1-071, with speeds in units of the speed of gapless excitations, the single-step walk runs slow against special relativity by theta^2 g / 2 and the split-step walk with fixed coin phi runs fast by m tan(phi) g, with g = beta^2 / (1 - beta^2) and theta, m the rest phases. Agreement of a clock on lithium-7 ions at speed 0.338 within 2.3e-9 bounds the step at 1.90e-29 s for the first walk and the product of the step and tan(phi) at 1.80e-33 s for the second: 5.8e-33, 2.6e-33 and 1.2e-33 s for phi = 0.3, 0.6 and 1.0. A muon lifetime at Lorentz factor 29.33 may then deviate by at most 4.0e-9 in the first walk and 2.5e-7 in the second, for every phi, the ratio of the two being the ratio of the rest energies of ion and muon. The cross ratio of ARC-058 that carries these deviations is made of comparisons of two clocks at one place.

The second reading of D1-078, a common time that is only as exact as it has been measured. Both walks pass every measurement if the step is short enough, and they differ in the sign of the deviation, in its growth with the rest energy, first power against second, and in a free angle. One kind of matter at several speeds cannot tell them apart, because both laws have the same dependence on speed; two kinds at one speed can, by the sign and by the ratio of their deviations. Neither deviation has been seen. Conditional on the walks, on gap coupling and on D1-071, with measured values quoted from abstracts as in D1-072; not a prediction of the hypothesis. D1-083 adds a third published test and what a search found about comparisons of two kinds of clocks.

Assumes [D1-069](#d1-069), [D1-071](#d1-071), [D1-072](#d1-072), [D1-075](#d1-075)

[Record](../registry/d1.toml) · [test_two_walks_two_laws_of_deviation](../tests/test_dispersion.py) · [Study](../directions/d1-duration/two-readings/README.md)

### D1-081

**The rate of the single-step walk is the special-relativistic rate times the cosine of the momentum** · theorem · derived · novelty reformulation · since 0.10.30

For the D1-007 walk let E = sin(omega), P = cos(theta) sin(k) and M = sin(theta). Then E^2 = P^2 + M^2 for every gap, the group velocity is P / E, and the gap-coupled rate is R = (M / E) cos(k) = sqrt(1 - v^2) cos(k). Against the special-relativistic rate with the speed of gapless excitations a carried process is slow by the factor cos(k), whatever the gap. With a lattice spacing a the deviation is 1 - cos(p a / hbar): it depends on the momentum of the carrier alone and is of second order in the spacing.

D1-069 in one line. The vector (E, P, M) and its null condition are equations 10 and 11 of Apadula, Bisio, D'Ariano and Perinotti (J. Math. Phys. 61, 082202, 2020; arXiv:1806.03940), who use this same walk, treat the gap as a variable conjugate to proper time and find a non-linear realisation of the Poincare group that acts on the gap as well. About three fifths of the paper were read in its HTML version; the factor cos(k) was not found in that part. The walk is exactly relativistic in (E, P, M) with one speed for all gaps; what departs is that phases advance by omega and not by E, and that an internal energy is added to theta at fixed k.

Assumes [D1-007](#d1-007), [D1-059](#d1-059)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-081.md) · [test_the_walk_has_an_exact_mass_shell_and_its_rate_is_lorentz_times_cos_k](../tests/test_dispersion.py) · [Study](../directions/d1-duration/literature-common-time/README.md)

### D1-082

**A developable dispersion has branch points that move in straight lines** · theorem · derived · novelty unknown · since 0.10.30

For omega = f(u(k, m)) the determinant of D1-074 is H_omega = f'(u)^2 H_u + f'(u) f''(u) Q with Q = u_kk u_m^2 - 2 u_km u_k u_m + u_mm u_k^2. For two bands, cos(omega) = u, this reads (1 - u^2)^2 H_omega = (1 - u^2) H_u + u Q. If u is analytic in k and H_omega = 0 on an open set, every curve k*(m) of complex momenta with u = 1 or u = -1 and u_k not zero satisfies k*'' = 0: the branch points of the dispersion move along straight lines as the rest phase changes.

A necessary condition for a common time that uses only where the band edges lie in the complex momentum, for two-band steps of any range. The Dirac cone has the branch points k = +- i m. The D1-007 walk has k = +- i arcosh(1 / cos(m)), which is not affine: a second proof of D1-069. The condition is not sufficient. No literature search was made for it.

Assumes [D1-074](#d1-074)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-082.md) · [test_determinant_of_a_function_of_u_and_the_dirac_check](../tests/test_dispersion.py) · [test_branch_points_of_the_walk_do_not_move_in_straight_lines](../tests/test_dispersion.py) · [Study](../directions/d1-duration/literature-common-time/README.md)

### D1-083

**Published tests of time dilation, one kind of clock each, read through both laws** · computation · computed · novelty reformulation · since 0.10.30

Under D1-071, three published agreements of a moving clock with special relativity bound the spacing of the single-step walk through 1 - cos(p a / hbar) and the product of the step and tan(phi) of the split-step walk through m tan(phi) beta^2 / (1 - beta^2). Lithium-7 ions at speed 0.338 within 2.3e-9: 5.70e-21 m and 1.80e-33 s. Lithium-7 ions at speed 0.064 with a test-theory parameter below 8.4e-8: 1.23e-20 m and 8.4e-33 s. Muons at Lorentz factor 29.33 within 2e-3: 4.03e-18 m and 1.45e-29 s. The ions at the higher speed give the strongest bound on both laws.

Each test uses one kind of clock. The original search found no two-species test that distinguishes the laws. D1-085 later identified Pm and Pr data at one common nominal speed and assessed the missing independent reference and insufficient rate precision. Measured values are quoted and not recomputed: Botermann et al., Phys. Rev. Lett. 113, 120405 (2014), from its abstract; the bound 8.4e-8 of Reinhardt et al., Nature Physics 3, 861 (2007), second-hand, as cited in the 2014 paper, and read here as a relative deviation of the rate of that parameter times the squared speed; Bailey et al., Nature 268, 301 (1977), from its abstract. The bounds on the spacing of quantum cellular automata of Mlodinow and Brun (Phys. Rev. D 112, 074513, 2025) concern a three-dimensional walk for massless particles and a correction of first order in the spacing, from the arrival times of photons and from the isotropy of the speed of light; in the part read they use no test of time dilation and no massive carrier, so they are not bounds on these two laws.

Assumes [D1-071](#d1-071), [D1-080](#d1-080), [D1-081](#d1-081)

[Record](../registry/d1.toml) · [test_published_tests_of_time_dilation_read_through_both_laws](../tests/test_dispersion.py) · [Study](../directions/d1-duration/literature-common-time/README.md)

### D1-084

**An exactly common time on a lattice with hops of unlimited range** · theorem · derived · novelty known · since 0.10.30

For any real function P(k) the step exp(-i (P(k) Z + m X)) is unitary and commutes with translations, with the eigenphase omega = sqrt(m^2 + P(k)^2). Its rate and group velocity satisfy R^2 + v^2 / P'(k)^2 = 1, and the determinant of D1-074 is P^3 P'' / omega^4. Carriers of all rest phases are therefore slowed alike at equal speed exactly when P is linear in k. On a lattice P(k) = c k on (-pi, pi) is such a step, with Lorentz's law for every rest phase and the limiting speed c; its hopping amplitude at distance n is c / n in modulus, so it reaches every distance. No P that is periodic and differentiable is linear.

The exact reading of D1-078 has a lattice model, at the price of locality. The momentum function c k on the zone is the derivative used for lattice fermions by Drell, Weinstein and Yankielowicz (1976), recalled and not checked here; that a local lattice dispersion cannot be exactly relativistic is a commonplace of lattice field theory. With D1-079, two-band steps of degree one allow no common time but an absolute one and steps of unlimited range allow an exact one; finite range beyond degree one and larger registers are D1-077. Within this family an analytic P gives hopping that decays exponentially and no common time.

Assumes [D1-074](#d1-074)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-084.md) · [test_dirac_form_steps_have_a_common_time_only_for_a_linear_momentum_function](../tests/test_dispersion.py) · [test_the_linear_momentum_function_hops_to_every_distance](../tests/test_dispersion.py) · [Study](../directions/d1-duration/literature-common-time/README.md)

### D1-085

**Sensitivity of the stored Pr-140 and Pm-142 electron-capture pair** · computation · computed · novelty reformulation · since 0.10.31

At nominal gamma 1.43 the many-ion electron-capture rates give a moving Pm/Pr ratio of 2.329 with propagated uncertainty 0.078 for independent quoted errors. At the D1-083 lithium tolerance the leading shifts of the moving-to-rest double ratio are about -2.14e-7 and +5.32e-9 in the two walks using mass-number energy ratios. Even an ideal rest calibration leaves a shortfall of about 1.6e5 or 6.3e6 in moving precision.

This follows D1-085 and assumes the D1-080 mapping for each separate bound. A composite pion or ion needs independent effective-carrier evidence. The original measurements used hydrogen-like ions in separate series. The published rest-frame columns use the same nominal Lorentz conversion. The search found no independent rest or second-speed comparison in these sources. The model shifts use one carrier per ion, positive coin angles and the lithium tolerance as a benchmark.

Assumes [ARC-058](#arc-058), [D1-071](#d1-071), [D1-080](#d1-080), [D1-083](#d1-083)

[Record](../registry/d1.toml) · [test_moving_electron_capture_ratio_and_uncertainty](../tests/test_stored_ion_rates.py) · [test_lithium_normalised_pair_shifts_against_exact_walks](../tests/test_stored_ion_rates.py) · [Study](../directions/d1-duration/stored-ion-rates/README.md)

### D1-086

**Transfer of one finite phase clock between two resting oscillations** · theorem · derived · novelty reformulation · since 0.10.32

In a stationary state of an additive clock and probes, clock conditioning can leave coherence between two levels of a marginal probe only if their energy difference occurs in the clock spectrum of differences. A phase pointer on a finite ladder exactly serves probes with gaps omega and q omega in the specified matched history. For the same preparation with second gap q omega + delta, the total energy spread is |delta|/2 and the conditional second-probe trace distance at tick t and external epoch s is |sin(delta (t-s)/2)|. The first probe remains exact.

Partial answer to D1-057. At one clock spacing per energy unit, 32 ticks per period, q=3, delta=0.1 and s=0, trace distance first exceeds 0.1 at tick 11. The detuned preparation requires an epoch for comparison. An exactly stationary state at this detuning cannot carry the marginal probe phase. Standard quantum mechanics, a chosen coherent preparation and an assigned pointer are inputs.

Assumes [ARC-016](#arc-016)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-086.md) · [test_fixed_preparation_and_epoch_dependence](../tests/test_clock_transfer.py) · [test_first_failure_is_a_resolved_tick_of_the_calibrated_clock](../tests/test_clock_transfer.py) · [test_stationary_selection_rule_by_energy_blocks](../tests/test_clock_transfer.py) · [Study](../directions/d1-duration/fixed-clock/README.md)

### D1-087

**A fixed Fourier clock approximates the D1-056 rest decay** · theorem · derived · novelty reformulation · since 0.10.33

A 4096-level ladder is the smallest tested that certifies survival error below 0.01 through step 192, including between ticks. At preparation its error bound is 0.001255, while the observable-independent certificate first succeeds at 65536 (0.00546). The first ideal tick at or below half is 139, with first continuous passage in [138.1667, 138.2032]. Exact energy dephasing leaves the fixed return 0.0144300.

D1-057 remains open for an unprescribed, exactly stationary preparation. D1-087 answers only the finite additive ladder benchmark.

Assumes [D1-056](#d1-056), [D1-086](#d1-086)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-087.md) · [test_fixed_decay_clock_smallest_and_stationary_control](../tests/test_decay_clock.py) · [Study](../directions/d1-duration/fixed-clock/decay.md)

### D1-088

**Finite-count bounds on the calibrated step share** · computation · computed · novelty unknown · since 0.10.34

Across 56 frozen D1-039 holdouts the median upper bound on the share spans 0.65 to 0.80 at 1000 trials and 0.55 to 0.70 at 26249 trials when the nominal share is zero. The uniform-record probability of a nonempty bound below 0.05 is about 1.52e-48 and 10^-898.43 respectively.

D1-088 answers the synthetic D1-063 design for this conservative continuous-share certificate, not the optimal attainable limit. Screened in 0.10.45 (directions/d1-duration/literature-common-time/screen.md): no separate search; the binomial inversion and moment bounds are the established tools of sources B and M, and the bounds are specific to the frozen synthetic records. Novelty stays unknown.

Assumes [D1-039](#d1-039), [D1-061](#d1-061), [D1-063](#d1-063)

[Record](../registry/d1.toml) · [test_saved_share_inversion_and_frozen_endpoints](../tests/test_share_inversion.py) · [Study](../directions/d1-duration/weighted-trigger/share.md)

### D1-089

**Exact common time fails for selected higher-range local walks** · theorem · derived · novelty unknown · since 0.10.35

The three tested split-step products have non-affine complex branch points, excluding an identically vanishing Hessian on smooth resting branches with 0 < m < pi. In a four-component step with a specified mixing coin and one- and two-site shifts, the coefficient of k^2 in the Hessian determinant is -70-44 sqrt(2) at m=pi/8. The simple resting branch on 0 < m < pi/4 cannot be developable on an open patch.

D1-089 excludes specified local families. The general existence question D1-077 remains open.

Assumes [D1-074](#d1-074), [D1-082](#d1-082)

Source · proofs/D1-089.md

[Record](../registry/d1.toml) · [Proof](../proofs/D1-089.md) · [test_higher_range_branch_points_and_four_band_hessian](../tests/test_local_common_time.py)

### D1-090

**A contact-bound carrier is not determined by one rest phase** · computation · computed · novelty unknown · since 0.10.36

For distinguishable walkers with phases (0.2,0.2) or (0.2,0.4) and contact phases plus or minus pi/3 or pi/2, isolated spectrum is certified near selected bands through |K|=0.60, except for the unequal pi/3 case where the connected enclosure reaches 0.4822. Neither the summed rest phase nor the measured rest phase determines both group velocity and response to a symmetric internal phase shift.

D1-090 answers the tested D1-073 composite models, not general composition. Ion extrapolation needs a calibrated effective carrier. Screened in 0.10.45 (directions/d1-duration/literature-common-time/screen.md): bound pairs of walkers with a contact phase and their bands are known (Ahlbrecht et al., New J. Phys. 14, 073050, 2012). The comparison of group velocity with the response to an internal phase shift was not identified in the abstract. Novelty stays unknown.

Assumes [D1-007](#d1-007), [D1-071](#d1-071)

[Record](../registry/d1.toml) · [test_saved_isolation_scan_and_cut_enclosures](../tests/test_contact_pair.py) · [Study](../directions/d1-duration/common-time/contact-pair.md)

### D1-091

**A slow coin gradient changes motion and the carried phase** · computation · computed · novelty unknown · since 0.10.37

The archive phase-to-acceleration correction ratio tends to 0.28125 at speed 0.6. For gaps 0.2 and 0.4 and gradient scales 128, 256, 512 the full walk approaches both ray predictions. At scale 512 the early acceleration discrepancies are below 1 percent and the phase envelope errors per step are below 0.00261. A gapless sector translates by one site per step, independently of the field.

D1-091 answers D1-067 for the stated scalar profile: the acceleration to logarithmic clock-gradient ratio has the finite-gap factor theta cot(theta). It does not derive gravity or light bending. Screened in 0.10.45 (directions/d1-duration/literature-common-time/screen.md): walks with coins that depend on position are known to give Dirac fermions in curved space-time in the continuous limit (Di Molfetta, Brachet and Debbasch, Phys. Rev. A 88, 042301, 2013). The finite-gap factor theta cot(theta) was not identified in the abstract. Novelty stays unknown.

Assumes [D1-007](#d1-007), [D1-065](#d1-065)

[Record](../registry/d1.toml) · [test_field_response_converges_towards_the_ray](../tests/test_gradient_walk.py) · [Study](../directions/d1-duration/rate-and-inertia/field.md)

### D1-092

**Separate time-dilation bounds from primary pion and muon data** · computation · computed · novelty reformulation · since 0.10.38

The pion and muon tests have speeds 0.912774 and 0.999418 with normalized flight/rest precision 0.00246 and 0.000911. At the lithium benchmark the larger allowed signal across these speeds is only 2.48e-7. The tests give separate conditional bounds and neither match speed nor resolve a joint two-carrier fit.

This follows D1-085 and assumes the D1-080 mapping for each separate bound. A composite pion or ion needs independent effective-carrier evidence.

Assumes [D1-080](#d1-080), [D1-085](#d1-085), [D1-090](#d1-090)

[Record](../registry/d1.toml) · [test_primary_flight_screen_requires_matched_speed_and_more_precision](../tests/test_flight_dilation.py) · [Study](../directions/d1-duration/stored-ion-rates/pion-muon.md)

### D1-093

**A matched journey clock can miss the rest survival prediction** · computation · computed · novelty unknown · since 0.10.40

At g=0.022 the single-plateau journey with a one-step ramp reads 64.126 rest steps. Its parent survival is 0.374885 against a rest prediction of 0.467793. The largest actual-age residual falls below 0.00770 and 0.00140 for eight- and 32-step ramps.

Sharp switching gives a 9.29 percentage point rest-prediction error. All 20 eligible comparisons between moving routes lie below one point. Screened in 0.10.45 (directions/d1-duration/literature-common-time/screen.md): that an accelerated decaying system departs from the ideal-clock formula is argued in quantum field theory by Lorek, Louko and Dragan (Class. Quantum Grav. 32, 175003, 2015) through the Unruh effect, a different mechanism from the switching of this walk. Novelty stays unknown.

Assumes [D1-007](#d1-007), [D1-012](#d1-012)

[Record](../registry/d1.toml) · [test_abrupt_switch_misses_rest_and_smooth_pairs_stay_below_threshold](../tests/test_journey_decision.py) · [Study](../directions/d1-duration/matched-journeys/README.md)

### D1-094

**A fourth bound boson can increase the disagreement between two probes** · computation · computed · novelty unknown · since 0.10.41

At U/J=2 and common speed 0.107933 the absolute difference between the normalized one-site and two-site hopping probes grows from 0.01308 for three bosons to 0.06488 for four. The increase exceeds the sum of the two ring-size uncertainty estimates.

Four of nine strength–speed combinations resolve an increase from three particles to four. The other five leave the trend unresolved. Screened in 0.10.45 (directions/d1-duration/literature-common-time/screen.md): exact bands, effective masses and largest group velocities of bound states of n quanta on such lattices are known (Scott, Eilbeck and Gilhøj, Physica D, 1994, arXiv:hep-th/9406147). The comparison of two hopping probes at matched speed was not identified in the abstract. Novelty stays unknown.

[Record](../registry/d1.toml) · [test_three_to_four_increases_exceed_size_sensitivity](../tests/test_boson_decision.py) · [Study](../directions/d1-duration/boson-probes/README.md)

### D1-095

**Is the time of matter a second time, and is the description five-dimensional?** · question · open · novelty unknown · since 0.10.47

The author's question of 2026-12-02: there may be a second time, and the description may then need five dimensions. Read through the walk: the eigenphase of a carrier is omega(k, m), its group velocity is the derivative in the momentum k and the rate of a carried process is the derivative in the rest phase m (D1-065). The time carried by matter therefore stands to the rest phase as position stands to momentum. Is this carried time an independent coordinate, conjugate to mass, beside the time of the description, and does treating it as a fifth dimension predict anything that the four-dimensional description does not: for a carrier in a superposition of rest phases, which is what a clock is (D3-014), and for the criterion of a common time (D1-074), a condition on the surface omega over k and m?

The idea has precedents, read as abstracts. Greenberger, J. Math. Phys. 11, 2329 (1970), makes proper time an extra degree of freedom with mass as its conjugate, starting from the gravitational red shift. Wesson's space-time-matter theory relates a fifth coordinate to the rest mass of a particle (arXiv:gr-qc/0302092). Bars' two-time physics has two times in 4+2 dimensions, removed from observation by a gauge symmetry (arXiv:hep-th/0606045). Apadula, Bisio, D'Ariano and Perinotti treat the gap of the D1-007 walk as conjugate to proper time (D1-081). In standard quantum mechanics a fixed mass cannot be superposed, which freezes the fifth direction; internal energy unfreezes it for clocks. First calculation: for a carrier in a superposition of two rest phases, the packet in the variable conjugate to m, whether its centre is the carried time of D1-065 and whether its width limits the resolution of the clock. The question changes the hypothesis only if the fifth coordinate gives an observable that the four-dimensional description lacks. 0.10.48: D1-099 answers it for one band of a carrier. The carried time is the Fourier conjugate of the rest phase and gives a geometric reading of D1-074, and no observable beyond the four-dimensional description. Open beyond that: several bands and interacting carriers. Since 0.10.54 the supplement paradox P03 (D1-106) sets the fifth coordinate of D1-099 against the Page-Wootters construction: it is the Page-Wootters clock read in the rest phase for a carrier at rest, and differs from it for a moving carrier.

Assumes [D1-065](#d1-065), [D1-074](#d1-074)

Source · Author, session of 2026-12-02

[Record](../registry/d1.toml)

### D1-096

**A static field acts on a carrier by scaling its gap** · assumption · assumed · novelty known · since 0.10.47

In a static gravitational field the gap of every carrier of the walk at the position x is theta(x) = q b(x), with one positive function b for all carriers and q the label of the carrier. The field enters the step in no other way.

The profile used in D1-091, read as a model of the red shift and of free fall. It is the scale of matter of D3-002 placed on the lattice (Dicke's change of units). It is not derived from a source, and it does not deflect a gapless excitation, so by D3-004 it is no model of all of gravity.

Assumes [D1-007](#d1-007), [D3-002](#d3-002)

[Record](../registry/d1.toml) · [Study](../directions/d1-duration/free-fall/README.md)

### D1-097

**In a field that scales the gap, the red shift is universal and free fall is not** · theorem · derived · novelty reformulation · since 0.10.47

Under D1-096, in the ray limit of the walk cos(omega) = cos(k) cos(theta): the rate of a resting clock is proportional to b(x) for every carrier; a carrier at rest has the weight theta (ln b)' and the inertia tan(theta), and accelerates by -(ln b)' theta cot(theta), which is the general-relativistic acceleration for that clock gradient times theta cot(theta) = 1 - theta^2/3 - ...; two carriers fall with the relative difference 2 (f_A - f_B) / (f_A + f_B), f = theta cot(theta), equal to (theta_B^2 - theta_A^2) / 3 to leading order.

The acceleration is the one D1-091 computed. New here are the separation into weight and inertia, the exact universality of the red shift and the contrast between carriers. For rest phases 0.2 and 0.4 the contrast is 0.04195; packets of the full walk give 0.002, 0.034 and 0.038 for fields of scale 128, 256 and 512. That a modified dispersion makes free fall depend on the mass is known (arXiv:2404.18811, arXiv:1303.1256, read as abstracts). The field is an input and the ray limit is assumed.

Assumes [D1-007](#d1-007), [D1-059](#d1-059), [D1-096](#d1-096), [D1-091](#d1-091)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-097.md) · [test_ray_equations_give_universal_red_shift_and_gap_dependent_fall](../tests/test_walk_fall.py) · [test_leading_contrast_is_a_third_of_the_difference_of_squares](../tests/test_walk_fall.py) · [test_full_walk_packets_of_two_gaps_fall_differently](../tests/test_walk_fall.py) · [Study](../directions/d1-duration/free-fall/README.md)

### D1-098

**Measured free fall bounds the step of the single-step walk, by an amount set by what one carrier is** · computation · computed · novelty reformulation · since 0.10.47

Under D1-096, D1-071 and the leading term of D1-097. If each atom is one carrier, the MICROSCOPE contrast of TA6V and PtRh10, within 6.88e-15 at the two-sided 95 percent level with its errors added in quadrature, bounds the step at 5.58e-34 s (1.67e-25 m), and the Eot-Wash contrast of Be and Ti, within 3.83e-13, at 1.61e-32 s. The step allowed by the lithium-7 clock of D1-080 in the same reading is 1.90e-29 s, larger by a factor of 34,000; at the free-fall bound that clock may deviate by at most 2.0e-18 and the muon lifetime of D1-080 by 3.4e-18. If protons, electrons and neutrons keep gaps of their own, with weights and inertias added and any coupling of the binding energy, the bound on x of ARC-105 gives 4.03e-29 s, and 5.67e-29 s for hydrogen atoms and neutrons. A body of one kilogram taken as one carrier has no rest phase below pi/2 unless the step is below 1.84e-51 s. With the measured fall of 9.80665 m/s^2, two resting clocks one millimetre apart differ in rate by 1.091e-19.

Answers the first iteration of the queue of 0.10.45. In the reading in which the clock bound was obtained, free fall and not clock comparison tests the single-step walk. The bound moves by five orders of magnitude with the answer to D1-073. Nominal alloy recipes; resolving the platinum isotopes changes the mean squared mass by less than 0.1 percent. The clock bound has not been computed for separate constituents. The method, a mass-dependent fall from a modified dispersion bounded by MICROSCOPE, is known (arXiv:2404.18811, abstract). The split-step walk and a source for the field are not treated. 0.10.48: by D1-100 the second-order law behind these bounds does not hold for the contact-bound state of D1-090. The bounds stand for single carriers and for free constituents; for bound matter they are not established. 0.10.51: these bounds assume the walk as a fundamental lattice. Collins et al. (PRL 93, 191301, 2004) show that interactions with a preferred frame generate Lorentz violation at the percent level unless fine-tuned. Mlodinow and Brun (PRD 112, 074513, 2025) bound the spacing of a three-dimensional automaton through a first-order anisotropy. The gapless excitation of this one-dimensional walk has no dispersion, so their gamma-ray bound does not apply here; a three-dimensional extension is not computed.

Assumes [D1-097](#d1-097), [D1-071](#d1-071), [D1-080](#d1-080), [ARC-105](#arc-105)

[Record](../registry/d1.toml) · [test_step_bounds_from_the_earth_source_contrasts](../tests/test_walk_fall.py) · [test_free_fall_against_the_clock_bound_in_the_same_reading](../tests/test_walk_fall.py) · [test_constituent_reading_is_weaker_than_the_clock_bound](../tests/test_walk_fall.py) · [test_a_kilogram_as_one_carrier_and_the_red_shift_of_a_millimetre](../tests/test_walk_fall.py) · [Study](../directions/d1-duration/free-fall/README.md)

### D1-099

**The time carried by matter as a fifth coordinate: a common time is the absence of independent spreading in it** · theorem · derived · novelty reformulation · since 0.10.48

Let omega(k, m) be the eigenphase of a carrier and s the coordinate conjugate to the rest phase m, as x is to k. A Gaussian packet of covariance Sigma in (k, m) has its centre in (x, s) at t times the mean gradient of omega, so s / t is the rate omega_m of a carried process (D1-065), and its covariance is exactly Sigma^-1 / 4 + t^2 Cov(grad omega), which is Sigma^-1 / 4 + t^2 H Sigma H to second order in the widths, H the Hessian. The growth has the rank of H: it lies in one direction of the (x, s) plane exactly when det H = 0, the local criterion of D1-074. For omega = sqrt(k^2 + m^2) the smaller growth eigenvalue is of fourth order in the width w; for the walk det H = -sin^2 k sin^2 m / sin^4 omega and it tends to 0.0162 w^2 at (0.45, 0.3). At t = 0 the widths obey sigma_s sigma_m >= 1/2, and two rest phases Delta apart resolve carried times pi / Delta apart. Every quantity is a function of omega(k, m): the fifth coordinate gives no observable that the four-dimensional description lacks.

Answers D1-095 for one band of a carrier: the second time is the Fourier conjugate of the rest phase and adds a geometric reading of D1-074, not a prediction. Precedents read as abstracts only: Greenberger, J. Math. Phys. 11, 2329 (1970); Wesson, arXiv:gr-qc/0302092; Bars, arXiv:hep-th/0606045. One scalar band; the two-component eigenvector of the walk is ignored; the numerical cases use uncorrelated widths.

Assumes [D1-065](#d1-065), [D1-074](#d1-074), [D1-095](#d1-095)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-099.md) · [test_packet_in_position_and_carried_time_has_centre_at_the_gradient_and_covariance_sigma_inverse_over_four_plus_t2_hessian_sigma_hessian](../tests/test_quantum_units.py) · [test_dirac_dispersion_spreads_in_one_direction_of_position_and_carried_time_only](../tests/test_quantum_units.py) · [test_walk_dispersion_spreads_in_both_directions_of_position_and_carried_time](../tests/test_quantum_units.py) · [test_carried_time_resolution_of_a_gaussian_packet_and_a_two_level_clock](../tests/test_quantum_units.py) · [Study](../directions/d1-duration/fifth-coordinate/README.md)

### D1-100

**A contact-bound pair falls by none of the readings of a composite carrier, with a deviation of first order in the step** · computation · computed · novelty reformulation · since 0.10.48

In the contact-bound state of D1-090 (gaps 0.2, 0.2 and 0.2, 0.4; contact phases of size pi/3 and pi/2; ray limit for the centre assumed) in a field that scales the gaps (D1-096), the fall factor, weight times inverse inertia, is 0.58 to 0.77. One carrier with the measured rest phase, one carrier with the summed rest phase, and separate constituents give 0.88 to 0.99. The red-shift exponent is 0.08 to 0.89 and not 1. With the gaps multiplied by lambda at a fixed contact phase, the deviation of the fall factor from 1 is 0.23 to 0.42, 0.13 to 0.20, 0.067 to 0.101 and 0.034 to 0.050 for lambda = 1, 1/2, 1/4, 1/8: it halves with lambda, order 0.96 to 1.01 between the last two, and is 0.8 to 1.75 times the rest phase of the pair, where every reading gives 0.002 or less. The deviation of the red-shift exponent at lambda = 1/8 is 0.03 to 0.08. If the contact phase is scaled like the gaps the fall factor at lambda = 1/8 is 0.18 to 1.85. Neither step bound of D1-098 is selected.

Answers D1-073 for this bound state only. The protocol was committed before any pair was computed (6e210b3); the small-step addendum was written after that first result and committed before its numbers (b94402c). By the letter of the addendum the limit of a unit fall factor is not established: its threshold of 0.02 at lambda = 1/8, set expecting second order, is not met, the rings differ by up to 0.0031 where 0.001 was required, and one red-shift deviation is not monotonic. The limit is an extrapolation of a first-order trend. The state is deeply bound: for equal gaps its rest phase tends to the sum of the gaps times sin(|phi|/2), so half or more of it is binding, and it grows out of the band with one walker at negative frequency. The contact has the range of one site, which may be the origin of the first-order term (a conjecture). A weakly bound pair, an interaction with a range of its own and a two-particle simulation in a gradient were not computed. If atoms fell with a deviation of one rest phase, MICROSCOPE would bound the step at 3.5e-41 s; that is an illustration and not a result about atoms. No literature search was made; the bound pair of walkers is from Ahlbrecht et al. (arXiv:1105.1051). 0.10.49: D1-101 finds the first-order deviation also for weak binding, 0.2 to 13 percent of the summed gap, so it does not belong to deep binding alone. 0.10.51: the general lesson is known. A form of energy that contributes to passive and inertial mass differently violates the weak equivalence principle for composites, and by energy conservation makes the red shift depend on the clock (Schiff's conjecture, Nordtvedt, Haugan 1979; Will, Living Rev. Relativ. 17, 4, 2014). The computations for the walk are new. Novelty changed from unknown to reformulation.

Assumes [D1-090](#d1-090), [D1-096](#d1-096), [D1-097](#d1-097), [D1-073](#d1-073)

[Record](../registry/d1.toml) · [test_single_carrier_control_reproduces_weight_theta_and_inertia_cot_theta](../tests/test_composite_fall.py) · [test_free_pair_control_adds_weights_and_quarter_inverse_inertias](../tests/test_composite_fall.py) · [test_exact_derivatives_agree_with_finite_differences_at_two_steps](../tests/test_composite_fall.py) · [test_decision_per_case_is_neither_reading_for_both_variants](../tests/test_composite_fall.py) · [test_red_shift_exponent_of_the_pair_deviates_from_one](../tests/test_composite_fall.py) · [test_fall_deviation_of_the_pair_is_of_first_order_in_the_step_when_the_contact_phase_is_fixed](../tests/test_composite_fall.py) · [test_red_shift_of_the_pair_approaches_the_universal_one_at_first_order](../tests/test_composite_fall.py) · [test_scaling_the_contact_phase_with_the_field_does_not_restore_free_fall](../tests/test_composite_fall.py) · [test_rest_phase_of_the_equal_pair_tends_to_the_sum_of_gaps_times_the_sine_of_half_the_contact_phase](../tests/test_composite_fall.py) · [test_first_order_deviation_of_atoms_would_bound_the_step_near_the_planck_scale](../tests/test_composite_fall.py) · [Study](../directions/d1-duration/composite-fall/README.md)

### D1-101

**A weakly bound pair also falls with a deviation of first order in the step, proportional to the contact phase** · computation · computed · novelty reformulation · since 0.10.49

For the weakly bound state of the contact pair of D1-090, with gaps lambda (0.2, 0.4) for lambda = 1 to 1/8 and an attractive contact phase of size 0.1 to 0.8 (binding 0.2 to 13 percent of the summed gap), in variant A (the field of D1-096 scales the gaps and not the contact phase) and with the ray limit for the centre assumed: 1 - F_A is of first order in lambda (order 1.00 to 1.10 between lambda = 1/4 and 1/8). Its excess over the second-order value of separate constituents is 0.26 |phi| lambda to within 5 percent, so separate constituents are not the weak-binding limit at any phase computed. The red-shift deviation 1 - E_A does not shrink with lambda; it is 0.3 to 0.6 of the binding fraction.

Answers the first branch of D1-100: the first-order deviation is not confined to deep binding. The protocol was committed before any number of this study was computed (01a4f9b). Its deviations are listed in the note, among them a corrected tracking rule after a first run followed a continuum level. Equal gaps and variant B were not run, nor were an interaction with a range of its own or a contact phase shrinking with the step. The positive contact phase also binds, with anomalous numbers that are not interpreted. Binding fractions are far above those of atoms. The red-shift deviation of zero order is what variant A puts in, a binding that the field does not slow. The conjecture that only a field acting on the whole step makes bound matter obey the equivalence principle is recorded in the note, not tested. No literature search was made. 0.10.50: D1-102 tests the conjecture of the note in the ray limit. A field that scales the whole step makes the red shift universal, and a smaller first-order deviation of the fall remains in the inertia of the binding. 0.10.51: the general lesson is known. A form of energy that contributes to passive and inertial mass differently violates the weak equivalence principle for composites, and by energy conservation makes the red shift depend on the clock (Schiff's conjecture, Nordtvedt, Haugan 1979; Will, Living Rev. Relativ. 17, 4, 2014). The computations for the walk are new. Novelty changed from unknown to reformulation.

Assumes [D1-090](#d1-090), [D1-096](#d1-096), [D1-097](#d1-097), [D1-100](#d1-100)

[Record](../registry/d1.toml) · [test_sparse_path_reproduces_the_dense_derivatives_of_a_deeply_bound_state](../tests/test_weak_pair.py) · [test_free_pair_control_gives_summed_weight_and_inverse_inertia](../tests/test_weak_pair.py) · [test_weak_state_lies_just_below_the_threshold_and_is_localized_on_a_converged_ring](../tests/test_weak_pair.py) · [test_a_cheap_point_is_reproduced_from_the_saved_table](../tests/test_weak_pair.py) · [test_order_in_lambda_of_the_fall_deviation_is_first_order_at_every_phi](../tests/test_weak_pair.py) · [test_first_order_coefficient_vanishes_like_the_contact_phase_and_not_like_the_binding_fraction](../tests/test_weak_pair.py) · [test_reading_ii_is_not_the_weak_binding_limit_at_phi_02](../tests/test_weak_pair.py) · [test_red_shift_deviation_follows_the_binding_fraction_and_not_the_step](../tests/test_weak_pair.py) · [test_state_is_connected_to_the_threshold](../tests/test_weak_pair.py) · [Study](../directions/d1-duration/weak-pair/README.md)

### D1-102

**A field that scales the whole step makes the red shift universal and leaves free fall to the inertia of the binding** · computation · computed · novelty reformulation · since 0.10.50

Let a static field multiply every phase of the step by b(x), so that in the ray limit a state of eigenphase w(K) has the Hamiltonian b(x) w(K). Then the rate of every carried process is b times its rate without the field, for any bound state; a gapless excitation moves at the speed b; and a state at rest accelerates by -b b' w0 J, which is the general-relativistic acceleration of the metric b^2 dt^2 - dx^2 times w0 J, the rest phase times the inverse inertia. For the weakly bound contact pair of D1-101 at lambda = 1/8, 1 - w0 J exceeds the one-carrier value 1 - w0 cot(w0) by 0.0012, 0.0032, 0.0066 and 0.0129 for |phi| = 0.1, 0.2, 0.4, 0.8; for |phi| = 0.4 and 0.8 the excess halves with lambda (orders 0.93 and 0.99).

Tests the coordinator's conjecture of D1-101 in the ray limit, from the saved table and without a new simulation. A field acting on the whole step removes the non-universal red shift of bound matter. A first-order deviation of the fall remains, in the inertia of the binding, smaller than in variant A. For |phi| = 0.1 and 0.2 the excess is not yet in its asymptotic regime. That the rest and kinetic masses of a bound state differ on a lattice is known from lattice QCD (El-Khadra, Kronfeld and Mackenzie, Phys. Rev. D 55, 3933 (1997); recalled, not checked). The step U^b(x) is not constructed as a walk here, and the ray limit is assumed. Such a field acts on motion, as a lapse does, and is no longer a field acting on matter alone.

Assumes [D1-101](#d1-101), [D1-097](#d1-097)

[Record](../registry/d1.toml) · [test_a_field_that_scales_the_whole_step_gives_a_universal_red_shift_and_the_fall_factor_w0_j](../tests/test_weak_pair.py) · [test_inertia_of_the_weakly_bound_pair_differs_from_its_rest_phase_at_first_order](../tests/test_weak_pair.py) · [Study](../directions/d1-duration/weak-pair/README.md)

### D1-103

**Tunnelling on the walk: the carried time is a mass-coupled Buettiker clock, non-negative and never faster than coordinate time** · computation · computed · novelty reformulation · since 0.10.54

On the walk cos omega = cos k cos theta with a barrier of L sites where theta = theta_b > theta_0, at quasi-energy omega in (theta_0, theta_b), let the carried time be tau_theta = -d arg t / d theta_b at fixed omega, the response of the transmitted amplitude to the rest phase inside the barrier. On 108 cases (theta_0 in {0.1, 0.2}, theta_b in {0.3, 0.5, 0.8}, L from 1 to 32, three omega), 46 of them opaque (T < 0.01): tau_theta is positive in every case (smallest 0.111 ticks), never exceeds the potential-coupled Buettiker time tau_y (ratio 0.104 to 0.911), and satisfies the sum rule T tau_theta^T + R tau_theta^R = sum over the barrier of <psi|X|psi> per unit flux to 6e-10. The phase time saturates with L (tau_phi(32)/tau_phi(16) at most 1.0023 in the five opaque pairs) and is shorter than the light-crossing time L in 43 of the 46 opaque cases, while the amplitude beyond the light cone of the walk is exactly zero. In opaque barriers tau_theta/tau_y tends to tan(omega)/tan(theta_b) (D1-104).

Supplement paradox P01, frozen protocol paradoxes/P01/protocol.md. The walk reproduces the tunnelling-time paradox and its known resolution: the Hartman saturation of the phase time looks faster than light, the front does not. The carried clock is the local Larmor time of Buettiker with the clock coupled to the mass term (scalar density) instead of the potential; the literature screen found no prior definition of that clock for a walk or of a mass-coupled Larmor time, which is absence of evidence only. Questions Q1 to Q3 of the protocol hold, so D1-064 needs no qualification here. One frozen requirement was not met: the delay of a packet with momentum width 0.02 agreed with tau_phi - L/v within 10 % in 3 of 16 cases, because the barrier filters the spectrum (with width 0.005, 12 of 16). The verdict does not depend on it. Computed by a delegated agent and replicated by a second agent with an open-system solver in 40-digit arithmetic to 4e-10.

Assumes [D1-071](#d1-071)

[Record](../registry/d1.toml) · [test_unitarity_and_sum_rules](../paradoxes/P01/test_p01.py) · [test_light_cone_on_a_small_ring](../paradoxes/P01/test_p01.py) · [test_continuum_error_falls_with_epsilon](../paradoxes/P01/test_p01.py) · [test_saved_grid_is_reproduced](../paradoxes/P01/test_p01.py) · [test_open_system_case_and_sum_rules](../paradoxes/P01/test_replication.py) · [Study](../paradoxes/P01/README.md)

### D1-104

**Under a barrier the clock of matter runs at tan(omega)/tan(theta_b) of coordinate time, the mirror of tan(theta)/tan(omega) in free flight** · theorem · checked · novelty unknown · since 0.10.54

For the uniform walk with rest phase theta_b at a quasi-energy omega inside its gap (omega < theta_b), the decaying eigenvector chi (k = i kappa, cosh kappa = cos omega / cos theta_b) has <chi|X|chi>/<chi|chi> = tan(omega)/tan(theta_b). For a propagating wave the same rate, d omega / d theta at fixed k, is tan(theta)/tan(omega). Consequently, in a long opaque barrier the carried time and the Buettiker time obey tau_theta/tau_y -> tan(omega)/tan(theta_b) < 1: the clock of matter keeps running under the barrier, slower than the Buettiker (Larmor in-plane) time. The continuum (Dirac) limit of both rates is m/E in free flight and E/m under the barrier.

Derived by the independent replication of P01 (sin omega / (sin theta_b cosh kappa) with cosh kappa = cos omega / cos theta_b) and checked numerically to ten digits; the opaque ratio reaches it to 1e-9 by L = 32 or 64. The protocol compared the opaque ratio with the small-angle form omega/theta_b; the ratio of the two lies between 0.797 and 0.994 over the opaque cases, so the small-angle form is up to about 20 % off at the larger angles. No written proof in proofs/ yet, hence checked and not derived. The Dirac form E/m follows in two lines from the evanescent Dirac spinor; the lattice form tan(omega)/tan(theta_b) was not found in a source, and the clock coupled to an arbitrary operator goes back to Leavens and Aers and to Sokolovski and Baskin. Since the review of 0.10.55 (reviews/): Q1 and Q2 of P01 follow from this weight lying in (0, 1) and from |psi^dagger X psi| <= psi^dagger psi, so they are consequences of the definition of the carried clock, checked numerically. Searched again on 2026-12-03 (issue #11): neither Viana Gomes and Peres (2008) nor Matulis et al. (2012) defines a time on a Dirac mass barrier or states the weight E/m; the novelty stays unknown (paradoxes/P01/literature.md).

Assumes [D1-103](#d1-103)

[Record](../registry/d1.toml) · [test_evanescent_weight_is_tan_ratio](../paradoxes/P01/test_replication.py) · [test_uniform_walk_is_free_flight](../paradoxes/P01/test_replication.py) · [Study](../paradoxes/P01/README.md)

### D1-105

**Time of arrival on the walk depends on the detector: the ticks of matter do not fix it without a detector model** · computation · computed · novelty known · since 0.10.54

A positive-band packet on the walk meets a detector at site D that removes a fraction gamma of the amplitude on D at every tick (the statistics of a unitary coupling to a fresh detector mode). On 12 states (single packets with theta in {0.1, 0.3}, v0 in {0.3, 0.6}, sigma_x in {10, 30}, and two-packet superpositions), the normalised first-detection distributions for gamma = 0.03 and gamma = 1 differ in total variation by more than 0.05 in 11 states (largest 0.407). At gamma = 0.01 the distribution follows the density at the detector, rho_D (distance 0.0009 to 0.016); at gamma = 1 it follows none of the lattice flux, the Kijowski form with the walk dispersion, rho_D and the local kinetic density. For these states the detection probability grows with gamma. At gamma = 1 a plane wave of group velocity v is detected with probability 2v/(1+v) and reflected with probability (1-v)/(1+v), so slow carriers are reflected rather than detected; the average of 2v/(1+v) over each packet gives its detection probability. No detection occurs before the light cone (earliest at least 85 ticks after it).

Supplement paradox P02, frozen protocol paradoxes/P02/protocol.md. The walk needs a detector model like ordinary quantum mechanics, so time carried by matter does not settle the arrival-time question on its own; the result is the lattice instance of the first-detection literature (Gruenbaum et al. 2013, Friedman, Kessler and Barkai 2017, Thiel et al. 2018). The weak-coupling agreement with rho_D is nearly a tautology (F = gamma rho_D to first order). Control C4 failed in three of four states: the mean arrival of J and of the Kijowski form missed (D - x0)/v0 by up to 23 % because the |a|^2-average of 1/v diverges at small k; the premise of a narrow momentum distribution does not hold there. The continuum Zeno limit requires the sampling interval to go to zero, which a fixed tick does not do; the reflection of slow carriers by one absorbing site is its lattice form. That formula and the replication (renewal recursion and sparse non-unitary powers, agreeing with the saved summary to 4e-9 to 8e-4 relative) are by an independent implementation. The formula 2v/(1+v) is elementary and likely implicit in the absorbing-walk literature (Bach et al. 2004, Konno et al. 2003, Kuklinski and Kon 2019; reflection by strong absorbers in Muga et al. 2004); it is not claimed as new. No backflow appears in these states because the two components of the two-packet states no longer overlap at the detector (review of 0.10.55).

Assumes [D1-071](#d1-071)

[Record](../registry/d1.toml) · [test_norm_conserved](../paradoxes/P02/test_p02.py) · [test_flux_sum_rule](../paradoxes/P02/test_p02.py) · [test_light_cone](../paradoxes/P02/test_p02.py) · [test_summary_cells_reproduce](../paradoxes/P02/test_p02.py) · [test_renewal_equals_sparse_matrix_powers](../paradoxes/P02/test_replication.py) · [test_pdet_and_tv_against_known_values](../paradoxes/P02/test_replication.py) · [test_projective_detection_of_a_packet_is_the_average_of_two_v_over_one_plus_v](../paradoxes/P02/test_replication.py) · [Study](../paradoxes/P02/README.md)

### D1-106

**The walk as a Page-Wootters history; the fifth coordinate of D1-099 is the Page-Wootters clock for a carrier at rest only** · computation · computed · novelty reformulation · since 0.10.54

For the walk, the history state N_t^{-1/2} sum_n |n> (x) U^n |psi> on a cyclic clock of N_t ticks has the constraint defect N_t^{-1/2} ||U^{N_t} psi - psi|| (equal to the closed form to 1.5e-14; zero on commensurate rings such as theta = pi/4 with 4 sites and 8 ticks), and its conditional states are U^n psi to 1.3e-13. Conditioning on a first reading gives zero probability for any later reading (the objection of Kuchar), and a memory qubit in the Giovannetti-Lloyd-Maccone construction restores the sequential probabilities to 1.4e-14. For a carrier in a superposition of two rest phases, the D1-099 description conditioned on the carried time s equals the Page-Wootters state with the clock replaced by the rest-phase count (s = -n d omega/d theta) to 5e-15 at rest, and differs for a moving carrier (distance 0.020 at k = pi/8 up to a global phase), because omega is not linear in theta.

Supplement paradox P03, frozen protocol paradoxes/P03/protocol.md. The history state of a one-dimensional walk was built by Lomoc et al. (2022, see paradoxes/P03/literature.md), so H1 and H2 are known. H3 places D1-099: its fifth coordinate is the Fourier variable of the mass label already carried by the matter, not an added clock register; it coincides with a Page-Wootters rest-phase clock at rest, where omega = theta, and not for a moving carrier. Whether this corresponds to the det H = 0 condition of D1-099 is a conjecture that was not computed (review of 0.10.55). The sign of the D1-099 phase is the conjugate of the Page-Wootters convention. Answers part of D1-095.

Assumes [D1-099](#d1-099)

[Record](../registry/d1.toml) · [test_defect_equals_closed_form_and_conditional_states_equal_powers](../paradoxes/P03/test_p03.py) · [test_two_time_probabilities_naive_zero_memory_equals_sequential](../paradoxes/P03/test_p03.py) · [test_carried_time_conditional_equals_clock_conditional_at_rest_only](../paradoxes/P03/test_p03.py) · [Study](../paradoxes/P03/README.md)

### D1-107

**The walk is exactly reversible; reversing the clock of matter with an error delta theta destroys the echo in the known Gaussian and golden-rule regimes** · computation · computed · novelty known · since 0.10.54

On a ring of 2048 sites the walk returns to its initial state under the exact inverse step to 1.1e-13 after 1000 ticks, and the coarse-grained position entropy returns to zero; the walk has no arrow of time. If the reversal uses theta + delta theta everywhere, the Loschmidt echo decays as a Gaussian in n delta theta for small delta theta; with an independent random error in [-delta, delta] at every site it decays exponentially at a rate proportional to delta^p with p = 1.97 (theta = 0.1) and 1.86 (theta = 0.5). The echo after 1000 ticks halves at delta theta = 3.13e-3 (uniform) and 3.90e-2 (disordered) for theta = 0.1, and 1.42e-3 and 3.31e-2 for theta = 0.5.

Supplement paradox P04, frozen protocol paradoxes/P04/protocol.md, verdict out of reach: a unitary model inherits the objection of Loschmidt. The regimes are those of Peres (1984) and Gorin et al. (2006): for a uniform error the walk stays translation invariant and the decay is dephasing of its plane waves in an integrable system (Gaussian at short times, then a slow tail; Prosen and Znidaric 2002), and for a disordered error it is the golden-rule decay (Jacquod, Silvestrov and Beenakker 2001); Jalabert and Pastawski (2001) concerns chaotic systems. One frozen requirement failed: the slope of the entropy against ln n was 0.489 and 0.836, not within 0.1 of 1; the expectation of ballistic spreading in the protocol ignored that at small theta the probability sits in the fronts. The uniform-error echo at the halving values was recomputed independently by the coordinator in momentum space (0.5001 and 0.5006).

Assumes [D1-071](#d1-071)

[Record](../registry/d1.toml) · [test_exact_reversal](../paradoxes/P04/test_p04.py) · [test_small_echo_is_gaussian](../paradoxes/P04/test_p04.py) · [test_disorder_is_exponential_with_delta_squared](../paradoxes/P04/test_p04.py) · [test_csv_cells_reproduce](../paradoxes/P04/test_p04.py) · [Study](../paradoxes/P04/README.md)

### D1-108

**The quantum twin paradox on the walk: for packets at rest the visibility follows the law of Zych et al.; for moving packets it follows ordinary wave-packet kinematics** · computation · computed · novelty reformulation · since 0.10.54

A walk carrier whose internal state is an equal superposition of two rest phases theta_2 = theta_1 (1 + eta) is sent along two paths. For two packets at rest at field strengths differing by a fraction beta (eta, beta in {1e-3, 1e-2}), the visibility follows |cos(Delta phi / 2)| with Delta phi from the carried phases to 3.5e-6 over 4000 ticks, and its first zero falls within 5.7e-4 of the prediction. For a packet moving at v = 0.3 against one at rest, the visibility departs from the |cos| law averaged over momenta by up to 0.022; a coherent wave-packet prediction that keeps the coherent momentum average, the different group velocities of the two internal levels and the spinor overlaps reproduces it to 1e-12. The map of D3-015 gives the first zero for strontium at 1 m as 10.676 s.

Supplement paradox P14, frozen protocol paradoxes/P14/protocol.md, against Zych, Costa, Pikovski and Brukner, Nat. Commun. 2, 505 (2011). For the moving case the frozen rules gave the verdict new, with review; the review (an independent replication in real space) showed the disagreement is the known wave-packet kinematics that the prediction of the protocol omitted, so the paradox verdict is known by literature (kinematic corrections to clock interferometry: Roura 2020, Loriani et al. 2019). Since the review of 0.10.55 both verdicts are stated side by side: the frozen outcome for case V is new, the simple |cos| law with the carried proper time fails for moving packets, and the extended prediction is in effect the exact overlap of two Gaussian evolutions, so its 1e-12 agreement is a consistency check, not a test. At rest omega = theta, so case S compares the rest phase with itself up to the momentum spread, and its first zero is an extrapolation. The internal clock is a rest phase, so no added rule is needed for the which-path information. Case S is a weak test: the largest loss of visibility within 4000 ticks is 1.8e-3.

Assumes [D1-071](#d1-071), [D1-097](#d1-097), [D3-015](#d3-015)

[Record](../registry/d1.toml) · [test_cos_law_in_case_s_on_a_short_run](../paradoxes/P14/test_p14.py) · [test_first_zero_of_case_s_matches_the_prediction](../paradoxes/P14/test_p14.py) · [test_strontium_first_zero_is_10_676_seconds](../paradoxes/P14/test_p14.py) · [test_case_v_matches_coherent_not_plain_zych](../paradoxes/P14/test_replication.py) · [Study](../paradoxes/P14/README.md)

### D1-109

**Does matter move backward in time at the lowest level?** · question · open · novelty unknown · since 0.10.56

The author's intuition of 2026-12-03: travel into the past does not exist for anything large, but particles at the lowest level may move both ways in time, and that is why they appear and disappear. Read through the walk: a carrier already moves in a zig-zag in space, with the gap as the rate of turning, and on the second branch of the spectrum, with eigenvalue exp(+i omega), the rate of a carried process changes sign (D1-060). Does the carried clock of D1-103 count backward when a carrier crosses a barrier on that branch, as in the Klein regime of a potential barrier, and what does "time is tied to matter" (D1-064) say there?

Issue #6. Antiparticles as particles that move backward in time are the reading of Stueckelberg and Feynman; it was quoted from memory in the session and is not verified here. P01 used a barrier made of a larger gap, where the carried clock is non-negative by its definition (D1-104). That the reading inside a potential barrier in the Klein regime is negative follows from the dispersion relation and has not been computed.

Assumes [D1-060](#d1-060), [D1-064](#d1-064), [D1-103](#d1-103)

Source · The author, session of 2026-12-03

[Record](../registry/d1.toml)

### D1-110

**Is the rest frame of the lattice the rest frame of the cosmic background?** · question · open · novelty unknown · since 0.10.56

The author's remark of 2026-12-03: we move through the cosmic rest frame at a few hundred kilometres per second. The walk has a rest frame of its own, the one in which the lattice is at rest, and a common step number beside the ticks carried by matter. If the two frames are one, the step number is the time of matter at rest in the cosmic background, and a laboratory flies through the lattice at a known velocity whose direction turns daily and whose size changes yearly. Which departures of the walk from exact relativity become a daily and a yearly signal, and what do published clock comparisons then allow for the step?

Issue #5. Taken as the assumption D1-114 in the uneven-field study. The measured velocity is 369.82 km/s for the Sun and 620 km/s for the Local Group (Planck 2018, read in directions/d1-duration/uneven-field/literature.md). That the noise of collapse models would have the frame of the cosmic background as its rest frame is the simplest assumption of Adler, Found. Phys. 48, 1557 (2018). The signal of the walk itself, through the gap-dependent limiting speed, has not been computed.

Assumes [D1-043](#d1-043), [D1-060](#d1-060), [D1-071](#d1-071)

Source · The author, session of 2026-12-03

[Record](../registry/d1.toml)

### D1-111

**Is the field that sets the rate of matter uneven at small scales?** · question · open · novelty unknown · since 0.10.56

The author's question of 2026-12-03: space-time may be uneven at small scales along the path we fly, and there may be outside parameters that nobody has taken into account. Read through the walk, the field b of D1-096 can be uneven in four ways: the same everywhere and for all matter but changing in time, which is a change of units (D3-015); smooth in space and the same for all matter, which is gravity (D1-097); different for different kinds of matter, which free fall bounds (D1-098); and small and random. What does matter show that flies through a small random part, and what do measurements allow?

Issue #4. Answered in part by D1-115 to D1-117, for a static random part frozen in the rest frame of the lattice and for free point particles. Open: unevenness that changes in time by itself, a field that scales the whole step (D1-102), bound matter and bodies larger than the correlation length, and where the unevenness would come from (issue #9).

Assumes [D1-096](#d1-096), [D1-097](#d1-097), [D1-098](#d1-098), [D3-015](#d3-015)

Source · The author, session of 2026-12-03

[Record](../registry/d1.toml)

### D1-112

**The gap forbids a sharp count of ticks** · conjecture · open · novelty unknown · since 0.10.56

For theta = 0 the step of the D1-007 walk is a shift: the position along the motion grows by one per tick, so the instant of arrival at a site is the initial position and is sharp. For theta > 0 there is no self-adjoint T with U^dagger T U = T + 1, because that relation makes the spectrum of U invariant under every rotation of the unit circle, while the spectrum has two gaps of width 2 theta around 1 and -1.

A lattice form of Pauli's theorem, stated as the common reason why P01 and P02 have no single answer: the rest phase that makes a carrier a clock takes away its sharp instant of arrival. D1-105 fits it: a fully absorbing site detects with probability 2v/(1+v), which reaches one only at the speed of light. No written proof and no literature search yet.

Assumes [D1-007](#d1-007)

Source · Session of 2026-12-03, issue #7

[Record](../registry/d1.toml)

### D1-113

**The field has a small static random part in the rest frame of the lattice** · assumption · assumed · novelty known · since 0.10.56

The field of D1-096 is b(x) = 1 + eps(x), where eps is a stationary Gaussian random field with zero mean, variance sigma^2 and a correlation function of one length l, static in the rest frame of the lattice. It acts as in D1-096: it scales the gap and nothing else.

An assumption to be bounded, not a statement of the hypothesis; sigma and l are not fitted. In the continuum it is a static random Newtonian potential c^2 eps coupled to mass. A random potential coupled to the mass density is the unitary form of the noise of collapse models (Bassi, Grossardt and Ulbricht, Class. Quantum Grav. 34, 193002, 2017, Eq. 98; Carlesso, Ferialdi and Bassi, Eur. Phys. J. D 72, 159, 2018) and of Karolyhazy's model. It removes interference in the mean and collapses nothing. Issue #4.

Assumes [D1-096](#d1-096)

[Record](../registry/d1.toml) · [Study](../directions/d1-duration/uneven-field/README.md)

### D1-114

**The rest frame of the lattice is the rest frame of the cosmic background** · assumption · assumed · novelty known · since 0.10.56

The frame in which the lattice of the walk is at rest is the frame in which the dipole of the cosmic microwave background vanishes. A laboratory on Earth moves through the lattice with the velocity of the Sun in that frame, 369.82 km/s (Planck 2018); its yearly and daily changes are neglected.

The author's remark D1-110 taken as an assumption. For the noise of collapse models the same frame is the simplest assumption of Adler, Found. Phys. 48, 1557 (2018), and is considered by Bassi et al., Rev. Mod. Phys. 85, 471 (2013). Planck Collaboration, Astron. Astrophys. 641, A1 (2020), Table 3. Issue #5.

Assumes [D1-007](#d1-007)

[Record](../registry/d1.toml) · [Study](../directions/d1-duration/uneven-field/README.md)

### D1-115

**Frozen unevenness of the field removes interference in proportion to the rest phase, and only across the motion** · theorem · derived · novelty reformulation · since 0.10.56

Under D1-096 and D1-113: (1) to second order in sigma, and after a number of ticks large against 2 pi over the distance of the eigenphase from its band edge, a carrier of the D1-007 walk is scattered forward at the rate theta0^2 sigma^2 D^2 Chat(0)/|v| per tick and backward at theta0^2 sigma^2 Chat(2k)/|v|, with D = tan(theta0)/tan(omega), Chat the structure factor of the pattern and the backward matrix element exactly one; (2) on two tracks whose patterns have the correlation rho the mean overlap is 1 - (1 - rho)(Gamma_f + Gamma_b) n to that order; (3) in the ray limit and without reflection, two packets in line on one track, a distance d apart, keep the mean overlap exp(-Gamma_f d/v) at all later times; (4) a rest phase uniform in space and redrawn at every tick gives the mean overlap exp(-(1 - rho) theta0^2 sigma^2 n) exactly; (5) a carrier without a gap is not affected. (6) With D1-114, for a point mass m at rest in a laboratory that moves at w through a pattern of correlation sigma^2 exp(-r^2/2l^2), over a time T long against l/w: two paths a vector d apart acquire a phase difference of variance 2 (m c^2/hbar)^2 sigma^2 sqrt(2 pi) (l T/w)(1 - exp(-d_perp^2/2l^2)), where d_perp is the part of d transverse to w, and the momentum diffuses only transverse to w, with the heating c^4 sigma^2 sqrt(2 pi)/(l w) per unit mass.

Issue #4. For a point particle part 6 is the decoherence formula of the CSL collapse model with the rate per nucleon (m0 c^2/hbar)^2 sigma^2 sqrt(2 pi) l/w and r_C = l/sqrt(2), with the separation replaced by its part transverse to w; the heating is 2/3 of the isotropic CSL heating. Each realisation is unitary: interference is lost in the mean and no outcome is selected. Known: noise coupled to mass as a random potential (Bassi et al., Rev. Mod. Phys. 85, 471, 2013; Bassi, Grossardt and Ulbricht, Class. Quantum Grav. 34, 193002, 2017), and the cosmic background frame as its rest frame. The dependence on direction is stated in words by Adler, Found. Phys. 48, 1557 (2018), who gives the boosted correlator and no rate. Not found in a search of titles and abstracts, part of which may have been throttled: the transverse-only law, the transverse-only diffusion, the 1/w law. By the frozen rule the label is therefore not new. The exponential form of part 2 is not proved; D1-116 tests it. The condition on the number of ticks in part 1 was added after the lattice run, which the protocol had asked to confirm the long-time rate at short times (addendum 2). Sources read in directions/d1-duration/uneven-field/literature.md.

Assumes [D1-007](#d1-007), [D1-060](#d1-060), [D1-096](#d1-096), [D1-113](#d1-113), [D1-114](#d1-114)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-115.md) · [test_unit_vector_and_matrix_elements](../tests/test_uneven_field.py) · [test_l4_control_in_time_matches_its_exact_formula](../tests/test_uneven_field.py) · [test_l5_no_gap_gives_unit_overlap_at_every_tick](../tests/test_uneven_field.py) · [test_c1_formula_against_quadrature](../tests/test_uneven_field.py) · [test_c2_tensor_against_quadrature_and_the_heating](../tests/test_uneven_field.py) · [test_c1_visibility_and_c3_limit](../tests/test_uneven_field.py) · [test_heating_equals_lambda_eq_hbar_squared_over_m0_squared_l_squared](../tests/test_uneven_field.py) · [test_far_from_the_band_edge_second_order_gives_the_long_time_rates](../tests/test_uneven_field_finite_time.py) · [test_near_the_band_edge_the_reflected_weight_stays_below_the_long_time_rate](../tests/test_uneven_field_finite_time.py) · [Study](../directions/d1-duration/uneven-field/README.md)

### D1-116

**The laws of the uneven field on the walk: 32 of 36 frozen test cases pass, the two exact laws in every case** · computation · computed · novelty reformulation · since 0.10.56

On a ring of 4096 sites with 400 realisations of a white or a smooth pattern of amplitude 0.05 to 0.25 and up to 2000 ticks: the control in time (part 4 of D1-115) holds in 8 of 8 cases, fitted over predicted between 0.92 and 1.07 and all within three standard errors; a carrier without a gap keeps the overlap one to 2.2e-16 at every tick. The side-by-side rate (1 - rho)(Gamma_f + Gamma_b) is within 10 percent or three standard errors in 17 of 18 eligible cases, fitted over predicted between 0.83 and 1.18. The reflected weight grows at 0.91 to 0.96 of Gamma_b in 5 of 7 eligible cases and at 0.59 and 0.80 in the two whose fit window is shorter than 2 pi over the distance to the band edge, where second-order theory at finite time gives 0.62 and 0.86. Packets in line keep a visibility of 0.63 and 0.49 at tick 2000 where tracks side by side are predicted to keep 0.038 and 0.027; the plateau exp(-Gamma_f d/v) holds in the case without reflection and fails, by 0.12, in the case where Gamma_b n reaches 0.11. By the frozen rule, which asks every eligible case to pass, the laws are not confirmed in full.

Issue #4, frozen protocol directions/d1-duration/uneven-field/protocol.md with addendum 2 for the outcome. Failed: L1 smooth (theta0, k0) = (0.1, 0.05), sigma 0.1, rho 0 (17 percent low; cause not established); L2 (0.1, 0.05), sigma 0.2 and (0.2, 0.1), sigma 0.1 (the protocol applied a long-time law in a window of 110 ticks); L3 (0.1, 0.2), sigma 0.2 (the protocol called a reflection of 0.6 percent of the forward structure factor negligible). An independent code with the shift in momentum space, its own seeds and 200 realisations ran seven cases: six passed, the first L2 case failed there too at 0.587 against 0.593, and the two codes agree within three combined standard errors in every case compared. Second order at finite time and the readings of the failures were added after the run. The runs use patterns of 5 to 25 percent; the regime of part 6 of D1-115, a pattern near 1e-22 and a kinetic frequency near 1e20 per second, is out of their reach and is not tested by them. Localisation and diffusion of walks with random coins are known (Joye and Merkli 2010; Ahlbrecht, Scholz and Werner 2011; Obuse and Kawakami 2011).

Assumes [D1-115](#d1-115)

[Record](../registry/d1.toml) · [test_the_stored_lattice_table_passes_32_of_36_eligible_cases_and_fails_four](../tests/test_uneven_field_outcome.py) · [test_the_side_by_side_rate_is_within_ten_percent_or_three_standard_errors_in_17_of_18_cases](../tests/test_uneven_field_outcome.py) · [test_in_line_packets_keep_the_interference_that_side_by_side_tracks_lose](../tests/test_uneven_field_outcome.py) · [test_the_replication_agrees_with_the_main_run_including_the_reflection_case_that_fails](../tests/test_uneven_field_outcome.py) · [test_at_small_exponents_the_lattice_follows_second_order_theory_also_where_the_fit_fails](../tests/test_uneven_field_outcome.py) · [test_the_two_l2_cases_that_failed_are_those_where_second_order_is_itself_below_the_long_time_rate](../tests/test_uneven_field_finite_time.py) · [test_the_stored_reflected_weights_follow_second_order_theory_at_finite_time](../tests/test_uneven_field_finite_time.py) · [test_a_cheap_case_of_the_stored_table_is_reproduced_from_its_seed](../tests/test_uneven_field.py) · [test_stored_outcomes](../tests/test_uneven_field_replication.py) · [Study](../directions/d1-duration/uneven-field/README.md)

### D1-117

**Free particles allow an uneven part of the field of at most 1.7e-22 at 100 nm; as a rule for events the idea is open and within reach** · computation · computed · novelty reformulation · since 0.10.56

Under D1-113 and D1-114, with the formulas of D1-115 part 6: the heating of a free cloud of rubidium atoms (at most 80 pK/s, Kovachy et al. 2015) and the visibility of a molecule interferometer (26,777 atomic mass units, 7.5 ms, 266 nm, at least 0.81 of the expected visibility, Fein et al. 2019) allow sigma of at most 5.3e-23, 9.4e-23 and 1.7e-22 at correlation lengths of 10 nm, 32 nm and 100 nm, and 1.3e-20 at 1 mm. At the largest allowed sigma a point object loses its interference in one second, when held on two paths more than l apart across our motion, if its mass is 5.1e4, 1.6e4 and 5.1e3 atomic mass units at those three lengths. Where heating sets the bound that mass is hbar/(l sqrt(h_max)). The equivalent collapse rate per nucleon at 100 nm is 3.8e-8 per second at r_C = 71 nm. By the frozen decision rule the idea as a rule for events is open and within reach.

Issue #4. Inputs were entered and committed before the table was computed (addendum 1 of the protocol), which also restricted the verdict to lengths of at most 266 nm before any bound existed. The heating row agrees within a factor of two with the bound on the CSL model that Bilardello et al., Physica A 462, 764 (2016), draw from the same cloud. Limits of the verdict: bulk bodies are not used, and the published bounds on collapse models from cantilevers, LISA Pathfinder and cold crystals are 10 to 1,000 times tighter in the collapse rate at r_C = 1e-7 m; if they carried over unchanged the one-second mass at 100 nm would rise to between 1.6e4 and 1.7e5 atomic mass units, an estimate and not a result (issue #19). Above 266 nm the table rests on one interferometer with a separation of 266 nm and is far weaker than atom interferometers with large separations would make it; the half-metre interferometer was left out because only its abstract could be read (issue #21). The interferometer bound is an estimate of the order of magnitude: a grating interferometer does not hold two paths at a fixed separation, and the separation and the size of the molecule are conventions. For scale, sigma at 100 nm is about fifteen times g l/c^2. The noise removes interference and selects no outcome. Correction of 2026-12-03 (WP4 step 1 of #24): the comparison with published mechanical bounds in this note, '10 to 1,000 times tighter', was computed from numbers quoted in a 2022 review that the original papers do not state (LISA 3.8e-9, cantilever 2.0e-10; heating is 3.1e-11 in its source, not 3.3e-11). With the source numbers the factors are about 1,200 (heating) and about 460 (LISA, 2024); the cantilever has no lambda bound in its source. Which mechanical bound enters the decision is for the author (#19, needs-author). The claim's statement and its numbers are unchanged.

Assumes [D1-113](#d1-113), [D1-114](#d1-114), [D1-115](#d1-115)

[Record](../registry/d1.toml) · [test_the_inputs_follow_the_conventions_of_addendum_1](../tests/test_uneven_field_bounds.py) · [test_the_stored_table_of_bounds_is_reproduced_and_the_rule_gives_its_verdict](../tests/test_uneven_field_bounds.py) · [test_where_heating_sets_the_bound_the_one_second_mass_is_hbar_over_l_root_h](../tests/test_uneven_field_bounds.py) · [test_the_heating_row_agrees_in_order_with_the_published_cold_atom_bound_on_collapse_models](../tests/test_uneven_field_bounds.py) · [test_the_molecules_of_the_interferometer_survive_at_the_bound_set_by_heating](../tests/test_uneven_field_bounds.py) · [test_the_allowed_unevenness_against_the_tilt_of_the_earths_field_over_the_same_length](../tests/test_uneven_field_bounds.py) · [test_b1_bound_makes_the_variance_equal_to_two_ln_one_over_f](../tests/test_uneven_field.py) · [test_b2_bound_and_m_1s](../tests/test_uneven_field.py) · [test_event_rule_and_experiments_file](../tests/test_uneven_field.py) · [Study](../directions/d1-duration/uneven-field/README.md)

### D1-118

**Is time only motion, and may the core of the hypothesis be looser?** · question · open · novelty unknown · since 0.10.58

The author's intuition of 2026-12-03: the way forward is to try things and see what comes out; the hypothesis may be a looser one that we bend a little; and it may be only about motion, kinetic and potential energy. Read through the walk: the rate of a carried clock and the forward motion of its carrier share one budget, D^2 + v^2 / cos(theta)^2 = 1 (D1-060), and at rest the carrier still turns, the gap being the rate of turning (D1-109). Potential energy enters through the field b of D1-096. Is there a reading in which the rate of a clock of matter comes from motion alone and rest has no rate of its own, and does it differ from what the walk already says? Whether the core of the hypothesis should be looser, with named variants, is a question of formulation for the author (issue #18).

Issue #25, WP18 of issue #24, read on 2026-12-03. The reading in which the rate of a clock and forward motion share one budget is already a theorem of the walk, D1-060, repeated on a grid to 1e-12 in tests/test_budget_of_rate_and_motion.py. It is known under other names: Feynman's checkerboard (Jacobson and Schulman, J. Phys. A 17, 375, 1984; record checked in Crossref), the Dirac equation as a unitary lattice automaton (Bialynicki-Birula, Phys. Rev. D 49, 6920, 1994; record checked in Crossref; Meyer 1996 and Strauch 2006, abstracts read) and Penrose's zig-zag electron (Colin and Wiseman, as recorded in D1-060). What differs from 'only motion' is the end of rest: at rest the vector of D1-060 is (1, 0, 0), the clock runs at the rate 1 with no forward motion, so in the walk rest is the turning of the carrier and not an absence of change; the rate comes from motion alone only if turning is counted as motion. Potential energy enters through the field b of D1-096. Whether the core of the hypothesis becomes looser, with named variants, is the author's (issue #18). Related: ARC-061 (which of time and change comes first), still open.

Assumes [D1-060](#d1-060), [D1-064](#d1-064), [D1-096](#d1-096), [D1-109](#d1-109)

Source · The author, session of 2026-12-03

[Record](../registry/d1.toml)

### D1-119

**The loss of interference predicted by an uneven field follows our direction of flight through the cosmic frame, once per sidereal day** · computation · computed · novelty reformulation · since 0.10.59

Under D1-114 and part 6 of D1-115, for a laboratory at latitude 48.21 degrees north and the direction of motion of Planck 2018 (right ascension 167.942 and declination -6.944 degrees), the quantity s = sin^2 of the angle between an axis of the apparatus and the velocity varies over one sidereal day, and by D1-115 a separation along the axis loses interference by its part d sqrt(s) across the velocity. For the molecule of Fein et al. 2019 at the largest strength allowed by D1-117 (sigma = 1.67e-22 at a grain size of 100 nm) and its separation of 266 nm, the visibility ratio runs over the day from 0.852 to 0.820 for a vertical axis, from 0.990 to 0.820 for a horizontal east-west axis and from 0.998 to 0.820 for the axis of azimuth 105 degrees; for a separation of 100 nm it runs from 0.9985 to 0.923 for the east-west axis. At the equator a north-south axis, and at the pole the vertical axis, have a constant angle to the velocity and no daily change.

Issue #20, work package WP2 of issue #24. Geometry of known quantities applied to part 6 of D1-115, with two independent implementations (rotation matrices and spherical triangles) that agree to 1e-6 in s at all 1440 samples, 13 axes and 3 latitudes. The visibility ratios use the largest strength allowed by D1-117 and are the largest effect the idea allows, not a prediction of the strength; the grain size is not known. Check C3 of the protocol had a sign wrong and was corrected by addendum 1 before any table existed. The yearly change of the velocity (up to 8 percent from the orbit of the Earth) is not included. A daily modulation of decoherence from a motion through a medium is the idea of dark-matter searches (Riedel 2013; Riedel and Yavin 2017); no such proposal for collapse-type or frozen random noise was found in two searches.

Assumes [D1-114](#d1-114), [D1-115](#d1-115), [D1-117](#d1-117)

[Record](../registry/d1.toml) · [test_methods_agree_at_every_sample_axis_and_latitude](../tests/test_daily_signal_replication.py) · [test_the_two_routes_to_the_equatorial_direction_agree](../tests/test_daily_signal_replication.py) · [test_c4_landmarks](../tests/test_daily_signal.py) · [test_c8_signal_csv_is_reproducible](../tests/test_daily_signal.py) · [Study](../directions/d1-duration/daily-signal/README.md)

### D1-120

**On the walk the carried time of a barrier is a weighted dwell time, and in a long opaque barrier its ratio to the Buettiker time tends to tan(omega)/tan(theta_b)** · theorem · derived · novelty reformulation · since 0.10.60

For the walk U = S P C with coin exp(-i theta_x X) and site phase exp(-i V_x), a barrier of L sites with arbitrary theta_x and V_x, and omega in the open band of the uniform outside walk (theta_0 > 0): (1) T tau^T + R tau^R = N for the derivative of the transmission and reflection phases with respect to the potential (N = sum of psi^+ psi over the barrier, the dwell) and with respect to theta on all barrier sites (N = sum of psi^+ X psi, the scalar dwell), with no symmetry or uniformity assumed. (2) If the profile is symmetric under x -> L-1-x, in particular for the uniform barrier, Re(t conj r) = 0, so arg t - arg r = +-pi/2, tau^T = tau^R, and tau_y = tau_D, tau_theta = tau_S, tau_theta/tau_y = N_S/N_D. (3) For theta_0 < omega < theta_b the decaying mode (k = i kappa, cosh kappa = cos omega / cos theta_b) and the growing mode (X chi) both have chi^+ X chi / chi^+ chi = tan(omega)/tan(theta_b) = w, and d omega / d theta at fixed k is 1/w. (4) Inside the barrier psi_x = A exp(-kappa x) chi + B exp(-kappa (L-1-x)) X chi exactly, N_S/N_D = (w + eps)/(1 + w eps) with |eps| <= 1 and, if alpha is not zero, |N_S/N_D - w| <= (1 + |w|) 2 L |beta/alpha| exp(-2 kappa (L-1)) = O(L T), with limit (N_S/N_D - w)/(L exp(-2 kappa L)) -> 2 (1 - w^2)(exp(2 kappa) - 1) Re(beta/alpha), where psi_{L-1} = t (alpha chi + beta X chi) and alpha, beta depend on omega, theta_0, theta_b only.

Issue #10, work package WP7 of issue #24. This is the written derivation of the statement of D1-104, which stays as it is (status checked, novelty unknown); the author may promote D1-104 to derived with proof proofs/D1-120.md. Every part was derived twice by two Sonnet agents that did not see each other's work (the sum rule by a window identity and by the Wigner-Smith matrix; the weight, the limit and the mirror lemma by explicit components and by a bi-orthogonal Hellmann-Feynman argument); the pairs agreed, with one difference of convention (the constant phase of the reflection amplitude seen from the right, which depends on the reference site). The weight under the barrier is the inverse of the free-flight rate tan(theta)/tan(omega) because the left eigenvector of the decaying mode is the growing mode, so that the plain Hermitian Hellmann-Feynman argument does not apply. The error of the opaque limit is exactly (1 - w^2) eps/(1 + w eps) with eps from the interference of the decaying and the growing mode, which is of order L T. Not proved: alpha is not zero (a scan of 3 x 5 x 5 parameter sets gave |alpha| > 0.86 and |beta/alpha| < 0.976); the continuum value E/m of D1-104; anything about packets. Literature (arXiv abstracts only, 2026-12-03): the generalized Wigner-Smith operator for an arbitrary perturbation parameter is an established tool (arXiv:2408.11360, 2410.19357, 2508.05039); three abstract searches for Wigner-Smith, dwell time or tunnelling time together with a quantum walk found no record; Smith 1960 and Buettiker 1983 are named from memory and not read. Novelty is therefore reformulation, never new.

Assumes [D1-007](#d1-007), [D1-103](#d1-103)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-120.md) · [test_general_solver_reproduces_the_library_on_a_uniform_barrier](../tests/test_walk_sum_rules.py) · [test_sum_rule_on_the_uniform_barriers](../tests/test_walk_sum_rules.py) · [test_sum_rule_needs_neither_symmetry_nor_uniformity](../tests/test_walk_sum_rules.py) · [test_flux_is_conserved_for_every_barrier](../tests/test_walk_sum_rules.py) · [test_s1_weight_of_the_decaying_and_the_growing_mode_and_its_inverse_in_the_dispersion](../tests/test_walk_sum_rules.py) · [test_s1_the_left_eigenvector_of_the_decaying_mode_is_the_growing_mode](../tests/test_walk_sum_rules.py) · [test_s2_ratio_of_scalar_dwell_to_dwell_is_exact_and_tends_to_the_weight](../tests/test_walk_sum_rules.py) · [test_s2_the_ratio_of_the_two_clocks_is_the_ratio_of_the_two_dwells_and_the_weight](../tests/test_walk_sum_rules.py) · [test_s3_mirror_symmetric_barrier_has_transmission_and_reflection_phases_locked](../tests/test_walk_sum_rules.py) · [test_s3_without_the_mirror_symmetry_the_phases_are_not_locked](../tests/test_walk_sum_rules.py) · [test_s3_derivatives_of_the_two_phases_agree_for_the_uniform_barrier](../tests/test_walk_sum_rules.py) · [test_the_original_float_model_agrees_with_the_dwell_sums_to_1e_9](../tests/test_walk_sum_rules.py) · [Study](../paradoxes/P01/README.md)

### D1-121

**With no rest phase the walk has a sharp arrival tick: its time operator is the position, and the arrival tick is the site minus the initial position** · theorem · derived · novelty known · since 0.10.61

For the walk U = S C(0) (pure shift, D1-007 at theta = 0) and T1 with (T1 psi)_x = (x u_x, -x d_x): (1) U^dagger T1 U = T1 + 1 on every finitely supported state, with the sign +1; (2) for a fully absorbing site d and an initial state whose d-component lies left of d, the probability of absorption at tick k is |u_0(d - k)|^2, so the arrival tick is d minus the initial position.

Issue #7, work package WP8 of issue #24. The scalar shift with the position as time operator is Example 2.7 of Funakawa, Matsuzawa, Suzuki, Sasaki and Teranishi, arXiv:1901.10665 (read in full text on 2026-12-03); the two-component form is the same computation with the sign fixed by our convention. Novelty known, not new.

Assumes [D1-007](#d1-007)

Source · proofs/D1-121.md

[Record](../registry/d1.toml) · [Proof](../proofs/D1-121.md) · [test_d1_121_covariance_of_the_position_time_operator_at_theta_zero](../tests/test_arrival_time_walk.py) · [test_d1_121_the_sign_is_plus_one_and_minus_one_fails](../tests/test_arrival_time_walk.py) · [test_d1_121_arrival_tick_is_the_site_minus_the_initial_position](../tests/test_arrival_time_walk.py)

### D1-122

**For a rest phase in (0, pi/2) the walk has no self-adjoint time operator in the covariance sense: its spectrum has a gap of width 2 theta at one** · theorem · derived · novelty known · since 0.10.61

For the walk U = S C(theta) with 0 < theta < pi/2 there is no self-adjoint operator T (possibly unbounded) with U^dagger exp(isT) U = exp(is) exp(isT) for all real s. The reason: this covariance makes the spectrum of U invariant under every rotation, so it would be the whole circle, while the spectrum of U is {exp(i omega): theta <= |omega| <= pi - theta} and omits a neighbourhood of 1 of radius 2 sin(theta/2).

Issue #7, work package WP8 of issue #24. The general statement is Proposition 2.6 of arXiv:1901.10665 (read in full text on 2026-12-03): an essentially self-adjoint strong time operator forces sigma(U) = whole circle. The walk is a special case with a gap. Novelty known. The weak (commutator) form for theta > 0 is not decided; see the follow-up issue.

Assumes [D1-007](#d1-007)

Source · proofs/D1-122.md

[Record](../registry/d1.toml) · [Proof](../proofs/D1-122.md) · [test_d1_122_spectrum_of_the_walk_has_a_gap_of_width_two_theta_at_one](../tests/test_arrival_time_walk.py) · [test_d1_122_eigenphases_satisfy_the_dispersion_relation](../tests/test_arrival_time_walk.py) · [test_d1_122_position_candidate_is_not_covariant_for_theta_positive](../tests/test_arrival_time_walk.py) · [test_d1_122_arrival_distribution_is_not_sharp_for_theta_positive](../tests/test_arrival_time_walk.py)

### D1-126

**The frozen finite-range pair study has an unresolved acceptance verdict** · computation · computed · novelty reformulation · since 0.10.63

For the smooth scalar-kick pair with masses (0.2,0.4), depth 0.04, physical ranges 8 and 16 and the six frozen refinements, the sparse and independent transfer estimates agree within 2e-7 in Q and 1e-8 in physical rest energy on all eight replicated larger rings. Nevertheless 17 of 24 primary rings fail the cut-tail requirement, no complete numerical level/gap enclosure is supplied, and both continuum empirical Q uncertainties exceed 1e-7. The two ranges therefore support neither a convergence-order verdict nor a resolved continuum offset under this protocol. The computed result is the execution-limit decision, not a certified value of Q.

Issue #14, programme #32. Protocol frozen in cbce6d4 before calculations; three methods sealed independently. D1-123..125 remain reserved for separate PR #31. The ray interpretation and locality of spatially varying U^b are unverified. A new continuation must address finite-volume and numerical-enclosure limits; no hypothesis change follows.

Assumes [D1-101](#d1-101), [D1-102](#d1-102)

[Record](../registry/d1.toml) · [test_frozen_inventory_and_literal_execution_limits](../tests/test_ranged_pair_artifacts.py) · [test_independent_discrete_agreement_does_not_promote_failed_cases](../tests/test_ranged_pair_artifacts.py) · [test_nonunit_continuum_requires_independent_evidence_and_never_proves_equality](../tests/test_ranged_pair_decision.py) · [Study](../directions/d1-duration/ranged-pair/README.md)

### D1-127

**Two mass-linear split steps cannot have an exact common rate on a regular open patch** · theorem · derived · novelty reformulation · since 0.10.66

For U=W_cd W_ab with the repository split-step convention, coin angles a*m,b*m,c*m,d*m and nonnegative constants a+b+c+d=1, no regular eigenphase patch admits omega_m=F(omega_k) for a continuously differentiable F. The exclusion includes every simplex face and vertex. A zero Hessian on any real open patch would force a locally simple complex branch point onto k=i*m/2; the resulting entire trace identity contradicts momentum periodicity and rest normalization, independently also exponential independence and harmonic growth. This excludes the specified family, not general finite-range walks.

Issue #16, programme #32; protocol committed in 46ece1c before proof calculations. Two independently sealed proofs and independent symbolic premises, then technical audit. Application of the prior branch-point obstruction and standard analytic identities; no novelty priority asserted. The local Taylor expansion establishes a simple rescaled root, not the exclusion by itself. D1-077 and locality of spatially varying U^b remain open.

Assumes [D1-074](#d1-074), [D1-082](#d1-082)

[Record](../registry/d1.toml) · [Proof](../proofs/D1-127.md) · [test_local_product_unitarity_determinant_and_rest_normalization](../tests/test_local_product.py) · [test_local_product_half_trace_matches_exact_laurent_operator](../tests/test_local_product.py) · [test_local_product_fourth_order_trace_is_exact_including_boundaries](../tests/test_local_product.py) · [Study](../directions/d1-duration/local-product/README.md)

## D3

### ARC-006

**Static metric with zero shift** · assumption · assumed · novelty known · since 0.2

Static gravitational fields are described by ds^2 = -N^2 c^2 dt^2 + h_ab dx^a dx^b with lapse N and spatial metric h.

Source · 0.1-0.2 Iteration 3; 0.3 section 7

[Record](../registry/archive.toml)

### ARC-010

**Static clock rates and Tolman factors** · computation · reproduced · novelty known · since 0.2

The clock rates and Tolman factors tabulated in the archive (Earth, Sun, a 1.4 solar-mass neutron star of radius 12 km, static clocks at 1.01-10 r_s) agree with N = sqrt(1 - r_s/r) and T/T_inf = 1/N to the quoted precision.

Assumes [ARC-006](#arc-006)

Source · Beginning, macroscale; 0.1-0.2 Iteration 4; Temperature and time

[Record](../registry/archive.toml) · [test_earth_and_sun_clock_rates](../tests/test_reference.py) · [test_neutron_star_clock_rate](../tests/test_reference.py) · [test_black_hole_table](../tests/test_reference.py) · [test_tolman_table](../tests/test_reference.py)

### ARC-011

**Variable lapse on flat space gives half the light deflection** · computation · derived · novelty known · since 0.2

The ansatz ds^2 = -N^2 c^2 dt^2 + flat space has PPN gamma = 0 and deflects light at the solar limb by 0.876 arcsec instead of 1.751 arcsec.

The case gamma = 0 of D3-004. The Cassini bound gamma - 1 = (2.1 +- 2.3)e-5 (reported, not recomputed) excludes it.

Assumes [ARC-006](#arc-006)

Source · 0.1-0.2 Iteration 3; 0.3 section 7

[Record](../registry/archive.toml) · [Proof](../proofs/D3-004.md) · [test_light_deflection_at_solar_limb](../tests/test_reference.py)

### ARC-012

**Newtonian lapse on flat space is not a vacuum solution** · theorem · derived · novelty known · since 0.3

For h_ab = delta_ab and N = 1 - GM/(r c^2), the static vacuum equation Laplace(N) = 0 holds but Ric_ab[h] = D_a D_b N / N fails, because the Hessian of N does not vanish.

Also checked by exact symbolic computation.

Assumes [ARC-006](#arc-006)

Source · 0.3 section 7

[Record](../registry/archive.toml) · [Proof](../proofs/ARC-012.md) · [test_newtonian_lapse_on_flat_space_is_not_a_vacuum_solution](../tests/test_symbolic.py) · [test_schwarzschild_solves_static_vacuum_equations](../tests/test_symbolic.py)

### ARC-013

**Conformal frame moves dilation into clock frequencies** · computation · derived · novelty known · since 0.4

Rescaling g -> Omega^2 g together with nu -> nu/Omega leaves every cycle count nu d(tau) unchanged; for Schwarzschild with Omega^2 = 1/F the static time coefficient becomes constant and the clock frequency becomes nu_0 sqrt(F).

The invariance of cycle counts is D3-001; the Schwarzschild case is D3-002 with Omega = 1/N.

Assumes [ARC-006](#arc-006)

Source · 0.4 section 4

[Record](../registry/archive.toml) · [Proof](../proofs/D3-002.md) · [test_conformal_frame_frequency](../tests/test_reference.py)

### ARC-014

**Cubic correction to Schwarzschild (withdrawn)** · model · withdrawn · novelty new · since 0.2

F = 1 - 2u + epsilon u^3 shifts the photon sphere to 2.9717 and 2.6418 GM/c^2 and the shadow diameter by -0.56 % and -6.74 % for epsilon = 0.1 and 1.

Withdrawn in 0.3: it does not follow from any HRCM postulate. The numbers are kept only as a regression check.

Source · 0.1-0.2, First phenomenological model

[Record](../registry/archive.toml) · [test_withdrawn_photon_sphere_ansatz](../tests/test_reference.py) · [test_photon_sphere_condition_of_withdrawn_ansatz](../tests/test_symbolic.py)

### ARC-084

**One background, different cones and different falls** · computation · reported · novelty known · since 0.10.24

A probe field coupled to the current j of a self-bound configuration through zeta (j . d chi)^2 / 2 propagates on the cone of eta + zeta j j, with central speeds 0.96631, 0.88258 and 0.68437 for zeta = 0.5, 2 and 8. Sectors that share one cone and whose masses respond to the background as exp(q_i f^2) have rest rates N exp(q_i f^2) and accelerations -d ln(N exp(q_i f^2)) / dx; for q = 0, 0.05, 0.10 and 0.40 the archive reports central rates 88.26 %, 90.36 %, 92.51 % and 106.55 % and relative accelerations 100 %, 87.54 %, 75.08 % and 0.30 %.

Not recomputed: the numbers depend on the profile of ARC-081. The second statement is the case of D3-008 in a model: when kinds of matter respond to the background with different scales, the difference is observable although the cones are common. If all responses are equal, one conformally rescaled metric serves every sector. Geometries of the first kind are known (Bekenstein 1993, cited by the archive).

Source · Archive 0.39 and 0.43 (report 0.36-0.40 section 5, report 0.41-0.45 section 4)

[Record](../registry/archive.toml)

### ARC-103

**A gravitational charge per atom or per nucleon breaks universal free fall** · computation · reproduced · novelty known · since 0.10.24

If every atom carried the same gravitational charge, equal masses of helium-4, carbon-12, iron-56 and lead-208 would gravitate 25.179 %, 8.399 %, 1.802 % and 0.485 % as strongly as hydrogen. If every nucleon carried the same charge, the charge per atomic mass unit would be 1.001086 for titanium-48 and 1.000181 for platinum-195, and the two would fall with a relative difference of 9.05e-4.

Arithmetic with atomic masses to six decimals, as quoted or used by the source; they were not looked up again. The measured difference for alloys of titanium and of platinum is (-1.5 +- 2.3 +- 1.5)e-15 (MICROSCOPE: Touboul and others, Phys. Rev. Lett. 129, 121102, 2022; quoted from the abstract). The comparison is one of orders of magnitude, between pure isotopes and alloys, and it excludes both counting rules by more than eleven orders. The difference arises because binding energy lowers the mass and not the count. The same test recomputes the mass deficit of four hydrogen atoms against helium-4, 26.73 MeV or 0.712 % of the mass. Free fall tests the passive response only; the active source needs experiments of its own.

Source · Archive 0.66 (Hand-over, sections II.3 and III.12)

[Record](../registry/archive.toml) · [test_a_charge_per_atom_or_per_nucleon_breaks_universal_free_fall](../tests/test_archive_checks.py)

### ARC-104

**Free fall of two atoms bounds one combination of the couplings of their parts** · theorem · checked · novelty reformulation · since 0.10.24

Let the rest energy of a neutral atom be Z m_H + N m_n - B, and let its hydrogen part, its neutron part and its binding energy fall with the factors 1 + delta_H, 1 + delta_n and 1 + delta_B. Then its passive gravitational mass over its inertial mass is exactly 1 + delta_n + x f_H - y f_B, with x = delta_H - delta_n, y = delta_B - delta_n, f_H = Z m_H / M and f_B = B / M, and to first order two atoms fall with the relative difference x (f_H,A - f_H,B) - y (f_B,A - f_B,B). A factor common to all parts drops out. For titanium-48 and platinum-195 the differences of the two shares are 0.05922 and 8.636e-4.

The first-order formula is the one written down when the archive stopped; the exact identity and the two numbers are computed here, by symbolic computation and with the masses of ARC-103. Parametrisations of this kind are standard for tests of the equivalence principle (Damour and Donoghue, named by the source). One pair of materials bounds one combination of x and y, so several pairs are needed, and no comparison of free fall sees a factor common to all parts. If binding energy did not fall at all (x = 0, y = -1) the pair would differ by 8.56e-4, the order of the nucleon count of ARC-103. In the terms of D3-008 the factors are different scales for different kinds of energy. The model says nothing about the active source of gravity. What published tests bound is ARC-059.

Source · Archive 0.67, begun and not finished (Hand-over, sections II.3 and III.12)

[Record](../registry/archive.toml) · [test_free_fall_of_two_atoms_bounds_one_combination_of_couplings](../tests/test_archive_checks.py)

### ARC-105

**Earth-source free-fall contrasts bound both passive composition couplings** · computation · computed · novelty reformulation · since 0.10.39

The MICROSCOPE TA6V/PtRh10 and Eot-Wash Be/Ti Earth-source matrix has rank two, condition number 27.84 and whitened condition number 1695. Under independent effective Gaussian errors and the baseline composition envelope, the joint 95 percent region lies inside |x| <= 3.64e-12 and |y| <= 2.44e-10. Doubling the mass-fraction allowances still bounds both parameters.

ARC-105 answers ARC-059 within the two-parameter passive model and explicit composition envelope. Complete sample assays were not available.

Assumes [ARC-104](#arc-104)

[Record](../registry/archive.toml) · [test_free_fall_rank_and_robust_joint_region](../tests/test_fall_composition.py) · [Study](../directions/d3-time-and-matter/fall-composition.md)

### D3-001

**A change of units leaves every cycle count unchanged** · theorem · derived · novelty known · since 0.9.0

Rescaling the metric by Omega^2 together with every mass and clock frequency by 1/Omega changes no count of clock cycles along any worldline, no light cone, no null geodesic and no worldline of free fall. Every observable built from coincidences and cycle counts has the same value in both descriptions.

Dicke's transformation of units (Phys. Rev. 125, 2163, 1962). Holds only if all matter is rescaled by the same factor.

Assumes [ARC-006](#arc-006)

Source · D3 task 1

[Record](../registry/d3.toml) · [Proof](../proofs/D3-001.md) · [test_cycle_counts_do_not_depend_on_the_units](../tests/test_conformal.py)

### D3-002

**Weak form: dilation and free fall can be carried by matter** · theorem · derived · novelty known · since 0.9.0

In a static field with lapse N, the change of units with Omega = 1/N gives a description in which coordinate time runs uniformly, the whole gravitational redshift is carried by the scale of matter (masses and frequencies multiplied by N), and a body released from rest accelerates along the gradient of its mass, a = -c^2 N^2 h^ab d_b ln N. The only geometry left is the spatial optical metric h/N^2, whose geodesics are the light rays.

The weak form of the founding idea 'time is a property of matter'. An equivalence of descriptions: it predicts nothing new. D1-065 gives the corresponding identity for one excitation in motion, where the rate of a carried process is tied to the inertia of its internal energy; D1-067 asks for the form of this claim in a walk whose gap depends on position.

Assumes [ARC-006](#arc-006), [D3-001](#d3-001)

Source · D3 task 2

[Record](../registry/d3.toml) · [Proof](../proofs/D3-002.md) · [test_free_fall_is_the_gradient_of_the_mass_scale](../tests/test_conformal.py) · [test_uniform_time_leaves_the_optical_geometry](../tests/test_conformal.py) · [test_full_deflection_in_the_uniform_time_description](../tests/test_conformal.py)

### D3-003

**Strong form: all of gravity can be carried by matter** · conjecture · refuted · novelty known · since 0.9.0

The gravitational field of an isolated mass has a description in which the geometry is flat and every gravitational effect is carried by a position-dependent scale of matter.

Refuted twice: such a description bends no light, against observation; and the Weyl tensor of the Schwarzschild exterior is non-zero and unchanged by any rescaling. The light cones, and with them light bending, the Sagnac effect and gravitational waves, stay in the geometry.

Assumes [D3-001](#d3-001)

Source · D3 task 3; the strong form of the original question of the archive

[Record](../registry/d3.toml) · [Proof](../proofs/D3-003.md) · [test_weyl_tensor_is_unchanged_by_the_rescaling](../tests/test_conformal.py) · [test_flat_geometry_with_a_matter_scale_bends_no_light](../tests/test_conformal.py)

### D3-004

**Single-scalar descriptions classified by light deflection** · theorem · derived · novelty known · since 0.9.0

In a static weak field with N^2 = 1 - 2U and h = (1 + 2 gamma U) delta, light is deflected by (1 + gamma) 2GM/(c^2 b). A variable lapse on flat space has gamma = 0 and half the deflection of general relativity; a flat geometry with a scale of matter has gamma = -1 and none; general relativity has gamma = 1. The Cassini value of gamma excludes both single-scalar descriptions.

The two cases are Einstein's calculation of 1911 and Nordstrom's scalar theory. The Cassini bound is quoted, not recomputed.

Assumes [ARC-006](#arc-006), [D3-002](#d3-002)

Source · D3 task 4

[Record](../registry/d3.toml) · [Proof](../proofs/D3-004.md) · [test_deflection_of_single_scalar_descriptions](../tests/test_conformal.py) · [test_light_deflection_at_solar_limb](../tests/test_reference.py)

### D3-005

**The Sagnac effect belongs to the light cones** · theorem · derived · novelty known · since 0.9.0

In a stationary metric, light sent both ways round a closed loop returns with the time difference 2 |loop integral of (g_0i / g_00) dx^i|. The one-form g_0i / g_00 is unchanged by every rescaling of the metric, so no choice of the scale of matter produces or removes a Sagnac effect, and a scalar rate of clocks on a static background has none.

Assumes [D3-001](#d3-001)

Source · D3 task 5; archive 0.4 section 5

[Record](../registry/d3.toml) · [Proof](../proofs/D3-005.md) · [test_sagnac_one_form](../tests/test_conformal.py)

### D3-006

**For a homogeneous universe the strong form holds** · theorem · derived · novelty known · since 0.9.0

The metric of a homogeneous and isotropic universe has vanishing Weyl tensor for every scale factor and every curvature k = 0, +1, -1. For k = 0 the change of units with Omega = 1/a gives Minkowski space with every mass and clock frequency multiplied by a, and the cosmological redshift 1 + z = a(observed)/a(emitted) is produced entirely by the growth of the scale of matter.

Known reinterpretation (Wetterich, arXiv:1303.6878). An equivalence of descriptions; it stops at inhomogeneities, which have a Weyl tensor.

Assumes [D3-001](#d3-001)

Source · Archive 0.5 section 9, first question

[Record](../registry/d3.toml) · [Proof](../proofs/D3-006.md) · [test_homogeneous_universe_has_no_weyl_tensor](../tests/test_conformal.py) · [test_cosmological_redshift_as_growth_of_the_matter_scale](../tests/test_conformal.py)

### D3-007

**Is there an observable version of the founding idea** · question · answered · novelty unknown · since 0.9.0

By D3-001 the assignment of time dilation to matter or to geometry is a convention as long as all matter shares one scale. The idea has observable content only if different kinds of matter define different scales, that is, if a dimensionless ratio of masses or of clock frequencies depends on position or time. Does the programme predict any such dependence, and how does it compare with the bounds from comparisons of different clocks?

Answered in 0.9.6 by D3-008, with the bounds of D3-009: no. Nothing in the programme distinguishes kinds of matter, so it predicts no difference of scale between them, which is also the prediction of general relativity and agrees with the bounds. An observable version would need a mechanism that makes the scale depend on the composition of matter; none is proposed. ARC-044, the demand for a prediction not put in by hand, stays open.

Assumes [D3-001](#d3-001)

Source · Consequence of D3-001

[Record](../registry/d3.toml)

### D3-008

**Only differences between kinds of matter are observable** · theorem · derived · novelty known · since 0.9.6

If clocks made of a kind of matter A tick nu_A N^(1 + beta_A) cycles per unit of coordinate time in a static field with lapse N, two kinds compared at the same place differ by the factor N^(beta_A - beta_B), which no change of units alters. A common exponent beta is undetectable on the spot and acts between two places exactly as the lapse N^(1 + beta). The assignment of time dilation to matter therefore has observable content only if two kinds of matter have different exponents.

The exponents are the standard parametrisation of violations of local position invariance. The programme predicts all differences to vanish.

Assumes [ARC-006](#arc-006), [D3-001](#d3-001)

Source · D3 task 1

[Record](../registry/d3.toml) · [Proof](../proofs/D3-008.md) · [test_only_differences_between_kinds_of_matter_are_observable](../tests/test_conformal.py)

### D3-009

**Measured bounds on a difference of scale between kinds of matter** · computation · reported · novelty known · since 0.9.6

Comparisons of clocks of different kinds over the annual variation of the Sun's potential at the Earth, 3.3e-10 in U/c^2, find no difference of exponents: for hydrogen masers against caesium fountains the difference is (2.2 +- 2.5 to 2.8)e-7, depending on the version of the analysis; for the coupling of the fine-structure constant to the potential, comparisons of ytterbium-ion clocks give (c^2/alpha) d(alpha)/d(Phi) = (14 +- 11)e-9.

Quoted from abstracts and summaries, not from the full texts, and not recomputed. Only the size of the annual modulation is computed here (tests/test_conformal.py::test_size_of_the_effect_that_clock_comparisons_look_for).

Assumes [D3-008](#d3-008)

Source · Ashby, Parker, Patla, Nature Physics 2018 (arXiv:1706.10244); Lange et al., Phys. Rev. Lett. 126, 011102 (2021) (arXiv:2010.06620)

[Record](../registry/d3.toml)

### D3-010

**Two calibrated marker populations identify active duration** · computation · computed · novelty reformulation · since 0.10.42

In 400,000 blinded histories both marker banks order 399,506 snapshot pairs correctly and tie on the remainder. Simultaneous duration intervals cover in 99.62 to 99.95 percent of each active setting. Paired 16- and 28-unit pause controls give identical records.

Two persistent records resolve order in 399,506 of 400,000 histories. Their hazards identify duration across switches between the two calibrated activities. A silent interval has unbounded length. Novelty screened in 0.10.45: the counts are specific to this model; the mechanism is that of D3-011 and D3-013, which is known.

Assumes [D3-011](#d3-011)

[Record](../registry/d3.toml) · [test_blinded_reader_reproduces_saturation_and_pause](../tests/test_trace_clock_decision.py) · [Study](../directions/d3-time-and-matter/trace-clocks/README.md)

### D3-011

**Identifiability of duration from two integrated marker hazards** · theorem · derived · novelty reformulation · since 0.10.42

For irreversible markers with first-activation hazards a/64 and a²/64, duration is 32(3H1-H2) at any mixture of activities 1 and 2. A single bank admits an exact exposure alias, and arbitrary intervals of zero activity leave both cumulative hazards invariant.

Screened in 0.10.45. The single-bank alias is the reciprocity of intensity and time in an integrated exposure. Separating them with a second record of different response is established for time-temperature integrators (Stoforos and Taoukis 1998) and for two-nuclide burial dating (Granger and Muzikar 2001). D3-013 gives the general criterion. Sources were read as abstracts and index records.

[Record](../registry/d3.toml) · [Proof](../proofs/D3-011.md) · [test_endpoint_alias_and_pause](../tests/test_trace_clock_verification.py) · [Study](../directions/d3-time-and-matter/trace-clocks/protocol.md)

### D3-012

**A third activity shifts the two-bank duration reading from 32 to 36** · computation · computed · novelty reformulation · since 0.10.43

With 256 markers per bank and 4096 independent histories per activity, the old reader reports a mean of 36.0449 at constant activity 1.5 for 32 units. Its design-based interval is [35.2998,36.7900]. The controls at activities 1 and 2 give means of 32.0386 and 31.8390.

At activity 1.5 the mean reading is 36.045 for 32 elapsed units. The precommitted interval excludes 32 and includes 36. Both calibrated controls include 32. Novelty screened in 0.10.45: the reading of 36 is the population value of a known formula, and the two histories are the extremal pair of D3-013 for two banks.

Assumes [D3-011](#d3-011)

[Record](../registry/d3.toml) · [test_midlevel_challenge](../tests/test_third_activity.py) · [Study](../directions/d3-time-and-matter/third-activity/README.md)

### D3-013

**Marker banks needed to identify a duration, and the error with too few** · theorem · derived · novelty reformulation · since 0.10.44

For independent irreversible marker banks with responses f_j(a), the duration of a history with activities in a set A is a function of the cumulative hazards exactly when some combination sum_j c_j f_j equals one on A; otherwise two histories with levels in A have equal hazards and different durations. If every response vanishes at zero activity, a silent interval is invisible. For the responses a^j/64, j = 1..J, and K distinct positive levels the duration is identifiable exactly when J >= K. On an interval [alpha, beta] with 0 < alpha < beta it is identifiable for no J; the smallest worst-case relative error of any reading is 1/T_J((beta+alpha)/(beta-alpha)), T_J the Chebyshev polynomial, attained by a linear reader, and two histories on J+1 levels with equal hazards have durations in the ratio (1+eps)/(1-eps).

Decides the cubic-bank experiment queued after D3-012 without sampling: on the levels 1, 1.5 and 2 the three-bank reader returns 32 and 36 for the two histories that two banks confuse. On [1, 2] the errors are 1/3, 1/17, 1/99 and 1/577 for one to four banks, and the extremal pair for two banks is the pair of D3-012. The mathematics is Chebyshev's extremal polynomial and the Chebyshev-Markov moment problem (Krein and Nudelman); several integrating records with different responses are established in time-temperature integrators (Stoforos and Taoukis 1998) and two-nuclide burial dating (Granger and Muzikar 2001). The responses are prescribed, and the statement concerns the laws of the records, the limit of many markers.

Assumes [D3-011](#d3-011)

[Record](../registry/d3.toml) · [Proof](../proofs/D3-013.md) · [test_power_banks_identify_duration_exactly_when_they_reach_the_number_of_levels](../tests/test_marker_duration.py) · [test_a_cubic_bank_separates_the_d3_012_pair](../tests/test_marker_duration.py) · [test_the_d3_012_pair_is_the_extremal_pair_of_two_banks_on_the_interval](../tests/test_marker_duration.py) · [test_chebyshev_reader_attains_the_minimax_relative_error](../tests/test_marker_duration.py) · [test_silence_is_invisible_unless_a_bank_runs_without_activity](../tests/test_marker_duration.py) · [Study](../directions/d3-time-and-matter/marker-identifiability/README.md)

### D3-014

**Does the change of units stay a convention for quantum matter?** · question · open · novelty unknown · since 0.10.46

The author's question of 2026-12-02: spacetime and a time of matter may be interchangeable descriptions only at some levels, and the quantum level may need a different view. By D3-001 and D3-008, assigning time dilation to geometry or to matter is a convention for classical matter that shares one scale. Is the change of units still an exact equivalence when matter is quantum? (a) For one particle with an internal clock in a superposition of paths, where no single worldline exists and so no proper time along one. (b) For quantum fields, where the rescaling of the metric and of the masses can be anomalous. If the equivalence fails at either level, the two descriptions predict different observations there.

Literature read as abstracts. For (a): Zych, Costa, Pikovski and Brukner, Nature Communications 2, 505 (2011), arXiv:1105.4531, a clock in a superposition of paths loses interference visibility by the which-path information in its internal state; relational time of a clock subsystem, Hoehn, Smith and Lock, arXiv:1912.00033. For (b) the published answers disagree: Kamenshchik and Steinwachs, arXiv:1408.5769, find the one-loop divergences of the two frames to differ off shell; Falls and Herrero-Valea, arXiv:1812.08187, find a different S-matrix through an anomaly; Pandey and Banerjee, arXiv:1610.00584, find equivalence in a quantised cosmological model. First calculation for (a): the action of a particle with internal energy is unchanged by the change of units, so check that every amplitude and the visibility of a clock in two paths are the same in both descriptions, with the constant of action held fixed. A failure, or a proved anomaly in (b), would add a second exception to the statement that the founding idea is a convention. 0.10.48: part (a) is answered by D3-015, the convention survives for one quantum particle. Part (b) stays open. Six papers were read in full by an assistant reader (Calmet and Yang arXiv:1211.4217; Kamenshchik and Steinwachs arXiv:1408.5769; Falls and Herrero-Valea arXiv:1812.08187; Herrero-Valea arXiv:1602.06962; Pandey and Banerjee arXiv:1610.00584; arXiv:1611.07043); three abstracts were checked a second time, the details from the full texts were not. None treats a prescribed change of units on a fixed background with the masses rescaled. For quantum matter on a classical background Calmet and Yang find the descriptions equivalent once the Jacobian of the measure is carried along; the papers with a dynamical metric disagree, and the disagreement is about whether measure, regulator and ordering are transformed with the variables or fixed in each description separately.

Assumes [D3-001](#d3-001), [D3-008](#d3-008)

Source · Author, session of 2026-12-02

[Record](../registry/d3.toml)

### D3-015

**For one quantum particle the change of units is exact when its wave equation is conformally covariant** · theorem · derived · novelty known · since 0.10.48

Under the change of units g -> Omega^2 g, m -> m / Omega with Omega = 1/N for a static metric of lapse N: the Hamiltonian N sqrt(M^2 c^4 + c^2 h^{ij} p_i p_j) of a particle whose mass M contains its internal energy is the same function of position, momentum and internal energy in both descriptions. The scalar operator K = Box + m^2 + xi R in n dimensions obeys K[g~, m~] phi~ = Omega^(-(n+2)/2) K[g, m] phi + (xi - xi_c)(R~ - R / Omega^2) phi~ with phi~ = Omega^((2-n)/2) phi and xi_c = (n-2)/(4(n-1)), so it is covariant exactly at xi_c. The massive Dirac equation in two dimensions is covariant with psi~ = Omega^(-1/2) psi. A two-level clock held on two paths has the visibility |cos(dE (N1 - N2) T / 2 hbar)| in both descriptions; for the strontium transition and one metre of height it first vanishes at 10.68 s. For minimal coupling in four dimensions the residual is (|grad N|^2 - N lap N) phi~, an energy of about 3e-76 J for a caesium atom at the surface of the Earth, 1.4e-52 of its red-shift energy over one metre.

Answers part (a) of D3-014: for one quantum particle the convention survives. Conformal covariance of the wave equations is textbook (Birrell and Davies, cited from memory and not checked) and the clock on two paths is the effect of Zych, Costa, Pikovski and Brukner (arXiv:1105.4531); added here is only that the description with uniform time and position-dependent energies gives the same visibility. The residual at minimal coupling compares two different matter models, not two descriptions of one. Ordering rules fixed separately in each description, and quantum fields, are outside the claim.

Assumes [D3-001](#d3-001), [D3-002](#d3-002)

[Record](../registry/d3.toml) · [Proof](../proofs/D3-015.md) · [test_hamiltonian_is_one_function_of_position_momentum_and_internal_energy_in_both_descriptions](../tests/test_quantum_units.py) · [test_scalar_wave_operator_is_covariant_in_two_dimensions_for_every_coupling](../tests/test_quantum_units.py) · [test_scalar_wave_operator_in_four_dimensions_is_covariant_only_at_one_sixth](../tests/test_quantum_units.py) · [test_minimal_coupling_residual_for_a_caesium_atom_in_the_earth_field_is_tiny](../tests/test_quantum_units.py) · [test_dirac_equation_in_two_dimensions_is_conformally_covariant_with_weights_minus_half_and_three_halves](../tests/test_quantum_units.py) · [test_clock_in_two_paths_has_the_same_visibility_in_the_geometry_and_the_matter_description](../tests/test_quantum_units.py) · [Study](../directions/d3-time-and-matter/quantum-units/README.md)

## D4

### ARC-004

**Imposed lattice geometry** · assumption · assumed · novelty known · since 0.3

Control computations on regular lattices and spherical shells put the dimension and the geometry in by hand.

Source · 0.3 section 6; 0.5 section 3

[Record](../registry/archive.toml)

### ARC-005

**A graph as one realisation of binding** · assumption · assumed · novelty known · since 0.6

In graph models, binding is realised as an undirected graph whose vertices are the elements and whose edges are the direct relations. This is one candidate only; binding itself is an open name.

A second reading of binding, inside the D1-007 walk: the coin that exchanges the two directions of motion of an excitation (D1-059, D1-060). It is likewise one candidate and not a definition.

Source · 0.6 sections 1 and 6

[Record](../registry/archive.toml)

### ARC-021

**Closed graphs reject a net source** · theorem · derived · novelty known · since 0.3

On a finite connected graph, 1^T L = 0, so the static equation L u = q has a solution only if the sources sum to zero; a positive total mass is inconsistent without boundary, compensation or another equation.

Assumes [ARC-005](#arc-005)

Source · 0.3 section 6, Closed graph

[Record](../registry/archive.toml) · [Proof](../proofs/ARC-021.md) · [test_closed_graph_rejects_net_source](../tests/test_graphs.py)

### ARC-022

**Uniform ball control converges at second order** · computation · reproduced · novelty known · since 0.3

The finite-volume graph Laplacian on equal radial shells reproduces the potential of a uniform ball with maximum errors 2.91e-3, 1.82e-4 and 1.14e-5 for 100, 400 and 1600 cells.

Recovered scheme: shells out to 10 ball radii, exact exterior value imposed at the outer face.

Assumes [ARC-004](#arc-004)

Source · 0.3 section 6, Uniform ball

[Record](../registry/archive.toml) · [test_uniform_ball_convergence](../tests/test_lattice.py) · [test_uniform_ball_is_second_order](../tests/test_lattice.py)

### ARC-025

**Flux law on regular lattices** · computation · reproduced · novelty known · since 0.5

For a compensated point source on periodic lattices of side 192, the field decays with fitted exponents 0.101, 1.041 and 2.098 in 1D, 2D and 3D, approaching d - 1.

Assumes [ARC-004](#arc-004)

Source · 0.5 section 3, Numerical lattice simulation

[Record](../registry/archive.toml) · [test_field_decay_table](../tests/test_lattice.py) · [test_one_dimensional_field_is_exactly_linear](../tests/test_lattice.py) · [test_green_function_solves_the_compensated_equation](../tests/test_lattice.py)

### ARC-027

**Degree does not fix dimension** · computation · reproduced · novelty known · since 0.7

Graphs with exactly six neighbours per vertex (ring, triangular torus, cubic torus, degree-preserving random rewiring) have mean distances that scale in different ways with N; the 6-regular tree grows exponentially.

The rewired graphs agree only statistically, because the original seed is unknown.

Assumes [ARC-005](#arc-005)

Source · 0.7 Iteration 5

[Record](../registry/archive.toml) · [test_mean_distance_of_regular_families](../tests/test_graphs.py) · [test_mean_distance_of_rewired_graph](../tests/test_graphs.py) · [test_degree_does_not_fix_dimension](../tests/test_graphs.py)

### ARC-028

**Rewarding short loops favours small clusters** · theorem · derived · novelty known · since 0.7

A graph of maximum degree 6 has at most 5N triangles (attained exactly by disjoint K7) and at most 18.75N four-cycles (attained by disjoint K6,6); objective functions counting short loops therefore favour small dense clusters.

Assumes [ARC-005](#arc-005)

Source · 0.7 Iteration 5, Does rewarding short loops select space?

[Record](../registry/archive.toml) · [Proof](../proofs/ARC-028.md) · [test_triangle_bound_is_attained_by_cliques](../tests/test_graphs.py) · [test_four_cycle_bound_is_attained_by_bipartite_blocks](../tests/test_graphs.py)

### ARC-029

**Shortest path does not fix the response** · theorem · derived · novelty known · since 0.7

Two arrangements with the same shortest path 2 have effective resistances 2 and 1, so the shortest-path length alone cannot serve as a universal physical distance.

Assumes [ARC-005](#arc-005)

Source · 0.7 Iteration 4

[Record](../registry/archive.toml) · [Proof](../proofs/ARC-029.md) · [test_shortest_path_does_not_fix_the_response](../tests/test_graphs.py)

### ARC-030

**A common substrate does not give a common limiting speed** · theorem · derived · novelty known · since 0.7

The wave equation on one cubic lattice has the relativistic form omega^2 = omega0^2 + c0^2 k^2 at long wavelengths, but two sectors with kappa = 1 and 1.44 have speeds in ratio 1.2, and the phase velocity is anisotropic (0.0278 % at |k|a = 0.1, 2.849 % at 1).

Assumes [ARC-004](#arc-004)

Source · 0.7 Iteration 6

[Record](../registry/archive.toml) · [Proof](../proofs/ARC-030.md) · [test_long_wavelength_dispersion_is_relativistic_in_form](../tests/test_lattice.py) · [test_two_sectors_on_one_lattice_have_different_speeds](../tests/test_lattice.py) · [test_lattice_anisotropy](../tests/test_lattice.py)

### ARC-031

**Like sources attract through an eliminated field** · theorem · derived · novelty known · since 0.7

Eliminating a field u with energy kappa/2 u^T L u + q^T u gives V_eff = -(1/2 kappa) q^T L^+ q. On a vertex-transitive graph two sources interact with the energy (q_a q_b / 2 kappa) R_ab, R being the effective resistance between them, so sources of equal sign attract.

Assumes [ARC-005](#arc-005)

Source · 0.7 Iteration 7, Where does attraction come from?

[Record](../registry/archive.toml) · [Proof](../proofs/ARC-031.md) · [test_like_sources_attract_through_the_eliminated_field](../tests/test_graphs.py) · [test_interaction_energy_is_the_resistance_distance](../tests/test_graphs.py)

### ARC-032

**Short-loop optimisation runs stayed connected** · computation · reported · novelty known · since 0.7

Nine optimisations of 60 000 proposed changes each increased the number of rewarded cycles; none broke into components and none reached the known global maximum.

Not reproducible: the objective function and the proposal rule were not recorded.

Source · 0.7 Iteration 5

[Record](../registry/archive.toml)

### ARC-033

**Force law from volume and walk dimensions** · conjecture · reported · novelty known · since 0.7

If the number of elements grows as r^d_V and a probe diffuses with walk dimension d_w < d_V, the static response decays as r^(d_w - d_V) and its gradient as r^-(d_V - d_w + 1); only d_V = 3, d_w = 2 give 1/r^2.

Stated under homogeneity and convergence assumptions that are not made precise.

Source · 0.7 Iteration 7

[Record](../registry/archive.toml)

### ARC-045

**What selects three dimensions** · question · open · novelty unknown · since 0.5

Find a rule for the organisation of relations that yields stable three-dimensional scaling with ordinary transport, without writing the dimension into the model.

Question 13 of the matrix (ARC-073) puts this as a reversal. Three further candidates fail: the weight of fluctuating fields (ARC-098), the pair statistic of an order (ARC-090) and random graphs of fixed degree (ARC-094).

Source · 0.5 section 3; 0.7 Iterations 5 and 7

[Record](../registry/archive.toml)

### ARC-090

**Pair statistics do not fix the dimension of an order** · computation · reproduced · novelty known · since 0.10.24

Two events sprinkled into a causal diamond of d-dimensional Minkowski space are related with probability Gamma(d + 1) Gamma(d / 2) / (2 Gamma(3 d / 2)), which is 1/2 for d = 2 and 1/10 for d = 4. An order with two levels in which one tenth of all pairs are related has exactly the pair statistic of four dimensions and contains no chain of three events.

The recomputation uses an exact order on twenty elements with 19 related pairs. The archive used random two-level orders on 256 and 1,024 elements and found the dimensions 3.988 and 4.000. Its estimates for sprinkled orders (for 1,024 events 1.990, 3.001 and 3.988 from pairs in two, three and four dimensions) are statistical and not recomputed. The estimator of Myrheim and Meyer is known, and so is the caveat that it is meant for orders that come from a spacetime (Surya 2019, cited by the archive).

Source · Archive 0.48 (report 0.46-0.50, section 0.48)

[Record](../registry/archive.toml) · [test_pairs_alone_do_not_fix_the_dimension_of_an_order](../tests/test_archive_checks.py)

### ARC-094

**Random graphs of degree six, and a static response of long range** · computation · reported · novelty known · since 0.10.24

The number of labelled graphs of degree six on N vertices grows as exp(3 N ln N + O(N)), so one cubic lattice has at most the share exp(-2 N ln N + O(N)). For 4,096 vertices the archive reports mean distances 341.75 for a ring, 12.00 for a cubic lattice, 10.68, 8.19 and 5.73 after about 0.2 %, 2 % and 18 % of the edges are rewired and 5.06 for a random graph, with gaps of the normalised Laplacian from 5.49e-6 for the ring to 0.2554 for the random graph. Eliminating a static field of mass mu on a cubic lattice gives the response exp(-mu r) / (4 pi r), within 0.45 % of the inverse-square force at r = 16 for mu = 0.

Known: random regular graphs have distances of order log N (Bollobás and Fernandez de la Vega 1982) and a few rewired edges shorten distances sharply (Watts and Strogatz 1998), both cited by the archive. The mean distances of the ring, the cubic lattice and the random graph are the ones recomputed for ARC-027. The rewiring series, the gaps and the lattice response are not recomputed. Slow transport does not select three dimensions, since the ring transports more slowly still. A static response of long range does not mean that a change is felt at once (ARC-031).

Source · Archive 0.52 and 0.56 (report 0.51-0.55 section 0.52, report 0.56-0.60 section 0.56)

[Record](../registry/archive.toml)

### ARC-098

**The weight of fluctuating fields lowers the share of the cube** · computation · reproduced · novelty unknown · since 0.10.24

There are 19,355 labelled graphs of degree three on eight vertices; 19,320 are connected and 840 of them are cubes. Integrating out n Gaussian fields weights a connected graph by det'(L)^(-n/2), det'(L) being the product of the nonzero eigenvalues of its Laplacian. The share of the cubes is then 4.348 %, 3.249 %, 2.251 %, 0.822 %, 0.04796 % and 0.0000772 % for n = 0, 4, 8, 16, 32 and 64.

The enumeration is elementary. The cube has 384 spanning trees, and the weight favours graphs with few. No search was made for the statement about the weights. The archive adds, for 216 vertices of degree six, that log det' per vertex is smallest for the ring (1.5236), then the triangular lattice (1.6326), the cubic lattice (1.6830) and random graphs (1.6916); that comparison of selected graphs is not recomputed and is not a measure on all graphs.

Source · Archive 0.57 (report 0.56-0.60, section 0.57)

[Record](../registry/archive.toml) · [test_fluctuating_fields_disfavour_the_cube_among_graphs_of_degree_three](../tests/test_archive_checks.py)

## D5

### ARC-001

**Quantum formalism for clocks** · assumption · assumed · novelty known · since 0.1

Clocks are finite-dimensional quantum systems: states in a Hilbert space split as a tensor product, one factor per clock, with unitary evolution generated by a Hamiltonian.

Source · 0.1-0.2 Iteration 5; 0.3 section 1

[Record](../registry/archive.toml)

### ARC-002

**Weak-field energy-energy coupling** · assumption · assumed · novelty known · since 0.2

Clock couplings follow from the Newtonian potential between masses M_i = m_i + H_i/c^2 at fixed distances, giving H_int = -G H_A H_B / (r c^4).

Assumes [ARC-001](#arc-001)

Source · 0.1-0.2 Iteration 5; 0.3 section 1

[Record](../registry/archive.toml)

### ARC-015

**Gravitational coupling of real clocks is negligible** · computation · reproduced · novelty known · since 0.2

Two 429 THz optical transitions 1 micrometre apart acquire a relative phase at 6.33e-42 rad/s; one radian takes about 5e33 years.

Assumes [ARC-002](#arc-002)

Source · 0.1-0.2 Iteration 5; 0.3 section 5

[Record](../registry/archive.toml) · [test_gravitational_clock_coupling_is_negligible](../tests/test_reference.py)

### ARC-016

**Conditional evolution from a stationary history state** · computation · reproduced · novelty known · since 0.3

For the three-clock network H = n0 + 1.3 n1 + 1.7 n2 - 0.12 n0 n1 - 0.08 n1 n2 and a 256-level reference clock, the state solving (H_R + H - E) Psi = 0 yields, conditioned on each reading t_k, exactly exp(-i H t_k)|+++> up to a global phase, while the network alone is maximally mixed.

D1-054 gives a stationary state of the D1-007 walk in which the site of a moving excitation stands where the reference clock stands here, and no clock is added. What plays that part for an excitation at rest is D1-057.

Assumes [ARC-001](#arc-001)

Source · 0.3 section 2

[Record](../registry/archive.toml) · [test_energies_are_multiples_of_omega](../tests/test_clocks.py) · [test_history_state_satisfies_constraint](../tests/test_clocks.py) · [test_conditional_states_reproduce_schroedinger_evolution](../tests/test_clocks.py)

### ARC-017

**Contrast of a clock in a diagonal network** · theorem · derived · novelty known · since 0.3

For an initial product of |+> states and couplings -J_ij n_i n_j, the interference contrast of clock i is V_i(t) = prod_j |cos(J_ij t / 2)| and its entropy is h_2((1 + V_i)/2); the rate of clock 0 has mean 0.94 and spread 0.06.

Known: this is the decoherence factor of a central spin with Ising couplings (Cucchietti, Paz, Zurek, Phys. Rev. A 72, 052113, 2005). The proof covers the contrast formula and the entropy; the mean and spread of the rate of clock 0 are checked by test.

Assumes [ARC-001](#arc-001)

Source · 0.3 section 3

[Record](../registry/archive.toml) · [Proof](../proofs/ARC-017.md) · [test_contrast_table](../tests/test_clocks.py) · [test_conditional_rate_of_clock_zero](../tests/test_clocks.py)

### ARC-018

**Many independent sources sharpen the rate** · theorem · derived · novelty known · since 0.3

A clock coupled with strength j0/n to n independent sources in |+> has mean rate 1 - j0/2, spread j0/(2 sqrt n) and contrast |cos(j0 t/(2n))|^n, which tends to 1 at fixed t. The limit is not uniform in t.

Known: Gaussian suppression of coherence by many independent spins follows from the central limit theorem (Zurek, Cucchietti, Paz, arXiv:quant-ph/0312207; Cucchietti, Paz, Zurek, 2005).

Assumes [ARC-001](#arc-001)

Source · 0.3 section 4

[Record](../registry/archive.toml) · [Proof](../proofs/ARC-018.md) · [test_many_independent_sources](../tests/test_clocks.py) · [test_independent_sources_brute_force](../tests/test_clocks.py)

### ARC-019

**GHZ-correlated sources do not average out** · theorem · derived · novelty known · since 0.3

With the same total coupling, n sources in a GHZ state give spread 0.06 and contrast |cos(0.06 t)| for every n.

Same mechanism as ARC-018 with fully correlated sources; no claim of novelty.

Assumes [ARC-001](#arc-001)

Source · 0.3 section 4, GHZ counterexample

[Record](../registry/archive.toml) · [Proof](../proofs/ARC-019.md) · [test_ghz_sources_do_not_average_out](../tests/test_clocks.py)

### ARC-020

**Dephasing does not prove entanglement** · theorem · derived · novelty known · since 0.3

Under a diagonal coupling the local contrast of A is the same whether B starts in |+> (A and B become entangled) or in I/2 (they never do): it depends only on the distribution of B's energy.

Assumes [ARC-001](#arc-001)

Source · 0.3 section 5

[Record](../registry/archive.toml) · [Proof](../proofs/ARC-020.md) · [test_dephasing_does_not_prove_entanglement](../tests/test_clocks.py)

### ARC-047

**Subsystems without a privileged split** · question · open · novelty unknown · since 0.8

Does the dynamics itself fix the division of the world into subsystems, or is the division a choice of description?

Answered in part, for networks of two-level clocks with a diagonal pairwise Hamiltonian: such a network has exactly n + 1 divisions into n clocks (D5-004, D5-007), and a tunnelling term on every clock leaves one (D5-009). Whether a Hamiltonian fixes the division into subsystems in general is disputed in the literature (Cotler, Penington, Ranard; Stoica; Soulas, Franzmann, Di Biagio) and stays open.

Source · 0.8 sections 2, 6 and 8

[Record](../registry/archive.toml)

### ARC-048

**Universality of ideal clocks** · question · answered · novelty unknown · since 0.2

Different ideal clocks on the same trajectory must show the same proper time; find the condition on the couplings that guarantees it.

Answered in 0.9.7 by D5-012: the coupling must be proportional to the energies of both clocks. Known from the literature: universal dilation of composite quantum systems requires the mass-energy operator M = m + H/c^2 (Zych, Brukner, Nature Physics 2018, arXiv:1502.00971). Why nature satisfies the condition is ARC-041.

Source · 0.2 postulate 8; 0.3 postulate 7

[Record](../registry/archive.toml)

### D5-001

**Relative readings keep the pairwise form** · theorem · derived · novelty reformulation · since 0.8.2

Relabel the configurations of n >= 2 two-level clocks by n_i -> n_i XOR n_k for every i != k, so that each clock is described as agreeing or disagreeing with clock k. Every energy with only constant, single-clock and pairwise terms is mapped to an energy of the same form, with gaps and couplings given in closed form. With the symmetries of the cube these maps generate a group of order 2^n (n+1)!, and a network with distinct energy levels has at least n + 1 inequivalent readings as n pairwise-coupled clocks. In particular, free clocks read relative to one of them are all coupled to it.

The map is the Ising transformation that trades a field for a coupling to an extra spin, and the group is that of permutations and switchings of the cuts of a complete graph; on basis states it is the Z2 change of quantum reference frame (de la Hamette, Galley 2020, Example 2). The reading as an ambiguity of the division into clocks is the reformulation.

Assumes [ARC-001](#arc-001)

Source · Review session of 2026-12-01

[Record](../registry/d5.toml) · [Proof](../proofs/D5-001.md) · [test_relative_reading_keeps_pairwise_form](../tests/test_readings.py) · [test_closed_form_of_the_relative_parameters](../tests/test_readings.py) · [test_order_of_the_reading_group](../tests/test_readings.py) · [test_relative_readings_are_not_cube_symmetries](../tests/test_readings.py) · [test_free_clocks_look_coupled_in_a_relative_reading](../tests/test_readings.py)

### D5-002

**Four clocks have exactly five readings** · theorem · derived · novelty reformulation · since 0.8.2

For n = 4 the relabellings that map every pairwise energy to a pairwise energy are exactly the 1920 elements of the group of D5-001. A network of four pairwise-coupled clocks with generic gaps and couplings therefore has exactly five readings: the original one and the four relative ones.

Computer-assisted: one step enumerates the 65536 sign functions on 16 configurations. Superseded by D5-004, which proves the statement for every n >= 4 without computation; the group is the automorphism group of the folded cube, which is known.

Assumes [ARC-001](#arc-001), [D5-001](#d5-001)

Source · Review session of 2026-12-01

[Record](../registry/d5.toml) · [Proof](../proofs/D5-002.md) · [test_four_clocks_have_exactly_five_readings](../tests/test_readings.py) · [test_order_of_the_reading_group](../tests/test_readings.py) · [test_an_arbitrary_relabelling_breaks_pairwise_form](../tests/test_readings.py)

### D5-003

**Three clocks are exceptional** · computation · computed · novelty known · since 0.8.2

For n = 3 exactly 1152 relabellings keep every pairwise energy pairwise, against 192 in the group of D5-001. A network of three clocks with generic couplings has 24 readings, and the chain of archive 0.3, which has no 0-2 coupling, has 48. For three clocks the pairwise condition is a single linear equation, so it constrains much less than for larger networks.

Exhaustive over all 40320 relabellings. Explained by D5-004: for three clocks the folded cube is the complete bipartite graph K_{4,4}, which has 1152 automorphisms. The order also matches the exceptional isometry group Sym(3) x Sym(4) of the cut cone on four nodes (Deza, Goldengorin, Pasechnik 2006): 1152 / 8 = 144.

Assumes [ARC-001](#arc-001), [D5-001](#d5-001)

Source · Review session of 2026-12-01

[Record](../registry/d5.toml) · [test_three_clocks_are_exceptional](../tests/test_readings.py) · [test_archive_chain_has_48_readings](../tests/test_readings.py)

### D5-004

**Exactly n + 1 readings for every n >= 4** · theorem · derived · novelty reformulation · since 0.8.2

For every n >= 4 the group of D5-001 contains all relabellings that map every pairwise energy to a pairwise energy, so that a generic network of n pairwise-coupled clocks has exactly n + 1 readings.

Stated as a conjecture in 0.8.2, proved in 0.9.2. The relabellings that keep the pairwise form are the automorphisms of the folded cube, the graph that joins configurations related by an elementary flip, because the projector onto pairwise energies depends only on d (n + 1 - d). The automorphism group of the folded cube is known (Mirafzal, arXiv:1103.4351); the reduction of the question about clock networks to that graph is the contribution here.

Assumes [D5-001](#d5-001)

Source · Review session of 2026-12-01

[Record](../registry/d5.toml) · [Proof](../proofs/D5-004.md) · [test_projector_depends_only_on_the_folded_distance](../tests/test_readings_folded_cube.py) · [test_reading_group_consists_of_automorphisms_of_the_folded_cube](../tests/test_readings_folded_cube.py) · [test_folded_cube_has_exactly_the_automorphisms_of_the_reading_group](../tests/test_readings_folded_cube.py) · [test_two_steps_apart_means_two_common_neighbours](../tests/test_readings_folded_cube.py) · [test_three_clocks_all_pairwise_relabellings_are_automorphisms_of_k44](../tests/test_readings_folded_cube.py)

### D5-005

**What is the same in every reading** · question · answered · novelty unknown · since 0.8.2

How do the rate, the contrast and the entanglement of a clock change between the readings of one network, and which statements about clock networks (ARC-017 to ARC-020) hold in every reading?

Answered in 0.9.1 by D5-007 and D5-008. The same in every reading: the energy levels and their probabilities, the return amplitude, and the frequencies of each elementary flip. Dependent on the reading: which flips count as clocks, the gaps and couplings, the contrast of a clock and the entanglement between clocks. ARC-017 holds in every reading with that reading's couplings; ARC-018 (many sources sharpen the rate) does not carry over, because the couplings to the reference clock are not small.

Assumes [D5-001](#d5-001)

Source · Review session of 2026-12-01

[Record](../registry/d5.toml)

### D5-006

**Which terms select a single reading** · question · answered · novelty unknown · since 0.8.2

Which non-commuting terms added to a pairwise-coupled network, for example tunnelling between the two levels of each clock, leave only one reading in which the Hamiltonian is a sum of single-clock and pairwise terms?

Answered in 0.9.1 by D5-009 for the n + 1 readings of D5-001: tunnelling of every clock leaves exactly one. The general question, over all divisions into subsystems, is the subject of the theorem of Cotler, Penington and Ranard and of the opposing result of Stoica (review: arXiv:2512.07468) and is not settled here.

Assumes [D5-001](#d5-001)

Source · Review session of 2026-12-01

[Record](../registry/d5.toml)

### D5-007

**A reading is a choice of n of the n + 1 elementary flips** · theorem · derived · novelty reformulation · since 0.9.1

A network of n clocks has n + 1 elementary flips: the flip of each clock and the flip of all clocks at once; their product is the identity. Every labelling of D5-001 uses n of them as its clocks and is determined by the one it leaves out: the original reading leaves out the flip of everything, the reading relative to clock k leaves out the flip of clock k. The transition frequencies of each flip do not depend on the reading.

The n + 1 elementary flips are the generators of the folded cube as a Cayley graph, a standard object (Mirafzal, arXiv:1103.4351). Reading them as n + 1 candidate clocks, of which a description uses n, is the reformulation.

Assumes [D5-001](#d5-001)

Source · D5 task 3

[Record](../registry/d5.toml) · [Proof](../proofs/D5-007.md) · [test_every_reading_uses_n_of_the_elementary_flips](../tests/test_readings_invariants.py) · [test_a_relabelling_outside_the_group_uses_other_flips](../tests/test_readings_invariants.py) · [test_frequencies_of_a_flip_do_not_depend_on_the_reading](../tests/test_readings_invariants.py) · [test_frequencies_of_the_flip_of_everything](../tests/test_readings_invariants.py)

### D5-008

**Contrast and entanglement of a clock depend on the reading** · theorem · derived · novelty reformulation · since 0.9.1

The state with every clock in |+> is the same in every reading, but its later contrast is not: in the reading relative to clock k the contrast of clock i is the product of |cos(J'_ij t / 2)| with the couplings of that reading. Free clocks never entangle in the original reading and are periodically maximally entangled in a relative one, with contrast |cos(gap_i t)|. Every reading agrees on the energy levels, their probabilities and the return amplitude.

That entanglement depends on the reference frame is known for quantum reference frames (Giacomini, Castro-Ruiz, Brukner 2019). Consequence for archive 0.3: the time at which a clock becomes unreadable belongs to one reading; for the archive network clock 0 has contrast 0.995 in the original reading and 0.07 relative to clock 2 at t = 1.6.

Assumes [D5-001](#d5-001), [ARC-017](#arc-017)

Source · D5 task 3

[Record](../registry/d5.toml) · [Proof](../proofs/D5-008.md) · [test_uniform_state_is_the_same_in_every_reading](../tests/test_readings_invariants.py) · [test_contrast_in_a_relative_reading](../tests/test_readings_invariants.py) · [test_archive_clock_loses_contrast_much_sooner_in_a_relative_reading](../tests/test_readings_invariants.py) · [test_free_clocks_entangle_only_in_the_relative_reading](../tests/test_readings_invariants.py) · [test_a_product_state_can_be_entangled_in_another_reading_at_once](../tests/test_readings_invariants.py) · [test_what_every_reading_agrees_on](../tests/test_readings_invariants.py)

### D5-009

**Tunnelling selects the reading** · theorem · derived · novelty new · since 0.9.1

Add to a pairwise-coupled network of n >= 3 clocks the terms g_a F_a over the n + 1 elementary flips. Among the n + 1 readings of D5-001, the one that leaves out the flip F_b has only single-clock and pairwise terms if and only if g_b = 0. The number of such readings equals the number of vanishing amplitudes: all n + 1 without tunnelling, exactly one when every clock of one reading tunnels.

Meets the refutation criterion of D5 within the readings compared: the ambiguity of the division into clocks exists only for diagonal, hence degenerate, dynamics. In the spirit of the uniqueness theorem of Cotler, Penington and Ranard, but much weaker: it compares n + 1 readings, not all divisions into subsystems. Literature search of 2026-12-01 (tensor product structures from the Hamiltonian: Cotler-Penington-Ranard; Stoica, arXiv:2102.08620; Soulas-Franzmann-Di Biagio, arXiv:2512.07468): this statement was not found; it is elementary and may be folklore. Outside the n + 1 readings other local descriptions can exist, for example the Kramers-Wannier dual of a chain in a transverse field.

Assumes [D5-001](#d5-001), [D5-007](#d5-007)

Source · D5 task 4

[Record](../registry/d5.toml) · [Proof](../proofs/D5-009.md) · [test_pauli_weights_of_simple_operators](../tests/test_readings_invariants.py) · [test_tunnelling_of_every_clock_selects_the_original_reading](../tests/test_readings_invariants.py) · [test_number_of_local_readings_is_the_number_of_absent_flips](../tests/test_readings_invariants.py) · [test_flip_of_everything_is_one_clock_in_a_relative_reading](../tests/test_readings_invariants.py)

### D5-010

**A wrong reading is good for as long as its reference clock does not tunnel** · theorem · derived · novelty reformulation · since 0.9.2

For a pairwise-coupled network with tunnelling amplitudes g_a on the n + 1 elementary flips, the reading that leaves out the flip F_b describes the network by a Hamiltonian with only single-clock and pairwise terms, up to an error of at most |g_b| t in every amplitude. The reading relative to clock k is therefore a valid local description for times short compared with 1/|g_k|.

The bound itself is the standard estimate for a perturbed unitary evolution; its reading as the lifetime of a description relative to a clock is what is recorded here.

Assumes [D5-009](#d5-009)

Source · D5 task 6

[Record](../registry/d5.toml) · [Proof](../proofs/D5-010.md) · [test_a_wrong_reading_is_good_for_as_long_as_its_reference_does_not_tunnel](../tests/test_readings_folded_cube.py)

### D5-011

**Off-resonant tunnelling keeps a wrong reading good for much longer** · computation · computed · novelty known · since 0.9.2

When the tunnelling amplitude g of the reference clock is small compared with the smallest transition frequency omega of its flip, the error of the reading relative to it stays near 2 g / omega for times up to the order of omega / g^2, far beyond the time 1/g of D5-010. In the computed example g = 0.01 and omega > 0.5: the error at t = 100 is below 3 g / omega while g t = 1.

The behaviour is that of first-order perturbation theory with a second-order level shift g^2 / omega. One example, four clocks; no bound is proved.

Assumes [D5-010](#d5-010)

Source · D5 task 6

[Record](../registry/d5.toml) · [test_off_resonant_tunnelling_keeps_the_wrong_reading_good_for_much_longer](../tests/test_readings_folded_cube.py)

### D5-012

**Dilation is universal exactly for energy-energy coupling** · theorem · derived · novelty known · since 0.9.7

In a network with gaps a_i and couplings J_ij, co-located clocks of different gaps are shifted by the same fraction for every configuration of the sources if and only if J_ij = a_i g_j, with g_j independent of the clock. Applied to every clock as a source as well, this gives J_ij = kappa_ij a_i a_j: a coupling between the energies of the clocks.

The quantum formulation of the equivalence principle (Zych, Brukner 2018). Answers ARC-048 for the model; why nature satisfies the condition is ARC-041. The form of the couplings is not preserved by relative readings, so universality is a statement about one reading.

Assumes [ARC-001](#arc-001)

Source · D5 task 5; archive 0.2 postulate 8

[Record](../registry/d5.toml) · [Proof](../proofs/D5-012.md) · [test_dilation_is_universal_exactly_for_energy_energy_coupling](../tests/test_clocks.py)

### D5-013

**Bounded clock agreement and a common factor are distinct tests** · computation · computed · novelty reformulation · since 0.10.64

In the frozen three-rotor and four-qubit study of issue #17, all eligible rotor pair bounds hold, while differential rotor energy changes fail the rank-one rate test. In the quantum network, transported physical probes agree across five canonical descriptions: standard, ground-source and uniformly scaled controls have rank-one compatible calibrated rates, whereas doubling only one source coupling gives resolved incompatibility. Reference-coordinate flips that become collective transitions are different clocks, not failures of physical-observable covariance.

Frozen protocol, independent path/phase implementations and analytic derivation. Turning-point intervals are ineligible under D1-004. Finite preparations and three physical probes; no universal time law or gravity dynamics is derived. D1-004, D5-007 and D5-012 supply the prior analytic mechanisms.

Assumes [D1-004](#d1-004), [D5-001](#d5-001), [D5-004](#d5-004), [D5-012](#d5-012)

[Record](../registry/d5.toml) · [test_unwrapped_rotor_path_and_theorem_hypotheses](../tests/test_clock_agreement.py) · [test_transport_signed_control_and_full_hamiltonian_scale](../tests/test_clock_agreement.py) · [test_rank_thresholds_and_scoped_invalidity](../tests/test_clock_agreement.py) · [test_same_transition_transported_and_collective_control](../tests/test_clock_agreement_replication.py) · [test_verifier_rejects_nonfinite_or_tampered_frequencies](../tests/test_clock_agreement_replication.py) · [Study](../directions/d5-subsystems/clock-agreement/README.md)

### D5-014

**Basis records preserve information under supported storage, while agreement alone does not** · computation · computed · novelty reformulation · since 0.10.65

In the frozen four-qubit record study, copying orthogonal source symbols into blank registers and then applying diagonal storage preserves disjoint physical conditional distributions and the fixed decoder. All eligible leakage checks under the specified source or register transitions satisfy min(1,t^2*(sum|g|)^2) to the frozen tolerance. Physical-observable transport preserves the predictions in five descriptions. Copied coordinate registers relative to the source can agree with zero original-symbol information; physical records can retain the original symbol while agreement with the current source falls. Global coherent-versus-mixture trace distance and controlled full echoes distinguish coherence from mere agreement.

576 physical settings, five descriptions, two observable families; independently implemented matrix-exponential and spectral evolution. Fixed basis, tensor factors, quantum formalism and preparation are inputs. Initial-support hypotheses gate each leakage bound. Neither arbitrary-state cloning nor a unique measurement outcome is derived. The note includes an independent proof of support preservation and the unitary perturbation estimate.

Assumes [ARC-001](#arc-001), [D5-001](#d5-001), [D5-013](#d5-013)

[Record](../registry/d5.toml) · [test_pulse_truth_table_and_hermitian_hamiltonians](../tests/test_record_persistence.py) · [test_calibration_ties_and_reference_c_local_unreadability](../tests/test_record_persistence.py) · [test_echo_reverses_known_storage_but_copy_only_can_retain_phase](../tests/test_record_persistence.py) · [test_support_failures_remain_distinct_from_ineligible_cases](../tests/test_record_persistence.py) · [test_no_copy_gate_and_source_agreement_lapse_are_distinct](../tests/test_record_persistence_replication.py) · [test_verifier_rejects_changed_decoder_and_coherent_symbol_score](../tests/test_record_persistence_replication.py) · [Study](../directions/d5-subsystems/records/README.md)
