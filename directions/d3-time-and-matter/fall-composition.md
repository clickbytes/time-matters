# What the Earth-source free-fall contrasts bound

**ARC-105 answers ARC-059 within the passive ARC-104 model.** Relative
to the common neutron coupling, the two parameters are $x=\delta_H-
\delta_n$ and $y=\delta_B-\delta_n$. The datum for each experiment
is the first material minus the second. Its row is the difference
in the shares $(Z m_H/M,-B/M)$, averaged by sample mass.
The common factor and the active gravitational coupling are not
inferred here. The relation is linearized in the small differential
couplings, with a fixed Earth source and a common overall normalization.

| Earth-source experiment | Published samples | Eötvös estimate |
|:--|:--|:--|
| MICROSCOPE SUEP | TA6V (90% Ti, 6% Al, 4% V) minus PtRh10 (90% Pt, 10% Rh) by mass | $(-1.5\pm2.3_{\rm stat}\pm1.5_{\rm syst})\,10^{-15}$ |
| Eöt-Wash rotating balance | Solid Be bodies minus hollow Ti bodies, gold coating and Ti joints with unreported mass fractions | $(0.3\pm1.8)\,10^{-13}$ |

Use the [MICROSCOPE final result](https://arxiv.org/html/2209.15487),
Eq. (5), and the [instrument paper](https://arxiv.org/html/1909.10598),
§2.2.2 and Table 1, for alloys and the actual Pt isotope measurement.
The listed Pt isotope fractions sum to approximately one, so normalize
them within the Pt constituent and use the separate 90% Pt alloy
mass fraction. Other isotope masses and terrestrial mixes are from
[NIST isotopic compositions](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?all=all).
The [torsion result](https://arxiv.org/abs/0712.0607) supplies the Earth
projection, not the Sun or Galactic parameter. Its apparatus uses
matched masses and geometry. The [authors' apparatus review](https://arxiv.org/pdf/1207.2442)
§4 reports a roughly 300 nm gold coating and provides Be/Ti charge
ratios as an independent composition-scale check.

## Composition nuisance model and joint region

The papers do not report complete sample assays or composition
covariances. Treat the quoted alloy recipes as central values with
independently bounded Al, V and Rh fractions of half a mass percentage
point on each side (the majority metal balances). Include tabulated
isotopic allowances, a gold-coating fraction from zero to 0.2% on either
torsion sample, and unreported material fractions of at most 0.1% for
the flight samples and the Be bodies, 0.5% for the Ti bodies including
the joint. For those fractions, allow any effective shares within
$[0,1.01]\times[-0.02,0.02]$. These are declared sensitivity envelopes,
not measured tolerances or random draws. Double the mass-fraction
allowances as a stress check. The nominal matrix and the entrywise
radius of its enclosing composition box are

$$M=\begin{pmatrix}
0.05748752 & -0.00075218\\
-0.01588655 & 0.00243133
\end{pmatrix},\qquad
R=\begin{pmatrix}
0.00141836 & 0.00009136\\
0.00327714 & 0.00020875
\end{pmatrix}.$$

The rank is two. The 2-norm condition number is 27.84 before error
weighting and 1,695 after weighting. The strongest direction is nearly
$x-0.01308y$. The direction near $y$ with $x\simeq0.01308y$ is much
more weakly constrained. Assume independent Gaussian errors in the two
reported $\eta$ values and, for this calculation, add the MICROSCOPE
components in quadrature. This treats its systematic budget as an
effective standard deviation. For fixed composition $A$ the joint
region is $(A\vartheta-\eta)^T\Sigma^{-1}(A\vartheta-\eta)\le5.99146$,
with $\vartheta=(x,y)^T$. For uncertain composition take the union
over $|A-M|\le R$. Equivalently, for each row square and add the
positive excesses of $|(M\vartheta-\eta)_i|$ over $(R|\vartheta|)_i$,
after dividing by the observation standard deviations. Retain the
point when the sum is at most 5.99146. This set contains the
95% ellipse at every composition in the stated envelope.

| Simultaneous projections | $x$ | $y$ |
|:--|:--|:--|
| Nominal ellipse | $[-2.45,2.75]\,10^{-12}$ | $[-1.85,2.12]\,10^{-10}$ |
| Outer box for baseline nuisance region | $|x|\le3.64\,10^{-12}$ | $|y|\le2.44\,10^{-10}$ |
| Outer box with doubled allowances | $|x|\le4.50\,10^{-12}$ | $|y|\le2.78\,10^{-10}$ |

For the box bound write $M\vartheta=A\vartheta-(A-M)\vartheta$,
then multiply by $M^{-1}$ and take absolute values. Inverting the
nonnegative propagation series for $|M^{-1}|R$ bounds each
projection. The spectral radius is 0.152, or 0.273 when stressed.
Both are below one, proving full rank throughout the entire
corresponding composition box. The two couplings are separately
bounded under this model, with the binding direction much weaker.

~~~sh
uv run --locked python -m hrcm.fall_composition
uv run --locked pytest tests/test_fall_composition.py
~~~

[Matrix, uncertainty and region parameters](../../output/fall-composition.json).
Composition-dependent free-fall contrasts are established. We consulted
[Damour and Donoghue](https://arxiv.org/abs/1007.2792), charge
decomposition and binding discussion. The ARC-104 hydrogen/neutron
and total-binding coordinates here are not the dilaton charges.
There is no claim of novelty for the contrast method.

**Decision.** The Earth-source data close the two-parameter calculation
under its stated error and composition model. Actual assay data for the
residual coating, joints and impurities would permit an
experiment-specific uncertainty model. A third, compositionally
distinct Earth-source contrast could improve the poorly constrained
direction. None of these passive tests identifies an active source law.
