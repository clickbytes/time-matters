# P13 - Olbers' paradox, Maxwell's demon (Landauer and Bennett) and the Gibbs paradox (all solved)

## Olbers' paradox

Why is the night sky dark if the universe is infinite and uniformly filled with stars? The standard resolution is that the universe has a finite age, so the light of only a finite volume has arrived, and that the expansion redshifts and dilutes the light; the finite age dominates quantitatively, and the redshift is a smaller correction (Wesson, Valle and Stabell 1987; Wesson 1991, which computes the extragalactic background light and compares it with observation). Status: solved.

## Maxwell's demon

A demon that sorts molecules seems to lower the entropy of a closed gas. Szilard (1929) reduced the problem to one bit and one molecule; Landauer (1961) showed that erasing a bit dissipates at least kT ln 2; and Bennett (1982) concluded that the demon's memory must be erased, which restores the second law. Experiments confirm the Landauer bound for a single colloidal bead in a double-well potential (Berut et al. 2012) and show information-to-energy conversion with a Szilard-type engine (Toyabe et al. 2010). The modern view is the thermodynamics of information (Parrondo, Horowitz and Sagawa 2015). Some authors dispute the logical status of Landauer's principle as an independent law; I did not look at that literature. Status: solved, at least in the standard textbook reading.

## Gibbs paradox

The entropy of mixing is nonzero for different gases and drops to zero for identical gases, which looks discontinuous as the difference is made small. Standard resolutions are: the entropy depends on what the observer can distinguish (Jaynes); the correct counting is N! and the entropy is extensive once the Boltzmann definition is applied properly (Swendsen 2006); and the role of quantum indistinguishability is debated: Saunders (2006) and Versteegh and Dieks (2011) argue about whether the factor N! needs quantum indistinguishability or only a classical argument, with Dieks (2018) arguing for particle individuality. Status: solved as a calculation, with a continuing philosophical disagreement about what the resolution means.

## What the lattice model lacks

Olbers: a cosmology (finite age, expansion, a distribution of sources); the walk has none (compare P06). Maxwell's demon: a thermodynamic bath, a memory register and a coarse-grained entropy; the walk is a unitary single-particle system and has no entropy of mixing and no erasure. Gibbs: a many-particle ensemble; the walk could be extended to indistinguishable walkers on the same lattice, but the model would then need a statistical-mechanics layer that it does not have. Note that the programme's assumption that all masses and clock rates scale together has no bearing on any of these three. All three are solved in the standard theory and out of reach for the model.

## References

See `references.bib` (keys prefixed `P13:`): `P13:wesson1987`, `P13:wesson1991` (Olbers); `P13:szilard1929`, `P13:landauer1961`, `P13:bennett1982`, `P13:berut2012`, `P13:toyabe2010`, `P13:parrondo2015` (demon); `P13:swendsen2006`, `P13:saunders2006`, `P13:versteegh2011`, `P13:dieks2018` (Gibbs). Journal data and DOIs were checked on Crossref; I did not read the papers.

## Unverified

- The descriptions of content (Szilard's one-bit reduction, Bennett's erasure argument, the Landauer bound, the Gibbs positions of Saunders, Versteegh and Dieks and of Swendsen) are from my knowledge of the papers, checked only for title, authors and bibliographic data; the one-sentence summaries of the Gibbs debate in particular should be re-read before being quoted.
- Jaynes (1992, "The Gibbs paradox", in Maximum Entropy and Bayesian Methods): no DOI, not added to the bib file.
- Harrison's book on Olbers' paradox (Darkness at Night, 1987): no DOI, not added.
- The statement that some authors dispute the independent status of Landauer's principle is from memory, with no reference.
