# Do bound clusters agree better on a clock rate as they grow?

**D1-094 · 0.10.41.** At the same speed, adding a fourth boson increased the disagreement of the two probe readings in four of nine strength–speed combinations. The other five were unresolved under the frozen criteria. No cell established a decrease at every step from one particle to four.

| Attraction U/J | Common maximum speed | 25% of maximum | 50% | 75% |
|---:|---:|---|---|---|
| 1 | 0.630386 | unresolved | unresolved | unresolved |
| 2 | 0.143911 | unresolved | increase, 3→4 | increase, 3→4 |
| 4 | 0.019938 | unresolved | increase, 3→4 | increase, 3→4 |

At U/J=2 and speed 0.107933, the discrepancy on 24 sites grew from 0.013076 for three particles to 0.064882 for four. The change, 0.051806, exceeds the combined ring-size sensitivities of 0.009110 and 0.002262. The eligible clusters lie below the two-fragment threshold at both interpolation endpoints on all three rings. Both probes give a resolved response to motion. The different maximum speeds across attractions matter when interpreting the table.

## Model and controls

The Hamiltonian has nearest-neighbour hopping −J and onsite energy −U times the number of particle pairs sharing a site. In each total-momentum sector we take the lowest energy, compute velocity from a uniform twist, and evaluate the mean of cos(p) or cos(2p) over particles. These are responses to specified external perturbations. A one-particle band yields energy −2 cos(K), probe responses cos(K) and cos(2K), and speed 2 sin(K). The infinite-line attractive dimer has energy −√(U²+16 cos²(K/2)). The largest dimer energy differences across the sampled momenta and attractions shrink from 0.03001 to 0.00581 to 0.00126 as the ring grows. [Valiente and Petrosyan, two-particle states](https://arxiv.org/abs/0805.1812)

An independent solver constructed the interaction in the momentum occupation basis and measured energy changes under positive and negative perturbations. Across the U=2 bands, it agreed with site-orbit calculations within 4.9e-11 in energy, 4.8e-10 in probe response, and 3.9e-9 in speed. It independently reproduced the example above. Ring-size sensitivity includes the change in linear interpolation as the momentum grid changes. It remains an empirical estimate of finite-grid error. A denser momentum grid at fixed physical speeds could overturn the four classifications.

[Protocol and eligibility criteria](protocol.md) · [Band energies, analytic controls and breakup thresholds](bands.csv) · [Interpolated responses](responses.csv) · [Uncertainties and eligibility](convergence.csv) · [All nine decisions](decisions.csv) · [Example dimer](model-example.csv)

~~~sh
uv run --locked python directions/d1-duration/boson-probes/reproduce.py
uv run --locked python directions/d1-duration/boson-probes/verify.py
uv run --locked pytest tests/test_boson_probes.py tests/test_boson_probe_verification.py tests/test_boson_decision.py
~~~

## Co to dla nas znaczy

Dodanie czwartego składnika może pogorszyć zgodność dwóch odczytów, nawet gdy zespół pozostaje związany i porusza się z tą samą prędkością. W wybranym przykładzie rozbieżność wzrosła z 1,31 do 6,49 punktu procentowego tempa spoczynkowego. Wynik dotyczy dwóch konkretnych sond. Większe pierścienie i gęstsze próbkowanie pędu pozwolą sprawdzić, czy wzrost utrzymuje się po dokładniejszym dopasowaniu prędkości.
