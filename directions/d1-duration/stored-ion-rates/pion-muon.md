# A primary-data screen of charged pions and muons

**D1-092 follows D1-085.** These flights and their independent rest
references give two separate dilation tests. They do not form the
equal-speed two-carrier null comparison of ARC-058.

| Carrier | Rest lifetime and origin | Independent flight speed | Quantity fitted in flight | Fractional sensitivity, one sigma |
|:--|:--|:--|:--|--:|
| Charged pion | $26.04\pm0.05$ ns, stopped positive pions in Nordberg–Lobkowicz–Burman (1967), quoted in Ayres et al., Table IV | TOF, $p=311.89\pm0.32$ MeV/c, $\beta=0.912774$, $\gamma=2.44819\pm0.00209$ | Attenuation versus path length; reconstructed $1/e$ length $17.432\pm0.023$ m before the velocity systematic; published TOF-converted result $26.02\pm0.04$ ns | 0.00246 |
| Positive muon | $2.19711\pm0.00008$ microseconds, independent stopped muons from Balandin et al. | Revolution and magnetic calibration in the CERN ring, $\gamma=29.327\pm0.004$, $\beta=0.9994185$ | Laboratory decay-electron time histogram, $64.419\pm0.058$ microseconds | 0.000911 |

Pion source scope: [Ayres et al. journal record](https://doi.org/10.1103/PhysRevD.3.1051)
and [authors' report](https://escholarship.org/content/qt8ct8s1sp/qt8ct8s1sp.pdf),
TOF section, absolute attenuation fit and Table IV. The attenuation
length is reconstructed from the rounded TOF-converted lifetime and
the report's statistical and decay-muon uncertainties. It is not a
new fit to 331 scaler readings. The absolute flight result pools the
charged species with their measured ratio close to one. The independent
rest reference is for positive pions (negative pions are captured at
rest). The pion reference paper was identified by DOI, with its number
verified in the flight report, not independently re-extracted from
the original stopped-pion event analysis.
[Nordberg et al.](https://doi.org/10.1016/0370-2693(67)90401-7).

Muon source scope: [Bailey et al. journal record](https://www.nature.com/articles/268301a0),
[CERN preprint](https://cds.cern.ch/record/929453/files/ep63_001.pdf?version=1),
decay fit, revolution calibration and final lifetime table; and the
[Balandin stopped-muon measurement](https://jetp.ras.ru/cgi-bin/dn/e_040_05_0811.pdf).
The rest-frame values inferred from the same flight are not independent
rest references. The muon measurement is in a ring, the pion measurement
in a beam line. We do not fit acceleration-dependent corrections here.

Using independent quoted errors, the flight/rest ratios after dividing
out the Lorentz factor are $0.999232\pm0.002458$ and
$0.999757\pm0.000911$. With the conservative normal-error tolerance
$|r-1|+1.96\sigma_r$ and the D1-080 single-carrier interpretation, the
separate bounds are:

| Carrier | Single-step spacing | Split-step product of time step and $\tan\phi$ | Largest lithium-allowed fractional rate shifts, single / split |
|:--|--:|--:|:--|
| Pion | $6.69\,10^{-17}$ m | $5.27\,10^{-27}$ s | $4.06\,10^{-11}$ / $1.90\,10^{-9}$ |
| Muon | $4.06\,10^{-18}$ m | $1.47\,10^{-29}$ s | $4.01\,10^{-9}$ / $2.48\,10^{-7}$ |

The independent-error quadrature of the two test precisions is
$2.62\,10^{-3}$. Even the larger allowed signal is over four orders
smaller. At the pion speed a matched double ratio would need fractional
precision of order $4.6\,10^{-10}$ for the larger effect (or
$1.7\,10^{-11}$ for the smaller). At the muon speed the conditional
targets are about $8.0\,10^{-8}$ and $3.0\,10^{-9}$. No dataset located
in the search supplies independent rest and flight for both carriers
at a shared speed with such precision. No combined fit is warranted.

The pion is itself composite. Its mass-based entries are sensitivity
benchmarks **if** it is an effective carrier obeying the postulated
law. D1-090 shows that this inference cannot be made from constituent
rest energies alone. Stored-ion pairs, including D1-085, require an
independently calibrated internal transition and evidence for the
effective carrier dispersion before a mass-based fit is meaningful.
A lithium bound is a conditional scale reference here, not a proof of
that mapping.

~~~sh
uv run --locked python -m hrcm.flight_dilation
uv run --locked pytest tests/test_flight_dilation.py
~~~

[Numerical screen](../../../output/flight-dilation.json).
**Decision.** A reference at matched speed with a calibrated positive
muon or pion rest lifetime and the indicated moving precision is missing.
The next measurement priority is a shared-speed, independent
rest-to-flight pair with a controlled effective-carrier mapping.
The series now closes with material contrasts in free fall.
