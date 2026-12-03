# P05 - Charge in free fall: does a freely falling charge radiate, and for whom?

## The paradox

Larmor's formula says that an accelerated charge radiates. The equivalence principle says that a freely falling frame is locally inertial, so a charge in free fall should not radiate, while a charge held at rest in a gravitational field (or, equivalently, uniformly accelerated in flat space) should. Yet "radiates" seems to be an absolute statement that all observers must agree on, and the energy balance of a uniformly accelerated charge looks inconsistent (the radiated power is non-zero while the Schott term and the force on the charge show no net loss).

## Where the literature stands (2026)

The classical resolution is old. Fulton and Rohrlich worked out the field of a uniformly accelerated charge in 1960; Rohrlich (1963) argued that "radiation" is not an observer-independent notion: the charge radiates with respect to an inertial (freely falling) observer, but a co-moving (supported) observer sees a static field, and the principle of equivalence is respected because it applies only locally and the field of the charge is not a local quantity. Boulware (1980) gave the full retarded-field analysis: the radiation emitted by a uniformly accelerated charge goes entirely into the region behind the Rindler horizon, which a co-accelerating observer can never access, so nothing is detected, and the energy balance is saved. A later 1990s-2000s line (Parrott 2002, de Almeida and Saa 2006) reaches the same picture and shows the apparent paradox comes from misidentifying the energy (the Schott term) and from the global character of the event horizon. A minority of authors (Unnikrishnan 2014 is a recent example) still argue that the textbook resolution is a matter of definitions and that the equivalence principle in its strong form is violated for charges; I found no result after 2014 that changes the mainstream view. On the self-force side, Gralla, Harte and Wald (2009) derived the electromagnetic self-force rigorously, which fixes the radiation reaction (self-force) of a small charge in curved spacetime from first principles; I did not extract from it a statement about the free-fall case and cite it only as the modern basis for the self-force. At the quantum level, the radiation of a uniformly accelerated charge into the Rindler vacuum is connected to the emission and absorption of zero-energy Rindler photons (Higuchi, Matsas and Sudarsky 1992); I only note this and did not fetch the paper (see Unverified).

So the status is "solved, but only after the word radiation is relativised": radiation is frame-dependent, and so is the notion of a particle.

## What the lattice model lacks

The walk has no electromagnetic field. To address the paradox one would need (i) a U(1) gauge field coupled to the walk (a lattice gauge connection on the links with the Maxwell action), so that the walker sources a retarded field; (ii) a radiation-reaction term, i.e. back-action of the emitted field on the walker, to have an energy balance; (iii) an acceleration, which requires either an external potential or a position-dependent coin angle theta(x) acting as a gravitational potential; and (iv) the notion of a horizon, which a 1+1-dimensional discrete walk with a bounded light cone only has in the Rindler-like case theta(x) growing linearly. The rest phase per tick would then be the proper time of the walker, and the question of "for whom" becomes the question of which lattice frame defines the field vacuum. None of this is in the model; the paradox is out of reach.

## References

See `references.bib` (keys prefixed `P05:`): `P05:rohrlich1963`, `P05:boulware1980`, `P05:parrott2002`, `P05:almeida2006`, `P05:unnikrishnan2014`, `P05:gralla2009`. All have DOI and were checked against Crossref; the arXiv ids of Parrott, Unnikrishnan and Gralla et al. were checked on arxiv.org.

## Unverified

- Fulton and Rohrlich, Ann. Phys. 9, 499 (1960): DOI 10.1016/0003-4916(60)90105-6 verified on Crossref but not added to the bib file or read; the description of its content above is from memory and from the later papers.
- Higuchi, Matsas and Sudarsky, Phys. Rev. D 45, R3308 (1992): DOI 10.1103/PhysRevD.45.R3308 verified on Crossref (title and pages), but I did not read it; the physical statement above is from memory.
- The claim that no result after 2014 changes the mainstream view rests on one web search, not a systematic review.
